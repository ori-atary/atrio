"""Tests for tools/atrio_meeting.py (brief atrio-20261225-2): the folder, the program at each call, the start check.

Everything runs on an invented project in a temporary folder with a made-up home. The live proof with Claude Code
itself is not here: these tests feed the program by hand.
"""
import importlib.util
import json
import os
import random
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atrio_asks  # noqa: E402
import atrio_paths  # noqa: E402

SCRIPT = Path(__file__).resolve().parent / "atrio_meeting.py"
spec = importlib.util.spec_from_file_location("atrio_meeting", SCRIPT)
am = importlib.util.module_from_spec(spec)
spec.loader.exec_module(am)

WINDOWS = os.name == "nt"
SWITCHES = ("CLAUDE_CODE_PLUGIN_DIRS", "CLAUDE_CODE_PLUGIN_SEED_DIR", "CLAUDE_CODE_SIMPLE", "CLAUDE_CODE_SAFE_MODE")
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
        for name in ("CLAUDE_CONFIG_DIR", "CLAUDE_CODE_PLUGIN_CACHE_DIR", "CLAUDE_PROJECT_DIR", *SWITCHES):
            monkeypatch.delenv(name, raising=False)
        self.organisation = tmp / "organisation"
        monkeypatch.setattr(am, "_organisation_places", lambda: [str(self.organisation)])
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

    def start(self, raw=None, args=None, **more):
        out = Out()
        raw = raw or json.dumps({"source": "startup", "cwd": str(self.folder), **more}).encode()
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


# One of each kind of sign that cannot be seen: controls, formats, half signs, private and unused ones, blanks.
SIGNS = ["\t", "\n", "\r", "\x00", "\x1f", "\x7f", "\x85", "\xad", "\u200b", "\u200d", "\u200e", "\u202e", "\u2060",
         "\u2066", "\ufeff", "\U000e0020", "\ud800", "\ue000", "\u0378", "\uffff", "\xa0", "\u1680", "\u2000", "\u2009",
         "\u202f", "\u205f", "\u3000", "\u2028", "\u2029"]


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
        assert "wrong type" in world.call(tool, **{**given, name: 7})
        if name != "prompt":
            assert "without its field" in world.call(tool, **{**given, name: type(given[name])()})
            assert "without its field" in world.call(tool, **{k: v for k, v in given.items() if k != name})


def test_a_fetch_is_of_a_web_address(world):
    assert "a public name" in world.call("WebFetch", url="file:///etc/passwd", prompt="x")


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
    ("Read", {"file_path": "/x\n/y"}, "cannot be seen (U+000A, number 3)"),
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
    for glob in ("*.py", "src/*.{py,md}", "*.py *.md", "*.py,*.md"):
        assert world.call("Grep", glob=glob, **look) is None, glob
    for glob in (".env", "*.py .env", "*.{py,env}", "!*.md", "*", "src/", "**", ".e*", "[.]env", ".en\\v", "{a,.env}",
                 ".ENV", "?env", "{{a,b},.env}", "!x *.py", "{*.py .env}"):
        assert world.call("Grep", glob=glob, **look), glob
    assert world.call("Grep", type="py", **look) is None
    assert world.call("Grep", type="json", **look)  # a type the program does not know may mean any file
    assert "too many forms" in world.call("Grep", glob="{a,b}" * 8, **look)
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
    "com\u00b9.md", "lpt\u00b2.txt", "COM\u00b3.md",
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
    world.settings.unlink()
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
    (full / "papers").mkdir()  # an entry of that name says nothing about whose folder it is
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


def make_repository(place, kind):
    if kind == "bare":
        for name in ("objects", "refs"):
            (place / name).mkdir()
        (place / "HEAD").write_text("x")
    else:
        (place / kind).mkdir()


@pytest.mark.parametrize("kind", [".git", ".hg", "bare"])
def test_papers_that_are_a_repository(world, kind):
    make_repository(world.papers, kind)
    first, _ = world.start()
    assert first.startswith(am.NOT_TIED) and "is a repository, or lies in one" in first
    with pytest.raises(am.Refuse, match="outside every repository"):
        am.open_folder(str(world.project), str(world.folder))
    assert "into a repository" in world.write(world.papers / "x.md")
    assert "into a repository" in world.write(world.papers / "new" / "x.md")


def test_papers_in_a_repository(world):
    make_repository(world.folder, ".git")
    assert "into a repository" in world.write(world.papers / "x.md")
    shutil.rmtree(world.folder / ".git")
    (world.papers / "deep").mkdir()
    make_repository(world.papers / "deep", ".git")
    assert "into a repository" in world.write(world.papers / "deep" / "x.md")
    assert world.write(world.papers / "x.md") is None


def test_no_folder_inside_another_meetings_folder(world):
    for inside in (world.papers / "m", world.folder / "m", world.papers / "a" / "b"):
        with pytest.raises(am.Refuse, match="another meeting's folder"):
            am.open_folder(str(world.project), str(inside))
        assert not inside.exists()
    world.notes.unlink()
    world.summary.unlink()
    with pytest.raises(am.Refuse, match="another meeting's folder"):
        am.open_folder(str(world.project), str(world.papers))
    assert not list(world.papers.iterdir())
    am.open_folder(str(world.project), str(world.folder.parent / "beside"))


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
    assert not set(deny) & set(am.FIELDS)  # what the program allows is not taken away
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
    ("## Decisions waiting\n\n## Risks\n", "No decision waits"),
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
    (lambda w: (w.folder / "CLAUDE.local.md").write_text("x"), "CLAUDE.local.md does not belong"),
    (lambda w: (w.folder / "AGENTS.md").write_text("x"), "AGENTS.md does not belong"),
    (lambda w: (w.folder / ".claude-plugin").mkdir(), ".claude-plugin does not belong"),
    (lambda w: (w.folder / am.MARK).unlink(), "the mark"),
    (lambda w: (w.folder / am.MARK).write_text('{"meetings_of": "/x", "written": {}}'), "the mark"),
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
    run = run_hook(world, "SessionStart", {"source": "startup", "cwd": str(world.folder)})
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


# --- the whole lists: a line taken out, added or changed anywhere fails here ---

TOOLS_GONE = """Cd EndConversation SendFeedback TaskOutput propose_skills Bash PowerShell Monitor REPL Edit NotebookEdit LSP
SendMessage ListAgents Skill Workflow TaskStop TaskCreate TaskGet TaskList TaskUpdate TodoWrite CronCreate CronDelete
CronList ScheduleWakeup RemoteTrigger PushNotification ReadNotifications SendUserFile Artifact CodeHost ReportFindings
ShareOnboardingGuide EnterWorktree ExitWorktree EnterPlanMode ExitPlanMode ListMcpResourcesTool ReadMcpResourceTool
McpEvents WaitForMcpServers ListConnectors SearchMcpRegistry SuggestConnectors ListPlugins SearchPlugins
SuggestPluginInstall SavePlugin McpTaskCheck ListSkills SearchSkills SuggestSkills mcp__* Agent(general-purpose)
Agent(Explore) Agent(Plan)
Agent(web-fetch) Agent(isolation:*) Agent(name:*)""".split()
KEY_FILES = """.env .env.* *.env .envrc *.pem *.key *.p12 *.pfx *.jks *.keystore *.kdbx *.ppk id_rsa* id_dsa* id_ecdsa*
id_ed25519* .netrc _netrc .npmrc* .yarnrc.yml .pypirc .pgpass .htpasswd .git-credentials .gitconfig
*credentials.json credentials.y*ml
credentials.toml credentials.ini credentials.csv credentials.txt credentials.xml credentials.db .credentials* secrets.json
secrets.y*ml secrets.toml secrets.ini secrets.txt client_secret*.json service-account*.json service_account*.json
token.json tokens.json *.token .claude.json* logins.json key4.db cookies.sqlite .mcp.json *.env~ .vault-token *.tfvars
*.tfvars.json *.tfstate *.tfstate.* access_tokens.db .*_history *host_history.txt""".split() + ["login data*"]
KEY_FOLDERS = ".ssh .gnupg .aws .azure .kube .password-store".split()
KEY_PATHS = [".docker/config.json", "Microsoft/Credentials", "Microsoft/Protect", "Microsoft/Vault", "*.git/config*",
             ".git/*config*", ".claude/settings.local.json*", "gh/hosts.y*ml", "GitHub CLI/hosts.y*ml",
             ".config/gcloud", "AppData/Roaming/gcloud"]


def test_the_deny_list_whole(world):
    deny = json.loads(world.settings.read_text(encoding="utf-8"))["permissions"]["deny"]
    project, tools = (am._rule_path(os.path.realpath(p)) for p in (world.project, SCRIPT.parent))
    assert sorted(deny) == sorted(
        TOOLS_GONE + ["Edit(%s/**)" % project, "Edit(%s/**)" % tools, "Edit(~/.claude/**)", "Edit(/.claude/**)",
                      "Edit(/.*)", "Edit(/*.md)", "Edit(/*.json)", "Read(~/.claude/atrio/**/LOCAL.md*)",
                      "Read(~/.claude/**/*settings*)"]
        + ["Read(//**/%s)" % n for n in KEY_FILES + KEY_PATHS] + ["Read(//**/%s/**)" % n for n in KEY_FOLDERS])


def test_the_allowed_list_whole():
    number, text, flag = (int, float), str, bool
    assert am.FIELDS == {
        "Read": ({"file_path": text}, {"offset": number, "limit": number, "pages": text, "allow_large": flag}),
        "Grep": ({"pattern": text}, {
            "path": text, "glob": text, "type": text, "output_mode": text, "-A": number, "-B": number, "-C": number,
            "context": number, "-i": flag, "-n": flag, "-o": flag, "head_limit": number, "offset": number,
            "multiline": flag}),
        "Glob": ({"pattern": text}, {"path": text}),
        "Write": ({"file_path": text, "content": text}, {}),
        "Agent": ({"subagent_type": text, "prompt": text}, {"description": text, "run_in_background": flag}),
        "WebSearch": ({"query": text}, {"allowed_domains": list, "blocked_domains": list, "mode": text}),
        "WebFetch": ({"url": text}, {"prompt": text}),
        "AskUserQuestion": ({"questions": list}, {"answers": dict, "annotations": dict, "metadata": dict}),
        "ToolSearch": ({"query": text}, {"max_results": number}),
        "SubagentHandback": ({"message": text}, {})}
    assert am.READER_TOOLS == ("Read", "Grep", "Glob")


def test_the_programs_other_lists_whole():
    assert sorted(am.CLOSED_NAMES) == sorted(KEY_FILES + ["credentials", "secrets", "cookies"])
    assert (sorted(am.CLOSED_FOLDERS), am.FOLDERS_TOO) == (sorted(KEY_FOLDERS), ("credentials", "secrets", "cookies"))
    assert [p.removeprefix("*/") for p in am.CLOSED_PATHS] == KEY_PATHS
    assert am.CLOSED_CONFIG == {"": ("*settings*",), "atrio": ("*settings*", "*local.md*")}
    assert am.PAPER_KINDS == (".md", ".txt", ".csv", ".svg", ".html", ".mmd")
    assert am.HARNESS_NAMES == ("claude.md", "claude.local.md", "agents.md")
    assert am.DEVICES == {"con", "prn", "aux", "nul", "conin$", "conout$"} | {
        k + n for k in ("com", "lpt") for n in "0123456789\u00b9\u00b2\u00b3"}
    assert " ".join(am.LOCAL_NAMES) == (
        "localhost localdomain local internal intranet lan home corp private arpa test invalid")
    assert {k: " ".join(v) for k, v in am.TYPES.items()} == {
        "py": "*.py *.pyi", "js": "*.js *.jsx *.mjs *.cjs *.vue", "ts": "*.ts *.tsx *.mts *.cts",
        "md": "*.md *.markdown *.mdown *.mdwn *.mkd* *.mdx", "go": "*.go", "rust": "*.rs", "css": "*.css *.scss",
        "html": "*.htm *.html *.ejs"}


def test_the_settings_whole(world):
    found = json.loads(world.settings.read_text(encoding="utf-8"))
    del found["permissions"]["deny"]
    guard, start = (found["hooks"][e][0]["hooks"][0] for e in ("PreToolUse", "SessionStart"))
    assert guard.pop("command").endswith(" || exit 2") and am.NOT_TIED in start.pop("command")
    assert found == {
        "permissions": {"blockWritesOutsideWorkingDirectories": True}, "disableAllHooks": False,
        "crossSessionInbound": "refuse", "disableClaudeAiConnectors": True, "enableArtifact": False,
        "autoMemoryEnabled": False, "disableSkillShellExecution": True,
        "hooks": {
            "PreToolUse": [{"matcher": "*", "hooks": [
                {"type": "command", "shell": "bash", "timeout": 60, "onFailure": "block"}]}],
            "SessionStart": [{"hooks": [{"type": "command", "shell": "bash", "timeout": 60}]}]}}


def test_the_readers_head_whole(world):
    head = (world.folder / ".claude" / "agents" / (am.READER + ".md")).read_text(encoding="utf-8").split("---")[1]
    fields = [line for line in head.strip().splitlines() if not line.startswith(" ")]
    assert fields == ["name: " + am.READER, "description: >", "tools: Read, Grep, Glob", "omitClaudeMd: true"]


# --- the session's own folder ---

def test_a_session_that_moved_is_refused_everything(world, tmp_path):
    copy = tmp_path / "copy"
    shutil.copytree(world.folder, copy)
    for cwd in (world.project, world.papers, world.folder.parent, copy, None, "", "meetings"):
        for tool, given in (("Read", {"file_path": str(world.notes)}), ("WebSearch", {"query": "x"}),
                            ("Write", {"file_path": str(world.papers / "x.md"), "content": "x"})):
            assert world.ask({**world.hook(tool, given), "cwd": cwd and str(cwd)}), cwd
    assert "not in the meeting's folder" in world.ask({**world.hook("WebSearch", {"query": "x"}), "cwd": str(copy)})


def test_a_start_in_another_folder_is_not_checked(world, tmp_path, monkeypatch):
    copy = tmp_path / "copy"
    shutil.copytree(world.folder, copy)
    (copy / ".claude" / "settings.json").write_text("{}")
    for cwd in (copy, world.project, world.papers):
        first = world.start(cwd=str(cwd))[0]
        assert first.startswith(am.NOT_TIED) and "this window is in" in first
    assert world.start(cwd=None)[0].startswith(am.NOT_TIED)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(world.project))
    assert "this window is in" in world.start()[0]
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(world.folder))
    assert world.start()[0] == am.TIED


# --- refusals of their own ---

@pytest.mark.parametrize("tool", list(am.FIELDS))
def test_an_unknown_field_is_refused(world, tool):
    kinds = {str: "x", list: ["x"]}
    given = {name: kinds[kind] for name, kind in am.FIELDS[tool][0].items()}
    for name in ("method", "send_to", "install"):
        assert "the field %s, which is not on the list" % name in world.call(tool, **given, **{name: "POST"})


def test_the_mode_of_a_web_search(world):
    for mode in ("standard", "extended"):
        assert world.call("WebSearch", query="x", mode=mode) is None, mode
    for mode in ("", "other", "Standard", "extended "):
        assert "not standard or extended" in world.call("WebSearch", query="x", mode=mode), mode
    for mode in (None, 1, True, ["standard"]):
        assert "field mode of a wrong type" in world.call("WebSearch", query="x", mode=mode), mode


def test_the_optional_fields_of_the_web_tools(world):
    assert world.call("WebSearch", query="x", allowed_domains=["a.org"], blocked_domains=["b.org"]) is None
    assert world.call("ToolSearch", query="x", max_results=5) is None
    ask = {"questions": [{"question": "which?"}]}
    assert world.call("AskUserQuestion", answers={}, annotations={}, metadata={}, **ask) is None
    assert "its own answer" in world.call("AskUserQuestion", answers={"which?": "blue"}, **ask)


def addresses_that_pass():
    for scheme, port in (("http", ":80"), ("https", ":443"), ("HTTPS", "")):
        for host in ("example.com", "a.b-c.Example.org", "1.2.3.example.com", "x.xn--p1ai", "127.0.0.1.example.com"):
            for rest in ("", "/", "/a/b.html?c=d&e=/f#g", "?q=1", "#top", "/%7Euser/@name", "/\u05e9\u05dc\u05d5\u05dd"):
                yield scheme + "://" + host + rest
                yield scheme + "://" + host + port + rest


def hosts_that_do_not():
    """Every way to write an address of this machine or of a local network, and every other form of a host."""
    for number in ("127.0.0.1", "10.0.0.1", "192.168.1.1", "172.16.0.1", "169.254.169.254", "0.0.0.0", "93.184.215.14"):
        a, b, c, d = (int(n) for n in number.split("."))
        whole = (a << 24) + (b << 16) + (c << 8) + d
        yield from (number, number + ".", str(whole), hex(whole), hex(whole).upper(), "0%o" % whole)
        yield from ("%d.%d" % (a, whole & 0xffffff), "%d.%d.%d" % (a, b, (c << 8) + d))
        yield from (".".join(hex(n) for n in (a, b, c, d)), ".".join("0%o" % n for n in (a, b, c, d)))
        yield from ("[::ffff:%s]" % number, "[::%s]" % number, "[64:ff9b::%x:%x]" % (whole >> 16, whole & 0xffff))
        yield "".join(chr(ord(n) + 0xfee0) if n != "." else n for n in number)  # full-width figures
        yield number.replace(".", "\u3002")
        yield number.replace("1", "\u2460") + "\u2460"
    yield from ("[::1]", "[::]", "[fe80::1]", "[fe80::1%25eth0]", "[fd00::1]", "[2606:4700::1111]", "::1", "a.0x7f", "a.1")
    for name in am.LOCAL_NAMES:
        yield from (name, name.upper(), "box." + name, "a.box." + name + ".", "box." + name.capitalize())
    yield from ("printer", "home.arpa", "localhost.localdomain", "", ".", ".com", "a..com", "example.com.", "-a.com",
                "a-.com", "a.xn--localhost-", "a.xn--", "a_b.com", "a%2ecom", "127%2e0.0.1", "ex*mple.com", "a,b.com",
                "b\u00fccher.de", "example.\u0441om", "\u017fhop.com", "shop.\u212aim", "example.c0m", "example.co-m")
    for host in ("example.com", "127.0.0.1", "box.localhost"):
        for sign in SIGNS:
            yield from (sign + host, host[:3] + sign + host[3:], host + sign)


def test_only_a_public_name_is_fetched(world):
    for url in addresses_that_pass():
        assert world.call("WebFetch", url=url, prompt="x") is None, url
    for host in hosts_that_do_not():
        for form in ("http://%s/", "https://%s", "https://%s:443/x?y"):
            refused = world.call("WebFetch", url=form % host, prompt="x")
            assert refused and "to a public name in plain letters" in refused, form % host  # one sentence for all


def test_the_rest_of_an_address(world):
    for url in ["http://example.com:443/", "https://example.com:80/", "https://example.com:8443/", "https://example.com:/",
                "https://example.com:0443/", "https://example.com:\u0664\u0664\u0663/", "http://a@example.com/",
                "http://a:b@example.com/", "http://example.com:80@127.0.0.1/", "http://example.com\\@127.0.0.1/",
                "http:\\\\example.com", "http:/example.com", "http:example.com", "http:///example.com", "//example.com",
                "example.com", " https://example.com", "http\u017f://example.com", "ftp://example.com",
                "file:///etc/passwd", "ws://example.com", "javascript:x", "view-source:http://a.com",
                *("https://example.com/a%sb" % sign for sign in [" ", *SIGNS])]:
        refused = world.call("WebFetch", url=url, prompt="x")
        assert refused and "to a public name in plain letters" in refused, url


def test_dots_in_a_read_path_are_refused(world):
    up = str(world.project / "src") + "/../src"
    for tool, given in (("Read", {"file_path": up + "/door.py"}), ("Grep", {"pattern": "x", "path": up}),
                        ("Glob", {"pattern": "*", "path": up}), ("Glob", {"pattern": up + "/*"}),
                        ("Glob", {"pattern": "{a/..,b}/*"})):
        assert "with .. in it" in world.call(tool, **given), given


def test_the_reader_opens_only_a_summary_itself(world):
    (world.papers / "deep").mkdir()
    for path in (world.papers / "Executive summary 1.txt", world.papers / "deep" / "Executive summary 1.md"):
        path.write_text("x")
        assert "closed to the reader" in world.reader("Read", file_path=str(path))
    papers = str(world.papers).replace("\\", "/")
    assert "leaves its folder" in world.reader("Glob", pattern="{%s,x}/*" % papers, path=str(world.project))


def test_write_needs_a_folder_above_and_a_plain_file(world):
    assert "below something that is no folder" in world.write(world.notes / "x.md")
    (world.papers / "x.md").mkdir()
    assert "no plain file" in world.write(world.papers / "x.md")


def test_a_link_to_the_network(world, monkeypatch):
    monkeypatch.setattr(am.os.path, "realpath", lambda path, **more: "//server/share/x")
    with pytest.raises(am.Refuse, match="does not lead to a file on this machine"):
        am._real(str(world.notes))


def test_copies_of_the_settings_and_files_with_logins(world):
    home = world.home / ".claude"
    for path in (home / "settings.json.bak", home / "atrio" / "backup-1" / "settings.json", home / "old-settings.txt",
                 world.project / ".mcp.json", world.project / ".claude" / "settings.local.json",
                 world.project / ".git" / "config", world.project / ".git" / "modules" / "a" / "config",
                 world.home / ".config" / "gh" / "hosts.yml", world.home / "GitHub CLI" / "hosts.yml"):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x")
        assert "keys or logins" in world.call("Read", file_path=str(path)), path
        assert "keys or logins" in world.call("Grep", pattern="x", path=str(path)), path


def test_what_only_looks_like_a_key(world):
    source = world.project / "credentials"
    source.mkdir()
    assert world.call("Grep", pattern="x", path=str(world.project)) is None
    assert world.call("Grep", pattern="x", path=str(source)) is None
    assert world.call("Glob", pattern="*.py", path=str(source)) is None
    assert world.call("Read", file_path=str(source))


# --- what `open` may write over ---

def test_a_folder_that_only_looks_like_one_is_left_alone(world, tmp_path):
    thesis = tmp_path / "thesis"
    shutil.copytree(world.folder, thesis)
    (thesis / am.MARK).unlink()
    for mark in (None, "{", "[]", '{"meetings_of": 3, "written": {}}', '{"meetings_of": "x", "written": {"a": 1}}'):
        if mark:
            (thesis / am.MARK).write_text(mark)
        before = snapshot(thesis)
        with pytest.raises(am.Refuse, match="no mark says"):
            am.open_folder(str(world.project), str(thesis))
        assert snapshot(thesis) == before


@pytest.mark.parametrize("name", ["CLAUDE.md", ".claude/settings.json", ".claude/agents/%s.md" % am.READER])
def test_a_file_of_another_hand_is_not_replaced(world, name):
    for text in (b"mine", b"\xff\xfe"):
        (world.folder / name).write_bytes(text)
        before = snapshot(world.folder)
        with pytest.raises(am.Refuse, match="another hand"):
            am.open_folder(str(world.project), str(world.folder))
        assert snapshot(world.folder) == before


def test_an_empty_folder_and_an_older_release_are_written(world, tmp_path, monkeypatch):
    empty = tmp_path / "empty"
    empty.mkdir()
    am.open_folder(str(world.project), str(empty))
    monkeypatch.setattr(am, "PAGE", am.PAGE + "\nnewer\n")
    assert "CLAUDE.md is not as it is written" in world.start()[0]
    am.open_folder(str(world.project), str(world.folder))
    assert (world.folder / "CLAUDE.md").read_text(encoding="utf-8") == am.PAGE
    assert world.start()[0] == am.TIED
    assert not [p for p in world.folder.rglob("tmp*")]


EPIC = (' **Is it more than one task, it becomes an epic:** then the summary names under "What" its objective (one '
        "sentence), two to four key results that can be answered by yes or no, and its definition of done. Did the CEO "
        "not say them, propose them and argue: they are what the work will be judged by, and later they change only "
        "with the CEO's word. For a single task none of this is needed.")
STOP = ('**"Stop" counts at once, but this window can send nothing.** Ask the CEO to type it in one of the three role '
        "windows, and say which work it would stop.\n\n")


def test_the_page_asks_for_an_epic_and_an_older_folder_gets_it(tmp_path, world, monkeypatch):
    page = am.PAGE
    assert page.count(EPIC) == page.count(STOP) == 1
    before_the_end = next(part for part in page.split("\n\n") if part.startswith("**Before the end"))
    assert "`(added by the CTO)`." + EPIC in before_the_end
    assert page.split(STOP)[0].split("\n\n")[-2].startswith('**"Ship it"**')
    folder = tmp_path / "older"
    folder.mkdir()
    monkeypatch.setattr(am, "PAGE", page.replace(EPIC, "").replace(STOP, ""))
    am.open_folder(str(world.project), str(folder))
    paper = folder / "papers" / "Meeting notes X.md"
    paper.write_bytes(b"my own\r\nwords")
    assert "epic" not in (folder / "CLAUDE.md").read_text(encoding="utf-8")
    monkeypatch.setattr(am, "PAGE", page)
    am.open_folder(str(world.project), str(folder))
    assert (folder / "CLAUDE.md").read_text(encoding="utf-8") == page
    assert paper.read_bytes() == b"my own\r\nwords"


# --- other ways a mod or other rules get loaded ---

@pytest.mark.parametrize("name", SWITCHES)
def test_a_variable_that_loads_or_leaves_out(world, monkeypatch, name):
    monkeypatch.setenv(name, "0")
    assert world.start()[0] == am.TIED
    monkeypatch.setenv(name, str(world.home / "mod.zip"))
    first = world.start()[0]
    assert first.startswith(am.NOT_TIED) and name in first


def manifest(place, **fields):
    (place / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (place / ".claude-plugin" / "plugin.json").write_text(json.dumps(fields))


def test_a_mod_is_switched_off_by_the_name_in_its_manifest(world):
    place = world.home / ".claude" / "skills" / "folder"
    plugin(place)
    manifest(place, name="own")
    assert "own@skills-dir" in world.start()[0]
    switch(world, False, "folder@skills-dir")
    assert world.start()[0].startswith(am.NOT_TIED)
    switch(world, False, "own@skills-dir")
    assert world.start()[0] == am.TIED
    manifest(place, name="own", defaultEnabled=False)
    switch(world, True, "own@skills-dir")
    assert world.start()[0].startswith(am.NOT_TIED)
    (world.home / ".claude" / "settings.json").unlink()
    assert world.start()[0] == am.TIED


@pytest.mark.parametrize("hooks", [{"modules": ["a.js"]}, "./far.json", ["./far.json"]])
def test_a_mod_named_only_in_the_manifest(world, hooks):
    place = world.home / ".claude" / "skills" / "own"
    manifest(place, name="own", hooks=hooks)
    (place / "far.json").write_text('{"modules": ["a.js"]}')
    assert "own@skills-dir" in world.start()[0]


def test_a_synced_mod_cannot_be_switched_off_here(world):
    plugin(world.home / ".claude" / "plugins" / "synced" / "account" / "far")
    switch(world, False, "far@synced")
    assert "far@synced" in world.start()[0]


def test_a_mod_an_organisation_forces(world):
    installed(world, scope="managed")
    switch(world, False)
    assert "fence@shop" in world.start()[0]


@pytest.mark.parametrize("where, wrap", [
    ("organisation/managed-settings.json", False), ("organisation/managed-settings.d/a.json", False),
    ("home/.claude/remote-settings.json", False), ("home/.claude/remote-settings.json", True)])
def test_an_organisations_settings_are_read(world, where, wrap):
    installed(world)
    path = world.organisation.parent / where
    path.parent.mkdir(parents=True, exist_ok=True)
    given = {"enabledPlugins": {"fence@shop": True}}
    path.write_text(json.dumps({"settings": given} if wrap else given))
    assert "fence@shop" in world.start()[0]
    path.write_text("{")
    assert "could not look" in world.start()[0]


@windows_only
def test_an_organisations_settings_in_the_registry(world, monkeypatch):
    import winreg
    installed(world)

    class Key:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return None
    monkeypatch.setattr(winreg, "OpenKey", lambda root, name: Key())
    monkeypatch.setattr(winreg, "QueryValueEx", lambda key, name: ('{"enabledPlugins": {"fence@shop": true}}', 1))
    assert "fence@shop" in world.start()[0]


def test_where_an_organisation_puts_its_settings(monkeypatch):
    monkeypatch.setenv("ProgramFiles", "X:\\Programs")
    monkeypatch.setattr(am, "WINDOWS", True)
    assert am._organisation_places() == [os.path.join("X:\\Programs", "ClaudeCode")]
    monkeypatch.setattr(am, "WINDOWS", False)
    assert am._organisation_places() == ["/etc/claude-code", "/Library/Application Support/ClaudeCode"]


# --- a refusal says its own reason, so that no other one stands in for it unseen ---

def test_paths_by_themselves(world, monkeypatch):
    base = str(world.project)
    with pytest.raises(am.Refuse, match="empty or no text"):
        am._plain(3)
    if WINDOWS:
        for path in ("/no-drive", "C:here"):
            with pytest.raises(am.Refuse, match="not a full path"):
                am._plain(path, base)
    monkeypatch.setattr(am, "WINDOWS", False)
    assert am._plain("a:b", base).endswith("/a:b")  # a plain name on other systems
    with pytest.raises(am.Refuse, match="character that a rule or a shell"):
        am.open_folder(base, str(world.folder.parent / "a") + "\\b")
    monkeypatch.setattr(am.os.path, "realpath", lambda path, **more: "x")
    with pytest.raises(am.Refuse, match="does not lead to a file"):
        am._real(base)


def test_calls_that_cannot_be_read_by_their_own_reason(world):
    good = world.hook("WebSearch", {"query": "x"})
    for hook in ([], {**good, "hook_event_name": "Stop"}):
        with pytest.raises(am.Refuse, match="cannot be read"):
            am.decide(hook, "", "")
    del good["cwd"]
    assert "not in the meeting's folder" in world.ask(good)
    with pytest.raises(ValueError, match="stands twice"):
        am._load('{"a": 1, "a": 2}')


def test_what_stays_open_beside_a_refusal(world):
    page = world.home / ".claude" / "notes.md"
    page.write_text("x")
    assert world.call("Read", file_path=str(page)) is None
    assert world.call("Write", file_path=str(world.papers / "empty.md"), content="") is None


def test_a_link_to_nothing_cannot_be_looked_at(world):
    gone = world.papers / "gone"
    gone.mkdir()
    link(gone, world.papers / "way")
    gone.rmdir()
    assert "cannot be looked at" in world.write(world.papers / "way" / "x.md")


def test_no_folder_around_the_harness_own(world, monkeypatch, tmp_path):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "new" / "inner"))
    with pytest.raises(am.Refuse, match="other things"):
        am.open_folder(str(world.project), str(tmp_path / "new"))


@windows_only
def test_a_drive_that_is_not_there(world):
    free = [c for c in "QRSTUVWXYZ" if not os.path.lexists(c + ":\\")]
    assert "does not exist" in world.write(free[0] + ":\\x.md")


# --- one rule for the signs of a path ---

def test_every_sign_that_cannot_be_seen():
    kinds = {}
    for code in range(sys.maxunicode + 1):
        kinds.setdefault(unicodedata.category(chr(code)), []).append(chr(code))
    unseen = {k for k in kinds if k[0] in "CZ"}
    assert {unicodedata.category(s) for s in SIGNS} == unseen == {"Cc", "Cf", "Cn", "Co", "Cs", "Zl", "Zp", "Zs"}
    for sign in (s for k in unseen for s in kinds[k][:300]):
        inside = () if sign == " " else ("a" + sign + "b",)
        for text in (sign + "ab", "ab" + sign, sign, "a" + sign + sign + "b", "a " + sign + "b", *inside):
            with pytest.raises(am.Refuse, match="cannot be seen"):
                am._signs(text, "x")
    for text in ("a b", "a b c", "\u05d2\u05df \u05d9\u05e8\u05d5\u05e7", "\u5ead", "e\u0301t\xe9", "a-b_c (1)'&"):
        am._signs(text, "x")


@pytest.mark.parametrize("tool, field, more", [
    ("Read", "file_path", {}), ("Grep", "path", {"pattern": "x"}), ("Grep", "glob", {"pattern": "x"}),
    ("Glob", "path", {"pattern": "*"}), ("Glob", "pattern", {}), ("Write", "file_path", {"content": "x"})])
def test_a_path_or_file_pattern_with_such_a_sign(world, tool, field, more):
    (world.project / ".env").write_text("KEY=1")
    top = str(world.papers if tool == "Write" else world.project).replace("\\", "/")
    for sign in [" ", *SIGNS]:
        for whole in (top + "/.env", top + "/src", top):
            inside = () if sign == " " else (whole[:-2] + sign + whole[-2:], whole + sign + "/x.md")
            for path in (sign + whole, whole + sign, whole + sign * 2, whole[:-1] + sign * 2 + whole[-1:], *inside):
                for ask in (world.call, world.reader)[:1 if tool == "Write" else 2]:
                    assert "cannot be seen" in ask(tool, **{field: path}, **more), repr(path)


def test_names_in_any_language_and_with_a_blank(world):
    for name in ("\u05d4\u05d2\u05df \u05e9\u05dc\u05d9.md", "caf\xe9 au lait.md", "\u5ead\u5712.md", "a b c.md"):
        assert world.write(world.papers / name) is None, name
        (world.project / name).write_text("x")
        assert world.call("Read", file_path=str(world.project / name)) is None, name
        look = {"path": str(world.project), "glob": name.replace(" ", "?")}
        assert world.call("Grep", pattern="  the words  looked for\t", **look) is None, name


def test_a_name_whose_end_windows_drops(world):
    for name in (".env.", ".env...", "src./door.py", "src../door.py", ".../door.py", "src /door.py"):
        assert "ends in a dot or a blank" in world.call("Read", file_path=str(world.project) + "/" + name), name
    assert world.call("Read", file_path=str(world.project) + "/./src/door.py") is None


def test_a_search_folder_that_is_not_there(world):
    for tool in ("Grep", "Glob"):
        for place in (world.project / "nothing", world.project / "src" / "nothing" / "deep"):
            assert "not there" in world.call(tool, pattern="x", path=str(place))
    assert "not there" in world.call("Glob", pattern="nothing/*.py", path=str(world.project))
    assert "not there" in world.call("Glob", pattern="*", path=str(world.project / "src" / "door.py"))


# --- one rule for searches ---

def repository(world):
    """An ordinary one, with logins in its .git, a module's and an inner one's. Returns the path of the harness's
    settings for this machine, not yet written."""
    git, harness = world.project / ".git", world.project / ".claude"
    inner = world.project / "deep" / "inner" / ".git"
    for place in (git / "modules" / "a", inner, harness, world.project / "gcloud"):
        place.mkdir(parents=True)
    for path in (git / "config", git / "modules" / "a" / "config", inner / "config"):
        path.write_text("token = x")
    (world.project / "gcloud" / "client.py").write_text("x")
    (world.project / "package.json").write_text("{}")
    return harness / "settings.local.json"


def test_an_ordinary_repository_can_be_searched(world):
    settings = repository(world)
    look = {"pattern": "x", "path": str(world.project)}
    for ask in (world.call, world.reader):
        for more in ({}, {"type": "py"}, {"type": "json"}, {"glob": "*.json"}, {"glob": "*.{md,json}"}):
            assert ask("Grep", **look, **more) is None, more
    settings.write_text("{}")
    for ask in (world.call, world.reader):
        for more in ({"glob": "*.md"}, {"glob": "**/*.md"}, {"glob": "src/*.{md,py}"}, {"glob": "*.py *.md"},
                     {"type": "md"}):
            assert ask("Grep", **look, **more) is None, more
        for more in ({}, {"type": "json"}, {"glob": "*.json"}, {"glob": "*.{md,json}"}, {"glob": "settings*"}):
            assert "settings.local.json" in ask("Grep", **look, **more), more


@pytest.mark.parametrize("glob", [
    "*", "**", "**/*", "{.git,config}", ".git *config*", ".git,config", "config", "CONFIG", "conf*", "c?nfig",
    "[c]onfig", ".git/**", ".git/config", "**/.git/*", "src/**", "src/", "!*.md", "!.git", "*.md config",
    "{*.md,config}", "{a,{b,config}}", "co\\nfig", ""])
def test_a_file_pattern_that_reaches_the_repositorys_own_folder(world, glob):
    repository(world)
    for ask in (world.call, world.reader):
        refused = ask("Grep", pattern="x", path=str(world.project), glob=glob)
        assert "config; this file pattern passes here: " in refused
        form = refused.split("passes here: ")[1][:-1]
        assert ask("Grep", pattern="x", path=str(world.project), glob=form) is None, form


def test_the_repositorys_own_folder_itself(world):
    repository(world)
    for place in (".git", ".git/modules", ".git/modules/a"):
        assert "config" in world.call("Grep", pattern="x", path=str(world.project / place)), place
    other = world.project / "other" / ".GIT"  # a search leaves out one spelling only
    other.mkdir(parents=True)
    (other / "config").write_text("x")
    assert "can read" in world.call("Grep", pattern="x", path=str(world.project))


def test_the_refusal_names_a_form_that_passes(world):
    repository(world).write_text("{}")
    look = {"pattern": "x", "path": str(world.project)}
    assert world.call("Grep", glob="*.{json,md}", **look).endswith("passes here: *.md.")
    assert world.call("Grep", **look).endswith("passes here: *.py.")
    (world.project / ".ssh").mkdir()
    (world.project / ".ssh" / "a.py").write_text("x")
    assert world.call("Grep", **look).endswith("passes here: *.md.")
    (world.project / ".ssh" / "a.md").write_text("x")
    assert world.call("Grep", **look).endswith("name a folder without it.")


def test_glob_shows_names_only_and_is_free_beside_a_key(world):
    repository(world).write_text("{}")
    for pattern in ("**/*", "*", "src/*.py"):
        assert world.call("Glob", pattern=pattern, path=str(world.project)) is None


def test_a_search_does_not_follow_a_link(world):
    (world.home / ".ssh").mkdir()
    (world.home / ".ssh" / "config").write_text("x")
    link(world.home, world.project / "way")
    assert world.call("Grep", pattern="x", path=str(world.project)) is None


def test_a_folder_that_this_user_cannot_open(world, monkeypatch):
    def scandir(place):
        if os.path.basename(place) == "src":
            raise PermissionError
        return real(place)
    real = os.scandir
    monkeypatch.setattr(am.os, "scandir", scandir)
    assert world.call("Grep", pattern="x", path=str(world.project)) is None


@pytest.mark.parametrize("error, there, passes", [
    (PermissionError, True, True), (NotADirectoryError, True, True), (FileNotFoundError, False, True),
    (FileNotFoundError, True, False),  # what Windows says of a path that is too long for it
    (OSError, True, False), (OSError, False, False), (InterruptedError, True, False)])
def test_a_folder_that_cannot_be_listed(world, monkeypatch, error, there, passes):
    deep = world.project / "src" / "deep"
    deep.mkdir()
    (deep / ".env").write_text("KEY")

    def scandir(place):
        if os.path.basename(place) == "deep":
            if not there:
                if deep.exists():
                    (deep / ".env").unlink()
                    deep.rmdir()
            raise error
        return real(place)
    real = os.scandir
    monkeypatch.setattr(am.os, "scandir", scandir)
    refused = world.call("Grep", pattern="x", path=str(world.project))
    assert refused is None if passes else "cannot be looked through" in refused and error.__name__ in refused


# What Claude Code's own Grep did with each form on a made-up folder with a `.env` in it (2026-12-25): "all", it read
# the `.env`; "some", it read other files only; "none", it read no file or gave an error.
@pytest.mark.parametrize("glob, tool, passes", [
    ("#x", "all", False), ("#", "all", False), ("#{a,b}", "all", False), ("!*.md #q", "all", False),
    ("!*.md", "all", False), ("!x,!{a,b}", "all", False), (",", "all", False), ("**", "all", False),
    (".env", "all", False), ("*.py,#x", "some", False), ("*.py #x", "some", False), ("\\#x", "some", False),
    ("{#x,b}", "some", False), ("-x", "some", False), ("/x", "some", True), ("./x", "some", True),
    ("x,{read.md,c}", "some", True), ("!x,{a,b}", "none", False), ("sub", "none", True), ("sub/", "none", False),
    ("/", "none", False), ("a@b", "none", False), ("#a/x", "all", False), ("x{,y}", "none", False),
    ("!\\}\\{,*.md", "all", False), ("!x\\,*.md", "none", False), ("![a,*.md", "none", False),
    ("![a,*.md,!]", "none", False)])
def test_a_file_pattern_is_read_as_the_search_tool_reads_it(world, glob, tool, passes):
    assert not (tool == "all" and passes)
    (world.project / ".env").write_text("KEY")
    for ask in (world.call, world.reader):
        assert (ask("Grep", pattern="KEY", path=str(world.project), glob=glob) is None) == passes


@pytest.mark.parametrize("glob", [
    "", "!", "!read.md", "!*.md,*.py", "*.md,!read.md", "*.md !read.md", "!{q,r},*.md", "!\\}\\{,*.md", "\\}\\{,*.md",
    "#x", "*.md #x", "?", "read.m?", "\\read.md", "read\\.md", "[r]ead.md", "read.md]", "{", "}", "{read.md", "read.md}",
    "}read.md{", "{a,{b,c}}.md", "{*.md *.py}", "{read.md}", "{}", "{a,}.md", "{,a}.md", "{a,,b}.md", "{a,!b}.md",
    ",read.md", "read.md,", "a.md,,b.md", "a.md, b.md", "a.md ,b.md", "-x", "--files", "*.md,-x", "*.md -x", "a@b", "a;b",
    "a|b", "~", "$x", "a:b"])
def test_a_file_pattern_outside_the_strict_form_is_every_file(world, glob):
    assert am._glob_names(glob) == ["*"]
    look = {"pattern": "KEY", "path": str(world.project), "glob": glob}
    for ask in (world.call, world.reader):
        assert ask("Grep", **look) is None  # no closed file is there
    (world.project / ".env").write_text("KEY")
    for ask in (world.call, world.reader):
        assert ".env" in ask("Grep", **look)


def strict(text):
    """The strict form once more, sign by sign, so that the program's own expression is not its judge."""
    group = None  # inside a group: how many commas it has
    before = ","
    for sign in text:
        plain = sign.isalnum() or sign in "_.*/-"
        if group is None and before in ", " and (sign == "-" or not (plain or sign == "{")):
            return False
        if group is not None and before in "{," and not plain:
            return False
        if sign == "{" and group is None:
            group = 0
        elif sign == "}" and group:
            group = None
        elif sign == "," and group is not None:
            group += 1
        elif not (plain or (sign in ", " and group is None)):
            return False
        before = sign
    return group is None and before not in ", "


def test_random_file_patterns_outside_the_strict_form():
    draw, outside, names = random.Random(5), 0, set()
    for _ in range(20000):
        text = "".join(draw.choices("a.*/-_{},!#?\\[] ", k=draw.randint(0, 9)))
        if strict(text):
            names.add(text)
            assert am.STRICT_GLOB.fullmatch(text), text
        else:
            outside += 1
            assert am._glob_names(text) == ["*"], text
    assert outside > 5000 and len(names) > 100


def test_the_usual_file_patterns_are_read_as_names(world):
    (world.project / ".env").write_text("KEY")
    for glob, names in (("*.md", ["*.md"]), ("**/*.py", ["*.py"]), ("src/*.ts", ["*.ts"]),
                        ("*.{ts,tsx}", ["*.ts", "*.tsx"]), ("*.md,*.txt", ["*.md", "*.txt"]),
                        ("*.md *.txt", ["*.md", "*.txt"]), ("*.{ts,tsx},a-b_1.md", ["*.ts", "*.tsx", "a-b_1.md"]),
                        ("\u05d2\u05df.md", ["\u05d2\u05df.md"])):
        assert am._glob_names(glob) == names
        for ask in (world.call, world.reader):
            assert ask("Grep", pattern="KEY", path=str(world.project), glob=glob) is None, glob


def test_the_refusal_shows_a_file_pattern_as_it_was_typed(world):
    (world.project / ".env").write_text("KEY")
    refused = world.call("Grep", pattern="KEY", path=str(world.project), glob="{README.md,.env}")
    assert refused.endswith("passes here: README.md.")


def test_letters_that_the_search_tool_counts_otherwise(world):
    """To the tool a `?` is one byte: `??.env` read `\xe9.env`. And the small form of a letter may hang on its place."""
    for name, glob in (("\xe9.env", "??.env"), ("\u0391\u03a3.env", "\u0391\u03a3*"), ("\xdf.key", "\xdf*")):
        key = world.project / name
        key.write_text("KEY")
        assert "can read" in world.call("Grep", pattern="KEY", path=str(world.project), glob=glob), glob
        key.unlink()


def test_a_type_that_is_not_known_is_every_file(world):
    """The tool takes an empty type for none and read the `.env`; at the odd ones it gave an error."""
    (world.project / ".env").write_text("KEY")
    look = {"pattern": "KEY", "path": str(world.project)}
    for kind in ("", "all", "nonsense", "PY", " py", "py,md", "#x", "*"):
        assert ".env" in world.call("Grep", type=kind, **look), kind
    assert world.call("Grep", type="py", **look) is None
    assert ".env" in world.call("Grep", type="py", glob=".env", **look)  # the tool asks the file pattern first
    assert ".env" in world.call("Grep", type="py", glob="#x", **look)


def test_no_time_left_to_try_a_form(world, monkeypatch):
    calls = []

    def reached(folder, patterns, end):
        calls.append(patterns)
        if len(calls) > 1:
            raise am.Refuse("too large")
        return "x/.env"
    monkeypatch.setattr(am, "_reached", reached)
    assert world.call("Grep", pattern="x", path=str(world.project)).endswith("x/.env; name a folder without it.")
    assert len(calls) == 2


def test_gcloud_is_closed_where_it_keeps_its_logins(world):
    for place in (".config/gcloud", "AppData/Roaming/gcloud"):
        path = world.home / place / "configurations" / "x"
        path.parent.mkdir(parents=True)
        path.write_text("x")
        assert "keys or logins" in world.call("Read", file_path=str(path))
        assert "keys or logins" in world.call("Grep", pattern="x", path=str(world.home / place))
        assert "can read" in world.call("Grep", pattern="x", path=str(world.home / place.split("/")[0]))
    repository(world)
    assert world.call("Read", file_path=str(world.project / "gcloud" / "client.py")) is None


def test_more_names_of_logins(world):
    for name in (".gitconfig", "shop.git/config", ".vault-token", "a.tfvars", "a.tfvars.json", "a.tfstate",
                 "a.tfstate.backup", ".yarnrc.yml", ".npmrc.bak", ".env~", "prod.env~", ".bash_history",
                 ".zsh_history", "ConsoleHost_history.txt", ".env.example", "application_default_credentials.json",
                 "access_tokens.db"):
        assert "keys or logins" in world.call("Read", file_path=str(world.project / name)), name
    for name in ("config", "history.txt", "environment.py", "credentials.py", "npmrc.md"):
        assert world.call("Read", file_path=str(world.project / name)) is None, name


# --- the reader's report in auto mode ---

def test_the_reader_hands_back_its_report(world):
    assert world.reader("SubagentHandback", message="nothing is missing") is None
    assert "only the reader for gaps" in world.call("SubagentHandback", message="x")
    assert "without its field message" in world.reader("SubagentHandback")
    assert "wrong type" in world.reader("SubagentHandback", message=["x"])
    assert "field to, which is not on the list" in world.reader("SubagentHandback", message="x", to="main")
    assert "SubagentHandback" not in am.DENIED_TOOLS


# --- an `open` that breaks ---

WRITTEN = [am.MARK, ".claude/settings.json", ".claude/agents/%s.md" % am.READER, "CLAUDE.md"]


def leftovers(root):
    return [str(p) for p in Path(root).rglob("tmp*")]


@pytest.mark.parametrize("nth", range(len(WRITTEN)))
@pytest.mark.parametrize("what", ["replace", "write"])
@pytest.mark.parametrize("new", [True, False])
def test_a_failed_write_leaves_nothing_behind(world, tmp_path, monkeypatch, nth, what, new):
    folder = tmp_path / "fresh" if new else world.folder
    papers = snapshot(world.papers)
    count = []

    def broken(real):
        def call(*args):
            count.append(1)
            if len(count) == nth + 1:
                raise PermissionError("held by another program")
            return real(*args)
        return call

    class Held:
        def __init__(self, file):
            self.file, self.write = file, broken(file.write)

        def __enter__(self):
            return self

        def __exit__(self, *_):
            self.file.close()
    with monkeypatch.context() as patch:
        if what == "replace":
            patch.setattr(am.os, "replace", broken(os.replace))
        else:  # a new file is opened by its number
            patch.setattr(am, "open", lambda path, *args, **more: Held(open(path, *args, **more))
                          if isinstance(path, int) else open(path, *args, **more), raising=False)
        with pytest.raises(PermissionError):
            am.open_folder(str(world.project), str(folder))
    assert len(count) == nth + 1 and not leftovers(folder)
    am.open_folder(str(world.project), str(folder))
    assert snapshot(world.papers) == papers
    world.folder = folder
    assert world.start()[0] == am.TIED


@windows_only
def test_a_settings_file_that_may_not_be_written(world, monkeypatch):
    monkeypatch.setattr(am, "HOOK_SECONDS", 61)
    os.chmod(world.settings, 0o444)
    with pytest.raises(PermissionError):
        am.open_folder(str(world.project), str(world.folder))
    os.chmod(world.settings, 0o666)
    assert not leftovers(world.folder)
    am.open_folder(str(world.project), str(world.folder))
    assert world.start()[0] == am.TIED


@pytest.mark.parametrize("name", WRITTEN)
@pytest.mark.parametrize("size", [0, 10, 40, None])
def test_what_a_broken_run_left_is_taken_away(world, tmp_path, name, size):
    held = (world.folder / name).read_bytes()[:size]
    (world.folder / name).with_name("tmpab_12xyz").write_bytes(held)
    am.open_folder(str(world.project), str(world.folder))
    assert not leftovers(world.folder) and world.start()[0] == am.TIED
    if name != am.MARK:
        return
    fresh = tmp_path / "fresh"  # the mark is written first: a run that broke there left no mark
    (fresh / ".claude" / "agents").mkdir(parents=True)
    (fresh / "papers").mkdir()
    (fresh / name).with_name("tmpab_12xyz").write_bytes(held)
    am.open_folder(str(world.project), str(fresh))
    world.folder = fresh
    assert not leftovers(fresh) and world.start()[0] == am.TIED


def test_what_an_earlier_release_left_is_taken_away(world, monkeypatch):
    left = [(world.folder / name).with_name("tmpab_12xyz") for name in WRITTEN[1:]]
    for name, path in zip(WRITTEN[1:], left):
        path.write_bytes((world.folder / name).read_bytes())
    for part in ("PAGE", "READER_PAGE"):
        monkeypatch.setattr(am, part, "newer\n" + getattr(am, part))
    monkeypatch.setattr(am, "HOOK_SECONDS", 61)
    am.open_folder(str(world.project), str(world.folder))
    assert not leftovers(world.folder) and world.start()[0] == am.TIED


def test_what_is_not_plainly_its_own_stays(world, tmp_path):
    page = (world.folder / "CLAUDE.md").read_bytes()
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    for name, held in {"tmpab_12xyz": b"my own thoughts", "tmpnote.md": page, "tmpab_12xyz9": page,
                       "xtmpab_12xyz": page, "tmpab-12xyz": page}.items():
        path = world.folder / ".claude" / name
        path.write_bytes(held)
        am.open_folder(str(world.project), str(world.folder))
        assert path.read_bytes() == held
        first, text = world.start()
        assert "%s does not belong there" % name in first and "move away" in text
        path.unlink()
        (fresh / name).write_bytes(held)
        with pytest.raises(am.Refuse, match="no mark says"):
            am.open_folder(str(world.project), str(fresh))
        assert snapshot(fresh) == {name: held}
        (fresh / name).unlink()
    (world.papers / "tmpab_12xyz").write_bytes(page)
    (world.folder / "tmpab_12xyz").mkdir()
    am.open_folder(str(world.project), str(world.folder))
    assert (world.papers / "tmpab_12xyz").exists() and (world.folder / "tmpab_12xyz").is_dir()


def test_a_place_the_program_would_refuse_later(world, tmp_path):
    for name in ("a\u3000b", "a  b", "a\u200eb"):
        with pytest.raises(am.Refuse, match="cannot be seen"):
            am.open_folder(str(world.project), str(tmp_path / name))
        assert not (tmp_path / name).exists()


def test_no_folder_inside_the_harness_own(world, monkeypatch, tmp_path):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "new"))
    for inside in (tmp_path / "new" / "m", world.home / ".claude" / "skills" / "m"):
        with pytest.raises(am.Refuse, match="Claude Code's own folder"):
            am.open_folder(str(world.project), str(inside))


# --- a place under every name it goes by ---

LINKED = [  # (the link in the home, a file below it)
    (".ssh", "config"), (".ssh", "work_key"), (".aws", "x"), (".azure", "x"), (".kube", "x"), (".gnupg", "x"),
    (".password-store", "x"), (".config/gcloud", "access.db"), (".claude/atrio", "LOCAL.md"),
    (".claude", "settings.json"), (".claude", "atrio/LOCAL.md"), (".docker", "config.json"),
    (".config/gh", "hosts.yml"), ("AppData/Roaming/gcloud", "x"), ("AppData/Roaming/Microsoft/Credentials", "x")]


def linked(world, place, name):
    """A closed place that is a link to a folder with a free name; returns (the link, the folder)."""
    store = world.home.parent / "store"
    (store / name).parent.mkdir(parents=True)
    (store / name).write_text("KEY")
    way = world.home / place
    if way.exists():
        shutil.rmtree(way)
    way.parent.mkdir(parents=True, exist_ok=True)
    link(store, way)
    return way, store


@pytest.mark.parametrize("place, name", LINKED)
def test_a_closed_place_that_is_a_link(world, place, name):
    way, _ = linked(world, place, name)
    assert "keys or logins" in world.call("Read", file_path=str(way / name))
    assert "keys or logins" in world.call("Grep", pattern="KEY", path=str(way / name))
    assert world.call("Grep", pattern="KEY", path=str(way))
    assert world.call("Grep", pattern="KEY", path=str(way), glob="*")
    if place in am.CLOSED_FOLDERS:
        assert "keys or logins" in world.call("Glob", pattern="*", path=str(way))
    link(way, world.project / "way")  # a free name, by a closed one, to a free one
    if place != ".docker":  # closed with its own folder's name only
        assert world.call("Read", file_path=str(world.project / "way" / name))
        assert world.call("Grep", pattern="KEY", path=str(world.project / "way"))


def test_the_names_of_a_place(world):
    way, store = linked(world, ".ssh", "config")
    link(way, world.project / "way")
    asked = world.project / "way" / "config"
    assert am._spellings(str(asked)) == [os.path.normcase(p) for p in (asked, way / "config", store / "config")]
    assert am._spellings(str(store)) == [os.path.normcase(store)]


def test_links_in_a_ring(world):
    a, b = world.project / "a", world.project / "b"
    a.mkdir()
    link(a, b)
    a.rmdir()
    link(b, a)
    assert world.call("Read", file_path=str(a / "x"))


def test_a_link_that_is_too_long(world, monkeypatch):
    monkeypatch.setattr(am, "_link_to", lambda place: str(world.project) if place.endswith("garden") else None)
    with pytest.raises(am.Refuse, match="too many links"):
        am._spellings(str(world.project / "x"))


@windows_only
def test_a_drive_in_a_folder_is_no_link(world, monkeypatch):
    way, _ = linked(world, ".ssh", "config")
    assert am._link_to(str(way))
    monkeypatch.setattr(am.os, "readlink", lambda path: "\\\\?\\Volume{0}\\")
    assert am._link_to(str(way)) is None


@windows_only
def test_the_long_name_on_a_drive_that_is_not_there():
    gone = next(d for d in "ZYXWVUTSRQP" if not os.path.exists(d + ":\\"))
    assert am._long(gone + ":\\a\\b") == gone + ":\\a\\b"


@windows_only
def test_a_short_name_of_a_link(world):
    import ctypes
    way, _ = linked(world, ".azure-old-things", "x")
    held = ctypes.create_unicode_buffer(600)
    if not ctypes.windll.kernel32.GetShortPathNameW(str(way), held, 600) or "~" not in Path(held.value).name:
        pytest.skip("this drive makes no short names")
    assert "keys or logins" in world.call("Read", file_path=held.value + "\\x")
    assert "keys or logins" in world.call("Read", file_path=held.value + "\\not\\there")


def test_a_stand_in_for_a_link_to_a_file(world, monkeypatch):
    plain = world.project / "plain.txt"
    plain.write_text("x")
    assert world.call("Read", file_path=str(plain)) is None
    monkeypatch.setattr(am.os.path, "islink", lambda path: str(path).lower().endswith("plain.txt"))
    monkeypatch.setattr(am.os, "readlink", lambda path: os.path.join("..", ".ssh", "work"))
    assert "keys or logins" in world.call("Read", file_path=str(plain))


def test_a_file_link_with_a_closed_name(world):
    store = world.home.parent / "store"
    store.mkdir()
    for name, way in (("a", world.project / ".env"), ("b", world.home / ".claude" / "settings.json"),
                      ("c", world.home / ".claude" / "atrio" / "LOCAL.md")):
        (store / name).write_text("KEY")
        way.unlink(missing_ok=True)
        try:
            os.symlink(store / name, way)
        except OSError:
            pytest.skip("this user may not make links to files")
        assert "keys or logins" in world.call("Read", file_path=str(way)), way
        assert "keys or logins" in world.call("Grep", pattern="KEY", path=str(way)), way
    for name in "bc":  # Claude Code's own, also where they really lie
        assert "keys or logins" in world.call("Read", file_path=str(store / name)), name
    (store / "a").unlink()
    assert "can read" in world.call("Grep", pattern="KEY", path=str(store))


def test_where_a_closed_file_of_the_harness_really_lies(world, monkeypatch):
    """The same without the right to make links to files: a settings folder that is a link."""
    store = world.home.parent / "store"
    (store / "dots").mkdir(parents=True)
    (store / "dots" / "x").write_text("KEY")
    link(store / "dots", world.home / ".claude" / "old-settings")
    assert "keys or logins" in world.call("Read", file_path=str(store / "dots" / "x"))
    assert "can read" in world.call("Grep", pattern="KEY", path=str(store))
    assert "keys or logins" in world.call("Glob", pattern="*", path=str(store / "dots"))
    (store / "skills").mkdir()
    (store / "skills" / "x").write_text("free")
    link(store / "skills", world.home / ".claude" / "skills")
    assert world.call("Read", file_path=str(store / "skills" / "x")) is None
    (store / "dots-more").mkdir()
    (store / "dots-more" / "x").write_text("free")
    assert world.call("Read", file_path=str(store / "dots-more" / "x")) is None


def test_the_harness_own_folder_by_another_name(world, monkeypatch, tmp_path):
    """A stand-in for macOS, where one folder has two names and neither is a link: the junction is not seen as one."""
    (world.home / ".claude" / "settings.json").write_text("KEY")
    link(world.home, tmp_path / "data")
    link(world.home / ".claude" / "atrio", tmp_path / "other")
    monkeypatch.setattr(am, "_link_to", lambda path: None)
    monkeypatch.setattr(am, "_real", lambda path: os.path.normcase(os.path.normpath(path)))
    for path in (tmp_path / "data" / ".claude" / "settings.json", tmp_path / "data" / ".claude" / "atrio" / "LOCAL.md",
                 tmp_path / "other" / "LOCAL.md"):
        assert "keys or logins" in world.call("Read", file_path=str(path)), path
    for path in (tmp_path / "data", tmp_path / "data" / ".claude", tmp_path / "data" / ".claude" / "atrio",
                 tmp_path / "other"):
        assert "can read" in world.call("Grep", pattern="KEY", path=str(path)), path
    (world.home / "free.md").write_text("x")
    assert world.call("Read", file_path=str(tmp_path / "data" / "free.md")) is None


@pytest.mark.parametrize("part", [slice(1), slice(1, None)])
def test_the_harness_own_folder_by_its_text_or_its_identity_alone(world, monkeypatch, part):
    keys = am._keys
    monkeypatch.setattr(am, "_keys", lambda folder: keys(folder)[part])
    page = world.home / ".claude" / "atrio" / "LOCAL.md"
    assert "keys or logins" in world.call("Read", file_path=str(page))
    for folder in (page.parent, page.parent.parent, world.home):
        assert "can read" in world.call("Grep", pattern="x", path=str(folder)), folder


@pytest.mark.parametrize("part", [slice(1), slice(1, None)])
def test_where_the_machines_page_really_lies(world, monkeypatch, part):
    keys = am._keys
    monkeypatch.setattr(am, "_keys", lambda folder: keys(folder)[part])
    way, store = linked(world, ".claude/atrio", "LOCAL.md")
    (store / "settings.json").write_text("KEY")
    for name in ("LOCAL.md", "settings.json"):
        for path in (way / name, store / name):
            assert "keys or logins" in world.call("Read", file_path=str(path)), path
    assert "can read" in world.call("Grep", pattern="KEY", path=str(store))


def test_a_link_below_the_harness_own_folder(world):
    way, store = linked(world, ".claude/atrio/backup", "LOCAL.md")
    assert "keys or logins" in world.call("Read", file_path=str(way / "LOCAL.md"))
    assert "can read" in world.call("Grep", pattern="KEY", path=str(way))


def test_a_folder_that_cannot_be_asked_for_its_identity(world, monkeypatch):
    assert am._keys(str(world.home / "gone")) == [am._fold(str(world.home / "gone"))]
    monkeypatch.setattr(am.os, "stat", lambda path: os.stat_result((0,) * 10))
    assert len(am._keys(str(world.home))) == 1  # a drive without identities


def test_the_readers_borders_under_every_name(world, tmp_path):
    (world.project / "x.md").write_text("x")
    assert world.reader("Read", file_path=str(world.project / "x.md")) is None
    link(world.project, tmp_path / "way")  # into the project, by a name outside of it
    assert "closed to the reader" in world.reader("Read", file_path=str(tmp_path / "way" / "x.md"))
    assert "closed to the reader" in world.reader("Grep", pattern="x", path=str(tmp_path / "way"))
    link(tmp_path / "way", world.project / "round")  # out of the project and back
    assert "closed to the reader" in world.reader("Read", file_path=str(world.project / "round" / "x.md"))


def test_a_summary_is_a_plain_file(world):
    place = world.papers / "Executive summary 9.md"
    place.mkdir()
    (place / "Meeting notes 9.md").write_text("said")
    for tool in ("Grep", "Glob"):
        assert "closed to the reader" in world.reader(tool, pattern="*", path=str(place))
    twice = world.papers / "Executive summary 8.md"
    os.link(world.notes, twice)
    assert "closed to the reader" in world.reader("Read", file_path=str(twice))
    assert "closed to the reader" in world.reader("Read", file_path=str(world.papers / "Executive summary 7.md"))
    linked_to = world.papers / "Executive summary 6.md"
    link(world.project, linked_to)
    assert "closed to the reader" in world.reader("Grep", pattern="x", path=str(linked_to))


def test_papers_under_every_name(world, tmp_path):
    link(world.papers, tmp_path / "way")
    assert "outside the papers" in world.write(tmp_path / "way" / "x.md")
    link(tmp_path / "way", world.papers / "round")
    assert "outside the papers" in world.write(world.papers / "round" / "x.md")
    (world.papers / "plain").mkdir()
    link(world.papers / "plain", world.papers / ".claude")
    assert "as its own" in world.write(world.papers / ".claude" / "x.md")
    link(world.papers / "plain", world.papers / "other")
    assert world.write(world.papers / "other" / "x.md") is None


# --- copies of a closed name ---

def test_what_a_copy_adds_to_a_name(world):
    closed = (".env-local", ".env_prod", "prod.env.bak", "my.pem.bak", "credentials.json.bak", ".git-credentials.bak",
              ".netrc~", "server.key.old", "my.pem.bak2", "a.p12.orig", "token.json.save", "secrets.yaml.20261225",
              "credentials - Copy (2).json", "credentials-prod.json", "secrets (1).toml", "id.pfx.backup", "a.jks.copy",
              "token.json.tmp", "token.json.temp", ".netrc.swp", "MY.PEM.BAK", ".netrc_old.bak~", "_netrc-2",
              ".env copy", "server.key copy 2", ".netrc copy", ".env copy 12.bak", "credentials copy.json", ".ssh copy/x",
              "credentials copy 2.json", ".ENV Copy",
              ".ssh-old/config", ".aws.bak/x", ".docker/config.json.bak", ".docker/config-old.json")
    for name in closed:
        assert "keys or logins" in world.call("Read", file_path=str(world.project / name)), name
    for name in ("credentials.py", "secrets_manager.py", "credentials-form.ts", "env.md", "door_old.py", "keys.bak",
                 "my-env", "config.json.bak", "a.pem.md", "token_test.go", "_-_", "~x", "a__b", "(1).md",
                 "door copy.py", "env copy", "copy", ".envcopy", ".env copyright"):
        assert world.call("Read", file_path=str(world.project / name)) is None, name
    (world.project / "deep").mkdir()
    (world.project / "deep" / ".env-local").write_text("KEY")
    assert ".env-local" in world.call("Grep", pattern="KEY", path=str(world.project))


# --- an organisation's settings that leave out the folder's own ---

@pytest.mark.parametrize("given, key", [
    ({"allowManagedPermissionRulesOnly": True}, "allowManagedPermissionRulesOnly"),
    ({"allowManagedHooksOnly": True}, "allowManagedHooksOnly"),
    ({"strictPluginOnlyCustomization": True}, "strictPluginOnlyCustomization"),
    ({"strictPluginOnlyCustomization": ["mcp", "hooks"]}, "strictPluginOnlyCustomization"),
    ({"strictPluginOnlyCustomization": ["agents"]}, "strictPluginOnlyCustomization"),
    ({"strictPluginOnlyCustomization": "new"}, "strictPluginOnlyCustomization"),
    ({"policyHelper": {"path": "/x"}}, "policyHelper"),
    ({"disableAllHooks": True}, "disableAllHooks"),
    ({"crossSessionInbound": "accept"}, "crossSessionInbound"),
    ({"settings": {"allowManagedHooksOnly": True}}, "allowManagedHooksOnly"),
    ({"allowManagedPermissionRulesOnly": False, "allowManagedHooksOnly": False, "disableAllHooks": False,
      "strictPluginOnlyCustomization": ["skills", "mcp"], "allowManagedMcpServersOnly": True,
      "permissions": {"deny": ["Bash"]}, "hooks": {}, "settings": None}, None)])
def test_an_organisations_key_that_leaves_the_folders_rules_out(world, given, key):
    world.organisation.mkdir()
    (world.organisation / "managed-settings.json").write_text(json.dumps(given))
    first, _ = world.start()
    if key:
        assert first.startswith(am.NOT_TIED) and "the key %s," % key in first
    else:
        assert first == am.TIED


# --- what waits on the CEO's page ---

UNREAD = "holds text that is no bullet"


@pytest.mark.parametrize("part, words, other", [
    ("- the blue door, without a number\n", ["- the blue door, without a number"], False),
    ("* **CEO-3**: x\n+ y\n1. z\n2) w\n", ["- CEO-3: x", "- y", "- z", "- w"], False),
    ("- a\n  and more\n\tof it\n\t- b below\n", ["- a and more of it", "- b below"], False),
    ("| CEO-3 | a door |\n", [], True), ("### CEO-3\n", [], True), ("**CEO-3**: a door\n", [], True),
    ("Nothing waits.\n", [], True), ("-\n", [], True), ("  set in, below nothing\n", [], True),
    ("- a\n\nAnswered: b\n", ["- a"], True),
    ("\n## Decisions waiting for spring\n\n- c\n", ["- c"], False), ("\n \n", [], False)])
def test_every_bullet_is_listed_and_other_text_is_said_to_be_there(world, part, words, other):
    (world.project / "board" / "BOARD.md").write_text("# Board\n\n## Decisions waiting\n" + part + "\n## Risks\n\n- r\n")
    first, text = world.start()
    assert first == am.TIED and [n for n in text.splitlines() if n.startswith("- ")] == words
    assert (UNREAD in text) == other and ("No decision waits" in text) == (not words and not other)


# --- other kinds of repository, and an empty file ---

@pytest.mark.parametrize("name", [".hg", ".svn", ".jj"])
def test_a_place_in_another_kind_of_repository(world, tmp_path, name):
    (tmp_path / "other" / name).mkdir(parents=True)
    with pytest.raises(am.Refuse, match="outside every repository"):
        am.open_folder(str(world.project), str(tmp_path / "other" / "m"))


def test_an_empty_file_of_another_hand_stays(world, tmp_path):
    theirs = tmp_path / "theirs"
    theirs.mkdir()
    (theirs / "tmpabcdefgh").write_bytes(b"")
    with pytest.raises(am.Refuse, match="no mark says"):
        am.open_folder(str(world.project), str(theirs))
    assert (theirs / "tmpabcdefgh").exists()


def keep_records(world, records):
    place = world.project / ".claude" / "atrio.json"
    place.parent.mkdir(exist_ok=True)
    place.write_text(json.dumps({"paths": {n: [] for n in atrio_paths.CLASSES}, "records": records}), encoding="utf-8")


def test_the_board_is_the_projects_own(world):
    (world.project / "board").rename(world.project / "journal")
    (world.project / "board").mkdir()
    (world.project / "board" / "BOARD.md").write_text("## Decisions waiting\n\n- CEO-99: another board\n")
    keep_records(world, {"path": "journal"})
    first, text = world.start()
    assert first.startswith(am.NOT_TIED) and "CLAUDE.md is not as it is written" in first  # written for `board`
    am.open_folder(str(world.project), str(world.folder))
    first, text = world.start()
    assert first == am.TIED and "CEO-7" in text and "CEO-99" not in text
    pages = [(world.folder / name).read_text(encoding="utf-8")
             for name in ("CLAUDE.md", ".claude/agents/%s.md" % am.READER)]
    assert all("`journal/PROJECT.md`" in page for page in pages) and "`journal/BOARD.md`" in pages[0]
    for damage in (lambda page: page.write_text("## Decisions waiting\n"), lambda page: page.unlink(),
                   lambda page: page.write_text("## Decisions waiting\n\nwords\n")):
        damage(world.project / "journal" / "BOARD.md")
        pages.append(world.start()[1])
        assert "journal/BOARD.md" in pages[-1]
    assert not any("board/" in page for page in [text, *pages])


@pytest.mark.parametrize("path", ["board", "docs/journal"])
@pytest.mark.parametrize("in_board, at_root", [(True, False), (False, True), (True, True), (False, False)])
def test_the_ceos_page_is_found_where_the_other_programs_find_it(world, path, in_board, at_root):
    (world.project / "board").rename(world.project / "kept")
    (world.project / path).mkdir(parents=True)
    keep_records(world, {"path": path})
    for there, place, n in ((in_board, world.project / path, 1), (at_root, world.project, 2)):
        if there:
            (place / "BOARD.md").write_text("## Decisions waiting\n\n- CEO-%d: a door?\n" % n, encoding="utf-8")
    page = path + "/BOARD.md" if in_board else "BOARD.md" if at_root else None
    assert am._page(str(world.project), path) == page == atrio_asks._page_rel(str(world.project))
    am.open_folder(str(world.project), str(world.folder))
    assert "(`%s/BOARD.md`, or `BOARD.md` at the project's root" % path in (world.folder / "CLAUDE.md").read_text(
        encoding="utf-8")
    first, text = world.start()
    assert first == am.TIED
    if page:
        assert "CEO's page (%s)" % page in text
        assert ("CEO-1:" in text, "CEO-2:" in text) == (in_board, at_root and not in_board)
        assert world.call("Read", file_path=str(world.project / page)) is None
    else:
        assert "(%s/BOARD.md, or BOARD.md at the project's root)" % path in text and "cannot see what waits" in text


def test_a_folder_with_the_pages_name_is_no_page(world):
    page = world.project / "board" / "BOARD.md"
    page.rename(world.project / "BOARD.md")
    page.mkdir()
    assert am._page(str(world.project), "board") == "BOARD.md" == atrio_asks._page_rel(str(world.project))
    assert "CEO-7" in world.start()[1]


def test_every_sentence_names_the_page_at_the_root(world):
    page = world.project / "BOARD.md"
    (world.project / "board" / "BOARD.md").rename(page)
    assert world.start()[0] == am.TIED  # a page that moves unties no hands: the folder's own page names both places
    for text, word in ((BOARD, "These decisions wait on the CEO's page (BOARD.md)"), ("# Board\n", "(BOARD.md) or its part"),
                       ("## Decisions waiting\n", "No decision waits on the CEO's page (BOARD.md)"),
                       ("## Decisions waiting\n\nwords\n", 'The part "Decisions waiting" of BOARD.md holds text')):
        page.write_text(text, encoding="utf-8")
        said = world.start()[1]
        assert word in said and "board/BOARD.md" not in said


def test_a_page_in_the_board_that_cannot_be_read_does_not_give_way_to_the_one_at_the_root(world):
    (world.project / "BOARD.md").write_text("## Decisions waiting\n\n- CEO-2: an old one\n", encoding="utf-8")
    (world.project / "board" / "BOARD.md").write_bytes(b"\xff\xfe")
    text = world.start()[1]
    assert "(board/BOARD.md)" in text and "cannot see what waits" in text and "CEO-2" not in text


@pytest.mark.parametrize("records, word", [
    ({"path": "journal", "branch": "records"}, "on the branch records"), ({"path": "../journal"}, "plain folder"),
    ("journal", "plain folder"),
])
def test_records_it_cannot_follow_are_no_meeting(world, tmp_path, records, word):
    keep_records(world, records)
    with pytest.raises(am.Refuse, match=word):
        am.open_folder(str(world.project), str(tmp_path / "other"))
    assert not (tmp_path / "other").exists()
    first, _ = world.start()
    assert first.startswith(am.NOT_TIED) and word in first


def test_a_config_that_cannot_be_read_is_no_meeting(world):
    keep_records(world, {"path": "board"})
    config = world.project / ".claude" / "atrio.json"
    config.write_bytes(b"\xef\xbb\xbf" + config.read_bytes())
    assert world.start()[0] == am.TIED
    config.write_text("{")
    assert world.start()[0].startswith(am.NOT_TIED)
    with pytest.raises(am.Refuse, match="atrio.json"):
        am.open_folder(str(world.project), str(world.folder))


@pytest.mark.parametrize("records", [
    {"path": p} for p in ("board", "journal", "docs/journal", "my board", ".board", "a-b_c.d", "", "/", "/a", "a/", "a//b",
                          ".", "..", "a/../b", "a.", "a ", "a/b.", "a\\b", "C:/a", "a*", "a?", "a[b]", "{a}", "a~1", "a\n",
                          "a\tb", "b\u00f6rd", "a|b", 'a"b', "<a>", "a\x7f", 7, None, ["board"])
] + [{}, [], None, "board", {"path": "board", "more": 1}])
def test_it_reads_the_place_as_the_other_programs_do(world, records):
    keep_records(world, records)
    try:
        expected = atrio_paths.records_place(atrio_paths.load_config(str(world.project / ".claude" / "atrio.json")))[1]
    except atrio_paths.ConfigError:
        with pytest.raises(am.Refuse):
            am._board(str(world.project))
    else:
        assert am._board(str(world.project)) == expected
