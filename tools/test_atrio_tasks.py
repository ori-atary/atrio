"""The task tickets' program (tickets T-11 and T-12), over made-up tickets in scratch repositories.

Each refusal of `new` and each fault of `check` has its own case, and a case names the whole line or a part of it that
no other rule writes.
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import atrio_guard
import atrio_paths
import atrio_spend
import atrio_tasks as at
import merge as mt

APPROVAL = "2026-01-02-approval.md"
APPROVED = """# A directive

## What
- **Objective:** a list line, which is not the approved one.

## TE-1 as approved
**Objective:** Make the shelves easy to find.

**Key results:** (1) Every shelf has a label. (2) A visitor finds a book in a minute.
"""


def task(tid="T-1", title="Label the shelves", **change):
    """A ticket with the must-haves; a value None takes a header line out, a part None takes a part out."""
    head = {"kind": "task", "tid": tid, "type": "feature", "state": "planned", "helps": "TE-1.1", "size": "1 x 1",
            "risky": "no", "needs": "[]", "private": "no", "made": "2026-01-01"}
    parts = {"Objective": "Each shelf says what it holds.", "Key results": "1. Every shelf has a label.",
             "Definition of done": "The common list."}
    return ticket(tid, title, head, parts, change)


def epic(tid="TE-1", tasks="[T-1]", **change):
    head = {"kind": "task", "tid": tid, "type": "epic", "state": "in work", "approved": APPROVAL, "tasks": tasks,
            "made": "2026-01-01"}
    parts = {"Objective": "Make the shelves easy to find.",
             "Key results": "1. Every shelf has a label.\n2. A visitor finds a book in a minute.",
             "Definition of done": "- [ ] Every task is done"}
    return ticket(tid, "Shelves", head, parts, change)


def ticket(tid, title, head, parts, change):
    for key, value in change.items():
        name = {"objective": "Objective", "results": "Key results", "done": "Definition of done",
                "today": "Today", "proof": "Proof", "scope": "Out of scope"}.get(key)
        (parts if name else head)[name or key.rstrip("_")] = value
    lines = ["---"] + ["%s: %s" % (k, v) for k, v in head.items() if v is not None] + ["---", "# %s: %s" % (tid, title)]
    for name, text in parts.items():
        if text is not None:
            lines += ["", "## " + name, text]
    return "\n".join(lines) + "\n"


class World:
    def __init__(self, root):
        self.root = root
        self.folder = root / "board" / "tasks"
        self.folder.mkdir(parents=True)
        self.put("board/decisions/" + APPROVAL, APPROVED, top=True)

    def put(self, where, text, top=False):
        path = (self.root if top else self.folder).joinpath(*where.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)
        return path

    def git(self, *args):
        done = atrio_paths.run_git(["-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                    "-c", "core.autocrlf=false"] + list(args), cwd=str(self.root),
                                   capture_output=True, timeout=30)
        assert done.returncode == 0, done.stderr

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "x")

    def base(self):
        """One epic with one task, both sound."""
        self.put("TE-1/TE-1.md", epic())
        self.put("TE-1/T-1.md", task())


@pytest.fixture(scope="session")
def made(tmp_path_factory):
    """One repository with one commit, which each test copies: git takes long to start on a busy machine."""
    world = World(tmp_path_factory.mktemp("made") / "project")
    world.git("init", "-q")
    world.commit()
    return world.root


@pytest.fixture
def world(tmp_path, monkeypatch, made):
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    shutil.copytree(made / ".git", tmp_path / "project" / ".git")
    return World(tmp_path / "project")


def run(world, capsys, *args, project=None):
    code = at.main(list(args) + ["--project", str(project or world.root)])
    got = capsys.readouterr()
    return code, got.out + got.err


def check(world, capsys):
    return run(world, capsys, "check")


def files(world):
    return {p.relative_to(world.folder).as_posix(): p.read_bytes() for p in world.folder.rglob("*") if p.is_file()}


# ------------------------------------------------------------------------------------------------- where tickets lie

def records(path, **more):
    return json.dumps({"integration_branch": "main", "records": dict(more, path=path), "paths": {
        "code": ["src/**"], "docs": ["docs/**"], "ceo_gated": ["CLAUDE.md"], "governing": [".claude/**"]}})


def test_tickets_lie_in_the_projects_own_board_and_never_in_another(world, capsys):
    world.base()  # a second `board/tasks` stands there too
    world.put(".claude/atrio.json", records("journal"), top=True)
    world.put("journal/tasks/BACKLOG.md", "# The order\n", top=True)
    world.commit()
    before = files(world)
    code, out = run(world, capsys, "new", "task", "A first one")
    assert code == 0, out
    assert files(world) == before
    assert [p.name for p in (world.root / "journal" / "tasks" / "single").iterdir()] == ["T-2.md"]
    code, out = check(world, capsys)
    assert out.splitlines()[-1].startswith("1 tickets"), out


def test_a_project_without_its_own_tickets_folder_is_told_and_no_other_is_used(world, capsys):
    world.base()
    world.put(".claude/atrio.json", records("journal"), top=True)
    before = files(world)
    code, out = run(world, capsys, "check")
    assert code == 1 and "journal" in out
    assert files(world) == before


@pytest.mark.parametrize("args", [["check"], ["show"], ["queue"], ["new", "task", "T"],
                                  ["check", "--folder", "board/tasks"]])
def test_records_on_another_branch_are_refused_with_the_reason(world, capsys, args):
    world.base()
    world.put(".claude/atrio.json", records("board", branch="records"), top=True)
    world.commit()
    before = files(world)
    code, out = run(world, capsys, *args)
    assert code == 1 and "keeps its records on the branch records" in out, out
    assert files(world) == before


def test_a_config_that_cannot_be_read_is_refused_and_not_read_as_the_default(world, capsys):
    world.base()
    world.put(".claude/atrio.json", "{", top=True)
    assert check(world, capsys)[0] == 1
    assert "no fault" not in check(world, capsys)[1]


# ------------------------------------------------------------------------------------------------------- check

def test_sound_tickets_have_no_fault(world, capsys):
    world.base()
    code, out = check(world, capsys)
    assert code == 0 and "2 tickets, no fault" in out
    assert "note: there is no BACKLOG.md" in out


FIELDS = [
    (dict(kind=None), "T-1: kind: is missing"),
    (dict(kind="ask"), "T-1: kind: is 'ask'"),
    (dict(tid=None), "T-1: tid: is missing"),
    (dict(tid="T-01"), "T-1: tid: is 'T-01', not"),
    (dict(type=None), "T-1: type: is missing"),
    (dict(type="chore"), "T-1: type: is 'chore'"),
    (dict(type="epic"), "T-1: type: is epic, and the number is T-1"),
    (dict(state=None), "T-1: state: is missing"),
    (dict(state="started"), "T-1: state: is 'started'"),
    (dict(private="maybe"), "T-1: private: is 'maybe'"),
    (dict(helps=None), "T-1: helps: is missing"),
    (dict(helps="TE-1"), "T-1: helps: is 'TE-1', not"),
    (dict(helps="TE-1.3"), "T-1: helps: TE-1.3 names no key result: TE-1 has 2"),
    (dict(helps="TE-2.1"), "T-1: helps: is TE-2.1, and its folder says TE-1"),
    (dict(helps="none"), "T-1: helps: is none, and its folder says TE-1"),
    (dict(size=None), "T-1: size: is missing"),
    (dict(size="4 x 1"), "T-1: size: is '4 x 1', not"),
    (dict(risky=None), "T-1: risky: is missing"),
    (dict(risky="little"), "T-1: risky: is 'little'"),
    (dict(needs=None), "T-1: needs: is missing"),
    (dict(needs="T-1"), "T-1: needs: is not a list"),
    (dict(needs="[T-77]"), "T-1: needs: 'T-77' is no ticket"),
    (dict(needs="[T-1]"), "T-1: needs: names itself"),
    (dict(objective=None), "T-1: Objective: is missing"),
    (dict(objective="<what we want>"), "T-1: Objective: still holds a gap"),
    (dict(results=None), "T-1: Key results: is missing"),
    (dict(results="Every shelf has a label."), "T-1: Key results: 0 numbered, and a task has 1 to 3"),
    (dict(results="1. a\n2. b\n3. c\n4. d"), "T-1: Key results: 4 numbered"),
    (dict(done=None), "T-1: Definition of done: is missing"),
    (dict(done="The common list, and:\n- [ ] <what is special>"), "T-1: Definition of done: still holds a gap"),
    (dict(tasks="[T-1]"), "T-1: tasks: only an epic has it"),
]


@pytest.mark.parametrize("change, line", FIELDS, ids=[line for _, line in FIELDS])
def test_each_fault_of_a_task_is_named(world, capsys, change, line):
    world.base()
    world.put("TE-1/T-1.md", task(**change))
    code, out = check(world, capsys)
    assert code == 1 and line in out, out


EPIC_FIELDS = [
    (dict(tasks=None), "TE-1: tasks: is missing"),
    (dict(tasks="T-1"), "TE-1: tasks: is not a list"),
    (dict(tasks="[]"), "TE-1: tasks: is empty"),
    (dict(tasks="[T-1, TE-2]"), "TE-1: tasks: 'TE-2' is no task number"),
    (dict(approved=None), "TE-1: approved: is missing"),
    (dict(approved="2026-01-09-none.md"), "TE-1: approved: there is no file 2026-01-09-none.md"),
    (dict(size="1 x 1"), "TE-1: size: an epic has none"),
    (dict(risky="no"), "TE-1: risky: an epic has none"),
    (dict(helps="none"), "TE-1: helps: an epic has none"),
    (dict(needs="[]"), "TE-1: needs: an epic has none"),
    (dict(area="[x]"), "TE-1: area: an epic has none"),
    (dict(not_="[x]"), "TE-1: not: an epic has none"),
    (dict(results="1. Every shelf has a label."), "TE-1: Key results: 1 numbered, and an epic has 2 to 4"),
    (dict(objective="Make the shelves easy to reach."), "TE-1: Objective: does not stand word for word"),
    (dict(objective="Make the shelves easy"), "TE-1: Objective: does not stand word for word"),
    (dict(objective="shelves easy to find."), "TE-1: Objective: does not stand word for word"),
    (dict(results="1. Every shelf has a label.\n2. A visitor finds a book in an hour."),
     "TE-1: key result 2: does not stand word for word"),
]


@pytest.mark.parametrize("change, line", EPIC_FIELDS, ids=[line for _, line in EPIC_FIELDS])
def test_each_fault_of_an_epic_is_named(world, capsys, change, line):
    world.base()
    world.put("TE-1/TE-1.md", epic(**change))
    code, out = check(world, capsys)
    assert code == 1 and line in out, out


def test_a_title_missing_or_under_another_number(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task().replace("# T-1: Label the shelves\n", ""))
    assert "T-1: title: is missing" in check(world, capsys)[1]
    world.put("TE-1/T-1.md", task().replace("# T-1:", "# T-9:"))
    assert "T-1: title: stands under 'T-9'" in check(world, capsys)[1]


def test_a_private_ticket_may_lack_its_text(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(private="yes", objective=None, results=None, done=None))
    assert check(world, capsys)[0] == 0
    assert "Objective: held privately" in run(world, capsys, "show", "T-1")[1]


def test_unknown_and_later_fields_are_no_fault(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(waits="x", went="x", was="x", seat="x", mood="x"))
    code, out = check(world, capsys)
    assert code == 0 and "note: T-1: unknown field `mood`" in out
    assert out.count("unknown field") == 1


BROKEN = [
    (b"", "the file is empty"),
    (b"# T-1: a title\n", "there is no header"),
    (b"---\ntid: T-1\n# T-1: a title\n", "the header has no end"),
    (task().encode("utf-16"), "the file is not UTF-8 text"),
    (b"---\n\xe9\n---\n", "the file is not UTF-8 text"),
    (task().replace("size: 1 x 1", "size 1 x 1").encode(), "T-1: header: line 7 is not `key: value`"),
    (task().replace("size: 1 x 1", "size: 1 x 1\nsize: 1 x 2").encode(), "T-1: size: stands twice"),
]


@pytest.mark.parametrize("data, line", BROKEN, ids=["empty", "none", "no end", "utf-16", "latin-1", "line", "twice"])
def test_a_broken_file_is_one_line_and_no_traceback(world, capsys, data, line):
    world.base()
    world.put("TE-1/T-1.md", data)
    code, out = check(world, capsys)
    assert code == 1 and line in out and "Traceback" not in out, out
    for args in (["show"], ["show", "TE-1"], ["show", "T-1"]):
        code, out = run(world, capsys, *args)
        assert code == 0 and "run check" in out, out


def test_crlf_and_a_mark_at_the_start_are_read(world, capsys):
    world.put("TE-1/TE-1.md", "\ufeff" + epic().replace("\n", "\r\n"))
    world.put("TE-1/T-1.md", "\ufeff" + task().replace("\n", "\r\n"))
    assert check(world, capsys)[0] == 0


def test_a_file_that_cannot_be_read(world, capsys, monkeypatch):
    world.base()

    def held(path, *args, **kwargs):
        if str(path).endswith("T-1.md"):
            raise PermissionError(path)
        return open(path, *args, **kwargs)

    monkeypatch.setattr(at, "open", held, raising=False)
    code, out = check(world, capsys)
    assert code == 1 and "T-1: header: the file cannot be read (PermissionError)" in out, out


def test_places_and_lists(world, capsys):
    world.base()
    world.put("TE-1/T-2.md", task("T-2"))
    assert "T-2: order: is in no list: add it to TE-1's tasks" in check(world, capsys)[1]
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-2]"))
    assert "T-2: order: is listed twice" in check(world, capsys)[1]
    world.put("TE-1/TE-1.md", epic())
    os.remove(world.folder / "TE-1" / "T-2.md")

    world.put("single/T-2.md", task("T-2", helps="TE-1.1"))
    assert "T-2: helps: is TE-1.1, and the ticket lies in single/" in check(world, capsys)[1]
    world.put("single/T-2.md", task("T-2", helps="none"))
    assert check(world, capsys)[0] == 0  # no BACKLOG.md: a single task in no list is no fault
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2]"))
    assert "T-2: place: is in TE-1's tasks, and its ticket is single/T-2.md" in check(world, capsys)[1]
    world.put("TE-1/TE-1.md", epic())

    world.put("T-3.md", task("T-3", helps="none"))
    assert "T-3: place: a task's ticket is in" in check(world, capsys)[1]
    os.remove(world.folder / "T-3.md")
    world.put("TE-2/T-3.md", task("T-3", helps="TE-2.1"))
    assert "T-3: place: its folder says TE-2, and there is no ticket TE-2" in check(world, capsys)[1]
    os.remove(world.folder / "TE-2" / "T-3.md")
    world.put("single/TE-2.md", epic("TE-2", tasks="[T-9]"))
    assert "TE-2: place: an epic's ticket is TE-2/TE-2.md" in check(world, capsys)[1]
    os.remove(world.folder / "single" / "TE-2.md")

    world.put("TE-1/T-4.md", task("T-5"))
    assert "T-5: tid: is T-5, and the file is named T-4.md" in check(world, capsys)[1]
    os.remove(world.folder / "TE-1" / "T-4.md")
    world.put("TE-1/T-2.md", task("T-2"))
    assert "T-2: tid: two tickets have it" in check(world, capsys)[1]


def test_the_backlog(world, capsys):
    world.base()
    world.put("single/T-2.md", task("T-2", helps="none"))
    world.put("BACKLOG.md", "# The order\n\n- TE-1 shelves\n")
    out = check(world, capsys)[1]
    assert "T-2: order: is in no list: add it to BACKLOG.md" in out and "there is no BACKLOG" not in out
    world.put("BACKLOG.md", "- TE-1\n- T-2\n")
    assert check(world, capsys)[0] == 0
    world.put("BACKLOG.md", "- T-2\n")
    assert "TE-1: order: is in no list: add it to BACKLOG.md" in check(world, capsys)[1]
    world.put("BACKLOG.md", "- TE-1\n- T-2\n- T-1\n")
    assert "T-1: order: is listed twice: in TE-1's tasks and in BACKLOG.md" in check(world, capsys)[1]
    world.put("BACKLOG.md", "- TE-1\n- T-2\n- TE-7\n")
    assert "TE-7: BACKLOG.md: names an epic that has no ticket" in check(world, capsys)[1]
    world.put("BACKLOG.md", b"\xff\xfe\x00")
    assert "BACKLOG.md: file: cannot be read" in check(world, capsys)[1]
    # the order between an epic's task and a single one is known only through the backlog
    world.put("BACKLOG.md", "- TE-1\n- T-2\n")
    world.put("TE-1/T-1.md", task(needs="[T-2]"))
    assert "T-1: needs: T-2 comes after it in the order" in check(world, capsys)[1]


def test_the_order_and_a_circle(world, capsys):
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3]"))
    world.put("TE-1/T-1.md", task(needs="[T-2]"))
    world.put("TE-1/T-2.md", task("T-2"))
    world.put("TE-1/T-3.md", task("T-3"))
    code, out = check(world, capsys)
    assert code == 1 and "T-1: needs: T-2 comes after it in the order" in out and "circle" not in out
    world.put("TE-1/T-2.md", task("T-2", needs="[T-3]"))
    world.put("TE-1/T-3.md", task("T-3", needs="[T-1]"))
    out = check(world, capsys)[1]
    assert "T-1: needs: a circle: T-1, T-2, T-3 wait for each other" in out and out.count("circle") == 1


def test_a_need_of_a_task_listed_without_a_ticket_is_no_fault(world, capsys):
    world.base()
    world.put("TE-1/TE-1.md", epic(tasks="[T-9, T-1]"))
    world.put("TE-1/T-1.md", task(needs="[T-9]"))
    assert check(world, capsys)[0] == 0


def test_a_missing_folder_is_not_passed(world, capsys):
    code, out = run(world, capsys, "check", "--folder", "board/tsaks")
    assert code == 1 and "there is no folder" in out


# -------------------------------------------------------------------------------------------------------- show

def test_show_an_epic(world, capsys):
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4, T-9]"))
    world.put("TE-1/T-1.md", task(state="built", size="2 x 1"))
    world.put("TE-1/T-2.md", task("T-2", "Sort the books", state="in work", size="1 x 3", risky="yes"))
    world.put("TE-1/T-3.md", task("T-3", "Print a map", needs="[T-1, T-2, T-9]"))
    world.put("TE-1/T-4.md", task("T-4", "Old idea", state="dropped", size="3 x 3"))
    before = files(world)
    code, out = run(world, capsys, "show", "TE-1")
    assert code == 0 and files(world) == before
    assert "size: 6, the sum over 3 tasks; it leaves out 1 listed without a ticket" in out
    assert "risky: yes (T-2)" in out
    assert "Progress: 2 of 5 tasks done, 1 in work, 1 planned, 1 without a ticket\n" in out
    assert '"Done" means built, achieved, missed or dropped.' in out
    assert "Done:\n  T-1 |" in out and "In work:\n  T-2 |" in out and "Next, in this order:\n  T-3 |" in out
    assert "| built\n  T-4 | Old idea" in out and "| dropped\n" in out
    assert "WAITS FOR T-2 (in work), T-9 (no ticket)" in out and "T-1 (built)" not in out
    assert "Listed without a ticket" in out and "\n  T-9" in out


def test_show_one_task_says_how_full_it_is(world, capsys):
    world.base()
    assert "form: must-haves only" in run(world, capsys, "show", "T-1")[1]
    full = dict(today="Nothing yet.", proof="Look.", scope="Floors.", area="[x]", not_="[y]")
    world.put("TE-1/T-1.md", task(**full))
    assert "form: full" in run(world, capsys, "show", "T-1")[1]
    for key in full:
        world.put("TE-1/T-1.md", task(**{k: v for k, v in full.items() if k != key}))
        assert "form: must-haves only" in run(world, capsys, "show", "T-1")[1], key


def test_show_all_in_the_backlogs_order(world, capsys):
    world.base()
    world.put("single/T-2.md", task("T-2", "Mend a lamp", helps="none"))
    world.put("BACKLOG.md", "- T-2\n- TE-1\n")
    out = run(world, capsys, "show")[1]
    assert out.index("T-2 | Mend a lamp") < out.index("TE-1: Shelves")


def test_show_what_is_not_there(world, capsys):
    world.put("TE-1/TE-1.md", epic(tasks="[T-9]"))
    assert run(world, capsys, "show", "T-9") == (1, "atrio_tasks: T-9 has no ticket; TE-1 lists it\n")
    assert run(world, capsys, "show", "T-8") == (1, "atrio_tasks: T-8 has no ticket\n")


# --------------------------------------------------------------------------------------------------------- new

def test_a_number_is_never_used_again(world, capsys):
    """The proof of key result 1: make, drop, move, delete, and ask for the next number after each."""
    def new(expected, *extra):
        code, out = run(world, capsys, "new", "task", "A thing", *extra)
        assert code == 0 and "%s.md" % expected in out, out

    assert run(world, capsys, "new", "epic", "Shelves")[0] == 0
    new("T-1", "--in", "TE-1")
    new("T-2")
    world.commit()
    path = world.folder / "single" / "T-2.md"  # dropped
    path.write_bytes(path.read_bytes().replace(b"state: planned", b"state: dropped"))
    new("T-3")
    world.commit()
    (world.folder / "old").mkdir()  # moved and renamed: the old name stays in the history
    os.replace(world.folder / "single" / "T-3.md", world.folder / "old" / "gone.md")
    (world.folder / "old" / "gone.md").write_bytes(b"nothing left\n")
    new("T-4")
    world.commit()
    for name in ("single/T-4.md", "single/T-2.md", "old/gone.md"):  # deleted
        os.remove(world.folder.joinpath(*name.split("/")))
    world.commit()
    new("T-5")


def test_a_number_that_was_only_listed_is_used_up(world, capsys):
    world.put("TE-1/TE-1.md", epic(tasks="[T-30]"))
    assert "T-31.md" in run(world, capsys, "new", "task", "A thing")[1]
    os.remove(world.folder / "single" / "T-31.md")
    world.commit()
    world.put("TE-1/TE-1.md", epic(tasks="[T-2]"))  # T-30 now stands only in the history, in a removed line
    world.commit()
    assert "T-31.md" in run(world, capsys, "new", "task", "A thing")[1]


def test_a_number_on_another_branch_is_used_up(world, capsys):
    world.git("checkout", "-q", "-b", "side")
    world.put("single/T-7.md", task("T-7", helps="none"))
    world.commit()
    world.git("checkout", "-q", "-")
    world.folder.mkdir(parents=True, exist_ok=True)
    assert "T-8.md" in run(world, capsys, "new", "task", "A thing")[1]


def test_the_new_form_is_named_gap_by_gap(world, capsys):
    run(world, capsys, "new", "epic", "Shelves")
    run(world, capsys, "new", "task", "A thing", "--in", "TE-1")
    code, out = check(world, capsys)
    assert code == 1
    for line in ("TE-1: approved: is missing", "TE-1: Objective: still holds a gap",
                 "TE-1: Key results: still holds a gap", "TE-1: Definition of done: still holds a gap",
                 "T-1: type: is missing", "T-1: helps: is missing", "T-1: size: is missing",
                 "T-1: risky: is missing", "T-1: needs: is missing", "T-1: Objective: still holds a gap",
                 "T-1: Key results: still holds a gap", "T-1: Definition of done: still holds a gap"):
        assert line in out


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
@pytest.mark.parametrize("tasks, want", [("[T-1]", "[T-1, T-2]"), ("[]", "[T-2]")])
def test_in_changes_the_tasks_line_and_nothing_else(world, capsys, newline, tasks, want):
    text = "\ufeff" + (epic(tasks=tasks) + "A tail: tasks: []").replace("\n", newline)
    home = world.put("TE-1/TE-1.md", text)
    world.put("TE-1/T-1.md", task())
    assert run(world, capsys, "new", "task", "A thing", "--in", "TE-1")[0] == 0
    assert home.read_bytes() == text.replace("tasks: " + tasks, "tasks: " + want, 1).encode("utf-8")


def test_an_existing_file_is_never_overwritten(world, capsys, monkeypatch):
    path = world.put("single/T-1.md", "mine\n")
    monkeypatch.setattr(at, "next_number", lambda *a: 1)
    code, out = run(world, capsys, "new", "task", "A thing")
    assert code == 1 and "is there already" in out and path.read_bytes() == b"mine\n"


REFUSALS = [
    (["new", "task", "  "], "the title is one line"),
    (["new", "task", "two\nlines"], "the title is one line"),
    (["new", "task", "<a title>"], "the title is one line"),
    (["new", "epic", "E", "--in", "TE-1"], "an epic is in no epic"),
    (["new", "task", "T", "--approved", APPROVAL], "--approved is for an epic"),
    (["new", "task", "T", "--in", "T-1"], "--in takes an epic's number"),
    (["new", "task", "T", "--in", "TE-9"], "there is no ticket TE-9/TE-9.md"),
    (["new", "epic", "E", "--approved", "no.md"], "there is no file no.md"),
    (["new", "task", "T", "--folder", "board/tsaks"], "there is no folder"),
]


@pytest.mark.parametrize("args, why", REFUSALS, ids=[why + " " + args[2] for args, why in REFUSALS])
def test_each_refusal_of_new_writes_nothing(world, capsys, args, why):
    world.base()
    before = files(world)
    code, out = run(world, capsys, *args)
    assert code == 1 and why in out, out
    assert files(world) == before and not (world.root / "board" / "tsaks").exists()


def test_an_epic_whose_tasks_cannot_be_added_to(world, capsys):
    world.put("TE-1/TE-1.md", epic(tasks="T-1"))
    before = files(world)
    code, out = run(world, capsys, "new", "task", "A thing", "--in", "TE-1")
    assert code == 1 and "nothing was written" in out and files(world) == before


def test_an_approval_file_outside_the_project_is_refused(world, capsys, tmp_path):
    outside = tmp_path / "elsewhere.md"
    outside.write_text(APPROVED, encoding="utf-8")
    code, out = run(world, capsys, "new", "epic", "E", "--approved", str(outside))
    assert code == 1 and "outside the project" in out and files(world) == {}


def seat(world, name, session):
    world.put(".claude/atrio/seats/%s.json" % name,
              json.dumps({"session_id": session, "stamp": "2026-01-01T00:00:00+00:00"}), top=True)


SEATS = [
    ({"cto": "a"}, "a", None),
    ({"cto": "a"}, "b", "names another session"),
    ({"cto": "a"}, None, "names another session"),
    ({"tl": "b"}, "b", "holds the seat tl"),
    ({"tl-docs": "b"}, "b", "holds the seat tl-docs"),
    ({"architect": "b", "cto": "a"}, "b", "holds the seat architect"),
    ({"architect": "b"}, "b", "holds the seat architect"),
    ({"tl": "c"}, "b", None),
]


@pytest.mark.parametrize("seats, session, why", SEATS)
def test_only_the_cto_makes_tickets(world, capsys, monkeypatch, seats, session, why):
    world.base()
    for name, holder in seats.items():
        seat(world, name, holder)
    if session:
        monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)
    before = files(world)
    code, out = run(world, capsys, "new", "task", "A thing")
    if why is None:
        assert code == 0, out
    else:
        assert code == 1 and why in out and files(world) == before, out
    assert run(world, capsys, "check")[1] and run(world, capsys, "show", "TE-1")[0] == 0  # reading is for all


def test_a_broken_cto_seat_file_refuses(world, capsys):
    world.put(".claude/atrio/seats/cto.json", "{", top=True)
    code, out = run(world, capsys, "new", "task", "A thing")
    assert code == 1 and "type the CTO's role command" in out and files(world) == {}


def test_seats_that_cannot_be_listed_refuse(world, capsys, monkeypatch):
    def broken(root):
        raise ValueError(root)

    monkeypatch.setattr(atrio_guard, "read_seats", broken)
    code, out = run(world, capsys, "new", "task", "A thing")
    assert code == 1 and "the seat files cannot be judged (ValueError)" in out and files(world) == {}


def test_a_ticket_that_cannot_be_read_stops_the_numbering(world, capsys, monkeypatch):
    world.base()

    def held(path, *args, **kwargs):
        if str(path).endswith("T-1.md"):
            raise PermissionError(path)
        return open(path, *args, **kwargs)

    monkeypatch.setattr(at, "open", held, raising=False)
    before = sorted(p.name for p in world.folder.rglob("*"))
    code, out = run(world, capsys, "new", "task", "A thing")
    assert code == 1 and "so its numbers are not known" in out, out
    assert sorted(p.name for p in world.folder.rglob("*")) == before


def test_an_approval_file_the_header_or_the_reader_cannot_take(world, capsys):
    world.put("board/decisions/a,b.md", APPROVED, top=True)
    code, out = run(world, capsys, "new", "epic", "E", "--approved", "a,b.md")
    assert code == 1 and "holds a character that the header cannot" in out and files(world) == {}
    world.base()
    world.put("board/decisions/" + APPROVAL, b"\xff\xfe\x00", top=True)
    assert "TE-1: approved: %s cannot be read as UTF-8 text" % APPROVAL in check(world, capsys)[1]


@pytest.mark.parametrize("where", [".worktrees/lane", "../lane"], ids=["inside", "outside"])
def test_a_linked_worktree_makes_no_ticket(world, capsys, where):
    world.base()
    world.commit()
    lane = (world.root / where).resolve()
    world.git("worktree", "add", "-q", "-b", "lane", str(lane))
    before = sorted(p.name for p in lane.rglob("*.md"))
    code, out = run(world, capsys, "new", "task", "A thing", project=lane)
    assert code == 1 and "this is a worktree" in out, out
    assert sorted(p.name for p in lane.rglob("*.md")) == before


def test_without_history_no_number_is_guessed(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    bare = World(tmp_path / "plain")
    code, out = run(bare, capsys, "new", "task", "A thing")
    assert code == 1 and "so nothing was done" in out and files(bare) == {}
    bare.git("init", "-q")  # a repository with no commit has no history either
    code, out = run(bare, capsys, "new", "task", "A thing")
    assert code == 1 and "so nothing was done" in out and files(bare) == {}


def test_a_shallow_clone_makes_no_ticket(world, capsys, tmp_path):
    world.base()
    world.commit()
    world.commit()
    copy = tmp_path / "shallow"
    done = atrio_paths.run_git(["clone", "-q", "--depth", "1", world.root.as_uri(), str(copy)],
                               capture_output=True, timeout=30)
    assert done.returncode == 0, done.stderr
    code, out = run(world, capsys, "new", "task", "A thing", project=copy)
    assert code == 1 and "shallow clone" in out


@pytest.mark.parametrize("why", [FileNotFoundError("git"), subprocess.TimeoutExpired("git", 30)], ids=["none", "slow"])
def test_git_that_cannot_start_or_end(world, capsys, monkeypatch, why):
    def gone(*args, **kwargs):
        raise why

    monkeypatch.setattr(at.atrio_paths, "run_git", gone)
    code, out = run(world, capsys, "new", "task", "A thing")
    assert code == 1 and "git failed" in out and files(world) == {}


# ---------------------------------------------------------------------------------------------------- approved

@pytest.mark.parametrize("given", [APPROVAL, "board/decisions/" + APPROVAL])
def test_the_approved_text_is_copied_and_passes(world, capsys, given):
    code, out = run(world, capsys, "new", "epic", "Shelves", "--approved", given)
    assert code == 0 and "copied word for word" in out, out
    text = (world.folder / "TE-1" / "TE-1.md").read_text(encoding="utf-8")
    assert "approved: %s\n" % APPROVAL in text
    assert "## Objective\nMake the shelves easy to find.\n" in text
    assert "1. Every shelf has a label.\n2. A visitor finds a book in a minute.\n" in text
    out = check(world, capsys)[1]
    assert "word for word" not in out and "TE-1: Objective" not in out and "TE-1: Key results" not in out


HEADINGS = "## Objective\nMake it\nshine.\n\n## Key results\n1. It shines.\n2. It stays\n   so.\n"


@pytest.mark.parametrize("text, objective, results", [
    (HEADINGS, "Make it shine.", ["It shines.", "It stays so."]),
    ("No such lines at all.\n", None, None),
    (APPROVED + APPROVED, None, None),  # two of each: which one is meant cannot be told
    (APPROVED.replace("TE-1 as", "TE-4 as"), None, None),  # approved for another epic
    (APPROVED.replace("(2)", "(3)"), "Make the shelves easy to find.", None),
    (APPROVED.replace(" (2) A visitor finds a book in a minute.", ""), "Make the shelves easy to find.", None),
])
def test_only_what_is_certain_is_copied(text, objective, results):
    assert at.approved_text(text, "TE-1") == (objective, results)


def test_an_uncertain_approval_leaves_the_gap_and_says_so(world, capsys):
    world.put("board/decisions/yes.md", "Yes, build it.\n", top=True)
    code, out = run(world, capsys, "new", "epic", "Shelves", "--approved", "yes.md")
    assert code == 0 and out.count("not found for certain") == 2
    assert "<what we want to achieve" in (world.folder / "TE-1" / "TE-1.md").read_text(encoding="utf-8")


def test_the_folder_has_one_name():
    source = Path(at.__file__).read_text(encoding="utf-8")
    assert source.count('TICKETS = "tasks"') == 1
    assert '"board/tasks"' not in source  # the board's folder is the project's own, from its config


# ------------------------------------------------------------------------------------------- after the first review

def test_a_number_stays_used_after_the_folder_has_moved(world, capsys):
    """Tickets and an order file committed and deleted in the old folder, which then moves to the new one."""
    world.put("briefs/tasks/TE-1/T-5.md", task("T-5"), top=True)
    world.put("briefs/tasks/single/T-6.md", task("T-6", helps="none"), top=True)
    world.put("briefs/tasks/TE-3/TE-3.md", epic("TE-3"), top=True)
    world.put("briefs/tasks/BACKLOG.md", "- T-9 an idea\n", top=True)
    world.commit()
    os.remove(world.root / "briefs" / "tasks" / "single" / "T-6.md")
    os.remove(world.root / "briefs" / "tasks" / "TE-3" / "TE-3.md")
    world.put("briefs/tasks/BACKLOG.md", "- TE-1\n", top=True)
    world.commit()
    world.folder.rmdir()  # the new place, empty until the move
    os.replace(world.root / "briefs" / "tasks", world.folder)
    world.commit()
    assert "T-10.md" in run(world, capsys, "new", "task", "A thing")[1]
    assert "TE-4.md" in run(world, capsys, "new", "epic", "More")[1]


@pytest.mark.parametrize("approved", ["", "[]", "[ ]", "[,]", "<the decision file>", "[<the decision file>]",
                                      "[<a>, <b>]"])
def test_an_approval_with_no_entry_is_missing(world, capsys, approved):
    world.base()
    world.put("TE-1/TE-1.md", epic(approved=approved, objective="Nobody approved this."))
    code, out = check(world, capsys)
    assert code == 1 and "TE-1: approved: is missing" in out, out


@pytest.mark.parametrize("approved, line", [("[<a gap>, %s]" % APPROVAL, "there is no file <a gap>"),
                                            ("[" + APPROVAL, "there is no file [" + APPROVAL)])
def test_an_approval_entry_that_is_no_file_is_named(world, capsys, approved, line):
    world.base()
    world.put("TE-1/TE-1.md", epic(approved=approved))
    assert "TE-1: approved: " + line in check(world, capsys)[1]


def refuse(monkeypatch, name, ending):
    real = getattr(os, name)

    def held(*args):
        if str(args[-1]).endswith(ending):
            raise PermissionError(args[-1])
        return real(*args)

    monkeypatch.setattr(at.os, name, held)


def test_a_failed_in_leaves_nothing_behind(world, capsys, monkeypatch):
    world.base()
    home = world.folder / "TE-1" / "TE-1.md"
    before = files(world)
    os.chmod(home, 0o444)  # on Windows the temporary file takes this over and must still go
    with monkeypatch.context() as patch:
        refuse(patch, "replace", "TE-1.md")
        code, out = run(world, capsys, "new", "task", "A thing", "--in", "TE-1")
    os.chmod(home, 0o644)
    assert code == 1 and "taken back; nothing was written" in out, out
    assert files(world) == before
    assert "T-2.md" in run(world, capsys, "new", "task", "A thing", "--in", "TE-1")[1]  # no stray, no lock


def test_a_ticket_that_cannot_be_taken_back_is_said(world, capsys, monkeypatch):
    world.base()
    home = world.folder / "TE-1" / "TE-1.md"
    before = files(world)
    refuse(monkeypatch, "replace", "TE-1.md")
    refuse(monkeypatch, "remove", "T-2.md")
    code, out = run(world, capsys, "new", "task", "A thing", "--in", "TE-1")
    assert code == 1 and "TE-1/T-2.md is written and T-2 is not in TE-1's tasks" in out, out
    assert sorted(files(world)) == sorted(list(before) + ["TE-1/T-2.md"]) and home.read_bytes() == before["TE-1/TE-1.md"]


def test_a_second_new_while_one_runs_is_refused(world, capsys, monkeypatch):
    world.base()
    write, second = at.atrio_asks._write, []

    def overlapped(path, text, **kwargs):
        if not second:
            second.append(None)
            with pytest.raises(at.Stop) as why:
                at.new(str(world.root), str(world.folder), "task", "Another", "TE-1")
            second[0] = str(why.value)
        write(path, text, **kwargs)

    monkeypatch.setattr(at.atrio_asks, "_write", overlapped)
    assert run(world, capsys, "new", "task", "A thing")[0] == 0
    assert "another `new`, `take`, `wait` or `built` runs" in second[0] and at.LOCK in second[0]
    assert not (world.root / ".git" / at.LOCK).exists() and not (world.folder / "TE-1" / "T-2.md").exists()


NAMED = [
    (dict(needs="[T-2]"), {}, "T-1: needs: T-2 is dropped"),
    (dict(needs="[TE-1]"), {}, "T-1: needs: TE-1 is an epic: name the task of that epic that must be built"),
    ({}, dict(state="achieved"), "TE-1: state: is achieved, and T-1 is planned"),
    ({}, dict(state="achieved", tasks="[T-9]"), "TE-1: state: is achieved, and T-9 is without a ticket"),
    (dict(done="- [ ]"), {}, "T-1: Definition of done: is missing"),
    (dict(objective="-"), {}, "T-1: Objective: is missing"),
    (dict(objective="* [x]"), {}, "T-1: Objective: is missing"),
    (dict(results="1."), {}, "T-1: Key results: is missing"),
]


@pytest.mark.parametrize("of_task, of_epic, line", NAMED, ids=[n[2] + " " + str(i) for i, n in enumerate(NAMED)])
def test_check_names_what_the_review_found(world, capsys, of_task, of_epic, line):
    world.base()
    world.put("TE-1/TE-1.md", epic(**{"tasks": "[T-1, T-2]", **of_epic}))
    world.put("TE-1/T-1.md", task(**of_task))
    world.put("TE-1/T-2.md", task("T-2", state="dropped"))
    code, out = check(world, capsys)
    assert code == 1 and line in out, out


def test_an_achieved_epic_and_a_finished_task_may_hold_these(world, capsys):
    world.base()
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3]", state="achieved"))
    world.put("TE-1/T-1.md", task(state="built", needs="[T-3]"))
    world.put("TE-1/T-2.md", task("T-2", state="dropped", needs="[T-3]"))
    world.put("TE-1/T-3.md", task("T-3", state="missed"))
    code, out = check(world, capsys)
    assert "is achieved, and" not in out and "is dropped" not in out, out


@pytest.mark.parametrize("title", ["a\x1bb", "a\x00b", "a\tb", "a\x9bb"])
def test_new_refuses_control_characters(world, capsys, title):
    world.base()
    before = files(world)
    code, out = run(world, capsys, "new", "task", title)
    assert code == 1 and "without control characters" in out and files(world) == before, out


def test_new_refuses_them_from_the_approval_file_too(world, capsys):
    world.put("board/decisions/esc.md", APPROVED.replace("find", "fi\x1bnd"), top=True)
    code, out = run(world, capsys, "new", "epic", "E", "--approved", "esc.md")
    assert code == 1 and "holds a control character" in out and files(world) == {}


def test_control_characters_are_shown_escaped(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(title="a\x1b[2Jb", objective="x\x07y", needs="[T-\x1b]"))
    for args in (["show", "T-1"], ["show", "TE-1"], ["show"], ["check"]):
        out = run(world, capsys, *args)[1]
        assert "\x1b" not in out and "\x07" not in out and "\\x1b" in out, out


def test_a_web_address_alone_is_no_gap(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(done="- [ ] Read:\n<https://example.org/page>"))
    assert check(world, capsys)[0] == 0
    world.put("TE-1/T-1.md", task(done="<see https://example.org/page>"))
    assert "Definition of done: still holds a gap" in check(world, capsys)[1]


# ------------------------------------------------------------------------------------------- after the second review

@pytest.mark.parametrize("backlog", [True, False], ids=["order", "circle"])
def test_an_epic_in_needs_is_named(world, capsys, backlog):
    """The two cases that passed: an order against an epic, and two epics whose tasks wait for each other."""
    world.base()
    if backlog:
        world.put("single/T-9.md", task("T-9", helps="none", needs="[TE-1]"))
        world.put("BACKLOG.md", "- T-9\n- TE-1\n")
        named = [("T-9", "TE-1")]
    else:
        world.put("TE-2/TE-2.md", epic("TE-2", tasks="[T-2]"))
        world.put("TE-1/T-1.md", task(needs="[TE-2]"))
        world.put("TE-2/T-2.md", task("T-2", helps="TE-2.1", needs="[TE-1]"))
        named = [("T-1", "TE-2"), ("T-2", "TE-1")]
    code, out = check(world, capsys)
    assert code == 1
    for tid, need in named:
        assert "%s: needs: %s is an epic: name the task" % (tid, need) in out, out


BUILT = ("built", "achieved", "missed")
OVER = BUILT + ("dropped",)
EVERY = ("planned", "in work") + OVER + (None,)
# state: (its tasks may be, what it needs may be)
ALLOWED = {"planned": (EVERY, ("planned", "in work", None) + BUILT), "in work": (EVERY, BUILT),
           "built": (OVER, BUILT), "achieved": (OVER, BUILT), "missed": (OVER, EVERY), "dropped": (OVER, EVERY)}


@pytest.mark.parametrize("state", list(ALLOWED))
def test_the_table_of_states(world, capsys, state):
    for other in EVERY:
        world.base()
        world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2]", state=state))
        world.put("TE-1/T-1.md", task(state="dropped"))
        path = world.put("TE-1/T-2.md", task("T-2", state=other or "planned"))
        if other is None:
            os.remove(path)
        out = check(world, capsys)[1]
        assert ("TE-1: state: is %s, and T-2" % state in out) == (other not in ALLOWED[state][0]), (other, out)
        world.put("TE-1/TE-1.md", epic(tasks="[T-2, T-1]"))
        world.put("TE-1/T-1.md", task(state=state, needs="[T-2]"))
        out = check(world, capsys)[1]
        assert ("T-1: needs: T-2 is" in out) == (other not in ALLOWED[state][1]), (other, out)


def test_the_page_shows_the_table(world):
    page = (Path(at.__file__).parent.parent / "docs" / "tasks.md").read_text(encoding="utf-8")

    def said(states):
        if states == EVERY:
            return "anything"
        if "planned" in states:
            return "anything but dropped"
        return ", ".join(states)

    for state, (tasks, needs) in ALLOWED.items():
        assert "| %s | %s | %s |\n" % (state, said(tasks), said(needs)) in page


def numbered(world, capsys, expected, project=None):
    code, out = run(world, capsys, "new", "task", "A thing", project=project)
    assert code == 0 and "single/%s.md" % expected in out, out


def test_a_number_that_stood_only_in_merge_commits_is_used_up(world, capsys):
    def merge(branch, change):
        world.git("checkout", "-q", "-b", branch)
        world.put(branch + ".txt", "x", top=True)
        world.commit()
        world.git("checkout", "-q", "-")
        world.git("merge", "-q", "--no-ff", "--no-commit", branch)
        change()
        world.commit()

    path = world.folder / "single" / "T-50.md"
    merge("one", lambda: world.put("single/T-50.md", task("T-50", helps="none")))
    merge("two", lambda: os.remove(path))
    path.parent.mkdir(parents=True, exist_ok=True)
    numbered(world, capsys, "T-51")


def test_a_number_in_a_file_git_calls_binary_is_used_up(world, capsys):
    world.put(".gitattributes", "*.md -diff\n", top=True)
    world.put("BACKLOG.md", "- T-40\n")
    world.commit()
    os.remove(world.folder / "BACKLOG.md")
    world.commit()
    numbered(world, capsys, "T-41")


def test_relative_paths_in_gits_config_hide_no_number(world, capsys):
    """The project lies below the git root, and the number stood outside the project."""
    world.git("config", "diff.relative", "true")
    path = world.put("old/single/T-20.md", task("T-20", helps="none"), top=True)
    world.commit()
    os.remove(path)
    world.commit()
    (world.root / "sub" / "board" / "tasks").mkdir(parents=True)
    numbered(world, capsys, "T-21", project=world.root / "sub")


def test_an_interrupt_takes_the_ticket_back(world, capsys, monkeypatch):
    world.base()
    before = files(world)

    def stopped(*args):
        raise KeyboardInterrupt

    monkeypatch.setattr(at, "_replace", stopped)
    try:  # one that gets out would end the whole test run
        code, out = run(world, capsys, "new", "task", "A thing", "--in", "TE-1")
    except KeyboardInterrupt:
        pytest.fail("the interrupt was not caught")
    assert code == 1 and "(KeyboardInterrupt), so the new ticket was taken back" in out, out
    assert files(world) == before and not (world.root / ".git" / at.LOCK).exists()


def test_a_title_makes_no_column(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(title="a | WAITS FOR T-9 (planned)"))
    out = run(world, capsys, "show", "TE-1")[1]
    assert "T-1 | a \\x7c WAITS FOR T-9 (planned) | size 1 x 1" in out, out


@pytest.mark.parametrize("char", ["\u202e", "\u2028", "\u2029", "\u2066", "\u200f", "\u061c"],
                         ids=lambda c: "%04x" % ord(c))
def test_direction_and_line_characters_are_escaped(world, capsys, char):
    world.base()
    world.put("TE-1/T-1.md", task(title="a%sb" % char, objective="x%sy" % char))
    out = run(world, capsys, "show", "T-1")[1]
    assert char not in out and out.count("\\u%04x" % ord(char)) == 2, out


def test_show_names_the_parts_it_leaves_out(world, capsys):
    world.base()
    assert "not printed here" not in run(world, capsys, "show", "T-1")[1]
    world.put("TE-1/T-1.md", task() + "\n## Design\nShelves.\n\n## Result\nNone.\n")
    out = run(world, capsys, "show", "T-1")[1]
    assert "not printed here, read TE-1/T-1.md: Design, Result" in out and "Shelves." not in out, out


def test_what_is_no_ticket_by_its_name_is_a_note(world, capsys):
    world.base()
    world.put("README.md", "How we work.\n")
    world.put("TE-1/T-7.MD", task("T-7"))
    world.put("single/T-6.md/keep.txt", "x")
    code, out = check(world, capsys)
    assert code == 0 and "2 tickets, no fault" in out, out
    for where in ("README.md", "TE-1/T-7.MD", "single/T-6.md/keep.txt"):
        assert out.count("note: %s: not a ticket by its name" % where) == 1, out
    assert "note: single/T-6.md: is a folder, not a ticket" in out, out


# ------------------------------------------------------------------------------------------- the queue (ticket T-12)

FULL = dict(state="planned", today="Nothing yet.", proof="Look.", scope="Floors.", area="[tools/a.py]", not_="[board/]")


def full(tid="T-1", title="Label the shelves", **change):
    """A ticket ready to build, with files of its own."""
    return task(tid, title, **{**FULL, "area": "[tools/%s.py]" % tid, **change})


def working(tid, seat="tl", **change):
    return full(tid, state="in work", seat=seat, **change)


@pytest.fixture
def desk(world, monkeypatch):
    """TE-1 with T-1 to T-4, all full; the seats cto (session C), tl (A) and tl-docs (B); this window is tl."""
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4]"))
    for n in range(1, 5):
        world.put("TE-1/T-%d.md" % n, full("T-%d" % n, "Task %d" % n))
    for name, session in (("cto", "C"), ("tl", "A"), ("tl-docs", "B"), ("architect", "D")):
        seat(world, name, session)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    return world


def refused(world, capsys, why, *args):
    """The command exits 1 with these words and changes no file."""
    before = files(world)
    code, out = run(world, capsys, *args)
    assert code == 1 and why in out, out
    assert files(world) == before and not (world.root / ".git" / at.LOCK).exists()
    return out


def done(world, capsys, *args):
    code, out = run(world, capsys, *args)
    assert code == 0, out
    return out


def text_of(world, tid):
    return (world.folder / "TE-1" / (tid + ".md")).read_bytes().decode("utf-8")


@pytest.mark.parametrize("newline", ["\n", "\r\n"])
def test_a_task_from_take_to_built_changes_its_header_lines_only(desk, capsys, newline):
    before = "\ufeff" + (full(mood="a hand's own line") + "\nstate: planned\nseat: none").replace("\n", newline)
    desk.put("TE-1/T-1.md", before)
    line = "state: planned" + newline

    def now(*lines):
        assert text_of(desk, "T-1") == before.replace(line, "".join(x + newline for x in lines), 1)

    done(desk, capsys, "take", "T-1")
    now("state: in work", "seat: tl")
    done(desk, capsys, "wait", "T-1", "the reader's answer", "--on", "cto")
    now("state: in work", 'waits: "the reader\'s answer"', "seat: tl")
    assert "it waited for: the reader's answer" in done(desk, capsys, "take", "T-1")
    now("state: in work", "seat: tl")
    done(desk, capsys, "built", "T-1", "--went", "2x2")
    now("state: built", "went: 2 x 2", "seat: tl")
    assert "no fault" in done(desk, capsys, "check")


NOT_FULL = [
    (dict(objective=None), "Objective: is missing"),
    (dict(risky="little"), "risky: is 'little'"),
    (dict(today=None), "not full: Today"),
    (dict(proof="<how>"), "not full: Proof"),
    (dict(scope="- [ ]"), "not full: Out of scope"),
    (dict(area=None), "not full: `area`: missing or no list"),
    (dict(area="tools/a.py"), "not full: `area`: missing or no list"),
    (dict(area="[]"), "not full: `area`: missing or no list"),
    (dict(not_=None), "not full: `not`: missing or no list"),
    (dict(size="3 x 1"), "its complexity is 3, and no design is named"),
    (dict(size="3 x 3"), "its complexity is 3, and no design is named"),
    (dict(risky="yes"), "risky, and no design is named"),
    (dict(risky="yes", design="<whose>"), "risky, and no design is named"),
    (dict(needs="[T-2]"), "needs T-2 (planned)"),
    (dict(needs="[T-9]"), "needs: 'T-9' is no ticket"),
    (dict(seat="tl-docs"), "it is planned and has a line `seat:`"),
    (dict(waits='"stopped: by the CEO"'), "it is planned and has a line `waits:`"),
]


@pytest.mark.parametrize("change, why", NOT_FULL, ids=["%d %s" % (n, w) for n, (_, w) in enumerate(NOT_FULL)])
def test_take_and_next_refuse_a_ticket_not_ready(desk, capsys, change, why):
    change = dict(change)
    design = change.pop("design", None)
    desk.put("TE-1/T-1.md", full(**change) + ("\n## Design\n%s\n" % design if design else ""))
    assert "T-1 (TE-1/T-1.md) cannot be taken" in refused(desk, capsys, why, "take", "T-1")
    out = done(desk, capsys, "next")
    assert out.startswith("T-2: Task 2\n") and "Passed over:\n  T-1: " in out and why in out, out
    row = [line for line in done(desk, capsys, "queue").splitlines() if line.startswith("  1. T-1 |")]
    assert "BLOCKED: " in row[0] and why in row[0]


@pytest.mark.parametrize("change", [dict(risky="yes"), dict(size="3 x 1")])
def test_a_named_design_lets_it_through(desk, capsys, change):
    desk.put("TE-1/T-1.md", full(**change) + "\n## Design\nThe Architect's, held privately.\n")
    done(desk, capsys, "take", "T-1")


@pytest.mark.parametrize("size, design", [("2 x 3", ""), ("3 x 2", "The Architect's."), ("3 x 3", "The Architect's.")])
def test_a_large_task_is_a_task_like_any_other(desk, capsys, size, design):
    desk.put("TE-1/T-1.md", full(size=size) + ("\n## Design\n%s\n" % design if design else ""))
    assert "no fault" in done(desk, capsys, "check")
    assert done(desk, capsys, "next").startswith("T-1: ")
    row = [line for line in done(desk, capsys, "queue").splitlines() if line.startswith("  1. T-1 |")]
    assert "size %s" % size in row[0] and "BLOCKED" not in row[0]
    done(desk, capsys, "take", "T-1")


@pytest.mark.parametrize("entry", ["tools/a.py tools/b.py", "'tools/a.py'", "tools\\a.py", "tools/{a", "/tools", "~/a",
                                   "../a", "tools/../a", "C:/a", "!tools", "a#b", "<files>", "tools/a.py.", "tools./a",
                                   "tools/A_~1.PY", "tools/a.py\u200b"])
def test_a_path_that_can_be_read_two_ways_is_refused(desk, capsys, entry):
    desk.put("TE-1/T-1.md", full(area="[tools/ok.py, %s]" % entry))
    refused(desk, capsys, "which is no plain path", "take", "T-1")
    desk.put("TE-1/T-1.md", working("T-1", "tl-docs", area="[%s]" % entry))
    refused(desk, capsys, "T-1 is in work, and its files are not known", "take", "T-2")


@pytest.mark.parametrize("ours, theirs, shared", [
    ("tools/a.py", "tools/a.py", True), ("tools/a.py", "tools/", True), ("tools", "tools/a.py", True),
    ("tools/a.py", "tools/a.pyc", False), ("tools/a", "tools/ab", False), ("Tools/A.py", "./tools//a.py", True),
    ("tools/test_*.py", "tools/a.py", True), ("*.md", "tools/a.py", True), ("docs/*.md", "tools/a.py", False),
    (".", "tools/a.py", True), ("docs/\u00e9.md", "docs/e\u0301.md", True)])
@pytest.mark.parametrize("waits", [None, '"an answer"'], ids=["runs", "waits"])
def test_a_file_of_another_seats_task(desk, capsys, ours, theirs, shared, waits):
    desk.put("TE-1/T-1.md", working("T-1", "tl-docs", area="[notes.txt, %s]" % theirs, waits=waits))
    desk.put("TE-1/T-2.md", full("T-2", area="[one.txt, %s]" % ours))
    if shared:
        refused(desk, capsys, "its %s belongs to T-1, in work at tl-docs" % ours, "take", "T-2")
    else:
        done(desk, capsys, "take", "T-2")


def test_two_tasks_that_wait_with_one_file_are_each_taken_up_again(desk, capsys, monkeypatch):
    desk.put("TE-1/T-1.md", working("T-1", waits='"an answer"', area="[docs/page.md]"))
    desk.put("TE-1/T-2.md", working("T-2", "tl-docs", waits='"a key"', area="[docs/]"))
    desk.put("TE-1/T-3.md", full("T-3", area="[docs/page.md]"))
    done(desk, capsys, "take", "T-1")
    refused(desk, capsys, "its docs/page.md belongs to T-2, in work at tl-docs", "take", "T-3")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "B")
    done(desk, capsys, "take", "T-2")  # the other one is in work by now and does not wait
    assert "warning: T-1 (tl) and T-2 (tl-docs) are both in work" in done(desk, capsys, "check")


@pytest.mark.parametrize("change, named", [({}, True), ({"waits": '"x"'}, False), ({"seat": "tl"}, False),
                                           ({"area": "[docs/other.md]"}, False), ({"state": "built"}, False)],
                         ids=["both", "one waits", "one seat", "other files", "one is built"])
def test_check_warns_of_two_tasks_in_work_with_one_file(desk, capsys, change, named):
    desk.put("TE-1/T-1.md", working("T-1", area="[docs/page.md]"))
    desk.put("TE-1/T-2.md", full("T-2", **{"state": "in work", "seat": "tl-docs", "area": "[docs/]", **change}))
    out = done(desk, capsys, "check")
    assert out.count("warning: ") == named and "no fault" in out, out
    assert ("warning: T-1 (tl) and T-2 (tl-docs) are both in work with docs/page.md" in out) == named, out


def test_files_of_a_task_not_in_work_or_of_the_same_seat_are_free(desk, capsys):
    desk.put("TE-1/T-1.md", working("T-1", waits='"x"', area="[tools/]"))
    desk.put("TE-1/T-3.md", full("T-3", state="built", seat="tl-docs", area="[tools/]"))
    done(desk, capsys, "take", "T-2")


def test_take_refuses_by_state_seat_and_kind(desk, capsys, monkeypatch):
    refused(desk, capsys, "TE-1 is an epic: take one of its tasks", "take", "TE-1")
    refused(desk, capsys, "T-9 has no ticket", "take", "T-9")
    desk.put("TE-1/T-4.md", full("T-4", state="built"))
    refused(desk, capsys, "T-4 is built already", "take", "T-4")
    done(desk, capsys, "take", "T-1")
    refused(desk, capsys, "T-1 is in work at this seat already", "take", "T-1")
    refused(desk, capsys, "this seat has T-1 in work already", "take", "T-2")
    refused(desk, capsys, "this seat has T-1 in work already", "next")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "B")
    refused(desk, capsys, "T-1 is in work at tl", "take", "T-1")
    done(desk, capsys, "take", "T-2")
    assert "seat: tl-docs\n" in text_of(desk, "T-2")


def test_a_task_of_an_epic_that_is_over_or_cannot_be_read(desk, capsys):
    desk.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4]", state="dropped"))
    refused(desk, capsys, "its epic TE-1 is dropped", "take", "T-1")
    desk.put("TE-1/TE-1.md", epic(tasks="T-1, T-2"))
    refused(desk, capsys, "the tasks of TE-1 cannot be read", "take", "T-1")
    refused(desk, capsys, "the tasks of TE-1 cannot be read", "next", "TE-1")


UNSURE = [
    (working("T-4", None), "T-4 is in work, and no line `seat: tl`"),
    (working("T-4", "TL"), "T-4 is in work, and no line `seat: tl`"),
    (working("T-4", "cto"), "T-4 is in work, and no line `seat: tl`"),
    (working("T-4", "tl-docs", area=None), "T-4 is in work, and its files are not known"),
    (working("T-4").replace("state: in work", "state in work"), "T-4: its header cannot be read for certain"),
    (working("T-4").replace("state: in work", "state: planned\nstate: in work"), "T-4: its header cannot be read"),
    (full("T-4", state="In work"), "T-4: its header cannot be read for certain"),
    (working("T-4", Waits="stopped: by hand"), "T-4: its header cannot be read for certain"),
    (b"", "T-4: its header cannot be read for certain"),
    (full("T-4", State="in work"), "T-4: its header cannot be read for certain, so it may be in work"),
    (full("T-4").replace("state: planned", "state: planned\n state: in work"), "T-4: its header cannot be read"),
    (working("T-4", "tl-docs").replace("size:", "went 1x1\nsize:"), "T-4: its header cannot be read for certain, and"),
]


@pytest.mark.parametrize("data, why", UNSURE, ids=["no seat", "TL", "cto", "no area", "line", "twice", "case", "key", "empty",
                                                    "two keys", "indented", "slip in work"])
def test_nothing_is_taken_beside_a_task_in_doubt(desk, capsys, data, why):
    desk.put("TE-1/T-4.md", data)
    refused(desk, capsys, why, "take", "T-1")
    refused(desk, capsys, why, "next")
    assert "Nothing can be taken until this is mended:\n  " + why in done(desk, capsys, "queue")


@pytest.mark.parametrize("state", ["planned", "built", "achieved"])
@pytest.mark.parametrize("slip", ["a stray line", "made: 2026-01-01"], ids=["line", "twice"])
def test_a_slip_in_a_ticket_not_in_work_stops_that_ticket_alone(desk, capsys, state, slip):
    desk.put("TE-1/T-4.md", full("T-4", state=state, went="1 x 1").replace("\n---\n", "\n%s\n---\n" % slip, 1))
    assert "Nothing can be taken" not in done(desk, capsys, "queue")
    assert done(desk, capsys, "next").startswith("T-1: ")
    refused(desk, capsys, "T-4", "take", "T-4")
    done(desk, capsys, "take", "T-1")


def test_the_queue_calls_nothing_free_while_all_is_stopped(desk, capsys):
    row = "  1. T-1 | Task 1 | size 1 x 1 | nothing %sblocks it\n"
    assert row % "" in done(desk, capsys, "queue")
    done(desk, capsys, "pause", "x", "--ceo", "stop")
    assert row % "else " in done(desk, capsys, "queue")
    (desk.folder / "PAUSED.md").unlink()
    desk.put("TE-1/T-4.md", b"")
    assert row % "else " in done(desk, capsys, "queue")


def test_nothing_is_taken_beside_a_number_with_two_tickets(desk, capsys):
    desk.put("single/T-4.md", working("T-4", "tl-docs", helps="none"))
    refused(desk, capsys, "two tickets are T-4: TE-1/T-4.md and single/T-4.md", "take", "T-1")


SEATED = [("take", "T-2"), ("wait", "T-1", "x"), ("built", "T-1", "--went", "1x1")]


@pytest.mark.parametrize("args", SEATED, ids=[a[0] for a in SEATED])
@pytest.mark.parametrize("session, holds", [("C", "the seat cto"), ("D", "the seat architect"), ("X", "no seat"),
                                            (None, "no seat")])
def test_only_a_team_lead_takes_waits_and_builds(desk, capsys, monkeypatch, args, session, holds):
    desk.put("TE-1/T-1.md", working("T-1"))
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID")
    if session:
        monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)
    refused(desk, capsys, "a Team Lead's, and this window holds " + holds, *args)


def test_a_broken_seat_file_refuses_a_window_whose_seat_is_not_known(desk, capsys, monkeypatch):
    desk.put(".claude/atrio/seats/tl-docs.json", "{", top=True)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "B")
    refused(desk, capsys, "the seat files cannot be judged", "take", "T-1")
    done(desk, capsys, "queue")  # reading is for all
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    done(desk, capsys, "take", "T-1")


# -- wait and built

def test_wait_frees_the_seat_and_two_is_the_most(desk, capsys):
    done(desk, capsys, "take", "T-1")
    done(desk, capsys, "wait", "T-1", "an answer", "--on", "architect")
    refused(desk, capsys, "T-1 waits for: an answer; take it up first", "built", "T-1", "--went", "1x1")
    out = done(desk, capsys, "next")
    assert out.startswith("T-2: Task 2\n") and "T-1: in work at tl, waits for: an answer" in out
    done(desk, capsys, "take", "T-2")
    refused(desk, capsys, "this seat has T-2 in work already", "take", "T-1")
    done(desk, capsys, "wait", "T-2", "a key", "--on", "thing")
    done(desk, capsys, "take", "T-3")
    refused(desk, capsys, "T-1 and T-2 wait at this seat already, and 2 is the most", "wait", "T-3", "a third",
            "--on", "cto")
    out = done(desk, capsys, "queue")
    assert re.search(r"In work:\n  T-3 \| Task 3 \| tl\n\nWaits:\n  T-1 \| Task 1 \| tl \| waits for: an answer \| "
                     r"on: architect, since 20\S+Z\n  T-2 \|", out), out


def test_wait_and_built_are_for_this_seats_task_in_work(desk, capsys):
    desk.put("TE-1/T-1.md", working("T-1", "tl-docs"))
    for args in (("wait", "%s", "x"), ("built", "%s", "--went", "1x1")):
        for tid in ("T-1", "T-2"):
            refused(desk, capsys, "%s is no task in work at this seat (tl)" % tid, *[a.replace("%s", tid) for a in args])
    desk.put("TE-1/T-1.md", working("T-1").replace("size:", "seat: tl-docs\nsize:"))
    refused(desk, capsys, "T-1 cannot be read for certain", "built", "T-1", "--went", "1x1")
    desk.put("TE-1/T-1.md", working("T-1"))
    desk.put("single/T-1.md", working("T-1", helps="none"))
    refused(desk, capsys, "T-1 cannot be read for certain", "wait", "T-1", "x")
    refused(desk, capsys, "TE-1 is no task in work", "wait", "TE-1", "x")


def test_a_new_sentence_takes_the_place_of_the_old_one(desk, capsys, monkeypatch):
    desk.put("TE-1/T-1.md", working("T-1"))
    desk.put("TE-1/T-2.md", working("T-2", waits='"a key"'))  # two wait already: this one is no third
    times = iter("2026-01-02T10:0%d:00Z" % n for n in (1, 2))
    monkeypatch.setattr(at, "_now", lambda: next(times))
    done(desk, capsys, "wait", "T-1", "an answer", "--on", "architect")
    out = done(desk, capsys, "wait", "T-1", "the paint", "--on", "thing")
    assert "T-1 waits for: the paint" in out and "before, it waited for: an answer" in out, out
    assert text_of(desk, "T-1").count("waits:") == 1 and 'waits: "the paint"' in text_of(desk, "T-1")
    assert [(row["for"], row["on"]) for row in steps_of(desk)] == [("an answer", "architect"), ("the paint", "thing")]
    assert "waits for: the paint | on: thing, since 2026-01-02T10:02:00Z\n" in done(desk, capsys, "queue")


def test_a_stop_is_not_talked_away_by_a_new_sentence(desk, capsys):
    desk.put("TE-1/T-1.md", working("T-1"))
    done(desk, capsys, "wait", "T-1", "an answer", "--on", "cto")
    done(desk, capsys, "wait", "T-1", "stopped by the CEO: not now", "--on", "ceo")
    for words in ("an answer", "stopped by the CTO: a fault"):
        refused(desk, capsys, "T-1 waits for: stopped by the CEO: not now", "wait", "T-1", words, "--on", "cto")
    refused(desk, capsys, "a stopped task needs --go", "take", "T-1")


@pytest.mark.parametrize("state, over", [("in work", False), ("planned", False), ("built", True), ("achieved", True),
                                         ("missed", True), ("dropped", True)])
def test_a_wait_for_a_task_that_is_done_is_over(desk, capsys, state, over):
    desk.put("TE-1/T-1.md", working("T-1"))
    done(desk, capsys, "wait", "T-1", "its merge", "--on", "T-2")
    desk.put("TE-1/T-2.md", full("T-2", state=state, **({"seat": "tl-docs"} if state == "in work" else {})))
    row = next(line for line in done(desk, capsys, "queue").splitlines() if line.startswith("  T-1 |"))
    assert ("over" in row) == over, row
    assert row.endswith(" | over: T-2 is %s; if that was all, `take T-1`" % state) == over, row
    if over:
        done(desk, capsys, "take", "T-1")


@pytest.mark.parametrize("words", ["", " ", "a\nb", "<what for>", "a\x1bb", "a\ud800"])
def test_words_written_down_are_one_plain_line(desk, capsys, words):
    desk.put("TE-1/T-1.md", working("T-1"))
    refused(desk, capsys, "what it waits for is one line of words", "wait", "T-1", words)
    refused(desk, capsys, "--ceo is one line of words", "pause", "x", "--ceo", words)
    refused(desk, capsys, "the reason is one line of words", "pause", words, "--ceo", "stop")
    refused(desk, capsys, "--go is one line of words", "take", "T-1", "--go", words)


@pytest.mark.parametrize("line", ['"stopped: the CEO said so"', "stopped: by hand", "'Stopped: by hand'", '" stopped"'])
def test_a_stopped_task_needs_a_go(desk, capsys, line):
    desk.put("TE-1/T-1.md", working("T-1", waits=line))
    refused(desk, capsys, "a stopped task needs --go", "take", "T-1")
    done(desk, capsys, "take", "T-1", "--go", 'the CEO: "go on"')
    assert 'state: in work\ngo: "the CEO: "go on""\n' in text_of(desk, "T-1") and "waits:" not in text_of(desk, "T-1")
    assert "unknown field" not in done(desk, capsys, "check")


def test_go_is_for_a_stopped_task_only(desk, capsys):
    refused(desk, capsys, "--go is for a stopped task", "take", "T-1", "--go", "the CEO: go on")
    desk.put("TE-1/T-1.md", working("T-1", waits='"what the stopped lane left"'))
    refused(desk, capsys, "--go is for a stopped task", "take", "T-1", "--go", "the CEO: go on")


@pytest.mark.parametrize("went", [None, "", "2", "4x1", "2x0", "2x2x2", "two"])
def test_built_wants_the_real_size(desk, capsys, went):
    desk.put("TE-1/T-1.md", working("T-1"))
    refused(desk, capsys, "--went says how large", "built", "T-1", *([] if went is None else ["--went", went]))


def test_built_for_an_epic(desk, capsys, monkeypatch):
    refused(desk, capsys, "built for an epic is the CTO's, and this window holds the seat tl", "built", "TE-1")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    refused(desk, capsys, "--went is for a task", "built", "TE-1", "--went", "1x1")
    for n, state in enumerate(("built", "achieved", "missed", "dropped"), 1):
        refused(desk, capsys, "TE-1 is not built: T-%d (planned)" % n, "built", "TE-1")
        desk.put("TE-1/T-%d.md" % n, full("T-%d" % n, state=state))
    desk.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4, T-9]"))
    refused(desk, capsys, "TE-1 is not built: T-9 (without a ticket)", "built", "TE-1")
    desk.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4]"))
    path = desk.put("TE-1/T-7.md", full("T-7"))  # in the epic's folder, and not listed
    refused(desk, capsys, "TE-1 is not built: T-7 (planned)", "built", "TE-1")
    os.remove(path)
    desk.put("TE-1/TE-1.md", epic(tasks="T-1"))  # a list that cannot be read is no empty list
    refused(desk, capsys, "TE-1 has faults:", "built", "TE-1")
    desk.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3, T-4]"))
    done(desk, capsys, "built", "TE-1")
    assert text_of(desk, "TE-1") == epic(tasks="[T-1, T-2, T-3, T-4]", state="built")
    refused(desk, capsys, "TE-1 is built already", "built", "TE-1")


# -- the switch

def test_a_pause_and_its_end(desk, capsys, monkeypatch):
    done(desk, capsys, "take", "T-1")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    refused(desk, capsys, "the queue is not paused", "go")
    done(desk, capsys, "pause", "The disk is full")
    lines = (desk.folder / "PAUSED.md").read_text(encoding="utf-8").splitlines()
    assert lines[2].startswith("when: 20") and lines[3:] == ["by: cto", "why: The disk is full"]
    refused(desk, capsys, "paused already, and this changed nothing: when: 20", "pause", "Another reason")
    assert "PAUSED.md" not in done(desk, capsys, "check")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    assert done(desk, capsys, "queue").startswith("The queue is PAUSED: when: 20")
    refused(desk, capsys, "go is the CTO's, and this window holds the seat tl", "go")
    refused(desk, capsys, "the queue is paused: when: 20", "next")
    refused(desk, capsys, "by: cto; why: The disk is full", "take", "T-2")
    done(desk, capsys, "wait", "T-1", "an answer", "--on", "ceo")  # what is in work goes on to its end
    refused(desk, capsys, "the queue is paused", "take", "T-1")
    assert "--named says that the CEO named" in done(desk, capsys, "take", "T-1", "--named")
    done(desk, capsys, "built", "T-1", "--went", "1x1")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    done(desk, capsys, "go")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    assert done(desk, capsys, "queue").startswith("The queue is open.")
    done(desk, capsys, "take", "T-2")


@pytest.mark.parametrize("session, by", [("A", "tl"), ("B", "tl-docs"), ("D", "architect"), ("C", "cto"),
                                         ("X", "a window without a known seat")])
def test_who_may_pause(desk, capsys, monkeypatch, session, by):
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)
    if by != "cto":
        refused(desk, capsys, "say that the CEO asked for it with --ceo", "pause", "We think first")
    done(desk, capsys, "pause", "We think first", "--ceo", "shut it down")
    text = (desk.folder / "PAUSED.md").read_text(encoding="utf-8")
    assert "\nby: %s\nwhy: We think first\nthe CEO's words: shut it down\n" % by in text


def test_a_broken_seat_file_does_not_stop_the_ceos_pause(desk, capsys, monkeypatch):
    desk.put(".claude/atrio/seats/tl-docs.json", "{", top=True)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "B")
    refused(desk, capsys, "the seat files cannot be judged", "pause", "x")
    done(desk, capsys, "pause", "x", "--ceo", "stop")


@pytest.mark.parametrize("data", [b"", b"\xff\xfe", "# only a heading\n"])
def test_any_file_of_that_name_pauses(desk, capsys, data):
    desk.put("PAUSED.md", data)
    refused(desk, capsys, "the queue is paused", "take", "T-1")


# -- the order

def test_the_queue_is_ten_long_and_in_the_backlogs_order(desk, capsys):
    desk.put("single/T-20.md", full("T-20", "First of all", helps="none"))
    desk.put("TE-2/TE-2.md", epic("TE-2", tasks="[T-30, T-31, T-32, T-33, T-34, T-35, T-36]", state="planned"))
    desk.put("TE-2/T-30.md", full("T-30", "Of the second", helps="TE-2.1"))
    desk.put("BACKLOG.md", "- T-20\n- TE-2\n- TE-1\n")
    desk.put("TE-1/T-1.md", full(state="built", went="1 x 2"))
    out = done(desk, capsys, "queue")
    rows = [line.split()[1] for line in out.splitlines() if line.startswith("  ") and line.split()[0].endswith(".")]
    assert rows == ["T-20", "T-30", "T-31", "T-32", "T-33", "T-34", "T-35", "T-36", "T-2", "T-3"] and "and 1 more" in out
    assert "  1. T-20 | First of all | size 1 x 1 | nothing blocks it\n" in out
    assert "  3. T-31 | BLOCKED: it has no ticket\n" in out
    assert "Built, not yet accepted:\n  T-1 | Label the shelves | went 1 x 2\n" in out
    assert done(desk, capsys, "next").startswith("T-20: ")
    assert done(desk, capsys, "next", "TE-1").startswith("T-2: ")
    done(desk, capsys, "take", "T-20")
    done(desk, capsys, "wait", "T-20", "a lamp", "--on", "thing")
    done(desk, capsys, "take", "T-30")
    done(desk, capsys, "wait", "T-30", "a shelf", "--on", "thing")
    out = refused(desk, capsys, "no task can be taken now", "next", "TE-2")
    assert "T-30: in work at tl, waits for: a shelf" in out and "T-31: it has no ticket" in out and "T-20" not in out
    refused(desk, capsys, "next takes an epic's number", "next", "T-2")
    desk.put("BACKLOG.md", b"\xff\xfe\x00")
    refused(desk, capsys, "so the order is not known", "next")


# -- two at once, and where

def test_two_take_at_the_same_moment(desk):
    """Two windows, two seats, one task: exactly one gets it, whether the other meets the lock or the taken task."""
    for _ in range(3):
        desk.put("TE-1/T-1.md", full())
        runs = [subprocess.Popen([sys.executable, at.__file__, "take", "T-1", "--project", str(desk.root)],
                                 env={**os.environ, "CLAUDE_CODE_SESSION_ID": session},
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE) for session in "AB"]
        errors = [r.communicate(timeout=60)[1].decode("utf-8") for r in runs]
        codes = [r.returncode for r in runs]
        assert sorted(codes) == [0, 1], errors
        assert "seat: %s\n" % ("tl", "tl-docs")[codes.index(0)] in text_of(desk, "T-1")
        assert "is in work at" in errors[codes.index(1)] or "runs: try again" in errors[codes.index(1)], errors


@pytest.mark.parametrize("args", SEATED, ids=[a[0] for a in SEATED])
def test_a_second_writer_meets_the_lock(desk, capsys, args):
    desk.put("TE-1/T-1.md", working("T-1"))
    (desk.root / ".git" / at.LOCK).write_bytes(b"")
    before = files(desk)
    code, out = run(desk, capsys, *args)
    assert code == 1 and "delete " in out and at.LOCK in out and files(desk) == before


def test_a_write_that_fails_leaves_the_ticket_and_no_lock(desk, capsys, monkeypatch):
    refuse(monkeypatch, "replace", "T-1.md")
    refused(desk, capsys, "a file could not be read or written", "take", "T-1")


EVERY_COMMAND = [("queue",), ("next",), ("take", "T-1"), ("wait", "T-1", "x"), ("built", "T-1", "--went", "1x1"),
                 ("pause", "x", "--ceo", "x"), ("go",), ("new", "task", "A thing"), ("data",), ("data", "T-1")]


def test_the_main_checkout_only(desk, capsys, tmp_path):
    desk.put(".gitignore", ".claude/\n.worktrees/\n", top=True)
    desk.commit()
    lane = desk.root / ".worktrees" / "lane"
    desk.git("worktree", "add", "-q", "-b", "lane", str(lane))
    before = sorted(p.name for p in lane.rglob("*"))
    for args in EVERY_COMMAND:
        code, out = run(desk, capsys, *args, project=lane)
        assert code == 1 and "this is a worktree" in out, out
        refused(desk, capsys, "lies in another checkout", *args, "--folder", ".worktrees/lane/board/tasks")
        refused(desk, capsys, "there is no folder", *args, "--folder", "board/tsaks")
    assert sorted(p.name for p in lane.rglob("*")) == before


def test_the_seat_is_read_at_the_top_folder(desk, capsys, monkeypatch):
    sub = ("--folder", "tasks")
    before = files(desk)
    code, out = run(desk, capsys, "new", "task", "A thing", *sub, project=desk.root / "board")
    assert code == 1 and "only the CTO makes tickets" in out and files(desk) == before, out
    assert run(desk, capsys, "take", "T-1", *sub, project=desk.root / "board")[0] == 0
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    assert run(desk, capsys, "new", "task", "A thing", *sub, project=desk.root / "board")[0] == 0


# -- what the last review of T-11 found in `check`

@pytest.mark.parametrize("data", [b"", epic(tasks="T-1"), epic(tasks=None), epic(tasks="[T-1]\ntasks: [T-2]")],
                         ids=["broken", "no list", "none", "twice"])
def test_nothing_is_said_of_a_list_that_cannot_be_read(world, capsys, data):
    world.base()
    world.put("TE-1/T-2.md", task("T-2", needs="[T-9]"))
    world.put("TE-1/TE-1.md", data)
    code, out = check(world, capsys)
    assert code == 1 and "TE-1: " in out and "in no list" not in out, out


def test_nothing_is_said_of_a_backlog_that_cannot_be_read(world, capsys):
    world.base()
    world.put("single/T-2.md", task("T-2", helps="none", needs="[T-9]"))
    world.put("BACKLOG.md", "- TE-1\n".encode("utf-16"))
    code, out = check(world, capsys)
    assert code == 1 and "BACKLOG.md: file: cannot be read" in out and "in no list" not in out, out


@pytest.mark.parametrize("results, line", [("- First.\n1. Second.", "- First."), ("1. First.\n* Second.", "* Second."),
                                           ("1. First.\n(2) Second.", "(2) Second."), ("Text:\n1. First.", "Text:"),
                                           ("1. First.\n2.Second.", "2.Second.")])
def test_a_key_result_that_is_not_numbered_is_named(world, capsys, results, line):
    world.base()
    world.put("TE-1/T-1.md", task(results=results))
    code, out = check(world, capsys)
    assert code == 1 and "T-1: Key results: '%s' is not numbered" % line in out, out


def test_a_key_result_over_two_lines_is_one(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(results="1. A visitor waits\n   3.5 minutes at most.\n2. Second."))
    assert check(world, capsys)[0] == 0


# ----------------------------------------------------------------------------------- the CEO's final word (T-29)

DAY, LATER = "2026-06-01", "2026-06-02"
RECORD = "2026-06-02-directive-shelves.md"
SUMMARY = """# Executive summary: Shelves

## What
**Objective:** Make the shelves easy to find.

**Key results:** (1) Every shelf has a label. (2) A visitor finds a book in a minute.

## Now what
The work starts.
"""


def with_key(world, value=DAY):
    world.put(".claude/atrio.json", json.dumps(dict(json.loads(records("board")), **{at.WORD_KEY: value})), top=True)


def record(body=SUMMARY):
    """A record as final_word.py writes it; written out here, so that a change of the form shows."""
    return "---\ndate: 2026-06-02\nby: final_word.py\nkind: directive\nsha256: %s\n---\n%s" % (
        hashlib.sha256(body.encode("utf-8")).hexdigest(), body)


def put_record(world, name=RECORD, text=None):
    world.put("board/decisions/" + name, record() if text is None else text, top=True)


def new_epic(**change):
    return epic(**{"made": LATER, "approved": RECORD, "state": "planned", **change})


def single(tid="T-5", **change):
    return full(tid, "Single", **{"helps": "none", "made": LATER, **change})


def test_without_the_key_all_is_as_before(world, capsys):
    world.base()
    world.put("TE-1/TE-1.md", epic(made=LATER))
    world.put("single/T-2.md", task("T-2", helps="none", made=LATER))
    assert check(world, capsys)[0] == 0
    world.put(".claude/atrio.json", records("board"), top=True)
    assert check(world, capsys)[0] == 0
    world.commit()
    assert run(world, capsys, "new", "task", "A first one")[0] == 0
    assert "from:" not in (world.folder / "single" / "T-3.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("value", ["", "2026-13-01", "26-01-01", "2026-06-01 ", 20260601, None, True, []])
def test_a_key_that_is_no_day_is_refused_and_never_read_as_absent(world, capsys, value):
    world.base()
    with_key(world, value)
    code, out = check(world, capsys)
    assert code == 1 and at.WORD_KEY in out and "no fault" not in out, out
    world.commit()
    before = files(world)
    code, out = run(world, capsys, "new", "task", "A first one")
    assert code == 1 and at.WORD_KEY in out and files(world) == before, out


def test_what_was_made_before_the_day_stays_valid(world, capsys):
    world.base()
    world.put("TE-1/TE-1.md", epic(made="2026-05-31"))
    world.put("single/T-2.md", task("T-2", helps="none", made="2026-05-31"))
    with_key(world)
    assert check(world, capsys)[0] == 0, check(world, capsys)[1]


@pytest.mark.parametrize("when", [DAY, LATER, None, "soon"])
def test_an_epic_from_the_day_on_wants_the_record(world, capsys, when):
    world.put("TE-1/TE-1.md", epic(made=when))  # its approval is a hand-written file
    world.put("TE-1/T-1.md", task())
    with_key(world)
    code, out = check(world, capsys)
    assert code == 1 and "TE-1: approved: no file there is a record of the CEO's final word" in out, out
    put_record(world)
    world.put("TE-1/TE-1.md", epic(made=when, approved=RECORD))
    assert check(world, capsys)[0] == 0, check(world, capsys)[1]


def test_a_dropped_single_task_is_not_asked(world, capsys):
    world.base()
    with_key(world)
    world.put("single/T-2.md", task("T-2", helps="none", made=LATER, state="dropped"))
    assert "T-2: from" not in check(world, capsys)[1]
    world.put("single/T-2.md", task("T-2", helps="none", made=LATER))
    assert "T-2: from" in check(world, capsys)[1]


def test_an_answer_alone_brings_in_no_epic_and_changes_one(world, capsys):
    """The question of an answer is the role's own text, so an epic's words there are not the CEO's."""
    reply = record().replace("kind: directive", "kind: answer")
    put_record(world, text=reply)
    world.put("TE-1/TE-1.md", epic(made=DAY, approved=RECORD))
    world.put("TE-1/T-1.md", task())
    with_key(world)
    code, out = check(world, capsys)
    assert code == 1 and "TE-1: approved:" in out and "records an answer" in out, out
    world.commit()
    before = files(world)
    code, out = run(world, capsys, "new", "epic", "Shelves", "--approved", RECORD)
    assert code == 1 and "records an answer" in out and files(world) == before, out
    world.put("single/T-2.md", task("T-2", helps="none", made=DAY, **{"from": RECORD}))  # a clear answer may bring a task
    assert "T-2: from" not in check(world, capsys)[1]
    put_record(world, "2026-06-03-directive-paint.md", record("# Executive summary: Paint\n\n## Now what\nPaint.\n"))
    world.put("TE-1/TE-1.md", epic(made=DAY, approved="[2026-06-03-directive-paint.md, %s]" % RECORD))
    assert check(world, capsys)[0] == 0, check(world, capsys)[1]


@pytest.mark.parametrize("text, why", [
    (record().replace("in a minute", "in an hour"), "its hash is not that of its text"),
    (record().replace("by: final_word.py\n", ""), "not written by final_word.py"),
    (SUMMARY, "not written by final_word.py"),
])
def test_a_changed_or_hand_made_file_is_no_record(world, capsys, text, why):
    world.base()
    put_record(world, text=text)
    world.put("TE-1/TE-1.md", new_epic(state="in work"))
    with_key(world)
    code, out = check(world, capsys)
    assert code == 1 and "TE-1: approved:" in out and why in out, out


def test_a_record_counts_only_in_the_decisions_folder_and_with_crlf(world, capsys):
    world.base()
    world.put("papers/" + RECORD, record(), top=True)
    world.put("TE-1/TE-1.md", new_epic(state="in work", approved="papers/" + RECORD))
    with_key(world)
    assert "not in board/decisions" in check(world, capsys)[1]
    put_record(world, text=record().replace("\n", "\r\n"))
    world.put("TE-1/TE-1.md", new_epic(state="in work", approved="board/decisions/" + RECORD))
    assert check(world, capsys)[0] == 0, check(world, capsys)[1]


def test_the_epics_words_count_only_from_the_record(world, capsys):
    """A second file beside the record may be listed; what stands in it alone was not said to by the CEO."""
    world.base()
    put_record(world)
    world.put("board/decisions/more.md", "**Objective:** Paint the floor.\n", top=True)
    world.put("TE-1/TE-1.md", new_epic(state="in work", approved="[%s, more.md]" % RECORD,
                                       objective="Paint the floor."))
    with_key(world)
    assert "TE-1: Objective: does not stand word for word" in check(world, capsys)[1]


def test_a_private_epic_wants_the_record_too(world, capsys):
    world.base()
    world.put("TE-1/TE-1.md", epic(made=LATER, private="yes"))
    with_key(world)
    assert "TE-1: approved:" in check(world, capsys)[1]


@pytest.mark.parametrize("said, fault", [
    (None, "from: is missing"),
    ("<the directive file, or repair: what>", "from: is missing"),
    ("repair:", "from: says no repair"),
    ("repair: <what was promised>", "from: says no repair"),
    ("Repair: the search", "from: there is no file"),
    ("the CEO said so", "from: there is no file"),
    (APPROVAL, "from: %s is not written by final_word.py" % APPROVAL),
])
def test_a_task_without_an_epic_says_where_it_comes_from(desk, capsys, said, fault):
    with_key(desk)
    desk.put("single/T-5.md", single(**({} if said is None else {"from": said})))
    assert "T-5: " + fault in check(desk, capsys)[1]
    refused(desk, capsys, fault, "take", "T-5")


@pytest.mark.parametrize("said", ["repair: the search finds no name", RECORD, "board/decisions/" + RECORD])
def test_a_task_from_a_record_or_a_repair_is_taken(desk, capsys, said):
    with_key(desk)
    put_record(desk)
    desk.put("single/T-5.md", single(**{"from": said}))
    assert check(desk, capsys)[0] == 0, check(desk, capsys)[1]
    done(desk, capsys, "take", "T-5")


def test_a_task_in_an_epic_needs_no_from(desk, capsys):
    with_key(desk)
    desk.put("TE-1/T-1.md", full("T-1", "Task 1", made=LATER))
    done(desk, capsys, "take", "T-1")


def test_a_task_of_an_epic_without_the_record_is_not_taken(desk, capsys):
    desk.put("TE-1/TE-1.md", epic(made=LATER, tasks="[T-1, T-2, T-3, T-4]"))
    with_key(desk)
    refused(desk, capsys, "its epic TE-1: approved: no file there is a record", "take", "T-1")
    assert "BLOCKED: its epic TE-1: approved:" in done(desk, capsys, "queue")
    put_record(desk)
    desk.put("TE-1/TE-1.md", epic(made=LATER, tasks="[T-1, T-2, T-3, T-4]", approved=RECORD))
    done(desk, capsys, "take", "T-1")


def test_queue_shows_what_came_in_as_a_repair(desk, capsys):
    with_key(desk)
    desk.put("single/T-5.md", single(**{"from": "repair: the search | finds no name"}))
    out = done(desk, capsys, "queue")
    assert "(repair: the search \\x7c finds no name)" in out, out


def test_a_new_single_task_holds_the_line_from_and_one_in_an_epic_does_not(world, capsys):
    world.base()
    with_key(world)
    world.commit()
    done(world, capsys, "new", "task", "A first one")
    assert "\nfrom: <" in (world.folder / "single" / "T-2.md").read_text(encoding="utf-8")
    assert "T-2: from: is missing" in check(world, capsys)[1]
    done(world, capsys, "new", "task", "Another", "--in", "TE-1")
    assert "from:" not in (world.folder / "TE-1" / "T-3.md").read_text(encoding="utf-8")


def test_a_key_for_a_day_to_come_asks_nothing_yet(world, capsys):
    world.base()
    with_key(world, "9999-01-01")
    world.commit()
    done(world, capsys, "new", "epic", "Shelves", "--approved", APPROVAL)
    done(world, capsys, "new", "task", "A first one")
    assert "from:" not in (world.folder / "single" / "T-2.md").read_text(encoding="utf-8")


def test_new_epic_takes_the_record_and_no_other_file(world, capsys):
    with_key(world)
    world.commit()
    before = files(world)
    code, out = run(world, capsys, "new", "epic", "Shelves", "--approved", APPROVAL)
    assert code == 1 and "not written by final_word.py" in out and files(world) == before, out
    put_record(world)
    done(world, capsys, "new", "epic", "Shelves", "--approved", RECORD)
    text = (world.folder / "TE-1" / "TE-1.md").read_text(encoding="utf-8")
    assert "approved: %s\n" % RECORD in text and "Make the shelves easy to find." in text


def test_shipped_work_goes_on_while_a_summary_lies_open(desk, capsys, monkeypatch):
    """Key result 2: a summary that waits for the CEO's word stops nothing that was shipped before."""
    with_key(desk)
    desk.put("papers/summary.md", SUMMARY, top=True)
    done(desk, capsys, "take", "T-1")
    done(desk, capsys, "wait", "T-1", "an answer", "--on", "cto")
    done(desk, capsys, "take", "T-2")
    done(desk, capsys, "built", "T-2", "--went", "1x1")
    done(desk, capsys, "pause", "a look", "--ceo", "stop")
    refused(desk, capsys, "the queue is paused", "take", "T-1")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    done(desk, capsys, "go")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    done(desk, capsys, "take", "T-1")
    assert check(desk, capsys)[0] == 0


# ------------------------------------------------------------------------------------- the steps of a task (ticket T-72)

def steps_of(world, tid="T-1", epic_="TE-1"):
    return [json.loads(line) for line in (world.folder / epic_ / (tid + ".steps")).read_bytes().decode("utf-8").split("\n")
            if line]


def test_take_wait_and_built_write_down_when(desk, capsys):
    start = at._now()
    out = done(desk, capsys, "take", "T-1")
    assert "to commit: board/tasks/TE-1/T-1.md board/tasks/TE-1/T-1.steps" in out
    done(desk, capsys, "wait", "T-1", "the paint, \u00e4 \"good\" one", "--on", "tl-docs")
    done(desk, capsys, "take", "T-1")
    done(desk, capsys, "built", "T-1", "--went", "2x1")
    rows = steps_of(desk)
    assert all(start <= row.pop("at") <= at._now() for row in rows)
    assert rows == [{"what": "begun", "seat": "tl"},
                    {"what": "waits", "seat": "tl", "for": "the paint, \u00e4 \"good\" one", "on": "tl-docs"},
                    {"what": "goes on", "seat": "tl"}, {"what": "built", "seat": "tl", "went": "2 x 1"}]
    assert "no fault" in (out := done(desk, capsys, "check")) and "steps" not in out, out


@pytest.mark.parametrize("on", ["ceo", "cto", "architect", "thing", "tl", "tl-docs", "T-2"])
def test_whose_turn_it_is(desk, capsys, on):
    desk.put("TE-1/T-1.md", working("T-1"))
    done(desk, capsys, "wait", "T-1", "a yes", "--on", on)
    assert steps_of(desk)[-1]["on"] == on
    assert "T-1 | Label the shelves | tl | waits for: a yes | on: %s, since 20" % on in done(desk, capsys, "queue")


@pytest.mark.parametrize("on", [None, "me", "T-1", "T-99", "TE-1", "tl second", ""])
def test_without_it_the_whole_command_is_named(desk, capsys, on):
    desk.put("TE-1/T-1.md", working("T-1"))
    out = refused(desk, capsys, 'wait T-1 "a yes" --on <ceo, cto, architect, thing, a seat tl',
                  "wait", "T-1", "a yes", *([] if on is None else ["--on", on]))
    assert ("whose turn it is" if on is None else "names nobody here") in out


def test_a_sentence_written_by_hand_is_on_nobody(desk, capsys):
    desk.put("TE-1/T-1.md", working("T-1"))
    done(desk, capsys, "wait", "T-1", "a yes", "--on", "ceo")
    desk.put("TE-1/T-1.md", working("T-1", waits='"a lamp"'))
    assert "waits for: a lamp | whose turn it is, is not recorded" in done(desk, capsys, "queue")


def test_a_private_task_gets_no_steps(desk, capsys):
    desk.put("TE-1/T-1.md", full(private="yes", design="Held privately."))
    out = done(desk, capsys, "take", "T-1")
    done(desk, capsys, "wait", "T-1", "a yes", "--on", "ceo")
    assert not list(desk.folder.rglob("*.steps")) and "to commit: board/tasks/TE-1/T-1.md\n" in out


def test_a_step_that_cannot_be_written_undoes_nothing(desk, capsys):
    (desk.folder / "TE-1" / "T-1.steps").mkdir()
    out = done(desk, capsys, "take", "T-1")
    assert "the time of it is not recorded: T-1.steps cannot be written" in out
    assert "state: in work" in text_of(desk, "T-1")


def test_a_line_cut_off_is_ended_and_passed_over(desk, capsys):
    desk.put("TE-1/T-1.steps", '{"at": "2026-01-01T00:00:00Z", "what": "begun"}\n{"at": "2026-01')
    done(desk, capsys, "take", "T-1")
    lines = (desk.folder / "TE-1" / "T-1.steps").read_bytes().split(b"\n")
    assert lines[1] == b'{"at": "2026-01' and json.loads(lines[2])["what"] == "begun" and lines[3:] == [b""]
    ticket_ = at.Board(str(desk.folder)).by_id["T-1"]
    assert [n for n, _ in at.steps(ticket_)[0]] == [1, 3] and at.steps(ticket_)[1] == 1


def test_steps_without_their_ticket_stay_a_note(desk, capsys):
    desk.put("TE-1/T-9.steps", "")
    desk.put("TE-1/notes.steps", "")
    done(desk, capsys, "take", "T-1")
    notes = [line for line in done(desk, capsys, "check").splitlines() if line.startswith("note: ")]
    assert notes == ["note: TE-1/%s: not a ticket by its name, so it is not read" % n for n in ("T-9.steps", "notes.steps")
                     ] + [n for n in notes if "BACKLOG" in n]


def test_built_for_an_epic_writes_a_step_too(desk, capsys, monkeypatch):
    for n in range(1, 5):
        desk.put("TE-1/T-%d.md" % n, full("T-%d" % n, "Task %d" % n, state="built"))
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "C")
    done(desk, capsys, "built", "TE-1")
    assert [(row["what"], row["seat"]) for row in steps_of(desk, "TE-1")] == [("built", "cto")]


# ----------------------------------------------------------------------------------------- data: what is recorded (T-72)

READER, SECOND, THIRD = "a1b2c3d4e5f60708", "b1b2c3d4e5f60708", "c1b2c3d4e5f60708"
LISTS = {"integration_branch": "main", "sub_agents": {"x-reviewer": {}}, "risky": ["src/door.py", "docs/key.md"],
         "write_allowlist": {"shelf-cto": []},
         "paths": {"code": ["src/**"], "docs": ["docs/**", "board/**"], "ceo_gated": ["CLAUDE.md"],
                   "governing": [".claude/**"]}}


def clock(minute):
    return "2026-01-02T10:%02d:00Z" % minute


class Field(World):
    """A project with git, readers and a merge lock, in which a test says what happened at which minute."""

    def __init__(self, root, config, monkeypatch):
        self.root, self.folder, self.config, self.patch = root, root / "board" / "tasks", config, monkeypatch
        self.windows = config / "projects" / atrio_spend.folder_name(os.path.abspath(root))

    def at(self, minute, *paths, text="x", message="work", branch="issue/T-1"):
        """A commit of these paths at this minute, on this branch."""
        self.patch.setenv("GIT_COMMITTER_DATE", clock(minute))
        self.git("switch", "-q", branch)
        for path in paths:
            self.put(path, "%s %d\n" % (text, minute), top=True)
            self.git("add", "-f", path)
        self.git("commit", "-q", "--allow-empty", "-m", message)
        sha = self.head()
        self.git("switch", "-q", "main")
        return sha

    def head(self, ref="HEAD"):
        return atrio_paths.run_git(["rev-parse", ref], cwd=str(self.root), capture_output=True).stdout.decode().strip()

    def join(self, minute, branch="issue/T-1"):
        self.patch.setenv("GIT_COMMITTER_DATE", clock(minute))
        self.git("merge", "-q", "--no-ff", "-m", "Merge %s (brief T-1)" % branch, branch)
        return self.head()

    def review(self, head, verdict, minute=None, reader=READER, branch="issue/T-1", stage=2, **more):
        lines = ["---", "brief: T-1", "branch: " + branch, "head: " + head, "stage: %d" % stage, "verdict: " + verdict,
                 "must_fix: %s" % ("[1]" if verdict == "FAIL" else "[]"), "reader: " + reader]
        lines += ["%s: %s" % pair for pair in more.items()] + (["ended: " + clock(minute)] if minute else [])
        name = "%s-%s-%s.md" % (branch.replace("/", "-"), head[:8], reader[:8])
        self.put("board/reviews/" + name, "\n".join(lines + ["---", "All is said.", ""]), top=True)
        return "board/reviews/" + name

    def reader(self, *minutes, agent=READER, ask="read issue/T-1 at its head", kind="x-reviewer", last=None):
        """A reader that was sent a message at each of these minutes; its last sign one minute later, or at `last`."""
        folder = self.windows / "session-1" / "subagents"
        folder.mkdir(parents=True, exist_ok=True)
        rows = [{"type": "user", "timestamp": clock(m), "message": {"role": "user", "content": ask if not n else "again"}}
                for n, m in enumerate(minutes)]
        rows.append({"type": "assistant", "timestamp": clock(last or minutes[-1] + 1),
                     "message": {"id": "m", "content": [{"type": "text", "text": "I look."}]}})
        (folder / ("agent-%s.jsonl" % agent)).write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        (folder / ("agent-%s.meta.json" % agent)).write_text(json.dumps({"agentType": kind}), encoding="utf-8")

    def steps(self, *events, tid="T-1"):
        self.put("TE-1/%s.steps" % tid, "".join(json.dumps(dict({"at": clock(m), "what": what, "seat": "tl"}, **more)) + "\n"
                                               for m, what, more in events))

    @property
    def lock(self):
        return self.root / ".git" / mt.LOCK_FILE


@pytest.fixture
def field(tmp_path, monkeypatch, made):
    """TE-1 with T-1 (in work at tl since 10:01, its branch cut at 10:00), T-2 (planned) and T-3 (in work at tl-docs)."""
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    for key in ("GIT_AUTHOR_DATE", "GIT_COMMITTER_DATE"):
        monkeypatch.setenv(key, clock(0))
    shutil.copytree(made / ".git", tmp_path / "project" / ".git")
    world = Field(tmp_path / "project", tmp_path / "config", monkeypatch)
    world.windows.mkdir(parents=True)
    world.put("board/decisions/" + APPROVAL, APPROVED, top=True)
    world.put(".claude/atrio.json", json.dumps(LISTS), top=True)
    world.put("TE-1/TE-1.md", epic(tasks="[T-1, T-2, T-3]"))
    world.put("TE-1/T-1.md", full("T-1"))  # planned, as git knows it
    world.put("TE-1/T-2.md", full("T-2", "Sweep the floor"))
    world.put("TE-1/T-3.md", working("T-3", "tl-docs"))
    world.git("branch", "-M", "main")
    world.commit()
    world.git("branch", "issue/T-1")
    world.put("TE-1/T-1.md", working("T-1"))
    world.steps((1, "begun", {}))
    return world


def asked(world, capsys, *args):
    """What `data` says; it changes no file and leaves the tickets' lock alone."""
    before = {p: p.read_bytes() for p in world.root.rglob("*") if p.is_file() and p.name != "index"}
    code, out = run(world, capsys, "data", *args)
    assert code == 0, out
    assert {p: p.read_bytes() for p in world.root.rglob("*") if p.is_file() and p.name != "index"} == before
    return json.loads(out)


def about(world, capsys, tid="T-1"):
    return next(t for t in asked(world, capsys)["tasks"] if t["tid"] == tid)


def step_of(world, capsys, tid="T-1"):
    fact = about(world, capsys, tid)["step"]
    assert fact["recorded"], fact
    return fact["value"]["step"], fact["value"]["since"], fact["source"]


@pytest.fixture
def merging(field):
    """Starts a merge run of a branch: the line in the lock, and the lock held, as merge.py does it."""
    held = []

    def start(branch, minute, seat_="tl-docs"):
        lock = mt.RunLock(str(field.root))
        lock.acquire()
        lock.write({"seat": seat_, "pid": 1, "branch": branch, "head": "0" * 40, "scratch": "x", "start": clock(minute)})
        held.append(lock)
        return lock

    yield start
    for lock in held:
        lock.release()


def test_step_being_built(field, capsys):
    field.at(5, "src/a.py")
    assert step_of(field, capsys) == ("being built", clock(1), "board/tasks/TE-1/T-1.steps:1")
    field.steps((1, "begun", {}), (2, "waits", {"for": "x", "on": "cto"}), (4, "goes on", {}))
    assert step_of(field, capsys) == ("being built", clock(4), "board/tasks/TE-1/T-1.steps:3")
    assert step_of(field, capsys, "T-3") == ("being built", None, "board/tasks/TE-1/T-3.md:5")


def test_step_waiting_comes_before_what_the_records_say(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    field.put("TE-1/T-1.md", working("T-1", waits='"a yes"'))
    field.steps((1, "begun", {}), (12, "waits", {"for": "a yes", "on": "ceo"}))
    assert step_of(field, capsys) == ("waiting", clock(12), "board/tasks/TE-1/T-1.steps:2")
    assert about(field, capsys)["waiting"] == {"recorded": True, "source": "board/tasks/TE-1/T-1.steps:2", "value": {
        "for": "a yes", "on": "ceo", "since": clock(12)}}
    field.put("TE-1/T-1.md", working("T-1", waits='"another yes"'))
    line = about(field, capsys)
    assert line["step"]["value"] == {"step": "waiting", "since": None}
    assert line["waiting"]["value"] == {"for": "another yes", "on": None, "since": None}
    assert line["waiting"]["source"] == "board/tasks/TE-1/T-1.md:%d" % (
        working("T-1", waits="x").split("\n").index("waits: x") + 1)


def waits_for(field, what, minute, on="tl"):
    field.put("TE-1/T-1.md", working("T-1", waits='"%s"' % what))
    field.steps((1, "begun", {}), (minute, "waits", {"for": what, "on": on}))
    return {"recorded": True, "source": "board/tasks/TE-1/T-1.steps:2",
            "value": {"for": what, "on": on, "since": clock(minute)}}


def test_a_waiting_task_is_being_read_while_its_reader_works(field, capsys):
    head = field.at(5, "src/a.py")
    waits = waits_for(field, "its reader", 7)
    field.reader(6, last=8)
    line = about(field, capsys)
    assert (line["step"]["value"]["step"], line["step"]["value"]["since"]) == ("being read", clock(6))
    assert line["waiting"] == waits  # what the ticket says stands beside it
    field.review(head, "PASS", 9)
    line = about(field, capsys)
    assert line["step"]["value"] == {"step": "waiting", "since": clock(7)} and line["waiting"] == waits


def test_a_stop_is_not_over_when_the_other_task_is_done(desk, capsys):
    desk.put("TE-1/T-1.md", working("T-1"))
    done(desk, capsys, "wait", "T-1", "stopped by the CTO: T-2 first", "--on", "T-2")
    desk.put("TE-1/T-2.md", full("T-2", state="built"))
    assert "over: " not in done(desk, capsys, "queue")


def test_the_data_say_that_a_wait_is_over(field, capsys):
    waits = waits_for(field, "the merge of T-2", 7, on="T-2")
    assert about(field, capsys)["waiting"] == waits
    field.put("TE-1/T-2.md", full("T-2", "Sweep the floor", state="built"))
    assert about(field, capsys)["waiting"] == dict(waits, value=dict(waits["value"], over="T-2 is built"))


def test_a_reader_counts_only_for_the_branch_they_were_told(field, capsys):
    """What they were told is read, so a word after their answer begins no reading, whatever another branch holds."""
    head = field.at(5, "src/a.py")
    field.git("branch", "issue/T-1-trial")
    field.at(7, "src/b.py", branch="issue/T-1-trial")
    where = field.review(head, "PASS", 9)
    field.reader(6, 11, last=12)
    assert step_of(field, capsys) == ("read", clock(9), where)


@pytest.mark.parametrize("timed", [True, False])
def test_a_reader_who_is_written_to_after_its_record_reads_no_more(field, capsys, timed):
    head = field.at(5, "src/a.py")
    field.review(head, "PASS", 9)
    field.reader(6, 11, last=12)
    assert step_of(field, capsys)[0] == "read"
    assert "reading began" not in [e["what"] for e in asked(field, capsys, "T-1")["timeline"]]
    waits_for(field, "its turn", 10)
    if not timed:
        field.steps((1, "begun", {}))
    assert step_of(field, capsys)[:2] == ("waiting", clock(10) if timed else None)
    field.at(14, "src/a.py")
    field.reader(6, 11, 15, last=16)
    assert step_of(field, capsys)[0] == "being read"


def test_a_reader_reads_a_mend_of_docs_alone_too(field, capsys):
    field.review(field.at(5, "src/a.py"), "FAIL", 9)
    field.reader(6, 11, last=12)
    assert step_of(field, capsys)[0] == "being fixed"
    field.at(13, "docs/a.md")  # the must-fix was an untrue sentence
    field.reader(6, 14, last=15)
    assert step_of(field, capsys)[:2] == ("being read", clock(14))


def test_a_reading_that_was_only_begun_is_no_answer(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 9, stage=1)
    field.reader(6, 11, last=12)
    assert step_of(field, capsys)[:2] == ("being read", clock(11))


@pytest.mark.parametrize("what", ["stopped by the CEO: not now", "Stopped", "stoppedly", "a stopped clock"])
def test_a_stopped_task_waits_also_with_a_reader_at_work(field, capsys, what):
    field.at(5, "src/a.py")
    waits = waits_for(field, what, 7)
    field.reader(6, last=8)
    line = about(field, capsys)
    assert line["step"]["value"]["step"] == ("waiting" if what.lower().split()[0] == "stopped" else "being read")
    assert line["waiting"] == waits


@pytest.mark.parametrize("line", ["'Stopped: by hand'", '" stopped"', '"**stopped** by the CEO"', '"(stopped by the CEO) not now"',
                                  "- stopped: a fault"])
def test_what_take_calls_stopped_is_stopped_here_too(field, capsys, line):
    field.at(5, "src/a.py")
    field.reader(6, last=8)
    field.put("TE-1/T-1.md", working("T-1", waits=line))
    assert step_of(field, capsys)[0] == "waiting"


def test_a_reader_silent_since_the_task_was_put_down_is_not_at_work(field, capsys):
    field.at(5, "src/a.py")
    waits_for(field, "the restart", 9, on="thing")
    field.reader(6, last=8)
    assert step_of(field, capsys)[:2] == ("waiting", clock(9))
    field.reader(6, last=10)
    assert step_of(field, capsys)[:2] == ("being read", clock(6))
    field.reader(6, last=8)
    field.put("TE-1/T-1.md", working("T-1", waits='"by hand"'))  # since when is not recorded
    assert step_of(field, capsys)[:2] == ("being read", clock(6))


@pytest.mark.parametrize("what", ["the merge of T-3", "stopped by the CTO: a fault"])
def test_a_waiting_task_whose_merge_runs_is_going_in(field, capsys, merging, what):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    waits = waits_for(field, what, 10)
    field.reader(6, 9, last=11)
    merging("issue/T-1", 12)
    line = about(field, capsys)
    assert line["step"]["value"] == {"step": "going in", "since": clock(12)} and line["waiting"] == waits


def test_a_reader_who_was_thanked_before_the_merge_reads_no_more(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    field.reader(6, 10, last=11)
    assert step_of(field, capsys)[0] == "read"
    field.reader(6, last=11, agent=SECOND)  # one without a record, whose answer nobody waited for
    assert step_of(field, capsys)[0] == "being read"
    field.join(20)
    assert step_of(field, capsys)[:2] == ("in", clock(20))
    waits_for(field, "the next step", 21)
    assert step_of(field, capsys)[:2] == ("waiting", clock(21))


def test_step_in(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    sha = field.join(20)
    assert step_of(field, capsys) == ("in", clock(20), "commit " + sha)
    field.at(21, "src/a.py")  # the branch goes on after its merge
    assert step_of(field, capsys)[0] == "changed after reading"


def test_step_going_in(field, capsys, merging):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    merging("issue/T-1", 10)
    assert step_of(field, capsys) == ("going in", clock(10), "merge lock")
    assert asked(field, capsys)["merge"] == {"branch": "issue/T-1", "task": "T-1", "seat": "tl-docs", "since": clock(10)}


def test_step_being_read(field, capsys):
    head = field.at(5, "src/a.py")
    field.reader(6)
    fact = about(field, capsys)["step"]
    assert fact == {"recorded": True, "source": "reader", "value": {"step": "being read", "since": clock(6), "readers": [
        {"reader": READER[:8], "began": clock(6), "last_sign": clock(7)}]}}
    field.reader(5, agent=SECOND, last=8)
    value = about(field, capsys)["step"]["value"]
    assert value["since"] == clock(5) and [r["reader"] for r in value["readers"]] == [SECOND[:8], READER[:8]]
    field.review(head, "PASS", 9)
    assert [r["reader"] for r in about(field, capsys)["step"]["value"]["readers"]] == [SECOND[:8]]
    field.review(head, "FAIL", 9, reader=SECOND)
    field.reader(5, 12, agent=SECOND)  # written to before any mend: of this head it has said all
    assert step_of(field, capsys)[0] == "being fixed"
    field.at(14, "src/a.py")  # a mend came after its last sign: nobody reads it yet
    assert step_of(field, capsys)[0] == "being fixed"
    field.reader(5, 15, agent=SECOND)
    assert step_of(field, capsys) == ("being read", clock(15), "reader")


@pytest.mark.parametrize("how", ["another kind", "no branch", "two branches", "another task"])
def test_who_is_no_reader_of_the_task(field, capsys, how):
    field.at(5, "src/a.py")
    field.steps((1, "begun", {}), tid="T-3")  # so that it is known since when a reader counts
    field.reader(6, **{"another kind": {"kind": "x-worker"}, "no branch": {"ask": "try the whole"},
                       "two branches": {"ask": "read issue/T-1 beside issue/T-3"},
                       "another task": {"ask": "read issue/T-12"}}[how])
    assert step_of(field, capsys)[0] == "being built"
    assert asked(field, capsys)["readers_not_placed"] == (1 if "branch" in how else 0)


def test_step_being_fixed(field, capsys):
    head = field.at(5, "src/a.py")
    where = field.review(head, "FAIL", 8)
    field.review(head, "PASS", 7, reader=SECOND)
    assert step_of(field, capsys) == ("being fixed", clock(8), where)
    field.at(10, "src/a.py")
    assert step_of(field, capsys)[0] == "being fixed"  # until its reader has read again


@pytest.mark.parametrize("risky", ["no", "yes"])
def test_a_fail_ends_when_as_many_as_the_task_needs_have_passed_a_later_change(field, capsys, risky):
    """Its reader is gone and others took over, as the merge tool allows it."""
    field.put("TE-1/T-1.md", working("T-1", risky=risky))
    field.review(field.at(5, "src/a.py"), "FAIL", 8)
    field.review(field.at(9, "docs/a.md"), "PASS", 10, reader=SECOND)
    assert step_of(field, capsys)[0] == "being fixed"  # nothing was mended that needs a reading
    new = field.at(11, "src/a.py")
    where = field.review(new, "PASS", 12, reader=SECOND)
    if risky == "yes":
        assert step_of(field, capsys)[0] == "being fixed"
        where = field.review(new, "PASS", 13, reader=THIRD)
    assert step_of(field, capsys) == ("read", clock(12 if risky == "no" else 13), where)
    field.review(new, "FAIL", 14)
    assert step_of(field, capsys)[0] == "being fixed"


def test_each_pass_answers_a_fail_by_itself_and_only_as_its_readers_newest(field, capsys):
    field.put("TE-1/T-1.md", working("T-1", risky="yes"))
    field.review(field.at(5, "src/a.py"), "FAIL", 8)
    one = field.at(9, "src/a.py")
    field.review(one, "PASS", 10, reader=SECOND)
    two = field.at(11, "src/a.py")
    where = field.review(two, "PASS", 12, reader=THIRD)
    assert step_of(field, capsys) == ("read", clock(12), where)  # the passes lie at different heads
    field.review(two, "FAIL", 13, reader=SECOND)
    assert step_of(field, capsys)[0] == "being fixed"  # who failed it later has not passed it


@pytest.mark.parametrize("risky", ["no", "yes"])
def test_a_fail_that_a_rebase_took_off_the_branch_is_answered_by_later_passes(field, capsys, risky):
    """The merge tool looks at no verdict whose commit the branch no longer holds."""
    field.put("TE-1/T-1.md", working("T-1", risky=risky))
    old = field.at(5, "src/a.py")
    field.review(old, "FAIL", 8)
    field.git("branch", "-f", "issue/T-1", "main")
    new = field.at(9, "src/a.py", text="anew")
    assert step_of(field, capsys)[0] == "being fixed"  # nobody has passed it
    where = field.review(new, "PASS", 10, reader=SECOND)
    if risky == "yes":
        assert step_of(field, capsys)[0] == "being fixed"
        where = field.review(new, "PASS", 11, reader=THIRD)
    assert step_of(field, capsys) == ("read", clock(10 if risky == "no" else 11), where)


def test_passes_that_a_rebase_took_off_the_branch_answer_no_fail(field, capsys):
    old = field.at(5, "src/a.py")
    field.review(old, "FAIL", 8)
    field.review(field.at(6, "docs/a.md"), "PASS", 9, reader=SECOND)
    field.git("branch", "-f", "issue/T-1", "main")
    field.at(10, "src/a.py", text="anew")
    assert step_of(field, capsys)[0] == "being fixed"


def test_an_answered_fail_that_was_recorded_last_hides_no_pass(field, capsys):
    old, new = field.at(5, "src/a.py"), field.at(7, "src/a.py")
    where = field.review(new, "PASS", 9, reader=SECOND)
    field.review(old, "FAIL", 12)  # the slower one of two read the older head
    assert step_of(field, capsys) == ("read", clock(9), where)


def test_a_full_stop_behind_the_branch_in_the_order_to_a_reader_is_no_part_of_it(field, capsys):
    field.at(5, "src/a.py")
    field.git("branch", "issue/T-1-trial", "main")
    field.at(9, "src/b.py", branch="issue/T-1-trial")
    field.reader(6, last=8, ask="Read issue/T-1. Its worktree is there.")
    assert step_of(field, capsys)[0] == "being read"


def test_another_branch_of_the_task_changes_no_reading(field, capsys):
    head = field.at(5, "src/a.py")
    field.git("branch", "issue/T-1-trial", "main")
    field.review(field.at(3, "src/b.py", branch="issue/T-1-trial"), "FAIL", 4, reader=SECOND, branch="issue/T-1-trial")
    where = field.review(head, "PASS", 8)
    field.at(9, "src/b.py", branch="issue/T-1-trial")
    assert step_of(field, capsys) == ("read", clock(8), where)
    field.reader(6, last=11, agent=SECOND)
    field.at(12, "src/b.py", branch="issue/T-1-trial")
    assert step_of(field, capsys) == ("being read", clock(6), "reader")
    field.reader(6, last=11, agent=SECOND, ask="read issue/T-1-trial.")
    assert step_of(field, capsys) == ("read", clock(8), where)  # that one was broken off


def test_a_reading_on_a_branch_that_is_gone_is_held_against_what_is_there(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 8, branch="issue/T-1-old")
    first = field.at(9, "src/a.py")
    assert step_of(field, capsys) == ("changed after reading", clock(9), "commit " + first)


def test_step_changed_after_reading(field, capsys):
    where = field.review(field.at(5, "src/a.py"), "PASS-WITH-MINORS", 8)
    field.at(9, "docs/a.md")
    assert step_of(field, capsys) == ("read", clock(8), where)  # docs alone leave the reading good
    first = field.at(11, "src/a.py")
    field.at(12, "src/a.py")
    assert step_of(field, capsys) == ("changed after reading", clock(11), "commit " + first)


def test_step_read_once(field, capsys):
    head = field.at(5, "src/a.py")
    where = field.review(head, "PASS-WITH-MINORS", 8)
    field.put("TE-1/T-1.md", working("T-1", risky="yes"))
    assert step_of(field, capsys) == ("read once", clock(8), where)
    where = field.review(head, "PASS", 9, reader=SECOND)
    assert step_of(field, capsys) == ("read", clock(9), where)


@pytest.mark.parametrize("started, since", [(4, 8), (10, 10)])
def test_step_waiting_for_its_turn(field, capsys, merging, started, since):
    field.review(field.at(5, "src/a.py"), "PASS", 8)
    merging("issue/T-3", started)
    assert step_of(field, capsys) == ("waiting for its turn", clock(since), "merge lock")
    assert about(field, capsys)["waiting"] == {"recorded": True, "source": "merge lock", "value": {
        "for": "The merge of T-3 is running, and only one merge runs at a time", "on": "tl-docs", "since": clock(since)}}


def test_step_read(field, capsys):
    head = field.at(5, "src/a.py")
    field.review(head, "FAIL", 7)
    new = field.at(8, "src/a.py")
    where = field.review(new, "PASS", 9)
    assert step_of(field, capsys) == ("read", clock(9), where)
    field.review(head, "PASS", 6, reader=SECOND, stage=1)  # a reading that was only begun is no reading
    field.put("TE-1/T-1.md", working("T-1", risky="yes"))
    assert step_of(field, capsys)[0] == "read once"


def test_an_old_record_takes_its_time_from_the_transcript(field, capsys):
    head = field.at(5, "src/a.py")
    where = field.review(head, "PASS")
    assert step_of(field, capsys) == ("read", None, where)
    field.reader(6)
    path = field.windows / "session-1" / "subagents" / ("agent-%s.jsonl" % READER)
    answer = (field.root / where).read_text(encoding="utf-8").replace("reader: %s\n" % READER, "")
    path.write_text(path.read_text(encoding="utf-8") + json.dumps({"type": "assistant", "timestamp": clock(9), "message": {
        "id": "n", "content": [{"type": "text", "text": answer}]}}) + "\n", encoding="utf-8")
    assert step_of(field, capsys) == ("read", clock(9), where)
    ended = [e for e in asked(field, capsys, "T-1")["timeline"] if e["what"] == "reading ended"]
    assert [(e["at"], e["exact"], e["source"]) for e in ended] == [(clock(9), True, "reader")]  # the record holds no time


def test_when_a_reading_ended_is_known_without_any_transcript(field, capsys):
    where = field.review(field.at(5, "src/a.py"), "FAIL", 8, began=clock(6))
    shutil.rmtree(field.config)
    assert step_of(field, capsys) == ("being fixed", clock(8), where)
    got = asked(field, capsys, "T-1")
    assert [(r["began"], r["ended"]) for r in got["readings"]] == [(clock(6), clock(8))]
    assert [(e["at"], e["exact"]) for e in got["timeline"] if e["what"] == "reading ended"] == [(clock(8), True)]


def test_a_review_that_does_not_count_is_named(field, capsys):
    where = field.review(field.at(5, "src/a.py"), "PASS", 8, stage=2)
    path = field.root / where
    path.write_text(path.read_text(encoding="utf-8").replace("stage: 2", "stage: two"), encoding="utf-8")
    for args in ((), ("T-1",)):
        assert any(where in line for line in asked(field, capsys, *args)["faults"])


def test_a_design_that_is_no_text_is_named_and_the_rest_comes(field, capsys):
    (field.root / "docs").mkdir(exist_ok=True)
    (field.root / "docs" / "bad.md").write_bytes(b"\xff\xfe\x00")
    field.put("docs/plan.md", "The plan.\n", top=True)
    field.put("TE-1/T-1.md", working("T-1") + "\n## Design\ndocs/bad.md and docs/plan.md\n")
    got = asked(field, capsys, "T-1")
    assert [d["file"] for d in got["designs"]] == ["docs/plan.md"]
    assert any("docs/bad.md" in line for line in got["faults"])


def test_a_reader_with_a_record_is_not_counted_as_nobodys(field, capsys):
    head = field.at(5, "src/a.py")
    field.reader(6, ask="try the whole")
    assert asked(field, capsys)["readers_not_placed"] == 0  # since when T-3 is in work is not recorded
    field.steps((1, "begun", {}), tid="T-3")
    assert asked(field, capsys)["readers_not_placed"] == 1
    field.review(head, "PASS", 8)
    assert asked(field, capsys)["readers_not_placed"] == 0


def test_a_step_answers_no_commit_from_before_it(field, capsys):
    """Begun before the steps existed, and begun again with them: both are told."""
    field.put("TE-1/T-1.md", full("T-1"))
    for minute, text in ((2, working("T-1")), (3, full("T-1")), (20, working("T-1"))):
        field.put("TE-1/T-1.md", text)
        field.patch.setenv("GIT_COMMITTER_DATE", clock(minute))
        field.git("add", "-f", "board/tasks/TE-1/T-1.md")
        field.git("commit", "-q", "--allow-empty", "-m", "state")
    field.steps((19, "begun", {}))
    begun = [(e["at"], e["exact"]) for e in asked(field, capsys, "T-1")["timeline"] if e["what"] == "begun"]
    assert begun == [(clock(2), False), (clock(19), True)]


def test_both_programs_ask_for_a_reading_of_the_same_commits(field):
    """A commit of each kind on one branch, judged by this program and by the merge tool's own search for the last one."""
    shas = [field.at(5, "docs/a.md"), field.at(6, "src/a.py"), field.at(7, "docs/key.md"), field.at(8, "CLAUDE.md"),
            field.at(9), field.at(10, "src/b.py", "docs/a.md"), field.at(11, "elsewhere.txt"), field.at(12, "docs/b c.md")]
    for minute, path in ((13, "src/main.py"), (15, "docs/main.md")):  # the main line goes on and is merged in
        field.at(minute, path, branch="main")
        field.git("switch", "-q", "issue/T-1")
        field.git("merge", "-q", "--no-ff", "-m", "main again", "main~0")
        shas.append(field.head())
        field.git("switch", "-q", "main")
    base = field.head("main~2")
    place = at.main_checkout(str(field.root), str(field.folder))
    board = at.Board(str(field.folder))
    seen = at.Seen(place, board, [board.by_id["T-1"]])
    config = atrio_paths.load_config(str(field.root / ".claude" / "atrio.json"))
    per_commit = {}
    for sha in mt.git_text(["rev-list", "%s..issue/T-1" % base], str(field.root)).split():
        names = mt.git(["diff", "--name-only", "-z", "--no-renames", sha + "^1", sha], str(field.root)).stdout.split(b"\0")
        per_commit[sha] = mt.check_paths([("100644", "100644", "M", n) for n in names if n], config, ())[1]
    risky = mt.risky_patterns(config)
    for sha in shas:
        touched = [n for n in per_commit[sha] if atrio_paths.match_any(n, risky, exact=False)]
        only = {s: per_commit[s] if s == sha else {} for s in per_commit}
        last, why = mt.last_touching(str(field.root), base, "issue/T-1", only, {"ceo_gated", "code"}, touched)
        assert why is None and seen.asks_for_a_reading(seen.commits[sha]) == (last == sha), per_commit[sha]
    assert [seen.asks_for_a_reading(seen.commits[sha]) for sha in shas] == [
        False, True, True, True, False, True, True, False, True, False]


# -- who works on what, and the queue

def test_every_team_lead_on_duty_and_a_seat_without_a_file(field, capsys):
    for n, name in enumerate(("tl", "tl-docs", "tl-a", "tl-b", "tl-c", "cto")):
        seat(field, name, "s%d" % n)
    (field.windows / "s0.jsonl").write_text("{}", encoding="utf-8")
    os.utime(field.windows / "s0.jsonl", (0, datetime.datetime(2026, 1, 2, 10, 30, tzinfo=datetime.timezone.utc).timestamp()))
    field.put("TE-1/T-2.md", working("T-2", "tl-far", waits='"a yes"'))
    none = {"recorded": False}
    assert asked(field, capsys)["seats"] == [
        {"seat": "tl", "last_sign": {"recorded": True, "value": clock(30), "source": "session"}, "tasks": ["T-1"]},
        {"seat": "tl-a", "last_sign": none, "tasks": []}, {"seat": "tl-b", "last_sign": none, "tasks": []},
        {"seat": "tl-c", "last_sign": none, "tasks": []}, {"seat": "tl-docs", "last_sign": none, "tasks": ["T-3"]},
        {"seat": "tl-far", "last_sign": none, "tasks": ["T-2"]}]


def test_the_queue_the_order_and_a_planned_task_that_needs_another(field, capsys):
    field.put("BACKLOG.md", "- T-5\n- TE-1\n")
    field.put("single/T-5.md", full("T-5", "Oil the door", helps="none", needs="[T-1, T-6]"))
    field.put("single/T-6.md", full("T-6", "Buy oil", helps="none"))
    field.put("PAUSED.md", "# The queue is paused\n\nwhy: no light\n")
    got = asked(field, capsys)
    assert got["form"] == 1 and got["project"] == "shelf" and got["merge"] is None
    assert got["queue"] == {"next": ["T-5", "T-2", "T-6"], "paused": {
        "recorded": True, "value": "why: no light", "source": "board/tasks/PAUSED.md"}}
    assert [t["tid"] for t in got["tasks"]] == ["T-5", "TE-1", "T-1", "T-2", "T-3", "T-6"]
    line = got["tasks"][0]
    assert line["waiting"]["value"] == {"for": "It needs T-1 (in work), T-6 (planned)", "on": "T-1", "since": None}
    assert line["epic"] is None and line["seat"] == line["step"] == {"recorded": False}
    assert got["tasks"][2]["epic"] == "TE-1" and got["tasks"][2]["seat"]["value"] == "tl"
    assert any(f.startswith("T-6: order: is in no list") for f in got["faults"])


def test_one_planned_task(field, capsys):
    field.put("TE-1/T-2.md", full("T-2", "Sweep the floor", needs="[T-1, T-9]"))
    got = asked(field, capsys, "T-2")
    assert got["needs"] == [{"tid": "T-1", "title": "Label the shelves", "state": "in work"},
                            {"tid": "T-9", "title": None, "state": None}]
    assert got["place"]["value"]["number"] == got["place"]["value"]["of"] == 1
    assert "needs T-1 (in work), T-9 (no ticket)" in got["place"]["value"]["blocked_by"]
    for key in ("result", "acceptance", "ceo_answer", "merge", "step", "seat"):
        assert got[key] == {"recorded": False}, key
    assert got["readings"] == got["commits"] == got["designs"] == []


def test_one_finished_task_gives_every_part_whole(field, capsys):
    field.put("docs/plan.md", "The plan.\n", top=True)
    field.put("plan.md", "Not this.\n", top=True)
    text = ("---\nkind: task\ntid: T-1\ntype: feature\nstate: %s\nseat: tl\nhelps: TE-1.1\nsize: 1 x 1\nrisky: no\n"
            "needs: []\nmood: bright\nmade: 2026-01-01\n---\n# T-1: Label the shelves\n\n*From:* a talk.\n\n"
            "## Objective\nEach shelf says what it holds.\n\n## Key results\n1. Every shelf has a label.\n\n"
            "## Definition of done\nThe common list.\n\n## Design\n`docs/plan.md`, docs/gone.md, docs/../plan.md\n\n"
            "## A part no program knows\nOne.\n\n  Two, after a blank line.\n\n## Result\nAll is built.\n\n## Acceptance\n"
            "By the CTO: **achieved.**\n- *Seen by me:* the CEO's shelf.\n- **The CEO, 2026-01-03:** \"Yes\":\n"
            "  it is what was meant.\n- *Left:* nothing.\n")
    field.put("TE-1/T-1.md", text % "planned")
    shas = {}
    for minute, state in ((3, "in work"), (30, "built"), (40, "achieved")):
        field.put("TE-1/T-1.md", text % state)
        field.patch.setenv("GIT_COMMITTER_DATE", clock(minute))
        field.git("add", "-f", "board/tasks/TE-1/T-1.md")
        field.git("commit", "-q", "--allow-empty", "-m", "state")
        shas[state] = field.head()
        if state == "in work":
            first = field.at(5, "src/a.py", message="Labels")
            bad = field.review(first, "FAIL", 8, began=clock(6))
            second = field.at(10, "src/a.py", message="Better labels")
            good = field.review(second, "PASS", 15, began=clock(11))
            merged = field.join(20)
            field.git("branch", "-q", "-D", "issue/T-1")
    field.steps((1, "begun", {}), (29, "built", {"went": "1 x 1"}))
    got = asked(field, capsys, "T-1")
    assert got["header"]["mood"] == "bright" and got["header"]["state"] == "achieved"
    assert [p["heading"] for p in got["parts"]] == [None, "Objective", "Key results", "Definition of done", "Design",
                                                   "A part no program knows", "Result", "Acceptance"]
    lines = (text % "x").split("\n")
    assert all(lines[p["line"] - 1] == ("## " + p["heading"] if p["heading"] else "*From:* a talk.") for p in got["parts"])
    assert got["parts"][0]["text"] == "*From:* a talk."
    assert got["parts"][5]["text"] == "One.\n\n  Two, after a blank line."
    assert got["designs"] == [{"file": "docs/plan.md", "text": "The plan.\n"}]
    assert got["result"]["value"] == "All is built." and got["acceptance"]["value"].startswith("By the CTO")
    assert got["ceo_answer"]["value"] == '- **The CEO, 2026-01-03:** "Yes":\n  it is what was meant.'
    assert [(r["verdict"], r["must_fix"], r["began"], r["ended"], r["file"]) for r in
            sorted(got["readings"], key=lambda r: r["ended"])] == [
        ("FAIL", [1], clock(6), clock(8), bad), ("PASS", [], clock(11), clock(15), good)]
    assert all(r["text"].startswith("---\nbrief: T-1") and "All is said." in r["text"] for r in got["readings"])
    assert [(c["sha"], c["subject"]) for c in got["commits"]] == [
        (first, "Labels"), (second, "Better labels"), (merged, "Merge issue/T-1 (brief T-1)")]
    assert got["merge"]["value"] == {"commit": merged, "at": clock(20)}
    assert got["step"] == got["place"] == {"recorded": False}
    assert [(e["at"], e["what"], e["exact"]) for e in got["timeline"]][1:] == [
        (clock(1), "begun", True), (clock(6), "reading began", True), (clock(8), "reading ended", True),
        (clock(11), "reading began", True), (clock(15), "reading ended", True), (clock(20), "in", True),
        (clock(29), "built", True), (clock(40), "achieved", False)]
    assert got["timeline"][0]["what"] == "made" and got["timeline"][-1]["source"] == "commit " + shas["achieved"]


def test_an_epic_names_its_tasks_in_order(field, capsys):
    got = asked(field, capsys, "TE-1")
    assert got["tasks"] == [{"tid": "T-1", "title": "Label the shelves", "state": "in work"},
                            {"tid": "T-2", "title": "Sweep the floor", "state": "planned"},
                            {"tid": "T-3", "title": "Label the shelves", "state": "in work"}]


# -- what is private, the lock, and what cannot be looked at

@pytest.mark.parametrize("how", ["yes", "a word nobody reads", "capital", "no colon"])
def test_a_private_ticket_hands_out_its_header_and_title_only(field, capsys, merging, how):
    head = field.at(5, "src/a.py", message="zebra commit")
    field.review(head, "PASS", 8, zebra="zebra")
    field.reader(6, 9, ask="read issue/T-1, the zebra")
    field.put("docs/zebra.md", "zebra\n", top=True)
    text = working("T-1", "tl", risky="yes", private="yes", objective="A zebra.", results="- A zebra.\n1. A zebra.", done="A zebra.",
                   today="zebra", proof="zebra", scope="zebra")
    text += "\n## Design\ndocs/zebra.md\n\n## Result\nzebra\n\n## Acceptance\nThe CEO: zebra\n"
    text = text.replace("private: yes", {"yes": "private: yes", "capital": "Private: yes",
                                          "no colon": "private = yes"}.get(how, "private: until May"))
    field.put("TE-1/T-1.md", text)
    field.put("TE-1/T-1.steps", '{"at": "%s", "what": "begun", "zebra": "zebra"}\n' % clock(1))
    field.git("add", "-f", "board/tasks/TE-1/T-1.md")
    field.git("commit", "-q", "-m", "zebra")
    merging("issue/T-1", 10)
    withheld = {"recorded": False, "private": True}
    for args in ((), ("T-1",), ("T-2",)):
        code, out = run(field, capsys, "data", *args)
        assert code == 0 and "zebra" not in out.lower() and "issue/T-1" not in out and READER[:8] not in out, out
        assert head not in out
        got = json.loads(out)
        assert how == "yes" or any(line.startswith("T-1: ") for line in got["faults"])  # its header's fault is told
        if args == ("T-2",):
            continue
        line = got if args else next(t for t in got["tasks"] if t["tid"] == "T-1")
        assert line["title"] == "Label the shelves" and line["private"] is True
        assert line["seat"] == line["step"] == line["waiting"] == withheld
        if args:
            assert got["header"]["tid"] == "T-1" and got["result"] == got["acceptance"] == got["merge"] == withheld
            assert got["parts"] == got["readings"] == got["commits"] == got["timeline"] == got["designs"] == []
        else:
            assert got["merge"] == {"branch": None, "task": "T-1", "seat": "tl-docs", "since": clock(10)}


def test_a_look_leaves_the_merge_lock_as_it_is(field, capsys, merging):
    assert asked(field, capsys)["merge"] is None and not field.lock.exists()
    lock = merging("issue/T-3", 10)
    line = field.lock.read_bytes()
    assert asked(field, capsys)["merge"]["task"] == "T-3"
    assert field.lock.read_bytes() == line
    with pytest.raises(mt.Busy):
        mt.RunLock(str(field.root)).acquire()
    os.close(lock.fd)  # the run dies: its line stays and nobody holds the lock
    lock.fd = None
    assert asked(field, capsys)["merge"] is None and field.lock.read_bytes() == line
    mt_lock = mt.RunLock(str(field.root))
    assert mt_lock.acquire()["branch"] == "issue/T-3"  # free again, and the next run reads the line
    mt_lock.release()
    assert asked(field, capsys)["merge"] is None


def test_what_cannot_be_looked_at_is_said(field, capsys):
    field.at(5, "src/a.py")
    shutil.rmtree(field.config)
    field.put("TE-1/T-1.steps", "nonsense\n")
    got = asked(field, capsys)
    assert any("whether a reader is at work is not known" in line for line in got["faults"])
    assert "T-1: 1 line of its steps cannot be read" in got["faults"]


@pytest.mark.parametrize("line", [5, "ma in", ["main"], "", None, "issue/T-1", "Issue/x"])
def test_a_broken_name_of_the_main_line_is_no_data(field, capsys, line):
    field.put(".claude/atrio.json", json.dumps(dict(LISTS, integration_branch=line)), top=True)
    for args in ((), ("T-1",)):
        code, out = run(field, capsys, "data", *args)
        assert code == 1 and "integration_branch" in out


@pytest.mark.parametrize("line", ["issues", "issues/x", "x/issue/T-1", "tissue/x"])
def test_a_name_that_only_looks_like_a_tasks_branch_is_a_main_line(field, capsys, line):
    field.git("branch", line, "main")
    field.put(".claude/atrio.json", json.dumps(dict(LISTS, integration_branch=line)), top=True)
    assert asked(field, capsys)["faults"] == []


def test_a_main_line_that_is_not_there_is_said(field, capsys):
    field.review(field.at(5, "src/a.py"), "PASS", 9)
    field.join(20)
    assert asked(field, capsys)["faults"] == []
    field.put(".claude/atrio.json", json.dumps(dict(LISTS, integration_branch="trunk")), top=True)
    assert any("trunk" in line for line in asked(field, capsys)["faults"])


def test_a_steps_line_by_hand_is_told_in_utc_or_passed_over(field, capsys):
    field.put("TE-1/T-1.md", working("T-1", waits='"a yes"'))
    field.put("TE-1/T-1.steps", '{"at": "2026-01-02T12:04:00+02:00", "what": "waits", "for": "a yes", "on": "ceo"}\n')
    assert about(field, capsys)["waiting"]["value"] == {"for": "a yes", "on": "ceo", "since": clock(4)}
    field.put("TE-1/T-1.steps", '{"at": "%s", "what": "waits", "for": "a yes", "on": ["ceo"]}\n' % clock(4))
    got = asked(field, capsys)
    assert "T-1: 1 line of its steps cannot be read" in got["faults"]
    assert about(field, capsys)["waiting"]["value"] == {"for": "a yes", "on": None, "since": None}


def test_data_asks_git_four_times_however_many_tasks_there_are(field, capsys, monkeypatch):
    for n in range(4, 9):
        field.put("TE-1/T-%d.md" % n, working("T-%d" % n, "tl-%d" % n))
        field.git("branch", "issue/T-%d" % n)
    field.at(5, "src/a.py")
    calls, real = [], atrio_paths.run_git
    monkeypatch.setattr(atrio_paths, "run_git", lambda args, **more: calls.append(args[0]) or real(args, **more))
    assert run(field, capsys, "data")[0] == 0
    assert calls == ["rev-parse", "for-each-ref", "log", "log"]


def test_nothing_of_this_computer_is_handed_out(field, capsys):
    seat(field, "tl", "session-of-tl")
    (field.windows / "session-of-tl.jsonl").write_text("{}", encoding="utf-8")
    field.at(5, "src/a.py")
    field.reader(6)
    for args in ((), ("T-1",)):
        out = run(field, capsys, "data", *args)[1]
        for secret in (str(field.root), field.root.as_posix(), "session-of-tl", "read issue", READER):
            assert secret not in out.replace("\\\\", "\\"), secret


def test_no_such_ticket_is_no_data(field, capsys):
    code, out = run(field, capsys, "data", "T-77")
    assert code == 1 and "T-77 has no ticket" in out


def test_control_characters_come_as_json_writes_them(field, capsys):
    field.put("TE-1/T-1.md", working("T-1", objective="Turned \u202e round \u0085 and \u2028 broken."))
    code, out = run(field, capsys, "data", "T-1")
    assert code == 0 and not re.search("[\u202e\u0085\u2028]", out) and out.count("\n") == 1
    assert json.loads(out)["parts"][0]["text"] == "Turned \u202e round \u0085 and \u2028 broken."
