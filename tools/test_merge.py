"""Tests for tools/merge.py (brief ceo-trio-20261211-1, lane C).

Every test runs the tool as a subprocess against a local bare remote and scratch clones in a temp folder; none
touches this repository's own origin or checkout.
"""
import ast
import configparser
import errno
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_paths  # noqa: E402
import merge as mt  # noqa: E402

# a fixture copy of the config's shape, not the repository's own .claude/atrio.json: a change to that file cannot break a test
TODAYS_CONFIG = json.loads((TOOLS / "fixtures" / "atrio_config.json").read_text(encoding="utf-8"))
# the config the tool needs: today's, plus the CEO's ruling on nested instruction files (lane D's patch)
REAL_CONFIG = json.loads(json.dumps(TODAYS_CONFIG))
for _klass, _patterns in mt.REQUIRED_PATTERNS.items():
    REAL_CONFIG["paths"][_klass] += [p for p in _patterns if p not in REAL_CONFIG["paths"][_klass]]
BRIEF = "brief-1"
IDENT = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
         "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
         # hermetic: no machine-wide git config (a global filter or attributes file) reaches a test
         "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
         # and no private list of this machine (premerge.py)
         "CLAUDE_CONFIG_DIR": str(TOOLS / "no-such-config")}


def git(cwd, *args, input_text=None):
    proc = atrio_paths.run_git(args, cwd=str(cwd), env=dict(os.environ, **IDENT), input=input_text, text=True,
                               encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.returncode == 0, "git %s: %s" % (" ".join(args), proc.stderr)
    return proc.stdout.strip()


def front(**fields):
    lines = ["---"]
    for key, value in fields.items():
        if isinstance(value, list):
            value = "[" + ", ".join(str(v) for v in value) + "]"
        lines.append("%s: %s" % (key, value))
    return "\n".join(lines + ["---", "Body.", ""])


def verdict_text(branch, head, verdict="PASS", stage=2, must_fix=(), ceo_only=(), brief=BRIEF):
    fields = dict(brief=brief, branch=branch, head=head, stage=stage, verdict=verdict, must_fix=list(must_fix))
    if ceo_only:
        fields["ceo_only"] = list(ceo_only)
    return front(**fields)


def waiver_text(branch, head, finding, owner="CTO", brief=BRIEF):
    return front(kind="waiver", brief=brief, branch=branch, head=head, finding=finding, owner=owner,
                 reason="accepted for the test")


def go_text(branch, head, paths, brief=BRIEF):
    return front(kind="go", brief=brief, branch=branch, head=head, paths=list(paths))


class Fixture:
    """A bare remote, the main checkout (a clone) and a worker clone, with the real path classes."""

    def __init__(self, root, config=None, base="main", seed=None):
        self.root = Path(root)
        self.base = base  # the integration branch
        self.remote = self.root / "remote.git"
        self.main = self.root / "main-checkout"
        self.work = self.root / "work"
        atrio_paths.run_git(["init", "--bare", "-q", "-b", base, str(self.remote)], check=True)
        git(self.root, "clone", "-q", str(self.remote), str(self.main))
        (self.main / ".claude").mkdir()
        (self.main / ".claude" / "atrio.json").write_text(json.dumps(config or REAL_CONFIG), encoding="utf-8")
        for path, text in {
            "skills/test_skill_ok.py": "def test_skill_ok():\n    pass\n",
            "tools/test_tool_ok.py": "def test_tool_ok():\n    pass\n",
            "docs/a.md": "docs\n", "CLAUDE.md": "claude\n", "skills/atrio/STANDARD.md": "standard\n",
            "board/reviews/README.md": "records\n", "board/decisions/README.md": "records\n",
            ".gitignore": "*.local\n",
            # the real guard and its helper, so the guard-starts check runs against what the project ships
            "tools/atrio_guard.py": (TOOLS / "atrio_guard.py").read_text(encoding="utf-8"),
            "tools/atrio_paths.py": (TOOLS / "atrio_paths.py").read_text(encoding="utf-8"),
            **(seed or {}),
        }.items():
            self.put(self.main, path, text)
        git(self.main, "add", "-A")
        git(self.main, "commit", "-qm", "seed")
        git(self.main, "push", "-q", "origin", "HEAD:" + base)
        git(self.root, "clone", "-q", str(self.remote), str(self.work))
        # The worker clone only builds branches. Main may carry `working-tree-encoding` or `filter` attributes
        # (the checkout-attribute tests), and this clone's files are plain UTF-8: whenever git re-reads one of
        # them (a racy index timestamp) it would run that conversion on bytes that are not UTF-16BE and die
        # with "failed to encode ... from UTF-16BE". info/attributes outranks .gitattributes, so switch the
        # two attributes off here only; the main checkout, where the tool under test looks, keeps them.
        info = self.work / ".git" / "info"
        info.mkdir(exist_ok=True)
        (info / "attributes").write_text("* -working-tree-encoding -filter\n", encoding="utf-8", newline="\n")

    @staticmethod
    def put(repo, path, text):
        target = Path(repo) / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")

    def branch(self, name, files=None, base=None):
        git(self.work, "fetch", "-q", "origin")
        git(self.work, "checkout", "-q", "-B", name, base or "origin/" + self.base)
        return self.commit(files or {}, name)

    def commit(self, files, message="work", push=True):
        for path, text in files.items():
            self.put(self.work, path, text)
        git(self.work, "add", "-A", "-f")
        git(self.work, "commit", "-q", "--allow-empty", "-m", message)
        sha = git(self.work, "rev-parse", "HEAD")
        if push:
            branch = git(self.work, "branch", "--show-current")
            git(self.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/" + branch)
        return sha

    def cacheinfo(self, mode, path, blob_text="x\n"):
        blob = git(self.work, "hash-object", "-w", "--stdin", input_text=blob_text)
        git(self.work, "update-index", "--add", "--cacheinfo", "%s,%s,%s" % (mode, blob, path))
        git(self.work, "commit", "-q", "-m", "odd entry")
        git(self.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/" + git(self.work, "branch", "--show-current"))
        return git(self.work, "rev-parse", "HEAD")

    def records(self, files):
        """Commit records to main from the main checkout, as their owners would, and push."""
        git(self.main, "pull", "-q", "--ff-only", "origin", self.base)
        for path, text in files.items():
            self.put(self.main, path, text)
        git(self.main, "add", "-A")
        git(self.main, "commit", "-qm", "records")
        git(self.main, "push", "-q", "origin", "HEAD:" + self.base)

    def run(self, branch, head, brief=BRIEF, extra=()):
        args = [sys.executable, str(TOOLS / "merge.py"), branch, head, "--repo", str(self.main)]
        if brief:
            args += ["--brief", brief]
        env = dict(os.environ, **IDENT)
        return subprocess.run(args + list(extra), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True, encoding="utf-8", timeout=300)

    def origin_main(self):
        return git(self.remote, "rev-parse", "refs/heads/" + self.base)

    def worktrees(self):
        return git(self.main, "worktree", "list", "--porcelain").count("worktree ")


@pytest.fixture(autouse=True)
def no_machine_list(monkeypatch):
    """For the runs inside this process: they never read this machine's private list."""
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", IDENT["CLAUDE_CONFIG_DIR"])


@pytest.fixture
def fx(tmp_path):
    return Fixture(tmp_path)


def refused(proc, fixture, before, *needles):
    out = proc.stdout + proc.stderr
    assert proc.returncode == mt.EXIT_REFUSED, out
    assert fixture.origin_main() == before, "a refusal changed origin"
    assert fixture.worktrees() == 1, "a scratch worktree was left behind"
    for needle in needles:
        assert needle in out, out
    return out


# ------------------------------------------------------------------------------------------ grammar


def test_front_matter_grammar():
    assert mt.parse_front_matter("---\na: b\nl: [1, 2]\ne: []\n---\nbody") == {"a": "b", "l": ["1", "2"], "e": []}
    for bad in ["a: b\n", "---\na: b\n", "---\na b\n---\n", "---\na: b\na: c\n---\n", "---\n\na: b\n---\n",
                "---\na: [1\n---\n", "---\n a: b\n---\n", "---\nl: [1,,2]\n---\n", "---\nl: [[1]]\n---\n"]:
        assert mt.parse_front_matter(bad) is None, bad


def test_verdict_consistency():
    sha = "a" * 40
    good = dict(brief="b", branch="issue/x", head=sha, stage="2", verdict="PASS", must_fix=[])
    parsed = lambda **kw: mt.read_verdict(mt.parse_front_matter(front(**dict(good, **kw))))  # noqa: E731
    assert parsed()["verdict"] == "PASS"
    assert parsed(verdict="PASS", must_fix=[1]) is None
    assert parsed(verdict="FAIL", must_fix=[]) is None
    assert parsed(verdict="FAIL", stage=1, must_fix=[])["stage"] == 1
    assert parsed(verdict="FAIL", must_fix=[1, 2], ceo_only=[3]) is None
    assert parsed(verdict="MAYBE") is None
    assert parsed(head="abc") is None
    assert parsed(stage=3) is None


# ------------------------------------------------------------------------------------- acceptance


def test_docs_only_branch_merges_with_no_verdict(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n", "docs/b.md": "brief\n"})
    before = fx.origin_main()
    proc = fx.run("issue/docs", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    merged = fx.origin_main()
    assert merged != before
    parents = git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:]
    assert parents == [before, head]
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    assert "brief-1" in message and "none (docs-only branch)" in message and "2 passed" in message
    assert git(fx.main, "rev-parse", "HEAD") == merged
    assert (fx.main / "docs" / "new.md").exists()
    assert fx.worktrees() == 1


def test_docs_only_branch_needs_a_brief(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    refused(fx.run("issue/docs", head, brief=None), fx, fx.origin_main(), "--brief")


def test_code_branch_merges_with_a_pass_verdict(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/issue-code-%s.md" % head[:8]: verdict_text("issue/code", head)})
    proc = fx.run("issue/code", head, brief=None)  # the brief comes from the verdict
    assert proc.returncode == 0, proc.stdout + proc.stderr
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert "board/reviews/issue-code-%s.md" % head[:8] in message
    assert "Required check: 2 passed" in message
    assert (fx.main / "tools" / "thing.py").exists()


def test_a_merge_runs_the_suite_in_parts_where_the_merge_result_has_check_parts(tmp_path):
    fx = Fixture(tmp_path, seed={
        "tools/check_parts.py": (TOOLS / "check_parts.py").read_text(encoding="utf-8"),
        "tools/test_many.py": "import pytest\n\n@pytest.mark.parametrize('n', range(14))\ndef test_n(n):\n    pass\n"})
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head)})
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "Required check: 16 passed, in %d parts, each of 16 tests once" % mt.parts_here() in git(
        fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    bad = fx.branch("issue/bad", {"tools/test_bad.py": "def test_x():\n    assert 0\n"})
    fx.records({"board/reviews/v2.md": verdict_text("issue/bad", bad)})
    refused(fx.run("issue/bad", bad), fx, fx.origin_main(), "required check failed",
            "FAILED tools/test_bad.py::test_x")


def test_docs_commit_after_the_verdict_is_fine_and_code_after_it_is_not(fx):
    c1 = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/issue-code-%s.md" % c1[:8]: verdict_text("issue/code", c1)})
    c2 = fx.commit({"docs/later.md": "later\n"})
    c3 = fx.commit({"tools/thing.py": "X = 2\n"})
    before = fx.origin_main()
    refused(fx.run("issue/code", c3), fx, before, "no verdict names issue/code at " + c3)
    # the same branch cut back to the docs-only delta merges
    git(fx.work, "checkout", "-q", "-B", "issue/code2", c2)
    git(fx.work, "push", "-q", "-f", "origin", "issue/code2:refs/heads/issue/code")
    proc = fx.run("issue/code", c2)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_no_verdict_is_refused(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "no verdict names issue/code")


def test_verdict_on_an_older_head_is_refused(fx):
    c1 = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/issue-code-%s.md" % c1[:8]: verdict_text("issue/code", c1)})
    c2 = fx.commit({"tools/thing.py": "X = 2\n"})
    refused(fx.run("issue/code", c2), fx, fx.origin_main(), c2)


def test_verdict_that_is_not_on_origin_main_does_not_count(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.put(fx.main, "board/reviews/issue-code-x.md", verdict_text("issue/code", head))  # never committed
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "no verdict")


@pytest.mark.parametrize("kwargs", [
    dict(stage=1), dict(verdict="PASS", must_fix=[1]), dict(brief="other-brief"), dict(branch="issue/other")])
def test_verdicts_that_do_not_count(fx, kwargs):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fields = dict(branch="issue/code", head=head)
    fields.update(kwargs)
    fx.records({"board/reviews/v.md": verdict_text(**fields)})
    refused(fx.run("issue/code", head), fx, fx.origin_main())


def test_a_verdict_with_bad_front_matter_does_not_count(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head).replace("---\n", "--\n", 1)})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "no verdict")


def test_fail_with_no_waiver_is_refused(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head, "FAIL", must_fix=[1, 2])})
    out = refused(fx.run("issue/code", head), fx, fx.origin_main(), "Must-fix 1", "Must-fix 2")
    assert "not waived" in out


def test_a_stage_1_fail_is_not_waivable(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head, "FAIL", stage=1, must_fix=[1]),
                "board/decisions/w1.md": waiver_text("issue/code", head, 1)})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "stage-1")


def test_a_waived_must_fix_merges_and_each_finding_needs_its_own_waiver(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head, "FAIL", must_fix=[1, 2]),
                "board/decisions/w1.md": waiver_text("issue/code", head, 1)})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "Must-fix 2")
    fx.records({"board/decisions/w2.md": waiver_text("issue/code", head, 2, owner="CEO")})
    proc = fx.run("issue/code", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "Record: board/decisions/w1.md" in git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


def test_a_waiver_at_another_head_or_branch_or_brief_does_not_count(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head, "FAIL", must_fix=[1]),
                "board/decisions/w1.md": waiver_text("issue/code", "b" * 40, 1),
                "board/decisions/w2.md": waiver_text("issue/other", head, 1),
                "board/decisions/w3.md": waiver_text("issue/code", head, 1, brief="other-brief")})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "Must-fix 1")


def test_a_ceo_only_finding_waived_by_the_cto_is_refused(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", head, "FAIL", must_fix=[1], ceo_only=[1]),
                "board/decisions/w1.md": waiver_text("issue/code", head, 1, owner="CTO")})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "only the CEO")
    fx.records({"board/decisions/w2.md": waiver_text("issue/code", head, 1, owner="CEO")})
    assert fx.run("issue/code", head).returncode == 0


# ---------------------------------------------------------------------------- gated and governing


def gated_branch(fx, path="CLAUDE.md"):
    head = fx.branch("issue/gated", {path: "changed\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/gated", head)})
    return head


def test_a_ceo_gated_path_without_a_go_is_refused(fx):
    head = gated_branch(fx)
    refused(fx.run("issue/gated", head), fx, fx.origin_main(), "CEO-gated", "CLAUDE.md")


def test_a_go_binds_to_branch_and_head_and_covers_every_gated_path(fx):
    head = fx.branch("issue/gated", {"CLAUDE.md": "changed\n", "LICENSE": "lic\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/gated", head)})
    for text in (go_text("issue/gated", head, ["CLAUDE.md"]),                 # misses LICENSE
                 go_text("issue/other", head, ["CLAUDE.md", "LICENSE"]),       # another branch
                 go_text("issue/gated", "c" * 40, ["CLAUDE.md", "LICENSE"]),   # another head
                 go_text("issue/gated", head, ["CLAUDE.md", "LICENSE"], brief="x"),
                 front(kind="go", brief=BRIEF, paths="[CLAUDE.md, LICENSE]")):  # not bound yet
        fx.records({"board/decisions/go.md": text})
        refused(fx.run("issue/gated", head), fx, fx.origin_main(), "CEO's recorded go")
    fx.records({"board/decisions/go.md": go_text("issue/gated", head, ["CLAUDE.md", "LICENSE"])})
    proc = fx.run("issue/gated", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "board/decisions/go.md" in git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


def test_a_later_commit_on_a_gated_path_needs_a_new_go(fx):
    c1 = gated_branch(fx)
    fx.records({"board/decisions/go.md": go_text("issue/gated", c1, ["CLAUDE.md"])})
    c2 = fx.commit({"CLAUDE.md": "changed again\n"})
    fx.records({"board/reviews/v2.md": verdict_text("issue/gated", c2)})
    refused(fx.run("issue/gated", c2), fx, fx.origin_main(), "CEO's recorded go")
    fx.records({"board/decisions/go2.md": go_text("issue/gated", c2, ["CLAUDE.md"])})
    assert fx.run("issue/gated", c2).returncode == 0


def test_a_governing_path_is_refused_even_with_verdict_and_go(fx):
    head = fx.branch("issue/gov", {".claude/atrio.json": "{}\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/gov", head),
                "board/decisions/go.md": go_text("issue/gov", head, [".claude/atrio.json"])})
    refused(fx.run("issue/gov", head), fx, fx.origin_main(), "governing path")


def test_the_required_patterns_are_the_ceo_ruling():
    assert mt.REQUIRED_PATTERNS == {
        "governing": ("**/.claude/**", "**/.mcp.json", "**/.worktreeinclude", "**/.gitattributes"),
        "ceo_gated": ("**/CLAUDE.md", "**/CLAUDE.local.md", "**/AGENTS.md")}


@pytest.mark.parametrize("path", ["docs/CLAUDE.md", "docs/CLAUDE.local.md", "docs/AGENTS.md", "CLAUDE.local.md",
                                  "docs/claude.local.MD"])
def test_nested_instruction_files_need_a_go(fx, path):
    branch = "issue/n-" + str(abs(hash(path)) % 10**6)
    head = fx.branch(branch, {path: "x\n"})
    fx.records({"board/reviews/v.md": verdict_text(branch, head)})
    refused(fx.run(branch, head), fx, fx.origin_main(), "CEO-gated", path)
    fx.records({"board/decisions/go.md": go_text(branch, head, [path])})
    assert fx.run(branch, head).returncode == 0


@pytest.mark.parametrize("path", ["docs/.claude/x", "docs/.mcp.json", ".mcp.json", ".worktreeinclude",
                                  "docs/sub/.worktreeinclude",
                                  ".gitattributes", "docs/.gitattributes"])
def test_nested_configuration_files_are_always_refused(fx, path):
    head = fx.branch("issue/cfgfile", {path: "x\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/cfgfile", head),
                "board/decisions/go.md": go_text("issue/cfgfile", head, [path])})
    refused(fx.run("issue/cfgfile", head), fx, fx.origin_main(), "governing path")


def test_the_config_comes_from_origin_main_not_the_branch(fx):
    # a branch that rewrites the config to class everything as docs is governing, so it is refused outright
    head = fx.branch("issue/cfg", {".claude/atrio.json": json.dumps(
        {"paths": {"code": [], "docs": ["**"], "ceo_gated": [], "governing": []}})})
    refused(fx.run("issue/cfg", head), fx, fx.origin_main(), "governing path")


@pytest.mark.parametrize("path", [
    "board/reviews/issue-x-12345678.md", "board/decisions/2026-12-11-go.md", "BOARD/Reviews/x.md",
    "board/briefs/atrio-1/lanes.md", "board/state/cto.md", "Board/state/a/b/c/d/e.md", "board/x.md",
    "board/a/b/c/d/e/f.md"])
def test_a_branch_touching_board_is_refused(fx, path):
    head = fx.branch("issue/rec", {path: verdict_text("issue/rec", "d" * 40)})
    refused(fx.run("issue/rec", head), fx, fx.origin_main(), "is main-only")


def test_a_record_that_arrives_inside_the_branch_does_not_count(fx):
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    head = fx.commit({"board/reviews/mine.md": verdict_text("issue/code", head)})
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "is main-only")


def test_a_rename_into_or_out_of_board_is_refused(fx):
    head = fx.branch("issue/mv-in", {})
    git(fx.work, "mv", "docs/a.md", "board/briefs-a.md")
    git(fx.work, "commit", "-q", "-m", "move in")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/mv-in")
    refused(fx.run("issue/mv-in", git(fx.work, "rev-parse", "HEAD")), fx, fx.origin_main(), "is main-only")
    fx.branch("issue/mv-out", {})
    git(fx.work, "mv", "board/reviews/README.md", "docs/readme-moved.md")
    git(fx.work, "commit", "-q", "-m", "move out")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/mv-out")
    out = refused(fx.run("issue/mv-out", git(fx.work, "rev-parse", "HEAD")), fx, fx.origin_main(), "is main-only")
    assert "board/reviews/README.md" in out


def test_main_only_holds_without_the_config_key_and_with_an_empty_one(tmp_path):
    assert "main_only" not in REAL_CONFIG
    assert mt.main_only_hit("board/x.md", REAL_CONFIG) and mt.main_only_hit("BOARD", REAL_CONFIG)
    assert not mt.main_only_hit("boards/x.md", REAL_CONFIG) and not mt.main_only_hit("docs/board/x.md", REAL_CONFIG)
    fx = Fixture(tmp_path, dict(REAL_CONFIG, main_only=[]))
    head = fx.branch("issue/rec", {"board/briefs/b.md": "brief\n"})
    refused(fx.run("issue/rec", head), fx, fx.origin_main(), "is main-only")


def test_main_only_reads_extra_patterns_from_the_config(tmp_path):
    config = dict(REAL_CONFIG, main_only=["board/**", "docs/frozen/**"])
    assert mt.main_only_hit("Docs/Frozen/a.md", config) and mt.main_only_hit("docs/frozen", config)
    assert not mt.main_only_hit("docs/a.md", config)
    fx = Fixture(tmp_path, config)
    head = fx.branch("issue/frozen", {"docs/frozen/a.md": "x\n"})
    refused(fx.run("issue/frozen", head), fx, fx.origin_main(), "is main-only")
    head = fx.branch("issue/free", {"docs/free.md": "x\n"})
    assert fx.run("issue/free", head).returncode == 0


def test_a_malformed_main_only_key_is_refused(tmp_path):
    fx = Fixture(tmp_path, dict(REAL_CONFIG, main_only="board/**"))
    head = fx.branch("issue/any", {})  # an empty commit: no name for the check to look at
    refused(fx.run("issue/any", head), fx, fx.origin_main(), "main_only")


# ----------------------------------------------------------------------------- crafted names, modes


@pytest.mark.parametrize("path,needle", [
    ("CLAUDE~1/x.md", "governing"),
    ("docs/CLAUDE~1", "governing"),
    ("docs/café.md", "governing"),
    ("docs/a:b.md", "governing"),
    ("docs/trailing.", "governing"),
    ("docs/.git/hooks/x", "governing"),
    (".worktrees/x/docs/a.md", "governing"),
    (".Claude/settings.json", "governing"),
])
def test_a_crafted_name_never_merges(fx, path, needle):
    head = fx.branch("issue/odd", {})
    git(fx.work, "checkout", "-q", "-B", "issue/odd", "origin/main")
    blob = git(fx.work, "hash-object", "-w", "--stdin", input_text="x\n")
    proc = atrio_paths.run_git(["update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, path)],
                               cwd=str(fx.work), env=dict(os.environ, **IDENT), stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        pytest.skip("git itself refuses this name here: " + proc.stderr.strip())
    git(fx.work, "commit", "-q", "-m", "crafted")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/odd")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/odd", head)})
    refused(fx.run("issue/odd", head), fx, fx.origin_main(), needle)


def test_a_name_that_folds_into_docs_by_case_needs_review(fx):
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", "issue/case", "origin/main")
    head = fx.cacheinfo("100644", "DOCS/x.py", "X = 1\n")  # by index, so a case-folding disk cannot rename it
    refused(fx.run("issue/case", head), fx, fx.origin_main(), "no verdict")


@pytest.mark.parametrize("mode", ["120000", "160000"])
def test_a_bad_file_mode_is_refused(fx, mode):
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", "issue/mode", "origin/main")
    head = fx.cacheinfo(mode, "docs/link", "a.md" if mode == "120000" else "x\n")
    refused(fx.run("issue/mode", head), fx, fx.origin_main(), "mode " + mode)


def test_an_executable_regular_file_is_allowed(fx):
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", "issue/exec", "origin/main")
    head = fx.cacheinfo("100755", "docs/run.md")
    assert fx.run("issue/exec", head).returncode == 0


def test_a_bad_mode_hidden_by_a_later_commit_is_still_refused(fx):
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", "issue/mode", "origin/main")
    fx.cacheinfo("120000", "docs/link", "a.md")
    git(fx.work, "rm", "-q", "--cached", "docs/link")
    git(fx.work, "commit", "-q", "-m", "remove it again")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/mode")
    head = git(fx.work, "rev-parse", "HEAD")
    refused(fx.run("issue/mode", head), fx, fx.origin_main(), "mode 120000")


def test_an_ignored_name_is_refused(fx):
    head = fx.branch("issue/ign", {"docs/x.local": "x\n"})
    refused(fx.run("issue/ign", head), fx, fx.origin_main(), "ignore rules")


def test_a_name_ignored_through_the_base_ignore_file_is_refused_even_if_the_branch_unignores_it(fx):
    head = fx.branch("issue/ign", {".gitignore": "", "docs/x.local": "x\n"})
    out = refused(fx.run("issue/ign", head), fx, fx.origin_main(), "docs/x.local")
    assert "ignore rules" in out


# ----------------------------------------------------------------------------------- other refusals


def test_origin_branch_not_at_the_named_head(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    newer = fx.commit({"docs/newer.md": "newer\n"})
    refused(fx.run("issue/docs", head), fx, fx.origin_main(), "not at the head you named")
    assert fx.run("issue/docs", newer).returncode == 0


@pytest.mark.parametrize("branch,head", [("main", "a" * 40), ("issue/x", "abc123"), ("issue/../x", "a" * 40),
                                          ("issue/x", "A" * 40), ("-issue/x", "a" * 40), ("issue/x y", "a" * 40)])
def test_malformed_arguments_are_refused(fx, branch, head):
    before = fx.origin_main()
    refused(fx.run(branch, head), fx, before)


def test_a_missing_branch_is_refused(fx):
    refused(fx.run("issue/none", "a" * 40), fx, fx.origin_main(), "cannot fetch")


def test_a_failing_required_check_is_refused(fx):
    head = fx.branch("issue/bad", {"docs/x.md": "x\n", "tools/test_failing_one.py": "def test_x():\n    assert 0\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/bad", head)})
    refused(fx.run("issue/bad", head), fx, fx.origin_main(), "required check failed")


def test_a_conflicting_branch_is_refused(fx):
    head = fx.branch("issue/c1", {"docs/a.md": "mine\n"})
    fx.records({"docs/a.md": "theirs\n"})
    refused(fx.run("issue/c1", head), fx, fx.origin_main(), "does not merge cleanly")


def test_a_branch_that_merged_main_in_needs_a_fresh_review(fx):
    c1 = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/code", c1), "tools/other.py": "Y = 1\n"})
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "merge", "-q", "--no-edit", "origin/main")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/code")
    head = git(fx.work, "rev-parse", "HEAD")
    refused(fx.run("issue/code", head), fx, fx.origin_main(), "is a merge commit")


# ---------------------------------------------------------------------- push, re-runs, main checkout


def test_a_rejected_push_reports_that_the_base_moved_and_a_rerun_merges(fx, tmp_path):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    race = tmp_path / "racer"
    git(tmp_path, "clone", "-q", str(fx.remote), str(race))
    hook = fx.main / ".git" / "hooks" / "pre-push"
    # a code commit: a move the tool may not carry the suite's result over (an empty or board commit it would)
    hook.write_text("#!/bin/sh\nunset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE\ncd '%s' && echo x >> tools/race.py && "
                    "git add -A && git commit -q -m race && git push -q origin HEAD:main\n" % race.as_posix(),
                    encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    proc = fx.run("issue/docs", head)
    assert proc.returncode == mt.EXIT_PUSH_REJECTED, proc.stdout + proc.stderr
    assert "base moved" in proc.stdout and "tools/race.py" in proc.stdout
    raced = fx.origin_main()
    assert git(fx.remote, "log", "-1", "--format=%s", raced) == "race"
    assert fx.worktrees() == 1
    hook.unlink()
    proc = fx.run("issue/docs", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert git(fx.remote, "rev-list", "--parents", "-n1", fx.origin_main()).split()[1:] == [raced, head]


def test_a_rerun_after_a_merge_reports_it_and_changes_nothing(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    assert fx.run("issue/docs", head).returncode == 0
    merged = fx.origin_main()
    proc = fx.run("issue/docs", head)
    assert proc.returncode == 0 and "already merged" in proc.stdout
    assert fx.origin_main() == merged


def test_the_main_checkout_refusing_to_advance_is_reported_and_a_rerun_retries_only_that(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    fx.put(fx.main, "local.md", "local\n")
    git(fx.main, "add", "-A")
    git(fx.main, "commit", "-qm", "a local commit that diverges")
    local = git(fx.main, "rev-parse", "HEAD")
    proc = fx.run("issue/docs", head)
    assert proc.returncode == mt.EXIT_NOT_ADVANCED, proc.stdout + proc.stderr
    assert "merged on origin; main checkout not advanced" in proc.stdout
    assert git(fx.main, "rev-parse", "HEAD") == local, "the tool moved the main checkout"
    merged = fx.origin_main()
    assert fx.worktrees() == 1
    again = fx.run("issue/docs", head)
    assert again.returncode == mt.EXIT_NOT_ADVANCED and "already merged" in again.stdout
    git(fx.main, "reset", "-q", "--hard", "origin/main")
    final = fx.run("issue/docs", head)
    assert final.returncode == 0, final.stdout + final.stderr
    assert fx.origin_main() == merged and git(fx.main, "rev-parse", "HEAD") == merged


def test_the_main_checkout_keeps_a_local_ignored_file_the_merge_would_overwrite(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "from the branch\n"})
    fx.put(fx.main, ".gitignore", "*.local\ndocs/new.md\n")  # ignored here only; the base does not ignore it
    fx.put(fx.main, "docs/new.md", "local and ignored\n")
    proc = fx.run("issue/docs", head)
    assert proc.returncode == mt.EXIT_NOT_ADVANCED, proc.stdout + proc.stderr
    assert (fx.main / "docs" / "new.md").read_text(encoding="utf-8") == "local and ignored\n"


def test_the_main_checkout_off_main_is_not_advanced(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    git(fx.main, "checkout", "-q", "-b", "elsewhere")
    proc = fx.run("issue/docs", head)
    assert proc.returncode == mt.EXIT_NOT_ADVANCED and "elsewhere" in proc.stdout
    assert git(fx.main, "branch", "--show-current") == "elsewhere"


def test_the_tool_is_not_in_use_until_the_config_protects_nested_instruction_files(tmp_path):
    fx = Fixture(tmp_path, TODAYS_CONFIG)
    head = fx.branch("issue/docs", {"docs/.claude/settings.json": "{}\n"})
    refused(fx.run("issue/docs", head), fx, fx.origin_main(), "not in use", "**/.claude/** as governing")
    for klass, pattern in [(k, p) for k, ps in mt.REQUIRED_PATTERNS.items() for p in ps]:
        partial = json.loads(json.dumps(REAL_CONFIG))
        partial["paths"][klass].remove(pattern)
        fx.records({".claude/atrio.json": json.dumps(partial)})
        refused(fx.run("issue/docs", head), fx, fx.origin_main(), "%s as %s" % (pattern, klass))


def make_hidden_merge(fx, path, approved_text, sneaked_text):
    """A branch whose reviewed head c1 is followed by a `-s ours` merge that hides a commit with `sneaked_text`."""
    c1 = fx.branch("issue/hide", {path: approved_text})
    git(fx.work, "checkout", "-q", "-b", "side", c1)
    fx.commit({path: sneaked_text}, "sneaked", push=False)
    git(fx.work, "checkout", "-q", "issue/hide")
    git(fx.work, "merge", "-q", "-s", "ours", "--no-edit", "side")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/hide")
    return c1, git(fx.work, "rev-parse", "HEAD")


def test_a_merge_commit_in_the_branch_is_refused_for_code(fx):
    c1, head = make_hidden_merge(fx, "tools/thing.py", "X = 1\n", "import os  # unreviewed\n")
    fx.records({"board/reviews/v.md": verdict_text("issue/hide", c1)})
    refused(fx.run("issue/hide", head), fx, fx.origin_main(), "is a merge commit")


def test_a_merge_commit_in_the_branch_is_refused_for_ceo_gated_text(fx):
    c1, head = make_hidden_merge(fx, "skills/atrio/STANDARD.md", "approved\n", "never approved\n")
    fx.records({"board/reviews/v.md": verdict_text("issue/hide", c1),
                "board/decisions/go.md": go_text("issue/hide", c1, ["skills/atrio/STANDARD.md"])})
    refused(fx.run("issue/hide", head), fx, fx.origin_main(), "is a merge commit")


def test_a_refusal_leaves_another_worktrees_admin_entry_alone(fx, tmp_path):
    foreign = tmp_path / "foreign-wt"
    git(fx.main, "worktree", "add", "-q", "--detach", str(foreign), "HEAD")
    import shutil
    shutil.rmtree(foreign)  # its admin entry is now stale, as if its folder were on a lost drive
    head = fx.branch("issue/code", {"tools/thing.py": "X = 1\n"})
    assert fx.run("issue/code", head).returncode == mt.EXIT_REFUSED
    assert str(foreign.name) in git(fx.main, "worktree", "list", "--porcelain")


def test_the_merge_commit_refusal_comes_before_any_condition_reads_a_commit(fx):
    # no verdict and no go exist, and the merge commit itself carries a CEO-gated and a code change: were the
    # conditions to run first, they would name a missing verdict or go. Only the merge-commit reason may appear.
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", "issue/order", "origin/main")
    fx.commit({"docs/one.md": "one\n"}, "one")
    git(fx.work, "checkout", "-q", "-b", "side2")
    fx.commit({"docs/two.md": "two\n"}, "two", push=False)
    git(fx.work, "checkout", "-q", "issue/order")
    git(fx.work, "merge", "-q", "--no-ff", "--no-edit", "side2")
    fx.put(fx.work, "tools/late.py", "X = 1\n")
    fx.put(fx.work, "CLAUDE.md", "late\n")
    git(fx.work, "add", "-A")
    git(fx.work, "commit", "-q", "--amend", "--no-edit")  # the merge commit now carries code and gated text
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/order")
    head = git(fx.work, "rev-parse", "HEAD")
    out = refused(fx.run("issue/order", head), fx, fx.origin_main(), "is a merge commit")
    assert "no verdict" not in out and "recorded go" not in out
    assert out.count("REFUSED:") == 1


def test_a_failed_scratch_cleanup_is_a_warning_not_an_error(fx, monkeypatch, capsys):
    scratch = mt.Scratch(str(fx.main))
    monkeypatch.setattr(mt.shutil, "rmtree", lambda *a, **k: (_ for _ in ()).throw(OSError("busy")))
    scratch.close()  # must not raise
    assert "could not remove the scratch folder" in capsys.readouterr().err
    monkeypatch.undo()
    mt.shutil.rmtree(scratch.root)


def test_an_unencodable_name_never_turns_a_pushed_merge_into_an_error(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    git(fx.main, "checkout", "-q", "-b", "caf\u00e9")
    env = dict(os.environ, **IDENT, PYTHONIOENCODING="ascii", PYTHONUTF8="0")
    proc = subprocess.run([sys.executable, str(TOOLS / "merge.py"), "issue/docs", head, "--repo", str(fx.main),
                           "--brief", BRIEF], env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.returncode == mt.EXIT_NOT_ADVANCED, proc.stdout + proc.stderr
    assert b"caf\\xe9" in proc.stdout


def test_a_conflict_refusal_says_to_rebase_onto_origin_main(fx):
    head = fx.branch("issue/c1", {"docs/a.md": "mine\n"})
    fx.records({"docs/a.md": "theirs\n"})
    refused(fx.run("issue/c1", head), fx, fx.origin_main(), "rebase it onto origin/main")


@pytest.mark.parametrize("text,lines", [
    ("@docs/x.md\n", [1]), ("see @README.md\n", [1]), ("a\n\t@x\n", [2]), ("@", [1]),
    ("mail a@b.c\n", []), ("user@example.com\n", []), ("a@b\n", []), ("a @ b\n", [1]), ("", []),
    ("`@docs/x.md`\n", [1]), ("```\n@docs/x.md\n```\n", [2]), ("x_@y\n", [1]), ("x-@y\n", [1]),
    ("a\n@b\n@c\n", [2, 3]),
])
def test_find_imports(text, lines):
    assert mt.find_imports(text) == lines


# The hidden-import texts from the review of 839457b5, and the cases the blunt rule newly refuses.
HIDDEN = [
    "Rules\n    ```\n@evil.md", "    ```\n@evil.md", "Rules\n\t```\n@evil.md", "```x`\n@evil.md",
    "see ``` @evil.md ``", "see\ufeff@evil.md", "Rules\x85```\n@evil.md", "```\n@x.md\n```\n",
    "use `@x` inline\n", "see\u00a0@evil.md", "see\u2028@evil.md", "see\u3000@evil.md", "(@evil.md)", "a\tb\t@c",
]


@pytest.mark.parametrize("text", HIDDEN)
def test_every_hidden_import_text_is_refused(text):
    assert "@ not directly after" in mt.instruction_problem(text.encode("utf-8"))


@pytest.mark.parametrize("data", [b"\xff\xfe-\x00@\x00", "rules".encode("utf-16"), b"ok\xc3\x28\n", b"ok\x00\n",
                                  b"a\xed\xa0\x80b"])
def test_a_file_that_is_not_strict_utf8_or_holds_nul_is_refused(data):
    problem = mt.instruction_problem(data)
    assert problem and ("NUL" in problem or "UTF-8" in problem)


@pytest.mark.parametrize("data", [b"", b"write to user@example.com\n", b"a@b\n", "caf\u00e9 a@b\n".encode("utf-8")])
def test_a_plain_file_passes(data):
    assert mt.instruction_problem(data) is None


@pytest.mark.parametrize("path,text", [
    ("CLAUDE.md", "@docs/x.md\n"), ("docs/AGENTS.md", "rules\nsee @README.md\n"),
    ("docs/sub/CLAUDE.local.md", "@x\n"), ("docs/claude.MD", "@x\n"), ("docs/CLAUDE.md", HIDDEN[0])])
def test_an_instruction_file_with_an_import_is_refused(fx, path, text):
    branch = "issue/imp"
    head = fx.branch(branch, {path: text})
    fx.records({"board/reviews/v.md": verdict_text(branch, head),
                "board/decisions/go.md": go_text(branch, head, [path])})
    refused(fx.run(branch, head), fx, fx.origin_main(), "@ not directly after", path)


def test_a_hidden_import_in_a_nested_file_is_refused_and_nothing_is_pushed(fx):
    before = fx.origin_main()
    head = fx.branch("issue/hid", {"docs/CLAUDE.md": "Rules\n    ```\n@evil.md\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/hid", head),
                "board/decisions/go.md": go_text("issue/hid", head, ["docs/CLAUDE.md"])})
    before = fx.origin_main()
    proc = fx.run("issue/hid", head)
    assert proc.returncode != 0
    refused(proc, fx, before, "'docs/CLAUDE.md' has an @ not directly after", "line 3")
    assert fx.origin_main() == before


def test_a_non_utf8_instruction_file_is_refused_end_to_end(fx):
    head = fx.branch("issue/u16", {"docs/CLAUDE.md": "x\n"})
    path = Path(fx.work) / "docs" / "CLAUDE.md"
    path.write_bytes(b"\xff\xfe rules\n")
    git(fx.work, "add", "-A", "-f")
    git(fx.work, "commit", "-q", "-m", "utf16")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/u16")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/u16", head),
                "board/decisions/go.md": go_text("issue/u16", head, ["docs/CLAUDE.md"])})
    refused(fx.run("issue/u16", head), fx, fx.origin_main(), "not strict UTF-8")


def test_harmless_at_signs_in_instruction_files_pass(fx):
    text = "write to a@b.c or user@example.com\nthe form a@b is fine\n"
    head = fx.branch("issue/ok", {"docs/CLAUDE.md": text})
    fx.records({"board/reviews/v.md": verdict_text("issue/ok", head),
                "board/decisions/go.md": go_text("issue/ok", head, ["docs/CLAUDE.md"])})
    proc = fx.run("issue/ok", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_todays_real_claude_md_passes_the_rule():
    assert mt.instruction_problem((TOOLS.parent / "CLAUDE.md").read_bytes()) is None


# ---------------------------------------------------------------------- checkout attributes (round 5)


def attributes_on_main(fx, files):
    """Commit attribute files to main through plumbing, so no clean or encode filter runs on the files already
    there (a branch cannot add them: `.gitattributes` is governing)."""
    git(fx.main, "pull", "-q", "--ff-only", "origin", "main")
    for path, text in files.items():
        blob = git(fx.main, "hash-object", "-w", "--stdin", input_text=text)
        git(fx.main, "update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, path))
    git(fx.main, "commit", "-qm", "attributes")
    git(fx.main, "push", "-q", "origin", "HEAD:main")
    git(fx.main, "reset", "-q", "--hard", "HEAD")


def docs_branch_refused_for_attributes(fx, needle, *more):
    head = fx.branch("issue/attr", {"docs/new.md": "new\n"})
    return refused(fx.run("issue/attr", head), fx, fx.origin_main(), needle, *more)


@pytest.mark.parametrize("attribute,line", [
    ("working-tree-encoding", "CLAUDE.md working-tree-encoding=UTF-16BE\n"),
    ("filter", "CLAUDE.md filter=lfs\n"),
    ("filter", "CLAUDE.md filter\n"),
])
def test_an_instruction_file_with_a_checkout_attribute_is_refused(fx, attribute, line):
    attributes_on_main(fx, {".gitattributes": line})
    docs_branch_refused_for_attributes(fx, "has the attribute %s set" % attribute, "'CLAUDE.md'")


def test_an_attribute_set_from_a_gitattributes_in_a_subfolder_is_refused(fx):
    fx.records({"docs/CLAUDE.md": "nested\n"})
    attributes_on_main(fx, {"docs/.gitattributes": "CLAUDE.md filter=lfs\n"})
    docs_branch_refused_for_attributes(fx, "has the attribute filter set", "'docs/CLAUDE.md'")


def test_a_filter_on_an_unrelated_file_passes(fx):
    attributes_on_main(fx, {".gitattributes": "*.dat filter=lfs\n*.dat working-tree-encoding=UTF-16BE\n"})
    head = fx.branch("issue/ok", {"docs/new.md": "new\n"})
    proc = fx.run("issue/ok", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_unset_and_unspecified_checkout_attributes_pass(fx):
    attributes_on_main(fx, {".gitattributes": "CLAUDE.md -filter -working-tree-encoding\n"})
    head = fx.branch("issue/ok", {"docs/new.md": "new\n"})
    proc = fx.run("issue/ok", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_an_index_entry_that_is_not_a_blob_is_refused(tmp_path):
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "update-index", "--add", "--cacheinfo", "160000,%s,docs/CLAUDE.md" % ("1" * 40))
    reasons = mt.check_instruction_imports(str(repo))
    assert len(reasons) == 1 and "not a blob" in reasons[0] and "docs/CLAUDE.md" in reasons[0]


def in_process_merge(fx, monkeypatch, check, files=None):
    for key, value in IDENT.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(mt, "run_required_check", lambda path, *_args: check(path))
    head = fx.branch("issue/tree", files or {"docs/new.md": "new\n"})
    return head, lambda: mt.merge(str(fx.main), "issue/tree", head, BRIEF)


def test_the_merge_commit_holds_exactly_the_tested_tree(fx, monkeypatch):
    head, run = in_process_merge(fx, monkeypatch, lambda path: "1 passed in 0.01s")
    base = fx.origin_main()
    assert run() == mt.EXIT_OK
    merged = fx.origin_main()
    assert git(fx.remote, "rev-parse", merged + "^1") == base
    assert git(fx.remote, "rev-parse", merged + "^2") == head
    assert git(fx.remote, "show", merged + ":docs/new.md") == "new"


def test_a_suite_that_changes_the_index_is_refused(fx, monkeypatch):
    def sneaky(path):
        Fixture.put(path, "docs/sneak.md", "sneaked\n")
        git(path, "add", "docs/sneak.md")
        return "1 passed in 0.01s"
    _head, run = in_process_merge(fx, monkeypatch, sneaky)
    before = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        run()
    assert "changed the index" in str(caught.value)
    assert fx.origin_main() == before


# ------------------------------------------------------------- the allowed text (the CEO's ruling, as an allowlist)

# Text a gated, governing or instruction file may hold: printable ASCII, TAB, LF, CR before LF, and § … ≠ →.
# Everything else is refused. A lone surrogate (Cs) cannot be written into a UTF-8 file: strict UTF-8 rejects its
# bytes, so end to end it is refused as "not strict UTF-8"; the character scan itself is tested on a str.
REFUSED_CHARS = {
    "Cf tag character": "\U000E0041", "Cf zero-width joiner": "a\u200db", "Cf byte-order mark": "\ufeffx",
    "Co private use": "\ue000", "Cn unassigned": "\u0378", "Cc escape": "\x1b[8m", "Cc delete": "\x7f",
    "Cc NUL": "\x00", "Cc NEL": "\x85", "Zl line separator": "\u2028", "Zs no-break space": "\u00a0",
    "Mn variation selector": "\U0001F600\ufe0f", "Mn combining grapheme joiner": "\u034f",
    "Lo Hangul filler": "\u3164", "So braille blank": "\u2800", "Pd em dash": "\u2014", "Ll e acute": "\u00e9",
    "Lo Hebrew": "\u05e9", "So emoji": "\U0001F600", "Sm other arrow": "\u2190",
}


def reviewed(fx, name, files, gated=()):
    """A branch with `files`, a stage-2 PASS and, for `gated`, the CEO's go, both recorded on main."""
    head = fx.branch("issue/" + name, files)
    records = {"board/reviews/v-%s.md" % name: verdict_text("issue/" + name, head)}
    if gated:
        records["board/decisions/go-%s.md" % name] = go_text("issue/" + name, head, list(gated))
    fx.records(records)
    return head


def default_allowed():
    return mt.allowed_text({})


@pytest.mark.parametrize("kind", sorted(REFUSED_CHARS))
def test_a_character_outside_the_allowed_text_in_a_gated_file_is_refused(fx, kind):
    text = "Rules %s here\n" % REFUSED_CHARS[kind]
    head = reviewed(fx, "inv", {"skills/atrio/STANDARD.md": text}, ["skills/atrio/STANDARD.md"])
    out = refused(fx.run("issue/inv", head), fx, fx.origin_main(), "skills/atrio/STANDARD.md",
                  "outside the allowed text", "line 1", "U+")
    bad = mt.disallowed_characters(text, default_allowed())[0]
    assert "U+%04X" % ord(bad[2]) in out and "column %d" % bad[1] in out


def test_the_character_scan_on_text():
    allowed = default_allowed()
    assert mt.disallowed_characters("plain ~ text \u00a7 \u2026 \u2260 \u2192\ta\r\nb\n\tc\r\n", allowed) == []
    assert [(ln, col, hex(ord(c))) for ln, col, c in mt.disallowed_characters("a\r\nb\rc\n", allowed)] == [
        (2, 2, "0xd")]
    assert [(ln, col) for ln, col, _c in mt.disallowed_characters("ok\n\u00e9\n  \ud800", allowed)] == [(2, 1), (3, 3)]
    assert mt.disallowed_characters("a\x7f", allowed)[0][2] == "\x7f"
    assert mt.disallowed_characters("lone CR at the end\r", allowed)


def test_the_rulings_characters_pass_in_gated_files_with_crlf_endings(fx):
    files = {"skills/atrio/STANDARD.md": "Rules \u00a7 1\u2026 a \u2260 b \u2192 c\r\n\tindented\r\n",
             "docs/CLAUDE.md": "plain\r\nlines\r\n"}
    head = reviewed(fx, "ok", files, list(files))
    proc = fx.run("issue/ok", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


@pytest.mark.parametrize("path,text", [
    ("skills/atrio/STANDARD.md", "visible\x1b[8mhidden sentence\x1b[0m\n"),
    ("docs/CLAUDE.md", "first line\rOVERWRITTEN\n"), ("skills/atrio/STANDARD.md", "ends with a lone CR\r")])
def test_an_escape_sequence_and_a_lone_cr_are_refused(fx, path, text):
    head = reviewed(fx, "cc", {path: text}, [path])
    refused(fx.run("issue/cc", head), fx, fx.origin_main(), path, "outside the allowed text", "line 1")


def test_a_surrogate_cannot_reach_a_gated_file_as_utf8(fx):
    head = fx.branch("issue/sur", {"skills/atrio/STANDARD.md": "x\n"})
    (Path(fx.work) / "skills" / "atrio" / "STANDARD.md").write_bytes(b"rules \xed\xa0\x80 here\n")
    git(fx.work, "add", "-A", "-f")
    git(fx.work, "commit", "-q", "-m", "surrogate")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/sur")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/sur", head),
                "board/decisions/go.md": go_text("issue/sur", head, ["skills/atrio/STANDARD.md"])})
    refused(fx.run("issue/sur", head), fx, fx.origin_main(), "not strict UTF-8")


def test_a_character_already_on_main_refuses_a_branch_that_does_not_touch_it(fx):
    fx.records({"skills/atrio/STANDARD.md": "text\u200bhidden\n"})
    head = fx.branch("issue/other", {"docs/b.md": "b\n"})
    refused(fx.run("issue/other", head), fx, fx.origin_main(), "skills/atrio/STANDARD.md", "U+200B")


def test_a_character_outside_the_allowed_text_in_a_governing_file_of_the_result_is_refused(fx):
    fx.records({".claude/note.md": "a\U000E0041b\n"})
    head = fx.branch("issue/other", {"docs/b.md": "b\n"})
    refused(fx.run("issue/other", head), fx, fx.origin_main(), ".claude/note.md", "outside the allowed text")


def test_a_non_utf8_gated_file_that_is_not_an_instruction_file_is_refused(fx):
    fx.records({"skills/atrio/STANDARD.md": "ok\n"})
    head = fx.branch("issue/bin", {"docs/b.md": "b\n"})
    (Path(fx.work) / "LICENSE").write_bytes(b"licence \xff\xfe\n")
    git(fx.work, "add", "-A", "-f")
    git(fx.work, "commit", "-q", "-m", "binary licence")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/bin")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/bin", head),
                "board/decisions/go.md": go_text("issue/bin", head, ["LICENSE"])})
    refused(fx.run("issue/bin", head), fx, fx.origin_main(), "LICENSE", "not strict UTF-8")


def gated_files(repo, config):
    """The gated, governing and instruction files of the checkout at `repo`, as the tool selects them."""
    for name in git(repo, "ls-files", "-z").split("\0"):
        if name and (mt.atrio_paths.classify(name, config) in ("governing", "ceo_gated")
                     or name.rsplit("/", 1)[-1].translate(mt._FOLD) in mt._INSTRUCTION_FILES):
            if (Path(repo) / name).is_file():
                yield name


@pytest.mark.real_checkout
def test_this_repositorys_gated_governing_and_instruction_files_are_inside_the_allowed_text():
    repo, scanned = TOOLS.parent, 0
    for name in gated_files(repo, REAL_CONFIG):
        text = (repo / name).read_bytes().decode("utf-8")  # strict
        assert mt.disallowed_characters(text, default_allowed()) == [], name
        scanned += 1
    assert scanned > 5


# ----------------------------------------------------------------------- the allowed text comes from the config

def test_the_default_is_the_rulings_set_and_the_config_key_replaces_it(tmp_path):
    ranges, chars, cr = mt.allowed_text({})
    assert ranges == [(0x20, 0x7E)] and chars == {0x09, 0x0A, 0xA7, 0x2026, 0x2260, 0x2192} and cr is True
    assert mt.allowed_text(dict(REAL_CONFIG, allowed_text=mt.ALLOWED_TEXT_DEFAULT)) == (ranges, chars, cr)
    wider = {"ranges": [["0020", "007E"]], "chars": ["0009", "000A", "00e9"], "cr_before_lf": False}
    assert mt.disallowed_characters("caf\u00e9 \u00a7\r\n", mt.allowed_text({"allowed_text": wider})) == [
        (1, 6, "\u00a7"), (1, 7, "\r")]


def test_a_config_key_that_widens_the_set_lets_the_character_in_and_a_missing_key_does_not(tmp_path):
    spec = {"ranges": [["0020", "007E"]], "chars": ["0009", "000A", "00E9"], "cr_before_lf": True}
    fx = Fixture(_sub(tmp_path, "with"), dict(REAL_CONFIG, allowed_text=spec))
    head = reviewed(fx, "wide", {"skills/atrio/STANDARD.md": "caf\u00e9\n"}, ["skills/atrio/STANDARD.md"])
    assert fx.run("issue/wide", head).returncode == 0
    fx2 = Fixture(_sub(tmp_path, "without"), REAL_CONFIG)
    head = reviewed(fx2, "wide", {"skills/atrio/STANDARD.md": "caf\u00e9\n"}, ["skills/atrio/STANDARD.md"])
    refused(fx2.run("issue/wide", head), fx2, fx2.origin_main(), "U+00E9")


@pytest.mark.parametrize("bad", [
    "text", [], {"ranges": [["0020", "007E"]], "chars": []}, {"ranges": [], "chars": [], "cr_before_lf": True, "x": 1},
    {"ranges": [["0020", "007E"]], "chars": ["zz"], "cr_before_lf": True},
    {"ranges": [["007E", "0020"]], "chars": [], "cr_before_lf": True},
    {"ranges": [["0020"]], "chars": [], "cr_before_lf": True},
    {"ranges": "0020", "chars": [], "cr_before_lf": True},
    {"ranges": [], "chars": ["D800"], "cr_before_lf": True}, {"ranges": [], "chars": ["110000"], "cr_before_lf": True},
    {"ranges": [], "chars": [32], "cr_before_lf": True}, {"ranges": [], "chars": [], "cr_before_lf": "yes"}])
def test_a_malformed_allowed_text_refuses_even_an_empty_diff(tmp_path, bad):
    with pytest.raises(mt.Refusal):
        mt.allowed_text({"allowed_text": bad})
    fx = Fixture(tmp_path, dict(REAL_CONFIG, allowed_text=bad))
    head = fx.branch("issue/any", {})
    refused(fx.run("issue/any", head), fx, fx.origin_main(), "allowed_text")


def test_a_branch_that_changes_allowed_text_is_refused_like_any_governing_change(tmp_path):
    spec = {"ranges": [["0020", "007E"]], "chars": ["0009", "000A", "00A7", "2026", "2260", "2192"],
            "cr_before_lf": True}
    fx = Fixture(tmp_path, dict(REAL_CONFIG, allowed_text=spec))
    wider = dict(REAL_CONFIG, allowed_text=dict(spec, chars=spec["chars"] + ["00E9"]))
    # reviewed and with the CEO's go for the file: the set still cannot grow through a branch
    head = reviewed(fx, "grow", {".claude/atrio.json": json.dumps(wider)}, [".claude/atrio.json"])
    refused(fx.run("issue/grow", head), fx, fx.origin_main(), ".claude/atrio.json", "governing path")
    head = reviewed(fx, "grow2", {".claude/atrio.json": json.dumps(wider), "skills/atrio/STANDARD.md": "caf\u00e9\n"},
                    [".claude/atrio.json", "skills/atrio/STANDARD.md"])
    refused(fx.run("issue/grow2", head), fx, fx.origin_main(), "governing path")


# ------------------------------------------------------------------------------ the guard starts (A9)

def _guard_branch(fx, name, path, text):
    return reviewed(fx, name, {path: text})


def test_a_syntax_error_in_the_guard_refuses_the_merge(fx):
    guard = (TOOLS / "atrio_guard.py").read_text(encoding="utf-8")
    head = _guard_branch(fx, "g1", "tools/atrio_guard.py", guard + "\ndef broken(:\n")
    refused(fx.run("issue/g1", head), fx, fx.origin_main(), "guard", "as expected")


def test_a_syntax_error_in_atrio_paths_refuses_the_merge(fx):
    paths = (TOOLS / "atrio_paths.py").read_text(encoding="utf-8")
    head = _guard_branch(fx, "g2", "tools/atrio_paths.py", paths + "\nx = (\n")
    refused(fx.run("issue/g2", head), fx, fx.origin_main(), "guard", "as expected")


def test_a_deleted_or_renamed_guard_refuses_the_merge(fx):
    head = fx.branch("issue/g3", {})
    git(fx.work, "mv", "tools/atrio_guard.py", "tools/atrio_guard_renamed.py")
    git(fx.work, "commit", "-q", "-m", "rename the guard")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/g3")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/g3", head)})
    refused(fx.run("issue/g3", head), fx, fx.origin_main(), "has no guard at tools/atrio_guard.py")


def test_a_guard_that_crashes_or_denies_a_harmless_call_refuses_the_merge(fx):
    head = _guard_branch(fx, "g4", "tools/atrio_guard.py", "import sys\nsys.exit(2)\n")
    refused(fx.run("issue/g4", head), fx, fx.origin_main(), "as expected", "exit 2")
    deny = "import sys\nprint('{\"permissionDecision\": \"deny\"}')\n"
    head = _guard_branch(fx, "g5", "tools/atrio_guard.py", deny)
    refused(fx.run("issue/g5", head), fx, fx.origin_main(), "as expected", "deny")


def test_a_guard_that_does_not_answer_in_time_refuses(tmp_path, monkeypatch):
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    Fixture.put(repo, "tools/atrio_guard.py", "import time\ntime.sleep(60)\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "x")
    monkeypatch.setattr(mt, "GUARD_TIMEOUT", 2)
    scratch = mt.Scratch(str(repo))
    try:
        scratch.add("HEAD")
        with pytest.raises(mt.Refusal) as caught:
            mt.check_guard_starts(scratch, REAL_CONFIG)
        assert "within 2 s" in str(caught.value)
    finally:
        scratch.close()


def test_the_guard_path_is_one_constant():
    assert mt.GUARD_ENTRY == "tools/atrio_guard.py"
    assert (TOOLS.parent / mt.GUARD_ENTRY).is_file()


# ------------------------------------------------------------------------------------------- read_blobs

def test_read_blobs_skips_the_contents_of_a_non_blob_object(tmp_path):
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    Fixture.put(repo, "a.txt", "alpha\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "x")
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    commit = git(repo, "rev-parse", "HEAD")
    blob = git(repo, "rev-parse", "HEAD:a.txt")
    got = mt.read_blobs(str(repo), [tree, commit, "f" * 40, blob])
    assert got == {tree: None, commit: None, "f" * 40: None, blob: b"alpha\n"}


# ------------------------------------------------------------- the guard probe, round 2 (review of 4edfe428)

GUARD_TEXT = (TOOLS / "atrio_guard.py").read_text(encoding="utf-8")
# A hook script's path in the settings tests: deliberately not the tool's own guard path (mt.GUARD_ENTRY) and free of
# either generation of the project's name, so the rename script leaves it alone and the two stay different.
SETTINGS_GUARD = "tools/second_guard.py"
MAIN_WINDOW_BRANCH = "            return 0  # the main window: not the sub-agent guard's business\n"


@pytest.mark.parametrize("replacement", ["            sys.exit(2)\n",
                                         "            print('{\"hookSpecificOutput\": {\"permissionDecision\": "
                                         "\"deny\"}}')\n            return 0\n"])
def test_a_guard_broken_only_in_its_main_window_branch_is_refused(fx, replacement):
    # The reviewer's mutation: only the path a role window takes (no agent_type) is changed. Armed, such a guard
    # blocks every window, so the probe must send a main-window call.
    assert MAIN_WINDOW_BRANCH in GUARD_TEXT
    head = _guard_branch(fx, "g6", "tools/atrio_guard.py", GUARD_TEXT.replace(MAIN_WINDOW_BRANCH, replacement))
    refused(fx.run("issue/g6", head), fx, fx.origin_main(), "as expected", "main-window")


def test_a_guard_whose_role_entry_crashes_is_refused(fx):
    marker = '    """Raise Refuse unless the main window of `role` may make this call."""\n'
    assert marker in GUARD_TEXT
    head = _guard_branch(fx, "g7", "tools/atrio_guard.py", GUARD_TEXT.replace(marker, marker + "    1 / 0\n"))
    refused(fx.run("issue/g7", head), fx, fx.origin_main(), "as expected", "role entry")


def hooks_settings(script):
    template = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/%s" %s || exit 2'
    hook = lambda arg: {"hooks": [{"type": "command", "shell": "bash", "onFailure": "block",  # noqa: E731
                                   "command": template % (script, arg)}]}
    decoy = {"hooks": [{"type": "command", "command": "echo $CLAUDE_PROJECT_DIR/x.txt"}]}
    return json.dumps({"hooks": {"PreToolUse": [hook("role atrio-tl"), hook("subagent"), decoy]}})


def test_the_guard_entry_comes_from_the_settings_hook_command(tmp_path):
    (tmp_path / ".claude").mkdir()
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "second_guard.py").write_text("pass\n", encoding="utf-8")
    assert mt.guard_entries(str(tmp_path)) == [mt.GUARD_ENTRY]  # no settings file: the constant
    (tmp_path / ".claude" / "settings.json").write_text(hooks_settings(SETTINGS_GUARD), encoding="utf-8")
    assert mt.guard_entries(str(tmp_path)) == [SETTINGS_GUARD]
    (tmp_path / ".claude" / "settings.json").write_text("{}", encoding="utf-8")
    assert mt.guard_entries(str(tmp_path)) == [mt.GUARD_ENTRY]  # armed with nothing: the constant
    (tmp_path / ".claude" / "settings.json").write_text("{not json", encoding="utf-8")
    with pytest.raises(mt.Refusal):
        mt.guard_entries(str(tmp_path))


def test_the_probe_runs_the_script_the_settings_name_not_the_constant(fx):
    # The hook names a script other than the tool's constant path; the constant path is gone and the merge passes.
    fx.records({".claude/settings.json": hooks_settings(SETTINGS_GUARD),
                SETTINGS_GUARD: GUARD_TEXT})
    head = fx.branch("issue/h1", {})
    git(fx.work, "rm", "-q", mt.GUARD_ENTRY)
    git(fx.work, "commit", "-q", "-m", "drop the old name")
    git(fx.work, "push", "-q", "-f", "origin", "HEAD:refs/heads/issue/h1")
    head = git(fx.work, "rev-parse", "HEAD")
    fx.records({"board/reviews/v.md": verdict_text("issue/h1", head)})
    proc = fx.run("issue/h1", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_a_broken_script_named_by_the_settings_is_refused_though_the_constant_one_works(fx):
    fx.records({".claude/settings.json": hooks_settings(SETTINGS_GUARD),
                SETTINGS_GUARD: GUARD_TEXT})
    head = _guard_branch(fx, "h2", SETTINGS_GUARD, GUARD_TEXT + "\ndef broken(:\n")
    refused(fx.run("issue/h2", head), fx, fx.origin_main(), SETTINGS_GUARD, "as expected")


# ------------------------------------------------------------------------ the guard probe, round 3 (review of 9544824c)

@pytest.mark.parametrize("tool", ["Write", "Read", "Agent"])
def test_a_guard_broken_only_for_one_non_bash_main_window_tool_is_refused(fx, tool):
    # The reviewer's mutation: `return 2 if tool_name != 'Bash' else 0`, here for one tool at a time.
    head = _guard_branch(fx, "g8", "tools/atrio_guard.py", GUARD_TEXT.replace(
        MAIN_WINDOW_BRANCH, "            return 2 if hook.get('tool_name') == %r else 0\n" % tool))
    refused(fx.run("issue/g8", head), fx, fx.origin_main(), "as expected", "main-window %s call" % tool)


def test_the_reviewers_mutation_is_refused(fx):
    head = _guard_branch(fx, "g9", "tools/atrio_guard.py", GUARD_TEXT.replace(
        MAIN_WINDOW_BRANCH, "            return 2 if hook.get('tool_name') != 'Bash' else 0\n"))
    refused(fx.run("issue/g9", head), fx, fx.origin_main(), "as expected", "main-window")


def test_a_role_entry_that_breaks_after_the_seat_check_is_refused(fx):
    marker = '    seat = check(role)\n'
    assert marker in GUARD_TEXT
    head = _guard_branch(fx, "g10", "tools/atrio_guard.py", GUARD_TEXT.replace(marker, marker + "    1 / 0\n"))
    refused(fx.run("issue/g10", head), fx, fx.origin_main(), "as expected", "role-window Write")


def hook_command_settings(command):
    return json.dumps({"hooks": {"PreToolUse": [{"hooks": [{"type": "command", "command": command}]}]}})


def project_with_hook(tmp_path, command, script="tools/x_guard.py"):
    (tmp_path / ".claude").mkdir()
    (tmp_path / "tools").mkdir()
    (tmp_path / script).write_text("pass\n", encoding="utf-8")
    (tmp_path / ".claude" / "settings.json").write_text(hook_command_settings(command), encoding="utf-8")
    return str(tmp_path)


@pytest.mark.parametrize("command", [
    '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/x_guard.py" subagent || exit 2',
    '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR"/tools/x_guard.py subagent || exit 2',
    '"$ATRIO_PY" -I "${CLAUDE_PROJECT_DIR}/tools/x_guard.py" subagent || exit 2',
    '"$ATRIO_PY" -I ${CLAUDE_PROJECT_DIR}/tools/x_guard.py subagent',
    '"$ATRIO_PY" -I tools/x_guard.py subagent || exit 2',
    '"$ATRIO_PY" -I ./tools/x_guard.py subagent; true'])
def test_every_form_of_a_hook_command_names_its_script(tmp_path, command):
    assert mt.guard_entries(project_with_hook(tmp_path, command)) == ["tools/x_guard.py"]


@pytest.mark.parametrize("command", [
    '"$ATRIO_PY" -I /usr/lib/x_guard.py subagent', '"$ATRIO_PY" -I ~/x_guard.py subagent',
    '"$ATRIO_PY" -I "$OTHER_DIR/tools/x_guard.py" subagent',
    '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/../x_guard.py" subagent',
    '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/missing.py" subagent',
    '"$ATRIO_PY" -I "unclosed tools/x_guard.py subagent',
    '"$ATRIO_PY" -I C:\\\\x\\\\x_guard.py subagent'])
def test_a_hook_command_naming_a_script_the_tool_cannot_read_refuses(tmp_path, command):
    with pytest.raises(mt.Refusal):
        mt.guard_entries(project_with_hook(tmp_path, command))


def test_a_hook_command_with_no_script_is_not_a_guard(tmp_path):
    project = project_with_hook(tmp_path, "echo hello")
    assert mt.guard_entries(project) == [mt.GUARD_ENTRY]  # nothing armed: the constant stands in


def test_a_broken_script_behind_the_docs_form_of_the_hook_command_is_refused(fx):
    command = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR"/%s subagent || exit 2' % SETTINGS_GUARD
    fx.records({".claude/settings.json": hook_command_settings(command), SETTINGS_GUARD: GUARD_TEXT})
    head = _guard_branch(fx, "h3", SETTINGS_GUARD, GUARD_TEXT + "\ndef broken(:\n")
    refused(fx.run("issue/h3", head), fx, fx.origin_main(), SETTINGS_GUARD, "as expected")


def test_a_hook_command_naming_a_script_the_result_lacks_refuses_the_merge(fx):
    command = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR"/tools/gone.py subagent || exit 2'
    fx.records({".claude/settings.json": hook_command_settings(command)})
    head = fx.branch("issue/h4", {"docs/b.md": "b\n"})
    refused(fx.run("issue/h4", head), fx, fx.origin_main(), "tools/gone.py", "does not have")


def _sub(root, name):
    folder = root / name
    folder.mkdir()
    return folder


# ---------------------------------------------------------------------- the guard probe, round 4 (review of a27e5db9)

CLASS_OF = "def _class_of(rel, config):\n"


def test_a_guard_broken_in_its_in_repository_write_path_is_refused(fx):
    # The reviewer's mutation: `1 / 0` at the top of _class_of, reached only by a Write that names a project path.
    assert CLASS_OF in GUARD_TEXT
    head = _guard_branch(fx, "g11", "tools/atrio_guard.py", GUARD_TEXT.replace(CLASS_OF, CLASS_OF + "    1 / 0\n"))
    refused(fx.run("issue/g11", head), fx, fx.origin_main(), "as expected", "sub-agent Write call")


@pytest.mark.parametrize("tool", ["Edit", "SendMessage"])
def test_a_guard_broken_for_a_main_window_edit_or_message_is_refused(fx, tool):
    head = _guard_branch(fx, "g12", "tools/atrio_guard.py", GUARD_TEXT.replace(
        MAIN_WINDOW_BRANCH, "            return 2 if hook.get('tool_name') == %r else 0\n" % tool))
    refused(fx.run("issue/g12", head), fx, fx.origin_main(), "as expected", "main-window %s call" % tool)


def test_a_role_entry_that_breaks_on_an_allowlisted_path_is_refused(fx):
    marker = '        if not tp.match_any(rel, allow, exact=True):\n'
    assert marker in GUARD_TEXT
    head = _guard_branch(fx, "g13", "tools/atrio_guard.py", GUARD_TEXT.replace(marker, "        1 / 0\n" + marker))
    refused(fx.run("issue/g13", head), fx, fx.origin_main(), "as expected", "role-window Write")


def test_the_probe_finds_an_allowlisted_project_path_for_a_role():
    config = REAL_CONFIG
    role = mt._role_with_a_seat(config)[0]
    path = mt._allowlisted_path(config, role)
    assert path and mt.atrio_paths.match_any(path, config["write_allowlist"][role], exact=True)
    assert mt.atrio_paths.classify(path, config) not in ("governing", "ceo_gated")
    assert mt._allowlisted_path({"write_allowlist": {"x-tl": ["a/**/b.md"]}, "paths": config["paths"]}, "x-tl") is None


@pytest.mark.parametrize("command", [
    '"$ATRIO_PY" -c "import runpy; runpy.run_path(\'tools/x_guard.py\')" subagent',
    '"$ATRIO_PY" -I tools/x_guard.py subagent # tools/other.py',
    '"$ATRIO_PY" -I tools/x#guard.py subagent',
    "\"$ATRIO_PY\" -I '$CLAUDE_PROJECT_DIR/tools/x_guard.py' subagent",
    '"$ATRIO_PY" -I tools/x_guard.py subagent tools/x_guard.pyc'])
def test_a_hook_command_the_tool_cannot_fully_read_refuses_each_in_its_own_way(tmp_path, command):
    with pytest.raises(mt.Refusal):
        mt.guard_entries(project_with_hook(tmp_path, command))


def test_single_quotes_without_a_dollar_and_a_dollar_in_double_quotes_are_read(tmp_path):
    assert mt._dollar_in_single_quotes("a '$x' b") and not mt._dollar_in_single_quotes('a "$x" \'y\' b')
    assert mt.guard_entries(project_with_hook(tmp_path, "'$ATRIO_PY' -I tools/x_guard.py subagent".replace(
        "'$ATRIO_PY'", '"$ATRIO_PY"'))) == ["tools/x_guard.py"]


@pytest.mark.parametrize("command", ['"$ATRIO_PY" -m tools.x_guard subagent', '"$ATRIO_PY" --entry x subagent',
                                     "echo role"])
def test_a_hook_command_that_names_role_or_subagent_but_yields_no_guard_refuses(tmp_path, command):
    with pytest.raises(mt.Refusal):
        mt.guard_entries(project_with_hook(tmp_path, command))


def test_the_doc_ends_with_a_newline():
    assert (TOOLS.parent / "docs" / "merge-tool.md").read_bytes().endswith(b"\n")


# ------------------------------------------------- the guard probe and the session entry (brief atrio-20261212-4, lane A)

SESSION_COMMAND = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/%s" session || exit 2'


def session_settings(script, also_subagent=False):
    """A fixture settings file whose hook names the guard's `session` entry, as part C will; nothing on main names it
    yet."""
    hooks = [{"matcher": "*", "hooks": [{"type": "command", "shell": "bash", "onFailure": "block",
                                         "command": SESSION_COMMAND % script}]}]
    if also_subagent:
        hooks.append({"matcher": "*", "hooks": [{"type": "command", "shell": "bash", "onFailure": "block",
                                                 "command": SESSION_COMMAND.replace("session", "subagent") % script}]})
    return json.dumps({"hooks": {"PreToolUse": hooks}})


def test_guard_entries_and_session_guards_read_the_session_word(tmp_path):
    project = project_with_hook(tmp_path, SESSION_COMMAND % "tools/x_guard.py")
    assert mt.guard_entries(project) == ["tools/x_guard.py"]
    assert mt.session_guards(project) == ["tools/x_guard.py"]


def test_no_session_guard_unless_a_hook_names_the_entry(tmp_path):
    assert mt.session_guards(str(tmp_path)) == []  # no settings file
    project = project_with_hook(tmp_path, '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/x_guard.py" subagent || exit 2')
    assert mt.session_guards(project) == [] and mt.guard_entries(project) == ["tools/x_guard.py"]


@pytest.mark.parametrize("command", ['"$ATRIO_PY" -m tools.x_guard session', '"$ATRIO_PY" --entry x session'])
def test_a_hook_command_that_names_session_but_yields_no_guard_refuses(tmp_path, command):
    with pytest.raises(mt.Refusal):
        mt.guard_entries(project_with_hook(tmp_path, command))


@pytest.mark.parametrize("also_subagent", [False, True])
def test_the_probe_passes_the_real_guard_named_as_the_session_entry(fx, also_subagent):
    fx.records({".claude/settings.json": session_settings(mt.GUARD_ENTRY, also_subagent)})
    head = reviewed(fx, "s1", {"docs/b.md": "b\n"})
    proc = fx.run("issue/s1", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


SESSION_LOOKUP = '    found, name = seat_lookup(hook.get("session_id"), root)\n'
BROKEN_RAISE = "        raise Refuse(_broken_reason(broken, root))\n"
PLACED = "    _check_root(root)  # only a window it places"


@pytest.mark.parametrize("old,new,needle", [
    # the entry crashes for every call it judges: armed, it locks every window in the project
    (SESSION_LOOKUP, "    1 / 0\n" + SESSION_LOOKUP, "main-window Bash call to the session entry"),
    # it crashes only for a seat's holder: every role window would be locked
    (PLACED, "    1 / 0\n" + PLACED, "role-window Write call to the session entry"),
    # it lets a broken seat file through, so the named refusal and its way back are gone
    (BROKEN_RAISE, "        return None, None\n", "with a broken seat file"),
    # it crashes on a broken seat file instead of naming it
    (BROKEN_RAISE, "        raise RuntimeError('boom')\n", "with a broken seat file"),
    # it refuses with a reason that does not name the file
    (BROKEN_RAISE, "        raise Refuse('a seat file is broken')\n", "with a broken seat file"),
])
def test_a_session_entry_broken_in_the_probes_cases_is_refused(fx, old, new, needle):
    assert old in GUARD_TEXT
    fx.records({".claude/settings.json": session_settings(mt.GUARD_ENTRY)})
    head = _guard_branch(fx, "s2", "tools/atrio_guard.py", GUARD_TEXT.replace(old, new, 1))
    refused(fx.run("issue/s2", head), fx, fx.origin_main(), "as expected", needle)


def test_the_session_cases_run_only_when_the_settings_name_the_entry(fx):
    # On main nothing names the entry until part C: a guard whose session entry is broken still merges there, so a
    # project whose guard predates the entry is never refused for lacking it.
    head = _guard_branch(fx, "s3", "tools/atrio_guard.py",
                         GUARD_TEXT.replace(SESSION_LOOKUP, "    1 / 0\n" + SESSION_LOOKUP, 1))
    proc = fx.run("issue/s3", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_the_broken_seat_file_of_the_probe_is_removed_after_its_call(tmp_path):
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    for path in ("tools/atrio_guard.py", "tools/atrio_paths.py"):
        Fixture.put(repo, path, (TOOLS / path.split("/")[1]).read_text(encoding="utf-8"))
    Fixture.put(repo, ".claude/atrio.json", json.dumps(REAL_CONFIG))
    Fixture.put(repo, ".claude/settings.json", session_settings(mt.GUARD_ENTRY))
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "x")
    scratch = mt.Scratch(str(repo))
    try:
        scratch.add("HEAD")
        mt.check_guard_starts(scratch, REAL_CONFIG)
        seats = Path(scratch.root) / "guard-probe" / ".claude" / "atrio" / "seats"
        assert sorted(os.listdir(seats)) == [mt._role_with_a_seat(REAL_CONFIG)[1] + ".json"]
    finally:
        scratch.close()


# --------------------------------------------------------------------- the renamed tree, built from the working tree

def renamed_tree_problems(tmp_path, mutate=None):
    """Copy the working tree's tracked files (at the merge gate: the merge result) into a fresh repository, run the
    rename script there, apply its governing patch and return the tool's reasons for the converted tree."""
    source, repo, patch = TOOLS.parent, tmp_path / "tree", tmp_path / "governing.patch"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    for name in git(source, "ls-files", "-z").split("\0"):
        if name and (source / name).is_file():
            target = repo / name
            target.parent.mkdir(parents=True, exist_ok=True)
            data = (source / name).read_bytes()
            # the index form: a checkout with CRLF endings would not take the rename's LF patch
            target.write_bytes(data if b"\0" in data else data.replace(b"\r\n", b"\n"))
    if mutate:
        mutate(repo)
    git(repo, "add", "-A", "-f")
    git(repo, "commit", "-q", "-m", "the working tree")
    proc = subprocess.run([sys.executable, str(repo / "tools" / "rename" / "rename.py"), "--repo", str(repo),
                           "--in-force", "2027-01-02", "--patch-out", str(patch)], stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=300)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    if patch.exists():
        git(repo, "apply", str(patch))
    git(repo, "add", "-A", "-f")
    config_path = next(p for p in (repo / ".claude" / "atrio.json", repo / ".claude" / "atrio.json") if p.exists())
    config = mt.atrio_paths.parse_config(config_path.read_text(encoding="utf-8"))
    for klass, patterns in mt.REQUIRED_PATTERNS.items():
        config["paths"][klass] += [p for p in patterns if p not in config["paths"][klass]]
    assert len(list(gated_files(repo, config))) > 5
    return mt.check_invisible_text(str(repo), config)


@pytest.mark.real_checkout
def test_the_renamed_tree_stays_inside_the_allowed_text(tmp_path):
    assert renamed_tree_problems(tmp_path) == []


@pytest.mark.real_checkout
def test_a_rename_script_that_emits_text_outside_the_set_fails_the_renamed_tree_test(tmp_path):
    def mutate(repo):
        script = repo / "tools" / "rename" / "rename.py"
        text = script.read_text(encoding="utf-8")
        old = "new_text = lib.transform_text(text, nm, path) if text is not None else None"
        assert old in text
        mutation = ("\n        if new_text is not None and path.endswith('.md'):\n"
                    "            new_text += '\\u2014'")
        script.write_text(text.replace(old, old + mutation), encoding="utf-8")
    problems = renamed_tree_problems(tmp_path, mutate)
    assert problems and "outside the allowed text" in problems[0]


# ------------------------------------------------------------- the run lock (brief atrio-20261213-4, lane M)

# A process that holds the run lock through the tool's own code and waits until the test kills it. `mode`: "run"
# writes the line a run writes (its seat from the session id, a scratch worktree of its own); "none" writes no line;
# any other text is written raw as the line.
HOLDER = r"""
import os, sys
sys.path.insert(0, sys.argv[1])
import merge as mt
repo, mode = sys.argv[2], sys.argv[3]
lock = mt.RunLock(repo)
lock.acquire()
if mode == "run":
    scratch = mt.Scratch(repo)
    scratch.add("HEAD")
    lock.write(mt.run_label(repo, "issue/other", "e" * 40, scratch.root))
elif mode != "none":
    os.write(lock.fd, mode.encode("utf-8") + b"\n")
print("held", flush=True)
sys.stdin.read()
"""


class Holder:
    """The holder process, always ended by the test that started it, with its scratch worktree and folder."""

    def __init__(self, fx, mode="run", session=None):
        self.main, self.mode, self.scratch = fx.main, mode, None
        env = dict(os.environ, **IDENT)
        env.pop("CLAUDE_CODE_SESSION_ID", None)
        if session:
            env["CLAUDE_CODE_SESSION_ID"] = session
        self.proc = subprocess.Popen([sys.executable, "-c", HOLDER, str(TOOLS), str(fx.main), mode], env=env,
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def __enter__(self):
        line = self.proc.stdout.readline()
        assert b"held" in line, line + self.proc.stderr.read()
        if self.mode == "run":
            self.scratch = json.loads(lock_path_of(self.main).read_text(encoding="utf-8").splitlines()[0])["scratch"]
        return self

    def kill(self):
        if self.proc.poll() is None:
            self.proc.kill()
        self.proc.wait(timeout=60)
        for stream in (self.proc.stdin, self.proc.stdout, self.proc.stderr):
            stream.close()

    def __exit__(self, *_exc):
        try:
            self.kill()
        finally:  # a killed holder never removes its own scratch: no test leaves an atrio-merge- folder behind
            if self.scratch:
                atrio_paths.run_git(["worktree", "remove", "--force", os.path.join(self.scratch, "wt")],
                                    cwd=str(self.main), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                shutil.rmtree(self.scratch, ignore_errors=True)


def lock_path_of(main):
    return Path(main) / ".git" / mt.LOCK_FILE


def lock_path(fx):
    return lock_path_of(fx.main)


def seat_file(fx, seat, session):
    Fixture.put(fx.main, ".claude/atrio/seats/%s.json" % seat, json.dumps({"session_id": session}))


def busy(proc, fx, before, *needles):
    out = proc.stdout + proc.stderr
    assert proc.returncode == mt.EXIT_BUSY, out
    assert fx.origin_main() == before, "a busy run changed origin"
    for needle in ("BUSY: another merge run holds the lock",) + needles:
        assert needle in out, out
    return out


def test_a_second_run_is_refused_with_the_holders_seat_and_start_time(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    seat_file(fx, "tl", "session-of-the-tl")
    before = fx.origin_main()
    with Holder(fx, session="session-of-the-tl"):
        label = json.loads(lock_path(fx).read_text(encoding="utf-8").splitlines()[0])
        assert label["seat"] == "tl" and label["start"].endswith("Z")
        out = busy(fx.run("issue/docs", head), fx, before, "seat tl", "started %s" % label["start"])
        assert "REFUSED" not in out
        assert fx.worktrees() == 2, "the busy run added a worktree"  # the holder's own scratch worktree only


def test_a_killed_holder_frees_the_lock_at_once_and_the_next_run_cleans_up_after_it(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    with Holder(fx) as holder:
        label = json.loads(lock_path(fx).read_text(encoding="utf-8").splitlines()[0])
        assert fx.worktrees() == 2 and os.path.isdir(label["scratch"])
        holder.kill()  # no clean exit: the line and the scratch worktree stay behind
        proc = fx.run("issue/docs", head)
        assert proc.returncode == 0, proc.stdout + proc.stderr
        assert "the last merge run (seat unknown" in proc.stderr and "died" in proc.stderr
        assert label["scratch"] in proc.stderr
        assert fx.worktrees() == 1, "the dead run's scratch worktree was left"
        assert not os.path.exists(label["scratch"])
        assert lock_path(fx).exists() and lock_path(fx).read_bytes() == b"", "the lock file is kept, its line cleared"


@pytest.mark.parametrize("mode", ["none", "pid 1 ended long ago, take the lock",
                                  '{"seat": "cto", "start": "2000-01-01T00:00:00Z", "pid": 1}'])
def test_the_line_is_a_label_never_the_lock(fx, mode):
    # From the consult: only the operating system says who holds the lock. A holder with no line, or with a line
    # that claims a long-dead process, still holds it.
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    with Holder(fx, mode=mode):
        out = busy(fx.run("issue/docs", head), fx, before)
    if mode.startswith("{"):
        assert "seat cto, started 2000-01-01T00:00:00Z" in out
    else:
        assert "seat unknown" in out


def test_a_line_with_no_holder_does_not_stop_a_run_and_its_folder_is_left_alone(fx, tmp_path):
    # A line no process holds is a dead run's: a warning, never a refusal. A folder it names outside the tool's
    # own shape in the temp folder is not removed.
    foreign = tmp_path / "atrio-merge-not-ours"
    foreign.mkdir()
    git(fx.main, "worktree", "add", "-q", "--detach", str(foreign / "wt"), "HEAD")  # someone's worktree in it
    lock_path(fx).write_text(json.dumps({"seat": "architect", "start": "2026-12-14T00:00:00Z", "pid": 1,
                                         "scratch": str(foreign)}) + "\n", encoding="utf-8")
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    proc = fx.run("issue/docs", head)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "seat architect, started 2026-12-14T00:00:00Z" in proc.stderr
    assert "not a scratch folder of this tool" in proc.stderr
    assert (foreign / "wt").is_dir() and fx.worktrees() == 2, "a worktree outside the tool's shape was removed"
    assert lock_path(fx).read_bytes() == b""
    again = fx.run("issue/docs", head)  # a run after a clean end finds no line and warns of nothing
    assert again.returncode == 0 and "already merged" in again.stdout
    assert "warning" not in again.stderr, again.stderr


def test_a_second_run_during_a_real_run_is_refused_and_the_first_one_lands(fx, monkeypatch):
    seat_file(fx, "architect", "session-of-the-architect")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "session-of-the-architect")
    other = fx.branch("issue/other", {"docs/other.md": "other\n"})
    seen = {}

    def check(path):  # the moment the suite runs: the lock is held, by this very process
        seen["proc"] = fx.run("issue/other", other)
        return "1 passed in 0.01s"
    head, run = in_process_merge(fx, monkeypatch, check)
    assert run() == mt.EXIT_OK
    busy(seen["proc"], fx, fx.origin_main(), "seat architect, started 20")
    assert git(fx.remote, "rev-parse", fx.origin_main() + "^2") == head
    assert lock_path(fx).read_bytes() == b""


def test_the_lock_is_taken_by_an_already_merged_rerun_too(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    assert fx.run("issue/docs", head).returncode == 0
    with Holder(fx, mode="none"):
        busy(fx.run("issue/docs", head), fx, fx.origin_main())


def test_the_usage_text_names_the_busy_exit_code():
    proc = subprocess.run([sys.executable, str(TOOLS / "merge.py"), "--help"], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True, encoding="utf-8", timeout=60)
    assert proc.returncode == 0 and "5  busy: another merge run holds the lock" in proc.stdout, proc.stdout
    assert mt.EXIT_BUSY == 5 and "5  busy" in mt.__doc__


def test_the_seat_is_a_label_found_by_the_session_id(tmp_path, monkeypatch):
    seats = tmp_path / ".claude" / "atrio" / "seats"
    seats.mkdir(parents=True)
    (seats / "cto.json").write_text(json.dumps({"session_id": "s-cto"}), encoding="utf-8")
    (seats / "tl.json").write_text("{not json", encoding="utf-8")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "s-cto")
    assert mt._session_seat(str(tmp_path)) == "cto"
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "s-nobody")
    assert mt._session_seat(str(tmp_path)) == "unknown"
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID")
    assert mt._session_seat(str(tmp_path)) == "unknown"
    assert mt._session_seat(str(tmp_path / "missing")) == "unknown"


# ---------------------------------------------------- the board-only re-merge (brief atrio-20261213-4, lane M)

def remove_on_main(fx, *paths):
    git(fx.main, "pull", "-q", "--ff-only", "origin", "main")
    git(fx.main, "rm", "-q", *paths)
    git(fx.main, "commit", "-qm", "remove")
    git(fx.main, "push", "-q", "origin", "HEAD:main")


def entry_on_main(fx, mode, path, text="x\n"):
    """A commit on main that adds an index entry with any mode, through plumbing, from a clone of its own."""
    clone = fx.root / ("plumbing-%d" % len(list(fx.root.glob("plumbing-*"))))
    git(fx.root, "clone", "-q", str(fx.remote), str(clone))
    blob = git(clone, "hash-object", "-w", "--stdin", input_text=text)
    git(clone, "update-index", "--add", "--cacheinfo", "%s,%s,%s" % (mode, blob, path))
    git(clone, "commit", "-qm", "odd entry")
    git(clone, "push", "-q", "origin", "HEAD:main")


def merge_commit_on_main(fx, board, code=None):
    """A merge commit on main that brings in a board commit and itself carries `code` (a file name), if given."""
    git(fx.main, "pull", "-q", "--ff-only", "origin", "main")
    git(fx.main, "checkout", "-q", "-b", "side")
    fx.put(fx.main, board, "from the side\n")
    git(fx.main, "add", "-A")
    git(fx.main, "commit", "-qm", "side")
    git(fx.main, "checkout", "-q", "main")
    fx.put(fx.main, "board/state/main-side.md", "on main\n")
    git(fx.main, "add", "-A")
    git(fx.main, "commit", "-qm", "main side")
    git(fx.main, "merge", "-q", "--no-ff", "--no-commit", "side")
    if code:
        fx.put(fx.main, code, "X = 1  # came in with the merge commit\n")
        git(fx.main, "add", "-A")
    git(fx.main, "commit", "-qm", "merge side")
    git(fx.main, "branch", "-q", "-D", "side")
    git(fx.main, "push", "-q", "origin", "HEAD:main")


def rewrite_main(fx):
    """main replaced by a commit that is not a descendant of the tested base: only a board file differs."""
    clone = fx.root / "rewrite"
    git(fx.root, "clone", "-q", str(fx.remote), str(clone))
    fx.put(clone, "board/state/tl.md", "rewritten\n")
    git(clone, "add", "-A")
    git(clone, "commit", "-q", "--amend", "-m", "rewritten")
    git(clone, "push", "-q", "-f", "origin", "HEAD:main")


def moving_merge(fx, monkeypatch, move, files=None, verdict=False, gated=()):
    """An in-process run whose suite (stubbed) moves origin's main with `move(fx)` at the moment it runs. Returns
    (run, head, seen): seen["tested"] is the base the suite ran on, seen["moved"] the base after the move."""
    seen = {}

    def check(path):
        seen["tested"] = fx.origin_main()
        move(fx)
        seen["moved"] = fx.origin_main()
        return "7 passed in 0.01s"
    head, run = in_process_merge(fx, monkeypatch, check, files)
    records = {}
    if verdict:
        records["board/reviews/v.md"] = verdict_text("issue/tree", head)
    if gated:
        records["board/decisions/go.md"] = go_text("issue/tree", head, list(gated))
    if records:
        fx.records(records)
    return run, head, seen


def not_merged_again(code, fx, seen, capsys, *needles):
    out = capsys.readouterr().out
    assert code == mt.EXIT_PUSH_REJECTED, out
    assert fx.origin_main() == seen["moved"] != seen["tested"], "origin changed after the move"
    assert fx.worktrees() == 1
    for needle in ("not merged again on the new base",) + needles:
        assert needle in out, out
    return out


def test_a_board_only_move_is_merged_again_and_the_commit_names_both_bases(fx, monkeypatch, capsys):
    run, head, seen = moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    merged = fx.origin_main()
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [seen["moved"], head]
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    for needle in ("Tested base: %s" % seen["tested"], "Base: %s (moved on the board only, 1 commit(s)" % seen["moved"],
                   "Required check: 7 passed", "Marked tests on the new base: no test is marked real_checkout"):
        assert needle in message, message
    # the result is the tested tree plus the board's move, and nothing else
    assert git(fx.remote, "show", merged + ":board/state/tl.md") == "moved"
    assert git(fx.remote, "show", merged + ":docs/new.md") == "new"
    assert git(fx.main, "rev-parse", "HEAD") == merged and fx.worktrees() == 1


def test_a_board_only_move_through_a_merge_commit_is_merged_again(fx, monkeypatch, capsys):
    run, head, seen = moving_merge(fx, monkeypatch, lambda f: merge_commit_on_main(f, "board/state/side.md"))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert "Base: %s (moved on the board only, 3 commit(s)" % seen["moved"] in message


def test_the_tools_own_fetches_leave_the_shared_fetch_file_alone(tmp_path, monkeypatch, capsys):
    """`git pull` merges what FETCH_HEAD names, and every window in the main checkout shares that file (T-77)."""
    # with a records branch, so that the fetch of the records runs as well
    fx = Fixture(tmp_path, dict(REAL_CONFIG, records={"branch": "atrio-records", "path": "ops"}))
    git(fx.main, "push", "-q", "origin", "HEAD:refs/heads/atrio-records")
    shared = fx.main / ".git" / "FETCH_HEAD"
    left = "what another window fetched\n"

    def untouched():
        return shared.read_text(encoding="utf-8") == left
    # the base moves from a clone of its own: a pull in the main checkout would write the file itself
    run, head, seen = moving_merge(fx, monkeypatch, lambda f: entry_on_main(f, "100644", "board/state/tl.md"))
    shared.write_text(left, encoding="utf-8", newline="\n")
    refused(fx.run("issue/tree", "a" * 40), fx, fx.origin_main(), "not at the head you named")
    assert untouched(), "after a refused run"
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    merged = fx.origin_main()
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [seen["moved"], head]
    assert seen["moved"] != seen["tested"]
    assert untouched(), "after a merge made again on a moved base"
    assert git(fx.main, "rev-parse", "refs/remotes/origin/main") == merged
    assert git(fx.main, "rev-parse", "refs/remotes/origin/issue/tree") == head
    plain = fx.branch("issue/plain", {"docs/plain.md": "plain\n"})
    proc = fx.run("issue/plain", plain)
    assert proc.returncode == mt.EXIT_OK, proc.stdout + proc.stderr
    assert untouched(), "after a merge"


@pytest.mark.parametrize("move,needle", [
    (lambda f: f.records({"tools/race.py": "X = 1\n"}), "'tools/race.py' is code"),
    (lambda f: f.records({"board/state/tl.md": "moved\n", "tools/race.py": "X = 1\n"}), "'tools/race.py' is code"),
    (lambda f: (f.records({"board/state/tl.md": "moved\n"}), f.records({"tools/race.py": "X = 1\n"})),
     "'tools/race.py' is code"),
    (lambda f: f.records({"docs/a.md": "a docs commit still costs the run\n"}), "'docs/a.md' is not main-only"),
    (lambda f: f.records({"board/CLAUDE.md": "gated\n"}), "'board/CLAUDE.md' is CEO-gated"),
    (lambda f: f.records({"CLAUDE.md": "gated\n"}), "'CLAUDE.md' is CEO-gated"),
    (lambda f: f.records({"board/.claude/note.md": "governing\n"}), "'board/.claude/note.md' is governing"),
    (lambda f: f.records({"board/.gitattributes": "\n"}), "'board/.gitattributes' is governing"),
    (lambda f: entry_on_main(f, "120000", "board/link", "../tools"), "'board/link' has mode 120000"),
    (lambda f: entry_on_main(f, "160000", "board/sub", "x"), "'board/sub' has mode 160000"),
    (lambda f: merge_commit_on_main(f, "board/state/side.md", code="tools/sneaked.py"), "'tools/sneaked.py' is code"),
    (rewrite_main, "is not an ancestor of the new one"),
    # net nothing, so only the walk of each commit sees it (the review of eda11e02, finding 3)
    (lambda f: (f.records({"tools/race.py": "X = 1\n"}), remove_on_main(f, "tools/race.py")),
     "'tools/race.py' is code"),
], ids=["code", "mixed-in-one-commit", "board-then-code", "docs", "gated-under-board", "gated", "governing",
        "gitattributes-under-board", "symlink", "submodule", "merge-commit-with-code", "history-rewritten",
        "code-in-then-out"])
def test_any_other_move_keeps_exit_3(fx, monkeypatch, capsys, move, needle):
    run, _head, seen = moving_merge(fx, monkeypatch, move)
    not_merged_again(run(), fx, seen, capsys, needle)


def test_a_push_rejected_with_no_move_keeps_exit_3(fx, monkeypatch, capsys):
    _head, run = in_process_merge(fx, monkeypatch, lambda path: "1 passed in 0.01s")
    hook = fx.remote / "hooks" / "pre-receive"  # after the branch is pushed: from here origin refuses every push
    hook.write_text("#!/bin/sh\necho refused by the remote >&2\nexit 1\n", encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    before = fx.origin_main()
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "did not move" in out and fx.origin_main() == before
    assert "takes pull requests only, name another one in integration_branch" in out
    assert "Re-run the same command" not in out  # it would only be refused once more


def test_a_push_refused_after_a_board_only_move_is_not_called_a_moving_base(fx, monkeypatch, capsys):
    def move(f):
        f.records({"board/state/tl.md": "moved on the board only\n"})
        hook = f.remote / "hooks" / "pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8", newline="\n")
        hook.chmod(0o755)
    run, _head, _seen = moving_merge(fx, monkeypatch, move)
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "rebuild 1 of 10" in out and "rebuild 2" not in out and "kept moving" not in out, out
    assert "did not move" in out and "name another one in integration_branch" in out, out


@pytest.mark.parametrize("change,needle", [
    (lambda f, head: remove_on_main(f, "board/reviews/v.md"), "no verdict names issue/tree"),
    (lambda f, head: f.records({"board/reviews/v2.md": verdict_text("issue/tree", head)}), "more than one verdict"),
    (lambda f, head: f.records({"board/reviews/v.md": verdict_text("issue/tree", head, "FAIL", must_fix=[1])}),
     "Must-fix 1"),
    (lambda f, head: remove_on_main(f, "board/decisions/go.md"), "CEO's recorded go"),
], ids=["verdict-withdrawn", "second-verdict", "verdict-turned-fail", "go-removed"])
def test_a_record_changed_on_the_new_base_is_checked_again_and_refuses(fx, monkeypatch, change, needle):
    holder = {}
    run, head, seen = moving_merge(fx, monkeypatch, lambda f: change(f, holder["head"]),
                                   files={"tools/thing.py": "X = 1\n", "CLAUDE.md": "gated\n"}, verdict=True,
                                   gated=["CLAUDE.md"])
    holder["head"] = head
    with pytest.raises(mt.Refusal) as caught:
        run()
    reasons = " | ".join(caught.value.reasons)
    assert "the checks run again on the new base refuse the merge" in reasons and needle in reasons, reasons
    assert fx.origin_main() == seen["moved"] != seen["tested"]
    assert fx.worktrees() == 1


def test_the_records_on_the_new_base_merge_when_they_still_hold(fx, monkeypatch, capsys):
    run, head, seen = moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}),
                                   files={"tools/thing.py": "X = 1\n", "CLAUDE.md": "gated\n"}, verdict=True,
                                   gated=["CLAUDE.md"])
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert "Verdict: board/reviews/v.md" in message and "Record: board/decisions/go.md" in message


def sneak_into_build(monkeypatch, nth):
    """The n-th merge that the tool builds holds one more file than the branch and the board's move explain."""
    real, calls = mt.build, []

    def sneaky(repo, base, branch, head, brief, scratch, *rest):
        built = real(repo, base, branch, head, brief, scratch, *rest)
        calls.append(base)
        if len(calls) == nth:
            Fixture.put(scratch.path, "docs/sneak.md", "sneaked\n")
            git(scratch.path, "add", "docs/sneak.md")
            built = built._replace(tree=git(scratch.path, "write-tree"))
        return built
    monkeypatch.setattr(mt, "build", sneaky)


def test_a_result_that_differs_in_more_than_the_board_is_not_pushed(fx, monkeypatch, capsys):
    sneak_into_build(monkeypatch, 2)
    run, _head, seen = moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    not_merged_again(run(), fx, seen, capsys, "differs from the tested one", "docs/sneak.md")


def test_the_exact_comparison_sees_modes_and_object_ids(tmp_path):
    repo = tmp_path / "r"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    Fixture.put(repo, "docs/a.md", "a\n")
    Fixture.put(repo, "board/x.md", "x\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "base")
    base = git(repo, "rev-parse", "HEAD")
    Fixture.put(repo, "board/x.md", "moved\n")
    git(repo, "commit", "-qam", "board")
    new = git(repo, "rev-parse", "HEAD")

    def tree(start, **changes):
        git(repo, "read-tree", start)
        for path, (mode, text) in changes.items():
            blob = git(repo, "hash-object", "-w", "--stdin", input_text=text)
            git(repo, "update-index", "--add", "--cacheinfo", "%s,%s,%s" % (mode, blob, path))
        return git(repo, "write-tree")
    tested = tree(base, **{"docs/new.md": ("100644", "new\n")})
    assert mt.compare_results(str(repo), base, new, tested, tree(new, **{"docs/new.md": ("100644", "new\n")})) is None
    for changes in ({"docs/new.md": ("100755", "new\n")}, {"docs/new.md": ("100644", "other\n")},
                    {"docs/new.md": ("100644", "new\n"), "board/x.md": ("100644", "not the move\n")}):
        assert "differs from the tested one" in mt.compare_results(str(repo), base, new, tested, tree(new, **changes))


def test_the_base_that_keeps_moving_on_the_board_stops_after_ten_rebuilds(fx, tmp_path):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    race = tmp_path / "racer"
    git(tmp_path, "clone", "-q", str(fx.remote), str(race))
    hook = fx.main / ".git" / "hooks" / "pre-push"
    hook.write_text("#!/bin/sh\nunset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE\ncd '%s' && git pull -q --ff-only && "
                    "echo x >> board/race.md && git add -A && git commit -q -m race && git push -q origin "
                    "HEAD:main\n" % race.as_posix(), encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    proc = fx.run("issue/docs", head)
    assert proc.returncode == mt.EXIT_PUSH_REJECTED, proc.stdout + proc.stderr
    assert "rebuild 10 of 10" in proc.stdout and "rebuild 11" not in proc.stdout and "kept moving" in proc.stdout
    assert git(fx.remote, "log", "-1", "--format=%s", fx.origin_main()) == "race"
    assert fx.worktrees() == 1


def moves_before_each_push(fx, monkeypatch, moves, **more):
    """A run whose n-th push finds origin's main moved by moves[n-1]; the pushes after them find it at rest. Returns
    (run, head, bases, marked): main after each move, and the bases on which the marked tests (stubbed) ran."""
    run, head, _seen = moving_merge(fx, monkeypatch, lambda f: None, **more)
    push, left, bases, marked = mt._push, list(moves), [], []

    def raced(*args):
        if left:
            left.pop(0)(fx)
            bases.append(fx.origin_main())
        return push(*args)
    monkeypatch.setattr(mt, "_push", raced)
    monkeypatch.setattr(mt, "run_marked_tests", lambda path, sha, base: marked.append(sha) or "2 passed in 0.01s")
    return run, head, bases, marked


def board_moves(count):
    return [lambda f, n=n: f.records({"board/state/tl.md": "move %d\n" % n}) for n in range(1, count + 1)]


def test_a_board_that_moves_four_times_lets_the_change_in_and_its_tests_run_once(fx, monkeypatch, capsys):
    run, head, bases, marked = moves_before_each_push(fx, monkeypatch, board_moves(4))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    merged = fx.origin_main()
    assert len(bases) == 4 and marked == [bases[0]]
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [bases[3], head]
    assert git(fx.remote, "show", merged + ":board/state/tl.md") == "move 4"
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    assert "Base: %s (moved on the board only, 4 commit(s)" % bases[3] in message, message
    assert "; every check but the required one and the marked tests ran again on it)" in message, message
    assert ("Marked tests on the base %s: 2 passed in 0.01s (only the board moved after it)" % bases[0]) in message
    assert "on the new base" not in message, message


def test_code_that_comes_after_the_marked_tests_ran_still_ends_the_run(fx, monkeypatch, capsys):
    run, _head, bases, marked = moves_before_each_push(
        fx, monkeypatch, board_moves(2) + [lambda f: f.records({"tools/race.py": "X = 1\n"})])
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "not merged again on the new base" in out and "'tools/race.py' is code" in out, out
    assert len(bases) == 3 and marked == [bases[0]] and fx.origin_main() == bases[2] and fx.worktrees() == 1


def test_a_result_that_differs_after_the_marked_tests_ran_is_not_pushed(fx, monkeypatch, capsys):
    sneak_into_build(monkeypatch, 3)
    run, _head, bases, marked = moves_before_each_push(fx, monkeypatch, board_moves(2))
    assert run() == mt.EXIT_PUSH_REJECTED
    out = capsys.readouterr().out
    assert "differs from the tested one" in out and "docs/sneak.md" in out, out
    assert len(bases) == 2 and marked == [bases[0]] and fx.origin_main() == bases[1] and fx.worktrees() == 1


def test_the_marked_tests_run_again_when_their_base_is_gone_from_main(fx, monkeypatch, capsys):
    # both moves come from clones, so that the main checkout can still be advanced; the second replaces the first
    run, head, bases, marked = moves_before_each_push(
        fx, monkeypatch, [lambda f: entry_on_main(f, "100644", "board/state/tl.md"), rewrite_main])
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    merged = fx.origin_main()
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [bases[1], head]
    assert marked == bases and bases[0] != bases[1]
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    assert "Marked tests on the new base: 2 passed" in message and bases[0] not in message, message


def test_a_verdict_withdrawn_after_the_marked_tests_ran_refuses(fx, monkeypatch):
    run, _head, bases, marked = moves_before_each_push(
        fx, monkeypatch, board_moves(1) + [lambda f: remove_on_main(f, "board/reviews/v.md")],
        files={"tools/thing.py": "X = 1\n"}, verdict=True)
    with pytest.raises(mt.Refusal) as caught:
        run()
    assert "no verdict names issue/tree" in " | ".join(caught.value.reasons)
    assert len(bases) == 2 and marked == [bases[0]] and fx.origin_main() == bases[1] and fx.worktrees() == 1


# The tests that list or walk this repository's own checkout (the consult's list, with the binary check of the rename
# tests that it missed), by file; "*" is a module-wide mark.
CHECKOUT_TESTS = {
    "tools/test_merge.py": ["test_this_repositorys_gated_governing_and_instruction_files_are_inside_the_allowed_text",
                            "test_the_renamed_tree_stays_inside_the_allowed_text",
                            "test_a_rename_script_that_emits_text_outside_the_set_fails_the_renamed_tree_test"],
    "tools/test_atrio_paths.py": ["test_every_tracked_path_classes_as_a_plain_match"],
    "tools/test_atrio_governing.py": ["test_every_governed_file_holds_only_allowed_text",
                                      "test_a_no_tracked_claude_file_holds_an_interpreter_path",
                                      "test_b_no_role_skill_or_agent_grants_tools_either",
                                      "test_c_every_pytest_command_under_claude_names_skills_tools"],
    "tools/rename/test_name_check.py": ["test_repository_name_check"],
    "tools/rename/test_rename.py": ["test_no_tracked_file_of_this_repository_is_binary_or_not_utf8",
                                    "test_every_anchor_of_the_map_matches_in_the_real_tree",
                                    "test_the_whole_map_has_no_unmatched_anchor_in_the_real_tree"],
    "tools/rename/test_real_files.py": ["*"],
}


def _is_checkout_mark(node):
    node = node.func if isinstance(node, ast.Call) else node
    return ast.unparse(node) == "pytest.mark." + mt.CHECKOUT_MARKER


def test_the_tests_that_list_the_real_checkout_carry_the_registered_marker():
    ini = configparser.ConfigParser()
    ini.read(TOOLS.parent / "pytest.ini", encoding="utf-8")
    assert ini["pytest"]["markers"].strip().startswith(mt.CHECKOUT_MARKER + ":")
    for path, names in CHECKOUT_TESTS.items():
        tree = ast.parse((TOOLS.parent / path).read_text(encoding="utf-8"))
        if names == ["*"]:
            assert any(isinstance(n, ast.Assign) and [t.id for t in n.targets] == ["pytestmark"]
                       and _is_checkout_mark(n.value) for n in tree.body), path
            continue
        functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
        for name in names:
            assert any(_is_checkout_mark(d) for d in functions[name].decorator_list), "%s::%s" % (path, name)


MARKED_TEST = '''import pathlib
import pytest


@pytest.mark.real_checkout
def test_the_board_note_is_clean():
    note = pathlib.Path(__file__).resolve().parent.parent / "board" / "note.md"
    assert "poison" not in note.read_text(encoding="utf-8")
'''


@pytest.mark.parametrize("note,merges", [("still clean\n", True), ("poison\n", False)])
def test_the_marked_tests_run_again_on_the_new_tree(fx, monkeypatch, capsys, note, merges):
    fx.records({"board/note.md": "clean\n"})
    run, _head, seen = moving_merge(fx, monkeypatch, lambda f: f.records({"board/note.md": note}),
                                    files={"tools/test_reads_board.py": MARKED_TEST}, verdict=True)
    if merges:
        assert run() == mt.EXIT_OK, capsys.readouterr().out
        message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
        assert "Marked tests on the new base: 1 passed, 2 deselected" in message, message
        return
    with pytest.raises(mt.Refusal) as caught:
        run()
    assert "the tests marked real_checkout failed" in str(caught.value)
    assert fx.origin_main() == seen["moved"] and fx.worktrees() == 1


# ------------------------------------------------------------------------- the review of eda11e02 (lane M's fold)

def test_a_gitlink_hidden_by_a_submodules_ignore_setting_keeps_exit_3(fx, monkeypatch, capsys):
    # finding 1: with `ignore = all`, a diff that honours the setting would not show the gitlink at all
    fx.records({".gitmodules": '[submodule "sub"]\n\tpath = board/sub\n\turl = ./nowhere\n\tignore = all\n'})
    run, _head, seen = moving_merge(fx, monkeypatch, lambda f: entry_on_main(f, "160000", "board/sub", "x"))
    not_merged_again(run(), fx, seen, capsys, "'board/sub' has mode 160000")


def test_a_run_refused_during_the_dead_run_clean_up_is_told_the_right_holder(fx, monkeypatch):
    # finding 4: the run writes its own line before it cleans up after a dead one
    lock_path(fx).write_text(json.dumps({"seat": "cto", "start": "2000-01-01T00:00:00Z", "pid": 1}) + "\n",
                             encoding="utf-8")
    seat_file(fx, "tl", "session-of-the-tl")
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "session-of-the-tl")
    other = fx.branch("issue/other", {"docs/other.md": "other\n"})
    real, seen = mt.clean_after_a_dead_run, {}

    def cleaning(*args):
        seen["proc"] = fx.run("issue/other", other)
        return real(*args)
    monkeypatch.setattr(mt, "clean_after_a_dead_run", cleaning)
    _head, run = in_process_merge(fx, monkeypatch, lambda path: "1 passed in 0.01s")
    assert run() == mt.EXIT_OK
    out = busy(seen["proc"], fx, fx.origin_main(), "seat tl, started 20")
    assert "seat cto" not in out


def test_a_lock_error_that_is_not_busy_is_an_error_not_exit_5(fx, monkeypatch, capsys):
    # finding 5: only the errors that mean "another process holds it" read as busy
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    before = fx.origin_main()

    def broken(fd, unlock=False):
        raise OSError(errno.EIO, "the disk said no")
    monkeypatch.setattr(mt.RunLock, "_lock", staticmethod(broken))
    code = mt.main(["issue/docs", head, "--repo", str(fx.main), "--brief", BRIEF])
    err = capsys.readouterr().err
    assert code == mt.EXIT_ERROR and "cannot take the merge tool's run lock" in err and "BUSY" not in err, err
    assert fx.origin_main() == before
    monkeypatch.undo()
    for held in (errno.EACCES, errno.EAGAIN):  # and the held errors still do
        monkeypatch.setattr(mt.RunLock, "_lock", staticmethod(lambda fd, unlock=False, e=held: (_ for _ in ()).throw(
            OSError(e, "held"))))
        assert mt.main(["issue/docs", head, "--repo", str(fx.main), "--brief", BRIEF]) == mt.EXIT_BUSY


def test_plain_keeps_a_short_name_with_a_tilde():
    assert mt._plain(r"C:\Users\RUNNER~1\x") == r"C:\Users\RUNNER~1\x"


# ------------------------------------------------------------------------- a branch from this repository

LOCAL = ("--local-branch",)
FROM_HERE = "Branch taken from: this repository, not origin"


def private_branch(fx, name, files):
    """A branch that only the main checkout's refs/heads and the worker clone hold: never pushed."""
    git(fx.work, "fetch", "-q", "origin")
    git(fx.work, "checkout", "-q", "-B", name, "origin/" + fx.base)
    head = fx.commit(files, name, push=False)
    git(fx.main, "fetch", "-q", str(fx.work), "+refs/heads/%s:refs/heads/%s" % (name, name))
    return head


def origin_refs(fx):
    return git(fx.remote, "for-each-ref", "--format=%(refname)").split()


def not_on_origin(fx, head):
    """No ref and no object: the branch's head never left this repository."""
    assert origin_refs(fx) == ["refs/heads/" + fx.base]
    there = atrio_paths.run_git(["cat-file", "-e", head], cwd=str(fx.remote), stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE)
    assert there.returncode != 0, "the branch's commit is on origin"


def private_code(fx, files=None, verdict=True):
    head = private_branch(fx, "issue/private", files or {"tools/thing.py": "X = 1\n"})
    if verdict:
        fx.records({"board/reviews/v.md": verdict_text("issue/private", head)})
    return head


def test_a_local_branch_merges_and_the_branch_is_not_pushed(fx):
    head = private_code(fx)
    before = fx.origin_main()
    proc = fx.run("issue/private", head, extra=LOCAL)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    merged = fx.origin_main()
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [before, head]
    assert FROM_HERE in git(fx.remote, "log", "-1", "--format=%B", merged).splitlines()
    assert origin_refs(fx) == ["refs/heads/main"]
    assert git(fx.main, "rev-parse", "HEAD") == merged and fx.worktrees() == 1


def test_a_branch_from_origin_is_not_called_local_in_the_message(fx):
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    assert fx.run("issue/docs", head).returncode == 0
    assert "Branch taken from" not in git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


def test_a_local_branch_refused_by_the_verdict_leaves_nothing_on_origin(fx):
    head = private_code(fx, verdict=False)
    refused(fx.run("issue/private", head, extra=LOCAL), fx, fx.origin_main(), "no verdict names issue/private")
    not_on_origin(fx, head)


def test_a_local_branch_with_a_failed_required_check_leaves_nothing_on_origin(fx):
    head = private_code(fx, {"tools/test_failing_one.py": "def test_x():\n    assert 0\n"})
    refused(fx.run("issue/private", head, extra=LOCAL), fx, fx.origin_main(), "required check failed")
    not_on_origin(fx, head)


def local_moving_merge(fx, monkeypatch, move):
    for key, value in IDENT.items():
        monkeypatch.setenv(key, value)
    head = private_code(fx)

    def check(path, *_args):
        move(fx)
        return "7 passed in 0.01s"
    monkeypatch.setattr(mt, "run_required_check", check)
    return head, lambda: mt.merge(str(fx.main), "issue/private", head, BRIEF, local=True)


def test_a_local_branch_is_merged_again_after_a_board_only_move(fx, monkeypatch, capsys):
    head, run = local_moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    assert run() == mt.EXIT_OK, capsys.readouterr().out
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert FROM_HERE in message and "moved on the board only" in message
    assert git(fx.remote, "rev-parse", fx.origin_main() + "^2") == head
    assert origin_refs(fx) == ["refs/heads/main"]


def test_a_rejected_push_of_a_local_branch_puts_no_ref_of_it_on_origin(fx, monkeypatch, capsys):
    def move(f):
        git(f.work, "tag", "-a", "-m", "a tag on the branch", "private-tag", "issue/private")
        git(f.main, "fetch", "-q", str(f.work), "refs/tags/private-tag:refs/tags/private-tag")
        git(f.main, "config", "push.followTags", "true")
        f.records({"tools/race.py": "X = 1\n"})
    _head, run = local_moving_merge(fx, monkeypatch, move)
    assert run() == mt.EXIT_PUSH_REJECTED, capsys.readouterr().out
    assert origin_refs(fx) == ["refs/heads/main"]


def test_a_local_branch_not_at_the_named_head_is_refused(fx):
    first = private_code(fx)
    fx.commit({"tools/thing.py": "X = 2\n"}, push=False)
    git(fx.main, "fetch", "-q", str(fx.work), "+refs/heads/issue/private:refs/heads/issue/private")
    refused(fx.run("issue/private", first, extra=LOCAL), fx, fx.origin_main(),
            "the local branch issue/private is at", "not at the head you named")
    not_on_origin(fx, first)


def test_a_missing_local_branch_is_refused(fx):
    refused(fx.run("issue/none", "a" * 40, extra=LOCAL), fx, fx.origin_main(), "no local branch issue/none")


@pytest.mark.parametrize("name", ["issue/private", "issue/Private"])
def test_local_branch_is_refused_when_origin_has_the_branch(fx, name):
    head = private_code(fx)
    git(fx.work, "push", "-q", "origin", "issue/private:refs/heads/" + name)  # the main checkout has not fetched it
    refused(fx.run("issue/private", head, extra=LOCAL), fx, fx.origin_main(), "public already",
            "without --local-branch")


def test_a_stale_tracking_ref_does_not_count_as_a_branch_on_origin(fx):
    head = private_code(fx)
    git(fx.main, "update-ref", "refs/remotes/origin/issue/private", head)
    proc = fx.run("issue/private", head, extra=LOCAL)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_local_branch_is_refused_when_origin_cannot_be_asked(fx, monkeypatch):
    head = private_code(fx)
    real = mt.git

    def failing(args, cwd, *rest, **kw):
        if args[0] == "ls-remote":
            return subprocess.CompletedProcess(args, 128, b"", b"fatal: unreachable")
        return real(args, cwd, *rest, **kw)
    monkeypatch.setattr(mt, "git", failing)
    before = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        mt.merge(str(fx.main), "issue/private", head, BRIEF, local=True)
    assert "cannot ask origin" in str(caught.value) and "fatal: unreachable" in str(caught.value)
    assert fx.origin_main() == before
    not_on_origin(fx, head)


def test_without_the_option_a_branch_that_is_only_local_is_refused_and_the_option_named(fx):
    head = private_code(fx)
    refused(fx.run("issue/private", head), fx, fx.origin_main(), "cannot fetch", "--local-branch")
    not_on_origin(fx, head)


def test_a_branch_that_is_nowhere_is_not_told_about_the_option(fx):
    out = refused(fx.run("issue/none", "a" * 40), fx, fx.origin_main(), "cannot fetch")
    assert "--local-branch" not in out
