"""The plugins are built from the repository's sources (tools/build_plugin.py) into a folder git ignores: `skills/`
stays the one place the skills are edited, and only each plugin's manifest, README, LICENSE, NOTICE and icon are
tracked. The real-checkout tests build into a temporary folder and check the result; the rest check the build on a
small invented repository."""
import json
import os
import re
import sys
import zipfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import build_plugin as bp  # noqa: E402

CODEX = REPO / "plugins" / "codex"
NAME = re.compile(r"^(?!.*(?:--|\.\.))[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$")  # the portable schema's name pattern
TOP_KEYS = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords",
            "extensions"}
SKILLS = ["atrio", "compaction-roleopt", "retro", "roadmap-page"]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    return bp.build(str(REPO), str(tmp_path_factory.mktemp("plugins")), say=lambda _: None)


@pytest.mark.real_checkout
def test_the_tracked_plugin_sources_are_right():
    assert bp.source_problems() == []


@pytest.mark.real_checkout
def test_each_built_plugin_keeps_the_directorys_file_limits(built):
    assert {name: bp.limit_problems(folder) for name, folder in built.items()} == {"claude-code": [], "codex": []}


@pytest.mark.real_checkout
def test_a_built_plugin_holds_the_skills_as_they_are_in_skills(built):
    source = bp._walk(str(REPO / "skills"))
    for folder in built.values():
        copy = bp._walk(os.path.join(folder, "skills"))
        assert sorted(copy) == sorted(source)
        assert all(bp.folded(copy[rel]) == bp.folded(source[rel]) for rel in source)


@pytest.mark.real_checkout
def test_the_manifest_names_the_plugin_and_its_licence():
    data = json.loads((REPO / bp.PLUGIN / bp.MANIFEST).read_text(encoding="utf-8"))
    assert data["name"] == "atrio"
    assert data["license"] == "Apache-2.0"
    assert data["version"] == bp.release_version()


@pytest.mark.real_checkout
def test_the_icon_is_a_square_png_the_directory_takes():
    """512 to 2048 px on a side, under the 256 KiB file limit (the directory's own icon cap is 2 MB)."""
    data = (REPO / bp.PLUGIN / ".claude-plugin" / "icon.png").read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) <= bp.MAX_BYTES
    width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    assert width == height and 512 <= width <= 2048


@pytest.mark.real_checkout
def test_the_codex_manifest_keeps_the_portable_schema():
    """OpenAI's portable manifest (agent-plugins.org plugin.schema.json 1.0.0): $schema and name required, no other
    top-level key than the schema's, author only name, email and url, each extension an object."""
    data = json.loads((CODEX / "plugin.json").read_text(encoding="utf-8"))
    assert data["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    assert NAME.match(data["name"]) and len(data["name"]) <= 64
    assert set(data) <= TOP_KEYS, set(data) - TOP_KEYS
    assert set(data.get("author", {})) <= {"name", "email", "url"}
    assert all(isinstance(v, dict) for v in data.get("extensions", {}).values())
    assert all(isinstance(k, str) for k in data.get("keywords", []))
    assert data["version"] == bp.release_version() and data["license"] == "Apache-2.0"


@pytest.mark.real_checkout
def test_the_codex_plugin_ships_no_lifecycle_hooks():
    """OpenAI's public directory refuses a plugin with lifecycle hooks: ATRIO's hooks stay in the project's settings."""
    data = json.loads((CODEX / "plugin.json").read_text(encoding="utf-8"))
    assert "hooks" not in data.get("extensions", {}).get("com.openai", {})
    assert not (CODEX / "hooks").exists()


@pytest.mark.real_checkout
def test_the_codex_plugin_says_it_is_packaging_only():
    text = (CODEX / "README.md").read_text(encoding="utf-8")
    assert "experimental: packaging only; no ATRIO skill has run under Codex" in text


@pytest.mark.real_checkout
def test_each_built_skill_has_a_name_and_a_description(built):
    for folder in built.values():
        skills = Path(folder) / "skills"
        assert sorted(p.parent.name for p in skills.glob("*/SKILL.md")) == SKILLS
        for name in SKILLS:
            text = (skills / name / "SKILL.md").read_text(encoding="utf-8")
            head = text.split("---", 2)[1] if text.startswith("---") else ""
            assert re.search(r"^name:\s*%s\s*$" % re.escape(name), head, re.M), name
            assert re.search(r"^description:", head, re.M), name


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
    for plugin_rel, manifest in bp.HARNESSES:
        m = tmp_path / plugin_rel / manifest
        m.parent.mkdir(parents=True, exist_ok=True)
        m.write_text(json.dumps({"name": "atrio", "version": "1.2.3"}), encoding="utf-8")
        for name in bp.COPIED_FILES:
            (tmp_path / plugin_rel / name).write_text(name + "\n", encoding="utf-8")
    return tmp_path


def test_a_build_copies_the_skills_and_sets_the_version(tmp_path):
    repo = tiny(tmp_path / "repo")
    built = bp.build(str(repo), str(tmp_path / "out"), say=lambda _: None)
    for (plugin_rel, manifest), folder in zip(bp.HARNESSES, (built["claude-code"], built["codex"])):
        out = Path(folder)
        assert (out / "skills" / "a" / "sub" / "x.py").read_text(encoding="utf-8") == "print(1)\n"
        assert not (out / "skills" / "a" / "__pycache__").exists()
        assert json.loads((out / manifest).read_text(encoding="utf-8"))["version"] == "1.2.3"
        assert (out / "LICENSE").is_file() and (out / "NOTICE").is_file()
    assert not (repo / bp.PLUGIN / "skills").exists()  # the build never writes into the source


def test_an_output_folder_inside_the_repository_but_outside_dist_is_refused(tmp_path):
    repo = tiny(tmp_path / "repo")
    keep = repo / "plugins" / "codex" / "plugin.json"
    for bad in (repo / "plugins", repo, repo / "skills" / "x"):
        with pytest.raises(ValueError):
            bp.build(str(repo), str(bad), say=lambda _: None)
        assert keep.is_file() and (repo / "skills" / "a" / "SKILL.md").is_file()
    assert bp.out_problem(str(repo), str(repo / "dist" / "plugins")) is None
    assert bp.out_problem(str(repo), str(tmp_path / "elsewhere")) is None


def test_a_rebuild_drops_a_skill_file_that_left_skills(tmp_path):
    repo = tiny(tmp_path / "repo")
    bp.build(str(repo), str(tmp_path / "out"), say=lambda _: None)
    (repo / "skills" / "a" / "sub" / "x.py").unlink()
    built = bp.build(str(repo), str(tmp_path / "out"), say=lambda _: None)
    assert not (Path(built["claude-code"]) / "skills" / "a" / "sub" / "x.py").exists()


def test_the_zip_holds_the_built_plugin(tmp_path):
    repo = tiny(tmp_path / "repo")
    bp.build(str(repo), str(tmp_path / "out"), zip_it=True, say=lambda _: None)
    with zipfile.ZipFile(tmp_path / "out" / "atrio-claude-code-plugin-1.2.3.zip") as handle:
        names = handle.namelist()
    assert "skills/a/SKILL.md" in names and ".claude-plugin/plugin.json" in names


def test_the_source_check_names_each_wrong_source(tmp_path):
    repo = tiny(tmp_path / "repo")
    assert bp.source_problems(str(repo)) == []
    (repo / bp.PLUGIN / "LICENSE").write_text("changed\n", encoding="utf-8")
    (repo / bp.PLUGIN / "skills").mkdir()
    (repo / "plugins" / "codex" / "plugin.json").write_text(json.dumps({"name": "atrio", "version": "0.0.1"}),
                                                            encoding="utf-8")
    problems = "\n".join(bp.source_problems(str(repo)))
    assert "LICENSE differs" in problems and "skills: the skills are built" in problems and "0.0.1" in problems


def test_crlf_and_lf_copies_agree(tmp_path):
    repo = tiny(tmp_path / "repo")
    p = repo / bp.PLUGIN / "LICENSE"
    p.write_bytes(p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))  # CRLF however it was written
    assert bp.source_problems(str(repo)) == []


def test_the_limits_name_bin_claude_md_and_a_large_file(tmp_path):
    folder = tmp_path / "plugin"
    (folder / "bin").mkdir(parents=True)
    (folder / "bin" / "tool").write_text("x", encoding="utf-8")
    (folder / "CLAUDE.md").write_text("x", encoding="utf-8")
    (folder / "big.md").write_bytes(b"x" * (bp.MAX_BYTES + 1))
    (folder / "icon.png").write_bytes(b"x" * (bp.MAX_BYTES + 1))
    problems = "\n".join(bp.limit_problems(str(folder)))
    assert "bin" in problems and "CLAUDE.md" in problems and "big.md" in problems and "icon.png" in problems
