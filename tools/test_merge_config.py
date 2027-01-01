"""Tests for the merge tool's three config keys (brief atrio-20261214-1, lane 1a; the CTO's rulings -1/cto/2 and /3).

An adopting project sets the integration branch, the required check's command and where the records live, each in
`.claude/atrio.json`; with none of the keys the tool keeps this repository's shape. Each shape below is a project of
its own, built from invented names in a temp folder with a local bare remote, and each gets a refusal and a merge.
None touches this repository's own origin; one test reads this repository's own config, and nothing else of it.
"""
import json
import os
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_paths  # noqa: E402
import merge as mt  # noqa: E402
import test_atrio_tasks as tickets  # noqa: E402  (made-up tickets and seats)
import test_merge as tm  # noqa: E402  (its helpers; importing the module collects none of its tests here)
import test_record_review as readers  # noqa: E402  (a made-up reader's transcript)

git, verdict_text, go_text, Fixture, REAL_CONFIG = tm.git, tm.verdict_text, tm.go_text, tm.Fixture, tm.REAL_CONFIG
BRIEF = tm.BRIEF
COPY = ".claude/atrio/tools/"  # where /atrio puts the copy in an adopting project
SESSION_HOOK = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/.claude/atrio/tools/atrio_guard.py" session || exit 2'
RECORDS_BRANCH = "atrio-records"
OWN_CHECK = ["{python}", "checks/run_checks.py"]
OWN_CHECK_TEXT = """import pathlib
import sys

if pathlib.Path("checks", "BROKEN").exists():
    print("project check failed: checks/BROKEN is present")
    sys.exit(1)
print("all 3 project checks ok")
"""


def adopter(root, base="main", **keys):
    """A project shaped as /atrio leaves one: the copy in `.claude/atrio/tools/`, the settings hook naming it, its
    own record folder `ops/` (docs-class), and `keys` set in its config."""
    config = json.loads(json.dumps(REAL_CONFIG))
    config["paths"]["docs"] = config["paths"]["docs"] + ["ops/**"]
    config["integration_branch"] = base
    config.update(keys)
    settings = {"hooks": {"PreToolUse": [{"matcher": "*", "hooks": [
        {"type": "command", "command": SESSION_HOOK, "shell": "bash", "onFailure": "block"}]}]}}
    seed = {COPY + "atrio_guard.py": (TOOLS / "atrio_guard.py").read_text(encoding="utf-8"),
            COPY + "atrio_paths.py": (TOOLS / "atrio_paths.py").read_text(encoding="utf-8"),
            ".claude/settings.json": json.dumps(settings, indent=2) + "\n",
            "checks/run_checks.py": OWN_CHECK_TEXT,
            "ops/reviews/README.md": "records\n", "ops/decisions/README.md": "records\n"}
    return Fixture(root, config=config, base=base, seed=seed)


class Records:
    """Records on a branch of their own, written in a worktree of their own (a second checkout), and pushed."""

    def __init__(self, fx, name=RECORDS_BRANCH):
        self.fx, self.name = fx, name
        self.path = fx.root / "records-worktree"
        git(fx.work, "fetch", "-q", "origin")
        git(fx.work, "worktree", "add", "-q", "-b", name, str(self.path), "origin/" + fx.base)
        self.write({"ops/reviews/README.md": "the records branch\n"})

    def write(self, files):
        for path, text in files.items():
            Fixture.put(self.path, path, text)
        git(self.path, "add", "-A")
        git(self.path, "commit", "-q", "-m", "records")
        git(self.path, "push", "-q", "origin", "HEAD:refs/heads/" + self.name)
        return self.tip()

    def remove(self, *paths):
        git(self.path, "rm", "-q", *paths)
        git(self.path, "commit", "-q", "-m", "withdrawn")
        git(self.path, "push", "-q", "origin", "HEAD:refs/heads/" + self.name)
        return self.tip()

    def tip(self):
        return git(self.fx.remote, "rev-parse", "refs/heads/" + self.name)


def merged(fx, branch, head, brief=BRIEF):
    """Run the tool as a program; it must merge and advance the main checkout. Returns the merge commit's message."""
    before = fx.origin_main()
    proc = fx.run(branch, head, brief)
    out = proc.stdout + proc.stderr
    assert proc.returncode == mt.EXIT_OK, out
    after = fx.origin_main()
    assert after != before and git(fx.main, "rev-parse", "HEAD") == after, out
    assert fx.worktrees() == 1
    return git(fx.remote, "log", "-1", "--format=%B", after)


# --------------------------------------------------------------------------- this repository keeps today's shape

def test_this_repositorys_own_config_has_none_of_the_new_keys_and_keeps_todays_shape():
    config = atrio_paths.load_config(str(TOOLS.parent / ".claude" / "atrio.json"))
    assert "required_check" not in config and "records" not in config
    assert mt.merge_settings(config) == mt.Settings("main", mt.DEFAULT_CHECK, None, "board")
    # today's fixed values, spelled out: the suite with the tool's interpreter, main, board/reviews and board/decisions
    assert mt.DEFAULT_CHECK == ["{python}", "-m", "pytest", "skills", "tools", "-q", "-p", "no:cacheprovider"]
    assert atrio_paths.record_folders(config) == ["board/reviews/**", "board/decisions/**"]
    assert mt.main_only_patterns(config) == ["board/**"] + [p for p in config.get("main_only", [])
                                                            if p != "board/**"]
    assert mt.local_integration_branch(str(TOOLS.parent)) == "main"


def test_with_no_key_the_tool_runs_the_built_in_suite_and_needs_its_passed_line(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(mt, "_pytest", lambda path, extra: calls.append(extra) or (0, ["5 passed in 0.1s"]))
    monkeypatch.setattr(mt, "_own_check", lambda *a: pytest.fail("a project's own command ran"))
    assert mt.run_required_check(str(tmp_path)) == "5 passed in 0.1s"
    assert mt.run_required_check(str(tmp_path), list(mt.DEFAULT_CHECK)) == "5 passed in 0.1s"
    assert calls == [[], []]
    monkeypatch.setattr(mt, "_pytest", lambda path, extra: (0, ["all good"]))  # exit 0 is not enough for the suite
    with pytest.raises(mt.Refusal):
        mt.run_required_check(str(tmp_path))


# ------------------------------------------------------------------------------------- the keys, read and refused

@pytest.mark.parametrize("keys,needle", [
    ({"integration_branch": "issue/x"}, "integration_branch must be"),
    ({"integration_branch": "a..b"}, "integration_branch must be"),
    ({"integration_branch": 3}, "integration_branch must be"),
    ({"required_check": []}, "required_check must be"),
    ({"required_check": "pytest"}, "required_check must be"),
    ({"required_check": ["run", ""]}, "required_check must be"),
    ({"required_check": ["run", "{python}"]}, "required_check must be"),
    ({"records": {"branch": "MAIN", "path": "ops"}}, "neither the integration branch"),
    ({"records": {"branch": "issue/records", "path": "ops"}}, "neither the integration branch"),
    ({"records": {"path": "ops/../x"}}, "records.path"),
    ({"records": {"path": "ops", "extra": 1}}, "records must be"),
    ({"records": {"path": "src"}}, "must be docs-class, and src/reviews/ classes as code"),
], ids=["issue-branch", "dots", "not-text", "empty-check", "check-as-text", "empty-word", "python-later",
        "records-on-the-integration-branch", "records-on-an-issue-branch", "records-dots", "records-extra-key",
        "records-not-docs"])
def test_a_malformed_key_refuses(keys, needle):
    config = json.loads(json.dumps(REAL_CONFIG))
    config.update(keys)
    with pytest.raises(mt.Refusal) as caught:
        mt.merge_settings(config)
    assert needle in str(caught.value), str(caught.value)


def test_the_records_folder_is_main_only_only_where_the_records_live_on_the_integration_branch():
    config = json.loads(json.dumps(REAL_CONFIG))
    config["paths"]["docs"] = config["paths"]["docs"] + ["ops/**"]
    config["records"] = {"path": "ops"}
    assert mt.main_only_patterns(config)[-1] == "ops/**" and mt.main_only_hit("OPS/reviews/v.md", config)
    config["records"] = {"branch": RECORDS_BRANCH, "path": "ops"}
    assert "ops/**" not in mt.main_only_patterns(config) and mt.main_only_hit("board/x.md", config)


def test_a_branch_that_carries_a_record_into_the_records_folder_is_refused(tmp_path):
    fx = adopter(tmp_path, records={"path": "ops"})
    head = fx.branch("issue/self-approved", {"ops/reviews/v.md": "a verdict the branch brings with it\n"})
    tm.refused(fx.run("issue/self-approved", head), fx, fx.origin_main(), "'ops/reviews/v.md' is main-only",
               "directly on the integration branch")


@pytest.mark.parametrize("name", ["atrio_guard.py", "atrio_paths.py", "merge.py", "premerge.py", "atrio_check.py",
                                  "atrio_asks.py", "atrio_log.py"])
def test_each_file_of_the_copy_stays_inside_the_allowed_text(name):
    # /atrio copies these seven into .claude/atrio/tools/, a governing place, so the merge tool holds them to the
    # allowed text in every adopting project: one character outside it would refuse every merge there
    text = (TOOLS / name).read_text(encoding="utf-8")
    assert mt.disallowed_characters(text, mt.allowed_text({})) == []


# ------------------------------------------------------------------------- shape 1: another integration branch

@pytest.fixture
def trunk(tmp_path):
    return adopter(tmp_path, base="trunk", records={"path": "ops"})


def test_another_integration_branch_refuses_with_no_verdict_and_merges_with_one(trunk):
    head = trunk.branch("issue/code", {"src/thing.py": "X = 1\n"})
    before = trunk.origin_main()
    tm.refused(trunk.run("issue/code", head), trunk, before, "must be in ops/reviews on origin/trunk")
    trunk.records({"board/reviews/v.md": verdict_text("issue/code", head)})  # the wrong folder for this project
    tm.refused(trunk.run("issue/code", head), trunk, trunk.origin_main(), "no verdict names issue/code")
    trunk.records({"ops/reviews/v.md": verdict_text("issue/code", head)})
    message = merged(trunk, "issue/code", head)
    assert "Verdict: ops/reviews/v.md" in message and "Records:" not in message, message
    assert git(trunk.main, "branch", "--show-current") == "trunk"


def test_a_config_on_origin_that_names_another_integration_branch_is_refused(trunk):
    config = json.loads((trunk.main / ".claude" / "atrio.json").read_text(encoding="utf-8"))
    config["integration_branch"] = "main"
    trunk.records({".claude/atrio.json": json.dumps(config)})  # origin's config now disagrees with the checkout's
    git(trunk.main, "reset", "-q", "--hard", "HEAD~1")  # the main checkout keeps its own: trunk
    head = trunk.branch("issue/docs", {"docs/new.md": "new\n"})
    tm.refused(trunk.run("issue/docs", head), trunk, trunk.origin_main(),
               "on origin/trunk names the integration branch 'main', and the main checkout's config names trunk")


# ------------------------------------------------------------------------ shape 2: the project's own check command

@pytest.fixture
def own(tmp_path):
    # the built-in suite would fail here, so a merge proves the project's own command ran instead
    return adopter(tmp_path, required_check=OWN_CHECK, records={"path": "ops"})


def test_the_projects_own_check_refuses_on_a_fail_and_merges_on_a_pass(own):
    Fixture.put(own.main, "tools/test_would_fail.py", "def test_fails():\n    assert False\n")
    own.records({})
    broken = own.branch("issue/broken", {"src/thing.py": "X = 1\n", "checks/BROKEN": "x\n"})
    own.records({"ops/reviews/broken.md": verdict_text("issue/broken", broken)})
    tm.refused(own.run("issue/broken", broken), own, own.origin_main(), "the required check failed",
               "project check failed: checks/BROKEN is present")
    head = own.branch("issue/code", {"src/thing.py": "X = 1\n"})
    tm.refused(own.run("issue/code", head), own, own.origin_main(), "no verdict names issue/code")
    own.records({"ops/reviews/v.md": verdict_text("issue/code", head)})
    message = merged(own, "issue/code", head)
    assert "Required check: all 3 project checks ok" in message, message


def test_a_check_command_that_cannot_start_is_refused(tmp_path):
    fx = adopter(tmp_path, required_check=["no-such-program-anywhere"])
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "the required check", "could not start")


NOT_RUN_AGAIN = "Tests that read the board: not run again (the project's own check has no mark for them)"
PASSED = "all 3 project checks ok"


def no_pytest(monkeypatch):
    """A project with a command of its own may have no pytest, so the tool must not start it."""
    monkeypatch.setattr(mt, "_pytest", lambda *_args: pytest.fail("pytest was started"))


def test_the_board_is_pushed_while_the_projects_own_command_runs_and_the_merge_goes_in(tmp_path, monkeypatch, capsys):
    """The command is a real one, and it pushes to the board itself. It runs once."""
    script, runs = tmp_path / "check.py", tmp_path / "runs"
    fx = adopter(tmp_path / "project", required_check=["{python}", str(script)])
    script.write_text("""import pathlib, subprocess
with open(%r, "a") as handle:
    handle.write("run\\n")
work = %r
pathlib.Path(work, "board", "state.md").write_text("moved on the board only\\n")
for args in (["add", "board/state.md"], ["commit", "-qm", "board"], ["push", "-q", "origin", "HEAD:main"]):
    subprocess.run(["git", "-C", work] + args, check=True)
print("all 3 project checks ok")
""" % (str(runs), str(fx.work)), encoding="utf-8")
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    no_pytest(monkeypatch)
    head = fx.branch("issue/tree", {"docs/new.md": "new\n"})
    git(fx.work, "switch", "-q", "-C", "board-work", "origin/main")
    tested = fx.origin_main()
    assert mt.merge(str(fx.main), "issue/tree", head, BRIEF) == mt.EXIT_OK, capsys.readouterr().out
    assert runs.read_text() == "run\n"
    merged = fx.origin_main()
    new = git(fx.remote, "rev-parse", merged + "^1")
    assert new != tested and git(fx.remote, "rev-parse", new + "^") == tested
    assert git(fx.remote, "show", merged + ":board/state.md") == "moved on the board only"
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    for line in ("Required check: " + PASSED, "Tested base: " + tested, "Base: " + new, NOT_RUN_AGAIN):
        assert line in message, message
    assert "every check but the required one ran again on it" in message and "Marked tests" not in message, message
    assert NOT_RUN_AGAIN in capsys.readouterr().out and fx.worktrees() == 1


@pytest.mark.parametrize("files, named", [
    ({"src/thing.py": "X = 2\n"}, "src/thing.py"), ({"docs/page.md": "new\n"}, "docs/page.md"),
    ({"board/state/tl.md": "moved\n", "src/thing.py": "X = 2\n"}, "src/thing.py")],
    ids=["code", "docs", "the board and code"])
def test_any_other_move_still_stops_it_with_the_projects_own_check(tmp_path, monkeypatch, capsys, files, named):
    fx, runs = adopter(tmp_path, required_check=OWN_CHECK), []

    def check(path):
        fx.records(files)
        runs.append(fx.origin_main())
        return PASSED
    no_pytest(monkeypatch)
    _head, run = tm.in_process_merge(fx, monkeypatch, check)
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "not merged again on the new base" in out and named in out and "it runs the full check" in out, out
    assert "pull requests only" not in out  # a race that was lost is no branch that takes no push
    assert [fx.origin_main()] == runs and fx.worktrees() == 1


def test_a_second_result_that_differs_in_more_is_not_pushed_with_the_projects_own_check(tmp_path, monkeypatch, capsys):
    fx, real, bases, moved = adopter(tmp_path, required_check=OWN_CHECK), mt.build, [], []

    def sneaky(repo, base, branch, head, brief, scratch, *rest):
        built = real(repo, base, branch, head, brief, scratch, *rest)
        bases.append(base)
        if len(bases) == 2:  # one more file than the board's move explains
            Fixture.put(scratch.path, "docs/sneak.md", "sneaked\n")
            git(scratch.path, "add", "docs/sneak.md")
            built = built._replace(tree=git(scratch.path, "write-tree"))
        return built

    def check(path):
        fx.records({"board/state/tl.md": "moved\n"})
        moved.append(fx.origin_main())
        return PASSED
    monkeypatch.setattr(mt, "build", sneaky)
    no_pytest(monkeypatch)
    _head, run = tm.in_process_merge(fx, monkeypatch, check)
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "differs from the tested one" in out and "docs/sneak.md" in out, out
    assert [fx.origin_main()] == moved and len(bases) == 2


def test_the_ceos_page_at_the_root_is_the_board_too(tmp_path, monkeypatch, capsys):
    """`roles` names a BOARD.md at the project's root in main_only, so a push of it costs no merge either."""
    paths = dict(REAL_CONFIG["paths"], docs=REAL_CONFIG["paths"]["docs"] + ["ops/**", "BOARD.md"])
    fx = adopter(tmp_path, required_check=OWN_CHECK, paths=paths, main_only=["board/**", "BOARD.md"])

    def check(path):
        fx.records({"BOARD.md": "What waits for you.\n"})
        return PASSED
    no_pytest(monkeypatch)
    _head, run = tm.in_process_merge(fx, monkeypatch, check)
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    assert git(fx.remote, "show", fx.origin_main() + ":BOARD.md") == "What waits for you."


def test_a_verdict_withdrawn_while_the_projects_own_check_runs_stops_the_merge(tmp_path, monkeypatch):
    fx, moved = adopter(tmp_path, required_check=OWN_CHECK), []

    def check(path):
        fx.records({"board/reviews/v.md": verdict_text("issue/tree", head, "FAIL", must_fix=[1])})
        moved.append(fx.origin_main())
        return PASSED
    no_pytest(monkeypatch)
    head, run = tm.in_process_merge(fx, monkeypatch, check, files={"src/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/tree", head)})
    with pytest.raises(mt.Refusal) as caught:
        run()
    assert "the checks run again on the new base refuse the merge" in str(caught.value), caught.value
    assert [fx.origin_main()] == moved


def refuse_pushes_to(fx, branch):
    """From here on the remote takes no push to `branch`, as one that takes pull requests only."""
    hook = fx.remote / "hooks" / "update"
    hook.write_text('#!/bin/sh\n[ "$1" != "refs/heads/%s" ] || { echo "%s takes pull requests only" >&2; exit 1; }\n'
                    % (branch, branch), encoding="utf-8", newline="\n")
    hook.chmod(0o755)


def test_a_push_that_a_protected_branch_refuses_names_the_way_out(tmp_path, monkeypatch, capsys):
    fx = adopter(tmp_path, required_check=OWN_CHECK)
    _head, run = tm.in_process_merge(fx, monkeypatch, lambda path: "all 3 project checks ok")
    refuse_pushes_to(fx, "main")
    before = git(fx.remote, "for-each-ref")
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "did not move" in out and "name another one in integration_branch" in out, out
    assert "Re-run the same command" not in out, out
    assert git(fx.remote, "for-each-ref") == before and fx.worktrees() == 1


@pytest.fixture
def beside_main(tmp_path, monkeypatch, capsys):
    """A project whose `main` takes pull requests only and whose roles work on `work`, made from it. Two full tickets
    wait; this window holds the seat tl."""
    made = adopter(tmp_path / "made", base="work", required_check=OWN_CHECK)
    git(made.main, "push", "-q", "origin", "work:main")
    here = readers.World((made, None), tmp_path / "here")
    fx = here.fx
    refuse_pushes_to(fx, "main")
    (fx.main / ".git" / "info" / "exclude").write_text(".claude/atrio/seats/\n", encoding="utf-8")
    here.desk = tickets.World(fx.main)
    here.desk.put("TE-1/TE-1.md", tickets.epic(tasks="[T-1, T-2]"))
    for tid in ("T-1", "T-2"):
        here.desk.put("TE-1/%s.md" % tid, tickets.full(tid, area="[src/%s.py]" % tid))
    tickets.seat(here.desk, "tl", "A")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "A")
    fx.records({})

    def one_task(tid, agent):
        """From the ticket to the merge, as the Team Lead goes: taken, built, read, recorded, merged, told."""
        branch = "issue/" + tid
        tickets.done(here.desk, capsys, "take", tid)
        fx.records({})
        head = fx.branch(branch, {"src/%s.py" % tid: "X = 1\n"})
        git(fx.main, "fetch", "-q", "origin")  # built in the other clone here, in a worktree in a project
        here.reader(here.answer(head, branch=branch, brief=tid), agent=agent)
        recorded = here.run(agent)
        assert recorded.returncode == 0, recorded.stdout + recorded.stderr
        fx.records({})
        merged(fx, branch, head, tid)
        tickets.done(here.desk, capsys, "built", tid, "--went", "1x1")
        fx.records({})
        return head
    here.one_task = one_task
    here.tip = lambda branch: git(fx.remote, "rev-parse", "refs/heads/" + branch)
    return here


def on_the_host(here, *parents):
    """`main` moves on the host, where the hook has no say: a commit with the tree of `work` and these parents."""
    tree = here.tip("work") + "^{tree}"
    lines = [word for parent in parents for word in ("-p", parent)]
    commit = git(here.fx.remote, "-c", "user.name=p", "-c", "user.email=p@example.invalid", "commit-tree", tree,
                 *lines, "-m", "a pull request")
    git(here.fx.remote, "update-ref", "refs/heads/main", commit)


def move_work_forward(here):
    """The three commands of docs/merge-tool.md, in the main checkout. Returns whether git moved `work` to `main`."""
    git(here.fx.main, "pull", "-q", "--ff-only", "origin", "work")
    pulled = atrio_paths.run_git(["pull", "-q", "--ff-only", "origin", "main"], cwd=str(here.fx.main),
                                 capture_output=True)
    if pulled.returncode == 0:
        git(here.fx.main, "push", "-q", "origin", "work")
    return pulled.returncode == 0


def not_yet_on_main(here):
    """The subjects a pull request from `work` would bring, the board's own commits left out."""
    out = git(here.fx.remote, "log", "--format=%s", "main..work")
    return sorted(line for line in out.splitlines() if line.startswith("issue/"))


def test_a_task_goes_from_its_ticket_to_the_merge_beside_a_protected_main(beside_main):
    here, before = beside_main, beside_main.tip("main")
    head = here.one_task("T-1", readers.AGENT)
    work = here.tip("work")
    assert here.tip("main") == before != work
    assert git(here.fx.remote, "log", "-1", "--format=%P", "work^").split()[1] == head
    assert "state: built" in git(here.fx.remote, "show", "work:board/tasks/TE-1/T-1.md")
    assert "issue-T-1-%s" % head[:8] in git(here.fx.remote, "ls-tree", "-r", "--name-only", "work", "board/reviews/")
    pushed = atrio_paths.run_git(["push", "origin", "work:main"], cwd=str(here.fx.main), capture_output=True)
    assert pushed.returncode != 0 and here.tip("main") == before  # the remote does refuse it


def test_after_a_pull_request_merged_as_a_merge_commit_work_moves_forward_and_the_next_task_merges(beside_main):
    here = beside_main
    here.one_task("T-1", readers.AGENT)
    assert not_yet_on_main(here) == ["issue/T-1"]
    on_the_host(here, here.tip("main"), here.tip("work"))
    main = here.tip("main")
    assert move_work_forward(here) and here.tip("work") == main
    here.one_task("T-2", "b" + readers.AGENT[1:])
    assert here.tip("main") == main and not_yet_on_main(here) == ["issue/T-2"]


def test_what_reached_work_after_the_pull_request_was_merged_is_joined_by_a_person(beside_main):
    here, fx = beside_main, beside_main.fx
    on_the_host(here, here.tip("main"), here.tip("work"))
    fx.branch("late", {"docs/late.md": "from another checkout\n"})
    git(fx.work, "push", "-q", "origin", "HEAD:work")
    late = here.tip("work")
    assert not move_work_forward(here) and here.tip("work") == late
    git(fx.main, "pull", "-q", "--no-rebase", "--no-edit", "origin", "main")
    git(fx.main, "push", "-q", "origin", "work")
    assert git(fx.remote, "log", "--format=%H", "main..work").splitlines()[1:] == [late]


def test_after_a_squashed_pull_request_the_two_have_parted_and_the_old_changes_come_again(beside_main):
    here = beside_main
    here.one_task("T-1", readers.AGENT)
    on_the_host(here, here.tip("main"))
    work = here.tip("work")
    assert not move_work_forward(here)
    assert here.tip("work") == work == git(here.fx.main, "rev-parse", "HEAD")
    assert not_yet_on_main(here) == ["issue/T-1"]


def test_the_built_in_check_still_re_merges_in_an_adopting_project(tmp_path, monkeypatch, capsys):
    fx = adopter(tmp_path, base="trunk", records={"path": "ops"})

    def check(path):
        fx.records({"ops/state.md": "moved on the board only\n"})
        return "1 passed in 0.01s"
    _head, run = tm.in_process_merge(fx, monkeypatch, check)
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    assert "moved on the board only" in git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


# ------------------------------------------------------------------ shape 3: the records on a branch of their own

@pytest.fixture
def apart(tmp_path):
    fx = adopter(tmp_path, records={"branch": RECORDS_BRANCH, "path": "ops"})
    return fx, Records(fx)


def test_records_on_their_own_branch_refuse_without_a_verdict_or_with_a_fail_and_merge_with_a_pass(apart):
    fx, records = apart
    head = fx.branch("issue/code", {"src/thing.py": "X = 1\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "must be in ops/reviews on origin/" + RECORDS_BRANCH)
    fx.records({"ops/reviews/v.md": verdict_text("issue/code", head)})  # on the integration branch: not read
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "no verdict names issue/code")
    records.write({"ops/reviews/v.md": verdict_text("issue/code", head, "FAIL", must_fix=[1])})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "Must-fix 1 of ops/reviews/v.md is not waived")
    tip = records.write({"ops/reviews/v.md": verdict_text("issue/code", head)})
    message = merged(fx, "issue/code", head)
    assert "Verdict: ops/reviews/v.md" in message
    assert "Records: origin/%s at %s" % (RECORDS_BRANCH, tip) in message, message


def test_a_go_on_the_records_branch_covers_a_ceo_gated_path(apart):
    fx, records = apart
    head = fx.branch("issue/gated", {"CLAUDE.md": "gated\n"})
    records.write({"ops/reviews/v.md": verdict_text("issue/gated", head)})
    tm.refused(fx.run("issue/gated", head), fx, fx.origin_main(),
               "need the CEO's recorded go in ops/decisions on origin/" + RECORDS_BRANCH)
    records.write({"ops/decisions/go.md": go_text("issue/gated", head, ["CLAUDE.md"])})
    assert "Record: ops/decisions/go.md" in merged(fx, "issue/gated", head)


def test_a_missing_records_branch_is_refused(tmp_path):
    fx = adopter(tmp_path, records={"branch": RECORDS_BRANCH, "path": "ops"})
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "cannot fetch the records branch " + RECORDS_BRANCH)


def records_move_during_the_suite(fx, records, monkeypatch, move):
    """An in-process run of a code branch with a PASS on the records branch; `move(records, head)` runs while the
    suite runs. Returns (run, head, the records' tip before the move)."""
    holder = {}

    def check(path):
        holder["moved"] = move(records, holder["head"])
        return "1 passed in 0.01s"
    head, run = tm.in_process_merge(fx, monkeypatch, check, {"src/thing.py": "X = 1\n"})
    holder["head"] = head
    before = records.write({"ops/reviews/v.md": verdict_text("issue/tree", head)})
    return run, head, before, holder


def test_a_verdict_withdrawn_on_the_records_branch_during_the_suite_stops_the_push(apart, monkeypatch):
    fx, records = apart
    run, _head, before, holder = records_move_during_the_suite(
        fx, records, monkeypatch, lambda r, head: r.remove("ops/reviews/v.md"))
    origin = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        run()
    reasons = " | ".join(caught.value.reasons)
    assert "the records branch %s moved during the run, from %s to %s" % (
        RECORDS_BRANCH, before[:8], holder["moved"][:8]) in reasons and "no verdict names issue/tree" in reasons
    assert fx.origin_main() == origin and fx.worktrees() == 1


def test_records_that_moved_but_still_hold_merge_and_the_message_names_the_commit_read_last(apart, monkeypatch,
                                                                                              capsys):
    fx, records = apart
    run, _head, before, holder = records_move_during_the_suite(
        fx, records, monkeypatch, lambda r, head: r.write({"ops/decisions/note.md": "an unrelated record\n"}))
    assert run() == mt.EXIT_OK
    assert "the records read again still hold" in capsys.readouterr().out
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert "Records: origin/%s at %s" % (RECORDS_BRANCH, holder["moved"]) in message and before not in message


def test_the_records_are_read_again_after_a_board_only_re_merge_too(apart, monkeypatch):
    fx, records = apart
    calls = []
    real = mt.records_before_push

    def counting(repo, built, *rest):
        calls.append(built.base)
        return real(repo, built, *rest)
    monkeypatch.setattr(mt, "records_before_push", counting)
    run, _head, _before, _holder = records_move_during_the_suite(
        fx, records, monkeypatch, lambda r, head: fx.records({"board/state/tl.md": "moved\n"}))
    assert run() == mt.EXIT_OK
    tested, moved = calls  # before the first push, then on the new base just before the second
    assert moved == git(fx.remote, "rev-parse", fx.origin_main() + "^1") != tested


def test_the_records_folder_on_the_integration_branch_is_not_main_only_when_the_records_live_elsewhere(apart):
    fx, _records = apart
    head = fx.branch("issue/docs", {"ops/notes.md": "a note\n"})
    message = merged(fx, "issue/docs", head)
    assert "Records: origin/%s at " % RECORDS_BRANCH in message


def test_the_guard_probe_runs_the_copy_the_adopters_hook_names(tmp_path):
    fx = adopter(tmp_path)
    Fixture.put(fx.main, COPY + "atrio_paths.py", "this is not python\n")  # a broken copy, the hook's own
    fx.records({})
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "guard (.claude/atrio/tools/atrio_guard.py)")
    assert os.path.isfile(fx.main / "tools" / "atrio_guard.py")  # the constant's guard was there, and not used


# ------------------------------------------------------------------------------- the review of eba57d94, its minors

@pytest.mark.parametrize("text,needle", [("{not json", "cannot be read"),
                                         (json.dumps({"integration_branch": "a..b"}), "no plain integration branch"),
                                         (json.dumps({"integration_branch": "issue/x"}), "no plain integration branch")])
def test_the_main_checkouts_own_config_must_name_a_plain_branch(tmp_path, text, needle):
    Fixture.put(tmp_path, ".claude/atrio.json", text)
    with pytest.raises(mt.Refusal) as caught:
        mt.local_integration_branch(str(tmp_path))
    assert needle in str(caught.value)


def test_the_projects_own_check_gets_no_standard_input(tmp_path, monkeypatch):
    real, seen = mt.subprocess.run, []

    def spy(*args, **kwargs):
        seen.append(kwargs.get("stdin"))
        return real(*args, **kwargs)
    monkeypatch.setattr(mt.subprocess, "run", spy)
    monkeypatch.setattr(mt, "SUITE_TIMEOUT", 60)  # a check that waits for input would hang until this
    reader = ["{python}", "-c", "import sys; sys.stdin.read(); print('read to the end of nothing')"]
    assert mt.run_required_check(str(tmp_path), reader) == "read to the end of nothing"
    assert seen == [mt.subprocess.DEVNULL]
