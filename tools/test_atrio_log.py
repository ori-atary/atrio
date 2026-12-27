"""Tests for tools/atrio_log.py, the log of all decisions. Each test builds a throwaway project; every decision in it
is invented."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_asks as asks  # noqa: E402
import atrio_check as ck  # noqa: E402
import atrio_log as log  # noqa: E402
import atrio_paths  # noqa: E402
import merge  # noqa: E402
import test_atrio_check_board as tb  # noqa: E402  (put, init, commit)

put = tb.put


def commit(root, message):
    tb.commit(root, message, "2026-06-01T12:00:00+00:00")


DECISIONS = "board/decisions"

OLD = """---
date: 2026-03-02
kind: go
brief: demo-20260301-1
paths: [app/door.py]
---
# The door may open both ways

The porter asked because people queued at the one side.

**What the go covers:** the door's second hinge.
"""
NEW = """---
date: 2026-04-05
kind: decision
summary: The window stays shut in winter
why: The heating bill doubled
request: [7, 9]
touches: [window]
reach: part
undo: easy
supersedes: 2026-03-02-door.md (in part)
---
# The window

**The CEO's words:** "shut it".
"""


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "proj"
    root.mkdir()
    put(root, ".claude/atrio.json", json.dumps({"paths": {"code": [], "docs": ["board/**"], "ceo_gated": [],
                                                         "governing": [".claude/**"]},
                                                "write_allowlist": {"demo-cto": ["board/**"]}}))
    put(root, "board/briefs/demo-20260301-1.md", "---\nid: demo-20260301-1\nitems: [3]\n---\n# Brief\n")
    put(root, DECISIONS + "/2026-03-02-door.md", OLD)
    put(root, DECISIONS + "/2026-04-05-window.md", NEW)
    tb.init(root)
    commit(root, "records")
    return root


def run(root, capsys, *args):
    code = log.main(list(args) + ["--project", str(root)])
    got = capsys.readouterr()
    return code, got.out + got.err


def month(root, name):
    return (root / DECISIONS / "log" / name).read_text(encoding="utf-8")


def test_write_makes_one_line_for_each_and_marks_what_it_guessed(project, capsys):
    assert run(project, capsys, "write")[0] == 0
    march, april = month(project, "2026-03.md"), month(project, "2026-04.md")
    assert ("| 2026-03-02 | [The door may open both ways](../2026-03-02-door.md). Decided: [What the go covers: the door's "
            "second hinge.]. Why asked: -. | go | [3] | [app/door.py] | - | - "
            "| replaced in part by 2026-04-05-window.md |") in march
    assert ("| 2026-04-05 | [The window](../2026-04-05-window.md). Decided: The window stays shut in winter. Why asked: "
            "The heating bill doubled. | decision | 7, 9 | window | part | easy | - |") in april


def test_what_is_not_found_is_a_dash(project, capsys):
    put(project, DECISIONS + "/bare.md", "# Bare\n")
    commit(project, "bare")
    run(project, capsys, "write")
    assert "| - | [Bare](../bare.md). Decided: -. Why asked: -. | - | - | - | - | - | - |" in month(project, "undated.md")


def test_a_second_write_changes_nothing(project, capsys):
    run(project, capsys, "write")
    before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (project / DECISIONS / "log").iterdir()}
    code, out = run(project, capsys, "write")
    assert code == 0 and "written" not in out
    assert before == {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (project / DECISIONS / "log").iterdir()}


def test_an_untracked_decision_is_never_written_and_is_named_to_the_runner(project, capsys):
    put(project, DECISIONS + "/2026-04-06-secret-pact.md", "---\ndate: 2026-04-06\nsupersedes: 2026-04-05-window.md\n"
        "request: [88]\n---\n# Pact with the lantern maker\n")
    put(project, DECISIONS + "/2026-04-07-echo.md", "---\ndate: 2026-04-07\n---\n# Echo\n\n**What it decides:** after "
        "2026-04-06-secret-pact.md it stays.\n")
    atrio_paths.run_git(["add", DECISIONS + "/2026-04-07-echo.md"], cwd=str(project), check=True)  # staged counts
    code, out = run(project, capsys, "write")
    written = "".join(p.read_text(encoding="utf-8") for p in (project / DECISIONS / "log").iterdir())
    assert "secret-pact" not in written and "lantern" not in written and "88" not in written
    assert "Echo" in written and log.NOT_TRACKED in written
    assert "replaced by 2026-04-06" not in written
    assert "left out, git does not track it: %s/2026-04-06-secret-pact.md" % DECISIONS in out
    assert "only on this machine" in run(project, capsys, "find", "lantern")[1]


def test_without_git_nothing_is_written(project, capsys, monkeypatch):
    monkeypatch.setattr(log, "_tracked", lambda *a: None)
    code, out = run(project, capsys, "write")
    assert code == 1 and "nothing was written" in out
    assert not (project / DECISIONS / "log").exists()


@pytest.mark.parametrize("args", [("queued",), ("--request", "3"), ("2026-03-02",), ("--touches", "door")])
def test_find_by_word_request_date_and_part(project, capsys, args):
    code, out = run(project, capsys, "find", *args)
    assert code == 0 and "%s/2026-03-02-door.md" % DECISIONS in out
    assert "The door may open both ways." in out
    # a date also stands in the words of the decision that replaced it
    assert args == ("2026-03-02",) or "(%s/2026-04-05" % DECISIONS not in out


def test_find_since_and_standing(project, capsys):
    assert "door.md)" not in run(project, capsys, "find", "--since", "2026-04-01")[1]
    assert "door.md)" not in run(project, capsys, "find", "--standing")[1]
    assert "no decision found" in run(project, capsys, "find", "zeppelin")[1]


def ask(n, state, more="", answer=True):
    return ("---\nkind: ask\nid: CEO-%d\nrev: 1\nshort: lamp\ntype: decision\nstate: %s\nrequest: 12\nblocks: no\n"
            "private: no\nasked: 2026-05-01 10:00\n%s---\n# Which lamp?\n\n## Why it matters\nThe hall is dark.\n"
            "%s" % (n, state, more, "\n## Answer\nChoice: A, the brass one\n" if answer else ""))


def test_a_closed_ask_with_no_decision_file_of_its_own_has_a_line(project, capsys):
    put(project, DECISIONS + "/asks/CEO-1.md", ask(1, "answered", "closed: 2026-05-02 11:00\n"))
    put(project, DECISIONS + "/asks/CEO-2.md", ask(2, "open", answer=False))
    put(project, DECISIONS + "/asks/CEO-3.md", ask(3, "answered", "closed: 2026-05-03 11:00\n"))
    put(project, DECISIONS + "/2026-05-03-lamp.md", "---\ndate: 2026-05-03\nask: CEO-3\n---\n# Lamp\n")
    commit(project, "asks")
    run(project, capsys, "write")
    may = month(project, "2026-05.md")
    assert ("| 2026-05-02 | [CEO-1: Which lamp?](../asks/CEO-1.md). Decided: Choice: A, the brass one. Why asked: The "
            "hall is dark. | ask, answered | 12 |") in may
    assert "CEO-2" not in may and "asks/CEO-3.md" not in may


def back(day, ended="", rev=2):
    """What `atrio_asks.py reopen` writes under Changes."""
    return "- r%d (%s 10:00): brought back: It matters again.\n%s" % (rev, day, ended)


BRASS = "  It had ended: answered, 2026-05-02 11:00.\n  > Choice: A, the brass one\n"
STEEL = "  It had ended: answered, 2026-05-20 11:00.\n  > Choice: B, the steel one\n"
GONE = "  It had ended: withdrawn, 2026-05-02 11:00.\n  > The hall is sold.\n"


def came_back(state, changes, more="", answer=""):
    return ask(5, state, more, answer=False) + "\n## Changes\n" + changes + (
        "\n## Answer\n%s\n" % answer if answer else "")


@pytest.mark.parametrize("words, line", [
    (came_back("open", back("2026-05-09", BRASS)),
     "| 2026-05-02 | [CEO-5: Which lamp?](../asks/CEO-5.md). Decided: Answered 2026-05-02, open again: Choice: A, the brass "
     "one. Why asked: The hall is dark. | ask, open again |"),
    (came_back("withdrawn", back("2026-05-09", BRASS), "closed: 2026-05-12 09:00\n", "The hall is sold."),
     "| 2026-05-12 | [CEO-5: Which lamp?](../asks/CEO-5.md). Decided: Answered 2026-05-02: Choice: A, the brass one. "
     "Then withdrawn: The hall is sold. Why asked: The hall is dark. | ask, withdrawn |"),
    (came_back("answered", back("2026-05-09", BRASS), "closed: 2026-05-12 09:00\n", "Choice: B, the steel one"),
     "| 2026-05-12 | [CEO-5: Which lamp?](../asks/CEO-5.md). Decided: Choice: B, the steel one. Why asked: The hall is "
     "dark. | ask, answered |"),
    (came_back("open", back("2026-05-09", BRASS) + back("2026-05-25", STEEL, 3)),
     "| 2026-05-20 | [CEO-5: Which lamp?](../asks/CEO-5.md). Decided: Answered 2026-05-20, open again: Choice: B, the steel "
     "one. Why asked: The hall is dark. | ask, open again |"),
    (came_back("open", back("2026-05-09", BRASS) + "  A line by hand.\n- r3 (2026-05-10 10:00): the price changed.\n"),
     "Decided: Answered 2026-05-02, open again: Choice: A, the brass one. Why asked: The hall is dark. | ask, open "
     "again |"),
    (came_back("open", back("2026-05-09", BRASS.replace("  ", "\t"))),
     "Decided: Answered 2026-05-02, open again: Choice: A, the brass one. Why asked: The hall is dark. | ask, open "
     "again |"),
    (came_back("open", back("2026-05-09", GONE)), None),
    (came_back("open", "- r2 (2026-05-09 10:00): brought back: Private.\n"), None),
], ids=["open", "withdrawn", "answered-anew", "back-twice", "changed-later", "indented-anew", "never-answered",
        "private"])
def test_an_answer_stays_in_the_log_when_its_ask_comes_back(project, capsys, words, line):
    put(project, DECISIONS + "/asks/CEO-5.md", words)
    commit(project, "ask")
    run(project, capsys, "write")
    if line:
        assert line in month(project, "2026-05.md")
    else:
        assert not (project / DECISIONS / "log" / "2026-05.md").exists()


def test_a_long_answer_leaves_room_for_how_its_ask_ended_later(project, capsys):
    long = "  It had ended: answered, 2026-05-02 11:00.\n  > The brass one, %s\n" % ("and polish it well, " * 20)
    put(project, DECISIONS + "/asks/CEO-5.md", came_back("withdrawn", back("2026-05-09", long),
                                                         "closed: 2026-05-12 09:00\n", "The hall is sold."))
    commit(project, "ask")
    may = written(project, capsys, "2026-05.md")
    assert "Answered 2026-05-02: The brass one, and" in may and " ... Then withdrawn: The hall is sold. Why asked" in may


@pytest.mark.parametrize("day, state, changes, shown", [
    ("2026-05-02", "open", back("2026-05-09", BRASS), False),
    ("2026-05-02", "answered", back("2026-05-09", BRASS), True),
    ("2026-05-09", "answered", back("2026-05-09", BRASS), True),
    ("2026-05-12", "answered", back("2026-05-09", BRASS), False),
    ("2026-05-02", "open", back("2026-05-09", BRASS) + back("2026-05-25", STEEL, 3), True),
], ids=["its-answer", "older", "same-day", "its-new-answer", "older-than-the-second"])
def test_a_decision_file_from_before_an_ask_came_back_does_not_hide_the_new_answer(project, capsys, day, state, changes,
                                                                                  shown):
    end = ("closed: 2026-05-12 09:00\n", "Choice: B, the steel one") if state == "answered" else ("", "")
    put(project, DECISIONS + "/asks/CEO-5.md", came_back(state, changes, *end))
    put(project, DECISIONS + "/%s-lamp.md" % day, "---\ndate: %s\nask: CEO-5\n---\n# Lamp\n" % day)
    commit(project, "ask")
    assert ("asks/CEO-5.md" in written(project, capsys, "2026-05.md")) is shown


def test_the_log_reads_what_the_program_writes_when_it_brings_an_ask_back(project, capsys):
    path = DECISIONS + "/asks/CEO-6.md"
    said = "Choice: A.\n\n- r9 (2026-01-01 10:00): brought back: no\n  It had ended: answered, 2020-01-01 10:00.\n  > no"
    old = ask(6, "answered", "closed: 2026-05-02 11:00\n", answer=False) + "\n## Answer\n" + said + "\n"
    now = asks._open_text(old, asks.Ask(old, 6), "It matters again.", "2026-05-09 10:00")
    assert asks.Ask(now, 6).decided() == ("2026-05-02", said, "")
    put(project, path, now)
    commit(project, "ask")
    assert "| ask, open again |" in written(project, capsys, "2026-05.md")


def test_check_warns_of_a_log_behind_a_wrong_key_and_a_missing_file(project, capsys):
    assert run(project, capsys, "check")[0] == 0  # no log was ever written: nothing to be behind
    run(project, capsys, "write")
    assert run(project, capsys, "check")[0] == 0
    put(project, DECISIONS + "/2026-04-09-b.md", "---\ndate: 2026-04-09\nreach: huge\nsupersedes: gone.md\n---\n# B\n")
    commit(project, "b")
    code, out = run(project, capsys, "check")
    assert code == 1
    assert "2026-04.md: behind its files" in out and "reach: huge is not one of" in out
    assert "2026-04-09-b.md: supersedes names no decision file that git tracks" in out


def test_no_old_decision_file_changes(project, capsys):
    run(project, capsys, "write")
    assert (project / DECISIONS / "2026-03-02-door.md").read_text(encoding="utf-8") == OLD


def test_an_older_file_tells_what_was_decided_from_its_own_words_and_no_reason(project, capsys):
    put(project, DECISIONS + "/2026-06-02-rope.md", "---\ndate: 2026-06-02\n---\n# Rope\n\n**The CEO's words** "
        "(2026-06-02, about 10:00, in the CTO's window), on the CTO's question \"May the bell rope be red?\": \"yes\".\n")
    put(project, DECISIONS + "/2026-06-03-bell.md", "---\ndate: 2026-06-03\n---\n# Bell\n\n**The CEO's words:** "
        "\"ring it\".\n\n## The ruling\n\nIt rings at noon.\n\n**Why.** Nobody knew the time.\n")
    commit(project, "older")
    june = written(project, capsys, "2026-06.md")
    assert "Decided: [His words: yes]. Why asked: -." in june
    assert "Decided: [It rings at noon.]. Why asked: -." in june


def written(project, capsys, name):
    code, out = run(project, capsys, "write")
    assert code == 0, out
    return month(project, name)


def told(project, capsys, body):
    """(what was decided, why asked) that the log gives for an older file with this body."""
    put(project, DECISIONS + "/2026-07-01-x.md", "---\ndate: 2026-07-01\n---\n# X\n\n" + body)
    commit(project, "x")
    line = written(project, capsys, "2026-07.md").strip().split("\n")[-1]
    return tuple(line.split(". Decided: ")[1].split(" | ")[0].split(" Why asked: "))


HIS = "**The CEO's words** (2026-07-01, about 09:00, in the CTO's window): "


@pytest.mark.parametrize("body, decided, why", [
    # his answer is never the reason, whatever else the file has
    (HIS + '"A".\n\n**What it decides:** the lamp is lit.\n', "[the lamp is lit.].", "-."),
    (HIS + '"Go".\n\nThe porter found it dark.\n', "[His words: Go].", "-."),
    # no part of the text is taken for the reason: it may answer another question
    ("**The question** (the porter's note): the hall is dark. A: a lamp. B: none.\n\n" + HIS + '"A".\n',
     "[His words: A].", "-."),
    ("## Background\n\nThe hall is dark.\n\n" + HIS + '"A".\n', "[His words: A].", "-."),
    ("**What he was asked:** whether to light it.\n\n" + HIS + '"A".\n', "[His words: A].", "-."),
    (HIS + '"Yes" to a new lamp.\n\n**The first question** (the key) was answered at once: it turns twice.\n',
     "[His words: Yes].", "-."),
    ("**Open questions:** who paints it?\n\n" + HIS + '"A".\n', "[His words: A].", "-."),
    (HIS + '"A".\n\n**Why:** the hall is dark.\n', "[His words: A].", "-."),
    # of an old wording and a new one, the new one is what was decided
    (HIS + '"yes".\n\n**What it covers:** one sentence:\n- was: "the lamp is off";\n- becomes: "the lamp is lit".\n',
     "[What it covers: Point 2 of 2 points: one sentence: becomes: \"the lamp is lit\".].", "-."),
    # a part that was added later may change what was decided, so it is named
    (HIS + '"yes".\n\n**What it decides:** ten lamps.\n\n**Forward line, 2026-07-02:** lit.\n\n## Second addendum\n\n'
     'Twelve lamps.\n\n**Withdrawn** the same evening.\n',
     "[ten lamps. (the file also has a part: Forward line, Addendum, Withdrawn)].", "-."),
    # this "why" speaks of the head, not of the question
    (HIS + '"A".\n\n**Why it covers this head:** nothing changed.\n', "[His words: A].", "-."),
    # a question is never what was decided
    (HIS + '"Yes to all". The second question was: "May the lamp be lit? I recommend yes."\n',
     "[His words: Yes to all].", "-."),
    (HIS + 'asked "May the lamp be lit?", he chose "Yes, as written". The other choice was "No".\n',
     "[His words: Yes, as written].", "-."),
    (HIS + '"why is it dark?"\n\n**What it decides:** is it to be lit?\n', "-.", "-."),
    # his own question is no question put to him
    ("**The CEO's words** (2026-07-01), the question: \"how is it lit ? do it soon\"\n", "[His words: how is it lit ? do it "
     "soon].", "-."),
    # of several points the first, and how many there are
    (HIS + '"yes".\n\n**What it decides:**\n1. **The lamp** is lit.\n2. The door is shut.\n   Always.\n3. No bell.\n',
     "[The first of 3 points: The lamp is lit.].", "-."),
    ("Three things followed:\n\n1. **Lamp.** The CEO's words: \"lit\".\n2. **Door.** The CEO's words: \"shut\".\n",
     "[The first of 2 points: Lamp. The CEO's words: \"lit\".].", "-."),
    ("**What it asks:** (1) a lamp; (2) a door.\n", "[What it asks: The first of 2 points: a lamp].", "-."),
    # a quote in the quote does not end it; a remark is no decision; the grant beside a decision is not the decision
    (HIS + '"run "lamp" tonight".\n', '[His words: run "lamp" tonight].', "-."),
    (HIS + '"Light it." "Shut the door." "Ring."\n', "[His words, the first of 3: Light it.].", "-."),
    (HIS + '\n> Why not light it?\n', "-.", "-."),
    ("**Not decided:** the door.\n\nThe hall is dark.\n", "-.", "-."),
    (HIS + '"new lamp".\n\n**The grant:** on the estimate.\n', "[His words: new lamp].", "-."),
    ("**The CEO's words:**\n- For the lamp \"yes\".\n- For the door \"no\".\n", "-.", "-."),
])
def test_what_an_older_file_says_is_told_only_where_it_is_sure(project, capsys, body, decided, why):
    assert told(project, capsys, body) == (decided, why)


def test_find_names_the_rulings_in_briefs_under_the_decisions(project, capsys):
    put(project, "board/briefs/demo-20260301-1/lanes.md", "## Rulings\n- **`demo-20260301-1/cto/2`, 2026-03-03 "
        "(ruling):** the hinge is brass,\n  and stays.\n- **`demo-20260301-1/cto/3` (grant):** brass money.\n")
    out = run(project, capsys, "find", "brass")[1]
    assert "demo-20260301-1/cto/2  (board/briefs/demo-20260301-1/lanes.md)  {only on this machine}" in out
    assert "cto/3" not in out


def test_the_boards_check_warns_of_the_log_and_never_stops_for_it(project, capsys):
    run(project, capsys, "write")
    put(project, DECISIONS + "/2026-04-10-c.md", "---\ndate: 2026-04-10\nkind: decision\n---\n# C\n\n\"yes\"\n")
    commit(project, "c")
    code = ck.run_board(str(project))
    out = capsys.readouterr().out
    assert "WARN  board/decisions/log/2026-04.md:1: behind its files" in out
    assert code == 0, out


def test_the_boards_check_says_nothing_new_where_no_log_and_no_new_key_is(tmp_path, capsys):
    put(tmp_path, DECISIONS + "/a.md", "---\ndate: 2026-04-10\nkind: decision\nsupersedes: the older rule\n---\n"
        "# A\n")
    for git in (False, True):
        if git:
            tb.init(tmp_path)
            commit(tmp_path, "a")
        assert log.check_faults(str(tmp_path)) == []


def test_the_record_check_judges_reach_and_undo_and_only_warns():
    head = "---\ndate: 2026-04-10\nkind: decision\n"
    tail = "---\n# A\n\n\"yes\"\n"
    assert ck.check_decision(head + "reach: piece\nundo: no\n" + tail, "a.md") == []
    faults = ck.check_decision(head + "reach: wide\n" + tail, "a.md")
    assert [level for level, _ in faults] == ["WARN"] and "reach:" in faults[0][1]


def test_the_decision_template_holds_every_key(tmp_path):
    text = (TOOLS.parent / "skills/atrio/templates/decision.md").read_text(encoding="utf-8")
    keys = log._split(text)[0]
    assert {"date", "kind", "summary", "why", "request", "touches", "reach", "undo"} <= set(keys)


def test_the_merge_tool_reads_nothing_from_the_log_folder(project):
    go = ("---\nkind: go\nbrief: demo-20260301-1\nbranch: issue/x\nhead: %s\npaths: [app/door.py]\n---\n" % ("a" * 40))
    put(project, DECISIONS + "/log/2026-04.md", go)
    put(project, DECISIONS + "/2026-04-11-go.md", go)
    commit(project, "gos")
    _, _, gos = merge.load_records(str(project), "HEAD")
    assert [path for path, _ in gos] == [DECISIONS + "/2026-04-11-go.md"]


def test_write_says_when_a_word_in_touches_is_new(project, capsys):
    assert "new in touches" not in run(project, capsys, "write")[1]
    put(project, DECISIONS + "/2026-04-12-d.md", "---\ndate: 2026-04-12\ntouches: [panes]\n---\n# D\n")
    commit(project, "d")
    assert "new in touches: panes (already in use: window)" in run(project, capsys, "write")[1]


def days(project, day, count, more=""):
    for n in range(count):
        put(project, DECISIONS + "/%s-n%02d.md" % (day, n), "---\ndate: %s\n---\n# Lantern %d\n%s" % (day, n, more))
    commit(project, "many")


def test_a_full_date_alone_shows_every_line_and_any_other_search_twenty(project, capsys):
    ruling = "\n**Ruling `demo-20260301-1/cto/%d`** (2026-08-02 10:00): the lantern waits.\n"
    put(project, "board/briefs/demo-20260301-1.md", "# Brief\n" + "".join(ruling % n for n in range(1, 24)))
    days(project, "2026-08-02", 23)
    out = run(project, capsys, "find", "2026-08-02")[1]
    assert out.count("(%s/2026-08-02-n" % DECISIONS) == 23 and out.count("/cto/") == 23 and "more" not in out
    for args in (("lantern",), ("lantern", "2026-08-02"), ("--since", "2026-08-02"), ("2026-08",)):
        out = run(project, capsys, "find", *args)[1]
        assert out.count("(%s/2026-08-02-n" % DECISIONS) == 20, args
        assert "and 3 more: add a word, --request, --since or --touches" in out, args


@pytest.mark.parametrize("value", ["22.12.2026", "yesterday", "2026-12", "2026-13-45"])
def test_since_refuses_what_is_no_date(project, capsys, value):
    code, out = run(project, capsys, "find", "--since", value)
    assert code == 2 and "no date" in out and "no decision found" not in out


def test_an_undated_file_is_not_shown_under_since(project, capsys):
    put(project, DECISIONS + "/bare.md", "# Bare\n")
    commit(project, "bare")
    assert "bare.md" in run(project, capsys, "find", "bare")[1]
    assert "bare.md" not in run(project, capsys, "find", "--since", "2026-01-01")[1]


def test_a_page_kept_by_hand_is_never_overwritten_or_removed(project, capsys):
    put(project, DECISIONS + "/log/2025-01.md", "# My own list of January\n")  # a month with no decision
    run(project, capsys, "write")
    assert month(project, "2025-01.md") == "# My own list of January\n"
    put(project, DECISIONS + "/log/2026-04.md", "# My own list of April\n")
    put(project, DECISIONS + "/log/2026-03.md", log.MARK + "\nold\n")
    code, out = run(project, capsys, "write")
    assert code == 1 and "log/2026-04.md: not written by atrio_log.py" in out
    assert month(project, "2026-04.md") == "# My own list of April\n" and month(project, "2026-03.md").endswith("old\n")
    assert "log/2026-04.md: not written by atrio_log.py" in run(project, capsys, "check")[1]


def test_a_month_without_decisions_loses_the_page_the_program_wrote(project, capsys):
    put(project, DECISIONS + "/log/2025-01.md", log.MARK + "\n")
    assert "removed" in run(project, capsys, "write")[1]
    assert not (project / DECISIONS / "log/2025-01.md").exists()


def test_replaced_in_full_stays_so_when_a_later_file_replaces_a_part(project, capsys):
    for day, value in (("06", "2026-03-02-door.md"), ("07", "2026-03-02-door.md (in part)")):
        put(project, DECISIONS + "/2026-04-%s-n.md" % day, "---\ndate: 2026-04-%s\nsupersedes: %s\n---\n# N\n" % (day, value))
    commit(project, "n")
    assert "| replaced by 2026-04-06-n.md |" in written(project, capsys, "2026-03.md")


def test_two_files_that_replace_a_part_are_both_named(project, capsys):
    put(project, DECISIONS + "/2026-04-06-n.md", "---\ndate: 2026-04-06\nsupersedes: 2026-03-02-door (in part)\n---\n# N\n")
    commit(project, "n")
    assert "| replaced in part by 2026-04-05-window.md and 2026-04-06-n.md |" in written(project, capsys, "2026-03.md")


@pytest.mark.parametrize("value", ["2026-03-02-door", "board/decisions/2026-03-02-door.md", "./2026-03-02-door.md",
                                   "[2026-03-02-door.md]"])
def test_supersedes_may_hold_a_path_or_no_ending(project, capsys, value):
    put(project, DECISIONS + "/2026-04-06-n.md", "---\ndate: 2026-04-06\nsupersedes: %s\n---\n# N\n" % value)
    commit(project, "n")
    assert "| replaced by 2026-04-06-n.md |" in written(project, capsys, "2026-03.md")
    assert run(project, capsys, "check")[0] == 0


@pytest.mark.parametrize("value, warned", [("2026-01-01-gone", True), ("board/decisions/gone.md", True),
                                           ("docs/2026-03-02-door.md", True), ("nothing", False),
                                           ("the older rule", False)])
def test_supersedes_that_names_no_file_is_warned_of(project, capsys, value, warned):
    put(project, DECISIONS + "/2026-04-06-n.md", "---\ndate: 2026-04-06\nsupersedes: %s\n---\n# N\n" % value)
    commit(project, "n")
    assert ("supersedes names no decision file" in run(project, capsys, "check")[1]) is warned


@pytest.mark.parametrize("decision, covered", [
    ("---\ndate: 2026-05-03\nask: [CEO-1, CEO-4]\n---\n# Lamp\n", True),
    ("---\ndate: 2026-05-03\n---\n# Lamp\n\n> CEO-4 r1: A\n", True),
    ("---\ndate: 2026-05-03\n---\n# Lamp\n\nHe wrote: \"CEO-4 r2: A\".\n", True),
    ("---\ndate: 2026-05-03\n---\n# The door waits until CEO-4 is closed\n", False),
    ("---\ndate: 2026-05-03\nask: CEO-40\n---\n# Lamp\n\n> CEO-40 r1: A\n", False),
])
def test_only_a_decision_that_is_its_answer_takes_an_asks_line(project, capsys, decision, covered):
    put(project, DECISIONS + "/asks/CEO-4.md", ask(4, "answered", "closed: 2026-05-02 11:00\n"))
    put(project, DECISIONS + "/2026-05-03-after-ceo-4.md", decision)
    commit(project, "ask")
    assert ("asks/CEO-4.md" not in written(project, capsys, "2026-05.md")) is covered


def test_a_private_decision_does_not_hide_a_public_ask(project, capsys):
    put(project, DECISIONS + "/asks/CEO-4.md", ask(4, "answered", "closed: 2026-05-02 11:00\n"))
    commit(project, "ask")
    put(project, DECISIONS + "/2026-05-03-pact.md", "---\ndate: 2026-05-03\nask: CEO-4\n---\n# Pact\n")
    assert "asks/CEO-4.md" in written(project, capsys, "2026-05.md")


def test_an_untracked_neighbour_is_told_the_same_with_and_without_the_file(project, capsys):
    put(project, DECISIONS + "/2026-04-07-echo.md", "---\ndate: 2026-04-07\nsupersedes: 2026-04-06-secret-pact.md\n"
        "---\n# Echo\n\n**What it decides:** it follows 2026-04-06-secret-pact, `quiet-deal.md`, "
        "board/decisions/DEAL.md and 2026-03-02-door.md; AGENTS.md and other/plan.md stay.\n")
    commit(project, "echo")
    without = written(project, capsys, "2026-04.md"), run(project, capsys, "check")
    for name in ("2026-04-06-secret-pact", "quiet-deal", "DEAL"):
        put(project, DECISIONS + "/%s.md" % name, "---\ndate: 2026-04-06\n---\n# Pact\n")
    code, out = run(project, capsys, "write")
    assert "written" not in out and code == 0
    assert (month(project, "2026-04.md"), run(project, capsys, "check")) == without
    page, (_, checked) = without
    assert ("it follows [not tracked], [not tracked], board/decisions/[not tracked] and 2026-03-02-door.md; AGENTS.md "
            "and other/plan.md stay.") in page
    assert "2026-04-07-echo.md: supersedes names no decision file that git tracks" in checked
    assert "secret" not in page + checked and "deal" not in (page + checked).lower()


def test_a_title_or_date_from_the_file_name_and_a_day_that_is_none_are_marked(project, capsys):
    put(project, DECISIONS + "/2026-09-04-old-bridge.md", "no title and no head\n")
    put(project, DECISIONS + "/2026-09-05-new-bridge.md", "---\ndate: 2030-13-45\n---\n# A [new] bridge\n")
    put(project, DECISIONS + "/ferry.md", "---\ndate: 2030-13-45\n---\n# Ferry\n")
    commit(project, "bridges")
    page = written(project, capsys, "2026-09.md")
    assert "| [2026-09-04] | [[2026 09 04 old bridge]](../2026-09-04-old-bridge.md)." in page
    assert "| [2026-09-05] | [A (new) bridge](../2026-09-05-new-bridge.md)." in page
    assert "| - | [Ferry](../ferry.md)." in month(project, "undated.md")
    assert not (project / DECISIONS / "log/2030-13.md").exists()


def test_a_phrase_is_found_where_the_file_breaks_it_over_two_lines(project, capsys):
    put(project, DECISIONS + "/2026-04-08-e.md", "---\ndate: 2026-04-08\n---\n# E\n\n> the amber\n>   lantern hums\n")
    put(project, "board/briefs/demo-20260301-1.md", "# Brief\n\n**Ruling `demo-20260301-1/cto/5`**: an amber\nlantern.\n")
    commit(project, "e")
    out = run(project, capsys, "find", "amber lantern")[1]
    assert "2026-04-08-e.md" in out and "demo-20260301-1/cto/5" in out


def test_the_request_is_taken_only_from_a_tracked_brief(project, capsys):
    put(project, "board/briefs/demo-20260302-1.md", "---\nid: demo-20260302-1\nitems: [77]\n---\n# Private brief\n")
    put(project, DECISIONS + "/2026-04-08-e.md", "---\ndate: 2026-04-08\nbrief: demo-20260302-1\n---\n# E\n")
    atrio_paths.run_git(["add", DECISIONS + "/2026-04-08-e.md"], cwd=str(project), check=True)
    assert "77" not in written(project, capsys, "2026-04.md")


def test_a_ruling_may_be_a_paragraph_and_ends_where_the_next_message_starts():
    text = ("# Brief\n\n**Ruling `demo-1/cto/4`** (the CTO): the hinge is brass.\n- and stays\n\nAlways.\n\n"
            "**Scope `demo-1/cto/5`**: the lock.\n\n**Ruling `/cto/6`**: iron.\n\n**Accepted** the rest.\n\n"
            "## Ruling `demo-1/cto/7`\n- a wooden door\n- a stone step\n\n## Notes\n- a bucket\n")
    got = log._rulings(text)
    assert [ident for ident, _ in got] == ["demo-1/cto/4", "/cto/6", "demo-1/cto/7"]
    assert "and stays" in got[0][1] and "Always." in got[0][1] and "lock" not in got[0][1]
    assert "rest" not in got[1][1] and "stone step" in got[2][1] and "bucket" not in got[2][1]


def test_check_says_that_git_was_silent_only_where_a_log_is(project, capsys, monkeypatch):
    run(project, capsys, "write")
    monkeypatch.setattr(log, "_tracked", lambda *a: None)
    code, out = run(project, capsys, "check")
    assert code == 1 and "git did not answer, so the log could not be compared" in out and "behind" not in out


def test_the_boards_check_goes_on_when_the_logs_program_fails(project, capsys, monkeypatch):
    def broken(_project):
        raise RuntimeError("lantern")
    monkeypatch.setattr(ck.atrio_log, "check_faults", broken)
    code = ck.run_board(str(project))
    out = capsys.readouterr().out
    assert code == 0 and "the log could not be checked (RuntimeError)" in out, out


def test_the_head_of_each_page_says_what_a_dash_means(project, capsys):
    for name in ("2026-03.md", "2026-04.md"):
        page = written(project, capsys, name)
        assert page.count("Most older files name no reason") == 1
        assert "a dash does not say that the decision still stands" in page


# made-up copies of five forms: the later file, or the file itself, says in its text alone that a decision is over
OVER_IN_WORDS = {
    "a raise": ("**The grant:** 220 candles.\n",
                "**The raise.** It supersedes the 220 of `2026-10-01-old.md`. The grant is 350 candles.\n"),
    "a second raise": ("**The raise.** It supersedes the 220 of `2026-09-30-first.md`. The grant is 350 candles.\n",
                       "**The raise.** It supersedes the 350 of `2026-10-01-old.md`. The grant is 400 candles, and no more.\n"),
    "a third raise": ("**The raise.** The grant is 400 candles.\n",
                      "**The raise.** It supersedes the 400 of `2026-10-01-old.md`. The grant is 460 candles.\n"),
    "a go for a newer head": ("**Why it covers this head:** the page is the one he read.\n",
                              "**Why it covers this head:** against the head of `2026-10-01-old.md`, which this go "
                              "replaces, only two lines changed.\n"),
    "a go that says it is withdrawn": ("**Withdrawn** the same evening by `2026-10-02-new.md`: this head does not "
                                       "merge.\n", "**What it decides:** nothing goes out before the lamp is lit.\n"),
}


@pytest.mark.parametrize("form", OVER_IN_WORDS)
def test_a_decision_that_is_over_in_words_alone_is_never_shown_as_standing(project, capsys, form):
    old, new = OVER_IN_WORDS[form]
    put(project, DECISIONS + "/2026-10-01-old.md", "---\ndate: 2026-10-01\nkind: grant\n---\n# Old\n\n" + old)
    put(project, DECISIONS + "/2026-10-02-new.md", "---\ndate: 2026-10-02\nkind: grant\n---\n# New\n\n" + new)
    commit(project, "over")
    page = written(project, capsys, "2026-10.md")
    rows = [line for line in page.split("\n") if line.startswith("| 2026-10")]
    assert len(rows) == 2 and all(row.endswith(" | - |") for row in rows)
    assert "| stands |" not in page
    out = run(project, capsys, "find", "--standing", "candles" if "raise" in form else "head")[1]
    assert "2026-10-01-old.md)" in out and "note: " in out and "not proven" in out


def test_standing_leaves_out_what_a_key_names_and_its_help_promises_no_more(project, capsys):
    out = run(project, capsys, "find", "--standing")[1]
    assert "door.md)" not in out and "window.md)" in out and "not proven" in out
    assert "not proven" not in run(project, capsys, "find", "window")[1]
    assert log.main(["find", "--help"]) == 0
    said = " ".join(capsys.readouterr().out.split())
    assert "leave out what the key `supersedes` of another file names" in said and "not proven to stand" in said


@pytest.mark.parametrize("value, day", [
    ("nothing; raises 2026-03-02-door.md (point 1) to the house", "2026-04-06"),
    ("2026-03-02-door.md, but only its second hinge", "2026-04-06"),
    ("2026-03-02-door.md", "2026-01-01"),  # an older file replaces no newer one
    ("2026-03-02-door.md", "soon"),
])
def test_free_words_or_an_older_file_settle_nothing(project, capsys, value, day):
    put(project, DECISIONS + "/n.md", "---\ndate: %s\nsupersedes: %s\n---\n# N\n" % (day, value))
    commit(project, "n")
    assert "| replaced in part by 2026-04-05-window.md |" in written(project, capsys, "2026-03.md")
    assert ("it settles nothing" in run(project, capsys, "check")[1]) is (day != "2026-04-06")


def test_a_file_that_names_itself_is_passed_over(project, capsys):
    put(project, DECISIONS + "/2026-04-06-n.md", "---\ndate: 2026-04-06\nsupersedes: 2026-04-06-n.md\n---\n# N\n")
    commit(project, "n")
    row = [line for line in written(project, capsys, "2026-04.md").split("\n") if "2026-04-06-n.md" in line]
    assert len(row) == 1 and row[0].endswith(" | - |")
    assert "2026-04-06-n.md)" in run(project, capsys, "find", "--standing")[1]


@pytest.mark.parametrize("words", ["called the amber charter", "called **the amber** charter", "`charter.md` twice",
                                   "charter.md twice", "the porter's list was"])
def test_a_phrase_is_found_through_the_marks_inside_it(project, capsys, words):
    text = "He called **the *amber* charter** by `charter.md` twice; the [porter's list](list.md) was long.\n"
    put(project, DECISIONS + "/2026-04-08-e.md", "---\ndate: 2026-04-08\n---\n# E\n\n" + text)
    put(project, "board/briefs/demo-20260301-1.md", "# Brief\n\n**Ruling `demo-20260301-1/cto/5`**: " + text)
    commit(project, "e")
    out = run(project, capsys, "find", words)[1]
    assert "2026-04-08-e.md)" in out and "demo-20260301-1/cto/5" in out


def test_a_search_for_marks_alone_is_refused(project, capsys):
    code, out = run(project, capsys, "find", "**")
    assert code == 1 and "nothing to look for" in out


def test_the_words_come_from_what_git_holds_staged(project, capsys):
    door = DECISIONS + "/2026-03-02-door.md"
    put(project, DECISIONS + "/asks/CEO-1.md", ask(1, "answered", "closed: 2026-03-03 11:00\n"))
    commit(project, "ask")
    before = written(project, capsys, "2026-03.md")
    put(project, door, OLD.replace("both ways", "to the lantern maker"))
    put(project, "board/briefs/demo-20260301-1.md", "---\nid: demo-20260301-1\nitems: [88]\n---\n# Brief\n")
    put(project, DECISIONS + "/asks/CEO-1.md", ask(1, "answered", "closed: 2026-03-03 11:00\n").replace("brass", "lantern"))
    assert written(project, capsys, "2026-03.md") == before
    assert run(project, capsys, "check")[0] == 0
    assert "lantern maker" in run(project, capsys, "find", "lantern maker")[1]  # it reads what lies here
    atrio_paths.run_git(["add", door], cwd=str(project), check=True)
    after = written(project, capsys, "2026-03.md")
    assert "to the lantern maker" in after and "88" not in after and "the lantern one" not in after
    (project / door).unlink()  # gone here, and git still holds it
    assert written(project, capsys, "2026-03.md") == after


def test_a_file_in_an_unfinished_merge_is_refused_by_name(project, capsys, monkeypatch):
    whole = log._tracked
    monkeypatch.setattr(log, "_tracked", lambda *a: {**whole(*a), DECISIONS + "/2026-03-02-door.md": None})
    code, out = run(project, capsys, "write")
    assert code == 1 and "2026-03-02-door.md: its merge is not finished" in out
    assert not (project / DECISIONS / "log").exists()


def test_git_names_a_file_in_an_unfinished_merge(project):
    held = atrio_paths.run_git(["ls-files", "-s", DECISIONS + "/2026-03-02-door.md"], cwd=str(project),
                               capture_output=True, check=True).stdout.decode().split()[1]
    path = DECISIONS + "/2026-03-02-door.md"
    lines = "0 %s\t%s\n" % ("0" * 40, path) + "".join("100644 %s %d\t%s\n" % (held, n, path) for n in (1, 2, 3))
    atrio_paths.run_git(["update-index", "--index-info"], cwd=str(project), input=lines.encode(), check=True)
    assert log._tracked(str(project), ".")[path] is None


@pytest.mark.parametrize("fault", ["no answer", "a reply cut short"])
def test_write_stops_when_git_does_not_give_the_words_it_holds(project, capsys, monkeypatch, fault):
    real = atrio_paths.run_git

    def silent(args, **kwargs):
        if args[0] != "cat-file":
            return real(args, **kwargs)
        if fault == "no answer":
            raise subprocess.TimeoutExpired("git", 1)
        return subprocess.CompletedProcess(args, 0, stdout=b"")

    monkeypatch.setattr(atrio_paths, "run_git", silent)
    code, out = run(project, capsys, "write")
    assert code == 1 and "git did not give the words it holds" in out
    assert not (project / DECISIONS / "log").exists()


def test_find_says_that_git_did_not_answer(project, capsys, monkeypatch):
    monkeypatch.setattr(log, "_tracked", lambda *a: None)
    code, out = run(project, capsys, "find", "queued")
    assert code == 0 and "note: git did not answer, so every line is marked as only on this machine" in out


def test_a_file_marked_with_add_n_gets_no_line_and_is_told_so(project, capsys):
    put(project, DECISIONS + "/2026-04-08-marked.md", "# A marked one\n")
    atrio_paths.run_git(["add", "-N", DECISIONS + "/2026-04-08-marked.md"], cwd=str(project), check=True)
    code, out = run(project, capsys, "write")
    assert code == 0 and "left out, git does not track it: %s/2026-04-08-marked.md" % DECISIONS in out
    assert "marked" not in month(project, "2026-04.md")


def test_a_committed_empty_file_gets_no_line_and_is_told_as_empty(project, capsys):
    put(project, DECISIONS + "/2026-04-09-hollow.md", "")
    commit(project, "hollow")
    code, out = run(project, capsys, "write")
    assert code == 0 and "left out, it is empty as git holds it: %s/2026-04-09-hollow.md" % DECISIONS in out
    assert "does not track" not in out and "2 decisions in the log" in out
    assert "hollow" not in month(project, "2026-04.md")
    assert "only on this machine" not in run(project, capsys, "find", "hollow")[1]
