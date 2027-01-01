"""Tests for tools/record_review.py (brief atrio-20261225-1, request 2).

Every transcript is made up, in a temp config folder; the repository is test_merge.py's fixture in a temp folder.
The command runs as a subprocess, as the Team Lead types it.
"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_spend  # noqa: E402
import merge as mt  # noqa: E402
import record_review as rr  # noqa: E402
import test_merge as tm  # noqa: E402  (its git fixture)

AGENT = "a1b2c3d4e5f60708"
BRANCH = "issue/code"
USER = "zedquill"                   # the made-up user of the machine the tests run on


def set_user(monkeypatch, name, places=("home", "USERNAME", "USER")):
    for place in places:
        for key in ("HOME", "USERPROFILE") if place == "home" else (place,):
            monkeypatch.setenv(key, os.path.join(os.path.abspath(os.sep), "made-up", name) if place == "home" else name)


@pytest.fixture(autouse=True)
def made_up_user(monkeypatch):
    set_user(monkeypatch, USER)


def line(kind, content, mid=None, stop=None, **more):
    message = {"role": kind, "content": content}
    if mid is not None:
        message.update(id=mid, stop_reason=stop)
    return dict({"type": kind, "isSidechain": True, "message": message}, **more)


def text_block(text):
    return {"type": "text", "text": text}


THINKING = {"type": "thinking", "thinking": "hm"}


@pytest.fixture(scope="module")
def template(tmp_path_factory):
    """The repositories, built once: each test gets its own copy, which costs a fraction of building them."""
    fx = tm.Fixture(tmp_path_factory.mktemp("template"))
    head = fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    tm.git(fx.main, "fetch", "-q", "origin")
    return fx, head


def copy_of(fx, root):
    shutil.copytree(fx.root, root, dirs_exist_ok=True)
    mine = tm.Fixture.__new__(tm.Fixture)
    mine.root, mine.base = Path(root), fx.base
    mine.remote, mine.main, mine.work = (mine.root / p.name for p in (fx.remote, fx.main, fx.work))
    for clone in (mine.main, mine.work):
        tm.git(clone, "remote", "set-url", "origin", str(mine.remote))
    return mine


class World:
    def __init__(self, template, root):
        self.fx, self.head = copy_of(template[0], root), template[1]
        self.config = root / "claude-config"
        self.subagents = (self.config / "projects" / atrio_spend.folder_name(os.path.abspath(self.fx.main))
                          / "session-1" / "subagents")
        self.subagents.mkdir(parents=True)
        self.reviews = self.fx.main / "board" / "reviews"

    def answer(self, head=None, **fields):
        fields = dict(dict(brief=tm.BRIEF, branch=BRANCH, head=head or self.head, stage=2, verdict="PASS",
                           must_fix=[]), **fields)
        return tm.front(**fields)

    def reader(self, answer=None, agent=AGENT, kind="atrio-reviewer", records=None, meta=True, folder=None):
        """A made-up reader: a task, a tool call, its result, and a last message of two lines."""
        folder = folder or self.subagents
        folder.mkdir(parents=True, exist_ok=True)
        if records is None:
            records = [line("user", "review it"),
                       line("assistant", [text_block("I look first.")], "m1", "tool_use"),
                       line("assistant", [{"type": "tool_use", "name": "Read"}], "m1", "tool_use"),
                       line("user", [{"type": "tool_result", "content": "x"}]),
                       line("assistant", [THINKING], "m2", "end_turn"),
                       line("assistant", [text_block(self.answer() if answer is None else answer)], "m2",
                            "end_turn")]
        path = folder / ("agent-%s.jsonl" % agent)
        path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        if meta:
            (folder / ("agent-%s.meta.json" % agent)).write_text(json.dumps({"agentType": kind}), encoding="utf-8")
        return path

    def run(self, agent=AGENT, cwd=None):
        env = dict(os.environ, **dict(tm.IDENT, CLAUDE_CONFIG_DIR=str(self.config)))
        return subprocess.run([sys.executable, str(TOOLS / "record_review.py"), agent], cwd=str(cwd or self.fx.main),
                              env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8",
                              timeout=300)

    def files(self):
        return {p.name: p.read_bytes() for p in self.reviews.iterdir()}

    def name(self, agent=AGENT, head=None):
        return "issue-code-%s-%s.md" % ((head or self.head)[:8], agent[:8])

    def refused(self, needle, agent=AGENT):
        """The command refuses with `needle` and leaves the folder as it was, no temporary file either."""
        before = self.files()
        proc = self.run(agent)
        assert proc.returncode == 2, proc.stdout + proc.stderr
        assert proc.stderr.startswith("REFUSED: ") and needle in proc.stderr, proc.stderr
        assert proc.stdout == ""
        assert self.files() == before


@pytest.fixture
def world(template, tmp_path):
    return World(template, tmp_path)


# ---------------------------------------------------------------- the whole road


def test_the_record_is_the_answer_with_one_line_more_and_the_merge_tool_takes_it(world):
    answer = world.answer() + "Findings:\n\n- none, \u00a7 and \u05d0 stay as they are\n"
    world.reader(answer)
    proc = world.run()
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert world.name() in proc.stdout
    expected = answer.replace("\n---\n", "\nreader: %s\n---\n" % AGENT, 1)
    assert (world.reviews / world.name()).read_bytes() == expected.encode("utf-8")
    assert sorted(world.files()) == ["README.md", world.name()]
    tm.git(world.fx.main, "add", "board/reviews/" + world.name())
    tm.git(world.fx.main, "commit", "-qm", "record")
    tm.git(world.fx.main, "push", "-q", "origin", "HEAD:main")
    merged = world.fx.run(BRANCH, world.head, brief=None)
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert world.name() in tm.git(world.fx.remote, "log", "-1", "--format=%B", world.fx.origin_main())


def test_all_text_blocks_of_the_last_message_in_order_and_no_others(world):
    answer = world.answer()
    world.reader(records=[line("user", "review it"),
                          line("assistant", [text_block("earlier words")], "m1", "end_turn"),
                          line("user", "the mends are in, look again"),
                          line("assistant", [text_block(answer)], "m2", "end_turn"),
                          line("assistant", [THINKING], "m2", "end_turn"),
                          line("assistant", [text_block("The end.")], "m2", "end_turn"),
                          {"type": "attachment"}])
    assert world.run().returncode == 0
    text = (world.reviews / world.name()).read_text(encoding="utf-8")
    assert text == answer.replace("\n---\n", "\nreader: %s\n---\n" % AGENT, 1) + "\nThe end."


def test_typed_in_a_worktree_with_the_prefix_from_another_session(world):
    world.reader(folder=world.subagents.parent.parent / "session-2" / "subagents" / "nested")
    worktree = world.fx.root / "a-worktree"
    tm.git(world.fx.main, "worktree", "add", "-q", "--detach", str(worktree))
    proc = world.run("agent-" + AGENT, cwd=worktree)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert (world.reviews / world.name()).is_file()
    assert not (worktree / "board" / "reviews" / world.name()).exists()


def test_two_readers_on_one_head_take_two_names_and_a_new_head_a_third(world):
    other = "f" * 16
    world.reader()
    world.reader(agent=other)
    assert world.run().returncode == 0
    assert world.run(other).returncode == 0
    head = world.fx.commit({"tools/thing.py": "X = 2\n"})
    tm.git(world.fx.main, "fetch", "-q", "origin")
    world.reader(world.answer(head=head))
    assert world.run().returncode == 0
    assert sorted(world.files()) == sorted(["README.md", world.name(), world.name(other), world.name(head=head)])


# ---------------------------------------------------------------- the reader


def test_no_transcript_and_no_id(world):
    world.refused("no transcript of agent")
    world.refused("is no agent id", "../x")


def test_no_transcript_folder_for_the_project(world):
    world.config = world.fx.root / "empty-config"
    world.refused("no transcript folder")


def test_two_transcripts_of_one_id(world):
    world.reader()
    world.reader(folder=world.subagents.parent.parent / "session-2" / "subagents")
    world.refused("2 transcripts fit")


def test_a_folder_that_could_not_be_listed(world, monkeypatch):
    world.reader()
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(world.config))
    real = atrio_spend.agent_transcripts
    monkeypatch.setattr(atrio_spend, "agent_transcripts", lambda root: (real(root)[0], False))
    with pytest.raises(rr.Refusal, match="could not be listed"):
        rr.record(str(world.fx.main), AGENT)
    assert sorted(world.files()) == ["README.md"]


def test_an_agent_that_was_no_reader(world):
    world.reader(kind="atrio-worker")
    world.refused("was no reader")


@pytest.mark.parametrize("content", [None, "{", "[]", "{}"])
def test_a_meta_file_that_is_missing_or_says_nothing(world, content):
    world.reader(meta=False)
    if content is not None:
        (world.subagents / ("agent-%s.meta.json" % AGENT)).write_text(content, encoding="utf-8")
    needle = {None: "agent-%s.meta.json is missing" % AGENT, "{": "cannot be read"}.get(content, "was no reader")
    world.refused(needle)


def test_a_compacted_reader(world):
    path = world.reader()
    with open(path, encoding="utf-8") as handle:
        records = handle.read()
    path.write_text(json.dumps({"type": "system", "subtype": "compact_boundary"}) + "\n" + records, encoding="utf-8")
    world.refused("was compacted 1 time,")


def test_a_damaged_transcript_is_not_known_not_never(world):
    path = world.reader()
    with open(path, "a", encoding="utf-8") as handle:
        handle.write('{"type": "syst')
    world.refused("not known whether")


@pytest.mark.parametrize("records, needle", [
    ([line("user", "review it")], "no answer yet"),
    ([line("assistant", [text_block("x")], "m1", "tool_use")], "not ended its turn"),
    ([line("assistant", [text_block("x")], "m1", None)], "not ended its turn"),
    ([line("assistant", [text_block("x")], "m1", "end_turn"), line("user", "again")], "not ended its turn"),
    ([line("assistant", [text_block("x")], None)], "has no id"),
    ([line("assistant", "x", "m1", "end_turn")], "a form this program does not know"),
    ([line("assistant", [{"type": "text"}], "m1", "end_turn")], "a form this program does not know"),
])
def test_a_reader_that_has_not_answered(world, records, needle):
    world.reader(records=records)
    world.refused(needle)


def test_an_old_answer_is_not_taken_while_the_reader_reads_a_later_message(world):
    world.reader(records=[line("user", "review it"),
                          line("assistant", [text_block(world.answer())], "m1", "end_turn"),
                          line("user", "the mends are in, look again")])
    world.refused("still works")


QUEUED = {"type": "attachment", "isSidechain": True,
          "attachment": {"type": "queued_command", "prompt": "the mends are in", "commandMode": "prompt"}}


@pytest.mark.parametrize("place", [2, 3])
def test_an_old_answer_is_not_taken_while_a_queued_message_waits(world, place):
    records = [line("user", "review it"),
               line("assistant", [THINKING], "m1", "end_turn"),
               line("assistant", [text_block(world.answer())], "m1", "end_turn")]
    world.reader(records=records[:place] + [QUEUED] + records[place:])
    world.refused("a later message was sent")


def test_an_old_answer_is_not_taken_when_a_message_came_between_its_lines(world):
    world.reader(records=[line("user", "review it"),
                          line("assistant", [text_block(world.answer())], "m1", "end_turn"),
                          line("user", "wait, look again"),
                          line("assistant", [THINKING], "m1", "end_turn")])
    world.refused("a later message was sent")


def test_a_queued_message_the_reader_has_answered_is_no_hindrance(world):
    world.reader(records=[line("user", "review it"), line("assistant", [text_block("x")], "m1", "tool_use"), QUEUED,
                          line("assistant", [text_block(world.answer())], "m2", "end_turn"),
                          {"type": "attachment", "attachment": {"type": "other"}}])
    proc = world.run()
    assert proc.returncode == 0, proc.stderr


# ---------------------------------------------------------------- the answer


@pytest.mark.parametrize("wrap", [
    lambda a: "```\n" + a + "```\n",
    lambda a: "My verdict.\n\n" + a,
    lambda a: "\n" + a,
    lambda a: "\ufeff" + a,
    lambda a: a.replace("---\nBody.", "Body."),
    lambda a: "",
])
def test_an_answer_that_does_not_begin_with_the_header(world, wrap):
    world.reader(wrap(world.answer()))
    world.refused("ask the reader to begin with the header")


@pytest.mark.parametrize("fields", [
    {"verdict": "PASS", "must_fix": [1]}, {"verdict": "FAIL"}, {"stage": 3}, {"head": "abc1234"},
    {"brief": ""}, {"branch": "main"}, {"verdict": "OK"},
])
def test_a_header_the_merge_tool_would_not_count(world, fields):
    world.reader(world.answer(**fields))
    world.refused("would not count this header")


@pytest.mark.parametrize("value", ['["the look is too narrow"]', '["a list [1] in it"]', "[one, 2]", "1", "none", ""])
def test_must_fixes_that_are_no_numbers(world, value):
    world.reader(world.answer(verdict="FAIL").replace("must_fix: []", ("must_fix: " + value).rstrip()))
    world.refused("must_fix holds the numbers of the must-fixes, like [1, 2]")


def test_an_answer_that_names_its_reader_itself(world):
    world.reader(world.answer(reader="someone"))
    world.refused("already holds a `reader` line")


def test_a_character_that_cannot_be_written(world):
    world.reader(world.answer() + "\ud800\n")
    world.refused("cannot be written as UTF-8")


# ---------------------------------------------------------------- the branch


def test_a_head_that_does_not_exist_or_is_not_the_branchs(world):
    world.reader(world.answer(head="0" * 40))
    world.refused("is no commit of this repository")
    other = world.fx.branch("issue/other", {"tools/other.py": "Y = 1\n"})
    tm.git(world.fx.main, "fetch", "-q", "origin")
    world.reader(world.answer(head=other))
    world.refused("is not on the branch issue/code")
    world.reader(world.answer(branch="issue/absent"))
    world.refused("has no branch issue/absent")
    world.reader(world.answer(branch="issue/Code"))
    world.refused("has no branch issue/Code")
    world.reader(world.answer(head=world.fx.origin_main()))
    world.refused("is in main already")


def test_a_head_that_only_the_local_main_holds(world):
    tm.git(world.fx.main, "merge", "-q", "--no-ff", "-m", "merged here only", world.head)
    world.reader()
    world.refused("is in main already")


def test_a_fault_of_git_is_no_answer_to_whether_the_head_is_in_main(world):
    head = world.fx.origin_main()
    world.reader(world.answer(head=head))
    world.refused("is in main already")
    ref = world.fx.main / ".git" / "refs" / "remotes" / "origin" / "main"
    ref.parent.mkdir(parents=True, exist_ok=True)
    ref.write_text("1" * 40 + "\n", encoding="ascii")
    world.refused("git cannot tell whether the head %s is in main already" % head[:8])


def test_a_repository_without_the_integration_branch(world):
    world.reader()
    set_config(world, integration_branch="trunk")
    world.refused("has no branch trunk, so it cannot be told")


def test_a_head_before_the_tip_and_a_branch_only_local(world):
    first = world.head
    world.fx.commit({"tools/thing.py": "X = 2\n"})
    tm.git(world.fx.main, "fetch", "-q", "origin")
    world.reader(world.answer(head=first))
    assert world.run().returncode == 0
    tm.git(world.fx.main, "branch", "issue/local", first)
    world.reader(world.answer(head=first, branch="issue/local"), agent="b" * 16)
    proc = world.run("b" * 16)
    assert proc.returncode == 0, proc.stderr


# ---------------------------------------------------------------- what must not be public


PRIVATE = [
    # as the paths stand
    "C:\\Users\\someone\\x", "d:/users/someone", "C:\\\\USERS\\\\someone\\\\x", "/c/Users/someone/x",
    "\\c\\users\\someone", "/mnt/c/Users/someone", "/home/someone/x", "`/HOME/someone`", "(/Users/someone)",
    "/var/home/someone", "/Volumes/disk/Users/someone", "C:Users\\someone", "/home/.someone",
    # network and device paths
    "\\\\wsl.localhost\\Ubuntu\\home\\someone\\x", "\\\\wsl$\\Ubuntu\\home\\someone", "//server/c$/Users/someone",
    "\\\\?\\C:\\Users\\someone", "\\\\server\\Users\\someone",
    # with a scheme, or encoded
    "file:///C:/Users/someone", "file:///home/someone", "file:///c%3A/Users/someone/x", "file:///C|/Users/someone",
    "vscode-remote://wsl+ubuntu/home/someone", "%2Fhome%2Fsomeone", "c%253A%255CUsers%255Csomeone",
    "\\u002fhome\\u002fsomeone", "&#47;home&#47;someone", "\\/home\\/someone", "\uff0fhome\uff0fsomeone",
    "/ho\u200bme/someone", "%" + "25" * 12 + "2Fx",
    # after something else
    "at=/Users/someone", "-I/home/someone/inc", "--root=/home/someone", "-v/x:/home/someone", "PATH=/bin:/home/someone",
    "a,/home/someone", "host:/home/someone", "<b>/home/someone", "[x](/home/someone)", "~/../home/someone",
    # with a space or a quote on the way
    "C:\\Documents and Settings\\someone", "C:/Documents%20and%20Settings/someone", "C:\\DOCUME~1\\someone",
    "/mnt/c/Documents\\ and\\ Settings/someone", "C:\\My Files\\Users\\someone", "/mnt/my\\ disk/home/someone",
    "\\\\my server\\Users\\someone", "C:/O'Brien files/Users/someone", "/home/\"someone\"/x", "C:/\"Users\"/someone",
    "'C:/Users/'someone",
    # up to the root, or a mount without its slash
    "../../home/someone", "..\\..\\c\\Users\\someone", "c/Users/someone", "(c/Users/someone)", "mnt/c/Users/someone",
    "wsl.localhost/Ubuntu/home/someone", "/home//someone", "/home/./someone", "/home/../home/someone",
    # the folder begins the path
    "home/someone/x", "Users/someone/x", "./home/someone/x", ".\\Users\\someone", "././home/someone",
    "(home/someone/x)", "[x](home/someone)", "`Users/someone/x`", "Documents and Settings\\someone",
    "home/index.html", "users/model.py",
    # a placeholder first, a name later; and a name that only looks like one
    "/home/<name>/home/someone", "/home/{someone,other}", "/home/<b>someone",
    # flattened
    "C--Users-someone-x", "~/.claude/projects/d--Users-someone", "-home-someone-x", "-mnt-c-Users-someone",
    "--wsl-localhost-Ubuntu-home-someone", "C--Documents-and-Settings-someone", "D--old-Users-someone",
    # no user, but it cannot be told: in doubt it refuses
    "https://example.invalid/users/x", "/users/42", "/home/index.html", "/srv/x and docs/home/page.md",
    # a word, a quote or dots right before the path
    "see`/home/someone/x", "rf\"/home/someone/x\"", "rb'/Users/someone/x'", "rb'\\Users\\someone'",
    "see.../home/someone/x", "1./home/someone/x",
    # a relative path is no exception
    "docs/home/page.md", "docs\\home\\page.md", "`docs/home/page.md`", "\"docs/home/page.md\"", "(docs/home/page.md)",
    "**docs/home/page.md**", "[the page](docs/home/page.md)", "docs/home/page.md:12", "src/users/model.py",
    "a/src/users/model.py", "./src/users/x.py", ".github/users/x", "_site/home/x",
    "tools/x.py:12 and docs/home/page.md", "`/cto/3` and docs/home/page.md", "don't touch docs/home/page.md",
    # nor is a hyphen before the folder, or a name in square brackets
    "/my-home/x", "the-home-page", "--home-dir", "$HOME/project/x", "/home/[name]/x",
    # more than a placeholder
    "/home/**someone**", "/home/...someone", "/home/{name}someone", "/home/%73omeone%20x", "/home/%3Cname%3E/x",
]
# What may stand directly before a path; none of it makes a path pass.
BEFORE = ["see", "see ", "'", "\"", "`", "see`", "...", "see...", "\u2026", "1.", "(", "[", "{", "<", "]("]
PUBLIC = [
    "C:\\Users\\", "`/home/` and `/Users/`", "/home/<name>/x", "/home/&lt;name&gt;/x", "/home/<user name>/x",
    "C:/Users/$USER", "C:/Users/${USER}/x", "C:\\Users\\%USERNAME%\\x", "/home/{name}/x",
    "/home/*/x", "/c/Users/...", "/c/Users/\u2026", "C:\\Documents and Settings\\<name>",
    "home/<name>/x", "./Users/$USER/x", "C--Users--<name>",
    "~/.claude/atrio", "${HOME}/project/x", "%HOME%/project", "the Users/ folder", "/homes/x",
    "/srv/superusers/x", "at home / at work", "users and/or readers", "documents and settings", "C--Users-<name>-x",
    "C--Users-...", "E--Work-demo", "users-guide", "100% of /cto/3", "https://example.invalid/x",
]


@pytest.mark.parametrize("path", PRIVATE)
def test_a_path_into_a_users_folder_is_found(path):
    assert rr.names_a_user(path)
    begins_with_the_folder = path.lower().startswith(("home", "users", "documents"))
    for before in BEFORE:
        if before == "see" and begins_with_the_folder:
            continue                    # "seehome" is another word
        assert rr.names_a_user(before + path + " there"), before


@pytest.mark.parametrize("text", PUBLIC)
def test_what_names_no_user_passes(text):
    assert not rr.names_a_user("see " + text + " there")
    assert not rr.names_a_user(text)


def test_a_long_line_is_read_in_reasonable_time():
    for text in ("a--" * 20000, "a/" * 30000, "%25" * 20000, "-home" * 10000, "<(" * 30000, "/home/../" * 8000,
                 "-home-&lt;" * 10000, "/home/<" * 10000, "home'/" * 10000, "/home" + "/" * 60000):
        started = time.monotonic()
        rr.names_a_user(text)
        assert time.monotonic() - started < 20, text[:12]


def test_a_private_path_is_refused_with_its_line_and_the_mend(world):
    world.reader(world.answer() + "see /home/someone/x\n")
    lines = world.answer().count("\n") + 1
    world.refused("on line %d," % lines)
    assert "with <name> in place of the name, like /home/<name>/x" in world.run().stderr


@pytest.mark.parametrize("text", [
    USER, USER.upper(), "by %s." % USER, "D:\\work\\%s\\x" % USER, "/srv/%s-files" % USER, "a_%s_b" % USER,
    "%s@example.invalid" % USER, "zed%71uill", USER + "%31", "zed%2571uill", "&#122;edquill",
])
def test_the_machines_user_name_is_found_anywhere(text):
    assert rr.names_a_user(text)
    assert rr.names_a_user("see " + text + " there")


@pytest.mark.parametrize("text", [USER + "s", "x" + USER, USER + "7", "zed quill"])
def test_a_longer_word_is_not_the_user_name(text):
    assert not rr.names_a_user(text)


@pytest.mark.parametrize("where", ["home", "USERNAME", "USER"])
def test_the_user_name_is_read_from_three_places(monkeypatch, where):
    for place in ("home", "USERNAME", "USER"):
        set_user(monkeypatch, "quillfeather" if place == where else "user", [place])
    assert rr.names_a_user("by Quillfeather")
    assert not rr.names_a_user("by " + USER)


@pytest.mark.parametrize("name", ["", "qz", "user", "Root", "runner", "admin", "home"])
def test_a_short_or_common_user_name_is_not_looked_for(monkeypatch, name):
    set_user(monkeypatch, name)
    assert not rr.names_a_user("the %s reads" % name)
    assert rr.names_a_user("/home/%s/x" % (name or "someone"))


def test_a_refusal_never_prints_the_user_name(world):
    world.reader(world.answer() + "written by %s\n" % USER)
    world.refused("on line %d," % (world.answer().count("\n") + 1))
    assert USER not in world.run().stderr.lower()


# ---------------------------------------------------------------- the record


def test_the_same_reader_and_head_twice(world):
    world.reader()
    assert world.run().returncode == 0
    world.refused("is there already: " + world.name())


def test_the_same_reader_and_head_under_another_name(world):
    world.reader()
    (world.reviews / "by-hand.md").write_text(world.answer(reader=AGENT), encoding="utf-8")
    (world.reviews / "not-text.md").write_bytes(b"\xff\xfe")
    world.refused("is there already: by-hand.md")


def test_a_name_that_is_taken(world):
    world.reader()
    (world.reviews / world.name()).write_text("something else\n", encoding="utf-8")
    world.refused("is taken")


def test_a_write_that_fails_leaves_nothing(tmp_path, monkeypatch):
    def fail(fd):
        raise OSError("disk full")
    monkeypatch.setattr(rr.os, "fsync", fail)
    with pytest.raises(OSError):
        rr.write_new(str(tmp_path / "r.md"), b"x")
    assert list(tmp_path.iterdir()) == []


def test_a_write_that_fails_takes_the_folders_it_made_with_it(world, monkeypatch):
    set_config(world, records={"path": "new/records"})
    world.reader()
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(world.config))

    def fail(fd):
        raise OSError("disk full")
    with monkeypatch.context() as patch:
        patch.setattr(rr.os, "fsync", fail)
        with pytest.raises(OSError, match="disk full"):
            rr.record(str(world.fx.main), AGENT)
        assert not (world.fx.main / "new").exists()
        (world.fx.main / "new" / "records" / "reviews").mkdir(parents=True)
        with pytest.raises(OSError, match="disk full"):
            rr.record(str(world.fx.main), AGENT)
    assert list((world.fx.main / "new" / "records" / "reviews").iterdir()) == []      # not its own: it stays


def test_a_refusal_makes_no_reviews_folder(world):
    set_config(world, records={"path": "new/records"})
    world.reader(world.answer() + "see /home/someone/x\n")
    world.refused("a user's folder")
    assert not (world.fx.main / "new").exists()


def test_a_folder_it_made_stays_when_another_run_wrote_there(tmp_path, monkeypatch):
    folder = tmp_path / "a" / "reviews"

    def other_run_first(path, data):
        (folder / "other.md").write_bytes(b"x")
        raise rr.Refusal("the name is taken")
    monkeypatch.setattr(rr, "write_new", other_run_first)
    with pytest.raises(rr.Refusal):
        rr.write_in(str(folder), "r.md", b"x")
    assert [p.name for p in folder.iterdir()] == ["other.md"]


# ---------------------------------------------------------------- the project


def set_config(world, **changes):
    config = dict(tm.REAL_CONFIG, **changes)
    world.fx.put(world.fx.main, ".claude/atrio.json", json.dumps(config))


@pytest.mark.parametrize("changes, needle", [
    ({"records": {"branch": "records", "path": "board"}}, "keeps its records on the branch"),
    ({"records": "board"}, "atrio.json records"),
    ({"sub_agents": {"atrio-worker": {}}}, "no sub-agent ending in -reviewer"),
    ({"integration_branch": "a..b"}, "integration_branch"),
    ({"paths": 1}, "cannot be read"),
])
def test_a_config_it_cannot_work_from(world, changes, needle):
    world.reader()
    set_config(world, **changes)
    world.refused(needle)


def test_the_records_folder_and_the_readers_name_come_from_the_config(world):
    set_config(world, records={"path": "docs/records"}, sub_agents={"p-reviewer": {}})
    world.reader(kind="p-reviewer")
    proc = world.run()
    assert proc.returncode == 0, proc.stderr
    assert (world.fx.main / "docs" / "records" / "reviews" / world.name()).is_file()


def test_the_record_reads_as_the_answer_does(world):
    text = world.answer()
    data = rr.with_reader(text, AGENT, rr.read_answer(text))
    fields = mt.parse_front_matter(data.decode("utf-8"))
    assert fields["reader"] == AGENT and mt.read_verdict(fields) == rr.read_answer(text)
    crlf = text.replace("\n", "\r\n")
    assert b"reader: " + AGENT.encode() + b"\r\n---\r\n" in rr.with_reader(crlf, AGENT, rr.read_answer(crlf))


# --------------------------------------------------------------------------------------- when a reading began and ended

NOTE = {"kind": "task-notification"}  # what Claude Code 2.1.354 writes when a command of the reader's own has ended


def at(minute):
    return {"timestamp": "2026-01-02T10:%02d:07.250Z" % minute}


def first_reading(answer):
    return [line("user", "review it", **at(1)),
            line("user", [{"type": "tool_result", "content": "x"}], **at(2)),
            line("assistant", [text_block("I wait for my tests.")], "m1", "end_turn", **at(3)),
            line("user", "<task-notification>", origin=NOTE, **at(4)),
            line("assistant", [text_block(answer)], "m2", "end_turn", **at(5))]


def times(world, head=None):
    fields = mt.parse_front_matter((world.reviews / world.name(head=head)).read_text(encoding="utf-8"))
    return fields.get("began"), fields.get("ended")


def test_the_first_reading_began_with_the_transcript_and_ended_with_the_answer(world):
    world.reader(records=first_reading(world.answer()))
    proc = world.run()
    assert proc.returncode == 0, proc.stderr
    assert times(world) == ("2026-01-02T10:01:07Z", "2026-01-02T10:05:07Z")


@pytest.mark.parametrize("queued", [False, True], ids=["sent", "queued"])
@pytest.mark.parametrize("old", ["with its times", "from before them"])
def test_a_second_reading_began_with_the_message_that_asked_for_it(world, queued, old):
    records = first_reading(world.answer())
    world.reader(records=records)
    assert world.run().returncode == 0
    path = world.reviews / world.name()
    if old == "from before them":
        path.write_text("".join(row for row in path.read_text(encoding="utf-8").splitlines(keepends=True)
                                if not row.startswith(("began:", "ended:"))), encoding="utf-8")
    new = world.fx.commit({"tools/thing.py": "X = 2\n"})
    tm.git(world.fx.main, "fetch", "-q", "origin")
    ask = (dict(at(8), type="attachment", attachment={"type": "queued_command", "prompt": "read it again"}) if queued
           else line("user", "read it again", origin={"kind": "coordinator"}, **at(8)))
    records += [line("user", "<task-notification>", origin=NOTE, **at(6)),
                line("assistant", [text_block("That one was late.")], "m3", "end_turn", **at(7)),
                ask, line("user", "one thing more", **at(9)),
                line("assistant", [text_block(world.answer(head=new))], "m4", "end_turn", **at(10))]
    world.reader(records=records)
    proc = world.run()
    assert proc.returncode == 0, proc.stderr
    assert times(world, new) == ("2026-01-02T10:08:07Z", "2026-01-02T10:10:07Z")


def test_when_a_reading_began_is_not_known_after_one_whose_end_is_not(world):
    """The record before it has no line `ended`, and no answer in the transcript names its head."""
    records = first_reading(world.answer())
    world.reader(records=records)
    assert world.run().returncode == 0
    path = world.reviews / world.name()
    path.write_text("".join(row for row in path.read_text(encoding="utf-8").splitlines(keepends=True)
                            if not row.startswith(("began:", "ended:"))), encoding="utf-8")
    new = world.fx.commit({"tools/thing.py": "X = 2\n"})
    tm.git(world.fx.main, "fetch", "-q", "origin")
    world.reader(records=records[:-1] + [line("user", "read it again", **at(8)),
                                        line("assistant", [text_block(world.answer(head=new))], "m4", "end_turn", **at(10))])
    proc = world.run()
    assert proc.returncode == 0, proc.stderr
    assert times(world, new) == (None, "2026-01-02T10:10:07Z")


def test_a_time_that_is_not_known_is_left_out_and_refuses_nothing(world):
    world.reader()
    assert world.run().returncode == 0
    assert times(world) == (None, None)


def test_the_times_change_nothing_that_the_merge_tool_reads(world):
    world.reader(records=first_reading(world.answer()))
    assert world.run().returncode == 0
    fields = mt.parse_front_matter((world.reviews / world.name()).read_text(encoding="utf-8"))
    assert mt.read_verdict(fields) == rr.read_answer(world.answer()) and mt.read_reader(fields) == AGENT


@pytest.mark.parametrize("key", ["began", "ended"])
def test_an_answer_that_names_a_time_itself(world, key):
    world.reader(world.answer(**{key: "2026-01-02T10:01:07Z"}))
    world.refused("already holds a `%s` line" % key)


def test_a_record_that_would_read_otherwise_is_refused(world):
    text = world.answer()
    other = dict(rr.read_answer(text), stage=1)
    with pytest.raises(rr.Refusal, match="would not read as the answer does"):
        rr.with_reader(text, AGENT, other)
