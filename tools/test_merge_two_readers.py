"""Tests for the merge tool's list `risky` (ticket T-6 of brief atrio-20261225-1): a change to a path on it needs two
readers, any other change one.

Made-up repositories only, and each run is the tool's own `merge` in this process. The suite and the guard probe are
stood in for: neither is what these tests are about, and test_merge.py runs both.
"""
import json
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import merge as mt  # noqa: E402
import merge_github as mg  # noqa: E402
import record_review  # noqa: E402
import test_merge as tm  # noqa: E402  (its helpers; importing the module collects none of its tests here)
import test_merge_config as tc  # noqa: E402
import test_merge_github as tg  # noqa: E402

git, front, BRIEF = tm.git, tm.front, tm.BRIEF
no_machine_list = tm.no_machine_list  # autouse: these runs never read this machine's private list
clock = tg.clock
BRANCH = "issue/change"
RISKY = ["tools/core/**", "docs/rules.md"]
CORE = {"tools/core/a.py": "X = 1\n"}
A, B, C = "a1111111", "b2222222", "c3333333"


def verdict(head, reader=None, result="PASS", must_fix=(), **more):
    fields = dict(brief=BRIEF, branch=BRANCH, head=head, stage=2, verdict=result, must_fix=list(must_fix))
    fields.update(more)
    if reader is not None:
        fields["reader"] = reader
    return front(**fields)


def waiver(head, finding, reader=None, owner="CTO", brief=BRIEF):
    fields = dict(kind="waiver", brief=brief, branch=BRANCH, head=head, finding=finding, owner=owner, reason="a test")
    if reader is not None:
        fields["reader"] = reader
    return front(**fields)


class World:
    """A made-up project. `write` puts records on origin at once; `review` and `waive` keep theirs for the next merge,
    which puts them there in one commit."""
    branch = BRANCH

    def __init__(self, fx, write):
        self.fx, self.write, self.kept = fx, write, {}

    def review(self, name, *args, **kw):
        self.kept["board/reviews/%s.md" % name] = verdict(*args, **kw)

    def waive(self, name, *args, **kw):
        self.kept["board/decisions/%s.md" % name] = waiver(*args, **kw)

    def put_kept(self):
        if self.kept:
            self.write(self.kept)
            self.kept = {}

    def merge(self, head, brief=BRIEF, **kw):
        self.put_kept()
        return mt.merge(str(self.fx.main), self.branch, head, brief, **kw)

    def merges(self, head, **kw):
        assert self.merge(head, **kw) == mt.EXIT_OK
        lines = git(self.fx.remote, "log", "-1", "--format=%B", self.fx.origin_main()).splitlines()
        return [line for line in lines if line.startswith(("Verdict: ", "Record: "))]

    def refused(self, head, *needles, **kw):
        self.put_kept()
        before = self.fx.origin_main()
        with pytest.raises(mt.Refusal) as caught:
            self.merge(head, **kw)
        text = str(caught.value)
        assert self.fx.origin_main() == before, "a refusal changed origin"
        assert self.fx.worktrees() == 1, "a scratch worktree was left behind"
        for needle in needles:
            assert needle in text, text
        return text


@pytest.fixture
def project(tmp_path, monkeypatch):
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(mt, "run_required_check", lambda *_a: "1 passed in 0.01s")
    monkeypatch.setattr(mt, "run_marked_tests", lambda *_a: "1 passed in 0.01s")
    monkeypatch.setattr(mt, "check_guard_starts", lambda *_a: None)

    def make(risky=RISKY, **keys):
        config = json.loads(json.dumps(tm.REAL_CONFIG))
        config.update(keys)
        if risky is not None:
            config["risky"] = risky
        fx = tm.Fixture(tmp_path, config=config, seed={"tools/core/old.py": "OLD = 1\n", "docs/rules.md": "rules\n"})
        return World(fx, fx.records)
    return make


@pytest.fixture
def world(project):
    return project()


# ------------------------------------------------------------------------------------- a normal change


def test_a_normal_change_merges_on_one_verdict_with_or_without_a_reader(world):
    head = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.refused(head, "no verdict names %s at %s" % (BRANCH, head))
    world.review("v", head)
    assert world.merges(head) == ["Verdict: board/reviews/v.md"]


def test_a_normal_docs_change_needs_no_verdict(world):
    head = world.fx.branch(BRANCH, {"docs/other.md": "x\n"})
    assert world.merges(head) == ["Verdict: none (docs-only branch)"]


def test_two_readers_who_both_pass_one_normal_head_merge_and_a_failed_one_is_not_outvoted(world):
    head = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.review("a", head, A)
    world.review("b", head, B, "FAIL", [1])
    world.refused(head, "Must-fix 1 of board/reviews/b.md is not waived at %s (reader %s)" % (head[:8], B))
    world.review("b", head, B, "PASS-WITH-MINORS")
    assert world.merges(head) == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md"]


@pytest.mark.parametrize("first,second,needle", [
    (None, None, "the header of board/reviews/a.md, board/reviews/b.md lacks the line `reader:"),
    (A, None, "the header of board/reviews/b.md lacks the line `reader:"),
    (A, "not an id", "the header of board/reviews/b.md lacks the line `reader:"),
    (A, A, "reader %s has more than one of them" % A),
    (A, "agent-" + A.upper(), "reader %s has more than one of them" % A)])
def test_two_verdicts_on_one_head_count_only_from_two_named_readers(world, first, second, needle):
    head = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.review("a", head, first)
    world.review("b", head, second)
    world.refused(head, "more than one verdict file names %s at %s" % (BRANCH, head[:8]), needle)


def test_two_verdicts_of_two_briefs_ask_for_the_brief(world):
    head = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.review("a", head, A)
    world.review("b", head, B, brief="brief-2")
    world.refused(head, "--brief", brief=None)
    assert world.merges(head) == ["Verdict: board/reviews/a.md"]


# ------------------------------------------------------------------------------------- docs after the last code


@pytest.fixture(params=["no list", "a list that names nothing here", "a risky change"])
def docs_after(request, project):
    """A branch whose last two commits touch docs only: `code` is the last commit that needs a verdict, `docs` the one
    after it, `head` the last. `second` is the other reader's pass, which only a risky change needs."""
    risky = request.param == "a risky change"
    world = project(None if request.param == "no list" else RISKY)
    world.code = world.fx.branch(BRANCH, CORE if risky else {"tools/thing.py": "X = 1\n"})
    world.docs = world.fx.commit({"docs/page.md": "one\n"})
    world.head = world.fx.commit({"docs/page.md": "two\n"})

    def second(at):
        if risky:
            world.review("second", at, B)
        return ["Record: board/reviews/second.md"] if risky else []
    world.second = second
    return world


@pytest.mark.parametrize("at", ["docs", "head"])
def test_a_pass_on_a_later_docs_commit_counts(docs_after, at):
    commit = getattr(docs_after, at)
    docs_after.review("a", commit, A)
    more = docs_after.second(commit)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a.md"] + more


def test_a_pass_that_names_no_reader_counts_on_a_later_docs_commit_too(project):
    world = project(None)
    world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    head = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", head)
    assert world.merges(head) == ["Verdict: board/reviews/a.md"]


@pytest.mark.parametrize("stage", [1, 2])
@pytest.mark.parametrize("who", [A, C])
def test_a_fail_on_a_later_docs_commit_blocks_whoever_said_it(docs_after, who, stage):
    docs_after.review("a", docs_after.code, A)
    docs_after.second(docs_after.code)
    docs_after.review("late", docs_after.docs, who, "FAIL", [1], stage=stage)
    docs_after.refused(docs_after.head, "board/reviews/late.md", docs_after.docs[:8])


def test_a_pass_on_a_later_docs_commit_answers_the_same_readers_fail(docs_after):
    docs_after.review("a", docs_after.code, A, "FAIL", [1])
    more = docs_after.second(docs_after.docs)
    docs_after.refused(docs_after.head, "Must-fix 1 of board/reviews/a.md is not waived at " + docs_after.code[:8])
    docs_after.review("a2", docs_after.docs, A)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a2.md"] + more


def test_the_newest_of_three_answers_of_one_reader_counts(docs_after):
    docs_after.review("a", docs_after.code, A)
    docs_after.review("a2", docs_after.docs, A, "FAIL", [1])
    docs_after.review("a3", docs_after.head, A)
    more = docs_after.second(docs_after.code)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a3.md"] + more


def test_a_fail_on_a_later_docs_commit_is_waived_at_that_commit(docs_after):
    docs_after.review("a", docs_after.docs, A, "FAIL", [1])
    more = docs_after.second(docs_after.docs)
    docs_after.waive("w", docs_after.code, 1)  # it names another commit than the verdict
    docs_after.refused(docs_after.head, "Must-fix 1 of board/reviews/a.md is not waived at " + docs_after.docs[:8])
    docs_after.waive("w", docs_after.docs, 1)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a.md"] + more + [
        "Record: board/decisions/w.md"]


def test_a_stage_one_pass_on_a_later_docs_commit_takes_nothing_back(docs_after):
    docs_after.review("a", docs_after.code, A)
    more = docs_after.second(docs_after.code)
    docs_after.review("late", docs_after.docs, A, stage=1)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a.md"] + more


def test_a_stage_one_pass_does_not_count_beside_its_readers_whole_reading_of_the_same_commit(docs_after):
    docs_after.review("begun", docs_after.code, A, stage=1)
    docs_after.review("a", docs_after.code, A)
    more = docs_after.second(docs_after.docs)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a.md"] + more


def test_a_stage_one_pass_of_another_reader_is_refused_beside_a_whole_reading(docs_after):
    docs_after.review("begun", docs_after.code, C, stage=1)
    docs_after.review("a", docs_after.code, A)
    docs_after.second(docs_after.docs)
    docs_after.refused(docs_after.head, "board/reviews/begun.md")


def test_a_later_verdict_settles_two_of_the_same_reader_at_one_commit(docs_after):
    docs_after.review("a", docs_after.code, A)
    docs_after.review("a2", docs_after.code, A, "FAIL", [1])
    more = docs_after.second(docs_after.docs)
    docs_after.refused(docs_after.head, "more than one verdict", "board/reviews/a.md", "board/reviews/a2.md")
    docs_after.review("a3", docs_after.docs, A)
    assert docs_after.merges(docs_after.head) == ["Verdict: board/reviews/a3.md"] + more


def test_two_passed_and_one_of_them_failed_a_later_docs_commit(docs_after):
    docs_after.review("a", docs_after.code, A)
    docs_after.review("b", docs_after.code, B)
    docs_after.review("late", docs_after.docs, B, "FAIL", [1])
    docs_after.refused(docs_after.head, "Must-fix 1 of board/reviews/late.md is not waived at " + docs_after.docs[:8])


def test_one_reader_twice_on_a_later_docs_commit_is_refused(docs_after):
    docs_after.review("a", docs_after.code, A)
    docs_after.second(docs_after.code)
    docs_after.review("late", docs_after.docs, A)
    docs_after.review("late2", docs_after.docs, A, "FAIL", [1])
    docs_after.refused(docs_after.head, "more than one verdict", "board/reviews/late.md", "board/reviews/late2.md")


def test_a_verdict_that_names_no_reader_beside_one_on_another_commit_is_refused(docs_after):
    docs_after.review("a", docs_after.code, A)
    docs_after.second(docs_after.code)
    docs_after.review("late", docs_after.docs)
    docs_after.refused(docs_after.head, "the header of board/reviews/late.md lacks the line `reader:")


def test_two_verdicts_that_name_no_reader_are_not_taken_for_one_readers(docs_after):
    docs_after.review("a", docs_after.code, None, "FAIL", [1])
    docs_after.review("a2", docs_after.docs)
    docs_after.refused(docs_after.head, "the header of board/reviews/a.md, board/reviews/a2.md lacks the line `reader:")


def test_code_after_the_docs_commit_needs_a_new_verdict(docs_after):
    docs_after.review("a", docs_after.docs, A)
    docs_after.second(docs_after.docs)
    head = docs_after.fx.commit({"tools/thing.py": "X = 2\n"})
    docs_after.refused(head, "no verdict names %s at %s" % (BRANCH, head))


def test_two_readers_who_passed_different_commits_since_the_last_code_are_two(world):
    code = world.fx.branch(BRANCH, CORE)
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", code, A)
    world.review("b", docs, B)
    assert world.merges(docs) == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md"]


def test_without_a_list_two_readers_count_on_different_commits_and_never_on_one(project):
    world = project(None)
    code = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", docs, A)
    world.review("b", docs, B)
    assert world.refused(docs) == "more than one verdict file names %s at %s: board/reviews/a.md, board/reviews/b.md" \
        % (BRANCH, docs[:8])
    world.review("a", code, A)
    assert world.merges(docs) == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md"]


def test_a_waiver_without_a_reader_is_for_the_one_who_failed_at_its_commit(world):
    code = world.fx.branch(BRANCH, CORE)
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", code, A, "FAIL", [1])
    world.review("b", docs, B, "FAIL", [1])
    world.waive("w", code, 1)
    text = world.refused(docs, "Must-fix 1 of board/reviews/b.md is not waived at %s (reader %s)" % (docs[:8], B))
    assert "board/reviews/a.md" not in text and "more than one verdict failed" not in text


def test_a_waiver_that_named_no_reader_where_two_failed_fits_neither_after_one_of_them_passed(world):
    code = world.fx.branch(BRANCH, CORE)
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", code, A, "FAIL", [1])
    world.review("b", code, B, "FAIL", [1])
    world.waive("w", code, 1)
    world.review("a2", docs, A)
    world.refused(docs, "Must-fix 1 of board/reviews/b.md is not waived at %s (reader %s)" % (code[:8], B),
                  "more than one verdict failed at that commit")


def test_a_stage_one_pass_does_not_answer_the_same_readers_stage_one_fail(docs_after):
    docs_after.review("a", docs_after.code, A, "FAIL", [1], stage=1)
    docs_after.second(docs_after.code)
    docs_after.review("a2", docs_after.docs, A, stage=1)
    docs_after.refused(docs_after.head, "the verdict board/reviews/a.md at %s" % docs_after.code[:8], "stage-1")


def test_the_mends_may_be_passed_on_a_docs_commit_after_them(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("b", first, B, "FAIL", [1])
    world.fx.commit({"tools/core/a.py": "X = 2\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("b2", docs, B)
    assert world.merges(docs) == ["Verdict: board/reviews/b2.md", "Record: board/reviews/a.md",
                                  "Record: board/reviews/b.md"]


def test_a_fail_of_another_brief_on_a_later_docs_commit_blocks(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("b", first, B, "FAIL", [1])
    code = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("b2", code, B)
    world.review("c", docs, C, "FAIL", [1], brief="brief-2")
    world.refused(docs, "reader %s failed it at %s (board/reviews/c.md, stage 2)" % (C, docs))


def test_one_pass_on_a_docs_commit_asks_for_the_second_at_the_last_commit_that_needs_one(world):
    code = world.fx.branch(BRANCH, CORE)
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", docs, A)
    world.refused(docs, "Only reader %s passed at the last head, %s" % (A, code),
                  "Missing: a passing verdict of a second reader at " + code)


def test_a_fail_of_another_brief_is_answered_on_a_later_docs_commit(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("b", first, B, "FAIL", [1])
    code = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("b2", code, B)
    world.review("c", code, C, "FAIL", [1], brief="brief-2")
    world.refused(docs, "reader %s failed it at %s (board/reviews/c.md, stage 2)" % (C, code),
                  "passes a later commit up to " + docs)
    world.review("c2", docs, C, brief="brief-2")
    assert world.merges(docs) == ["Verdict: board/reviews/b2.md", "Record: board/reviews/a.md",
                                  "Record: board/reviews/b.md"]


def test_verdicts_of_two_briefs_since_the_last_code_ask_for_the_brief(world):
    code = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", code, A)
    world.review("a2", docs, A, brief="brief-2")
    world.refused(docs, "--brief", brief=None)
    assert world.merges(docs) == ["Verdict: board/reviews/a.md"]


# ------------------------------------------------------------------------------------- a verdict under another brief


@pytest.fixture
def other_brief(docs_after):
    """`docs_after`, passed under the brief of the merge; `fail` puts a FAIL under another one on record."""
    docs_after.review("a", docs_after.code, A)
    docs_after.passed = ["Verdict: board/reviews/a.md"] + docs_after.second(docs_after.code)
    docs_after.fail = lambda at, who=C, **more: docs_after.review("c", at, who, "FAIL", [1], brief="brief-2", **more)
    return docs_after


@pytest.mark.parametrize("at,who,stage", [("code", C, 2), ("docs", C, 1), ("head", None, 2), ("docs", A, 2)])
def test_a_fail_under_another_brief_blocks_whoever_said_it(other_brief, at, who, stage):
    at = getattr(other_brief, at)
    other_brief.fail(at, who, stage=stage)
    text = other_brief.refused(other_brief.head, "%s failed it at %s (board/reviews/c.md, stage %d) under brief brief-2" % (
        "reader " + who if who else "a reader whom the record does not name", at, stage))
    # from the last head on nobody else's pass is a way out
    assert "is waived under that brief: " in text and "a second reader passes" not in text


@pytest.mark.parametrize("brief", [BRIEF, "brief-2"])
def test_a_fail_under_another_brief_is_answered_by_the_same_readers_later_pass(other_brief, brief):
    other_brief.fail(other_brief.docs)
    other_brief.review("c0", other_brief.code, C, brief="brief-2")
    other_brief.refused(other_brief.head, "reader %s failed it at %s" % (C, other_brief.docs))  # that pass came before
    other_brief.review("c2", other_brief.head, C, brief=brief)
    lines = other_brief.merges(other_brief.head)
    assert lines[:1] == other_brief.passed[:1] and len(lines) == len(set(lines))
    assert set(lines[1:]) == set(other_brief.passed[1:]) | (
        {"Record: board/reviews/c.md", "Record: board/reviews/c2.md"} if brief == BRIEF else set())


def test_the_one_who_answers_a_fail_under_another_brief_may_carry_the_merge(world):
    code = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    docs = world.fx.commit({"docs/page.md": "one\n"})
    world.review("a", code, A, "FAIL", [1], brief="brief-2")
    world.review("a2", docs, A)
    assert world.merges(docs) == ["Verdict: board/reviews/a2.md", "Record: board/reviews/a.md"]


def test_a_waived_fail_under_the_brief_at_hand_answers_like_a_pass(other_brief):
    other_brief.fail(other_brief.code)
    other_brief.review("c2", other_brief.docs, C, "FAIL", [1])
    other_brief.refused(other_brief.head, "Must-fix 1 of board/reviews/c2.md is not waived")
    other_brief.waive("w", other_brief.docs, 1)
    assert {"Record: board/reviews/c.md", "Record: board/reviews/c2.md", "Record: board/decisions/w.md"} < set(
        other_brief.merges(other_brief.head))


def test_a_fail_under_another_brief_is_waived_under_that_brief(other_brief):
    other_brief.fail(other_brief.code)
    other_brief.waive("w", other_brief.code, 1)
    other_brief.refused(other_brief.head, "Must-fix 1 of board/reviews/c.md is not waived")
    other_brief.waive("w", other_brief.code, 1, brief="brief-2")
    assert other_brief.merges(other_brief.head) == other_brief.passed + [
        "Record: board/reviews/c.md", "Record: board/decisions/w.md"]


@pytest.mark.parametrize("stage,must_fix", [(2, [1]), (1, [])])
def test_a_fail_without_a_reader_is_answered_the_way_the_refusal_says(other_brief, stage, must_fix):
    def fail(reader):
        other_brief.review("c", other_brief.docs, reader, "FAIL", must_fix, stage=stage, brief="brief-2")
    fail(None)
    other_brief.review("c2", other_brief.head, C, brief="brief-2")
    other_brief.refused(other_brief.head, "until the record has the line `reader: <the reader's agent id>` and that reader "
                                          "passes a later commit up to " + other_brief.head)
    fail(C)
    assert other_brief.merges(other_brief.head) == other_brief.passed


@pytest.mark.parametrize("risky", [None, RISKY])
def test_whose_waiver_it_is_counts_only_with_a_list(project, risky):
    world = project(risky)
    code = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.review("a", code, A)
    world.review("c", code, C, "FAIL", [1], brief="brief-2")
    world.waive("w", code, 1, A, brief="brief-2")
    if risky:
        world.refused(code, "board/decisions/w.md names another reader")
    else:
        assert len(world.merges(code)) == 3


def test_a_pass_under_another_brief_carries_nothing(docs_after):
    docs_after.review("a", docs_after.code, A, brief="brief-2")
    docs_after.refused(docs_after.head, "no verdict names %s at %s" % (BRANCH, docs_after.code))


def test_a_fail_under_another_brief_before_the_last_head_does_not_hold_a_normal_change(world):
    first = world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    world.review("c", first, C, "FAIL", [1], brief="brief-2")
    code = world.fx.commit({"tools/thing.py": "X = 2\n"})
    world.review("a", code, A)
    assert world.merges(code) == ["Verdict: board/reviews/a.md"]


# ------------------------------------------------------------------------------------- a risky change


def test_a_risky_change_needs_a_second_reader_at_its_head(world):
    head = world.fx.branch(BRANCH, CORE)
    world.refused(head, "no verdict names %s at %s" % (BRANCH, head), "two different readers", "'tools/core/a.py'")
    world.review("a", head, A)
    world.refused(head, "'tools/core/a.py', on the list `risky`", "Only reader %s passed at the last head, %s" % (
        A, head), "Missing: a passing verdict of a second reader at " + head)
    world.review("b", head, B)
    assert world.merges(head) == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md"]


def test_a_risky_change_with_a_verdict_that_names_no_reader_says_so(world):
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head)
    world.refused(head, "board/reviews/a.md", "lacks the line `reader:", "a second reader at " + head)


def test_the_same_reader_twice_is_not_two(world):
    first = world.fx.branch(BRANCH, CORE)
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("one", first, A)
    world.review("two", head, "agent-" + A)
    world.refused(head, "Only reader %s passed" % A)


def test_the_second_reader_passes_the_mend_he_asked_for(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("b", first, B, "FAIL", [1])
    world.refused(first, "Must-fix 1 of board/reviews/b.md is not waived at %s (reader %s)" % (first[:8], B))
    world.fx.commit({"tools/core/a.py": "X = 2\n"})
    mend = world.fx.commit({"tools/thing.py": "Y = 2\n"})
    world.refused(mend, "no verdict names %s at %s" % (BRANCH, mend))
    world.review("b2", mend, B)
    head = world.fx.commit({"docs/later.md": "a docs commit after the last reading\n"})
    assert world.merges(head) == ["Verdict: board/reviews/b2.md", "Record: board/reviews/a.md",
                                  "Record: board/reviews/b.md"]


@pytest.mark.parametrize("b_first", [None, dict(stage=1, result="FAIL"), dict(brief="brief-2")])
def test_an_early_pass_does_not_count_where_the_last_reader_has_no_whole_reading(world, b_first):
    """A early and small, B at the end only; the same as B's first answer never put on record."""
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    if b_first:
        world.review("b", first, B, **b_first)
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.refused(head, "Only reader %s passed at the last head, %s" % (B, head),
                  "reader %s passed at %s (board/reviews/a.md), where reader %s has no stage-2 verdict on record" % (
                      A, first[:8], B), "the earlier reader must read again at " + head)
    world.review("a2", head, A)
    assert world.merges(head) == ["Verdict: board/reviews/a2.md", "Record: board/reviews/b2.md"]


@pytest.mark.parametrize("other", [dict(result="FAIL", must_fix=[1]), dict(stage=1)])
def test_an_earlier_reader_who_did_not_pass_is_no_second_one(world, other):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A, **other)
    world.review("b", first, B, "FAIL", [1])
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.refused(head, "Only reader %s passed" % B)


def test_an_earlier_reader_with_two_answers_at_one_commit_is_no_second_one(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("a-too", first, A, "FAIL", [1])
    world.review("b", first, B)
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.refused(head, "Only reader %s passed" % B)


# ------------------------------------------------------------------------------------- after the commit both read


@pytest.fixture
def met(world):
    """A risky branch at whose first commit A passed and B did not: what comes after it is for B to see."""
    world.first = world.fx.branch(BRANCH, CORE)
    world.review("a", world.first, A)
    world.review("b", world.first, B, "FAIL", [1])
    return world


MET = ["Record: board/reviews/a.md", "Record: board/reviews/b.md"]


def test_a_new_name_on_the_list_after_the_commit_both_read_needs_both_again(met):
    middle = met.fx.commit({"tools/core/a.py": "X = 2\n", "tools/core/new.py": "N = 1\n"})
    head = met.fx.commit({"tools/core/new.py": "N = 2\n"})
    met.review("b2", head, B)
    text = met.refused(head, "Readers %s and %s both read %s, but the branch touches 'tools/core/new.py', on the list "
                       "`risky`, only after it. Missing: a passing verdict of a second reader at %s" % (
                           A, B, met.first, head))
    assert "touches 'tools/core/a.py'" not in text
    met.review("a2", middle, A)
    met.review("b1", middle, B, "FAIL", [1])  # both read a later commit that has the file
    assert met.merges(head) == ["Verdict: board/reviews/b2.md", "Record: board/reviews/a2.md",
                                "Record: board/reviews/b1.md"]


def test_two_passes_at_the_last_head_are_enough_for_a_new_name_and_after_a_fail(met):
    middle = met.fx.commit({"tools/core/new.py": "N = 1\n"})
    met.review("c", middle, C, "FAIL", [1])
    head = met.fx.commit({"tools/core/new.py": "N = 2\n"})
    met.review("a2", head, A)
    met.review("b2", head, B)
    assert met.merges(head) == ["Verdict: board/reviews/a2.md", "Record: board/reviews/b2.md"]


def test_a_listed_file_touched_again_after_the_commit_both_read_stays_with_the_last_reader(met):
    met.fx.commit({"tools/core/a.py": "X = 2\n"})
    head = met.fx.commit({"tools/core/a.py": "X = 3\n", "tools/off_the_list.py": "Y = 1\n"})
    met.review("b2", head, B)
    assert met.merges(head) == ["Verdict: board/reviews/b2.md"] + MET


@pytest.mark.parametrize("who,stage", [(A, 2), (C, 2), (C, 1)])
def test_a_later_fail_by_another_reader_blocks_until_he_passes_a_later_commit(met, who, stage):
    failed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    met.review("later", failed, who, "FAIL", [1], stage=stage)
    passed = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    head = met.fx.commit({"tools/core/a.py": "X = 4\n"})
    met.review("b2", head, B)
    needle = "reader %s failed it at %s (board/reviews/later.md, stage %d)" % (who, failed, stage)
    met.refused(head, needle, "both read " + met.first)
    other = C if who == A else A
    met.review("mended", passed, other)  # another reader's pass answers nothing, nor does a stage-1 one
    met.refused(head, needle)
    met.review("mended", passed, who, stage=1)
    met.refused(head, needle)
    met.review("mended", passed, who)
    assert met.merges(head) == ["Verdict: board/reviews/b2.md"] + MET + [
        "Record: board/reviews/later.md", "Record: board/reviews/mended.md"]


def test_a_pass_before_the_later_fail_does_not_answer_it(met):
    passed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    failed = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    head = met.fx.commit({"tools/core/a.py": "X = 4\n"})
    met.review("c", passed, C)
    met.review("c2", failed, C, "FAIL", [1])
    met.review("b2", head, B)
    met.refused(head, "reader %s failed it at %s" % (C, failed))


@pytest.mark.parametrize("stage", [1, 2])
def test_a_later_fail_is_answered_by_a_waiver_of_each_must_fix(met, stage):
    failed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    met.review("c", failed, C, "FAIL", [1, 2], stage=stage, ceo_only=[2])
    head = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    met.review("b2", head, B)
    met.waive("w1", failed, 1)
    met.refused(head, "reader %s failed it at %s" % (C, failed), "Must-fix 2 of board/reviews/c.md is not waived")
    met.waive("w2", failed, 2)
    met.refused(head, "only the CEO may waive it")
    met.waive("w2", failed, 2, owner="CEO")
    assert met.merges(head) == ["Verdict: board/reviews/b2.md"] + MET + [
        "Record: board/reviews/c.md", "Record: board/decisions/w1.md", "Record: board/decisions/w2.md"]


def test_a_later_fail_at_the_last_head_blocks_though_it_names_another_brief(met):
    head = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    met.review("b2", head, B)
    met.review("c", head, C, "FAIL", [1], brief="brief-2")
    met.refused(head, "reader %s failed it at %s" % (C, head))


def test_a_later_fail_that_a_waiver_cannot_answer_says_why(met):
    failed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    head = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    met.review("b2", head, B)
    met.waive("w", failed, 1, C)
    met.review("c", failed, C, "FAIL", stage=1)
    met.refused(head, "reader %s failed it at %s" % (C, failed), "it names no Must-fix that could be waived")
    met.review("c", failed, C, "FAIL", [1])
    met.review("c-too", failed, C, "FAIL", [1])
    met.refused(head, "the same reader failed it twice there")


def test_a_later_fail_without_a_reader_blocks(met):
    failed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    met.review("who", failed, None, "FAIL", [1])
    head = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    met.review("b2", head, B)
    met.refused(head, "a reader whom the record does not name failed it at %s (board/reviews/who.md" % failed)


def test_the_last_readers_own_later_fail_and_a_fail_before_the_commit_both_read_do_not_block(world):
    gone = world.fx.branch(BRANCH, CORE)
    world.review("c", gone, C, "FAIL", [1])
    both = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("a", both, A)
    world.review("b", both, B, "FAIL", [1])
    again = world.fx.commit({"tools/core/a.py": "X = 3\n"})
    world.review("b1", again, B, "FAIL", [1])
    head = world.fx.commit({"tools/core/a.py": "X = 4\n"})
    world.review("b2", head, B)
    assert world.merges(head) == ["Verdict: board/reviews/b2.md"] + MET


@pytest.mark.parametrize("who,more", [(C, {}), (C, dict(stage=1)), (None, {}), (A, dict(brief="brief-2"))])
def test_a_fail_at_the_commit_both_read_blocks_a_later_head_too(met, who, more):
    met.review("c", met.first, who, "FAIL", [1], **more)
    head = met.fx.commit({"tools/off_the_list.py": "Y = 1\n"})
    met.review("b2", head, B)
    met.refused(head, "both read %s, but %s failed it at %s (board/reviews/c.md" % (
        met.first, "reader " + who if who else "a reader whom the record does not name", met.first),
        "passes a later commit up to %s, or each Must-fix is waived, or a second reader passes %s too" % (head, head))


@pytest.mark.parametrize("answer", ["a later pass", "a waiver", "two passes at the last head"])
def test_a_fail_at_the_commit_both_read_is_answered_like_a_later_one(met, answer):
    met.review("c", met.first, C, "FAIL", [1])
    middle = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    head = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    met.review("b2", head, B)
    if answer == "a later pass":
        met.review("c1", middle, C)
        more = MET + ["Record: board/reviews/c.md", "Record: board/reviews/c1.md"]
    elif answer == "a waiver":
        met.waive("w", met.first, 1)  # B failed that commit too, so this one does not say whose finding 1 it means
        met.refused(head, "reader %s failed it at %s" % (C, met.first))
        met.waive("w", met.first, 1, C)
        more = MET + ["Record: board/reviews/c.md", "Record: board/decisions/w.md"]
    else:
        met.review("c2", head, A)
        more = ["Record: board/reviews/c2.md"]
    assert met.merges(head) == ["Verdict: board/reviews/b2.md"] + more


def test_a_pass_beside_the_fail_at_one_commit_does_not_answer_it(met):
    failed = met.fx.commit({"tools/core/a.py": "X = 2\n"})
    met.review("c", failed, C, "FAIL", [1])
    met.review("c-too", failed, C)
    head = met.fx.commit({"tools/core/a.py": "X = 3\n"})
    met.review("b2", head, B)
    met.refused(head, "reader %s failed it at %s" % (C, failed))


def test_an_earlier_pass_that_names_no_reader_is_named(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first)
    world.review("b", first, B, "FAIL", [1])
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.refused(head, "Only reader %s passed" % B, "The header of board/reviews/a.md lacks the line `reader: ")
    world.review("a", first, A)
    assert world.merges(head) == ["Verdict: board/reviews/b2.md"] + MET


def test_the_last_readers_own_earlier_verdict_that_names_no_reader_is_named(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A)
    world.review("b", first, None, "FAIL", [1])
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.refused(head, "Only reader %s passed" % B, "The header of board/reviews/b.md lacks the line `reader: ",
                  "or reader %s's own verdict there" % B)
    world.review("b", first, B, "FAIL", [1])
    assert world.merges(head) == ["Verdict: board/reviews/b2.md"] + MET


@pytest.mark.parametrize("failed, b_read_it", [(True, True), (False, False)])
def test_a_verdict_that_the_missing_line_would_not_help_is_not_named(world, failed, b_read_it):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, None, *(["FAIL", [1]] if failed else []))
    if b_read_it:
        world.review("b", first, B)
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    assert "lacks the line" not in world.refused(head, "Only reader %s passed" % B)


# ------------------------------------------------------------------------------------- waivers


def test_one_waiver_does_not_open_two_faults(world):
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head, A, "FAIL", [1])
    world.review("b", head, B, "FAIL", [1])
    world.waive("w", head, 1)
    world.refused(head, *["Must-fix 1 of board/reviews/%s.md is not waived at %s (reader %s); more than one verdict "
                          "failed" % (name, head[:8], reader) for name, reader in (("a", A), ("b", B))])
    world.waive("w", head, 1, A)
    assert "board/reviews/a.md" not in world.refused(head, "Must-fix 1 of board/reviews/b.md")
    world.waive("w2", head, 1, B)
    assert world.merges(head) == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md",
                                  "Record: board/decisions/w.md", "Record: board/decisions/w2.md"]


def test_a_waiver_may_name_the_one_reader_who_failed_and_no_other(world):
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head, A, "FAIL", [1], ceo_only=[1])
    world.review("b", head, B)
    for wrong in (B, "not an id"):
        world.waive("w", head, 1, wrong, owner="CEO")
        world.refused(head, "Must-fix 1 of board/reviews/a.md", "board/decisions/w.md names another reader")
    world.waive("w", head, 1, A)
    world.refused(head, "only the CEO may waive it (board/reviews/a.md at %s (reader %s))" % (head[:8], A))
    world.waive("w", head, 1, owner="CEO")  # one failed verdict: the waiver need not name its reader
    assert "Record: board/decisions/w.md" in world.merges(head)


def test_an_earlier_pass_on_a_waiver_names_the_waiver_too(world):
    first = world.fx.branch(BRANCH, CORE)
    world.review("a", first, A, "FAIL", [1])
    world.review("b", first, B, "FAIL", [1])
    head = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", head, B)
    world.waive("w", first, 1)
    world.refused(head, "Only reader %s passed" % B)
    world.waive("w", first, 1, A)
    assert world.merges(head) == ["Verdict: board/reviews/b2.md", "Record: board/reviews/a.md",
                                  "Record: board/reviews/b.md", "Record: board/decisions/w.md"]


# ------------------------------------------------------------------------------------- what is risky


def risky_at(world, head, name):
    world.review("a", head, A)
    world.refused(head, repr(name) + ", on the list `risky`", "Only reader %s passed" % A)


def test_a_deleted_risky_file_is_a_risky_change(world):
    world.fx.branch(BRANCH, {"tools/thing.py": "X = 1\n"})
    git(world.fx.work, "rm", "-q", "tools/core/old.py")
    risky_at(world, world.fx.commit({}), "tools/core/old.py")


def test_a_risky_file_renamed_away_is_a_risky_change(world):
    world.fx.branch(BRANCH)
    git(world.fx.work, "mv", "tools/core/old.py", "tools/new.py")
    risky_at(world, world.fx.commit({}), "tools/core/old.py")


def test_a_risky_file_changed_and_taken_back_is_a_risky_change(world):
    world.fx.branch(BRANCH, {"tools/core/old.py": "OLD = 2\n"})
    risky_at(world, world.fx.commit({"tools/core/old.py": "OLD = 1\n", "tools/thing.py": "X = 1\n"}),
             "tools/core/old.py")


def test_letter_case_does_not_hide_a_risky_file(project):
    world = project(["Tools/CORE/**"])
    risky_at(world, world.fx.branch(BRANCH, {"tools/core/New.py": "X = 1\n"}), "tools/core/New.py")


def test_a_docs_file_on_the_list_is_read_like_code(world):
    head = world.fx.branch(BRANCH, {"docs/rules.md": "new rules\n"})
    world.refused(head, "no verdict names %s at %s, the last head that touched a non-docs or risky path" % (
        BRANCH, head), "'docs/rules.md'")
    risky_at(world, head, "docs/rules.md")
    world.review("b", head, B)
    later = world.fx.commit({"docs/rules.md": "newer rules\n"})
    world.refused(later, "no verdict names %s at %s" % (BRANCH, later))
    world.review("a2", later, A)
    world.review("b2", later, B)
    assert world.merges(later) == ["Verdict: board/reviews/a2.md", "Record: board/reviews/b2.md"]


# ------------------------------------------------------------------------------------- the list


def test_the_list_on_origin_holds_for_a_branch_made_before_it(project):
    world = project(None)
    head = world.fx.branch(BRANCH, CORE)
    config = json.loads((world.fx.main / ".claude" / "atrio.json").read_text(encoding="utf-8"))
    world.write({".claude/atrio.json": json.dumps(dict(config, risky=RISKY))})
    assert "risky" not in git(world.fx.work, "show", head + ":.claude/atrio.json")
    risky_at(world, head, "tools/core/a.py")


def test_a_list_that_is_not_on_origin_does_not_count(project):
    world = project(None)
    config = dict(json.loads((world.fx.main / ".claude" / "atrio.json").read_text(encoding="utf-8")), risky=RISKY)
    head = world.fx.branch(BRANCH, dict(CORE, **{".claude/atrio.json": json.dumps(config)}))
    world.review("a", head, A)
    text = world.refused(head, "governing path")  # a branch may not carry the config at all
    assert "risky" not in text and "reader" not in text
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head, A)
    world.put_kept()
    world.fx.put(world.fx.main, ".claude/atrio.json", json.dumps(config))  # the main checkout's own, not committed
    assert world.merges(head) == ["Verdict: board/reviews/a.md"]


def test_a_broken_list_refuses_every_merge(project):
    world = project(["tools/"])
    world.refused(world.fx.branch(BRANCH, {"docs/other.md": "x\n"}), "atrio.json risky: bad pattern 'tools/'")


@pytest.mark.parametrize("broken", [None, "tools/**", ["tools/"], ["tools\\core"], [""], [1], {"tools": 1}])
def test_a_list_in_any_other_form_is_broken(broken):
    for read in (mt.risky_patterns, mt.merge_settings):  # the setup check calls the second
        with pytest.raises(mt.Refusal, match="atrio.json risky"):
            read(dict(tm.REAL_CONFIG, risky=broken))


def test_an_empty_list_names_nothing_risky(project):
    world = project([])
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head)
    assert world.merges(head) == ["Verdict: board/reviews/a.md"]


def test_without_a_list_no_reader_line_is_read(project):
    world = project(None)
    head = world.fx.branch(BRANCH, CORE)
    world.review("a", head, A, "FAIL", [1])
    world.review("b", head, B)
    assert world.refused(head) == "more than one verdict file names %s at %s: board/reviews/a.md, board/reviews/b.md" \
        % (BRANCH, head[:8])
    git(world.fx.main, "rm", "-q", "board/reviews/b.md")
    world.waive("w", head, 1, B)
    assert world.merges(head) == ["Verdict: board/reviews/a.md", "Record: board/decisions/w.md"]


def test_the_line_record_review_writes_is_the_reader_this_tool_reads():
    """It refuses to write a record that read_verdict does not read as the answer, so `reader` is no part of that."""
    answer = verdict("a" * 40)
    record = record_review.with_reader(answer, A, record_review.read_answer(answer)).decode("utf-8")
    assert mt.read_reader(mt.parse_front_matter(record)) == A
    assert mt.read_reader(mt.parse_front_matter(answer)) is None
    for spelling in ("agent-" + A, "agent-agent-" + A, "AGENT-Agent-" + A.upper()):
        assert mt.read_reader(mt.parse_front_matter(verdict("a" * 40, spelling))) == A


# ------------------------------------------------------------------------------------- the smallest task (T-71)

TICKET = "board/tasks/TE-1/T-9.md"
ENOUGH = "One reader is enough only for"


def ticket(**change):
    fields = dict(kind="task", tid="T-9", state="in work", size="1 x 1", risky="no")
    fields.update(change)
    return front(**{key: value for key, value in fields.items() if value is not None})


@pytest.fixture
def small(world):
    """A branch of T-9 that touches the list, its ticket on origin, and one reader's pass, to be put there."""
    def make(branch="issue/T-9", text=ticket(), **more):
        world.branch = branch
        world.head = world.fx.branch(branch, CORE)
        if text is not None:
            world.write({TICKET: text})
        world.review("a", world.head, **{**dict(reader=A, brief="T-9", branch=branch), **more})
        return world
    return make


@pytest.mark.parametrize("branch", ["issue/T-9", "issue/T-9-r2"])
def test_the_smallest_task_merges_on_one_pass_and_the_message_names_its_ticket(small, branch):
    world = small(branch)
    assert world.merges(world.head, brief="T-9") == ["Verdict: board/reviews/a.md", "Record: " + TICKET]


@pytest.mark.parametrize("change, word", [
    (dict(size="2 x 1"), "`size: 1 x 1`"), (dict(size="1 x 2"), "`size: 1 x 1`"), (dict(size=None), "`size: 1 x 1`"),
    (dict(risky="yes"), "`risky: no`"), (dict(risky=None), "`risky: no`"), (dict(state="built"), "`state: in work`"),
    (dict(kind="epic"), "`kind: task`"), (dict(tid="T-8"), "`tid: T-9`")])
def test_a_ticket_that_says_anything_else_asks_for_two_and_names_the_line(small, change, word):
    world = small(text=ticket(**change))
    said = world.refused(world.head, "a second reader at " + world.head, ENOUGH, "%s does not say %s" % (TICKET, word),
                         brief="T-9")
    assert "2 x 1" not in said and "risky: yes" not in said  # a header's value is never shown


def test_without_exactly_one_readable_ticket_two_readers_are_asked_for(small):
    world = small(text=None)
    world.refused(world.head, ENOUGH, "no ticket T-9.md", brief="T-9")
    world.write({"board/tasks/TE-1/T-99.md": ticket()})
    world.refused(world.head, ENOUGH, "no ticket T-9.md", brief="T-9")
    world.write({TICKET: ticket() + "x", "board/tasks/single/T-9.md": ticket()})
    world.refused(world.head, ENOUGH, TICKET, "board/tasks/single/T-9.md", "more than one ticket", brief="T-9")
    git(world.fx.main, "rm", "-q", "board/tasks/single/T-9.md")
    world.write({TICKET: "---\nkind: task\n\nsize: 1 x 1\n---\n"})
    world.refused(world.head, ENOUGH, "the header of %s cannot be read" % TICKET, brief="T-9")


@pytest.mark.parametrize("branch, more, word", [
    ("issue/change", {}, "issue/change names no task"), ("issue/T-9x", {}, "issue/T-9x names no task"),
    ("issue/T-8", {}, "its verdict is for brief T-9, and the branch for T-8"),
    ("issue/T-9", dict(reader=None), "its verdict names no reader")])
def test_one_pass_is_enough_only_for_the_task_of_the_branch(small, branch, more, word):
    world = small(branch, **more)
    world.refused(world.head, ENOUGH, word, brief="T-9")


def test_a_waived_fail_is_no_pass_for_the_smallest_task(small):
    world = small(result="FAIL", must_fix=[1])
    world.write({"board/decisions/w.md": front(kind="waiver", brief="T-9", branch="issue/T-9", head=world.head,
                                               finding=1, owner="CTO", reason="a test")})
    world.refused(world.head, ENOUGH, "its one reader failed it", brief="T-9")


@pytest.mark.parametrize("fail", [
    dict(branch="issue/T-9-r2", reader=B), dict(reader=B), dict(reader=B, brief="brief-2"), dict(reader=None),
    dict(branch="issue/old", reader=B), dict(reader=B, stage=1)],
    ids=["second branch", "gone by a rebase", "another brief", "no reader", "the brief alone", "stage 1"])
def test_a_fail_of_anybody_else_under_the_tasks_number_asks_for_two(small, fail):
    world = small()
    world.review("late", "f" * 40, **{**dict(result="FAIL", must_fix=[1], brief="T-9", branch="issue/T-9"), **fail})
    world.refused(world.head, ENOUGH, "board/reviews/late.md", brief="T-9")


def test_a_fail_that_its_reader_passed_before_the_last_head_still_asks_for_two(small):
    world = small()
    world.review("b", world.head, B, "FAIL", [1], brief="T-9", branch="issue/T-9")
    world.put_kept()
    git(world.fx.main, "rm", "-q", "board/reviews/a.md")
    mend = world.fx.commit({"tools/core/a.py": "X = 2\n"})
    world.review("b2", mend, B, brief="T-9", branch="issue/T-9")
    last = world.fx.commit({"tools/core/a.py": "X = 3\n"})
    world.review("a2", last, A, brief="T-9", branch="issue/T-9")
    world.refused(last, ENOUGH, "board/reviews/b.md", brief="T-9")


def test_the_passing_readers_own_earlier_fail_and_one_of_another_task_do_not_ask_for_two(small):
    world = small()
    world.review("own", "f" * 40, A, "FAIL", [1], brief="T-9", branch="issue/T-9")
    world.review("other", "f" * 40, B, "FAIL", [1], brief="T-99", branch="issue/T-99")
    assert world.merges(world.head, brief="T-9") == ["Verdict: board/reviews/a.md", "Record: " + TICKET]


def test_two_readers_carry_the_smallest_task_as_any_other(small):
    world = small()
    world.review("b", world.head, B, brief="T-9", branch="issue/T-9")
    assert world.merges(world.head, brief="T-9") == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md"]


def test_a_ticket_called_risky_during_the_run_is_seen(small, monkeypatch):
    world = small()

    def check(*_args):
        world.write({TICKET: ticket(risky="yes")})
        return "1 passed in 0.01s"
    monkeypatch.setattr(mt, "run_required_check", check)
    with pytest.raises(mt.Refusal) as caught:
        world.merge(world.head, brief="T-9")
    assert "the base moved on the board only" in str(caught.value) and "`risky: no`" in str(caught.value)


def test_where_the_records_have_a_branch_of_their_own_no_ticket_is_read(project):
    world = project(records={"branch": tc.RECORDS_BRANCH, "path": "board"})
    world.write, world.branch = tc.Records(world.fx).write, "issue/T-9"
    head = world.fx.branch("issue/T-9", CORE)
    world.write({TICKET: ticket()})
    world.review("a", head, A, brief="T-9", branch="issue/T-9")
    world.refused(head, ENOUGH, "a branch of their own", brief="T-9")


# ------------------------------------------------------------------------------------- a move during the run


@pytest.fixture
def waiting(project, monkeypatch, clock):
    """A risky branch with two passes, on its way through `--on-github`; `during` runs in the wait. With `apart` the
    records are on a branch of their own."""
    def make(apart):
        keys = {"records": {"branch": tc.RECORDS_BRANCH, "path": "board"}} if apart else {}
        world = project(**keys)
        fx = world.fx
        if apart:
            world.records = tc.Records(fx)
            world.write = world.records.write
        monkeypatch.setattr(mt, "github_origin", lambda repo: ("o", "r"))
        monkeypatch.setattr(mt, "run_tests_github_skips", lambda path: "none is marked needs_claude")
        passing = "issue/candidate-change"
        world.during = lambda: None

        def runs(sha):
            world.during()
            return tg.listed("workflow_runs", [tg.a_run(sha, passing)])
        github = tg.GitHub(lambda: tg.passing_on_origin(fx, passing), runs)
        monkeypatch.setattr(mg, "Asker", lambda say: github)
        head = fx.branch(BRANCH, CORE)
        world.review("a", head, A)
        world.review("b", head, B)
        return world, head
    return make


def test_another_readers_record_taken_away_during_the_wait_is_seen(waiting):
    world, head = waiting(apart=True)
    world.during = lambda: world.records.remove("board/reviews/b.md")
    world.refused(head, "moved during the run", "Only reader %s passed" % A, on_github=True)


def test_another_readers_record_put_in_a_new_file_during_the_wait_is_seen(waiting):
    world, head = waiting(apart=True)

    def move():
        git(world.records.path, "mv", "board/reviews/b.md", "board/reviews/c.md")
        world.write({})
    world.during = move
    world.refused(head, "the records changed during the wait", on_github=True)


def test_another_reader_who_fails_it_during_the_wait_is_seen_on_the_integration_branch(waiting):
    world, head = waiting(apart=False)
    world.during = lambda: world.write({"board/reviews/b.md": verdict(head, B, "FAIL", [1])})
    with pytest.raises(mt.Refusal) as caught:
        world.merge(head, on_github=True)
    assert "the base moved on the board only" in str(caught.value) and "board/reviews/b.md" in str(caught.value)
    assert git(world.fx.remote, "log", "-1", "--format=%s", world.fx.origin_main()) == "records"


def test_the_same_records_in_another_order_refuse_nothing(waiting, monkeypatch):
    world, head = waiting(apart=True)
    world.review("c", head, C, "FAIL", [1, 2])
    world.write({"board/decisions/w%d.md" % n: waiver(head, 1 + n // 2, C) for n in range(4)})
    world.during = lambda: world.write({"board/reviews/note.md": "no record\n"})  # so that they are read again
    real, calls = mt.load_records, []

    def turned(*args):
        calls.append(args)
        found = real(*args)
        return found if len(calls) == 1 else tuple(kind[::-1] for kind in found)
    monkeypatch.setattr(mt, "load_records", turned)
    lines = world.merges(head, on_github=True)
    assert len(calls) == 2 and lines[:3] == ["Verdict: board/reviews/a.md", "Record: board/reviews/b.md",
                                             "Record: board/reviews/c.md"]


def test_the_program_refuses_and_merges_a_risky_change_from_end_to_end(tmp_path):
    fx = tm.Fixture(tmp_path, config=dict(tm.REAL_CONFIG, risky=RISKY))
    head = fx.branch(BRANCH, CORE)
    fx.records({"board/reviews/a.md": verdict(head, A)})
    tm.refused(fx.run(BRANCH, head), fx, fx.origin_main(), "REFUSED: ", "Only reader %s passed" % A, head)
    fx.records({"board/reviews/b.md": verdict(head, B)})
    proc = fx.run(BRANCH, head)
    assert proc.returncode == mt.EXIT_OK, proc.stdout + proc.stderr
