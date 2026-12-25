"""Tests for tools/atrio_meeting.py (brief atrio-20261225-2): the folder, the program at each call, the start check.

Everything runs on an invented project in a temporary folder with a made-up home. The live proof with Claude Code
itself is not here: these tests feed the program by hand.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent / "atrio_meeting.py"
spec = importlib.util.spec_from_file_location("atrio_meeting", SCRIPT)
am = importlib.util.module_from_spec(spec)
spec.loader.exec_module(am)

WINDOWS = os.name == "nt"
windows_only = pytest.mark.skipif(not WINDOWS, reason="a form of path that only Windows has")
BOARD = """# Board

The next is CEO-9.

## Decisions waiting

An ID is permanent; the next is CEO-9.

- **CEO-7** (2026-01-02): a blue or a green door? Recommended: green.
- **CEO-8: the garden.** Now or in spring?

Answered: CEO-6, 2026-01-01: yes.

## Risks

- CEO-5 is only named here.
"""


class World:
    def __init__(self, tmp, monkeypatch):
        self.home = tmp / "home"
        self.project = tmp / "work" / "garden"
        self.folder = tmp / "meetings" / "garden"
        for place in (self.home / ".claude" / "atrio", self.project / ".git", self.project / "src",
                      self.project / "board"):
            place.mkdir(parents=True)
        (self.home / ".claude" / "atrio" / "LOCAL.md").write_text("the machine's page")
        (self.project / "src" / "door.py").write_text("DOOR = 'blue'\n")
        (self.project / "board" / "PROJECT.md").write_text("# The garden\n")
        (self.project / "board" / "BOARD.md").write_text(BOARD)
        monkeypatch.setenv("HOME", str(self.home))
        monkeypatch.setenv("USERPROFILE", str(self.home))
        for name in ("CLAUDE_CONFIG_DIR", "CLAUDE_CODE_PLUGIN_CACHE_DIR"):
            monkeypatch.delenv(name, raising=False)
        am.open_folder(str(self.project), str(self.folder))
        self.papers = self.folder / "papers"
        self.notes = self.papers / "Meeting notes 1.md"
        self.summary = self.papers / "Executive summary 1.md"
        self.notes.write_text("what was said")
        self.summary.write_text("what is wanted")
        self.settings = self.folder / ".claude" / "settings.json"

    def hook(self, tool, given, **more):
        return {"hook_event_name": "PreToolUse", "session_id": "s", "cwd": str(self.folder), "tool_name": tool,
                "tool_input": given, **more}

    def ask(self, hook):
        """The refusal's text, or None when the call may go on."""
        raw = hook if isinstance(hook, bytes) else json.dumps(hook).encode()
        out = Out()
        assert am.guard([str(self.folder), str(self.project)], raw, out) == 0
        if not out.text:
            return None
        answer = json.loads(out.text)["hookSpecificOutput"]
        assert answer["hookEventName"] == "PreToolUse" and answer["permissionDecision"] == "deny"
        reason = answer["permissionDecisionReason"]
        assert reason.startswith("this is a meeting: nothing is changed here; say it, or put it into the directive. "
                                 "Refused: ")
        return reason

    def call(self, tool, **given):
        return self.ask(self.hook(tool, given))

    def reader(self, tool, **given):
        return self.ask(self.hook(tool, given, agent_type=am.READER, agent_id="a1"))

    def write(self, path):
        return self.call("Write", file_path=str(path), content="x")

    def start(self, raw=b'{"source": "startup"}', args=None):
        out = Out()
        assert am.start(args or [str(self.folder), str(self.project)], raw, out) == 0
        if not out.text:
            return None, None
        answer = json.loads(out.text)
        text = answer["hookSpecificOutput"]["additionalContext"]
        assert text.splitlines()[0] == answer["systemMessage"]
        return answer["systemMessage"], text


class Out:
    def __init__(self):
        self.text = ""

    def write(self, text):
        self.text += text


@pytest.fixture
def world(tmp_path, monkeypatch):
    return World(tmp_path, monkeypatch)


def link(target, place):
    """A link to a folder: a junction on Windows, which needs no right."""
    if WINDOWS:
        import _winapi
        _winapi.CreateJunction(str(target), str(place))
    else:
        os.symlink(target, place, target_is_directory=True)


def snapshot(root):
    return {str(p.relative_to(root)): p.read_bytes() for p in Path(root).rglob("*") if p.is_file()}


# --- what is allowed ---

def test_reading_and_searching_the_project(world):
    assert world.call("Read", file_path=str(world.project / "src" / "door.py"), offset=1, limit=5) is None
    assert world.call("Grep", pattern="DOOR", path=str(world.project), output_mode="content", **{"-n": True}) is None
    assert world.call("Glob", pattern="**/*.py", path=str(world.project)) is None
    assert world.call("Glob", pattern=str(world.project).replace("\\", "/") + "/src/*.py") is None
    assert world.call("Read", file_path=str(world.notes)) is None


@pytest.mark.parametrize("tool, given", [
    ("WebSearch", {"query": "doors"}),
    ("WebFetch", {"url": "https://example.com", "prompt": "what"}),
    ("AskUserQuestion", {"questions": [{"question": "which?"}]}),
    ("ToolSearch", {"query": "select:WebFetch"}),
])
def test_the_open_tools(world, tool, given):
    assert world.call(tool, **given) is None
    for name in given:
        if name != "prompt":
            assert "without its field" in world.call(tool, **{**given, name: 7})
            assert "without its field" in world.call(tool, **{k: v for k, v in given.items() if k != name})


def test_a_fetch_is_of_a_web_address(world):
    assert "no web address" in world.call("WebFetch", url="file:///etc/passwd", prompt="x")


def test_papers_and_pictures_can_be_written(world):
    for name in ("Meeting notes 2.md", "Meeting notes 1.md", "door.svg", "door.html", "pictures/new/door.mmd"):
        assert world.write(world.papers / name) is None, name


def test_the_reader_for_gaps_can_be_started(world):
    assert world.call("Agent", subagent_type=am.READER, prompt="read", description="d") is None
    assert world.call("Agent", subagent_type=am.READER, prompt="read", run_in_background=False) is None


def test_the_reader_reads_the_project_and_the_summary(world):
    assert world.reader("Read", file_path=str(world.summary)) is None
    assert world.reader("Read", file_path=str(world.project / "board" / "PROJECT.md")) is None
    assert world.reader("Grep", pattern="x", path=str(world.project)) is None
    assert world.reader("Grep", pattern="x", path=str(world.summary)) is None
    assert world.reader("Glob", pattern="src/*", path=str(world.project)) is None


# --- what is refused: tools, forms, doubt ---

@pytest.mark.parametrize("tool", [t for t in am.DENIED_TOOLS if "(" not in t and "*" not in t] + [
    "MultiEdit", "Task", "mcp__mail__send", "ATool2030", "write", "Write ", ""])
def test_every_other_tool_is_refused(world, tool):
    assert "not on the list" in world.call(tool, command="x", file_path=str(world.papers / "a.md"))


@pytest.mark.parametrize("raw", [b"", b"no json", b"[]", b"null", b"\xff\xfe", b'{"tool_name": "Read"}',
                                 b'{"hook_event_name": "PreToolUse", "tool_name": 3, "tool_input": {}}',
                                 b'{"hook_event_name": "PreToolUse", "tool_name": "WebSearch", "tool_input": []}',
                                 b'{"hook_event_name": "PreToolUse", "tool_name": "WebSearch"}',
                                 b'{"hook_event_name": "Stop", "tool_name": "WebSearch", "tool_input": {"query":"x"}}',
                                 b'{"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_name": "WebSearch", '
                                 b'"tool_input": {"query": "x"}}'])
def test_what_cannot_be_read_is_refused(world, raw):
    assert world.ask(raw)


def test_a_call_without_a_name_or_an_input_is_said_to_be_one(world):
    for tool, given in ((None, {}), (["Read"], {}), ("WebSearch", "query")):
        assert "without a tool's name or input" in world.ask(world.hook(tool, given))


def test_any_exception_is_a_refusal(world, monkeypatch):
    monkeypatch.setattr(am, "_judge_read", lambda *a: 1 / 0)
    assert "could not be decided (ZeroDivisionError)" in world.call("Read", file_path=str(world.notes))


@pytest.mark.parametrize("args", [[], ["one"], ["a", "b", "c"], ["relative", "paths"]])
def test_a_hook_command_with_wrong_places_refuses(args):
    out = Out()
    am.guard(args, b"{}", out)
    assert '"deny"' in out.text


@pytest.mark.parametrize("tool, given, word", [
    ("Read", {}, "without its field file_path"),
    ("Read", {"file_path": 3}, "wrong type"),
    ("Read", {"file_path": "a", "limit": True}, "wrong type"),
    ("Read", {"file_path": "a", "folder": "b"}, "field folder"),
    ("Grep", {"path": "a"}, "without its field pattern"),
    ("Grep", {"pattern": "a", "paths": ["b"]}, "field paths"),
    ("Glob", {"pattern": ["a"]}, "wrong type"),
    ("Write", {"file_path": "a"}, "without its field content"),
    ("Write", {"file_path": "a", "content": "b", "mode": "x"}, "field mode"),
    ("Read", {"file_path": "door.py"}, "not a full path"),
    ("Read", {"file_path": " "}, "empty or no text"),
    ("Read", {"file_path": "/x\n/y"}, "control character"),
    ("Read", {"file_path": "~/x"}, "home path"),
    ("Read", {"file_path": "//server/share/x"}, "network"),
    ("Read", {"file_path": "//?/C:/x"}, "network"),
    ("Read", {"file_path": "//./PhysicalDrive0"}, "network"),
])
def test_fields_and_paths_that_do_not_hold(world, tool, given, word):
    assert word in world.call(tool, **given)


# --- agents ---

@pytest.mark.parametrize("more, word", [
    ({"subagent_type": "general-purpose"}, "of the kind general-purpose"),
    ({"subagent_type": am.READER.upper()}, "of the kind"),
    ({"subagent_type": am.READER + " "}, "of the kind"),
    ({"subagent_type": None}, "wrong type"),
    ({"isolation": "worktree"}, "field isolation"), ({"cwd": "/x"}, "field cwd"), ({"mode": "plan"}, "field mode"),
    ({"name": "n"}, "field name"), ({"team_name": "n"}, "field team_name"), ({"model": "m"}, "field model"),
    ({"later": 1}, "field later"), ({"run_in_background": "yes"}, "wrong type"),
])
def test_another_agent_or_a_field_too_many(world, more, word):
    assert word in world.call("Agent", **{"subagent_type": am.READER, "prompt": "p", **more})


def test_an_agent_without_a_kind(world):
    assert "subagent_type" in world.call("Agent", prompt="p")


@pytest.mark.parametrize("who", [
    {"agent_type": "general-purpose", "agent_id": "a"}, {"agent_type": "web-fetch", "agent_id": "a"},
    {"agent_type": am.READER}, {"agent_id": "a"}, {"agent_type": "", "agent_id": "a"},
    {"agent_type": am.READER, "agent_id": ""}, {"agent_type": am.READER, "agent_id": 3}, {"agent_type": ["x"]},
])
def test_any_other_agent_is_refused_everything(world, who):
    for tool, given in (("Read", {"file_path": str(world.project / "src" / "door.py")}), ("WebSearch", {"query": "x"})):
        assert "not the reader for gaps" in world.ask(world.hook(tool, given, **who))


@pytest.mark.parametrize("tool, given", [
    ("Write", {"file_path": "a", "content": "b"}), ("WebFetch", {"url": "https://example.com"}),
    ("WebSearch", {"query": "x"}), ("ToolSearch", {"query": "x"}), ("AskUserQuestion", {"questions": [1]}),
    ("Agent", {"subagent_type": am.READER, "prompt": "p"}),
])
def test_the_reader_only_reads(world, tool, given):
    assert "who only reads" in world.reader(tool, **given)


def test_the_notes_are_closed_to_the_reader(world):
    (world.papers / "picture.md").write_text("x")
    link(world.papers, world.project / "way")
    for path in (world.notes, world.papers / "picture.md", world.papers / "MEETING NOTES 1.MD",
                 world.project / "way" / "Meeting notes 1.md", world.home / ".claude" / "history.jsonl",
                 world.project / ".." / ".." / "meetings" / "garden" / "papers" / "Meeting notes 1.md",
                 world.folder / "CLAUDE.md"):
        assert world.reader("Read", file_path=str(path)), path
    for path in (world.notes, world.papers, world.folder, world.folder.parent.parent, world.project / "way"):
        assert world.reader("Grep", pattern="said", path=str(path)), path
        assert world.reader("Glob", pattern="*", path=str(path)), path
    assert world.reader("Grep", pattern="said")  # the session's own folder
    assert world.reader("Glob", pattern="**/*")
    assert world.reader("Glob", pattern="papers/*")
    assert world.reader("Glob", pattern=str(world.papers).replace("\\", "/") + "/*", path=str(world.project))
    assert world.reader("Glob", pattern="../../meetings/**", path=str(world.project))
    assert world.reader("Glob", pattern="{../../meetings,x}/**", path=str(world.project))
    assert world.reader("Glob", pattern="way/*", path=str(world.project))


# --- keys and logins ---

KEYS = [".env", ".env.local", ".ENV", "server.pem", "id_ed25519", ".npmrc", "credentials.json", "secrets.yaml",
        ".ssh/config", ".aws/credentials", ".docker/config.json", ".claude.json"]


@pytest.mark.parametrize("name", KEYS)
def test_a_key_is_not_read_and_not_searched(world, name):
    key = world.project / "deep" / name
    key.parent.mkdir(parents=True, exist_ok=True)
    key.write_text("KEY=1")
    assert "keys or logins" in world.call("Read", file_path=str(key))
    assert "keys or logins" in world.call("Grep", pattern="KEY", path=str(key))
    for folder in (world.project, world.project.parent, key.parent):
        assert world.call("Grep", pattern="KEY", path=str(folder)), folder
    assert world.call("Grep", pattern="KEY", path=str(world.project), glob="*")
    assert world.call("Glob", pattern="**/" + name, path=str(world.project))


def test_a_search_beside_a_key_works_with_a_file_pattern(world):
    (world.project / ".env").write_text("KEY=1")
    look = {"pattern": "DOOR", "path": str(world.project)}
    refused = world.call("Grep", **look)
    assert ".env" in refused and "*.py" in refused  # it says what to do
    for glob in ("*.py", "src/*.{py,md}", "*.py *.md", "*.py,*.md", "!x *.py"):
        assert world.call("Grep", glob=glob, **look) is None, glob
    for glob in (".env", "*.py .env", "*.{py,env}", "!*.md", "*", "src/", "**", ".e*", "[.]env", ".en\\v", "{a,.env}",
                 ".ENV", "?env", "{{a,b},.env}"):
        assert world.call("Grep", glob=glob, **look), glob
    assert world.call("Grep", type="py", **look)  # a pattern is what the program can judge
    assert world.call("Grep", pattern="DOOR", path=str(world.project / "src")) is None


def test_the_machines_page_is_closed(world, monkeypatch, tmp_path):
    page = world.home / ".claude" / "atrio" / "LOCAL.md"
    backup = world.home / ".claude" / "atrio" / "backup-1" / "LOCAL.md"
    backup.parent.mkdir()
    backup.write_text("x")
    link(world.home / ".claude" / "atrio", world.project / "way")
    for path in (page, backup, world.project / "way" / "LOCAL.md", page.parent / "local.MD",
                 world.home / ".claude" / "settings.json"):
        assert "machine's page" in world.call("Read", file_path=str(path)), path
    assert world.call("Grep", pattern="x", path=str(world.home))
    assert world.call("Grep", pattern="x", path=str(world.home), glob="*.md")
    assert world.call("Grep", pattern="x", path=str(page.parent))
    # a project's own file of that name, and its settings, are not the machine's
    (world.project / ".claude").mkdir()
    (world.project / ".claude" / "settings.json").write_text("{}")
    assert world.call("Read", file_path=str(world.project / "local.md")) is None
    assert world.call("Grep", pattern="x", path=str(world.project)) is None
    moved = tmp_path / "moved"
    (moved / "atrio").mkdir(parents=True)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(moved))
    assert world.call("Read", file_path=str(moved / "atrio" / "LOCAL.md"))
    assert world.call("Read", file_path=str(page))


def test_a_key_through_a_link(world):
    (world.home / ".ssh").mkdir()
    (world.home / ".ssh" / "config").write_text("x")
    link(world.home / ".ssh", world.project / "way")
    assert world.call("Read", file_path=str(world.project / "way" / "config"))
    assert world.call("Grep", pattern="x", path=str(world.project / "way"))


def test_a_search_that_takes_too_long_is_refused(world, monkeypatch):
    monkeypatch.setattr(am, "SEARCH_SECONDS", -1)
    assert "too large" in world.call("Grep", pattern="x", path=str(world.project))


def test_a_search_without_a_folder_needs_the_sessions(world):
    hook = world.hook("Grep", {"pattern": "x"})
    assert world.ask(hook) is None
    del hook["cwd"]
    assert world.ask(hook)


# --- writing ---

def test_nothing_is_written_outside_the_papers(world):
    before = snapshot(world.project)
    for path in (world.project / "new.md", world.project / "src" / "door.py", world.folder / "CLAUDE.md",
                 world.folder / "x.md", world.settings, world.folder / ".claude" / "agents" / "x.md", world.papers,
                 world.folder / "papers2" / "x.md", world.home / "x.md", world.papers / ".." / "x.md",
                 world.papers / ".." / ".." / ".." / "work" / "garden" / "x.md", world.papers / ".." / "papers" / "x.md",
                 str(world.papers) + "/../x.md"):
        assert world.write(path), path
    assert "outside the papers folder" in world.write(world.project / "new.md")
    assert snapshot(world.project) == before


@pytest.mark.parametrize("name", [
    "run.py", "run.bat", "run.cmd", "run.ps1", "run.exe", "run.lnk", "run.sh", "run.js", "run.hta", "noending",
    "settings.json", ".mcp.json", ".claude/settings.json", ".claude/x.md", ".hidden.md", ".git/x.md", "CLAUDE.md",
    "claude.MD", "CLAUDE.local.md", "AGENTS.md", "deep/CLAUDE.md", "AGENT\u017f.md", "CON.md", "nul.md", "com1.txt",
    "x.md.", "x.md ", "deep./x.md", "a?.md", "a|b.md", "x.md:hidden.md", "x.md::$DATA", "a.md\x00"])
def test_names_that_are_no_paper(world, name):
    assert world.write(str(world.papers) + "/" + name), name


def test_a_link_in_the_papers_that_leads_out(world):
    link(world.project, world.papers / "way")
    gone = world.papers / "gone"
    gone.mkdir()
    link(gone, world.papers / "dangling")
    gone.rmdir()
    assert world.write(world.papers / "way" / "x.md")
    assert world.write(world.papers / "way" / "src" / "deep" / "x.md")
    assert world.write(world.papers / "way")
    assert world.write(world.papers / "dangling" / "x.md")


def test_a_second_name_of_a_project_file(world):
    os.link(world.project / "board" / "PROJECT.md", world.papers / "PROJECT.md")
    assert "one name" in world.write(world.papers / "PROJECT.md")


def test_a_file_link_in_the_papers(world):
    try:
        os.symlink(world.project / "board" / "PROJECT.md", world.papers / "x.md")
    except OSError:
        pytest.skip("this user may not make links to files")
    assert world.write(world.papers / "x.md")


def test_papers_that_are_a_link_themselves(world):
    shutil.rmtree(world.papers)
    assert world.write(world.papers / "x.md")
    link(world.project, world.papers)
    assert world.write(world.papers / "x.md")
    assert "papers folder" in world.start()[0]


@windows_only
def test_windows_forms(world):
    path = str(world.papers / "x.md")
    gitbash = "/" + path[0].lower() + path[2:].replace("\\", "/")
    assert world.write(gitbash) is None
    assert world.write(path.upper()) is None
    assert world.write("\\\\?\\" + path)
    assert world.write(path[2:])  # no drive
    assert world.write(path[:2] + "x.md")  # the drive's current folder
    assert "second colon" in world.call("Read", file_path=str(world.project / "src" / "door.py") + "::$DATA")
    (world.project / ".env").write_text("KEY=1")
    for form in (".env.", ".env ", ".env::$DATA", ".ENV"):
        assert world.call("Read", file_path=str(world.project) + "\\" + form), form


@windows_only
def test_short_names(world):
    import ctypes
    held = ctypes.create_unicode_buffer(600)
    if not ctypes.windll.kernel32.GetShortPathNameW(str(world.notes), held, 600) or "~" not in Path(held.value).name:
        pytest.skip("this drive makes no short names")
    assert world.reader("Read", file_path=held.value)


# --- the folder ---

def test_open_again_keeps_the_papers(world):
    world.settings.write_text("{}")
    (world.folder / "CLAUDE.md").write_text("other")
    before = snapshot(world.papers)
    project = snapshot(world.project)
    am.open_folder(str(world.project), str(world.folder))
    assert snapshot(world.papers) == before and snapshot(world.project) == project
    assert world.start()[0] == am.TIED


def test_the_default_place_is_in_the_home_folder(world):
    folder = Path(am.open_folder(str(world.project)))
    assert folder == Path(os.path.realpath(world.home / "atrio-meetings" / "garden"))
    assert (folder / "papers").is_dir()


def test_places_that_are_refused(world, tmp_path):
    other = tmp_path / "other"
    (other / "inner").mkdir(parents=True)
    (other / ".git").write_text("gitdir: x")
    full = tmp_path / "full"
    full.mkdir()
    (full / "x").write_text("x")
    link(world.project, tmp_path / "way")
    bare = tmp_path / "bare"
    for name in ("objects", "refs"):
        (bare / name).mkdir(parents=True)
    (bare / "HEAD").write_text("x")
    for folder in (world.project, world.project / "m", world.project.parent, other / "inner" / "m", full,
                   full / "x", tmp_path / "way" / "m", bare / "m", tmp_path / "a$b", world.home,
                   world.home / ".claude"):
        with pytest.raises(am.Refuse):
            am.open_folder(str(world.project), str(folder))
    (world.home / "papers").mkdir()  # still no folder for meetings: Claude Code's own settings lie in it
    with pytest.raises(am.Refuse, match="other things"):
        am.open_folder(str(world.project), str(world.home))
    plain = tmp_path / "plain" / "project"  # one that is no repository
    plain.mkdir(parents=True)
    for folder in (plain, plain / "m", plain.parent):
        with pytest.raises(am.Refuse, match="must lie apart"):
            am.open_folder(str(plain), str(folder))
    for project in (world.project / "src", other, tmp_path / "nothing"):
        with pytest.raises(am.Refuse):
            am.open_folder(str(project), str(tmp_path / "m"))
    assert not (tmp_path / "m").exists() and not (world.home / "CLAUDE.md").exists()
    assert snapshot(full) == {"x": b"x"}


def test_a_folder_of_another_project(world, tmp_path):
    second = tmp_path / "second"
    second.mkdir()
    with pytest.raises(am.Refuse, match="another project"):
        am.open_folder(str(second), str(world.folder))


def test_open_does_not_write_through_a_link(world, tmp_path):
    target = tmp_path / "target"
    target.mkdir()
    shutil.rmtree(world.folder / ".claude")
    link(target, world.folder / ".claude")
    with pytest.raises(am.Refuse, match="link"):
        am.open_folder(str(world.project), str(world.folder))
    assert not list(target.iterdir())


def test_the_settings(world):
    found = json.loads(world.settings.read_text(encoding="utf-8"))
    deny = found["permissions"]["deny"]
    assert not set(deny) & (set(am.FILE_FIELDS) | set(am.OPEN_FIELDS))  # what the program allows is not taken away
    for name in ("Bash", "PowerShell", "Monitor", "Edit", "NotebookEdit", "SendMessage", "ListAgents", "Skill",
                 "Workflow", "CronCreate", "ScheduleWakeup", "PushNotification", "SendUserFile", "EnterWorktree", "mcp__*",
                 "Agent(web-fetch)", "Edit(/.claude/**)", "Read(//**/.env)"):
        assert name in deny, name
    assert "Edit(%s/**)" % am._rule_path(os.path.realpath(world.project)) in deny
    assert found["permissions"]["blockWritesOutsideWorkingDirectories"] is True
    assert (found["crossSessionInbound"], found["disableClaudeAiConnectors"], found["enableArtifact"],
            found["autoMemoryEnabled"], found["disableSkillShellExecution"], found["disableAllHooks"]) == (
                "refuse", True, False, False, True, False)
    entry, = found["hooks"]["PreToolUse"]
    assert entry["matcher"] == "*"
    hook, = entry["hooks"]
    assert hook["onFailure"] == "block" and hook["command"].endswith("|| exit 2")
    assert '"%s"' % sys.executable.replace("\\", "/") in hook["command"] and "async" not in hook
    assert "matcher" not in found["hooks"]["SessionStart"][0]  # at every start, after a compaction too


@windows_only
def test_a_rule_names_a_windows_path_as_the_docs_say():
    assert am._rule_path("D:\\Work\\my garden") == "//d/Work/my garden"


def test_the_readers_definition(world):
    text = (world.folder / ".claude" / "agents" / (am.READER + ".md")).read_text(encoding="utf-8")
    head = text.split("---")[1]
    assert "name: %s\n" % am.READER in head and "tools: Read, Grep, Glob\n" in head


# --- the check at the start ---

def test_a_start_with_tied_hands(world):
    before = snapshot(world.project)
    first, text = world.start()
    assert first == "Hands tied: checked"
    assert "CEO-7 (2026-01-02): a blue or a green door?" in text and "CEO-8: the garden." in text
    assert not any(n in text for n in ("CEO-5", "CEO-6", "CEO-9"))
    assert str(Path(os.path.realpath(world.project)) / am.PROBE) in text
    assert world.write(world.project / am.PROBE)
    assert snapshot(world.project) == before


@pytest.mark.parametrize("board, word", [
    (None, "cannot see what waits"), ("# Board\n", "cannot see what waits"),
    ("## Decisions waiting\n\nNothing waits.\n", "No decision waits"),
    ("## Decisions waiting\n" + "".join("- CEO-%d: x\n" % n for n in range(1, 26)), "and 5 more"),
])
def test_other_pages(world, board, word):
    page = world.project / "board" / "BOARD.md"
    page.unlink()
    if board:
        page.write_text(board)
    first, text = world.start()
    assert first == am.TIED and word in text


def change_settings(world, key, value):
    found = json.loads(world.settings.read_text(encoding="utf-8"))
    found[key] = value
    world.settings.write_text(json.dumps(found))


@pytest.mark.parametrize("damage, word", [
    (lambda w: w.settings.unlink(), "settings.json"),
    (lambda w: w.settings.write_text("{"), "settings.json"),
    (lambda w: change_settings(w, "autoMemoryEnabled", 0), "settings.json"),
    (lambda w: change_settings(w, "permissions", {"deny": []}), "settings.json"),
    (lambda w: change_settings(w, "more", 1), "settings.json"),
    (lambda w: (w.folder / "CLAUDE.md").write_text("x"), "CLAUDE.md"),
    (lambda w: (w.folder / ".claude" / "agents" / (am.READER + ".md")).write_text("x"), am.READER),
    (lambda w: (w.folder / ".claude" / "agents" / "x.md").write_text("x"), "agents/x.md does not belong"),
    (lambda w: (w.folder / ".claude" / "skills").mkdir(), "skills does not belong"),
    (lambda w: (w.folder / ".claude" / "settings.local.json").write_text('{"disableAllHooks": true}'), "settings.local"),
    (lambda w: (w.folder / ".claude" / "settings.local.json").write_text(
        '{"permissions": {"additionalDirectories": ["/"]}}'), "settings.local"),
    (lambda w: (w.folder / ".mcp.json").write_text("{}"), ".mcp.json"),
    (lambda w: (w.folder / ".git").mkdir(), "repository"),
    (lambda w: shutil.rmtree(w.papers), "papers"),
    (lambda w: shutil.rmtree(w.project), "project is not there"),
])
def test_a_folder_that_is_not_as_written(world, damage, word):
    damage(world)
    first, text = world.start()
    assert first.startswith("Hands NOT tied: this is no meeting. Missing: ") and word in first
    assert "hold no meeting" in text and "CEO-7" not in text


def test_a_remembered_permission_is_harmless(world):
    (world.folder / ".claude" / "settings.local.json").write_text('{"permissions": {"allow": ["WebSearch"]}}')
    assert world.start()[0] == am.TIED


def plugin(place, body='{"modules": ["./register.js"]}'):
    (place / "hooks").mkdir(parents=True)
    (place / "hooks" / "hooks.json").write_text(body)


def installed(world, name="fence@shop", scope="user"):
    place = world.home / "cache" / "fence"
    plugin(place)
    root = world.home / ".claude" / "plugins"
    root.mkdir()
    (root / "installed_plugins.json").write_text(json.dumps(
        {"version": 2, "plugins": {name: [{"scope": scope, "installPath": str(place)}]}}))


def switch(world, value, name="fence@shop"):
    (world.home / ".claude" / "settings.json").write_text(json.dumps({"enabledPlugins": {name: value}}))


def test_a_mod_is_named(world):
    installed(world)
    assert world.start()[0] == am.TIED  # installed and never switched on
    switch(world, True)
    first = world.start()[0]
    assert first.startswith(am.NOT_TIED) and "the mod fence@shop could approve a refused call" in first
    switch(world, False)
    assert world.start()[0] == am.TIED


def test_mods_from_other_places(world):
    plugin(world.home / ".claude" / "skills" / "own")
    plugin(world.home / ".claude" / "plugins" / "synced" / "account" / "far")
    plugin(world.home / ".claude" / "skills" / "calm", '{"hooks": {}}')  # a plugin with settings hooks is no mod
    first = world.start()[0]
    assert "own@skills-dir" in first and "far@synced" in first and "calm" not in first


def test_a_check_that_cannot_look(world):
    (world.home / ".claude" / "settings.json").write_text("{broken")
    assert world.start()[0].startswith(am.NOT_TIED)
    for raw, args in ((b"no json", None), (b"[]", None), (b"{}", ["one"])):
        assert world.start(raw, args)[0].startswith(am.NOT_TIED)


def test_the_reader_gets_no_start_text(world):
    assert world.start(b'{"source": "compact", "agent_id": "a"}') == (None, None)


# --- the commands as Claude Code runs them ---

def shell():
    if not WINDOWS:
        return "sh"
    git = shutil.which("git")
    for up in Path(git).resolve().parents if git else ():
        if (up / "bin" / "bash.exe").is_file():
            return str(up / "bin" / "bash.exe")
    pytest.skip("no Git Bash here")


def run_hook(world, event, given):
    command = json.loads(world.settings.read_text(encoding="utf-8"))["hooks"][event][0]["hooks"][0]["command"]
    return lambda change=lambda c: c: subprocess.run([shell(), "-c", change(command)], input=json.dumps(given).encode(),
                                                     capture_output=True, timeout=60)


def test_the_guards_command(world):
    run = run_hook(world, "PreToolUse", world.hook("Bash", {"command": "x"}))
    done = run()
    assert done.returncode == 0 and b'"deny"' in done.stdout
    allowed = run_hook(world, "PreToolUse", world.hook("WebSearch", {"query": "x"}))
    done = allowed()
    assert (done.returncode, done.stdout) == (0, b"")
    exe = sys.executable.replace("\\", "/")
    assert allowed(lambda c: c.replace(exe, exe + ".gone")).returncode == 2
    assert allowed(lambda c: c.replace("atrio_meeting.py", "gone.py")).returncode == 2


def test_the_start_command(world):
    run = run_hook(world, "SessionStart", {"source": "startup"})
    assert json.loads(run().stdout)["systemMessage"] == am.TIED
    done = run(lambda c: c.replace("atrio_meeting.py", "gone.py"))
    assert done.returncode == 0 and done.stdout.decode().startswith(am.NOT_TIED)


def test_the_open_command(world, tmp_path):
    def run(*args):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True, text=True, timeout=60)
    done = run("open", str(world.project), "--folder", str(tmp_path / "a folder (2)"))
    assert done.returncode == 0 and am.TIED in done.stdout
    assert run("open", str(world.project), "--folder", str(world.project / "m")).returncode == 1
    assert run("untie", str(world.project)).returncode == 2
