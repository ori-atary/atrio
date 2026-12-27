"""Tests for the board's records in tools/atrio_check.py (brief atrio-20261216-2, Lane Records; backlog item 111).

`--board` reports a stale record with its file, its line and its owner, the faults before the warnings. Each test builds
a small board in a temp folder; the same-day tests use a temp git repository and fixed commit times.
"""
import datetime
import os
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_check as ck  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_status  # noqa: E402

NEW = "2026-12-18"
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


# ------------------------------------------------------------------------- --board: warnings, counted and capped


def warnings_of_the_log(monkeypatch, count):
    """The log of decisions only warns: `count` of its findings, whatever the project holds."""
    monkeypatch.setattr(ck.atrio_log, "check_faults", lambda project: [
        ("board/decisions/d%d.md" % n, "behind") for n in range(count)])


def stale_page_and_warnings(tmp_path, monkeypatch, count):
    put(tmp_path, "board/BOARD.md", page("2026-12-17 09:00"))
    put(tmp_path, "board/decisions/2026-12-18-new.md", decision(NEW))
    warnings_of_the_log(monkeypatch, count)


def test_board_warnings_alone_exit_0_and_are_counted(tmp_path, capsys, monkeypatch):
    (tmp_path / "board").mkdir()
    for count, said in ((1, "(1 warning)"), (2, "(2 warnings)")):
        warnings_of_the_log(monkeypatch, count)
        code, out = board_run(tmp_path, capsys)
        assert code == 0 and out.count("WARN  ") == count and "STALE" not in out, out
        assert "ok    board records: none stale %s\n" % said in out, out
    assert "WARN  board/decisions/d0.md:1: behind (owner: CTO)" in out, out


def test_board_a_fault_stands_before_the_warnings_and_is_counted_apart(tmp_path, capsys, monkeypatch):
    stale_page_and_warnings(tmp_path, monkeypatch, 3)
    code, out = board_run(tmp_path, capsys)
    lines = out.splitlines()
    assert code == 1 and lines[0].startswith("STALE") and all(e.startswith("WARN") for e in lines[1:4]), out
    assert "FAIL  board records: 1 stale (3 warnings)" in out, out
    assert [fault[4] for fault in ck.board_faults(str(tmp_path))] == ["STALE"] + ["WARN"] * 3


def test_board_a_fault_of_the_asks_stands_before_a_warning_of_the_log(tmp_path, capsys, monkeypatch):
    (tmp_path / "board").mkdir()
    monkeypatch.setattr(ck.atrio_asks, "check_faults", lambda project: [("board/decisions/asks/CEO-1.md", 3, "x")])
    warnings_of_the_log(monkeypatch, 1)
    code, out = board_run(tmp_path, capsys)
    assert code == 1 and [line.split()[0] for line in out.splitlines()[:2]] == ["STALE", "WARN"], out


def test_board_the_output_is_capped_and_the_cut_takes_warnings(tmp_path, capsys, monkeypatch):
    stale_page_and_warnings(tmp_path, monkeypatch, ck.MAX_STALE_SHOWN + 4)
    code, out = board_run(tmp_path, capsys)
    lines = out.splitlines()
    assert code == 1 and lines[0].startswith("STALE  board/BOARD.md"), out
    assert len(lines) == ck.MAX_STALE_SHOWN + 2 and lines[-2] == "WARN  and 5 more", out


def test_board_says_nothing_of_briefs_and_lane_files(tmp_path, capsys):
    """A project from before 2.10 keeps those lines: it runs its own copy of the check until it is moved."""
    for n, seat in enumerate(("TL", "TL backend"), 1):
        put(tmp_path, "board/briefs/atrio-20261299-%d.md" % n,
            "---\nid: atrio-20261299-%d\nfrom: CTO\nto: %s\narea: [tools]\n---\n# Brief\n" % (n, seat))
    put(tmp_path, "board/briefs/atrio-20261299-3/lanes.md",
        "# Lanes of brief atrio-20261299-3\n\n## Lanes\n\n- **Lane S**: `issue/s`.\n\n## Lane states\n")
    code, out = board_run(tmp_path, capsys)
    assert code == 0 and out == "ok    board records: none stale\n", out


def test_board_is_a_mode_of_the_check_and_documented_in_its_help(capsys):
    assert ck.main(["--help"]) == 2  # argparse's help ends the run; its text names the mode
    said = capsys.readouterr().out
    assert "--board" in said and "brief" not in said and "charter" not in said
