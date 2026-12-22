"""Tests for the merge tool's tidy-up of the merged branch (backlog item 87).

After a merge lands, the tool deletes the merged branch on origin, its clean worktrees in the main checkout's
repository and its local ref, each only while it still points at the merged head. A step it cannot take is a
warning that says what was kept, and the exit code stays the merge's own. Each test builds a project in a temp folder
with a local bare remote (test_merge.Fixture); none touches this repository's own origin or checkout.
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import merge as mt  # noqa: E402
import test_merge as tm  # noqa: E402

git = tm.git
BRANCH = "issue/docs"


@pytest.fixture
def fx(tmp_path):
    return tm.Fixture(tmp_path)


def on_origin(fx, branch=BRANCH):
    """The sha origin's branch points at, or None when it is gone."""
    out = git(fx.remote, "for-each-ref", "--format=%(objectname)", "refs/heads/" + branch)
    return out or None


def local_ref(fx, branch=BRANCH):
    out = git(fx.main, "for-each-ref", "--format=%(objectname)", "refs/heads/" + branch)
    return out or None


def lane_path(fx, name="lane"):
    exclude = fx.main / ".git" / "info" / "exclude"  # as a project's .gitignore does
    exclude.parent.mkdir(exist_ok=True)
    exclude.write_text(".worktrees/\n", encoding="utf-8")
    return fx.main / ".worktrees" / name


def worktree_on_branch(fx, tmp_path, name="lane", branch=BRANCH):
    """A linked worktree under the main checkout's .worktrees/ with `branch` at origin's head, as a TL lane has it."""
    path = lane_path(fx, name)
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/heads/%s" % (branch, branch))
    git(fx.main, "worktree", "add", "-q", str(path), branch)
    return path


def merged_ok(proc):
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return proc.stdout + proc.stderr


def tidy(fx, head, capsys, branch=BRANCH):
    """Run only the tidy-up, in this process, as a landed merge does; return what it printed."""
    mt.tidy_merged_branch(str(fx.main), branch, head)
    out = capsys.readouterr()
    return out.out + out.err


# ------------------------------------------------------------------------------------------ a merge that lands


def test_a_merge_deletes_the_branch_on_origin_its_worktree_and_its_local_ref(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    out = merged_ok(fx.run(BRANCH, head))
    assert on_origin(fx) is None, out
    assert not lane.exists() and fx.worktrees() == 1, out
    assert local_ref(fx) is None, out
    assert git(fx.main, "for-each-ref", "refs/remotes/origin/" + BRANCH) == "", "the remote-tracking ref was kept"
    assert "deleted %s on origin" % BRANCH in out and "warning" not in out, out
    # the merge itself is untouched by the tidy-up
    assert git(fx.main, "rev-parse", "HEAD") == fx.origin_main()


def test_a_code_merge_under_a_verdict_deletes_its_branch_too(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/issue-code-%s.md" % head[:8]: tm.verdict_text("issue/code", head)})
    out = merged_ok(fx.run("issue/code", head, brief=None))
    assert on_origin(fx, "issue/code") is None, out


def test_a_refusal_deletes_nothing(fx, tmp_path):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})  # code with no verdict: refused
    lane = worktree_on_branch(fx, tmp_path, branch="issue/code")
    proc = fx.run("issue/code", head)
    assert proc.returncode == mt.EXIT_REFUSED, proc.stdout + proc.stderr
    assert on_origin(fx, "issue/code") == head and lane.exists() and local_ref(fx, "issue/code") == head


def test_a_rejected_push_deletes_nothing(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    race = tmp_path / "racer"
    git(tmp_path, "clone", "-q", str(fx.remote), str(race))
    hook = fx.main / ".git" / "hooks" / "pre-push"
    hook.write_text("#!/bin/sh\nunset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE\ncd '%s' && echo x >> tools/race.py && "
                    "git add -A && git commit -q -m race && git push -q origin HEAD:main\n" % race.as_posix(),
                    encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    proc = fx.run(BRANCH, head)
    assert proc.returncode == mt.EXIT_PUSH_REJECTED, proc.stdout + proc.stderr
    assert on_origin(fx) == head


# ------------------------------------------------------------------------------------------ what is kept, and why


def test_a_branch_that_moved_on_origin_after_the_merged_head_is_kept(fx, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    later = fx.commit({"docs/later.md": "pushed after the merge\n"})
    out = tidy(fx, head, capsys)
    assert on_origin(fx) == later, out
    assert "kept %s on origin: it is at %s, not at the merged head %s" % (BRANCH, later, head) in out


def test_a_delete_origin_refuses_is_a_warning_and_the_local_tidy_up_still_runs(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    # a protected branch: origin refuses any delete under refs/heads/issue/
    hook = fx.remote / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\nwhile read old new ref; do\n  case \"$new\" in 0000000000000000000000000000000000000000)"
                    " echo \"protected: $ref\" >&2; exit 1;; esac\ndone\nexit 0\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    out = merged_ok(fx.run(BRANCH, head))  # the merge's exit code, not the tidy-up's
    assert on_origin(fx) == head, out
    assert "kept %s on origin: the delete was refused" % BRANCH in out and "git push origin --delete" in out, out
    assert not lane.exists() and local_ref(fx) is None, out
    # a re-run retries the delete once origin allows it
    hook.unlink()
    again = merged_ok(fx.run(BRANCH, head))
    assert "already merged" in again and on_origin(fx) is None, again


def test_a_worktree_with_changes_or_untracked_files_is_kept_and_so_is_its_branch(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "docs" / "new.md").write_text("an edit nobody committed\n", encoding="utf-8")
    out = merged_ok(fx.run(BRANCH, head))
    assert lane.exists() and (lane / "docs" / "new.md").read_text(encoding="utf-8") == "an edit nobody committed\n"
    assert local_ref(fx) == head, out
    assert "kept the worktree" in out and "kept the local %s" % BRANCH in out, out
    assert on_origin(fx) is None, out  # origin's copy is the merged head, so it goes
    # an untracked file keeps it too
    git(lane, "checkout", "-q", "--", "docs/new.md")
    (lane / "notes.txt").write_text("untracked\n", encoding="utf-8")
    again = merged_ok(fx.run(BRANCH, head))
    assert lane.exists() and (lane / "notes.txt").exists() and local_ref(fx) == head, again


def test_a_worktree_with_a_commit_after_the_merged_head_is_kept(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "docs" / "more.md").write_text("more\n", encoding="utf-8")
    git(lane, "add", "-A")
    git(lane, "commit", "-qm", "local work after the merge")
    later = git(lane, "rev-parse", "HEAD")
    out = tidy(fx, head, capsys)
    assert lane.exists() and local_ref(fx) == later, out
    assert "kept the worktree" in out and "it is at %s, not at the merged head %s" % (later, head) in out, out


def test_a_locked_worktree_is_kept(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    git(fx.main, "worktree", "lock", str(lane))
    out = tidy(fx, head, capsys)
    assert lane.exists() and local_ref(fx) == head, out
    assert "it is locked" in out, out


def test_a_local_branch_at_another_commit_with_no_worktree_is_kept(fx, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    other = fx.commit({"docs/other.md": "other\n"}, push=False)
    git(fx.main, "fetch", "-q", str(fx.work), "+refs/heads/%s:refs/heads/%s" % (BRANCH, BRANCH))
    assert local_ref(fx) == other
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == other and "kept the local %s: it is at %s" % (BRANCH, other) in out, out


def test_the_main_checkout_on_the_branch_keeps_its_local_ref(fx):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/heads/%s" % (BRANCH, BRANCH))
    git(fx.main, "checkout", "-q", BRANCH)
    proc = fx.run(BRANCH, head)
    out = proc.stdout + proc.stderr
    assert proc.returncode == mt.EXIT_NOT_ADVANCED, out  # off main: the merge's own exit code
    assert git(fx.main, "branch", "--show-current") == BRANCH and local_ref(fx) == head, out
    assert "the main checkout has it checked out" in out and on_origin(fx) is None, out


def test_the_lease_keeps_a_branch_that_moves_between_the_look_and_the_delete(fx, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    real, moved = mt.git, []

    def git_with_a_race(args, cwd, **kw):
        if args[:1] == ["push"] and any(a.startswith("--force-with-lease=") for a in args) and not moved:
            moved.append(fx.commit({"docs/race.md": "pushed between the look and the delete\n"}))
        return real(args, cwd, **kw)
    monkeypatch.setattr(mt, "git", git_with_a_race)
    out = tidy(fx, head, capsys)
    assert moved and on_origin(fx) == moved[0], out
    assert "kept %s on origin: the delete was refused" % BRANCH in out, out


def test_a_rebase_under_way_on_the_branch_keeps_it(fx, tmp_path, capsys):
    # second stage-2 finding: git lists a rebasing worktree as detached, yet the rebase writes the branch at the end
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    fx.records({"docs/new.md": "main's own text\n"})  # main and the lane now conflict on docs/new.md
    git(lane, "fetch", "-q", "origin")
    proc = tm.atrio_paths.run_git(["rebase", "origin/main"], cwd=str(lane), env=dict(os.environ, **tm.IDENT),
                                  capture_output=True)
    assert proc.returncode != 0, "the rebase was meant to stop on a conflict"
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == head and "is under way" in out, out


def test_a_bisect_under_way_on_the_branch_keeps_it(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    git(lane, "bisect", "start")
    git(lane, "checkout", "-q", "--detach", head)
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == head and "is under way" in out, out


def test_a_rebase_with_update_refs_that_will_move_the_branch_keeps_it(fx, tmp_path, capsys):
    # third stage-2 pass: git counts a branch listed in another worktree's rebase-merge/update-refs as checked out
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/heads/%s" % (BRANCH, BRANCH))
    stacked = tmp_path / "stacked"
    git(fx.main, "worktree", "add", "-q", "-b", "issue/stacked", str(stacked), BRANCH)
    (stacked / "docs" / "stacked.md").write_text("stacked\n", encoding="utf-8")
    git(stacked, "add", "-A")
    git(stacked, "commit", "-qm", "stacked work")
    proc = tm.atrio_paths.run_git(["rebase", "--update-refs", "--exec", "false", "HEAD~2"], cwd=str(stacked),
                                  env=dict(os.environ, **tm.IDENT), capture_output=True)
    assert proc.returncode != 0 and (fx.main / ".git" / "worktrees" / "stacked" / "rebase-merge" / "update-refs"
                                     ).is_file(), "the rebase was meant to stop at its failing exec: %s" % proc.stderr
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == head and "is under way" in out, out


def test_a_detached_worktree_whose_folder_is_gone_does_not_stop_the_tidy_up(fx, tmp_path):
    # third stage-2 pass: running git inside a vanished folder raised before git started, and stopped the step
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    stale = tmp_path / "old-scratch"
    git(fx.main, "worktree", "add", "-q", "--detach", str(stale), "HEAD")
    shutil.rmtree(stale)
    out = merged_ok(fx.run(BRANCH, head))
    assert not lane.exists() and local_ref(fx) is None and "stopped" not in out, out


def test_a_rebase_in_a_worktree_whose_folder_was_moved_keeps_the_branch(fx, tmp_path, capsys):
    # final stage-2 check: git reads the rebase state from its own folder, not the worktree's, and still refuses
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    fx.records({"docs/new.md": "main's own text\n"})
    git(lane, "fetch", "-q", "origin")
    proc = tm.atrio_paths.run_git(["rebase", "origin/main"], cwd=str(lane), env=dict(os.environ, **tm.IDENT),
                                  capture_output=True)
    assert proc.returncode != 0, "the rebase was meant to stop on a conflict"
    lane.rename(tmp_path / "lane-moved")
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == head and "is under way" in out, out


def test_a_tracking_ref_that_moved_on_is_kept_when_the_branch_is_gone_on_origin(fx, capsys):
    # second stage-2 finding: a fetched later commit lives only in the tracking ref once origin's branch is deleted
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    later = fx.commit({"docs/later.md": "later\n"})
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (BRANCH, BRANCH))
    git(fx.remote, "update-ref", "-d", "refs/heads/" + BRANCH)  # deleted on origin by hand
    out = tidy(fx, head, capsys)
    assert "no longer on origin" in out, out
    assert git(fx.main, "rev-parse", "refs/remotes/origin/" + BRANCH) == later


# ------------------------------------------------------------------------------------------ re-runs


def test_a_rerun_after_a_merge_finds_the_branch_gone_and_warns_nothing(fx):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    merged_ok(fx.run(BRANCH, head))
    again = merged_ok(fx.run(BRANCH, head))
    assert "already merged" in again and "no longer on origin" in again and "warning" not in again, again


def test_a_lane_cut_at_mains_tip_is_never_taken_for_a_merged_branch(fx, tmp_path):
    # stage-1 review finding: "already merged" holds for any head on main, a fresh lane's or a mistyped one
    tip = fx.origin_main()
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "push", "-q", "origin", "%s:refs/heads/issue/fresh" % tip)
    lane = worktree_on_branch(fx, tmp_path, branch="issue/fresh")
    out = merged_ok(fx.run("issue/fresh", tip))
    assert "already merged" in out and "left as it is" in out, out
    assert on_origin(fx, "issue/fresh") == tip and lane.exists() and local_ref(fx, "issue/fresh") == tip, out


def test_merged_by_this_tool_needs_this_branch_at_this_head_as_a_second_parent(fx):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    seed = fx.origin_main()
    merged_ok(fx.run(BRANCH, head))
    tip = fx.origin_main()
    repo = str(fx.main)
    assert mt.merged_by_this_tool(repo, BRANCH, head, tip) is True
    assert mt.merged_by_this_tool(repo, "issue/other", head, tip) is False  # the same head, another branch's name
    assert mt.merged_by_this_tool(repo, BRANCH, seed, tip) is False  # on main's own line
    assert mt.merged_by_this_tool(repo, BRANCH, tip, tip) is False
    assert mt.merged_by_this_tool(repo, BRANCH, "0" * 40, tip) is False  # a git error answers False


def test_a_lane_stacked_on_a_merged_lane_is_not_taken_for_merged(fx, tmp_path):
    # stage-2 finding: a lane cut at another lane's head, with no commit of its own, has a head that is in main
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.work, "push", "-q", "origin", "%s:refs/heads/issue/stacked" % head)
    lane = worktree_on_branch(fx, tmp_path, branch="issue/stacked")
    merged_ok(fx.run(BRANCH, head))
    out = merged_ok(fx.run("issue/stacked", head))
    assert "already merged" in out and "left as it is" in out, out
    assert on_origin(fx, "issue/stacked") == head and lane.exists() and local_ref(fx, "issue/stacked") == head, out


def test_a_merge_made_outside_the_tool_is_left_to_its_owner(fx):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.main, "fetch", "-q", "origin")
    git(fx.main, "merge", "-q", "--no-ff", "-m", "merged on a host", "origin/" + BRANCH)
    git(fx.main, "push", "-q", "origin", "HEAD:main")
    out = merged_ok(fx.run(BRANCH, head))
    assert "already merged" in out and "left as it is" in out and on_origin(fx) == head, out


def test_a_failure_while_looking_for_the_merge_keeps_the_exit_code(fx, monkeypatch, capsys):
    # stage-2 finding: the look on the re-run path ran outside the tidy-up's guard, so a git error became exit 1
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    merged_ok(fx.run(BRANCH, head))
    git(fx.main, "push", "-q", "origin", "%s:refs/heads/%s" % (head, BRANCH))  # back on origin, to be tidied again

    def broken(*_args, **_kw):
        raise mt.GitError("injected")
    monkeypatch.setattr(mt, "merged_by_this_tool", broken)
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    code = mt.main([BRANCH, head, "--repo", str(fx.main), "--brief", tm.BRIEF])
    out = capsys.readouterr()
    assert code == mt.EXIT_OK, out.out + out.err
    assert "the tidy-up of %s stopped: injected" % BRANCH in out.err and on_origin(fx) == head


def test_a_failure_inside_a_step_is_a_warning_and_the_next_step_runs(fx, tmp_path, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    real = mt.git

    def git_without_ls_remote(args, cwd, **kw):
        if args[:1] == ["ls-remote"]:
            raise OSError("injected")
        return real(args, cwd, **kw)
    monkeypatch.setattr(mt, "git", git_without_ls_remote)
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(mt, "run_required_check", lambda path, *_a: "1 passed in 0.01s")
    code = mt.main([BRANCH, head, "--repo", str(fx.main), "--brief", tm.BRIEF])
    out = capsys.readouterr()
    assert code == mt.EXIT_OK, out.out + out.err
    assert "the tidy-up of %s stopped: injected" % BRANCH in out.err
    assert on_origin(fx) == head and not lane.exists() and local_ref(fx) is None


def test_a_worktree_git_drops_but_cannot_delete_whole_is_reported_as_partly_removed(fx, tmp_path, monkeypatch,
                                                                                      capsys):
    # stage-2 finding: git drops the entry even when it could not delete the whole folder (a file open on Windows)
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    real = mt.git

    def remove_then_fail(args, cwd, **kw):
        proc = real(args, cwd, **kw)
        if args[:2] == ["worktree", "remove"]:
            (Path(args[2])).mkdir(exist_ok=True)
            (Path(args[2]) / "held-open.txt").write_text("x\n", encoding="utf-8")
            return type(proc)(proc.args, 255, b"", b"error: failed to delete 'held-open.txt': Permission denied")
        return proc
    monkeypatch.setattr(mt, "git", remove_then_fail)
    out = tidy(fx, head, capsys)
    assert "partly removed the worktree" in out and "delete the folder by hand" in out, out
    assert "kept the local" not in out and local_ref(fx) is None, out
    assert fx.worktrees() == 1 and (lane / "held-open.txt").exists()


def test_ignored_files_go_with_a_clean_worktree(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "notes.local").write_text("ignored by the seed's .gitignore\n", encoding="utf-8")
    out = merged_ok(fx.run(BRANCH, head))
    assert not lane.exists(), out


def test_the_local_branchs_upstream_lines_go_with_it(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    worktree_on_branch(fx, tmp_path)
    git(fx.main, "branch", "-q", "--set-upstream-to", "origin/" + BRANCH, BRANCH)
    assert "branch.%s.remote" % BRANCH in git(fx.main, "config", "--local", "--list")
    merged_ok(fx.run(BRANCH, head))
    assert "branch.%s." % BRANCH not in git(fx.main, "config", "--local", "--list")


def test_a_board_only_re_merge_tidies_too(fx, monkeypatch, capsys):
    run, head, seen = tm.moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    out = capsys.readouterr().out
    assert seen["moved"] != seen["tested"] and on_origin(fx, "issue/tree") is None, out
    assert "deleted issue/tree on origin" in out, out


def test_a_tidy_up_that_cannot_reach_origin_warns_and_still_tidies_here(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    git(fx.main, "remote", "set-url", "origin", str(tmp_path / "gone.git"))
    out = tidy(fx, head, capsys)
    assert "kept %s on origin: could not read it there" % BRANCH in out, out
    assert not lane.exists() and local_ref(fx) is None, out


def test_branch_worktrees_reads_the_porcelain_listing(fx, tmp_path):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    git(fx.main, "worktree", "add", "-q", "--detach", str(tmp_path / "detached"), head)
    main_holds, holders = mt.branch_worktrees(str(fx.main), BRANCH)
    assert main_holds is False
    assert [(Path(p).resolve(), sha, locked) for p, sha, locked in holders] == [(lane.resolve(), head, False)]
    assert mt.branch_worktrees(str(fx.main), "issue/none") == (False, [])


# ------------------------------------------------------------------------------------- whose worktree, and in use


def renames(monkeypatch, fail=None):
    """Record the tool's renames; the call numbered `fail` (from 1) is refused."""
    real, calls = os.rename, []

    def rename(old, new):
        calls.append((str(old), str(new)))
        if len(calls) == fail:
            raise PermissionError("injected")
        real(old, new)
    monkeypatch.setattr(mt.os, "rename", rename)
    return calls


def test_a_worktree_outside_dot_worktrees_is_somebodys_own(fx, tmp_path, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    own = tmp_path / "elsewhere"
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/heads/%s" % (BRANCH, BRANCH))
    git(fx.main, "worktree", "add", "-q", str(own), BRANCH)
    calls = renames(monkeypatch)
    out = tidy(fx, head, capsys)
    assert own.is_dir() and local_ref(fx) == head and calls == [], out
    assert "it is not under the main checkout's .worktrees/" in out and "kept the local" in out, out


@pytest.mark.skipif(sys.platform != "win32", reason="only Windows refuses to rename a folder in use")
@pytest.mark.parametrize("hold", ["", "f = open('docs/new.md'); "], ids=["a process inside", "a file open"])
def test_a_worktree_in_use_loses_nothing(fx, tmp_path, capsys, hold):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "run.local").write_text("ignored result\n", encoding="utf-8")
    before = sorted(str(p.relative_to(lane)) for p in lane.rglob("*"))
    code = "import time; %sprint('up', flush=True); time.sleep(120)" % hold
    child = subprocess.Popen([sys.executable, "-c", code], cwd=str(lane), stdout=subprocess.PIPE)
    try:
        assert child.stdout.readline().strip() == b"up"
        out = tidy(fx, head, capsys)
        assert sorted(str(p.relative_to(lane)) for p in lane.rglob("*")) == before, out
        assert local_ref(fx) == head and fx.worktrees() == 2 and "it is in use" in out, out
    finally:
        child.kill()
        child.wait()
        child.stdout.close()


def test_a_folder_that_cannot_be_renamed_stays_with_its_branch(fx, tmp_path, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    renames(monkeypatch, fail=1)
    out = tidy(fx, head, capsys)
    assert (lane / "docs" / "new.md").is_file() and local_ref(fx) == head and "it is in use" in out, out


def test_a_rename_that_cannot_be_undone_says_where_the_folder_is(fx, tmp_path, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    calls = renames(monkeypatch, fail=2)
    out = tidy(fx, head, capsys)
    was, now = calls[0]
    assert os.path.isfile(os.path.join(now, "docs", "new.md")) and not lane.exists(), out
    assert "could not rename it back" in out and "the folder %s is now at %s;" % (was, now) in out, out
    assert local_ref(fx) == head and "removed the worktree" not in out, out


def test_something_in_the_way_of_the_rename_is_not_replaced(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    other = lane_path(fx, "lane.atrio-in-use")
    other.mkdir()
    out = tidy(fx, head, capsys)
    assert lane.is_dir() and other.is_dir() and local_ref(fx) == head and "is in the way" in out, out


@pytest.mark.parametrize("why", ["changes", "locked", "moved on"])
def test_a_worktree_kept_for_another_reason_is_never_renamed(fx, tmp_path, monkeypatch, capsys, why):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    if why == "changes":
        (lane / "notes.txt").write_text("untracked\n", encoding="utf-8")
    elif why == "locked":
        git(fx.main, "worktree", "lock", str(lane))
    else:
        git(lane, "commit", "-q", "--allow-empty", "-m", "later")
    calls = renames(monkeypatch)
    out = tidy(fx, head, capsys)
    assert calls == [] and lane.is_dir() and "kept the worktree" in out, out


def test_untracked_files_hidden_by_the_users_config_still_keep_the_worktree(fx, tmp_path, capsys):
    # `git worktree remove` asks `git status`, which status.showUntrackedFiles=no makes blind to them
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    git(fx.main, "config", "status.showUntrackedFiles", "no")
    (lane / "notes.txt").write_text("untracked\n", encoding="utf-8")
    out = tidy(fx, head, capsys)
    assert (lane / "notes.txt").exists() and local_ref(fx) == head and "changes or untracked" in out, out


def test_a_worktree_with_a_checked_out_submodule_is_kept_without_a_rename(fx, tmp_path, monkeypatch, capsys):
    seed = fx.origin_main()
    fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.work, "update-index", "--add", "--cacheinfo", "160000,%s,sub" % seed)
    git(fx.work, "commit", "-qm", "a submodule")
    head = git(fx.work, "rev-parse", "HEAD")
    git(fx.work, "push", "-q", "origin", "HEAD:refs/heads/" + BRANCH)
    lane = worktree_on_branch(fx, tmp_path)
    git(tmp_path, "clone", "-q", str(fx.remote), str(lane / "sub"))
    git(lane / "sub", "checkout", "-q", seed)
    calls = renames(monkeypatch)
    out = tidy(fx, head, capsys)
    assert calls == [] and lane.is_dir() and "submodule" in out, out


def test_a_worktree_moved_by_hand_keeps_its_entry_and_its_branch(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "docs" / "new.md").write_text("uncommitted\n", encoding="utf-8")
    lane.rename(tmp_path / "lane-moved")
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == head and fx.worktrees() == 2, out
    assert "its folder is not there" in out and "removed the worktree" not in out, out


def test_a_name_in_another_letter_case_keeps_a_checked_out_branch(fx, tmp_path, capsys):
    # Windows has one ref file for both, so a --local-branch run can hand the tidy-up such a name
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    (lane / "docs" / "new.md").write_text("uncommitted\n", encoding="utf-8")
    out = tidy(fx, head, capsys, branch="issue/DOCS")
    assert local_ref(fx) == head and "kept the worktree" in out, out
    assert [Path(p).resolve() for p, _sha, _locked in mt.branch_worktrees(str(fx.main), "issue/DOCS")[1]] == [
        lane.resolve()]
    git(lane, "checkout", "-q", "--", "docs/new.md")
    git(lane, "bisect", "start")
    assert mt.busy_on_branch(str(fx.main), "issue/DOCS"), "a bisect under the other case was not seen"


def test_the_removal_names_the_ignored_files_it_took(fx, tmp_path, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    lane = worktree_on_branch(fx, tmp_path)
    for name in "abcd":
        (lane / (name + ".local")).write_text("ignored\n", encoding="utf-8")
    out = tidy(fx, head, capsys)
    assert not lane.exists(), out
    assert "its 4 ignored files or folders went with it: a.local, b.local, c.local, ..." in out, out


# ----------------------------------------------------------------------------- what is pushed, and the local ref


def test_the_delete_on_origin_publishes_no_tag(fx, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.main, "config", "push.followTags", "true")
    git(fx.main, "tag", "-a", "v9-private", "-m", "not published", "HEAD")
    out = tidy(fx, head, capsys)
    assert on_origin(fx) is None and git(fx.remote, "tag", "--list") == "", out


def test_a_commit_made_between_the_look_and_the_local_delete_keeps_the_branch(fx, monkeypatch, capsys):
    head = fx.branch(BRANCH, {"docs/new.md": "new\n"})
    git(fx.main, "fetch", "-q", "origin", "+refs/heads/%s:refs/heads/%s" % (BRANCH, BRANCH))
    later = fx.commit({"docs/race.md": "committed during the run\n"}, push=False)
    git(fx.main, "fetch", "-q", str(fx.work), "refs/heads/" + BRANCH)
    real = mt.git

    def git_with_a_race(args, cwd, **kw):
        if args[:3] == ["update-ref", "-d", "refs/heads/" + BRANCH]:
            git(fx.main, "update-ref", "refs/heads/" + BRANCH, later)
        return real(args, cwd, **kw)
    monkeypatch.setattr(mt, "git", git_with_a_race)
    out = tidy(fx, head, capsys)
    assert local_ref(fx) == later and "kept the local %s" % BRANCH in out, out


# ------------------------------------------------------------------------------------------ --local-branch


def test_a_local_branch_run_tidies_here_and_never_names_the_branch_to_origin(fx):
    head = tm.private_branch(fx, BRANCH, {"docs/new.md": "new\n"})
    lane = lane_path(fx)
    git(fx.main, "worktree", "add", "-q", str(lane), BRANCH)
    out = merged_ok(fx.run(BRANCH, head, extra=tm.LOCAL))
    assert not lane.exists() and local_ref(fx) is None and tm.origin_refs(fx) == ["refs/heads/main"], out
    origin_words = ("no longer on origin", "%s on origin" % BRANCH, "warning")
    assert not any(word in out for word in origin_words), out
    again = merged_ok(fx.run(BRANCH, head, extra=tm.LOCAL))
    assert "already merged" in again and not any(word in again for word in origin_words), again
    # a branch of that name that origin gets later is not this run's: the origin step is skipped whole, and a re-run
    # without the option reads from the merge commit that the branch was never on origin
    git(fx.main, "push", "-q", "origin", "%s:refs/heads/%s" % (head, BRANCH))
    for extra in (tm.LOCAL, ()):
        later = merged_ok(fx.run(BRANCH, head, extra=extra))
        assert on_origin(fx) == head and not any(word in later for word in origin_words), later


def test_a_local_branch_merged_again_after_a_board_only_move_skips_origin(fx, monkeypatch, capsys):
    _head, run = tm.local_moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    out = capsys.readouterr()
    assert "no longer on origin" not in out.out + out.err and local_ref(fx, "issue/private") is None, out.out
