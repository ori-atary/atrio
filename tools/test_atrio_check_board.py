"""Tests for the board's records in tools/atrio_check.py (brief atrio-20261216-2, Lane Records; backlog item 111).

`--board` reports a stale record with its file, its line and its owner; `--record` fails a lane file with a lane that
has no state line and a new brief with no `items:` line. Each test builds a small board in a temp folder; the
same-day tests use a temp git repository and fixed commit times.
"""
import datetime
import os
import re
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_check as ck  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_status  # noqa: E402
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
        proc = atrio_paths.run_git(args, cwd=str(root), env=env, capture_output=True, text=True)
        assert proc.returncode == 0, proc.stderr


def init(root):
    atrio_paths.run_git(["init", "-q"], cwd=str(root), check=True, env=dict(os.environ, **GIT))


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


def shipped_page():
    text = (TOOLS.parent / "skills" / "atrio" / "templates" / "BOARD.md").read_text(encoding="utf-8")
    return text.replace("\r\n", "\n")


def template_page(line):
    """A page from before 2.10, whose time stood under a heading of its own: old projects still have it."""
    return shipped_page().rstrip("\n") + "\n\n## Refresh time\n\n" + line + "\n"


def test_board_the_shipped_page_is_fresh_once_it_has_a_time(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", shipped_page())
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "no \"Refreshed:" in out, out
    put(tmp_path, "board/BOARD.md", shipped_page().replace("<yyyy-mm-dd> <hh:mm>", "2026-12-18 09:00"))
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out


def test_the_status_page_reads_what_is_blocked_on_the_shipped_page(tmp_path):
    put(tmp_path, "board/BOARD.md", shipped_page())
    assert atrio_status._by_hand(str(tmp_path)) == ([], "written by hand, when is not said")
    put(tmp_path, "board/BOARD.md", shipped_page().replace("## Blocked\n", "## Blocked\n- The door: no paint.\n"))
    assert atrio_status._by_hand(str(tmp_path))[0] == ["The door: no paint."]


def test_board_the_shipped_templates_refresh_time_form_is_read(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", template_page("2026-12-18 09:00 local."))
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out
    put(tmp_path, "board/decisions/2026-12-19-d.md", decision("2026-12-19"))
    code, out = board_run(tmp_path, capsys)
    stale = [e for e in out.splitlines() if e.startswith("STALE")]
    assert code == 1 and len(stale) == 1 and "refreshed 2026-12-18 09:00" in stale[0], out
    assert "board/BOARD.md:%d:" % (len(template_page("").split("\n")) - 1) in stale[0], out


def test_board_under_the_heading_only_a_line_that_begins_with_a_date_is_the_refresh(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/decisions/2026-12-18-d.md", decision("2026-12-18"))
    put(tmp_path, "board/BOARD.md", "# Board\n\n## Refresh time\n\nNext refresh due 2026-12-30 09:00.\n"
                                    "2026-12-17 09:00 local.\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "refreshed 2026-12-17 09:00" in out and "BOARD.md:6:" in out, out


def test_board_the_template_with_no_dated_line_is_still_stale_for_want_of_one(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", template_page(""))
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "no \"Refreshed:" in out, out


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


def local_at(hhmm, day=NEW):
    """A commit time written in the machine's own clock, as the page's "Refreshed:" line is."""
    stamp = datetime.datetime.fromisoformat("%sT%s:00" % (day, hhmm)).astimezone()
    return stamp.isoformat()


def commit_decisions(root, times, page_clock, page_commit):
    """Decisions committed at `times` ({name: hh:mm}), the page saying it was refreshed at `page_clock`, committed at
    `page_commit`."""
    init(root)
    for name, clock in times.items():
        put(root, "board/decisions/%s.md" % name, decision(NEW))
        commit(root, name, local_at(clock))
    put(root, "board/BOARD.md", page("%s %s" % (NEW, page_clock)))
    commit(root, "page", local_at(page_commit))


def test_board_a_decision_committed_after_the_pages_time_makes_it_stale(tmp_path, capsys):
    # the record's fixture 1: two decisions on the page's day, committed 04:20 and 04:51, the page refreshed 04:40;
    # the alphabetically first is the later one, so a pick by name would miss it
    commit_decisions(tmp_path, {"2026-12-18-b-early": "04:20", "2026-12-18-a-late": "04:51"}, "04:40", "04:55")
    code, out = board_run(tmp_path, capsys)
    stale = [e for e in out.splitlines() if e.startswith("STALE")]
    assert code == 1 and len(stale) == 1 and "2026-12-18-a-late.md" in stale[0], out
    assert "board/BOARD.md:4:" in stale[0] and "(owner: CTO)" in stale[0], out


def test_board_the_latest_decision_of_the_day_is_the_one_named_whatever_its_name(tmp_path, capsys):
    commit_decisions(tmp_path, {"2026-12-18-a-early": "04:20", "2026-12-18-z-late": "04:51"}, "04:40", "04:55")
    out = board_run(tmp_path, capsys)[1]
    assert "2026-12-18-z-late.md" in out and "2026-12-18-a-early.md" not in out, out


def test_board_a_later_commit_of_the_page_is_no_refresh_when_its_own_time_is_old(tmp_path, capsys):
    # the record's fixture 2: the page commits (a typo) after the decision, but says it was refreshed before it
    commit_decisions(tmp_path, {"2026-12-18-d": "04:51"}, "04:40", "05:30")
    assert board_run(tmp_path, capsys)[0] == 1


def test_board_a_page_refreshed_after_every_decision_of_the_day_holds(tmp_path, capsys):
    commit_decisions(tmp_path, {"2026-12-18-a": "04:20", "2026-12-18-b": "04:51"}, "05:00", "05:01")
    code, out = board_run(tmp_path, capsys)
    assert code == 0, out


def test_board_a_page_with_a_date_and_no_time_is_dated_by_its_commit(tmp_path, capsys):
    init(tmp_path)
    put(tmp_path, "board/decisions/2026-12-18-d.md", decision(NEW))
    commit(tmp_path, "decision", local_at("09:00"))
    put(tmp_path, "board/BOARD.md", page(NEW))
    commit(tmp_path, "page", local_at("08:00"))
    assert board_run(tmp_path, capsys)[0] == 1
    put(tmp_path, "board/BOARD.md", page(NEW + " "))
    commit(tmp_path, "page again", local_at("10:00"))
    assert board_run(tmp_path, capsys)[0] == 0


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


def test_board_a_brief_without_items_is_a_warning_whatever_its_date(tmp_path, capsys):
    put(tmp_path, "board/briefs/atrio-20261299-1.md", brief_text(NEW))
    put(tmp_path, "board/briefs/atrio-20261299-2.md", brief_text("2026-12-17"))  # no date logic: stale as well
    put(tmp_path, "board/briefs/atrio-20261299-4.md", brief_text(NEW, items="[1, 2]"))
    put(tmp_path, "board/briefs/atrio-20261299-5.md", brief_text(NEW, items="[]"))  # a brief of no backlog item
    put(tmp_path, "board/briefs/atrio-20261299-6.md", brief_text(NEW, kind="consult"))  # a request, not a brief
    code, out = board_run(tmp_path, capsys)
    warned = [e for e in out.splitlines() if e.startswith("WARN")]
    assert code == 0 and len(warned) == 2 and "STALE" not in out, out
    assert "board/briefs/atrio-20261299-1.md:8:" in warned[0] and "items: absent" in warned[0]
    assert "atrio-20261299-2.md" in warned[1] and "(owner: CTO)" in warned[0] + warned[1]
    assert "ok    board records: none stale (2 warnings)" in out


ACCEPTED = ("\n## Product acceptance (CTO), 2026-12-14 02:41\n"
          "**Accepted,** on the TL's report and its evidence.\n- **Met:** x\n")


def area_brief(n, to, area=None, tail="", kind=""):
    head = "---\nid: atrio-20261299-%d\nfrom: CTO\nto: %s\nitems: []\n%s" % (n, to, kind)
    head += "area: %s\n" % area if area else ""
    return head + "---\n# Brief atrio-20261299-%d: x\n" % n + tail


def shared_lines(root, capsys, *briefs):
    for n, args in enumerate(briefs, 1):
        put(root, "board/briefs/atrio-20261299-%d.md" % n, area_brief(n, *args[:2], **(args[2] if args[2:] else {})))
    code, out = board_run(root, capsys)
    assert code == 0 and "STALE" not in out, out
    return [e for e in out.splitlines() if e.startswith("WARN")]


@pytest.mark.parametrize("first, second, shared", [
    ("[tools/a.py]", "[docs, tools/a.py]", "tools/a.py"),
    ("[tools]", "[tools/a.py]", "tools/a.py"),
    ("[./tools/sub/a.py]", "[tools\\sub/**]", "./tools/sub/a.py")])
def test_board_two_seats_that_share_a_path_are_warned_once(tmp_path, capsys, first, second, shared):
    warned = shared_lines(tmp_path, capsys, ("TL", first), ("TL backend", second))
    assert warned == ["WARN  board/briefs/atrio-20261299-2.md:6: area: %s is shared with "
                      "board/briefs/atrio-20261299-1.md; both briefs are in work, this one to: TL backend, that one "
                      "to: TL (owner: CTO)" % shared]


@pytest.mark.parametrize("first, second", [
    (("TL a", "[tools]"), ("TL a", "[tools]")),                  # one seat
    (("TL", "[tools]"), ("TL b", "[tool, tools.md]")),           # no shared path
    (("TL", "[tools]"), ("TL b", None)),                         # no area:
    (("TL", "[tools]"), ("Architect", "[tools]")),               # not a Team Lead's seat
    (("TL", "[tools]"), ("bench TL", "[tools]")),
    (("TL", "[tools]"), ("TL b", "[tools]", {"tail": ACCEPTED})),
    (("TL", "[tools]"), ("TL b", "[tools]", {"kind": "kind: consult\n"}))])
def test_board_areas_that_are_no_clash_are_not_warned(tmp_path, capsys, first, second):
    assert shared_lines(tmp_path, capsys, first, second) == []


@pytest.mark.parametrize("first, second, shared", [
    ("[tools]", "[/tools/a.py]", "/tools/a.py"),                  # a leading /
    ("[tools/a.py]", "[.]", "tools/a.py"),                        # each of these is the whole repository
    ("[tools/a.py]", "[./]", "tools/a.py"),
    ("[tools/a.py]", "[/]", "tools/a.py"),
    ("[tools/a.py]", "[*]", "tools/a.py"),
    ("[tools/a.py]", "[**]", "tools/a.py"),
    ("[tools/a.py]", "[/**]", "tools/a.py"),
    ('[""]', "[tools/a.py]", "tools/a.py"),
    ("[.]", "[**]", "**"),
    ("[Tools/A.py]", "[tools/a.py]", "tools/a.py"),               # letter case
    ("[tools/]", "[tools/a.py]", "tools/a.py"),                   # a closing /
    ("['tools/a.py']", '["tools"]', "tools/a.py"),                # quotes
    ("tools", "tools/a.py", "tools/a.py")])                       # a value that is not a list
def test_board_an_area_is_read_as_the_paths_it_means(tmp_path, capsys, first, second, shared):
    warned = shared_lines(tmp_path, capsys, ("TL", first), ("TL backend", second))
    assert len(warned) == 1 and "area: %s is shared with" % shared in warned[0], warned


@pytest.mark.parametrize("first, second", [
    ("[]", "[tools]"), ("[]", "[.]"), ("[none]", "[none]"), ("[None]", "[.]"), ("[tools, ]", "[docs, ]")])
def test_board_an_empty_area_or_none_is_no_area(tmp_path, capsys, first, second):
    assert shared_lines(tmp_path, capsys, ("TL", first), ("TL backend", second)) == []


@pytest.mark.parametrize("named", ["tl-backend", "TL-Backend", "TL backend"])
def test_board_both_forms_of_a_named_seat_are_one_seat(tmp_path, capsys, named):
    warned = shared_lines(tmp_path, capsys, (named, "[tools]"), ("TL", "[tools]"))
    assert len(warned) == 1 and "this one to: TL, that one to: TL backend" in warned[0], warned
    put(tmp_path, "board/briefs/atrio-20261299-2.md", area_brief(2, "TL backend", "[tools]"))
    assert "WARN" not in board_run(tmp_path, capsys)[1]


def test_board_three_briefs_at_once_are_warned_pair_by_pair(tmp_path, capsys):
    warned = shared_lines(tmp_path, capsys, ("TL", "[tools]"), ("TL a", "[tools]"), ("TL b", "[tools]"))
    named = [re.findall(r"atrio-20261299-(\d)\.md", line) for line in warned]
    assert named == [["2", "1"], ["3", "1"], ["3", "2"]], warned


def test_board_a_shared_area_is_not_cut_off_by_other_warnings(tmp_path, capsys):
    for n in range(10, 10 + ck.MAX_STALE_SHOWN + 1):
        put(tmp_path, "board/briefs/atrio-20261299-%d.md" % n, brief_text(NEW))
    put(tmp_path, "board/briefs/atrio-20261299-90.md", area_brief(90, "TL", "[tools]"))
    put(tmp_path, "board/briefs/atrio-20261299-91.md", area_brief(91, "TL backend", "[tools]"))
    put(tmp_path, LANES, lane_file(["- **Lane S**: `issue/s`."], []))
    lines = board_run(tmp_path, capsys)[1].splitlines()
    assert lines[0].startswith("STALE"), lines
    assert lines[1].startswith("WARN") and "area: tools is shared with" in lines[1], lines
    assert any(e.startswith("WARN  and ") for e in lines), lines


def test_board_a_brief_with_its_acceptance_recorded_is_history_and_not_warned(tmp_path, capsys):
    put(tmp_path, "board/briefs/atrio-20261299-1.md", brief_text(NEW) + ACCEPTED)  # accepted, no items: line
    put(tmp_path, "board/briefs/atrio-20261299-2.md", brief_text(NEW) + ACCEPTED.replace(", 2026-12-14 02:41", ""))
    put(tmp_path, "board/briefs/atrio-20261299-3.md", brief_text(NEW) + ACCEPTED.replace("Accepted,", "Sent back,"))
    put(tmp_path, "board/briefs/atrio-20261299-4.md", brief_text(NEW))  # no acceptance part at all
    put(tmp_path, "board/briefs/atrio-20261299-5.md", brief_text(NEW) + "\nProduct acceptance is due.\n"
        + "**Accepted,** said in passing\n")  # no heading: not accepted
    code, out = board_run(tmp_path, capsys)
    warned = [e for e in out.splitlines() if e.startswith("WARN")]
    assert code == 0 and len(warned) == 3, out
    assert [n for n in "345" if "atrio-20261299-%s.md" % n in out] == ["3", "4", "5"], out
    assert "atrio-20261299-1.md" not in out and "atrio-20261299-2.md" not in out, out
    assert "ok    board records: none stale (3 warnings)" in out


def test_board_a_real_fault_with_warnings_exits_1_and_counts_only_the_fault(tmp_path, capsys):
    for n in range(3):
        put(tmp_path, "board/briefs/atrio-20261299-%d.md" % (10 + n), brief_text(NEW))
    put(tmp_path, LANES, lane_file(["- **Lane S**: `issue/s`."], []))
    code, out = board_run(tmp_path, capsys)
    lines = out.splitlines()
    assert code == 1 and "FAIL  board records: 1 stale" in out, out
    assert lines[0].startswith("STALE") and all(e.startswith("WARN") for e in lines[1:4]), out


def test_board_the_closing_line_counts_a_fault_and_a_warning_apart(tmp_path, capsys):
    put(tmp_path, "board/briefs/atrio-20261299-10.md", brief_text(NEW))  # one warning: no items: line
    put(tmp_path, LANES, lane_file(["- **Lane S**: `issue/s`."], []))  # one fault: a lane with no state line
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "FAIL  board records: 1 stale (1 warning)" in out, out


def test_board_the_faults_sort_before_the_warnings(tmp_path):
    for n in range(6):
        put(tmp_path, "board/briefs/atrio-20261299-%d.md" % (10 + n), brief_text(NEW))
    put(tmp_path, LANES, lane_file(["- **Lane S**: `issue/s`."], []))
    levels = [fault[4] for fault in ck.board_faults(str(tmp_path))]
    assert levels == ["STALE"] + ["WARN"] * 6


class _Zone:
    """A decision committed at 03:45 UTC, read on a machine east and west of UTC."""

    STAMP = int(datetime.datetime(2026, 12, 18, 3, 45, 30, tzinfo=datetime.timezone.utc).timestamp())


def _machine_at(monkeypatch, hours):
    """The machine's local clock `hours` east of UTC, with no TZ database: a naive time reads the shifted clock."""
    real = datetime.datetime

    class Shifted(real):
        @classmethod
        def fromtimestamp(cls, stamp, tz=None):
            if tz is None:
                return real.fromtimestamp(stamp, datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(
                    hours=hours)
            return real.fromtimestamp(stamp, tz)

    monkeypatch.setattr(ck.datetime, "datetime", Shifted)


def _page(tmp_path, heading, text):
    put(tmp_path, "board/BOARD.md", template_page(text) if heading else "# B\nRefreshed: %s\n" % text)


def _local_clock(offset, seconds=False):
    """The commit's local clock, moved by `offset` seconds, as the page would write it."""
    moment = datetime.datetime.fromtimestamp(_Zone.STAMP) + datetime.timedelta(seconds=offset)
    return moment.strftime("%Y-%m-%d %H:%M" + (":%S" if seconds else ""))


@pytest.mark.parametrize("hours", [10, -8])  # a machine 10 hours east, 8 hours west of UTC
@pytest.mark.parametrize("heading", [False, True])
@pytest.mark.parametrize("tail", ["", " local", " Local.", " (local)", " (LOCAL)", " local, after the merge"])
@pytest.mark.parametrize("seconds", [False, True])
def test_board_a_local_refresh_time_is_compared_in_local_time(tmp_path, capsys, monkeypatch, hours, heading, tail,
                                                              seconds):
    monkeypatch.setattr(ck, "_stamp", lambda project, rel: _Zone.STAMP)
    _machine_at(monkeypatch, hours)
    day = datetime.datetime.fromtimestamp(_Zone.STAMP).strftime("%Y-%m-%d")  # the decision's local day
    put(tmp_path, "board/decisions/%s-d.md" % day, decision(day))
    gap = 15 if seconds else 300  # with seconds the page is told apart from the decision inside one minute
    _page(tmp_path, heading, _local_clock(gap, seconds) + tail)
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out  # after the decision, on the local clock
    _page(tmp_path, heading, _local_clock(-gap, seconds) + tail)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "older than" in out and "names a zone" not in out, out


@pytest.mark.parametrize("heading", [False, True])
@pytest.mark.parametrize("zone", ["Z", " Z", " UTC", " utc", " +02:00", " -8", " UTC+2", " (UTC)", " GMT", " CET"])
def test_board_a_zone_after_the_refresh_time_is_stale_whatever_the_clock(tmp_path, capsys, monkeypatch, heading,
                                                                         zone):
    put(tmp_path, "board/decisions/2026-12-18-d.md", decision(NEW))
    monkeypatch.setattr(ck, "_stamp", lambda project, rel: _Zone.STAMP)
    _machine_at(monkeypatch, -8)
    text = _local_clock(300) + zone  # a time that would pass if it were local
    _page(tmp_path, heading, text)
    code, out = board_run(tmp_path, capsys)
    stale = [line for line in out.splitlines() if line.startswith("STALE")]
    assert code == 1 and len(stale) == 1, out
    assert 'the refresh time "%s" names a zone; write local time' % text in stale[0], out
    assert "(owner: CTO)" in stale[0] and "BOARD.md" in stale[0], out


# review of 349bafda, Should fix 1: a zone written anywhere but directly after a readable clock was not seen
@pytest.mark.parametrize("heading", [False, True])
@pytest.mark.parametrize("text", ["2026-12-18 UTC", "2026-12-18 3:00 UTC", "2026-12-18  03:00 UTC",
                                  "2026-12-18 at 03:00 UTC", "2026-12-18, 03:00 UTC", "2026-12-18 03:00, UTC",
                                  "2026-12-18 03:00 local UTC", "2026-12-18 08:30 local, UTC",
                                  "2026-12-18 08:30 local time UTC"])
def test_board_a_zone_anywhere_on_the_refresh_line_is_stale(tmp_path, capsys, heading, text):
    put(tmp_path, "board/decisions/2026-12-18-d.md", decision(NEW))
    _page(tmp_path, heading, text)
    code, out = board_run(tmp_path, capsys)
    stale = [line for line in out.splitlines() if line.startswith("STALE")]
    assert code == 1 and len(stale) == 1 and "BOARD.md" in stale[0] and "(owner: CTO)" in stale[0], out
    assert "names a zone; write local time" in stale[0] or "write yyyy-mm-dd hh:mm local time" in stale[0], out


@pytest.mark.parametrize("heading", [False, True])
@pytest.mark.parametrize("text", ["2026-12-18 08:30", "2026-12-18 08:30 local", "2026-12-18 08:30 local.",
                                  "2026-12-18 08:30:15 (local)", "2026-12-18 08:30 local, after the merge",
                                  "2026-12-18 08:30 local time", "2026-12-18", "2026-12-18 08:30, local"])
def test_board_a_local_or_bare_refresh_time_still_reads(tmp_path, capsys, monkeypatch, heading, text):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))  # older than the page's day
    _page(tmp_path, heading, text)
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out


@pytest.mark.parametrize("heading", [False, True])
@pytest.mark.parametrize("text", ["2026-12-18 24:00", "2026-12-18 99:99", "2026-12-18 08:30:61", "2026-12-18 08:60"])
def test_board_a_clock_out_of_range_cannot_be_read(tmp_path, capsys, heading, text):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    _page(tmp_path, heading, text)
    code, out = board_run(tmp_path, capsys)
    stale = [line for line in out.splitlines() if line.startswith("STALE")]
    assert code == 1 and len(stale) == 1, out
    assert "the refresh time" in stale[0] and "cannot be read; write local time" in stale[0], out


# backlog item 117 (review of 349bafda, Nice 3 and 6): a truthful reason text, and Markdown around the line

@pytest.mark.parametrize("word", ["(after the merge)", ")", "]", "local: after the merge", "local-time", "locale",
                                  "at noon", "- after", "AM", "PM", "TBD", "NB: see below", "west", "eat"])
def test_board_a_word_after_the_clock_that_is_no_zone_is_named_as_written(tmp_path, capsys, word):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    joined = word in (")", "]")
    put(tmp_path, "board/BOARD.md", "# B\nRefreshed: 2026-12-18 08:30%s%s\n" % ("" if joined else " ", word))
    code, out = board_run(tmp_path, capsys)
    stale = [line for line in out.splitlines() if line.startswith("STALE")]
    assert code == 1 and len(stale) == 1, out
    first = word.split()[0]
    assert 'has "%s" after the time; write local time' % first in stale[0], out
    assert "names a zone" not in stale[0], out


@pytest.mark.parametrize("zone", [" UTC", "Z", " +02:00", " CET", " (CET)", " AEST", " IDT", " (UTC)", " local UTC",
                                  " local CET", " local, IDT", " PT", " local ET"])
def test_board_a_zone_after_the_clock_is_still_named_a_zone(tmp_path, capsys, zone):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\nRefreshed: 2026-12-18 08:30%s\n" % zone)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "names a zone; write local time" in out, out


def test_board_a_tab_before_the_word_is_shown_as_one_space(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\nRefreshed: 2026-12-18 08:30\tUTC\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and 'the refresh time "2026-12-18 08:30 UTC" names a zone' in out and "\t" not in out, out


@pytest.mark.parametrize("form", ["**Refreshed:** {t}", "- Refreshed: {t}", "+ Refreshed: {t}", "* **Refreshed:** {t}", "> Refreshed: {t}",
                                  "*Refreshed:* {t}", "__Refreshed:__ {t}", "Refreshed: `{t}`", "Refreshed: **{t}**",
                                  "Refreshed: 2026-12-18 **08:30**", "- **Refreshed:** 2026-12-18 `08:30` local."])
def test_board_markdown_around_the_refresh_line_is_read_through(tmp_path, capsys, form):
    line = form.format(t="2026-12-18 08:30")
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\n%s\n" % line)
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out          # read, and newer than the decision
    put(tmp_path, "board/decisions/2026-12-19-d.md", decision("2026-12-19"))
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "refreshed 2026-12-18 08:30, older than" in out, out    # read, and compared


@pytest.mark.parametrize("example", ["- `Refreshed: 2099-12-31 23:59`", "`Refreshed: 2026-12-01 09:00` is the form",
                                     "> `Refreshed: 2026-12-01 09:00`", "+ `Refreshed: 2099-12-31 23:59`"])
def test_board_a_refresh_label_inside_code_is_an_example_and_not_read(tmp_path, capsys, example):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\n%s\nRefreshed: 2026-12-10 08:00 local.\n" % example)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "refreshed 2026-12-10 08:00, older than" in out, out   # the real line below is read
    put(tmp_path, "board/BOARD.md", "# B\n%s\nRefreshed: 2026-12-18 08:00 local.\n" % example)
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out


def test_board_markdown_under_the_refresh_heading_is_read_through(tmp_path, capsys):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    for entry in ("- **2026-12-18 08:30** local", "> `2026-12-18 08:30`", "* 2026-12-18 08:30"):
        _page(tmp_path, True, entry)
        code, out = board_run(tmp_path, capsys)
        assert code == 0 and "none stale" in out, (entry, out)


@pytest.mark.parametrize("above", ["> Refreshed: 2026-12-20 08:00", "- Refreshed: 2026-12-20 08:00 local, planned",
                                   "```\n- Refreshed: 2099-12-31 23:59\n```", "``Refreshed: 2099-12-31 23:59``"])
def test_board_a_marked_up_line_above_does_not_hide_the_plain_refresh_line(tmp_path, capsys, above):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\n%s\nRefreshed: 2026-12-10 08:00 local.\n" % above)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "refreshed 2026-12-10 08:00, older than" in out, out


@pytest.mark.parametrize("body", ["## Refresh time\n\n> 2026-12-20 08:00\n2026-12-10 08:00 local.",
                                  "> Refreshed: 2026-12-20 08:00\n\n## Refresh time\n\n2026-12-10 08:00 local."])
def test_board_a_quoted_date_does_not_hide_the_plain_line_under_the_heading(tmp_path, capsys, body):
    put(tmp_path, "board/decisions/2026-12-17-d.md", decision("2026-12-17"))
    put(tmp_path, "board/BOARD.md", "# B\n%s\n" % body)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "refreshed 2026-12-10 08:00, older than" in out, out


def test_board_an_underscore_inside_a_word_stays():
    assert ck._plain("Refreshed: 2026-12-18 08:30 local, after the_merge") == \
        "Refreshed: 2026-12-18 08:30 local, after the_merge"


def test_board_the_minus_eight_fixture_is_stale_for_the_utc_page_and_right_for_the_local_one(tmp_path, capsys,
                                                                                            monkeypatch):
    put(tmp_path, "board/decisions/2026-12-18-d.md", decision(NEW))
    monkeypatch.setattr(ck, "_stamp", lambda project, rel: _Zone.STAMP)  # 03:45 UTC is 19:45 the day before, local
    _machine_at(monkeypatch, -8)
    put(tmp_path, "board/BOARD.md", "# B\nRefreshed: 2026-12-18 03:50 UTC\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and "names a zone" in out, out
    put(tmp_path, "board/BOARD.md", "# B\nRefreshed: 2026-12-18 03:50 local\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and "none stale" in out, out  # the decision's local day is the 17th: older than the page


def test_no_date_logic_remains_for_items():
    text = (TOOLS / "atrio_check.py").read_text(encoding="utf-8")
    assert "ITEMS_FROM" not in text and not hasattr(ck, "ITEMS_FROM")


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
    assert code == 0 and out.count("WARN") == ck.MAX_STALE_SHOWN + 1 and "and 5 more" in out, out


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


@pytest.mark.parametrize("items, warned", [(None, True), ("[89, 83]", False), ("[]", False), ("89, 83", True)])
def test_record_a_brief_without_an_items_list_warns_and_does_not_fail(tmp_path, capsys, items, warned):
    for date in (NEW, "2026-12-15"):  # no cutoff: either date
        code, out = tc._brief_file(tmp_path, capsys, tc._brief().replace("date: 2026-12-15", "date: " + date)
                                   .replace("class: standard\n", "class: standard\n%s" % (
                                       "items: %s\n" % items if items is not None else "")))
        assert code == 0 and "holds the form of a brief" in out, out
        assert ("WARN" in out and "items:" in out and "(owner: CTO)" in out and "line " in out) == warned, out
        assert "FAIL" not in out


def test_record_the_filled_brief_template_passes_with_its_items_line(tmp_path, capsys):
    template = (TOOLS.parent / "skills" / "atrio" / "templates" / "brief.md").read_text(encoding="utf-8")
    assert "items: [<backlog item ids>]" in template.replace("\r\n", "\n").split("---")[1]
    filled = tc._brief().replace("class: standard\n", "class: standard\nitems: [1]\n")
    code, out = tc._brief_file(tmp_path, capsys, filled)
    assert code == 0 and "WARN" not in out, out
