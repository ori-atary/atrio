"""Tests of skills/retro/scripts/collect.py, on a small invented repository."""
import importlib.util
import os
import shutil
from datetime import date
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("retro_collect", Path(__file__).with_name("collect.py"))
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)

pytestmark = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")

REVIEW = "---\nbranch: issue/a\nverdict: %s\n---\n# Review: issue/a\n"


def commit(repo, day, subject, files):
    for rel, text in files.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8", newline="\n")
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.invalid", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_DATE=day + "T12:00:00Z", GIT_COMMITTER_DATE=day + "T12:00:00Z")
    for args in (["add", "-A"], ["commit", "-q", "-m", subject]):
        done = rc.run_git(args, cwd=str(repo), env=env, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "project"
    r.mkdir()
    assert rc.run_git(["init", "-q"], cwd=str(r), capture_output=True).returncode == 0
    commit(r, "2026-01-01", "An old failure", {"board/decisions/old.md": "# Old decision\n"})
    commit(r, "2026-03-02", "A review fails", {"board/reviews/a-1.md": REVIEW % "FAIL"})
    commit(r, "2026-03-03", "Add the second review", {
        "board/reviews/a-2.md": REVIEW % "PASS",
        "board/briefs/b-1/lanes.md": "# Lanes\n\n- 2026-02-01 before\n- 2026-03-03 10:00 UTC Lane A: built.\n",
        "board/decisions/yes.md": "---\nkind: go\n---\n# The yes\n"})
    return r


def listing(repo, since="2026-03-01", until="2026-03-07", **kwargs):
    return "\n".join(rc.collect(str(repo), date.fromisoformat(since), date.fromisoformat(until), **kwargs))


def test_the_period_holds_its_records_and_no_older_ones(repo):
    text = listing(repo)
    assert "board/decisions/yes.md: The yes" in text
    assert "board/decisions/old.md" not in text and "An old failure" not in text
    assert "## Commits: 2 " in text


def test_review_rounds_and_dated_lane_lines(repo):
    text = listing(repo)
    assert "issue/a: 2 record(s): FAIL board/reviews/a-1.md, PASS board/reviews/a-2.md" in text
    assert "board/briefs/b-1/lanes.md:4 2026-03-03 10:00 UTC Lane A: built." in text
    assert "before" not in text


def test_only_telling_commits_are_listed_unless_all_are_asked(repo):
    assert "A review fails" in listing(repo) and "Add the second review" not in listing(repo)
    assert "commits shown: 1 of 2" in listing(repo)
    assert "Add the second review" in listing(repo, all_commits=True)


def test_a_touched_record_that_is_gone_is_named_as_not_read(repo):
    (repo / "board/reviews/a-1.md").unlink()
    assert "touched but not in this checkout: board/reviews/a-1.md" in listing(repo)


def test_an_uncommitted_record_is_listed_when_the_period_reaches_today(repo):
    (repo / "board/decisions/new.md").write_text("# New\n", encoding="utf-8")
    assert "board/decisions/new.md (not committed)" in listing(repo, until="2999-01-01")
    assert "board/decisions/new.md" not in listing(repo)


def test_the_records_folder_comes_from_the_config(repo):
    commit(repo, "2026-03-04", "Move", {".claude/atrio.json": '{"records": {"path": "ops/log"}}',
                                        "ops/log/decisions/d.md": "# Elsewhere\n"})
    text = listing(repo)
    assert "ops/log/decisions/d.md: Elsewhere" in text and "board/decisions/yes.md" not in text


def test_the_default_period_is_the_week_that_ends_at_until(repo, capsys, tmp_path):
    out = tmp_path / "list.md"
    assert rc.main([str(repo), "--until", "2026-03-08", "--out", str(out)]) == 0
    assert out.read_text(encoding="utf-8").startswith("# Records of 2026-03-02 to 2026-03-08")


def test_bad_calls_say_so(tmp_path, repo):
    assert rc.main([str(tmp_path)]) == 1
    assert rc.main([str(repo), "--since", "2026-03-09", "--until", "2026-03-01"]) == 2
