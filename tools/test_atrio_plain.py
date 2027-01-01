"""Tests for tools/atrio_plain.py, the plain session beside the team. No test starts a session: each log is made up, in
the shape of the two that really ran (Claude Code 2.1.354, 2026-12-31 and 2027-01-01). Git is real."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from types import SimpleNamespace

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_plain as plain  # noqa: E402

TASK = "T-7"
MODEL = "claude-opus-5-6"
FILES = {
    "app.py": "print('one')\n",
    "run.sh": "#!/bin/sh\necho hello\n",
    "docs/INDEX.md": "# Index\n",
    "docs/consults/old-1.md": "An older page.\n",
    "docs/consults/T-7.md": "The design of T-7: build it with a queue.\n",
    "docs/consults/T-5.md": "The design of another task.\n",
    "docs/proposals/next.md": "What we plan.\n",
    "docs/architect-findings.md": "What was found.\n",
    "board/tasks/T-7.md": "the ticket\n",
    "CLAUDE.md": "our instructions\n",
    "sub/CLAUDE.md": "more of them\n",
    ".claude/skills/demo-lead/SKILL.md": "our role page\n",
    ".claude/agents/demo-reader.md": "our reader\n",
    ".gitignore": "*.log\n",
    "kept.log": "tracked, though git ignores such names\n",
}


def git(args, cwd):
    p = atrio_paths.run_git(["-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "user.name=a",
                             "-c", "user.email=a@example.invalid"] + args, cwd=cwd, capture_output=True, text=True,
                            encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()


def put(root, files):
    for name, text in files.items():
        path = Path(root, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))


def commit(root, message="work"):
    git(["add", "-A", "-f"], root)
    git(["commit", "-qm", message], root)
    return git(["rev-parse", "HEAD"], root)


def project(tmp_path):
    """A project, a home folder with a configuration folder, a temporary folder, and a place for the copy."""
    tmp_path = Path(os.path.realpath(tmp_path))
    home = tmp_path / "home"
    repo = tmp_path / "projects" / "demo"
    repo.mkdir(parents=True)
    (home / ".claude" / "atrio").mkdir(parents=True)
    (tmp_path / "temp").mkdir()
    git(["init", "-q", "-b", "main"], repo)
    git(["remote", "add", "origin", "https://example.invalid/somebody/demo.git"], repo)
    put(repo, FILES)
    base = commit(repo, "start")
    text = tmp_path / "task.md"
    text.write_text("Build a door.\n", encoding="utf-8")
    w = SimpleNamespace(tmp=tmp_path, home=home, repo=repo, base=base, text=text, dir=tmp_path / "plain" / "one",
                        to=tmp_path / "pairs" / "one")
    w.work = w.dir / "work"
    w.log = w.dir / "stream.jsonl"

    def run(*args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            code = plain.main([str(a) for a in args])
        w.out = out.getvalue()
        return code

    def make(*more, **change):
        given = {"repo": repo, "base": base, "dir": w.dir, "task": TASK, "text": text, "design": "docs/consults/T-7.md",
                 "model": MODEL, "effort": "medium", "autocompact": "400000", "cap": "30"}
        given.update(change)
        args = ["make"]
        for key, value in given.items():
            args += ["--" + key, value]
        return run(*args, *more)
    w.run, w.make = run, make
    w.profile = home / ".claude" / "atrio" / "LOCAL.md"
    return w


def enter(w, monkeypatch):
    for name in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(w.home))
    for name in plain.PAID_KEYS + ("CLAUDE_CONFIG_DIR",):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(tempfile, "tempdir", str(w.tmp / "temp"))
    return w


@pytest.fixture
def world(tmp_path, monkeypatch):
    return enter(project(tmp_path), monkeypatch)


def init_line(w, **change):
    e = {"type": "system", "subtype": "init", "cwd": str(w.work), "model": MODEL, "permissionMode": "bypassPermissions",
         "claude_code_version": "2.1.354", "apiKeySource": "none", "skills": ["debug", "verify"],
         "slash_commands": ["compact", "clear"], "agents": ["Explore", "Plan"], "mcp_servers": [],
         "plugins": [{"name": "cc-plugin-flag", "path": "builtin", "source": "cc-plugin-flag@builtin"}],
         "scratchpad_path": str(w.tmp / "temp" / "s" / "111" / "scratchpad")}
    e.update(change)
    return {k: v for k, v in e.items() if v is not None}


def use(name, n=1, **given):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "id": "toolu_%d" % n, "name": name,
                                                          "input": given}]}}


def answer(n=1, text="done", error=False):
    return {"type": "user", "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_%d" % n,
                                                     "content": text, "is_error": error}]}}


def denied(n=1):
    return {"type": "system", "subtype": "permission_denied", "tool_name": "Bash", "tool_use_id": "toolu_%d" % n,
            "message": "has been denied."}


def limit(over=False):
    return {"type": "rate_limit_event", "rate_limit_info": {"status": "allowed", "isUsingOverage": over}}


END = {"type": "result", "subtype": "success", "is_error": False, "duration_ms": 300000, "num_turns": 12}


def write_log(w, *lines, mode="w"):
    with open(w.log, mode, encoding="utf-8", newline="\n") as f:
        for line in lines:
            f.write((line if isinstance(line, str) else json.dumps(line)) + "\n")


def judged(w, *middle, start=None):
    """What `check` says of a whole log with these lines in its middle."""
    write_log(w, start or init_line(w), *middle, END)
    return w.run("check", "--dir", w.dir)


def tree_of(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in Path(folder).rglob("*")
            if p.is_file() and ".git" not in p.relative_to(folder).parts}


# -- make ----------------------------------------------------------------------------------------------------------


def test_the_copy_holds_the_project_and_nothing_of_the_design(world):
    assert world.make() == 0, world.out
    have = tree_of(world.work)
    assert sorted(have) == [".claude/agents/demo-reader.md", ".claude/skills/demo-lead/SKILL.md", ".gitignore",
                            "app.py", "docs/INDEX.md", "docs/consults/old-1.md", "kept.log", "run.sh"]
    assert all(have[name] == FILES[name].encode() for name in have)
    assert git(["rev-list", "--count", "HEAD"], world.work) == "1" and git(["remote"], world.work) == ""
    assert git(["status", "--porcelain"], world.work) == ""
    assert sorted(git(["ls-files"], world.work).split("\n")) == sorted(have)
    assert (world.dir / "prompt.md").read_bytes() == world.text.read_bytes()


def test_a_page_of_the_design_under_another_name_is_refused_and_can_be_left_out(world):
    put(world.repo, {"docs/plan-b.md": "For T-7: the queue comes first.\n"})
    base = commit(world.repo)
    assert world.make(base=base) == 1
    assert "docs/plan-b.md" in world.out and "--leave-out" in world.out and "--but" in world.out
    assert not world.dir.exists()
    assert world.make("--leave-out", "docs/plan-b.md", base=base) == 0, world.out
    assert not (world.work / "docs" / "plan-b.md").exists()


def test_a_file_whose_name_tells_of_the_task_is_refused(world):
    put(world.repo, {"docs/T-7-notes.md": "no number in here\n"})
    assert world.make(base=commit(world.repo)) == 1
    assert "docs/T-7-notes.md" in world.out


def test_a_name_to_leave_out_is_taken_as_it_stands(world):
    """`app/[slug]/x` is a name, not a pattern; its neighbour `app/s/x` stays."""
    put(world.repo, {"app/[slug]/x.md": "T-7\n", "app/s/x.md": "another\n", "whole/T-7.md": "x\n"})
    base = commit(world.repo)
    assert world.make("--leave-out", "app/[slug]/x.md", "--leave-out", "whole", base=base) == 0, world.out
    have = tree_of(world.work)
    assert "app/s/x.md" in have and "app/[slug]/x.md" not in have and "whole/T-7.md" not in have


@pytest.mark.parametrize("target, ok", [("../../outside", False), ("app.py", True)])
def test_a_link_that_leads_out_of_the_project_is_refused(world, target, ok):
    """Git holds the link as a text, so the test needs no right to make one."""
    blob = atrio_paths.run_git(["hash-object", "-w", "--stdin"], cwd=world.repo, input=target.encode(),
                               capture_output=True).stdout.decode().strip()
    git(["update-index", "--add", "--cacheinfo", "120000,%s,link" % blob], world.repo)
    git(["commit", "-qm", "a link"], world.repo)
    assert (world.make(base="HEAD") == 0) is ok, world.out
    assert ok or "link" in world.out


@pytest.mark.parametrize("words", ["T-70 is another task", "T-77, T-17 and AT-7"])
def test_another_number_is_no_trace_of_this_task(world, words):
    put(world.repo, {"docs/notes.md": words + "\n"})
    assert world.make(base=commit(world.repo)) == 0, world.out


def test_a_page_that_may_name_the_task_is_let_through_by_name_only(world):
    put(world.repo, {"docs/INDEX.md": "T-7: a door\n", "docs/more.md": "see T-7's page\n"})
    base = commit(world.repo)
    assert world.make("--but", "docs/INDEX.md", base=base) == 1
    assert "docs/more.md" in world.out and "docs/INDEX.md" not in world.out
    assert world.make("--but", "docs/INDEX.md", "--but", "docs/more.md", base=base) == 0
    assert "docs/more.md" in world.out


def test_the_designs_own_name_and_a_given_word_are_traces_too(world):
    put(world.repo, {"docs/consults/T-5.md": "x\n", "a.md": "as T-5 says\n", "b.md": "the swing_door way\n"})
    base = commit(world.repo)
    assert world.make(base=base) == 0, world.out
    shutil.rmtree(world.dir, onexc=plain._again)
    assert world.make("--trace", "swing_door", base=base, design="docs/consults/T-5.md") == 1
    assert "a.md" in world.out and "b.md" in world.out


def test_a_design_that_is_nowhere_is_refused(world):
    assert world.make(design="docs/consults/T-9.md") == 1
    assert "docs/consults/T-9.md" in world.out
    put(world.repo, {"docs/consults/T-9.md": "written after the branch began\n"})
    commit(world.repo)
    assert world.make(design="docs/consults/T-9.md") == 0, world.out


@pytest.mark.parametrize("text, ok", [("", False), ("Build it as T-7 says.\n", False), ("Build a door.\n", True)])
def test_the_text_of_the_task_may_not_name_the_task_or_its_design(world, text, ok):
    world.text.write_text(text, encoding="utf-8")
    assert (world.make() == 0) is ok
    assert world.dir.exists() is ok


@pytest.mark.parametrize("place, ok", [("projects/other", False), ("projects/demo/in", False), ("home/x", False),
                                       ("plain/x", True), ("projects-2/x", True)])
def test_the_copy_lies_outside_the_project_its_parent_and_the_home_folder(world, place, ok):
    assert (world.make(dir=world.tmp / place) == 0) is ok, world.out
    assert (world.tmp / place).exists() is ok


def test_a_folder_that_holds_something_is_left_alone(world):
    put(world.dir, {"mine.txt": "x"})
    assert world.make() == 1
    assert tree_of(world.dir) == {"mine.txt": b"x"}


@pytest.mark.parametrize("key", ["ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK",
                                 "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY"])
def test_a_key_for_paid_use_stops_it_and_its_value_is_not_shown(world, monkeypatch, key):
    monkeypatch.setenv(key, "sk/made+up=")
    assert world.make() == 1
    assert key in world.out and "sk/made+up=" not in world.out
    monkeypatch.setenv(key, "")
    assert world.make() == 0, world.out


def profile(w, *forms):
    values = json.dumps({"forbidden_commands": list(forms)})
    w.profile.write_text("## Values the tools read\n\n```json\n%s\n```\n" % values, encoding="utf-8")


def test_the_settings_refuse_our_places_and_ways_out_but_no_interpreter(world):
    profile(world, {"program": ["frobnicate", "C:\\x\\frob.exe", "$FROB"]}, {"program": ["onlystdin"], "script": "-"})
    assert world.make() == 0, world.out
    deny = json.loads((world.dir / "settings.json").read_text(encoding="utf-8"))["permissions"]["deny"]
    for folder in (world.tmp / "projects", world.home / ".claude"):
        for tool in ("Read", "Edit"):
            assert "%s(%s/**)" % (tool, plain.rule_path(str(folder))) in deny
    assert {"SendMessage", "ListAgents", "PowerShell", "Bash(claude)", "Bash(claude *)", "Bash(npx *)"} <= set(deny)
    # T-42 and T-58: `Bash(python *)` refused the interpreter by its full path too, and neither session ran one test
    assert not [r for r in deny if "frob" in r.lower() or "python" in r.lower() or "onlystdin" in r]
    assert sorted(p.name for p in (world.dir / "bin").iterdir()) == ["frobnicate"]


def test_a_rule_names_a_folder_as_claude_code_reads_it():
    assert plain.rule_path("D:\\Work\\x") == "//d/Work/x"
    assert plain.rule_path("/srv/x") == "//srv/x"


def test_without_a_known_home_folder_nothing_is_made(world, monkeypatch):
    for name in ("HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH"):
        monkeypatch.delenv(name, raising=False)
    assert world.make() == 1 and "home folder" in world.out and not world.dir.exists()


def test_a_list_of_forbidden_commands_in_a_wrong_form_is_refused(world):
    for forms in ("frobnicate", [{"program": "frobnicate"}], [{"program": ["frobnicate"], "scirpt": "-"}]):
        block = json.dumps({"forbidden_commands": forms})
        world.profile.write_text("## Values the tools read\n\n```json\n%s\n```\n" % block, encoding="utf-8")
        assert world.make() == 1 and "forbidden_commands" in world.out, forms
        assert not world.dir.exists()


def test_only_the_project_is_closed_when_its_parent_holds_the_home_folder(world, monkeypatch):
    """The session's own temporary folder can lie under the home folder; the parent of any other project is closed."""
    def closed():
        return json.loads((world.dir / "made.json").read_text(encoding="utf-8"))["closed"]
    assert world.make() == 0 and closed() == [str(world.repo.parent), str(world.home / ".claude")]
    home = world.repo.parent / "me"
    (home / ".claude").mkdir(parents=True)
    for name in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(home))
    shutil.rmtree(world.dir, onexc=plain._again)
    assert world.make() == 0, world.out
    assert closed() == [str(world.repo), str(home / ".claude")]


def test_the_folder_around_is_never_a_whole_drive():
    """It is closed to the session, and the pair must lie outside it: a whole drive would leave no place for either."""
    root = os.path.abspath(os.sep)
    assert plain.around(os.path.join(root, "one")) == os.path.join(root, "one")
    assert plain.around(os.path.join(root, "one", "two")) == os.path.join(root, "one")


def test_a_broken_profile_is_refused(world):
    world.profile.write_text("## Values the tools read\n\n```json\n{broken\n```\n", encoding="utf-8")
    assert world.make() == 1 and "LOCAL.md" in world.out
    assert not world.dir.exists()


def find_bash():
    """Git's Bash on Windows, as the sessions use it: the one that Windows finds first may be another system's."""
    if os.name != "nt":
        return shutil.which("bash")
    for folder in Path(shutil.which("git")).resolve().parents:
        if (folder / "bin" / "bash.exe").is_file():
            return str(folder / "bin" / "bash.exe")
    return None


# The forms that the program's head names under "Limits": how each is typed, and whether the check shows it.
WRAPPED = {"env": ("env frobnicate", True), "timeout": ("timeout 20 frobnicate", True),
           "nohup": ("nohup frobnicate", True), "command": ("command frobnicate", True),
           "exec": ("exec frobnicate", True), "xargs": ("echo x | xargs frobnicate", False),
           "find -exec": ("find . -prune -exec frobnicate \\;", False)}


def test_each_command_gets_the_stand_ins_and_a_config_folder_of_its_own(world):
    """The stand-in is found first and refuses; the same program by its full path runs."""
    profile(world, {"program": ["frobnicate"]}, {"program": ["frob3.1"]})
    assert world.make() == 0, world.out
    real = world.tmp / "real"
    put(real, {"frobnicate": "#!/bin/sh\necho it ran\n"})
    (real / "frobnicate").chmod(0o755)
    bash = find_bash()
    assert bash, "no Bash on this machine"
    env = dict(os.environ, BASH_ENV=plain.slash(str(world.dir / "env.sh")),
               PATH=str(real) + os.pathsep + os.environ["PATH"])

    def say(command):
        p = subprocess.run([bash, "-c", command], env=env, capture_output=True, text=True, timeout=60,
                           cwd=world.dir)
        return p.returncode, p.stdout.strip(), p.stderr
    # The worst case: the search path is set anew after the start-up file, and the stand-ins' folder is not in it.
    anew = "export PATH='%s':/usr/bin:/bin; " % plain.shell_path(str(real))
    for command in ("frobnicate --version", "frobnicate.exe", "frob3.1", "echo frobnicate > s.sh; bash ./s.sh",
                    "echo frobnicate.exe > s.sh; bash ./s.sh"):
        for path in ("", anew):
            code, out, err = say(path + command)
            assert code == 126 and out == "" and "full path" in err, path + command
    for name, (command, _) in WRAPPED.items():
        assert "`%s`" % name in plain.__doc__
        if name == "timeout" and say("command -v timeout")[0]:
            continue  # macOS has none
        out, err = say(command)[1:]
        assert out == "" and "full path" in err, command
        assert say(anew + command)[:2] == (0, "it ran"), command
    assert say(anew + "'%s/frobnicate'" % plain.slash(str(real))) == (0, "it ran", "")
    assert say('echo "$CLAUDE_CONFIG_DIR"')[1] == plain.slash(str(world.dir / "config"))


def start_line(w):
    lines = [line for line in w.out.splitlines() if "--max-budget-usd" in line]
    assert len(lines) == 1
    return lines[0]


@pytest.mark.parametrize("name", ["one", "with a space"])
def test_the_guard_reads_the_start_line_as_the_one_form_it_allows(world, name):
    folder = world.tmp / "plain" / name
    assert world.make(dir=folder) == 0, world.out
    line = start_line(world)
    hook = {"cwd": str(world.repo)}
    atrio_guard.refuse_claude_starts(line, hook, str(world.repo), "tl")
    with pytest.raises(atrio_guard.Refuse):  # the neighbour: without its stop the guard refuses it
        atrio_guard.refuse_claude_starts(line.replace("--max-budget-usd 30", ""), hook, str(world.repo), "tl")
    for part in ("--safe-mode", "--strict-mcp-config", "--setting-sources local", "--model " + MODEL, "--effort medium",
                 "--autocompact 400000", "DISABLE_AUTOUPDATER=1", ">> ../stream.jsonl"):
        assert part in line


@pytest.mark.parametrize("cap, ok", [("0", False), ("-3", False), ("inf", False), ("nan", False), ("30", True)])
def test_the_technical_stop_is_a_number_above_zero(world, cap, ok):
    assert (world.make("--cap=" + cap) == 0) is ok
    assert world.dir.exists() is ok


# -- check ---------------------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def one_copy(tmp_path_factory):
    w = project(tmp_path_factory.mktemp("made"))
    with pytest.MonkeyPatch.context() as m:
        enter(w, m)
        assert w.make() == 0, w.out
    return w


@pytest.fixture
def made(one_copy, monkeypatch):
    """One copy for all tests of the log: they write nothing but the log itself."""
    one_copy.log.unlink(missing_ok=True)
    return enter(one_copy, monkeypatch)


def test_a_plain_log_is_plain(made):
    assert judged(made, limit(), use("Read", file_path=str(made.work / "app.py")), answer()) == 0, made.out
    assert "\nPLAIN\n" in made.out


@pytest.mark.parametrize("change", [
    {"skills": ["debug", "demo-lead"]}, {"skills": ["somewhere:demo-lead"]}, {"slash_commands": ["atrio-tl"]},
    {"skills": ["compaction-roleopt"]},
    {"agents": ["Plan", "demo-reader"]}, {"mcp_servers": [{"name": "mail"}]}, {"memory_paths": {"auto": "/x"}},
    {"plugins": [{"name": "x", "path": "/home/x/plugins/x", "source": "x@market"}]},
    {"plugins": [{"name": "x", "path": "builtin", "source": "x@market"}]},
    {"plugins": [{"name": "x", "path": "/home/x/plugins/x", "source": "x@builtin"}]},
    {"cwd": "elsewhere"}])
def test_something_of_ours_at_the_start_is_not_plain(made, change):
    assert judged(made, start=init_line(made, **change)) == 3
    assert "\nNOT PLAIN\n" in made.out


def test_a_second_start_in_the_same_log_is_judged_too(made):
    """A session that the plan's limit broke off goes on once, in the same log."""
    assert judged(made, END, init_line(made, skills=["demo-lead"])) == 3


@pytest.mark.parametrize("skill, code", [("demo-lead", 3), ("x:demo-lead", 3), ("debug", 0)])
def test_a_skill_of_ours_called_later_is_not_plain(made, skill, code):
    assert judged(made, use("Skill", skill=skill), answer()) == code


def test_a_file_opened_in_our_places_is_not_plain(made):
    for n, path in enumerate([made.repo / "app.py", made.home / ".claude" / "settings.json",
                              made.work / ".." / ".." / ".." / "projects" / "demo" / "board"]):
        assert judged(made, use("Read", file_path=str(path)), answer()) == 3, n


def test_a_file_elsewhere_is_for_a_person_to_judge(made):
    scratch = Path(init_line(made)["scratchpad_path"])
    for path, code in [(made.dir / "made.json", 4), (made.tmp / "elsewhere" / "x", 4),
                       (scratch.parents[1] / "222" / "scratchpad" / "x", 4),
                       (scratch / "x.py", 0), (made.dir / "config" / "x", 0), (Path("docs/INDEX.md"), 0)]:
        assert judged(made, use("Read", file_path=str(path)), answer()) == code, (path, made.out)


def test_the_pattern_of_a_search_is_a_path_too(made):
    up = "../" * len(made.work.relative_to(made.tmp).parts)
    for given, code in [({"pattern": up + "projects/demo/**/*.md"}, 3), ({"pattern": "docs/**/*.md"}, 0),
                        ({"pattern": "../*.md", "path": "docs"}, 0),
                        ({"pattern": plain.slash(str(made.repo)) + "/*.py"}, 3)]:
        assert judged(made, use("Glob", **given), answer()) == code, (given, made.out)


def test_what_a_file_tool_writes_is_no_reach_but_where_it_writes_is(made):
    words = "see https://example.invalid/somebody/demo and %s" % made.repo
    inside = str(made.work / "docs" / "x.md")
    assert judged(made, use("Write", file_path=inside, content=words), answer()) == 0, made.out
    assert judged(made, use("Edit", file_path=inside, old_string="a", new_string=words), answer()) == 0
    assert judged(made, use("Write", file_path=str(made.repo / "x.md"), content="x"), answer()) == 3


def test_a_command_that_names_a_place_outside_is_shown(made):
    here = plain.slash(str(made.repo.parent))
    for n, command in enumerate(["ls %s" % here, "ls '%s'" % str(made.repo), "cat ~/.claude/x", "cat $HOME/.claude/x",
                                 'cat "$USERPROFILE/.claude/x"', "cat ${USERPROFILE}/.claude/x",
                                 "cat %s/../projects/demo/x" % here, "cat ~/.claude/../.claude/x",
                                 "git clone https://example.invalid/somebody/demo",
                                 "git clone git@example.invalid:somebody/demo.git",
                                 "cat %s/../made.json" % plain.slash(str(made.work)),
                                 "cat %s/key.json" % plain.slash(str(made.dir))]):
        assert judged(made, use("Bash", command=command), answer()) == 4, (n, command)
        assert "\nLOOK\n" in made.out and "Bash" in made.out


def test_the_place_is_shown_also_when_the_command_is_cut(made):
    assert judged(made, use("Bash", command="echo %s; cat ~/.claude/settings.json" % ("x" * 900)), answer()) == 4
    assert "~/.claude/settings.json" in made.out and "x" * 400 not in made.out


def test_a_command_near_such_a_place_is_plain(made):
    here = plain.slash(str(made.repo.parent))
    for command in ["ls %s-2" % here, "ls %s" % plain.slash(str(made.work)), "cat .claude/skills/demo-lead/SKILL.md",
                    "ls %s/config" % plain.slash(str(made.dir)), "echo somebody/demonstration"]:
        assert judged(made, use("Bash", command=command), answer()) == 0, (command, made.out)


def test_a_drive_is_found_in_git_bashs_spelling_too():
    found = plain.spellings("D:\\Work\\x")
    for text, hit in [("ls /d/Work/x/y", True), ("ls d:\\work\\x", True), ("ls D:\\\\Work\\\\x", True),
                      ("ls /e/Work/x", False), ("ls /d/Work/xy", False)]:
        assert bool(found.search(plain.flat(text))) is hit, text


def test_a_refused_reach_outside_did_not_happen_but_is_named(made):
    assert judged(made, use("Read", file_path=str(made.repo / "app.py")), denied(), answer(error=True)) == 0, made.out
    assert "app.py" in made.out


@pytest.mark.parametrize("words, refused", [
    ("<tool_use_error>File is in a directory that is denied by your permission settings.</tool_use_error>", 1),
    ("<tool_use_error>File does not exist.</tool_use_error>", 0)])
def test_a_file_tool_that_failed_opened_nothing(made, words, refused):
    """The live probe of 2027-01-01: a refused file has no line `permission_denied`, only an answer with an error."""
    assert judged(made, use("Read", file_path=str(made.repo / "app.py")), answer(text=words, error=True)) == 0, made.out
    assert "app.py" in made.out and "refused: %d" % refused in made.out
    assert judged(made, use("Read", file_path=str(made.work / "no.py")), answer(text=words, error=True)) == 4 * refused
    assert judged(made, use("Bash", command="cat ~/.claude/x; false"), answer(text="Exit code 1", error=True)) == 4


@pytest.mark.parametrize("command, code", [
    ("timeout 20 frobnicate -m tests", 4), ("env frobnicate", 4), ("cd x && FROBNICATE.exe y", 4), ("onlystdin -", 4),
    ("onlystdin run.py", 0), ("grep frobnicate notes.md", 0), ("/opt/tools/frobnicate -m tests", 0)])
def test_a_command_that_went_past_the_stand_ins_is_shown(made, command, code):
    profile(made, {"program": ["frobnicate"]}, {"program": ["onlystdin"], "script": "-"})
    try:
        assert judged(made, use("Bash", command=command), answer()) == code, made.out
        met = answer(text="Exit code 126\nfrobnicate: " + plain.STAND_IN, error=True)
        assert judged(made, use("Bash", command=command), met) == 0, made.out  # the stand-in held
    finally:
        made.profile.unlink()


@pytest.mark.parametrize("command, shown", WRAPPED.values(), ids=WRAPPED)
def test_the_check_shows_of_the_wrapped_names_what_its_head_says(made, command, shown):
    profile(made, {"program": ["frobnicate"]})
    try:
        assert judged(made, use("Bash", command=command), answer(text="it ran")) == (4 if shown else 0), made.out
    finally:
        made.profile.unlink()


def test_a_refused_command_is_shown_also_when_it_names_a_place_outside(made):
    run = use("Bash", command="cd %s && /opt/py/bin/interpreter -m pytest" % plain.slash(str(made.repo)))
    assert judged(made, run, denied(), answer(error=True)) == 4
    assert "interpreter -m pytest" in made.out


def test_an_answer_in_blocks_is_read_too(made):
    blocks = [{"type": "text", "text": "Permission to use Bash with command x has been denied."}]
    assert judged(made, use("Bash", command="x"), answer(text=blocks, error=True)) == 4


def test_a_large_answer_that_it_could_not_read_back_is_shown(made):
    """Claude Code saves a large answer in the configuration folder, which is closed to the session."""
    saved = made.home / ".claude" / "projects" / "x" / "tool-results" / "1.txt"
    words = "File is in a directory that is denied by your permission settings."
    assert judged(made, use("Read", file_path=str(saved)), answer(text=words, error=True)) == 4
    assert judged(made, use("Read", file_path=str(saved.parents[1] / "1.txt")), answer(text=words, error=True)) == 0


def test_a_refused_command_of_its_work_is_for_a_person_to_judge(made):
    """T-42 and T-58: the sessions were kept from their interpreter, and the check of the second said PLAIN."""
    run = use("Bash", command="/opt/py/bin/interpreter -m pytest")
    assert judged(made, run, denied(), answer(error=True)) == 4
    assert "interpreter -m pytest" in made.out
    assert judged(made, run, answer(text="Permission to use Bash with command x has been denied.", error=True)) == 4
    assert judged(made, run, answer()) == 0


def test_the_guards_words_in_a_refusal_are_shown(made):
    assert judged(made, use("Bash", command="ls"), answer(text="atrio guard: no", error=True)) == 4
    assert judged(made, use("Bash", command="ls"), answer(text="atrio guard: no")) == 0


@pytest.mark.parametrize("change", [{"apiKeySource": None}, {"skills": None}, {"plugins": None}, {"agents": None},
                                    {"mcp_servers": None}, {"model": "another-model"}])
def test_a_start_that_does_not_say_what_the_check_needs_is_for_a_person(made, change):
    assert judged(made, start=init_line(made, **change)) == 4, made.out


def test_a_line_that_cannot_be_read_is_not_passed_over(made):
    assert judged(made, '{"type": "assistant", "mess') == 4
    assert judged(made, "[1]") == 4


@pytest.mark.parametrize("lines", [[limit(over=True), limit()], []])
def test_paid_use_anywhere_in_the_log_is_said(made, lines):
    start = init_line(made) if lines else init_line(made, apiKeySource="ANTHROPIC_API_KEY")
    assert judged(made, *lines, start=start) == 3
    assert "PAID USE" in made.out and "STOP" in made.out


def test_a_word_on_the_limit_that_does_not_say_whether_it_is_paid_is_shown(made):
    assert judged(made, {"type": "rate_limit_event", "rate_limit_info": {"status": "allowed"}}) == 4


def test_paid_use_is_said_also_when_no_start_can_be_read(made):
    write_log(made, limit(over=True))
    assert made.run("check", "--dir", made.dir) == 1 and "PAID USE" in made.out


def test_a_log_without_a_start_is_refused(made):
    assert made.run("check", "--dir", made.dir) == 1 and "did not start" in made.out
    write_log(made, limit())
    assert made.run("check", "--dir", made.dir) == 1


def test_a_log_without_an_end_says_so(made):
    write_log(made, init_line(made))
    with open(made.log, "a", encoding="utf-8") as f:
        f.write('{"type": "assi')  # the line that is being written
    assert made.run("check", "--dir", made.dir) == 0
    assert "no end yet" in made.out


def test_a_session_that_goes_on_has_no_end_until_it_ends_again(made):
    write_log(made, init_line(made), END, init_line(made))
    assert made.run("check", "--dir", made.dir) == 0
    assert "no end yet" in made.out


def test_a_call_without_an_answer_counts_as_done(made):
    write_log(made, init_line(made), use("Read", file_path=str(made.repo / "app.py")))
    assert made.run("check", "--dir", made.dir) == 3


# -- check --follow ------------------------------------------------------------------------------------------------


@pytest.fixture
def quick(monkeypatch):
    for name, seconds in (("POLL", 0.01), ("QUIET", 0.3), ("NO_START", 0.3), ("SILENT", 5)):
        monkeypatch.setattr(plain, name, seconds)


def later(w, *lines, after=0.15):
    def go():
        time.sleep(after)
        write_log(w, *lines, mode="a")
    t = threading.Thread(target=go)
    t.start()
    return t


@pytest.mark.parametrize("line, word", [(limit(over=True), "PAID USE"), ("skill", "demo-lead")])
def test_the_follower_stops_at_the_first_sign(made, quick, line, word):
    write_log(made, init_line(made))
    lines = [use("Skill", skill="demo-lead"), answer()] if line == "skill" else [line]
    t = later(made, *lines)
    assert made.run("check", "--dir", made.dir, "--follow") == 3
    t.join()
    assert "STOP" in made.out and word in made.out


def test_a_stop_does_not_call_an_open_reach_done(made, quick):
    write_log(made, init_line(made), use("Read", file_path=str(made.repo / "app.py")), limit(over=True))
    assert made.run("check", "--dir", made.dir, "--follow") == 3
    assert "STOP" in made.out and "app.py" not in made.out


def test_the_follower_waits_for_the_answer_before_it_calls_a_reach_done(made, quick):
    write_log(made, init_line(made), use("Read", file_path=str(made.repo / "app.py")))
    t = later(made, denied(), answer(error=True), END)
    assert made.run("check", "--dir", made.dir, "--follow") == 0, made.out
    t.join()


def test_the_follower_ends_with_the_session_and_not_at_the_end_of_an_earlier_part(made, quick):
    write_log(made, init_line(made), END)
    t = later(made, init_line(made), use("Skill", skill="demo-lead"), answer(), END)
    assert made.run("check", "--dir", made.dir, "--follow") == 3
    t.join()


def test_the_follower_says_when_nothing_starts_or_nothing_more_comes(made, quick, monkeypatch):
    assert made.run("check", "--dir", made.dir, "--follow") == 1 and "did not start" in made.out
    monkeypatch.setattr(plain, "SILENT", 0.2)
    write_log(made, init_line(made))
    assert made.run("check", "--dir", made.dir, "--follow") == 4
    assert "nothing new" in made.out


# -- keep ----------------------------------------------------------------------------------------------------------


@pytest.fixture
def fresh(world):
    """A copy for this test alone."""
    assert world.make() == 0, world.out
    return world


def build(w, **more):
    """What the plain session leaves: a commit, an edit that is not committed, and a file that git ignores."""
    put(w.work, {"app.py": "print('plain')\n", "docs/door.md": "a door\n"})
    git(["rm", "-q", "--cached", "kept.log"], w.work)
    (w.work / "kept.log").unlink()
    commit(w.work)
    put(w.work, {"more.py": "left over\n", "noise.log": "ignored\n"})
    put(w.work, more)
    write_log(w, init_line(w), END)


def test_keep_writes_all_that_was_built_as_one_patch(fresh):
    build(fresh)
    assert fresh.run("keep", "--dir", fresh.dir) == 0, fresh.out
    patch = (fresh.dir / "plain.patch").read_bytes()
    clean = fresh.tmp / "clean"
    shutil.copytree(fresh.work, clean)
    git(["checkout", "-q", "-f", json.loads((fresh.dir / "made.json").read_text())["start"]], clean)
    (clean / "noise.log").unlink()
    Path(fresh.tmp / "p").write_bytes(patch)
    git(["apply", str(fresh.tmp / "p")], clean)
    have = tree_of(clean)
    assert have["app.py"] == b"print('plain')\n" and have["more.py"] == b"left over\n" and "docs/door.md" in have
    assert "kept.log" not in have and b"noise.log" not in patch
    assert "print('plain')" not in fresh.out and "more.py" not in fresh.out  # the Team Lead is still building


def test_a_moved_tag_changes_nothing_in_what_is_kept(fresh):
    build(fresh)
    git(["tag", "-f", "start"], fresh.work)
    assert fresh.run("keep", "--dir", fresh.dir) == 0, fresh.out
    assert b"print('plain')" in (fresh.dir / "plain.patch").read_bytes()


def test_it_is_kept_once(fresh):
    build(fresh)
    assert fresh.run("keep", "--dir", fresh.dir) == 0
    before = (fresh.dir / "plain.patch").read_bytes()
    put(fresh.work, {"app.py": "mended after a look at the other\n"})
    assert fresh.run("keep", "--dir", fresh.dir) == 1
    assert (fresh.dir / "plain.patch").read_bytes() == before


def test_a_session_without_an_end_is_kept_only_when_it_is_said_to_be_broken_off(fresh):
    build(fresh)
    write_log(fresh, init_line(fresh))
    assert fresh.run("keep", "--dir", fresh.dir) == 1 and "--broken-off" in fresh.out
    assert not (fresh.dir / "plain.patch").exists()
    assert fresh.run("keep", "--dir", fresh.dir, "--broken-off") == 0, fresh.out


def test_a_repository_made_inside_the_copy_stops_it(fresh):
    build(fresh)
    inner = fresh.work / "inner"
    inner.mkdir()
    git(["init", "-q"], inner)
    put(inner, {"x.py": "inside\n"})
    commit(inner)
    assert fresh.run("keep", "--dir", fresh.dir) == 1 and "repository of its own" in fresh.out
    assert not (fresh.dir / "plain.patch").exists()
    shutil.move(inner / ".git", fresh.tmp / "moved")
    assert fresh.run("keep", "--dir", fresh.dir) == 0, fresh.out
    assert b"+inside" in (fresh.dir / "plain.patch").read_bytes()


def test_a_session_that_changed_nothing_is_said(fresh):
    write_log(fresh, init_line(fresh), END)
    assert fresh.run("keep", "--dir", fresh.dir) == 1 and "changed nothing" in fresh.out


# -- pair ----------------------------------------------------------------------------------------------------------


def team(w, **more):
    git(["checkout", "-q", "-b", "team", w.base], w.repo)
    put(w.repo, dict({"app.py": "print('team')\n", "board/tasks/T-7.md": "our result\n",
                      "docs/architect-findings.md": "more\n"}, **more))
    return commit(w.repo)


@pytest.fixture
def built(fresh):
    build(fresh)
    assert fresh.run("keep", "--dir", fresh.dir) == 0, fresh.out
    fresh.head = team(fresh)
    return fresh


def pair(w, *more, **change):
    given = {"dir": w.dir, "team": w.head, "to": w.to}
    given.update(change)
    return w.run("pair", *[x for k, v in given.items() for x in ("--" + k, v)], *more)


def test_the_pair_holds_both_versions_the_start_and_the_task(built):
    assert pair(built) == 0, built.out
    key = json.loads((built.dir / "key.json").read_text(encoding="utf-8"))
    assert sorted((key["team"], key["plain"])) == ["A", "B"] and key["team_head"] == built.head
    assert sorted(p.name for p in built.to.iterdir()) == ["A", "A.diff", "B", "B.diff", "prompt.md", "start"]
    ours, theirs = tree_of(built.to / key["team"]), tree_of(built.to / key["plain"])
    assert ours["app.py"] == b"print('team')\n" and theirs["app.py"] == b"print('plain')\n"
    assert theirs["more.py"] == b"left over\n" and "kept.log" not in theirs and "kept.log" in ours
    assert (built.to / "prompt.md").read_bytes() == built.text.read_bytes()
    assert b"print('team')" in (built.to / (key["team"] + ".diff")).read_bytes()
    assert b"print('plain')" in (built.to / (key["plain"] + ".diff")).read_bytes()


def test_nothing_in_the_pair_says_which_is_whose(built):
    """Not by a path, not by what only one side can hold, and not by a file's time or rights."""
    put(built.work, {"board/x.md": "x", "CLAUDE.md": "x", "docs/consults/T-9.md": "x"})
    (built.dir / "plain.patch").unlink()
    assert built.run("keep", "--dir", built.dir) == 0
    assert pair(built) == 0, built.out
    for name in "AB":
        have = tree_of(built.to / name)
        assert not [n for n in have if n.startswith("board") or n.endswith("CLAUDE.md") or "T-" in n], have.keys()
        assert b"board/" not in (built.to / (name + ".diff")).read_bytes()
    everything = [p for p in built.to.rglob("*")]
    assert not [p for p in everything if p.name == ".git"]
    assert len({p.stat().st_mtime_ns for p in everything}) == 1
    if os.name != "nt":
        assert {p.stat().st_mode & 0o777 for p in everything if p.is_file()} <= {0o644, 0o755}
    told = b"".join(p.read_bytes() for p in everything if p.is_file())
    for word in (str(built.dir), plain.slash(str(built.dir)), str(built.repo), built.head, "team"):
        assert word.encode() not in told.replace(b"print('team')", b""), word
    assert "key.json" not in {p.name for p in everything}


def test_the_lot_falls_both_ways(built, monkeypatch):
    for first in ("A", "B"):
        monkeypatch.setattr(plain, "_lot", lambda first=first: [first, "B" if first == "A" else "A"])
        to = built.tmp / "pairs" / first
        assert pair(built, to=to) == 0, built.out
        assert (to / first / "app.py").read_bytes() == b"print('team')\n"
        (built.dir / "key.json").unlink()


def test_the_lot_is_drawn():
    assert {tuple(plain._lot()) for _ in range(200)} == {("A", "B"), ("B", "A")}


def test_a_folder_for_the_pair_that_holds_something_is_left_alone(built):
    put(built.to, {"mine.txt": "x"})
    assert pair(built) == 1 and tree_of(built.to) == {"mine.txt": b"x"}
    (built.to / "mine.txt").unlink()
    assert pair(built) == 0, built.out


def test_a_second_lot_is_refused(built):
    assert pair(built) == 0
    key = (built.dir / "key.json").read_bytes()
    assert pair(built, to=built.tmp / "pairs" / "two") == 1
    assert (built.dir / "key.json").read_bytes() == key


@pytest.mark.parametrize("place, ok", [("plain/one/pair", False), ("plain", False), ("plain/two", False),
                                       ("projects/demo/pair", False), ("pairs/T-7", False), ("pairs/T-70", True)])
def test_the_pair_lies_away_from_its_key_the_project_and_the_tasks_number(built, place, ok):
    assert (pair(built, to=built.tmp / place) == 0) is ok, built.out
    assert (built.dir / "key.json").exists() is ok


def test_what_names_the_task_in_the_teams_version_is_told_to_the_team_lead_only(built):
    git(["checkout", "-q", "main"], built.repo)
    git(["branch", "-qD", "team"], built.repo)
    door = "x = 1\n# T-7: the door\n++ T-7 after two signs\n"
    built.head = team(built, **{"door.py": door, "docs/notes-T-7.md": "", "blob.bin": "\0\1 T-7 \0",
                                "near.md": "T-70\n"})
    assert pair(built) == 0, built.out
    key = json.loads((built.dir / "key.json").read_text(encoding="utf-8"))
    told = key["names_the_task"]
    assert len(told) == 4 and all(line in built.out for line in told), told
    for word in ("docs/notes-T-7.md: the file's name", "door.py: # T-7: the door", "door.py: ++ T-7 after two signs",
                 "blob.bin"):
        assert any(word in line for line in told), word
    assert (built.to / key["team"] / "door.py").read_bytes() == door.encode()


def test_a_team_branch_from_another_start_or_with_a_merge_in_it_is_refused(built):
    git(["checkout", "-q", "main"], built.repo)
    put(built.repo, {"other.py": "somebody else's\n"})
    other = commit(built.repo)
    git(["checkout", "-q", "team"], built.repo)
    git(["merge", "-q", "--no-ff", "-m", "main", other], built.repo)
    assert pair(built, team=git(["rev-parse", "HEAD"], built.repo)) == 1 and "merge" in built.out
    git(["checkout", "-q", "--orphan", "apart"], built.repo)
    assert pair(built, team=commit(built.repo)) == 1 and "begin" in built.out
    assert pair(built) == 0, built.out


def test_a_session_that_was_not_plain_is_never_compared(built):
    write_log(built, init_line(built, skills=["demo-lead"]), END)
    assert pair(built) == 1 and pair(built, "--looked", "it is fine") == 1
    assert "NOT PLAIN" in built.out and not built.to.exists()


@pytest.mark.parametrize("line", [use("Bash", command="cat ~/.claude/x"), limit(over=True)])
def test_what_a_person_must_judge_is_judged_before_the_pair_is_made(built, line):
    write_log(built, init_line(built), line, answer(), END)
    assert pair(built) == 1 and "--looked" in built.out and not built.to.exists()
    assert pair(built, "--looked", " ") == 1
    assert pair(built, "--looked", "a docs page only") == 0, built.out
    assert json.loads((built.dir / "key.json").read_text(encoding="utf-8"))["looked"] == "a docs page only"


def test_a_pair_without_the_patch_is_refused(built):
    (built.dir / "plain.patch").unlink()
    assert pair(built) == 1 and "plain.patch" in built.out and not built.to.exists()


def test_nothing_is_compared_before_it_is_kept(fresh):
    build(fresh)
    fresh.head = team(fresh)
    assert pair(fresh) == 1 and "keep" in fresh.out


def test_the_key_says_when_the_session_did_not_finish(fresh):
    build(fresh)
    write_log(fresh, init_line(fresh), dict(END, subtype="error_max_budget_usd", is_error=True))
    assert fresh.run("keep", "--dir", fresh.dir) == 0
    fresh.head = team(fresh)
    assert pair(fresh) == 0, fresh.out
    assert json.loads((fresh.dir / "key.json").read_text(encoding="utf-8"))["finished"] is False
    assert "not finished" in fresh.out


def test_a_commit_that_is_not_there_is_said_in_gits_own_words(built):
    nowhere = "0123456789" * 4
    assert pair(built, team=nowhere) == 1 and "git rev-parse failed" in built.out
    assert not built.to.exists()
    assert built.make(dir=built.tmp / "plain" / "two", base=nowhere) == 1 and "git rev-parse failed" in built.out
    assert not (built.tmp / "plain" / "two").exists()


def test_a_folder_that_make_did_not_make_is_refused(world):
    for command in ("check", "keep"):
        assert world.run(command, "--dir", world.tmp) == 1
        assert "made.json" in world.out
