"""The task tickets' program (ticket T-11), over made-up tickets in scratch repositories.

Each refusal of `new` and each fault of `check` has its own case, and a case names the whole line or a part of it that
no other rule writes.
"""
import json
import os
from pathlib import Path

import pytest

import atrio_guard
import atrio_paths
import atrio_tasks as at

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


@pytest.fixture
def world(tmp_path, monkeypatch):
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    world = World(tmp_path / "project")
    world.git("init", "-q")
    world.commit()
    return world


def run(world, capsys, *args, project=None):
    code = at.main(list(args) + ["--project", str(project or world.root)])
    got = capsys.readouterr()
    return code, got.out + got.err


def check(world, capsys):
    return run(world, capsys, "check")


def files(world):
    return {p.relative_to(world.folder).as_posix(): p.read_bytes() for p in world.folder.rglob("*") if p.is_file()}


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
    (dict(size="2 x 3"), "T-1: size: 2 x 3 is 6: split it"),
    (dict(size="3 x 3"), "T-1: size: 3 x 3 is 9: split it"),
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


def test_a_dropped_task_too_large_is_left_alone(world, capsys):
    world.base()
    world.put("TE-1/T-1.md", task(size="3 x 3", state="dropped"))
    assert check(world, capsys)[0] == 0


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
    assert code == 1 and "used numbers are not known" in out and files(bare) == {}
    bare.git("init", "-q")  # a repository with no commit has no history either
    code, out = run(bare, capsys, "new", "task", "A thing")
    assert code == 1 and "used numbers are not known" in out and files(bare) == {}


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


def test_git_that_cannot_start(world, capsys, monkeypatch):
    def gone(*args, **kwargs):
        raise FileNotFoundError("git")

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
    assert source.count('= "board/tasks"') == 1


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
    assert "another `new` runs" in second[0] and at.LOCK in second[0]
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
