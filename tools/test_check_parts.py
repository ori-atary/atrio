"""The suite in parts on the public check (tools/check_parts.py, .github/workflows/check.yml).

The parts must be the whole suite: each test in exactly one part, and the last job red when one is missing, ran twice or
a part did not run. The runs of pytest are on a tiny suite in a temp folder.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import check_parts  # noqa: E402

WORKFLOW = TOOLS.parent / ".github" / "workflows" / "check.yml"
TINY = ("import pytest\n\n@pytest.mark.parametrize('n', range(7))\ndef test_n(n):\n    pass\n\n"
        "@pytest.mark.skip\ndef test_skipped():\n    pass\n")


def _pytest(folder, *options):
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTHONPATH=str(TOOLS))
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "check_parts",
                          *options], cwd=folder, env=env, capture_output=True, text=True, timeout=120)
    assert run.returncode == 0, run.stdout + run.stderr


def test_the_parts_of_a_suite_are_the_whole_suite_each_test_once(tmp_path):
    (tmp_path / "test_tiny.py").write_text(TINY, encoding="utf-8")
    reports = tmp_path / "reports"
    for k in (1, 2, 3):
        report = reports / ("report-s-%d" % k)
        report.mkdir(parents=True)
        _pytest(tmp_path, "--part", "%d/3" % k, "--ran-names", str(report / "ran.txt"))
    _pytest(tmp_path, "--collect-only", "--all-names", str(reports / "report-s-1" / "all.txt"))
    assert check_parts.problems(reports, {"s": 3}) == []
    ran = [check_parts._names(reports / ("report-s-%d" % k) / "ran.txt") for k in (1, 2, 3)]
    assert [len(names) for names in ran] == [3, 3, 2]
    assert "test_tiny.py::test_skipped" in sum(ran, [])


@pytest.mark.parametrize("end", ["os._exit(0)", "pytest.exit('stop', returncode=0)"])
def test_a_test_that_ends_the_run_and_exits_green_did_not_run(tmp_path, end):
    (tmp_path / "test_end.py").write_text(
        "import os\nimport pytest\n\ndef test_a():\n    pass\n\ndef test_z():\n    %s\n" % end, encoding="utf-8")
    report = tmp_path / "reports" / "report-s-1"
    report.mkdir(parents=True)
    _pytest(tmp_path, "--ran-names", str(report / "ran.txt"))
    _pytest(tmp_path, "--collect-only", "--all-names", str(report / "all.txt"))
    assert check_parts.problems(tmp_path / "reports", {"s": 1}) == ["s: did not run: test_end.py::test_z"]


def _reports(tmp_path, exists, *parts):
    for k, names in enumerate(parts, 1):
        if names is None:
            continue
        report = tmp_path / ("report-s-%d" % k)
        report.mkdir()
        (report / "ran.txt").write_text("".join(n + "\n" for n in names), encoding="utf-8")
    if exists is not None:
        (tmp_path / "report-s-1" / "all.txt").write_text("".join(n + "\n" for n in exists), encoding="utf-8")
    return check_parts.problems(tmp_path, {"s": len(parts)})


@pytest.mark.parametrize("parts, line", [
    ((["a"], []), "s: did not run: b"),
    ((["a", "b"], ["b"]), "s: ran more than once: b"),
    ((["a", "b"], ["c"]), "s: ran and is not in the list of tests: c"),
    ((["a", "b"], None), "s: part 2 of 2 did not run"),
])
def test_the_last_job_names_what_is_wrong(tmp_path, parts, line):
    assert _reports(tmp_path, ["a", "b"], *parts) == [line]


@pytest.mark.parametrize("exists", [None, []])
def test_no_list_of_the_tests_is_red(tmp_path, exists):
    assert _reports(tmp_path, exists, ["a"]) == ["s: no list of the tests that exist"]


def test_a_system_with_no_report_at_all_is_red(tmp_path):
    found = check_parts.problems(tmp_path)
    assert len(found) == sum(check_parts.PARTS.values()) + len(check_parts.PARTS)


def test_the_program_exits_red(tmp_path, capsys):
    assert check_parts.main([str(tmp_path)]) == 1
    assert "::error::" in capsys.readouterr().out


def test_the_workflow_runs_the_parts_the_program_expects():
    text = WORKFLOW.read_text(encoding="utf-8")
    entries = re.findall(r"- \{os: ([\w-]+), part: (\d+), of: (\d+)\}", text)
    want = [(system, str(k), str(n)) for system, n in check_parts.PARTS.items() for k in range(1, n + 1)]
    assert sorted(entries) == sorted(want)


def _job(name):
    """The lines of one job of the workflow, without comments and blank lines."""
    text = WORKFLOW.read_text(encoding="utf-8")
    body = re.search(r"^  %s:\n((?:    .*\n|\s*\n)+)" % name, text, re.M).group(1)
    return "".join(line + "\n" for line in body.splitlines() if line.strip() and not line.strip().startswith("#"))


def test_part_1_lists_the_tests_after_it_ran_its_own():
    job = _job("suite")
    listing = "      - name: List the tests that exist\n        if: always() && matrix.part == 1\n"
    assert job.index("      - name: Run this part of the suite\n") < job.index(listing)


def test_the_last_job_waits_for_the_parts_and_is_red_when_one_is_not_green():
    job = _job("whole")
    assert "\n    needs: suite\n    if: ${{ !cancelled() }}\n" in job
    assert ("      - name: Every part is green\n        if: needs.suite.result != 'success'\n        shell: bash\n"
            "        run: |\n          echo \"::error::a part of the suite is not green\"\n          exit 1\n") in job
