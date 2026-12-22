"""When the public check starts and which older run it ends (.github/workflows/check.yml, backlog item 154).

Two rules are held: a push that changes only board files starts no run, and only a newer push to an `issue/*` branch
ends an older run. The file is read as text, since the suite has no YAML parser; the concurrency group's expression is
then evaluated for the runs that matter.
"""
import re
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "check.yml"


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
