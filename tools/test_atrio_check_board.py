"""Tests for the board's records in tools/atrio_check.py (brief atrio-20261216-2, Lane Records; backlog item 111).

`--board` reports a stale record with its file, its line and its owner; `--record` fails a lane file with a lane that
has no state line and a new brief with no `items:` line. Each test builds a small board in a temp folder; the
same-day tests use a temp git repository and fixed commit times.
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_check as ck  # noqa: E402
import test_atrio_check as tc  # noqa: E402  (its record builders)

NEW = "2026-12-18"
LANES = "board/briefs/atrio-20261299-3/lanes.md"
GIT = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
       "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}


def put(root, rel, text):
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def page(refreshed):
    return "# Board\n\nThe front door.\nRefreshed: %s local.\n\n## Decisions waiting\n\nNone.\n" % refreshed


def decision(date, body="# A decision\n"):
    return "---\ndate: %s\nkind: direction\n---\n%s" % (date, body)


def board_run(root, capsys):
    code = ck.main(["--project", str(root), "--board"])
    return code, capsys.readouterr().out


def snap(root):
    return {str(p): p.read_bytes() for p in Path(root).rglob("*") if p.is_file() and ".git" not in p.parts}


def commit(root, message, when):
    env = dict(os.environ, **GIT, GIT_COMMITTER_DATE=when, GIT_AUTHOR_DATE=when)
    for args in (["add", "-A"], ["commit", "-q", "-m", message]):
        proc = subprocess.run(["git"] + args, cwd=str(root), env=env, capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr


def init(root):
    subprocess.run(["git", "init", "-q"], cwd=str(root), check=True, env=dict(os.environ, **GIT))


# ------------------------------------------------------------------------------------------------ --board: the page


def test_board_a_page_older_than_the_newest_decision_is_stale_with_its_owner(tmp_path, capsys):
    put(tmp_path, "board/BOARD.md", page("2026-12-17 09:00"))
    put(tmp_path, "board/decisions/2026-12-16-old.md", decision("2026-12-16"))
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    before = snap(tmp_path)
    code, out = board_run(tmp_path, capsys)
    assert code == 1, out
    stale = [e for e in out.splitlines() if e.startswith("STALE")]
    assert len(stale) == 1 and "board/BOARD.md:4:" in stale[0] and "(owner: CTO)" in stale[0], out
    assert "board/decisions/2026-12-18-new.md" in stale[0] and "2026-12-17 09:00" in stale[0]
    assert "FAIL  board records: 1 stale" in out
    assert snap(tmp_path) == before  # it wrote nothing


def test_board_a_page_refreshed_on_or_after_the_newest_decision_holds(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    for refreshed in ("2026-12-18 00:01", "2026-12-19 09:00"):
        put(tmp_path, "board/BOARD.md", page(refreshed))
        code, out = board_run(tmp_path, capsys)  # no git here: a same-day page is never called stale
        assert code == 0 and "ok    board records: none stale" in out, out


def test_board_a_decision_is_dated_by_its_date_line_else_by_its_name(tmp_path, capsys):
    put(tmp_path, "board/BOARD.md", page("2026-12-17 09:00"))
    put(tmp_path, "board/decisions/2026-12-16-misnamed.md", decision(NEW))  # the date line wins over the name
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "dated 2026-12-18" in out, out
    (tmp_path / "board/decisions/2026-12-16-misnamed.md").unlink()
    put(tmp_path, "board/decisions/2026-12-19-by-name.md", "# No front matter at all\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "dated 2026-12-19" in out, out


def test_board_a_page_with_no_refresh_line_is_stale(tmp_path, capsys):
    put(tmp_path, "board/BOARD.md", "# Board\n\nNo date here.\n")
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "board/BOARD.md:1:" in out and "no \"Refreshed:" in out and "(owner: CTO)" in out, out


def test_board_the_page_left_at_the_root_is_read_as_the_caps_mode_reads_it(tmp_path, capsys):
    put(tmp_path, "BOARD.md", page("2026-12-17 09:00"))
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "STALE  BOARD.md:4:" in out, out


def test_board_no_board_folder_is_nothing_to_report(tmp_path, capsys):
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out


@pytest.mark.parametrize("order, stale", [(("page", "decision"), True), (("decision", "page"), False),
                                         (("both",), False)])
def test_board_on_the_same_day_git_says_which_was_written_last(tmp_path, capsys, order, stale):
    init(tmp_path)
    times = {"first": "2026-12-18T09:00:00+00:00", "second": "2026-12-18T09:05:00+00:00"}
    files = {"page": ("board/BOARD.md", page("2026-12-18 08:00")), "decision": (
        "board/decisions/2026-12-18-new.md", decision(NEW))}
    if order == ("both",):
        for rel, text in files.values():
            put(tmp_path, rel, text)
        commit(tmp_path, "both", times["first"])
    else:
        for when, key in zip(("first", "second"), order):
            put(tmp_path, *files[key])
            commit(tmp_path, key, times[when])
    code, out = board_run(tmp_path, capsys)
    assert (code == 1) == stale, out
    if stale:
        assert "STALE  board/BOARD.md:4:" in out and "(owner: CTO)" in out


def test_board_a_page_edited_and_not_yet_committed_counts_as_newest(tmp_path, capsys):
    init(tmp_path)
    put(tmp_path, "board/BOARD.md", page("2026-12-18 08:00"))
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    commit(tmp_path, "page and decision", "2020-01-01T09:00:00+00:00")
    put(tmp_path, "board/BOARD.md", page("2026-12-18 10:00"))  # refreshed, not committed
    code, out = board_run(tmp_path, capsys)
    assert code == 0, out


# ----------------------------------------------------------------------------------------- --board: briefs, lanes


def brief_text(date, items=None, kind=None):
    head = "---\nid: atrio-20261299-1\nfrom: CTO\nto: TL\ndate: %s\nform: short\nclass: standard\n" % date
    head += "kind: %s\n" % kind if kind else ""
    head += "items: %s\n" % items if items is not None else ""
    return head + "---\n# Brief atrio-20261299-1: x\n"


def test_board_a_new_brief_without_items_is_stale_and_older_ones_are_not(tmp_path, capsys):
    put(tmp_path, "board/briefs/atrio-20261299-1.md", brief_text(NEW))
    put(tmp_path, "board/briefs/atrio-20261299-2.md", brief_text("2026-12-17"))  # before the rule
    put(tmp_path, "board/briefs/atrio-20261299-4.md", brief_text(NEW, items="[1, 2]"))
    put(tmp_path, "board/briefs/atrio-20261299-5.md", brief_text(NEW, items="[]"))  # a brief of no backlog item
    put(tmp_path, "board/briefs/atrio-20261299-6.md", brief_text(NEW, kind="consult"))  # a request, not a brief
    code, out = board_run(tmp_path, capsys)
    stale = [e for e in out.splitlines() if e.startswith("STALE")]
    assert code == 1 and len(stale) == 1, out
    assert "board/briefs/atrio-20261299-1.md:8:" in stale[0] and "items: absent" in stale[0]
    assert "(owner: CTO)" in stale[0]


def lane_file(entries, states):
    return ("# Lanes of brief atrio-20261299-3\n\n**Challenge.** x\n\n## Lanes\n\n" + "\n".join(entries)
            + "\n\n## Lane states\n" + "\n".join(states) + "\n")


def test_board_a_lane_with_no_state_line_is_stale_for_the_tl(tmp_path, capsys):
    put(tmp_path, LANES, lane_file(["- **Lane T**: `issue/t`.", "- **Lane S**: `issue/s`."],
                                   ["- 2026-12-18 09:00 UTC Lane T: opened."]))
    code, out = board_run(tmp_path, capsys)
    stale = [e for e in out.splitlines() if e.startswith("STALE")]
    assert code == 1 and len(stale) == 1, out
    assert "%s:8:" % LANES in stale[0] and "Lane S" in stale[0] and "(owner: TL)" in stale[0], out


def test_board_every_lane_with_a_state_line_holds(tmp_path, capsys):
    put(tmp_path, LANES, lane_file(["- **Lane T**: `issue/t`."], ["- 2026-12-18 09:00 UTC Lane T: opened."]))
    assert board_run(tmp_path, capsys)[0] == 0


def test_board_the_output_is_capped(tmp_path, capsys):
    for n in range(ck.MAX_STALE_SHOWN + 5):
        put(tmp_path, "board/briefs/atrio-20261299-%d.md" % (100 + n), brief_text(NEW))
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and out.count("STALE") == ck.MAX_STALE_SHOWN + 1 and "and 5 more" in out, out


def test_board_is_a_mode_of_the_check_and_documented_in_its_help(capsys):
    assert ck.main(["--help"]) == 2  # argparse's help ends the run; its text names the mode
    assert "--board" in capsys.readouterr().out


# ---------------------------------------------------------------------------------------------- --record: the forms


def lanes_record(states, entries=("- **Lane A**: `issue/a`.", "- **Lane B**: `issue/b`.")):
    return tc._lanes(states="## Lanes\n\n" + "\n".join(entries) + "\n\n## Lane states\n" + "\n".join(states))


def test_record_a_lane_without_a_state_line_fails_with_its_line_and_owner(tmp_path, capsys):
    code, out = tc._lanes_file(tmp_path, capsys, lanes_record(["- 2026-12-18 09:00 UTC Lane A: opened."]))
    assert code == 1 and "Lane B is in" in out and "(owner: TL)" in out and "line 8:" in out, out


def test_record_every_lane_with_a_state_line_passes(tmp_path, capsys):
    states = ["- 2026-12-18 09:00 UTC Lane A: opened.", "- 2026-12-18 09:05 UTC Lane B: opened."]
    code, out = tc._lanes_file(tmp_path, capsys, lanes_record(states))
    assert code == 0, out


def test_record_a_lane_file_without_a_lanes_list_passes_as_before(tmp_path, capsys):
    assert tc._lanes_file(tmp_path, capsys, tc._lanes())[0] == 0


@pytest.mark.parametrize("items, ok", [(None, False), ("[89, 83]", True), ("[]", True), ("89, 83", False)])
def test_record_a_new_brief_needs_an_items_list(tmp_path, capsys, items, ok):
    code, out = tc._brief_file(tmp_path, capsys, tc._brief().replace("date: 2026-12-15", "date: " + NEW)
                               .replace("class: standard\n", "class: standard\n%s" % (
                                   "items: %s\n" % items if items is not None else "")))
    assert (code == 0) == ok, out
    if not ok:
        assert "items:" in out and "(owner: CTO)" in out and "line " in out, out


def test_record_an_older_brief_is_not_failed_for_its_items(tmp_path, capsys):
    assert tc._brief_file(tmp_path, capsys, tc._brief())[0] == 0  # dated 2026-12-15
