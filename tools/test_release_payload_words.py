"""The release payload names no sub-project of this repository (brief atrio-20261216-2, Lane Records; the CEO's
"critical gate", backlog item 112).

A release delivers `skills/` and nothing else, templates included. Every tracked file under `skills/` is read, its
name too, and fails the test when it holds a word of FORBIDDEN, whatever its case. The list lives here and nowhere in
`skills/`: this file is outside the payload, so the list cannot trip the test it feeds. Add a word to the list to
close another leak.
"""
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import atrio_paths  # noqa: E402

FORBIDDEN = ("atrio-bench", "atrio-vscode", "bench TL", "vscode TL")


def scan(root, files):
    """[(file, word)] for each file under `root` (names relative, with `/`) that holds a forbidden word, in its name
    or in its text read as bytes (a file that is not text is read as it is)."""
    found = []
    for rel in files:
        text = rel.lower() + "\n" + (Path(root) / rel).read_bytes().decode("utf-8", "ignore").lower()
        found += [(rel, word) for word in FORBIDDEN if word.lower() in text]
    return found


def tracked(root):
    out = atrio_paths.run_git(["ls-files", "-z", "--", "skills"], cwd=str(root), capture_output=True, check=True)
    return [n for n in out.stdout.decode("utf-8").split("\0") if n]


@pytest.mark.real_checkout
def test_no_tracked_file_under_skills_names_a_sub_project():
    files = tracked(REPO)
    assert files, "git lists no file under skills/"
    assert scan(REPO, files) == []


def test_a_planted_word_fails_the_scan_in_any_case_and_in_a_name(tmp_path):
    (tmp_path / "skills" / "atrio" / "templates").mkdir(parents=True)
    (tmp_path / "skills" / "atrio" / "SKILL.md").write_text("a clean skill\n", encoding="utf-8")
    assert scan(tmp_path, ["skills/atrio/SKILL.md"]) == []
    for word in FORBIDDEN:
        for planted in (word, word.upper(), word.title()):
            (tmp_path / "skills" / "atrio" / "templates" / "t.md").write_text("see %s here\n" % planted, "utf-8")
            assert scan(tmp_path, ["skills/atrio/templates/t.md"]) == [("skills/atrio/templates/t.md", word)]
    named = tmp_path / "skills" / "atrio-bench-notes.md"
    named.write_text("clean text\n", encoding="utf-8")
    assert scan(tmp_path, ["skills/atrio-bench-notes.md"]) == [("skills/atrio-bench-notes.md", "atrio-bench")]


def test_the_list_cannot_trip_the_scan_because_this_file_is_outside_the_payload():
    here = Path(__file__).resolve()
    assert "skills" not in here.relative_to(REPO).parts
    assert any(word.lower() in here.read_text(encoding="utf-8").lower() for word in FORBIDDEN)  # the list is here
    tree = REPO / "skills"
    assert not any(word.lower() in p.read_text(encoding="utf-8", errors="ignore").lower()
                   for p in tree.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                   for word in ("forbidden = (",))  # nor is the list's own name in the payload
