"""Tests for tools/atrio_log.py, the log of all decisions. Each test builds a throwaway project; every decision in it
is invented."""
import json
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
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
    assert ("| 2026-03-02 | [The door may open both ways](../2026-03-02-door.md). Decided: [the door's second hinge.]. "
            "Why asked: [The porter asked because people queued at the one side.]. | go | [3] | [app/door.py] | - | - "
            "| replaced in part by 2026-04-05-window.md |") in march
    assert ("| 2026-04-05 | [The window](../2026-04-05-window.md). Decided: The window stays shut in winter. Why asked: "
            "The heating bill doubled. | decision | 7, 9 | window | part | easy | stands |") in april


def test_what_is_not_found_is_a_dash(project, capsys):
    put(project, DECISIONS + "/bare.md", "# Bare\n")
    commit(project, "bare")
    run(project, capsys, "write")
    assert "| - | [Bare](../bare.md). Decided: -. Why asked: -. | - | - | - | - | - | stands |" in month(project,
                                                                                                   "undated.md")


def test_a_second_write_changes_nothing(project, capsys):
    run(project, capsys, "write")
    before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (project / DECISIONS / "log").iterdir()}
    code, out = run(project, capsys, "write")
    assert code == 0 and "written" not in out
    assert before == {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (project / DECISIONS / "log").iterdir()}


def test_an_untracked_decision_is_never_written_and_is_named_to_the_runner(project, capsys):
    put(project, DECISIONS + "/2026-04-06-secret-pact.md", "---\ndate: 2026-04-06\nsupersedes: 2026-04-05-window.md\n"
        "request: [88]\n---\n# Pact with the lantern maker\n")
    put(project, DECISIONS + "/2026-04-07-echo.md", "---\ndate: 2026-04-07\n---\n# Echo\n\nAsked after "
        "2026-04-06-secret-pact.md was made.\n")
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
    put(project, DECISIONS + "/2026-05-03-yes-ceo-3-lamp.md", "---\ndate: 2026-05-03\n---\n# Lamp\n")
    commit(project, "asks")
    run(project, capsys, "write")
    may = month(project, "2026-05.md")
    assert ("| 2026-05-02 | [CEO-1: Which lamp?](../asks/CEO-1.md). Decided: Choice: A, the brass one. Why asked: The "
            "hall is dark. | ask, answered | 12 |") in may
    assert "CEO-2" not in may and "asks/CEO-3.md" not in may


def test_check_warns_of_a_log_behind_a_wrong_key_and_a_missing_file(project, capsys):
    assert run(project, capsys, "check")[0] == 0  # no log was ever written: nothing to be behind
    run(project, capsys, "write")
    assert run(project, capsys, "check")[0] == 0
    put(project, DECISIONS + "/2026-04-09-b.md", "---\ndate: 2026-04-09\nreach: huge\nsupersedes: gone.md\n---\n# B\n")
    commit(project, "b")
    code, out = run(project, capsys, "check")
    assert code == 1
    assert "2026-04.md: behind its files" in out and "reach: huge is not one of" in out
    assert "supersedes names no decision file: gone.md" in out


def test_no_old_decision_file_changes(project, capsys):
    run(project, capsys, "write")
    assert (project / DECISIONS / "2026-03-02-door.md").read_text(encoding="utf-8") == OLD


def test_an_older_file_tells_what_was_decided_and_why_from_its_own_words(project, capsys):
    put(project, DECISIONS + "/2026-06-02-rope.md", "---\ndate: 2026-06-02\n---\n# Rope\n\n**The CEO's words** "
        "(2026-06-02, about 10:00, in the CTO's window), on the CTO's question about the bell rope: \"yes, red\".\n")
    put(project, DECISIONS + "/2026-06-03-bell.md", "---\ndate: 2026-06-03\n---\n# Bell\n\n**The CEO's words:** "
        "\"ring it\".\n\n## The ruling\n\nIt rings at noon.\n\n**Why.** Nobody knew the time.\n")
    tb.init(project)
    commit(project, "older")
    run(project, capsys, "write")
    june = month(project, "2026-06.md")
    assert 'Decided: ["yes, red".]. Why asked: [on the CTO\'s question about the bell rope].' in june
    assert "Decided: [It rings at noon.]. Why asked: [Nobody knew the time.]." in june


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
