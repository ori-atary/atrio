"""The status page's program (ticket T-17), over a made-up project in a scratch repository.

Each test holds what stands on the page against the records it was read from. The page itself is drawn by the roadmap
skill's own test harness, so what the CEO would copy is what the asks' program is given.
"""
import datetime
import json
import os
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "skills" / "roadmap-page" / "scripts")]
import atrio_asks  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_status as st  # noqa: E402
import check as page_check  # noqa: E402
from test_atrio_asks import ask  # noqa: E402
from test_atrio_tasks import epic, task  # noqa: E402
from test_roadmap_page import by_id, draw, words_of  # noqa: E402

NOW = datetime.datetime(2026, 4, 14, 18, 30, tzinfo=datetime.timezone.utc)
READ = "read on " + st._when(NOW)
CONFIG = {"integration_branch": "main", "write_allowlist": {"demo-cto": ["board/**"], "demo-tl": []},
          "paths": {"code": [], "docs": ["board/**"], "ceo_gated": [], "governing": [".claude/**"]}}
BOARD = """# Board
Refreshed: 2026-04-14 09:00 local.

## Decisions waiting

- CEO-1 r1 (no request): May we do thing 1? So what: it matters.
- CEO-4 r1 (no request): An older question. So what: it was asked before the files.

## Blocked

- The printer waits for
  its paper.

## Risks

- None.
"""
SECRET = "the hidden matter"


def ago(hours):
    return NOW - datetime.timedelta(hours=hours)


class World:
    def __init__(self, root):
        self.root = root
        root.mkdir()
        self.git("init", "-q", "-b", "main")
        self.put(".claude/atrio.json", json.dumps(CONFIG))

    def put(self, where, text):
        path = self.root.joinpath(*where.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8") if isinstance(text, str) else text)

    def ticket(self, text):
        tid = re.search(r"^tid: (\S+)$", text, re.M).group(1)
        self.put("board/tasks/TE-1/%s.md" % tid, text)

    def asks(self, **more):
        for n, text in more.items():
            self.put("board/decisions/asks/CEO-%s.md" % n[1:], text)

    def git(self, *args, hours=0):
        when = ago(hours).isoformat()
        done = atrio_paths.run_git(
            ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "core.autocrlf=false"] + list(args),
            cwd=str(self.root), capture_output=True, timeout=30,
            env=dict(os.environ, GIT_COMMITTER_DATE=when, GIT_AUTHOR_DATE=when))
        assert done.returncode == 0, done.stderr
        return done.stdout.decode()

    def commit(self, hours):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "x", hours=hours)

    def status(self, now=NOW):
        return st.plan_of(str(self.root), now)[0]["status"]


@pytest.fixture
def world(tmp_path, monkeypatch):
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    return World(tmp_path / "project")


@pytest.fixture
def full(world):
    """A ticket in each state, a paused queue, and open decisions of each kind."""
    ids = ", ".join("T-%d" % n for n in range(1, 11))
    world.put("board/decisions/2026-01-02-approval.md", "**Objective:** Make the shelves easy to find.\n")
    world.put("board/tasks/BACKLOG.md", "# The order\n- TE-1\n")
    world.put("board/BOARD.md", BOARD)
    world.ticket(epic(tasks="[%s]" % ids, done="- [x] The shelves stand\n- [ ] Every task is done,\n  or dropped"))
    for n, state in ((1, "built"), (2, "in work"), (3, "planned"), (4, "planned"), (5, "planned"), (7, "in work"),
                     (8, "planned"), (10, "achieved")):
        world.ticket(task("T-%d" % n, "Shelf %d" % n, state=state))
    world.commit(50)
    seat = {"seat": "tl", "area": "[docs/a.md]"}
    world.ticket(task("T-1", "Shelf 1", state="achieved"))
    world.ticket(task("T-2", "Shelf 2", state="built"))
    world.ticket(task("T-3", "Shelf 3", state="in work", **seat))
    world.ticket(task("T-4", "Shelf 4", state="in work", waits='"the paint"', **seat))
    world.ticket(task("T-5", "Shelf 5", state="in work", private="yes", waits=SECRET, **seat))
    world.put("board/tasks/TE-1/T-6.md", "no header\n")
    world.ticket(task("T-7", "Shelf 7", state="dropped"))
    world.commit(3)
    world.put("board/tasks/PAUSED.md", "The painter is away.\n")
    world.asks(_1=ask(1, blocks="yes"), _2=ask(2, private="yes"), _3=ask(3).replace("type: decision", "type: dream"),
               _5=ask(5, state="withdrawn", closed="closed: 2026-04-01 10:00", more="\n## Answer\nGone.\n"))
    return world


def texts(part):
    return [item["text"] for item in part["items"]]


# ---------------------------------------------------------------------------- key result 2: the page and the records

def test_each_number_and_each_name_on_the_page_is_that_of_the_records(full):
    status = full.status()
    what, done, missing = status["where"]["lines"]
    assert (what["label"], what["text"]) == ("What Shelves is for", "Make the shelves easy to find.")
    assert what["age"] == "approved on 02/01/2026"
    # of ten, T-7 is dropped; T-6 cannot be read and T-9 has no ticket
    assert done["text"] == ("3 of 9 are built, 2 of these accepted. Not known: T-6 (its ticket cannot be read), "
                            "T-9 (no ticket).")
    assert missing["text"] == "4 tasks are left, and of 2 it is not known."
    assert missing["folded"] == ["T-3: Shelf 3 (in work)", "T-4: Shelf 4 (in work)", "T-5: Shelf 5 (in work)",
                                 "T-8: Shelf 8"]
    assert missing["open"] == ["Every task is done, or dropped"] and missing["after"] == "No date has been given."
    assert {done["age"], missing["age"]} == {READ}

    today = status["today"]
    assert texts(today["finished"]) == ["T-1: Shelf 1: accepted", "T-2: Shelf 2: built", "T-7: Shelf 7: dropped"]
    assert today["finished"]["notKnown"] == []
    assert today["inWork"]["items"] == [{"text": "T-3: Shelf 3, with the Team Lead",
                                         "age": "last sign of life on " + st._when(ago(3))}]
    assert today["inWork"]["notKnown"] == [
        "T-6: its ticket cannot be read: there is no header (the first line is not ---)"]
    assert today["stuck"]["items"] == [
        {"text": "T-4: Shelf 4, waits for: the paint"}, {"text": "T-5: Shelf 5, waits for: held privately"},
        {"text": "The queue is paused: The painter is away."},
        {"text": "Work waits for your decision CEO-1: May we do thing 1?"},
        {"text": "The printer waits for its paper.", "age": "written by hand, as of 14/04/2026 at 09:00"}]
    assert today["stuck"]["notKnown"] == []

    asks = status["asks"]
    assert [a["id"] for a in asks["items"]] == ["CEO-1", "CEO-2"]
    assert asks["items"][1] == {"id": "CEO-2", "private": True}
    assert asks["unread"] == ["CEO-3: its file does not hold the form, so it is not shown",
                              "CEO-4: it stands on the CEO's page and has no file"]
    card = asks["items"][0]
    assert card["options"] == [{"letter": "A", "text": "Yes. It goes out."}, {"letter": "B", "text": "No."}]
    assert card["recommended"] == {"letter": "A", "why": "it is ready."}
    assert (card["rev"], card["blocks"], card["age"]) == (1, True, "asked on 23/12/2026 at 09:50")
    assert (card["why"], card["waits"], card["goesOn"]) == ("It matters. A lot.", "The release waits.", "Nothing.")


def test_a_state_changed_after_the_page_was_made_is_seen_in_the_next_one(full):
    before = full.status()
    full.ticket(task("T-8", "Shelf 8", state="built"))
    after = full.status()
    assert before["where"]["lines"][1]["text"].startswith("3 of 9")
    assert after["where"]["lines"][1]["text"].startswith("4 of 9")
    assert "T-8: Shelf 8: built" not in texts(before["today"]["finished"])
    assert "T-8: Shelf 8: built" in texts(after["today"]["finished"])


def test_nothing_private_gets_onto_the_page(full, tmp_path):
    out = tmp_path / "status.html"
    assert st.main(["page", "--project", str(full.root), "--out", str(out)]) == 0
    page = out.read_text(encoding="utf-8")
    assert SECRET not in page and atrio_asks.PRIVATE_TITLE not in page and "CEO-2" in page and "Shelf 5" in page


# ------------------------------------------------------------------------------------------------------- the period

@pytest.fixture
def steps(world):
    """T-1 was built 40 hours ago, T-2 27 hours ago, T-3 one hour ago; the first ticket is 60 hours old."""
    world.commit(70)
    for hours, built in ((60, 0), (40, 1), (27, 2), (1, 3)):
        for n in (1, 2, 3):
            world.ticket(task("T-%d" % n, "Shelf %d" % n, state="built" if n <= built else "planned"))
        world.commit(hours)
    return world


def keep(world, when, link=None):
    path = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "status" / "demo.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"read": when.isoformat(), "link": link}), encoding="utf-8")
    return path


@pytest.mark.parametrize("last, names, period", [
    (30, ["T-2", "T-3"], "Since your last status, on %s." % st._when(ago(30))),
    (2, ["T-3"], "The last 24 hours: since %s." % st._when(ago(24))),
    (None, ["T-3"], "The last 24 hours: since %s. No earlier status is known." % st._when(ago(24)))])
def test_the_period_is_a_day_or_since_the_last_status_if_that_is_longer_ago(steps, last, names, period):
    if last is not None:
        keep(steps, ago(last))
    today = steps.status()["today"]
    assert [text.split(":")[0] for text in texts(today["finished"])] == names and today["period"] == period


@pytest.mark.parametrize("hours", [65, 90])  # a commit without tickets, and none at all
def test_before_the_first_ticket_nothing_is_called_finished(steps, hours):
    keep(steps, ago(hours))
    assert steps.status()["today"]["finished"] == {
        "items": [], "notKnown": ["what was finished before " + st._when(ago(60))], "age": READ}


def test_the_state_of_then_is_that_of_the_main_line_and_not_of_a_branch(world):
    world.ticket(task("T-1", state="planned"))
    world.commit(50)
    world.git("branch", "issue/T-2")
    world.ticket(task("T-1", state="built"))
    world.commit(40)
    world.git("switch", "-q", "issue/T-2")
    world.commit(30)  # the newest commit before the period, and it holds the tickets of 50 hours ago
    world.git("switch", "-q", "main")
    world.git("merge", "-q", "--no-ff", "-m", "m", "issue/T-2", hours=20)
    assert world.status()["today"]["finished"]["items"] == []


def test_beside_a_branch_that_takes_pull_requests_only_each_finished_task_is_named_once(world, tmp_path):
    """The project works on `work` beside such a `main` (docs/merge-tool.md): each request is merged on a real remote by a
    merge commit, and `work` then moves forward to it. Its first parent is the old `main`, not the line of the work."""
    remote, host = str(tmp_path / "remote.git"), str(tmp_path / "host")
    world.commit(90)
    world.git("init", "-q", "--bare", "-b", "main", remote)
    world.git("remote", "add", "origin", remote)
    world.git("push", "-q", "origin", "main")
    world.git("switch", "-q", "-c", "work")
    world.git("clone", "-q", remote, host)

    def build(hours, built):
        for n in (1, 2, 3, 4):
            world.ticket(task("T-%d" % n, "Shelf %d" % n, state="built" if n <= built else "planned"))
        world.commit(hours)

    def request(hours):
        world.git("push", "-q", "origin", "work")
        world.git("-C", host, "fetch", "-q")
        world.git("-C", host, "merge", "-q", "--no-ff", "-m", "request", "origin/work", hours=hours)
        world.git("-C", host, "push", "-q", "origin", "main")
        world.git("pull", "-q", "--ff-only", "origin", "main")
        assert len(world.git("log", "-1", "--format=%P").split()) == 2

    def finished(last):
        keep(world, ago(last))
        part = world.status()["today"]["finished"]
        return [text.split(":")[0] for text in texts(part)], part["notKnown"]
    build(80, 0)
    build(60, 1)
    request(55)
    build(50, 0)  # opened again, and built again with the very words that the request holds
    build(45, 1)
    request(43)
    build(40, 2)
    build(10, 3)
    request(5)
    for last, names in ((24, ["T-3"]), (42, ["T-2", "T-3"]), (48, ["T-1", "T-2", "T-3"]), (52, ["T-2", "T-3"]),
                        (58, ["T-2", "T-3"]), (70, ["T-1", "T-2", "T-3"])):
        assert finished(last) == (names, []), last
    assert finished(85) == ([], ["what was finished before " + st._when(ago(80))])
    build(1, 4)  # and the work goes on behind the request
    assert finished(24) == (["T-3", "T-4"], [])


def test_a_ticket_that_could_not_be_read_then_is_named_and_not_called_finished(world):
    world.put("board/tasks/TE-1/T-1.md", "no header\n")
    world.commit(30)
    world.ticket(task("T-1", state="built"))
    done = world.status()["today"]["finished"]
    assert done["items"] == [] and done["notKnown"][0].startswith("T-1: its ticket could not be read at that time")


@pytest.mark.parametrize("was, now, words", [
    ("planned", "achieved", "built and accepted"), ("built", "achieved", "accepted"),
    ("built", "missed", "closed as missed"),
    ("achieved", "built", None), ("dropped", "dropped", None), ("built", "in work", None)])
def test_built_and_accepted_are_told_apart(world, was, now, words):
    world.ticket(task("T-1", "A", state=was))
    world.commit(30)
    world.ticket(task("T-1", "A", state=now))
    assert texts(world.status()["today"]["finished"]) == ([] if words is None else ["T-1: A: " + words])


# ------------------------------------------------------------------------------------------------ in work and stuck

def test_the_last_sign_of_life_is_a_commit_of_the_tasks_own(world):
    for n in (1, 17):
        world.ticket(task("T-%d" % n, state="in work", seat="tl-second" if n == 17 else "tl", area="[docs/a.md]"))
    world.commit(9)
    world.put("other.md", "x")
    world.commit(5)
    world.git("branch", "issue/T-1")  # just cut: its newest commit is one of the main line
    world.git("switch", "-q", "-c", "issue/T-17-page")
    world.commit(2)
    world.git("switch", "-q", "main")
    assert world.status()["today"]["inWork"]["items"] == [
        {"text": "T-1: Label the shelves, with the Team Lead", "age": "last sign of life on " + st._when(ago(9))},
        {"text": "T-17: Label the shelves, with the Team Lead at the seat tl-second",
         "age": "last sign of life on " + st._when(ago(2))}]


def test_a_ticket_in_no_commit_has_no_sign_of_life(world):
    world.commit(30)
    world.ticket(task("T-1", state="in work", seat="tl", area="[docs/a.md]"))
    today = world.status()["today"]
    assert today["inWork"]["items"][0]["age"] == "no commit yet"
    assert today["finished"]["notKnown"] == ["what was finished: no ticket is in git yet"]


FULL_TICKET = dict(area="[docs/a.md]", today="x", proof="x", scope="x")


@pytest.mark.parametrize("tickets, stuck", [
    ([task("T-1", **{"helps": "none", **FULL_TICKET, "not": "[src/]"})], []),
    ([task("T-1", "A", needs="[T-2]", helps="none", **FULL_TICKET), task("T-2", "B", helps="none")],
     ["Nothing can be taken. The next one is T-1: A: ", "needs T-2 (planned)", "; 1 behind it are blocked too"]),
    ([task("T-1", "A", private="yes", helps="none", needs="[T-2]", **FULL_TICKET)], ["T-1: A: why is held privately"]),
    ([task("T-1", state="in work", helps="none", area="[docs/a.md]")], None)])
def test_with_nothing_in_work_the_page_says_why_the_next_task_cannot_be_taken(world, tickets, stuck):
    for text in tickets:
        world.put("board/tasks/single/%s.md" % re.search("tid: (.*)", text).group(1), text)
    world.commit(30)
    got = texts(world.status()["today"]["stuck"])
    if stuck:
        assert len(got) == 1 and all(part in got[0] for part in stuck), got
    else:
        assert got == []


@pytest.mark.parametrize("state, private, said", [
    ("built", "no", "the merge of T-2; over: T-2 is built"), ("in work", "no", "the merge of T-2"),
    ("built", "yes", "held privately")])
def test_a_wait_for_a_task_that_is_done_is_shown_as_over(world, state, private, said):
    seat = {"seat": "tl", "area": "[docs/a.md]"}
    world.ticket(task("T-1", "A", state="in work", private=private, waits='"the merge of T-2"', **seat))
    world.ticket(task("T-2", "B", state=state, **seat))
    world.put("board/tasks/TE-1/T-1.steps", json.dumps(
        {"at": "2026-04-14T08:00:00Z", "what": "waits", "for": "the merge of T-2", "on": "T-2"}) + "\n")
    assert texts(world.status()["today"]["stuck"])[0] == "T-1: A, waits for: " + said


@pytest.mark.parametrize("board, said", [
    (None, "what is blocked by hand: there is no BOARD.md"),
    ("# Board\n", 'what is blocked by hand: board/BOARD.md has no part "Blocked"'),
    (b"## Blocked\n\xff\n", "what is blocked by hand: board/BOARD.md cannot be read")])
def test_a_page_of_the_ceo_that_does_not_say_what_is_blocked_is_named(world, board, said):
    world.ticket(task("T-1"))
    if board is not None:
        world.put("board/BOARD.md", board)
    world.commit(30)
    status = world.status()
    assert said in status["today"]["stuck"]["notKnown"]
    assert any("cannot be read" in text for text in status["asks"]["unread"]) == isinstance(board, bytes)


@pytest.mark.parametrize("words", ["- Nothing.", "Nothing", "- none"])
def test_nothing_blocked_by_hand_is_nothing(world, words):
    world.ticket(task("T-1"))
    world.put("board/BOARD.md", "# Board\n\n## Blocked\n\n%s\n\n## Risks\n" % words)
    world.commit(30)
    stuck = world.status()["today"]["stuck"]
    assert not any("hand" in item.get("age", "") for item in stuck["items"]) and stuck["notKnown"] == []


# -------------------------------------------------------------------------------------------------- the big picture

@pytest.mark.parametrize("change, said", [
    ({}, "No date has been given."),
    ({"release": "2026-05-01, 2026-01-02-approval.md"}, "The release is set for 01/05/2026."),
    ({"release": "soon"}, "The date is not known"), ({"release": "2026-05-01, nowhere.md"}, "The date is not known"),
    ({"release": "2026-05-41, 2026-01-02-approval.md"}, "The date is not known")])
def test_a_date_is_named_only_with_the_decision_that_gave_it(full, change, said):
    full.ticket(epic(**change))
    assert full.status()["where"]["lines"][2]["after"].startswith(said)


def test_an_epic_that_is_private_or_whose_list_or_approval_cannot_be_read_says_so(full):
    full.ticket(epic(tasks="[T-1]", private="yes", objective=SECRET, done="- [ ] " + SECRET))
    lines = full.status()["where"]["lines"]
    assert lines[0]["text"] == "Held privately." and SECRET not in json.dumps(lines)
    full.ticket(epic(tasks="T-1", objective="Something nobody approved."))
    what, done, missing = full.status()["where"]["lines"]
    assert what["age"] == "its approval was not found"
    assert done["text"] == missing["text"] == "Not known: the list of tasks in TE-1 cannot be read."


def test_the_first_epic_in_work_in_the_backlogs_order_is_the_big_picture(full):
    full.put("board/tasks/TE-2/TE-2.md", epic("TE-2", tasks="[]").replace("Shelves", "Lamps"))
    full.put("board/tasks/BACKLOG.md", "- TE-2\n- TE-1\n")
    assert full.status()["where"]["lines"][0]["label"] == "What Lamps is for"
    full.put("board/tasks/BACKLOG.md", b"\xff")
    assert "the backlog cannot be read" in full.status()["where"]["lines"][0]["text"]
    for tid in ("TE-1", "TE-2"):
        (full.root / "board" / "tasks" / tid / (tid + ".md")).unlink()
    full.put("board/tasks/BACKLOG.md", "")
    assert {line["text"] for line in full.status()["where"]["lines"]} == {"Not known: no epic is in work."}


@pytest.mark.parametrize("broken, said", [
    ("no header\n", "the ticket of TE-1 cannot be read"),
    (epic(tasks="[T-1]").replace("state: in work", "state: In work"), "the ticket of TE-1 cannot be read"),
    (None, "TE-1 has no ticket")])
@pytest.mark.parametrize("second", [False, True])
def test_an_epic_that_cannot_be_read_is_named_and_the_one_behind_it_is_not_shown_instead(full, broken, said, second):
    full.put("board/tasks/BACKLOG.md", "- TE-1\n- TE-2\n" if second else "- TE-1\n")
    if second:
        full.put("board/tasks/TE-2/TE-2.md", epic("TE-2", tasks="[]").replace("Shelves", "Lamps"))
    if broken is None:
        (full.root / "board/tasks/TE-1/TE-1.md").unlink()
    else:
        full.put("board/tasks/TE-1/TE-1.md", broken)
    lines = full.status()["where"]["lines"]
    assert {line["text"] for line in lines} == {"Not known: %s." % said} and "Lamps" not in json.dumps(lines)


def test_tickets_that_git_leaves_out_of_an_archive_are_not_known(steps):
    steps.put(".gitattributes", "board/ export-ignore\nboard/tasks/ export-ignore\n")
    steps.put("board/tasks/BACKLOG.md", "# The order\n")  # the tickets of then are read where they last changed
    steps.commit(26)
    assert steps.status()["today"]["finished"]["items"] == []
    assert steps.status()["today"]["finished"]["notKnown"] == [
        "what was finished: git does not hand out the tickets of that time"]


def test_what_was_finished_is_named_though_the_tickets_were_left_out_of_an_archive_later(steps):
    steps.put(".gitattributes", "board/ export-ignore\nboard/tasks/ export-ignore\n")
    steps.commit(26)  # the tickets last changed 27 hours ago, and there git still hands them out
    today = steps.status()["today"]["finished"]
    assert [text.split(":")[0] for text in texts(today)] == ["T-3"] and today["notKnown"] == []


def test_without_git_the_page_is_made_and_names_what_only_git_knows(full, monkeypatch):
    def none(*_args):
        raise st.Stop("git failed")
    monkeypatch.setattr(st.tasks, "_git", none)
    status = full.status()
    assert status["today"]["finished"] == {
        "items": [], "notKnown": ["what was finished: git does not answer"], "age": READ}
    assert status["today"]["inWork"]["items"][0]["age"] == "last sign of life not known: git does not answer"
    assert status["where"]["lines"][1]["text"].startswith("3 of 9")


# ---------------------------------------------------------------------------------------------------- the decisions

BIG = """
## The options in full
A: Yes. It goes out.
- **For:** it goes out,
  and soon.
- Against: nothing.
- Means: a release.
- Costs: an hour.
### B
For: quiet. Against: we wait. Means: nothing. Costs: a week.

## For exactly
Version 2.

## Changes
- r2 (2026-04-02 08:00): the costs.
- r3 (2026-04-03 09:15): what it is for.
"""


def test_a_big_decision_brings_its_options_in_full_what_it_is_for_and_when_it_changed(world):
    world.ticket(task("T-1"))
    world.asks(_1=ask(1, rev=3, more=BIG).replace("asked:", "reach: outside\nundo: no\nasked:"),
               _2=ask(2, kind="input"), _3=ask(3, kind="action"))
    one, two, three = world.status()["asks"]["items"]
    assert one["options"] == [
        {"letter": "A", "text": "Yes. It goes out.", "for": "it goes out, and soon.", "against": "nothing.",
         "means": "a release.", "costs": "an hour."},
        {"letter": "B", "text": "No.", "for": "quiet.", "against": "we wait.", "means": "nothing.", "costs": "a week."}]
    assert (one["reach"], one["undo"], one["age"]) == ("outside", "no", "changed on 03/04/2026 at 09:15")
    assert one["why"] == "It matters. A lot. For exactly: Version 2."
    assert two["options"] == [] and two["recommended"] == {"why": "Nothing."}
    assert three["options"] == [{"letter": "A", "text": "Done."}]


def test_without_a_decision_the_page_says_so_and_without_their_folder_it_does_not(world):
    world.ticket(task("T-1"))
    asks = world.status()["asks"]
    assert asks["unread"] == ["the decisions: there is no folder board/decisions/asks"] and not asks["none"]
    world.asks(_1=ask(1, state="withdrawn", closed="closed: 2026-04-01 10:00", more="\n## Answer\nGone.\n"))
    assert world.status()["asks"] == {"items": [], "unread": [], "none": True}


def test_an_answer_copied_from_the_page_is_taken_and_one_to_an_older_wording_is_refused(full, tmp_path, capsys):
    out, folder = tmp_path / "status.html", tmp_path / "drawn"
    folder.mkdir()
    assert st.main(["page", "--project", str(full.root), "--out", str(out)]) == 0
    got = draw(folder, out.read_text(encoding="utf-8"), [
        ["pick", "pick-CEO-1-A", None], ["type", "words-CEO-1", "But not on a Friday."], ["click", "copy", None]])
    assert "Shelf 3" in words_of(got["drawn"]) and "Private" in words_of(by_id(got["drawn"], "ask-CEO-2"))
    answers = tmp_path / "answers.txt"
    answers.write_text(got["copied"][0], encoding="utf-8")
    capsys.readouterr()
    assert atrio_asks.main(["take", str(answers), "--project", str(full.root)]) == 0
    said = capsys.readouterr().out
    assert "CEO-1: would be answered: A (Yes. It goes out.)" in said and "> But not on a Friday." in said
    full.asks(_1=ask(1, rev=2, blocks="yes", more="\n## Changes\n- r2 (2026-04-14 19:00): the price.\n"))
    assert atrio_asks.main(["take", str(answers), "--project", str(full.root)]) == 1
    assert "the ask is at r2 and the answer is for r1: - r2 (2026-04-14 19:00): the price." in capsys.readouterr().out


# --------------------------------------------------------------------------------------------------- the two commands

def test_page_writes_its_file_and_nothing_else(full, tmp_path, capsys):
    def state():
        return (full.git("status", "--porcelain", "--ignored"),
                {p: p.read_bytes() for p in full.root.rglob("*") if p.is_file() and ".git" not in p.parts})

    before = state()
    out = tmp_path / "away" / "status.html"
    assert st.main(["page", "--project", str(full.root), "--out", str(out)]) == 0
    said = capsys.readouterr().out
    assert "publish it as a new private page" in said and "decisions that wait: 2, and 2 not known" in said
    assert "where we are: 3 of 9 are built" in said and "note: faults in the tickets" in said
    now = datetime.datetime.now().astimezone()
    assert page_check.check_page(out.read_text(encoding="utf-8"), now.toordinal())[2] == []
    assert before == state()
    assert not (tmp_path / "config").exists()


def test_page_refuses_a_file_inside_the_project_and_a_worktree(full, tmp_path, capsys):
    inside = full.root / "status.html"
    assert st.main(["page", "--project", str(full.root), "--out", str(inside)]) == 1
    assert "is inside the project" in capsys.readouterr().err and not inside.exists()
    tree = tmp_path / "tree"
    full.commit(1)
    full.git("worktree", "add", "-q", str(tree))
    assert st.main(["page", "--project", str(tree), "--out", str(tmp_path / "x.html")]) == 1
    assert "this is a worktree" in capsys.readouterr().err and not (tmp_path / "x.html").exists()


def test_a_page_that_its_own_check_calls_wrong_is_not_written(full, tmp_path, capsys):
    full.asks(_1=ask(1).replace("Yes. It goes out.", "EXAMPLE CONTENT"))
    assert st.main(["page", "--project", str(full.root), "--out", str(tmp_path / "x.html")]) == 1
    assert "no page was made" in capsys.readouterr().err and not (tmp_path / "x.html").exists()


def test_shown_keeps_the_time_of_reading_and_the_link_for_the_next_page(full, tmp_path, capsys):
    out = tmp_path / "status.html"
    page = ["page", "--project", str(full.root), "--out", str(out)]
    assert st.main(page) == 0
    read = json.loads(page_check.DATA_RE.search(out.read_text(encoding="utf-8")).group(1))["status"]["readAt"]
    assert st.main(["shown", str(out), "--link", "https://example.invalid/a", "--project", str(full.root)]) == 0
    assert st._last(str(full.root)) == (datetime.datetime.fromisoformat(read), "https://example.invalid/a", True)
    assert st.main(["shown", str(out), "--project", str(full.root)]) == 0  # not published this time: the link stays
    capsys.readouterr()
    assert st.main(page) == 0
    assert "publish it at: https://example.invalid/a" in capsys.readouterr().out


@pytest.mark.parametrize("text, link, said", [
    ("no page", "https://example.invalid/a", "is no page of this program"),
    (None, "http://example.invalid/a", "is no link"), (None, "https://a b", "is no link"),
    ('<script type="application/json" id="roadmap-data">{"status": {"project": "other", '
     '"readAt": "2026-04-14T18:30:00+02:00"}}</script>', None, "is the page of the project other")])
def test_shown_refuses_what_is_no_page_of_this_project_and_no_link(full, tmp_path, capsys, text, link, said):
    out = tmp_path / "status.html"
    if text is None:
        assert st.main(["page", "--project", str(full.root), "--out", str(out)]) == 0
    else:
        out.write_text(text, encoding="utf-8")
    assert st.main(["shown", str(out), "--project", str(full.root)] + (["--link", link] if link else [])) == 1
    assert said in capsys.readouterr().err and st._last(str(full.root)) == (None, None, True)


@pytest.mark.parametrize("kept", ["{", "[]", '{"read": "yesterday", "link": null}',
                                  '{"read": "2026-04-14T18:30:00", "link": null}',
                                  '{"read": "2026-04-14T18:30:00+02:00", "link": "javascript:1"}'])
def test_a_last_status_that_cannot_be_read_is_said_on_the_page(steps, kept):
    keep(steps, NOW).write_text(kept, encoding="utf-8")
    assert steps.status()["today"]["period"] == (
        "The last 24 hours: since %s. When your last status was cannot be read." % st._when(ago(24)))
