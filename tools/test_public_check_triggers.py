"""When the public check starts, which older run it ends and which systems a run takes (.github/workflows/check.yml,
backlog item 154).

Three rules are held: a push that changes only board files starts no run, only a newer push to an `issue/*` branch ends
an older run, and only a full run, on all three systems, gives its last job the name that the merge tool asks for. The
file is read as text, since the suite has no YAML parser; its expressions are then evaluated for the runs that matter.
"""
import json
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge as mt  # noqa: E402
import merge_github as mg  # noqa: E402
import check_parts  # noqa: E402

WORKFLOW = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "check.yml"
SMALL_NAME = "suite (every test, on Linux only)"


def _lines():
    text = WORKFLOW.read_text(encoding="utf-8")
    return [line.rstrip() for line in text.splitlines() if line.strip() and not line.strip().startswith("#")]


def _block(lines, key, indent=0):
    """The lines under `key:` at this indentation. Fails unless the key stands there exactly once."""
    head = " " * indent + key + ":"
    starts = [i for i, line in enumerate(lines) if line == head]
    assert len(starts) == 1, head
    body = []
    for line in lines[starts[0] + 1:]:
        if len(line) - len(line.lstrip()) <= indent:
            break
        body.append(line)
    return body


def test_only_a_push_of_board_files_alone_starts_no_run():
    on = _block(_lines(), "on")
    assert [line.strip() for line in on if re.match(r"  \S", line)] == ["push:", "pull_request:", "workflow_dispatch:"]
    # the whole push block: no `paths`, no second ignored path, no branch dropped
    assert [line.strip() for line in _block(on, "push", 2)] == [
        "branches:", "- main", "- 'issue/**'", "paths-ignore:", "- 'board/**'"]
    assert _block(on, "pull_request", 2) == []
    assert _block(on, "workflow_dispatch", 2) == []


def _group(template, event, ref, run_id):
    """The expression inside `${{ }}`, run for one event with GitHub's `case(test, then, else)` and `startsWith`."""
    def value(match):
        code = match.group(1).replace("&&", " and ").replace("||", " or ")
        code = code.replace("github.event_name", "event").replace("github.ref", "ref").replace("github.run_id", "run_id")
        names = {"event": event, "ref": ref, "run_id": run_id, "startsWith": str.startswith,
                 "case": lambda test, then, other: then if test else other}
        return str(eval(code.strip(), {"__builtins__": {}}, names))

    # GitHub compares group names without regard to case
    return re.sub(r"\$\{\{(.*?)\}\}", value, template).lower()


def _concurrency():
    lines = _lines()
    # one rule for the whole workflow: a job's own group would be shared by runs on main
    assert [line for line in lines if line.strip().startswith("concurrency:")] == ["concurrency:"]
    pairs = dict(line.strip().split(": ", 1) for line in _block(lines, "concurrency"))
    assert sorted(pairs) == ["cancel-in-progress", "group"]
    return pairs


def test_a_newer_push_to_an_issue_branch_ends_the_older_run():
    pairs = _concurrency()
    assert pairs["cancel-in-progress"] == "true"
    ref = "refs/heads/issue/a"
    assert _group(pairs["group"], "push", ref, 1) == _group(pairs["group"], "push", ref, 2)


def test_no_other_run_shares_a_group():
    group = _concurrency()["group"]
    runs = [
        ("push", "refs/heads/main"),
        ("push", "refs/heads/main"),  # not even a waiting run of main is replaced
        ("push", "refs/heads/issue/a"),
        ("push", "refs/heads/issue/b"),
        ("pull_request", "refs/pull/7/merge"),
        ("pull_request", "refs/pull/7/merge"),
        ("workflow_dispatch", "refs/heads/main"),
        ("workflow_dispatch", "refs/heads/issue/a"),
        ("workflow_dispatch", "refs/heads/issue/a"),
    ]
    names = [_group(group, event, ref, run_id) for run_id, (event, ref) in enumerate(runs, 1)]
    assert len(set(names)) == len(names), names


# ------------------------------------------------------------ full runs and small ones


def _value(code, event, ref, message):
    """A GitHub expression, worked out for one run: strings compare without regard to case in `startsWith` and
    `contains`, and a run that no push started has no head commit."""
    code = re.sub(r"!(?!=)", " not ", code.replace("&&", " and ").replace("||", " or "))
    for name, short in (("github.event.head_commit.message", "message"), ("github.event_name", "event"),
                        ("github.ref", "ref")):
        code = code.replace(name, short)
    names = {"event": event, "ref": ref, "message": message, "fromJSON": json.loads,
             "startsWith": lambda text, start: (text or "").lower().startswith(start.lower()),
             "contains": lambda text, part: part.lower() in (text or "").lower()}
    return eval(code.strip(), {"__builtins__": {}}, names)


def _by_the_rule(job):
    """The expressions of one job that hang on the last commit's message, each on one line."""
    found = re.findall(r"\$\{\{(.*?)\}\}", " ".join(line.strip() for line in _block(_lines(), job, 2)))
    return [code for code in found if "head_commit" in code]


def last_job_name(event, ref, message):
    codes = _by_the_rule("whole")
    return _value(codes[0], event, ref, message)


def _merge(result):
    """The message of a merge commit, as the merge tool writes it."""
    built = mt.Built("base", "tree", "T-1", None, [], {}, None, [], [], None)
    return mt.merge_message("issue/T-1", "a" * 40, built, result)


BY_GITHUB = _merge("GitHub's public check (%s), on the passing branch %sT-1" % (mg.WORKFLOW, mt.PASSING_PREFIX))
TESTED_HERE = _merge("10529 passed, 15 skipped, in 12 parts, each of 10544 tests once")
MAIN, WORK, CANDIDATE = "refs/heads/main", "refs/heads/issue/a", "refs/heads/" + mt.PASSING_PREFIX + "T-1"

# (event, ref, message of the last commit, a full run)
ROWS = {
    "the joined commit of a merge": ("push", CANDIDATE, BY_GITHUB, True),
    "a passing branch, no message": ("push", CANDIDATE, "", True),
    "a pull request": ("pull_request", "refs/pull/7/merge", None, True),
    "started by hand on main": ("workflow_dispatch", MAIN, None, True),
    "started by hand on a work branch": ("workflow_dispatch", WORK, None, True),
    "main after a merge tested on that computer": ("push", MAIN, TESTED_HERE, True),
    "main after a merge by GitHub's road": ("push", MAIN, BY_GITHUB, False),
    "a work branch that asks, below its first line": ("push", WORK, "A change\n\nTry it. [all systems]\n", True),
    "main, asked": ("push", MAIN, "Docs: a page [all systems]", True),
    "a push of docs to main": ("push", MAIN, "Docs: a page", False),
    "main, no message": ("push", MAIN, "", False),
    "docs that quote a merge": ("push", MAIN, "Docs: on the passing branch issue/candidate- waits", False),
    "a work branch": ("push", WORK, "A change", False),
    "a work branch that merged main": ("push", WORK, "Merge branch 'main' into issue/a", False),
    "a work branch after a tested merge's words": ("push", WORK, TESTED_HERE, False),
    "a name that only begins alike": ("push", "refs/heads/issue/candidate", "A change", False),
    "another that only begins alike": ("push", "refs/heads/issue/candidates-1", "A change", False),
    "the word further down the name": ("push", "refs/heads/issue/a/candidate-1", "A change", False),
}


@pytest.mark.parametrize("event, ref, message, full", ROWS.values(), ids=ROWS)
def test_only_a_full_run_gives_its_last_job_the_full_name(event, ref, message, full):
    assert last_job_name(event, ref, message) == (mg.LAST_JOB if full else SMALL_NAME)


def _one_rule(code):
    """The rule inside one of the expressions: its first bracket, without what is chosen by it."""
    start = code.index("(")
    depth = 0
    for at in range(start, len(code)):
        depth += {"(": 1, ")": -1}.get(code[at], 0)
        if not depth:
            return code[start:at + 1]
    raise AssertionError(code)


def _places():
    """The four places of the rule: (the suite's machines, the last job's name, what it is told, the plugins')."""
    return [code for job in ("suite", "whole", "plugins") for code in _by_the_rule(job)]


def test_the_rule_is_the_same_wherever_it_stands():
    places = _places()
    assert len(places) == 4
    # `fromJSON(` opens a bracket of its own before the rule's
    rules = {_one_rule(code.split("fromJSON(")[-1]).strip() for code in places}
    assert len(rules) == 1, rules
    # nowhere else, and never in a line that a shell reads
    assert WORKFLOW.read_text(encoding="utf-8").count("head_commit") == 4 * rules.pop().count("head_commit")


@pytest.mark.parametrize("event, ref, message, full", ROWS.values(), ids=ROWS)
def test_a_full_run_takes_all_three_systems_and_a_small_one_linux_alone(event, ref, message, full):
    suite, name, told, plugins = [_value(code, event, ref, message) for code in _places()]
    systems = list(check_parts.PARTS) if full else ["ubuntu-latest"]
    assert sorted({entry["os"] for entry in suite}) == sorted(systems)
    assert plugins == systems
    # the last job asks for what the run has: told nothing, for every system
    assert told == ("" if full else "ubuntu-latest")
    assert name == (mg.LAST_JOB if full else SMALL_NAME)


def test_the_last_job_is_told_by_a_variable_and_never_by_the_message():
    job = " ".join(line.strip() for line in _block(_lines(), "whole", 2))
    assert 'run: python tools/check_parts.py "$RUNNER_TEMP/reports" ${ONLY_SYSTEM:+--only "$ONLY_SYSTEM"}' in job
    assert "ONLY_SYSTEM: >- ${{" in job
