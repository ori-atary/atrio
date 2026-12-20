"""The Claude Code plugin folder is built from the repository's sources (tools/build_plugin.py): `skills/` stays the one
place the skills are edited. The first two tests fail while the plugin folder differs from its sources or breaks one of
the plugin directory's file limits; the rest check the build on a small invented repository."""
import json
import os
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import build_plugin as bp  # noqa: E402


@pytest.mark.real_checkout
def test_the_plugin_folder_equals_its_sources():
    assert bp.differences() == [], "run tools/build_plugin.py"


@pytest.mark.real_checkout
def test_the_plugin_folder_keeps_the_directorys_file_limits():
    assert bp.limit_problems() == []


@pytest.mark.real_checkout
def test_the_manifest_names_the_plugin_and_its_licence():
    data = json.loads((REPO / bp.PLUGIN / bp.MANIFEST).read_text(encoding="utf-8"))
    assert data["name"] == "atrio"
    assert data["license"] == "Apache-2.0"
    assert data["version"] == bp.release_version()


def tiny(tmp_path):
    (tmp_path / "skills" / "a" / "sub").mkdir(parents=True)
    (tmp_path / "skills" / "a" / "SKILL.md").write_text("---\nname: a\n---\n", encoding="utf-8")
    (tmp_path / "skills" / "a" / "sub" / "x.py").write_text("print(1)\n", encoding="utf-8")
    (tmp_path / "skills" / "atrio").mkdir()
    (tmp_path / "skills" / "atrio" / "RELEASE.md").write_text("# r\n\nversion: 1.2.3\n", encoding="utf-8")
    (tmp_path / "skills" / "a" / "__pycache__").mkdir()
    (tmp_path / "skills" / "a" / "__pycache__" / "x.pyc").write_bytes(b"\0")
    for name in bp.COPIED_FILES:
        (tmp_path / name).write_text(name + "\n", encoding="utf-8")
    m = tmp_path / bp.PLUGIN / ".claude-plugin"
    m.mkdir(parents=True)
    (m / "plugin.json").write_text(json.dumps({"name": "atrio", "version": "0.0.0"}), encoding="utf-8")
    return tmp_path


def test_a_build_copies_the_skills_and_sets_the_version(tmp_path):
    repo = tiny(tmp_path)
    assert bp.differences(str(repo))
    bp.build(str(repo), out=lambda _: None)
    plugin = repo / bp.PLUGIN
    assert (plugin / "skills" / "a" / "sub" / "x.py").read_text(encoding="utf-8") == "print(1)\n"
    assert not (plugin / "skills" / "a" / "__pycache__").exists()
    assert json.loads((plugin / bp.MANIFEST).read_text(encoding="utf-8"))["version"] == "1.2.3"
    assert (plugin / "LICENSE").is_file() and (plugin / "NOTICE").is_file()
    assert bp.differences(str(repo)) == []


def test_the_check_names_an_edit_made_in_the_copy(tmp_path):
    repo = tiny(tmp_path)
    bp.build(str(repo), out=lambda _: None)
    (repo / bp.PLUGIN / "skills" / "a" / "SKILL.md").write_text("edited by hand\n", encoding="utf-8")
    assert bp.differences(str(repo)) == [bp.PLUGIN.replace(os.sep, "/") + "/skills/a/SKILL.md"]


def test_a_file_that_left_skills_leaves_the_copy(tmp_path):
    repo = tiny(tmp_path)
    bp.build(str(repo), out=lambda _: None)
    (repo / "skills" / "a" / "sub" / "x.py").unlink()
    assert any("its source is gone" in d for d in bp.differences(str(repo)))
    bp.build(str(repo), out=lambda _: None)
    assert not (repo / bp.PLUGIN / "skills" / "a" / "sub").exists()
    assert bp.differences(str(repo)) == []


def test_crlf_and_lf_copies_agree(tmp_path):
    repo = tiny(tmp_path)
    bp.build(str(repo), out=lambda _: None)
    p = repo / bp.PLUGIN / "skills" / "a" / "SKILL.md"
    p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))  # CRLF however it was written
    assert bp.differences(str(repo)) == []


def test_the_limits_name_bin_claude_md_and_a_large_file(tmp_path):
    repo = tiny(tmp_path)
    bp.build(str(repo), out=lambda _: None)
    plugin = repo / bp.PLUGIN
    (plugin / "bin").mkdir()
    (plugin / "bin" / "tool").write_text("x", encoding="utf-8")
    (plugin / "CLAUDE.md").write_text("x", encoding="utf-8")
    (plugin / "big.md").write_bytes(b"x" * (bp.MAX_BYTES + 1))
    (plugin / "icon.png").write_bytes(b"x" * (bp.MAX_BYTES + 1))
    problems = "\n".join(bp.limit_problems(str(repo)))
    assert "bin" in problems and "CLAUDE.md" in problems and "big.md" in problems
    assert "icon.png" not in problems
