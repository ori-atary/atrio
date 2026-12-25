"""Tests for tools/premerge.py, the checks before a merge: private text, and the base's own tests on the new code.

Each works in a made-up project (test_merge.Fixture) with made-up private words, and none reads this machine's list.
"""
import json
import os
import subprocess
import sys

import pytest

import atrio_paths
import premerge as pm
import test_merge as tm
from test_merge import git, mt, verdict_text

CALC = "def double(x):\n    return 2 * x\n"
TEST_CALC = """import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import pytest
from calc import double


def test_double():
    assert double(2) == 4


@pytest.mark.parametrize("n", [1, 2, 3])
def test_zero(n):
    assert double(0) == 0


class TestMore:
    def test_text(self):
        assert double("a") == "aa"
"""
SEED = {"tools/calc.py": CALC, "tools/test_calc.py": TEST_CALC}


@pytest.fixture
def fx(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    return tm.Fixture(tmp_path, seed=SEED)


def words(fx, text):
    path = fx.root / "config" / "atrio" / "private-text.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def reviewed(fx, files, name="issue/code", old_tests=None, message="work"):
    fx.branch(name)
    head = fx.commit(files, message)
    review(fx, head, name, old_tests)
    return head


def review(fx, head, name="issue/code", old_tests=None):
    text = verdict_text(name, head)
    if old_tests is not None:
        text = text.replace("must_fix: []\n", "must_fix: []\nold_tests: %s\n" % old_tests)
    fx.records({"board/reviews/v.md": text})


def merged(fx, head, name="issue/code", extra=()):
    proc = fx.run(name, head, extra=extra)
    out = proc.stdout + proc.stderr
    assert proc.returncode == 0, out
    assert git(fx.remote, "rev-parse", fx.origin_main() + "^2") == head
    return out, git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


def alone(fx, *args, cwd=None):
    return subprocess.run([sys.executable, str(tm.TOOLS / "premerge.py")] + list(args), cwd=str(cwd or fx.work),
                          env=dict(os.environ, **tm.IDENT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", timeout=300)


# ------------------------------------------------------------------------------------------ the old tests


def test_a_change_that_breaks_old_behaviour_and_mends_the_old_test_is_refused(fx):
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "3 * x"),
                         "tools/test_calc.py": TEST_CALC.replace("== 4", "== 6").replace('"aa"', '"aaa"')})
    before = fx.origin_main()
    out = tm.refused(fx.run("issue/code", head), fx, before, "old test fails tools/test_calc.py::test_double",
                     "old test fails tools/test_calc.py::TestMore::test_text",
                     "old_tests: [fails tools/test_calc.py::TestMore::test_text, "
                     "fails tools/test_calc.py::test_double]")
    assert "fails tools/test_calc.py::test_zero" not in out
    # alone, before any review
    proc = alone(fx, "old-tests")
    assert proc.returncode == 2 and "old test fails tools/test_calc.py::test_double" in proc.stdout, proc.stdout


def test_the_reviews_word_lets_an_old_test_change_and_the_merge_says_so(fx):
    changed = {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
               "tools/test_calc.py": TEST_CALC.replace("== 4", "== 5")}
    head = reviewed(fx, changed, old_tests="[fails tools/test_calc.py::test_double]")
    out, message = merged(fx, head)
    assert "Old test the review allows: fails tools/test_calc.py::test_double" in message
    assert git(fx.remote, "show", fx.origin_main() + ":tools/test_calc.py").rstrip("\n") == \
        changed["tools/test_calc.py"].rstrip("\n"), "the merge pushed something else than was tested"


@pytest.mark.parametrize("word", [
    "[gone tools/test_calc.py::test_double]",  # another word
    "[fails tools/test_calc.py::test_zero]",  # another test
    "[fails tools/test_calc.py::test_*]",
    "[]"])
def test_a_word_that_does_not_fit_allows_nothing(fx, word):
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                         "tools/test_calc.py": TEST_CALC.replace("== 4", "== 5")}, old_tests=word)
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test fails tools/test_calc.py::test_double")


@pytest.mark.parametrize("word", ["tools/test_calc.py::test_double", "[test_double]"])
def test_a_word_out_of_form_is_refused_with_the_form(fx, word):
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                         "tools/test_calc.py": TEST_CALC.replace("== 4", "== 5")}, old_tests=word)
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old_tests is not a list of")


def test_the_word_of_an_older_head_allows_nothing(fx):
    fx.branch("issue/code")
    first = fx.commit({"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                       "tools/test_calc.py": TEST_CALC.replace("== 4", "== 5")})
    review(fx, first, old_tests="[fails tools/test_calc.py::test_double]")
    second = fx.commit({"tools/other.py": "X = 1\n"})
    fx.records({"board/reviews/v2.md": verdict_text("issue/code", second)})
    tm.refused(fx.run("issue/code", second), fx, fx.origin_main(), "old test fails tools/test_calc.py::test_double")


def test_a_test_taken_away_is_gone_and_so_is_a_renamed_one_and_a_lost_case(fx):
    text = TEST_CALC.replace("def test_double", "def test_twice").replace("[1, 2, 3]", "[1]")
    head = reviewed(fx, {"tools/test_calc.py": text[:text.index("class TestMore")]})
    out = tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test gone tools/test_calc.py::test_double",
                     "old test gone tools/test_calc.py::TestMore::test_text",
                     "old test gone tools/test_calc.py::test_zero (2 cases)")
    assert "old test fails" not in out


def test_a_whole_test_file_taken_away_is_gone(fx):
    fx.branch("issue/code")
    (fx.work / "tools" / "test_calc.py").unlink()
    head = fx.commit({"tools/other.py": "X = 1\n"})
    review(fx, head)
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test gone tools/test_calc.py::test_double")


@pytest.mark.parametrize("old, new", [
    ("def test_double", "@pytest.mark.skip\ndef test_double"),
    ("    assert double(2) == 4", "    pytest.skip('later')"),
    ("def test_double", "@pytest.mark.xfail\ndef test_double")])
def test_a_test_that_is_skipped_now_stops(fx, old, new):
    head = reviewed(fx, {"tools/test_calc.py": TEST_CALC.replace(old, new)})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test stops tools/test_calc.py::test_double")


CONFTEST = """import pytest


def pytest_collection_modifyitems(items):
    for item in items:
        if item.name == "test_double":
            item.%s
"""


@pytest.mark.parametrize("path, text, word", [
    ("tools/conftest.py", CONFTEST % "add_marker(pytest.mark.skip)", "stops"),
    ("pytest.ini", "[pytest]\naddopts = --deselect tools/test_calc.py::test_double\n", "gone"),
    ("tox.ini", "[pytest]\naddopts = --deselect tools/test_calc.py::test_double\n", "gone")])
def test_a_new_file_beside_the_tests_that_switches_one_off_is_seen(fx, path, text, word):
    head = reviewed(fx, {path: text})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(),
               "old test %s tools/test_calc.py::test_double" % word)


def test_a_pytest_setting_that_hides_a_broken_test_is_put_back_and_the_test_fails(fx):
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                         "tox.ini": "[pytest]\naddopts = --deselect tools/test_calc.py::test_double\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test fails tools/test_calc.py::test_double")


def test_a_weakened_fixture_file_does_not_hide_broken_behaviour(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    reads = ("import os\nfrom calc import double\n\n\ndef test_table():\n    path = os.path.join(os.path.dirname("
             "__file__), 'fixtures', 'table.txt')\n    assert double(2) == int(open(path).read())\n")
    fx = tm.Fixture(tmp_path, seed=dict(SEED, **{"tools/fixtures/table.txt": "4\n", "tools/test_table.py": reads}))
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                         "tools/test_calc.py": TEST_CALC, "tools/fixtures/table.txt": "5\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test fails tools/test_table.py::test_table")


def test_a_changed_test_whose_old_version_passes_is_listed_and_merges(fx):
    head = reviewed(fx, {"tools/test_calc.py": TEST_CALC + "\n\ndef test_new():\n    assert double(1) == 2\n"})
    out, message = merged(fx, head)
    assert "changed, their old versions pass: tools/test_calc.py" in out
    assert "Old tests: 7 on the base; 5 of them ran in their old versions on the new code, 5 passed" in message


def test_a_test_red_or_skipped_on_the_base_already_is_listed_and_stops_nothing(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    red = "import pytest\n\n\ndef test_red():\n    assert %s\n\n\n@pytest.mark.skip\ndef test_off():\n    pass\n"
    fx = tm.Fixture(tmp_path, seed={"tools/test_red.py": red % "False"})
    head = reviewed(fx, {"tools/test_red.py": red % "True"})
    out, _message = merged(fx, head)
    assert "already red or skipped on the base: tools/test_red.py::test_off, tools/test_red.py::test_red" in out


def test_old_tests_that_hang_are_a_refusal(fx, monkeypatch):
    monkeypatch.setattr(mt, "SUITE_TIMEOUT", 3)
    fx.branch("issue/code")
    head = fx.commit({"tools/calc.py": "import time\ntime.sleep(60)\n"})
    with pytest.raises(mt.Refusal, match="timed out"):
        pm.check_old_tests(str(fx.work), str(fx.root), fx.origin_main(), head,
                           atrio_paths.parse_config(json.dumps(tm.REAL_CONFIG)))


def test_a_test_that_ends_pytest_is_a_refusal_not_a_pass(fx):
    head = reviewed(fx, {"tools/calc.py": "import os\n\n\ndef double(x):\n    os._exit(0)\n",
                         "tools/test_calc.py": "def test_double():\n    pass\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "pytest did not come to its end")


def test_a_test_that_starts_pytest_itself_is_left_alone(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    inner = ("import os, subprocess, sys\n\n\ndef test_inner(tmp_path):\n"
             "    assert not [k for k in os.environ if k.startswith('ATRIO_TEST_NAMES')]\n"
             "    assert 'atrio_test_names' not in os.environ.get('PYTEST_ADDOPTS', '')\n"
             "    (tmp_path / 'test_in.py').write_text('def test_in(): pass')\n"
             "    out = subprocess.run([sys.executable, '-m', 'pytest', '-q', str(tmp_path)], stdout=-1).stdout\n"
             "    assert b'1 passed' in out\n")
    fx = tm.Fixture(tmp_path, seed={"tools/test_inner.py": inner})
    out, _message = merged(fx, reviewed(fx, {"tools/test_inner.py": inner + "\n\ndef test_b():\n    pass\n"}))
    assert "1 of them ran in their old versions on the new code, 1 passed" in out


def test_a_board_move_during_the_run_reads_the_reviews_word_again(fx, monkeypatch, capsys):
    head = reviewed(fx, {"tools/calc.py": CALC.replace("2 * x", "x + x if x != 2 else 5"),
                         "tools/test_calc.py": TEST_CALC.replace("== 4", "== 5")},
                    old_tests="[fails tools/test_calc.py::test_double]")
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)

    def moving(path, *_args):
        review(fx, head)  # the word is taken back while the suite runs
        return "1 passed in 0.01s"
    monkeypatch.setattr(mt, "run_required_check", moving)
    assert mt.main(["issue/code", head, "--repo", str(fx.main)]) == mt.EXIT_REFUSED
    assert "old test fails tools/test_calc.py::test_double" in capsys.readouterr().err


def test_old_tests_that_read_the_checkout_run_again_after_a_board_move(tmp_path, monkeypatch, capsys):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    test = ("import os, pytest\n\n\n@pytest.mark.real_checkout\ndef test_notes():\n"
            "    assert not os.path.exists('tools/off.txt') or not os.path.exists('board/note.md')\n")
    fx = tm.Fixture(tmp_path, seed={"tools/test_notes.py": test,
                                    "pytest.ini": "[pytest]\nmarkers =\n    real_checkout: reads the checkout\n"})
    head = reviewed(fx, {"tools/off.txt": "x\n", "tools/test_notes.py": test.split("    assert")[0] + "    pass\n"})
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)

    def moving(path, *_args):
        fx.records({"board/note.md": "a note\n"})
        return "1 passed in 0.01s"
    monkeypatch.setattr(mt, "run_required_check", moving)
    assert mt.main(["issue/code", head, "--repo", str(fx.main)]) == mt.EXIT_REFUSED
    assert "old test fails tools/test_notes.py::test_notes" in capsys.readouterr().err


def test_a_project_without_pytest_gets_a_plain_sentence_and_merges(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    config = dict(json.loads(json.dumps(tm.REAL_CONFIG)), required_check=["git", "--version"])
    fx = tm.Fixture(tmp_path, config=config, seed=SEED)
    fx.branch("issue/code")
    (fx.work / "tools" / "test_calc.py").unlink()
    head = fx.commit({"tools/other.py": "X = 1\n"})
    review(fx, head)
    out, message = merged(fx, head)
    # by its words alone: the command itself is never started to find out
    assert ("old tests: NOT CHECKED, the required check cannot be run for single files (it is not a pytest command)"
            in out)
    assert "Old tests" not in message


def test_a_projects_own_pytest_command_is_checked_with_no_new_key(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    config = dict(json.loads(json.dumps(tm.REAL_CONFIG)), required_check=["{python}", "-m", "pytest", "-x", "spec"])
    fx = tm.Fixture(tmp_path, config=config, seed={
        "spec/checks.py": "def test_a():\n    pass\n\n\ndef test_b():\n    pass\n",
        "pytest.ini": "[pytest]\npython_files = checks.py\n"})
    head = reviewed(fx, {"spec/checks.py": "def test_b():\n    pass\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test gone spec/checks.py::test_a")


def test_a_docs_only_branch_runs_no_old_tests_unless_it_touches_their_side(fx):
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    config = atrio_paths.parse_config(json.dumps(tm.REAL_CONFIG))
    assert pm._docs_only(str(fx.work), fx.origin_main(), head, config)
    assert not pm._docs_only(str(fx.work), fx.origin_main(), fx.commit({"docs/fixtures/a.md": "x\n"}), config)
    out, message = merged(fx, fx.branch("issue/docs2", {"docs/a.md": "more\n"}), "issue/docs2")
    assert "old tests: not run, the branch changes docs only" in out and "Old tests" not in message


def test_a_command_that_ends_at_the_first_failure_still_names_all_failures(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    config = dict(json.loads(json.dumps(tm.REAL_CONFIG)), required_check=["{python}", "-m", "pytest", "-x", "tools"])
    fx = tm.Fixture(tmp_path, config=config, seed=SEED)
    head = reviewed(fx, {"tools/calc.py": "def double(x):\n    return 7\n",
                         "tools/test_calc.py": "def test_new():\n    pass\n"})
    tm.refused(fx.run("issue/code", head), fx, fx.origin_main(), "old test fails tools/test_calc.py::test_zero (3 cases)",
               "old test fails tools/test_calc.py::TestMore::test_text")


def test_a_merge_tool_without_the_checks_beside_it_refuses(fx, tmp_path):
    copy = tmp_path / "copy"
    copy.mkdir()
    for name in ("merge.py", "atrio_paths.py"):
        (copy / name).write_bytes((tm.TOOLS / name).read_bytes())
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    proc = subprocess.run([sys.executable, str(copy / "merge.py"), "issue/docs", head, "--repo", str(fx.main),
                           "--brief", tm.BRIEF], env=dict(os.environ, **tm.IDENT), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True, encoding="utf-8", timeout=300)
    tm.refused(proc, fx, before, "needs premerge.py beside it")


def test_alone_it_leaves_nothing_in_the_repository(fx):
    fx.branch("issue/code")
    fx.commit({"tools/calc.py": CALC + "\n\nX = 1\n"})
    before = git(fx.work, "count-objects", "-v"), git(fx.work, "for-each-ref"), git(fx.work, "status", "--porcelain")
    proc = alone(fx, "old-tests")
    assert proc.returncode == 0 and "0 of them ran" in proc.stdout, proc.stdout
    assert before == (git(fx.work, "count-objects", "-v"), git(fx.work, "for-each-ref"),
                      git(fx.work, "status", "--porcelain"))
    assert fx.worktrees() == 1


# ------------------------------------------------------------------------------------------ private text

SECRET = "Quillfeather"


def no_text(out):
    assert "quillfeather" not in out.lower(), "the hit printed the private text"
    return out


@pytest.mark.parametrize("files, message, place", [
    ({"docs/a.md": "docs\nby quillFEATHER\n"}, "work", "'docs/a.md', line 2"),
    ({"docs/Quillfeather.md": "x\n"}, "work", "the name of file 1 of the commit"),
    ({"docs/a.md": "more\n"}, "work\n\nfor Quillfeather", "its message, line 3")])
def test_a_private_word_stops_the_merge_and_is_not_printed(fx, files, message, place):
    words(fx, "# made up\nsomething else\n%s\n" % SECRET)
    fx.branch("issue/docs")
    head = fx.commit(files, message)
    out = tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "private text (entry on line 3 of the list)",
                     head[:8], place, "already on origin")
    no_text(out)


def test_a_line_that_a_later_commit_removes_is_found(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    first = fx.commit({"docs/a.md": "docs\n%s\n" % SECRET})
    head = fx.commit({"docs/a.md": "docs\n"})
    out = tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "commit %s, 'docs/a.md', line 2" % first[:8])
    no_text(out)


def test_alone_before_the_push_it_finds_the_branchs_name_and_says_it_is_not_out_yet(fx):
    words(fx, "quill\\feather\n" + SECRET)
    git(fx.work, "checkout", "-q", "-b", "issue/quillfeather")
    fx.commit({"docs/a.md": "docs\nquill\\\\feather and quill/feather\n"}, push=False)
    proc = alone(fx, "private")
    assert proc.returncode == 2, proc.stdout
    assert "entry on line 2 of the list): the branch's name; not on origin" in proc.stdout
    assert "entry on line 1 of the list): commit" in proc.stdout and "already on" not in proc.stdout
    no_text(proc.stdout)


def test_a_line_that_stood_there_before_is_not_added(fx):
    fx.records({"docs/a.md": "docs\n%s\n" % SECRET})
    words(fx, SECRET)
    head = fx.branch("issue/docs", {"docs/a.md": "new\ndocs\n%s\n" % SECRET})
    out, _message = merged(fx, head, "issue/docs")
    assert "private text: no hit for 1 entries of the list in 1 commit(s) and the branch's name" in out


@pytest.mark.parametrize("text", [None, "# nothing\n\n", "[except main-checkout]\nmore\n"])
def test_with_nothing_to_search_for_it_says_so_and_the_merge_goes_on(fx, text):
    if text is not None:
        words(fx, text)
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    out, message = merged(fx, head, "issue/docs")
    assert "private text: NOT SEARCHED" in out and "no hit" not in out and "clean" not in out
    assert "SEARCHED" not in message


@pytest.mark.parametrize("text, line", [("ok\nre:(", 2), ("re:x*", 1), ("[only here]", 1)])
def test_a_list_that_cannot_be_used_refuses_without_its_text(fx, text, line):
    words(fx, text)
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    out = tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "the private list, line %d" % line)
    assert "only here" not in out


def test_sections_and_expressions(fx):
    words(fx, "[except main-checkout]\nmore\n[except other]\nre:\\bacme-\\d+\n[all]\nzzz\n")
    private = pm.read_list(str(fx.main))
    assert [e.line for e in private.entries] == [4, 6]
    assert pm._hits(private, "see ACME-12") == [4] and pm._hits(private, "xacme-12 more") == []


def test_utf_16_text_is_read(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    (fx.work / "docs" / "w.txt").write_bytes(("a\n%s\n" % SECRET).encode("utf-16"))
    head = fx.commit({})
    tm.refused(fx.run("issue/docs", head), fx, fx.origin_main(), "'docs/w.txt', line 2")


def test_a_list_inside_the_repository_is_refused(fx, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(fx.main))
    with pytest.raises(mt.Refusal, match="inside the repository"):
        pm.read_list(str(fx.main))


def test_the_merge_message_is_searched_too(fx):
    words(fx, "issue-quill\n")
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    before = fx.origin_main()
    out = tm.refused(fx.run("issue/docs", head, brief="issue-quill"), fx, before, "the merge commit's message")
    assert "issue-quill" not in out
