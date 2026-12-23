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


def git_out(repo, *args, **kwargs):
    done = rc.run_git(list(args), cwd=str(repo), capture_output=True, encoding="utf-8", **kwargs)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


@pytest.mark.parametrize("mark", ["\r", "\f", "\x85", "\u2028"], ids=["cr", "ff", "nel", "ls"])
def test_a_line_break_character_in_a_subject_does_not_stop_the_listing(repo, mark):
    commit(repo, "2026-03-04", "Fix a%sb thing" % mark, {"board/decisions/m.md": "# M\n"})
    text = listing(repo)
    assert "Fix a b thing" in text and "board/decisions/m.md: M" in text


def test_a_line_break_character_in_a_tag_name_does_not_stop_the_listing(repo):
    git_out(repo, "tag", "v\u20281")
    assert "- v 1 2026-03-03" in listing(repo)


def test_a_signed_commit_with_signatures_shown_does_not_stop_the_listing(repo):
    plain = git_out(repo, "cat-file", "commit", "HEAD")
    head, _, _ = plain.partition("\n\n")
    signed = (head + "\ngpgsig -----BEGIN PGP SIGNATURE-----\n \n bm90IGEgc2lnbmF0dXJl\n -----END PGP SIGNATURE-----"
              + "\n\nFix a signed thing\n")
    made = rc.run_git(["hash-object", "-t", "commit", "-w", "--stdin"], cwd=str(repo), input=signed.encode(),
                      capture_output=True)
    assert made.returncode == 0, made.stderr
    git_out(repo, "update-ref", "HEAD", made.stdout.decode().strip())
    git_out(repo, "config", "log.showSignature", "true")
    text = listing(repo)
    assert "Fix a signed thing" in text and "## Commits: 2 " in text


def test_the_project_index_is_not_rewritten(repo):
    os.utime(repo / "board/decisions/yes.md", (1_000_000_000, 1_000_000_000))
    before = (repo / ".git/index").read_bytes()
    listing(repo, until="2999-01-01")
    assert (repo / ".git/index").read_bytes() == before


def test_long_lists_are_capped_counted_and_can_be_lifted(repo, capsys):
    lanes = "".join("- 2026-03-%02d Lane L%d: built.\n" % (2 + n % 2, n) for n in range(6))
    commit(repo, "2026-03-04", "Fix many", dict({"board/briefs/b-2/lanes.md": "# Lanes\n\n" + lanes},
                                                **{"board/decisions/d%d.md" % n: "# D%d\n" % n for n in range(5)}))
    text = listing(repo, limit=2)
    head = text[:text.index("## Tags")]
    assert "Lane lines 7" in head and "Decisions 6" in head and "KB" in head and "--limit 0" in head
    assert "shown 2 of 7" in text and "shown 2 of 6" in text
    assert "Lane L5:" in text and "Lane L0:" not in text  # the newest lines stay
    assert "board/decisions/yes.md" in text and "board/decisions/d0.md" not in text
    whole = listing(repo, limit=0)
    assert "shown " not in whole and "Lane L0:" in whole and "board/decisions/d0.md" in whole
    assert rc.main([str(repo), "--until", "2026-03-07", "--limit", "2"]) == 0
    assert "shown 2 of 7" in capsys.readouterr().out


def test_a_shallow_clone_is_said_to_be_one(repo, tmp_path):
    clone = tmp_path / "shallow"
    git_out(tmp_path, "clone", "-q", "--depth", "1", repo.as_uri(), str(clone))
    assert "shallow clone" in listing(clone).split("## Not read")[1]
    assert "shallow clone" not in listing(repo)


def test_commits_on_a_detached_head_are_read(repo):
    git_out(repo, "checkout", "-q", "--detach")
    commit(repo, "2026-03-05", "Fix on no branch", {"board/decisions/loose.md": "# Loose\n"})
    assert "Fix on no branch" in listing(repo)


def test_a_history_with_no_commit_is_listed(tmp_path):
    git_out(tmp_path, "init", "-q")
    assert "## Commits: 0 " in listing(tmp_path)


def test_a_record_name_with_a_quote_is_named_once_and_as_it_is(repo):
    blob = git_out(repo, "rev-parse", "HEAD:board/decisions/yes.md")
    git_out(repo, "config", "core.protectNTFS", "false")
    git_out(repo, "update-index", "--add", "--cacheinfo", '100644,%s,board/decisions/q"x.md' % blob)
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.invalid", GIT_COMMITTER_DATE="2026-03-04T12:00:00Z")
    done = rc.run_git(["commit", "-q", "-m", "Quote"], cwd=str(repo), env=env, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    text = listing(repo)
    assert "touched but not in this checkout: board/decisions/q\"x.md\n" in text + "\n"
    assert '\\"' not in text


def test_a_records_branch_that_was_never_fetched_is_said_once(repo):
    commit(repo, "2026-03-04", "Move", {".claude/atrio.json": '{"records": {"branch": "ledger"}}',
                                        "board/decisions/e.md": "# E\n"})
    text = listing(repo)
    assert "origin/ledger is not on this machine" in text and "touched but not in this checkout" not in text


def test_a_period_longer_than_the_calendar_is_refused_in_words(repo, capsys):
    assert rc.main([str(repo), "--days", "9999999"]) == 2
    assert "--days" in capsys.readouterr().err
