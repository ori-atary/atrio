"""The release payload names no sub-project of this repository (brief atrio-20261216-2, Lane Records; the CEO's
"critical gate", backlog item 112).

A release delivers `skills/` and nothing else, templates included. Every tracked file under `skills/` is read, its
name too, and fails the test when it holds a word of FORBIDDEN, whatever its case. The list lives here and nowhere in
`skills/`: this file is outside the payload, so the list cannot trip the test it feeds. Add a word to the list to
close another leak.
"""
import re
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


# Model ids stay out of docs/ (brief atrio-20261219-1, finding 17): the pages name a model by its tier, the top tier
# or the economical tier. A dated run record (docs/consults/) keeps the ids its run used.
MODEL_ID = re.compile(r"\bclaude-(?:opus|sonnet|haiku|fable)-\d[-\w.]*|\b(?:opus|sonnet|haiku|fable)-\d[-\w.]*", re.I)


def model_ids_in_docs(root):
    """[(file, id)] for each tracked docs/ page outside docs/consults/ that holds a model id."""
    out = atrio_paths.run_git(["ls-files", "-z", "--", "docs"], cwd=str(root), capture_output=True, check=True)
    found = []
    for rel in (n for n in out.stdout.decode("utf-8").split("\0") if n.endswith(".md")):
        if rel.startswith("docs/consults/"):
            continue
        text = (Path(root) / rel).read_text(encoding="utf-8", errors="ignore")
        found += [(rel, m.group(0)) for m in MODEL_ID.finditer(text)]
    return found


@pytest.mark.real_checkout
def test_docs_outside_dated_run_records_name_no_model_id():
    assert model_ids_in_docs(REPO) == []


def test_a_model_id_in_a_docs_page_fails_the_scan_and_a_tier_name_does_not(tmp_path):
    atrio_paths.run_git(["init", "-q"], cwd=str(tmp_path), capture_output=True, check=True)
    (tmp_path / "docs" / "consults").mkdir(parents=True)
    (tmp_path / "docs" / "a.md").write_text("on the economical tier, and Opus is a name\n", encoding="utf-8")
    (tmp_path / "docs" / "consults" / "run.md").write_text("a run on model-id sonnet-5-5\n", encoding="utf-8")
    atrio_paths.run_git(["add", "-A"], cwd=str(tmp_path), capture_output=True, check=True)
    assert model_ids_in_docs(tmp_path) == []
    (tmp_path / "docs" / "a.md").write_text("the id sonnet-5-5 here\n", encoding="utf-8")
    assert model_ids_in_docs(tmp_path) == [("docs/a.md", "sonnet-5-5")]
