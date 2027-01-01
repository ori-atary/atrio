"""The suite in parts on the public check (tools/check_parts.py, .github/workflows/check.yml).

The parts must be the whole suite: each test in exactly one part, and the last job red when one is missing, ran twice or
a part did not run. The runs of pytest are on a tiny suite in a temp folder.
"""
import collections
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import check_parts  # noqa: E402
import merge as mt  # noqa: E402

WORKFLOW = TOOLS.parent / ".github" / "workflows" / "check.yml"
TINY = ("import pytest\n\n@pytest.mark.parametrize('n', range(7))\ndef test_n(n):\n    pass\n\n"
        "@pytest.mark.skip\ndef test_skipped():\n    pass\n")


def _pytest(folder, *options):
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", PYTHONPATH=str(TOOLS))
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "check_parts",
                          *options], cwd=folder, env=env, capture_output=True, text=True, timeout=120)
    assert run.returncode == 0, run.stdout + run.stderr
    return run.stdout


def _list(folder, report):
    """The list of the tests as the check makes it: what a plain collection prints."""
    (report / "all-out.txt").write_text(_pytest(folder, "--collect-only"), encoding="utf-8")


def test_the_parts_of_a_suite_are_the_whole_suite_each_test_once(tmp_path):
    (tmp_path / "test_tiny.py").write_text(TINY, encoding="utf-8")
    reports = tmp_path / "reports"
    for k in (1, 2, 3):
        report = reports / ("report-s-%d" % k)
        report.mkdir(parents=True)
        _pytest(tmp_path, "--part", "%d/3" % k, "--ran-names", str(report / "ran.txt"))
    _list(tmp_path, reports / "report-s-1")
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
    _list(tmp_path, report)
    assert check_parts.problems(tmp_path / "reports", {"s": 1}) == ["s: did not run: test_end.py::test_z"]


def _reports(tmp_path, exists, *parts):
    for k, names in enumerate(parts, 1):
        if names is None:
            continue
        report = tmp_path / ("report-s-%d" % k)
        report.mkdir()
        (report / "ran.txt").write_text("".join(n + "\n" for n in names), encoding="utf-8")
    if exists is not None:
        (tmp_path / "report-s-1" / "all-out.txt").write_text("".join(n + "\n" for n in exists), encoding="utf-8")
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


def _all_ran(tmp_path, *systems):
    """The reports of a run in which these systems ran every part."""
    for system in systems:
        for k in range(1, check_parts.PARTS[system] + 1):
            report = tmp_path / ("report-%s-%d" % (system, k))
            report.mkdir()
            (report / "ran.txt").write_text("test_%d\n" % k, encoding="utf-8")
        (tmp_path / ("report-%s-1" % system) / "all-out.txt").write_text(
            "".join("test_%d\n" % k for k in range(1, check_parts.PARTS[system] + 1)), encoding="utf-8")


def test_told_one_system_the_last_job_asks_for_that_one_alone(tmp_path, capsys):
    _all_ran(tmp_path, "ubuntu-latest")
    assert check_parts.main([str(tmp_path), "--only", "ubuntu-latest"]) == 0
    out = capsys.readouterr().out
    assert "ubuntu-latest: " in out and "windows" not in out and "macos" not in out
    assert check_parts.main([str(tmp_path), "--only", "windows-latest"]) == 1
    assert "windows-latest: part 1 of " in capsys.readouterr().out


@pytest.mark.parametrize("missing", list(check_parts.PARTS))
def test_told_nothing_the_last_job_is_red_when_a_system_is_missing(tmp_path, capsys, missing):
    _all_ran(tmp_path, *[system for system in check_parts.PARTS if system != missing])
    assert check_parts.main([str(tmp_path)]) == 1
    assert "%s: no list of the tests that exist" % missing in capsys.readouterr().out


@pytest.mark.parametrize("word", ["ubuntu", ""])
def test_a_system_that_the_last_job_does_not_know_is_refused(tmp_path, word):
    with pytest.raises(SystemExit) as stop:
        check_parts.main([str(tmp_path), "--only", word])
    assert stop.value.code == 2


def test_the_workflow_runs_the_parts_the_program_expects():
    """Both lists of machines, the full run's and the small run's."""
    lists = [json.loads(text) for text in re.findall(r"'(\[\{.*?\}\])'", WORKFLOW.read_text(encoding="utf-8"), re.S)]
    got = [sorted((e["os"], k, e["of"]) for e in entries for k in (e["part"], e["second"])) for entries in lists]
    full = sorted((system, k, n) for system, n in check_parts.PARTS.items() for k in range(1, n + 1))
    assert got == [full, [entry for entry in full if entry[0] == "ubuntu-latest"]]
    # two parts side by side on each of the machines that ran one before
    assert collections.Counter(e["os"] for e in lists[0]) == {"ubuntu-latest": 3, "windows-latest": 5, "macos-latest": 3}


def _job(name):
    """The lines of one job of the workflow, without comments and blank lines."""
    text = WORKFLOW.read_text(encoding="utf-8")
    body = re.search(r"^  %s:\n((?:    .*\n|\s*\n)+)" % name, text, re.M).group(1)
    return "".join(line + "\n" for line in body.splitlines() if line.strip() and not line.strip().startswith("#"))


def test_part_1_lists_the_tests_after_it_ran_its_own():
    job = _job("suite")
    listing = "      - name: List the tests that exist\n        if: always() && matrix.part == 1\n"
    assert job.index("      - name: Run these two parts of the suite\n") < job.index(listing)


def test_the_last_job_waits_for_the_parts_and_is_red_when_one_is_not_green():
    job = _job("whole")
    assert "\n    needs: suite\n    if: ${{ !cancelled() }}\n" in job
    assert ("      - name: Every part is green\n        if: needs.suite.result != 'success'\n        shell: bash\n"
            "        run: |\n          echo \"::error::a part of the suite is not green\"\n          exit 1\n") in job


# ------------------------------------------------------------ the parts on this computer, for a merge (merge.py)

# Set by GitHub's runners alone. ATRIO_PUBLIC_CHECK is not enough: the suite is run with it on a desk too, and no test
# that hangs, or ends a program from outside, may run there. In a container it is set by hand.
ON_A_RUNNER = os.environ.get("GITHUB_ACTIONS") == "true"
# What the parts import: the tree's own programs, never those beside the running tool.
WHERE = ("import sys\nimport tools.check_parts\n\ndef test_the_tree_tries_its_own_programs():\n"
         "    assert tools.check_parts.__file__.startswith(%r)\n    assert %r not in sys.path\n")


@pytest.fixture
def tree(tmp_path, monkeypatch):
    """A merge result with 10 green tests and a skipped one, and the merge tool on a computer that runs 3 parts."""
    monkeypatch.setattr(mt.os, "cpu_count", lambda: 5)
    root = tmp_path / "scratch" / "wt"
    for path, text in {"skills/test_tiny.py": TINY, "tools/test_where.py": WHERE % (str(root), str(TOOLS)),
                       "tools/test_more.py": "def test_x():\n    pass\n\ndef test_y():\n    pass\n",
                       "tools/check_parts.py": (TOOLS / "check_parts.py").read_text(encoding="utf-8")}.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")
    return root


def _refused(root):
    with pytest.raises(mt.Refusal) as refusal:
        mt.run_required_check(str(root))
    return str(refusal.value)


def _files(root):
    return sorted(p for p in root.rglob("*") if "__pycache__" not in p.parts)


def test_a_merge_runs_the_suite_in_parts_and_says_so(tree):
    before = _files(tree)
    assert mt.run_required_check(str(tree)) == "10 passed, 1 skipped, in 3 parts, each of 11 tests once"
    assert _files(tree) == before  # the reports lie beside the merge result, not in it


@pytest.mark.parametrize("cores, parts", [(None, 1), (1, 1), (3, 1), (4, 2), (8, 4), (20, 12), (64, 12)])
def test_three_fifths_of_the_processors_and_at_most_twelve(monkeypatch, cores, parts):
    monkeypatch.setattr(mt.os, "cpu_count", lambda: cores)
    assert mt.parts_here() == parts


def test_every_part_runs_to_its_end_and_one_run_names_all_that_is_red(tree):
    (tree / "tools" / "test_red.py").write_text(
        "import pytest\n\n@pytest.mark.parametrize('n', range(3))\ndef test_red(n):\n    assert n == 7\n",
        encoding="utf-8")
    said = _refused(tree)
    assert "failed on the merge result" in said and "rebase it onto origin/main" in said
    for n in range(3):  # three names in a row: one in each part
        assert "FAILED tools/test_red.py::test_red[%d]" % n in said
    for k in (1, 2, 3):
        assert "part %d of 3 (exit 1): 1 failed" % k in said
    assert "did not run" not in said


def _conftest(tree, text):
    (tree / "conftest.py").write_text(text, encoding="utf-8")


def test_a_part_with_a_good_last_line_and_a_bad_exit_is_refused(tree):
    _conftest(tree, "def pytest_sessionfinish(session):\n    if session.config.getoption('--part', None) == (2, 3):\n"
                    "        session.exitstatus = 3\n")
    said = _refused(tree)
    assert "part 2 of 3 (exit 3): " in said and " passed" in said and "part 1 of 3" not in said


def test_a_part_with_exit_0_and_no_passed_line_is_refused(tree):
    _conftest(tree, "def pytest_unconfigure(config):\n    if config.getoption('--part', None) == (2, 3):\n"
                    "        print('bye')\n")
    said = _refused(tree)
    assert "part 2 of 3 (exit 0): bye" in said and "part 1 of 3" not in said and "did not run" not in said


def test_a_part_that_ends_green_before_its_last_test_is_refused(tree):
    (tree / "tools" / "test_zz.py").write_text(
        "import pytest\n\n@pytest.mark.parametrize('n', range(6))\ndef test_z(n):\n    if n == 0:\n"
        "        pytest.exit('stop', returncode=0)\n", encoding="utf-8")
    said = _refused(tree)
    for n in (0, 3):  # every third name: the test that ended its part, and the one behind it there
        assert "here: did not run: tools/test_zz.py::test_z[%d]" % n in said


@pytest.mark.parametrize("right, wrong, line", [
    ("[k - 1::n]", "[k:][::n]", "here: did not run: "),
    ("[k - 1::n]", "[max(k - 2, 0)::n]", "here: ran more than once: "),
    # in every collection that the file takes part in, so a list made with it would lack the test too
    ('    part = config.getoption("--part")\n',
     '    items[:] = [i for i in items if i.name != "test_y"]\n    part = config.getoption("--part")\n',
     "here: did not run: tools/test_more.py::test_y"),
], ids=["dropped in the cut", "in two parts", "dropped before the cut"])
def test_the_judge_is_the_tools_own_and_not_the_merge_results(tree, right, wrong, line):
    own = tree / "tools" / "check_parts.py"
    text = own.read_text(encoding="utf-8")
    assert text.count(right) == 1
    own.write_text(text.replace(right, wrong) + "\n\ndef problems(*_args):\n    return []\n", encoding="utf-8")
    said = _refused(tree)
    assert line in said and "(exit" not in said


def test_names_outside_ascii_are_read_rightly_from_the_list(tree):
    (tree / "tools" / "test_gr\u00fc\u00df.py").write_text(
        "import pytest\n\n@pytest.mark.parametrize('s', ['a b ', '\u00e4', 'x\\ny', ''])\ndef test_s(s):\n    pass\n",
        encoding="utf-8")
    assert mt.run_required_check(str(tree)) == "14 passed, 1 skipped, in 3 parts, each of 15 tests once"


def test_a_part_that_no_test_falls_into_is_refused(tree, monkeypatch):
    monkeypatch.setattr(mt.os, "cpu_count", lambda: 20)
    said = _refused(tree)
    assert "part 12 of 12 (exit 5): " in said and "part 11 of 12" not in said


def test_a_list_of_the_tests_that_cannot_be_made_is_refused(tree):
    _conftest(tree, "def pytest_sessionfinish(session):\n    if session.config.getoption('--collect-only'):\n"
                    "        session.exitstatus = 4\n")
    said = _refused(tree)
    assert "the list of the tests (exit 4)" in said and "part 1 of 3" not in said


@pytest.mark.parametrize("without", ["neighbour", "merge result"])
def test_without_check_parts_on_either_side_the_suite_is_one_run_as_before(tree, tmp_path, monkeypatch, without):
    if without == "neighbour":
        monkeypatch.setattr(mt, "__file__", str(tmp_path / "merge.py"))
    else:
        (tree / "tools" / "check_parts.py").unlink()
    calls = []
    monkeypatch.setattr(mt, "_pytest", lambda path, extra: calls.append((path, extra)) or (0, ["5 passed in 0.1s"]))
    assert mt.run_required_check(str(tree)) == "5 passed in 0.1s"
    assert calls == [(str(tree), [])]


def test_a_part_that_cannot_start_ends_those_that_did(tree, monkeypatch):
    ended = []

    class Tree:
        def __init__(self, argv, **_popen):
            if "2/3" in argv:
                raise OSError("no more processes")

        def end(self):
            ended.append(self)
            return 0
    monkeypatch.setattr(check_parts.sign_turns(), "Tree", Tree)
    with pytest.raises(OSError, match="no more processes"):
        mt.run_required_check(str(tree))
    assert len(ended) == 1


def test_what_cannot_be_ended_keeps_no_other_back_and_is_refused(tree, monkeypatch, capsys):
    ended = []

    class Tree(check_parts.sign_turns().Tree):
        def end(self):
            super().end()
            ended.append(self)
            if "1/3" in self.proc.args:
                raise OSError("no answer")
            return 2 if "2/3" in self.proc.args else 0
    monkeypatch.setattr(check_parts.sign_turns(), "Tree", Tree)
    said = _refused(tree)
    assert len(ended) == 4  # three parts and the list
    for text in (said, capsys.readouterr().err):
        assert "part 1 of 3" in text and "part 2 of 3" in text and "part 3 of 3" not in text
        assert "may still run: end them by hand" in text


@pytest.fixture
def slow(tree, monkeypatch):
    """Part 3 takes two seconds longer than the others. For each tree when it is ended: (its part, whether part 3 still
    runs, how often it was looked at since its start)."""
    _conftest(tree, "import time\n\ndef pytest_sessionfinish(session):\n"
                    "    if session.config.getoption('--part', None) == (3, 3):\n        time.sleep(2)\n")
    st = check_parts.sign_turns()
    monkeypatch.setattr(st, "SCAN_S", 0.1)
    trees, ends = {}, {}

    class Tree(st.Tree):
        looks = None

        def __init__(self, argv, **popen):
            super().__init__(argv, **popen)
            self.looks, self.part = 0, next((a for a in argv if a.endswith("/3")), "list")
            trees[self.part] = self

        def look(self):
            if self.looks is not None:  # not the looks that its own start and end take
                self.looks += 1
            return super().look()

        def end(self):
            assert self.part not in ends, "ended twice"
            ends[self.part] = (trees["3/3"].proc.poll() is None, self.looks)
            self.looks = None
            return super().end()
    monkeypatch.setattr(st, "Tree", Tree)
    return ends


def test_a_part_that_is_through_is_ended_at_once_and_once(tree, slow):
    """Later its number may be another program's, which would then be ended in its place."""
    mt.run_required_check(str(tree))
    assert {part: others for part, (others, _) in slow.items()} == {"1/3": True, "2/3": True, "list": True, "3/3": False}


def test_what_a_part_starts_is_looked_up_while_it_runs(tree, slow):
    mt.run_required_check(str(tree))
    assert slow["3/3"][1] >= 3


# ------------------------------------------------------------ the steps of the workflow, run as written


def _bash():
    """Git Bash on Windows, never the WSL launcher in system32 (the lookup of tools/test_atrio_governing.py)."""
    found = shutil.which("bash")
    if found and "system32" not in found.lower().replace("\\", "/"):
        return found
    git = Path(shutil.which("git")).parent
    return next(str(path) for path in (git / rel for rel in ("../bin/bash.exe", "../../bin/bash.exe",
                                                            "../usr/bin/bash.exe")) if path.is_file())


def _step(job, name):
    """(script, env) of one step of one job."""
    step = re.search(r"^      - name: %s\n((?:        .*\n)+)" % re.escape(name), _job(job), re.M).group(1)
    script = re.search(r"^        run: \|\n((?:          .*\n)+)", step, re.M).group(1)
    env = dict(re.findall(r"^          (\w+): (.+)$", step.split("        run:")[0], re.M))
    return "".join(line[10:] + "\n" for line in script.splitlines()), env


def _run_step(job, name, folder, runner_temp, **matrix):
    """One step as a runner would run it: in bash with -eo pipefail, with this interpreter as `python`."""
    script, its = _step(job, name)
    for key, value in matrix.items():
        word = "${{ matrix.%s }}" % key
        script = script.replace(word, str(value))
        its = {name: text.replace(word, str(value)) for name, text in its.items()}
    assert "${{" not in script + "".join(its.values())
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", ATRIO_PUBLIC_CHECK="1", RUNNER_TEMP=str(runner_temp),
               PYTHON_HERE=sys.executable, **its)
    env.pop("PYTHONIOENCODING", None) if "PYTHONIOENCODING" not in its else None
    return subprocess.run([_bash(), "--noprofile", "--norc", "-eo", "pipefail", "-c",
                           'python() { "$PYTHON_HERE" "$@"; }\n' + script], cwd=folder, env=env, capture_output=True,
                          encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=120)


def test_the_last_jobs_list_is_made_without_the_branchs_plugin(tree, tmp_path):
    """A fault in the branch's own check_parts.py must not take a test out of the list as well as out of the parts."""
    (tree / "tools" / "test_gr\u00fc\u00df.py").write_text("def test_name():\n    pass\n", encoding="utf-8")
    own = tree / "tools" / "check_parts.py"
    own.write_text(own.read_text(encoding="utf-8").replace(
        '    part = config.getoption("--part")\n',
        '    items[:] = [i for i in items if i.name != "test_y"]\n    part = config.getoption("--part")\n'),
        encoding="utf-8")
    temp = tmp_path / "runner"
    run = _run_step("suite", "List the tests that exist", tree, temp, part=1)
    assert run.returncode == 0, run.stdout + run.stderr
    report = tmp_path / "reports" / "report-s-1"
    shutil.copytree(temp / "report" / "1", report)
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1")
    subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-p", "tools.check_parts",
                    "--part", "1/1", "--ran-names", str(report / "ran.txt")], cwd=tree, env=env, check=True,
                   capture_output=True, timeout=120)
    assert check_parts.problems(tmp_path / "reports", {"s": 1}) == ["s: did not run: tools/test_more.py::test_y"]


TWO = ("import os, signal\n\nCTRL_C_IGNORED = %r\n\n\ndef _run(name):\n"
       "    assert (signal.getsignal(signal.SIGINT) is signal.SIG_IGN) == CTRL_C_IGNORED\n    %s\n\n\n"
       "def test_a():\n    _run('a')\n\n\ndef test_b():\n    _run('b')\n")


def _two_parts(tmp_path, body):
    """The step that runs one machine's two parts, on a suite of one test for each: test_a falls into part 1."""
    root, temp = tmp_path / "wt", tmp_path / "runner"
    (root / "skills").mkdir(parents=True)
    (root / "tools").mkdir()
    shutil.copy(TOOLS / "check_parts.py", root / "tools")
    ignored = signal.getsignal(signal.SIGINT) is signal.SIG_IGN
    (root / "tools" / "test_two.py").write_text(TWO % (ignored, body), encoding="utf-8")
    run = _run_step("suite", "Run these two parts of the suite", root, temp, part=1, second=2, of=2)
    return run, temp


def _names_the_failed(tmp_path, temp):
    run = _run_step("suite", "Name the failed tests", tmp_path, temp, os="some-system", part=1, second=2)
    assert run.returncode == 0, run.stdout + run.stderr
    return run.stdout


@pytest.mark.parametrize("red", ["", "a", "b", "ab"])
def test_two_parts_on_one_machine_are_red_when_either_is(tmp_path, red):
    run, temp = _two_parts(tmp_path, "assert name not in %r" % red)
    assert run.returncode == (1 if red else 0), run.stdout + run.stderr
    for k, name in ((1, "a"), (2, "b")):  # each ran to its end, with a report of its own
        report = temp / "report" / str(k)
        assert check_parts._names(report / "ran.txt") == ["tools/test_two.py::test_%s" % name]
        assert (report / "junit.xml").is_file()
        assert "::group::part %d of 2" % k in run.stdout
        assert ("FAILED tools/test_two.py::test_%s" % name in run.stdout) == (name in red)
    said = _names_the_failed(tmp_path, temp)
    assert "%d failed in all" % len(red) in said
    for name in red:
        assert "::error title=some-system test failed::tools.test_two::test_%s" % name in said


def test_the_two_parts_run_side_by_side(tmp_path):
    """Each test waits for the other, which one after the other never comes."""
    run, _ = _two_parts(tmp_path, "import time\n    open(name, 'w').close()\n"
                        "    other, until = {'a': 'b', 'b': 'a'}[name], time.monotonic() + 30\n"
                        "    while not os.path.exists(other) and time.monotonic() < until:\n        time.sleep(0.05)\n"
                        "    assert os.path.exists(other)")
    assert run.returncode == 0, run.stdout + run.stderr


@pytest.mark.parametrize("dies, part", [("a", 1), ("b", 2)])
def test_a_part_that_dies_without_a_report_is_red_and_named(tmp_path, dies, part):
    run, temp = _two_parts(tmp_path, "if name == %r: os._exit(3)" % dies)
    assert run.returncode == 1, run.stdout + run.stderr
    other = temp / "report" / str(3 - part)
    assert check_parts._names(other / "ran.txt") and (other / "junit.xml").is_file()
    said = _names_the_failed(tmp_path, temp)
    assert "::error title=some-system part %d no junit report::" % part in said
    assert "part %d no junit" % (3 - part) not in said


def test_each_of_the_two_parts_uploads_its_own_folder():
    job = _job("suite")
    for key in ("part", "second"):
        assert ("          name: report-${{ matrix.os }}-${{ matrix.%s }}\n"
                "          path: ${{ runner.temp }}/report/${{ matrix.%s }}\n" % (key, key)) in job


# ---- only on a runner or in a container: a part that hangs, or is ended from outside

HANGS = ("import os, subprocess, sys, time\nfrom pathlib import Path\n\ndef test_zz_hangs():\n"
         "    child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(600)'])\n"
         "    Path(%r).write_text('%%d %%d' %% (os.getpid(), child.pid))\n    %s\n")


def _runs(pid):
    if sys.platform == "win32":
        out = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/NH", "/FO", "CSV"], capture_output=True, text=True)
        return '"%d"' % pid in out.stdout
    out = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
    return bool(out.stdout.strip()) and not out.stdout.strip().startswith("Z")


def _hanging(tree, tmp_path, then="time.sleep(600)"):
    pids = tmp_path / "pids"
    (tree / "tools" / "test_zz.py").write_text(HANGS % (str(pids), then), encoding="utf-8")
    return pids


def _gone(pids):
    numbers = [int(n) for n in pids.read_text().split()]
    assert len(numbers) == 2
    return [n for n in numbers if _runs(n)] == []


@pytest.mark.skipif(not ON_A_RUNNER, reason="it hangs on purpose: on a runner or in a container only")
def test_a_part_that_hangs_is_ended_at_the_limit_with_its_child(tree, tmp_path, monkeypatch):
    monkeypatch.setattr(mt, "SUITE_TIMEOUT", 30)
    pids = _hanging(tree, tmp_path)
    said = _refused(tree)
    assert "timed out after 30 s" in said and "part 3 of 3 (last finished: " in said, said
    assert "part 1 of 3" not in said and "part 2 of 3" not in said
    assert _gone(pids)


@pytest.mark.skipif(not ON_A_RUNNER, reason="it ends a program from outside: on a runner or in a container only")
def test_a_part_ended_from_outside_is_refused_and_its_child_is_ended(tree, tmp_path):
    pids = _hanging(tree, tmp_path, then="os.kill(os.getpid(), 9)")
    said = _refused(tree)
    assert "here: did not run: tools/test_zz.py::test_zz_hangs" in said and "part 3 of 3 (exit " in said, said
    assert _gone(pids)


@pytest.mark.skipif(not ON_A_RUNNER, reason="it stops a run in the middle: on a runner or in a container only")
def test_a_stop_from_the_keyboard_ends_every_part(tree, tmp_path):
    pids = _hanging(tree, tmp_path)

    def stop():
        until = time.monotonic() + 60
        while not (pids.is_file() and len(pids.read_text().split()) == 2) and time.monotonic() < until:
            time.sleep(0.1)
        signal.raise_signal(signal.SIGINT)
    threading.Thread(target=stop, daemon=True).start()
    with pytest.raises(KeyboardInterrupt):
        mt.run_required_check(str(tree))
    assert _gone(pids)
