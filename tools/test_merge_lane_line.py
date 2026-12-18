"""Tests for the merge tool's lane line (brief atrio-20261216-2, Lane Records; backlog item 111).

A lane merge is refused when the lane's newest state line in the brief's lane file is older than the verdict record it
merges on: the TL writes "Lane <name>: merging on its verdict <record>" first. The lane is the entry of the lane
file's "## Lanes" list that names the branch. Each test builds a project in a temp folder with a local bare remote,
and fixes the verdict commit's time through GIT_AUTHOR_DATE and GIT_COMMITTER_DATE.
"""
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import merge as mt  # noqa: E402
import test_merge as tm  # noqa: E402

BRIEF = tm.BRIEF
LANES = "board/briefs/%s/lanes.md" % BRIEF
@pytest.fixture
def fx(tmp_path):
    return tm.Fixture(tmp_path)


VERDICT_AT = "2026-12-18T10:00:45+00:00"  # the verdict's commit: 10:00:45 UTC


def lane_file(states, entries=("- **Lane A**: `issue/code`.", "- **Lane B**: `issue/other`."), heading="## Lanes"):
    return "\n".join(["# Lanes of brief %s" % BRIEF, "", heading, ""] + list(entries) + ["", "## Lane states"]
                     + list(states)) + "\n"


def setup(fx, monkeypatch, states, **kw):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    verdict = "board/reviews/issue-code-%s.md" % head[:8]
    monkeypatch.setenv("GIT_COMMITTER_DATE", VERDICT_AT)
    monkeypatch.setenv("GIT_AUTHOR_DATE", VERDICT_AT)
    fx.records({verdict: tm.verdict_text("issue/code", head), LANES: lane_file(states, **kw)})
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    monkeypatch.delenv("GIT_AUTHOR_DATE")
    return head, verdict


def state(at, lane="A", text="merging on its verdict"):
    return "- %s UTC Lane %s: %s" % (at, lane, text)


def test_a_state_line_older_than_the_verdict_refuses_and_names_the_line_to_write(fx, monkeypatch):
    head, verdict = setup(fx, monkeypatch, [state("2026-12-18 09:58", text="opened")])
    out = tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Lane A", "2026-12-18 09:58 UTC",
                     "2026-12-18 10:00 UTC", 'Lane A: merging on its verdict %s' % verdict, LANES)
    assert "REFUSED" in out


def test_a_lane_with_no_state_line_is_refused(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 11:00", lane="B")])  # only another lane has one
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Lane A", "no state line")


def test_the_newest_of_a_lanes_state_lines_counts(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 08:00", text="opened"), state("2026-12-18 10:30"),
                                      state("2026-12-18 09:00", text="reviewed")])
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_state_line_in_the_verdicts_minute_holds(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 10:00")])  # the verdict is 10:00:45: the line has no seconds
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_date_with_no_time_counts_as_the_days_start(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, ["- 2026-12-18 Lane A: merging on its verdict"])
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "2026-12-18 00:00 UTC")


def test_another_lanes_newer_line_does_not_cover_this_lane(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 09:00"), state("2026-12-18 12:00", lane="B")])
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Lane A")


def test_a_state_bullet_that_does_not_start_with_a_lane_is_no_state_line(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, ["- 2026-12-18 12:00 UTC: scope; Lane A takes more"])
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "no state line")


def test_a_lane_file_with_no_lanes_list_does_not_refuse(fx, monkeypatch):
    # the older form: the plan is a table under "## Lanes (plan; ...)", no list that names a branch
    head, _ = setup(fx, monkeypatch, [], heading="## Lanes (plan; advice asked)")
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_branch_a_new_form_lanes_list_does_not_name_is_refused_with_the_line_to_add(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [], entries=("- **Lane B**: `issue/other`.",))
    proc = fx.run("issue/code", head)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    tm.refused(proc, fx, fx.origin_main(), "issue/code is in no entry", "add its lane", LANES)


def test_a_lanes_list_that_names_no_branch_does_not_refuse(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [], entries=("- **Lane B**: the other one.",))
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_state_line_one_minute_before_the_verdicts_minute_holds(fx, monkeypatch):
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 09:59")])
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_the_verdict_is_dated_by_its_author_time_not_its_committer_time(fx, monkeypatch):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    verdict = "board/reviews/issue-code-%s.md" % head[:8]
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2026-12-18T15:00:00+00:00")  # a rebase's time
    monkeypatch.setenv("GIT_AUTHOR_DATE", VERDICT_AT)
    fx.records({verdict: tm.verdict_text("issue/code", head), LANES: lane_file([state("2026-12-18 10:00")])})
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    monkeypatch.delenv("GIT_AUTHOR_DATE")
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_brief_with_no_lane_file_does_not_refuse(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/issue-code-%s.md" % head[:8]: tm.verdict_text("issue/code", head)})
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_docs_only_branch_has_no_verdict_and_is_not_refused(fx, monkeypatch):
    fx.records({LANES: lane_file([state("2026-12-18 01:00", text="opened")])})
    head = fx.branch("issue/code", {"docs/new.md": "docs\n"})
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_the_lane_is_found_by_its_branch_in_a_wrapped_entry(fx, monkeypatch):
    entries = ("- **Lane A**: the thing, built on", "  `issue/code`.", "- **Lane B**: `issue/other`.")
    head, _ = setup(fx, monkeypatch, [state("2026-12-18 09:00")], entries=entries)
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Lane A")


def test_the_parsers_read_the_lane_files_form():
    text = lane_file([state("2026-12-18 09:00"), "- 2026-12-17: planned"])
    assert [(n, b) for n, b, _ in mt.lane_list(text)] == [("A", "issue/code"), ("B", "issue/other")]
    assert list(mt.lane_states(text)) == ["A"]
    assert mt.lane_list("# Lanes of brief x\n\n## Lanes (plan)\n\n- **Lane A**: `issue/a`\n") is None


@pytest.mark.parametrize("name", ["T", "Gauge", "83"])
def test_a_lane_name_is_the_word_after_lane(name):
    text = lane_file([state("2026-12-18 09:00", lane=name)], entries=("- **Lane %s**: `issue/x`." % name,))
    assert list(mt.lane_states(text)) == [name]


# ------------------------------------------------------------------------- records on a branch of their own

import test_merge_config as tmc  # noqa: E402

RLANES = "ops/briefs/%s/lanes.md" % BRIEF
TREE = ("- **Lane A**: `issue/tree`.",)


def test_a_lane_line_is_read_from_the_records_branch_too(tmp_path, monkeypatch):
    fx = tmc.adopter(tmp_path, records={"branch": tmc.RECORDS_BRANCH, "path": "ops"})
    records = tmc.Records(fx)
    head = fx.branch("issue/code", {"src/thing.py": "X = 1\n"})
    monkeypatch.setenv("GIT_COMMITTER_DATE", VERDICT_AT)
    monkeypatch.setenv("GIT_AUTHOR_DATE", VERDICT_AT)
    records.write({"ops/reviews/v.md": tm.verdict_text("issue/code", head),
                   RLANES: lane_file([state("2026-12-18 09:00", text="opened")])})
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    monkeypatch.delenv("GIT_AUTHOR_DATE")
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Lane A", "ops/briefs", "origin/" + tmc.RECORDS_BRANCH)
    records.write({RLANES: lane_file([state("2026-12-18 10:30")])})
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_lane_line_taken_away_on_the_records_branch_during_the_suite_stops_the_push(tmp_path, monkeypatch):
    fx = tmc.adopter(tmp_path, records={"branch": tmc.RECORDS_BRANCH, "path": "ops"})
    records = tmc.Records(fx)
    holder = {}

    def check(path):
        records.write({RLANES: lane_file([state("2026-12-18 09:00", text="older again")], entries=TREE)})
        return "1 passed in 0.01s"
    head, run = tm.in_process_merge(fx, monkeypatch, check, {"src/thing.py": "X = 1\n"})
    holder["head"] = head
    monkeypatch.setenv("GIT_COMMITTER_DATE", VERDICT_AT)
    monkeypatch.setenv("GIT_AUTHOR_DATE", VERDICT_AT)
    records.write({"ops/reviews/v.md": tm.verdict_text("issue/tree", head),
                   RLANES: lane_file([state("2026-12-18 10:30")], entries=TREE)})
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    monkeypatch.delenv("GIT_AUTHOR_DATE")
    origin = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        run()
    reasons = " | ".join(caught.value.reasons)
    assert "moved during the run" in reasons and "Lane A" in reasons, reasons
    assert fx.origin_main() == origin
