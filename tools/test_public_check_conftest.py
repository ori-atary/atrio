"""The repository's conftest.py: one collection hook that both skips `needs_claude` tests under the public check and
marks the one known gate-1 test defect as a non-strict expected failure (brief atrio-20261219-1, Lane PublicCheck).

A second `pytest_collection_modifyitems` in the file once rebound the first and silently dropped the skip. The tests
run pytest in a subprocess on a tiny copy of the rule, so no session starts and no git runs.
"""
import ast
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN = "skills/compaction-roleopt/test_roleopt_gate1_shell.py"


def test_conftest_defines_one_collection_hook():
    tree = ast.parse((ROOT / "conftest.py").read_text(encoding="utf-8"))
    hooks = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "pytest_collection_modifyitems"]
    assert len(hooks) == 1


def _run(tmp_path, known_body):
    (tmp_path / "conftest.py").write_text((ROOT / "conftest.py").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "pytest.ini").write_text((ROOT / "pytest.ini").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "test_plain.py").write_text(
        "import pytest\n\n@pytest.mark.needs_claude\ndef test_needs():\n    assert False\n", encoding="utf-8")
    known = tmp_path / KNOWN
    known.parent.mkdir(parents=True)
    known.write_text(
        "def test_a_decision_committed_after_a_state_only_commit_still_counts():\n    " + known_body + "\n",
        encoding="utf-8")
    env = dict(os.environ, PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", ATRIO_PUBLIC_CHECK="1")
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rxXs"],
        cwd=tmp_path, env=env, capture_output=True, text=True, timeout=120)


def test_public_check_skips_needs_claude_and_marks_the_known_defect_xfail(tmp_path):
    r = _run(tmp_path, "assert False")
    out = r.stdout
    assert r.returncode == 0, out
    assert "SKIPPED" in out and "ATRIO_PUBLIC_CHECK is set" in out, out
    assert "XFAIL" in out and "known gate-1 defect" in out, out
    assert "1 skipped" in out and "1 xfailed" in out, out


def test_the_known_defect_mark_is_not_strict(tmp_path):
    r = _run(tmp_path, "assert True")
    assert r.returncode == 0, r.stdout
    assert "XPASS" in r.stdout and "1 xpassed" in r.stdout, r.stdout
