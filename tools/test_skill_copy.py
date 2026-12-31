"""The copy of the guard's unit that travels with the /atrio skill (brief atrio-20261214-1, lane 1b).

A release delivers `skills/` and nothing else, so `/atrio` copies the guard, its paths module, the merge tool, its
search for private text, the setup check and the programs that the role pages call into a project from
`skills/atrio/tools/`. Their home stays `tools/`, where this repository's own hook
names the guard. This test fails when the two differ, compared with CRLF folded to LF (a Windows checkout may hold
either), and when the skill's folder holds anything but the unit.
"""
import ast
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
HOME = REPO / "tools"
COPY = REPO / "skills" / "atrio" / "tools"
sys.path[:0] = [str(HOME), str(REPO / "skills" / "atrio")]
import atrio_adopt  # noqa: E402
import atrio_check  # noqa: E402
import atrio_paths  # noqa: E402
import merge  # noqa: E402

UNIT = atrio_adopt.UNIT


def test_the_copy_and_the_setup_check_name_the_same_files():
    assert atrio_check.UNIT == UNIT


def folded(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


@pytest.mark.real_checkout
@pytest.mark.parametrize("name", UNIT)
def test_the_skills_copy_equals_its_home(name):
    assert (COPY / name).is_file(), "skills/atrio/tools/%s is missing: copy it from tools/" % name
    assert folded(COPY / name) == folded(HOME / name), (
        "skills/atrio/tools/%s differs from tools/%s: copy tools/%s over it" % (name, name, name))


@pytest.mark.real_checkout
def test_the_skills_copy_holds_the_unit_and_nothing_else():
    names = sorted(n for n in os.listdir(str(COPY)) if n != "__pycache__")
    assert names == sorted(UNIT)


@pytest.mark.real_checkout
def test_the_merge_tool_takes_every_file_that_copy_delivers(tmp_path):
    """In a project the copy lies under `.claude/`, where the merge tool refuses a character outside its allowed text.
    `tools/` here is not checked for that, so only this test sees such a character before a project does."""
    atrio_paths.run_git(["init", "-q"], cwd=str(tmp_path), check=True, capture_output=True)
    atrio_adopt.copy(str(tmp_path), out=lambda _line: None)
    delivered = [p for p in (tmp_path / ".claude").rglob("*") if p.is_file()]
    assert {p.name for p in delivered} >= set(UNIT) | {atrio_adopt.STANDARD}
    allowed = merge.allowed_text({})
    found = {p.name: merge.disallowed_characters(p.read_bytes().decode("utf-8"), allowed) for p in delivered}
    assert {name: hits for name, hits in found.items() if hits} == {}


@pytest.mark.real_checkout
@pytest.mark.parametrize("name", UNIT)
def test_a_program_of_the_copy_leaves_no_compiled_file(name, tmp_path):
    """A compiled file holds the path of the machine it was made on, and in a project nothing keeps `git add -A` from
    committing it. Each program gets a copy of its own, so that none hides behind another."""
    for each in UNIT:
        (tmp_path / each).write_bytes((COPY / each).read_bytes())
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX")}
    proc = subprocess.run([sys.executable, str(tmp_path / name)], cwd=str(tmp_path), env=env,
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                          encoding="utf-8", errors="replace", timeout=60)
    assert "Traceback" not in proc.stderr, proc.stderr  # one that fell over at an import would leave nothing either
    assert sorted(os.listdir(str(tmp_path))) == sorted(UNIT)


@pytest.mark.real_checkout
@pytest.mark.parametrize("name", UNIT)
def test_a_program_that_imports_a_neighbour_writes_no_compiled_file(name):
    """The start above ends at the usage error: an import inside a function runs only when the program does its work."""
    source = (COPY / name).read_text(encoding="utf-8")
    nodes = list(ast.walk(ast.parse(source)))
    imported = {alias.name for node in nodes if isinstance(node, ast.Import) for alias in node.names}
    imported |= {node.module for node in nodes if isinstance(node, ast.ImportFrom)}
    if imported & {each[:-len(".py")] for each in UNIT}:
        assert "\nsys.dont_write_bytecode = True" in source


def test_folding_takes_crlf_to_lf_only(tmp_path):
    (tmp_path / "a").write_bytes(b"x\r\ny\n\rz")
    assert folded(tmp_path / "a") == b"x\ny\n\rz"
