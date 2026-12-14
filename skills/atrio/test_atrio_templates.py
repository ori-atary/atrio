"""Tests that tie the board's templates to the standard's wording (brief atrio-20261214-8, lane W1).

A template is a mechanism only if a test holds it to the standard's text. Every test here walks the template list of
atrio_adopt.py, so a later template is one more entry there, plus its own tie. The `board` step is tested at the end
on scratch projects with invented names.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402

STANDARD = (HERE / "STANDARD.md").read_text(encoding="utf-8").replace("\r\n", "\n")
TEMPLATES = HERE / ad.TEMPLATES_DIR
ARCHITECTURE = HERE.parent.parent / "docs" / "architecture.md"


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def section(text, start, end):
    """The text from the line that starts with `start` up to the line that starts with `end`."""
    found = re.search(r"^%s.*?(?=^%s)" % (re.escape(start), re.escape(end)), text, re.M | re.S)
    assert found, "the standard has no %r ... %r: this test must follow its renumbering" % (start, end)
    return found.group(0)


def headings(text, prefix="## "):
    return [line[len(prefix):].strip() for line in text.splitlines() if line.startswith(prefix)]


def rule(number):
    """The text of one numbered rule of section 14."""
    body = STANDARD[STANDARD.index("## 14. The work cycle"):]
    found = re.search(r"^%d\. (.*?)(?=^\d+\. |\Z)" % number, body, re.M | re.S)
    assert found
    return found.group(1)


# ------------------------------------------------------------------------------------------- the list itself

def test_every_listed_template_exists_and_no_template_is_unlisted():
    listed = {t[0] for t in ad.TEMPLATES}
    held = {p.name for p in TEMPLATES.iterdir() if p.is_file()}
    assert listed == held, "templates/ and TEMPLATES in atrio_adopt.py must name the same files"
    assert len(listed) == len(ad.TEMPLATES)


def test_templates_are_plain_ascii_and_the_standard_signs_only():
    for name, *_ in ad.TEMPLATES:
        text = template(name)
        for char in text:
            assert char in "\n\t" or 0x20 <= ord(char) <= 0x7E or char == "§", \
                "%s holds %r: templates stay inside the allowed text" % (name, char)


# ------------------------------------------------------------------------------------------ section 8: state

def standard_state_headings():
    block = section(STANDARD, "3. Rewrite the role's state file", "4. Run the gauge")
    items = re.findall(r"^   - (.*?)[;.]$", block, re.M)
    return [i[0].upper() + i[1:] for i in items]


def test_the_standard_still_lists_eleven_state_headings():
    assert len(standard_state_headings()) == 11


def test_state_file_is_born_with_section_8_headings_word_for_word():
    assert headings(template("state.md")) == standard_state_headings()


def test_state_file_keeps_inside_its_cap_and_names_the_role():
    text = template("state.md")
    assert len(text.splitlines()) <= 150
    assert "{role}" in text


# ----------------------------------------------------------------------------------------- section 14: levels

def levels_in_standard():
    return re.findall(r"P(\d): ", rule(1))


def test_standard_orders_four_levels():
    assert levels_in_standard() == ["0", "1", "2", "3"]


def test_backlog_has_the_four_levels_in_the_standards_order():
    assert headings(template("BACKLOG.md")) == ["P" + n for n in levels_in_standard()]


def test_backlog_header_points_to_the_profile_and_repeats_no_level_meaning():
    text = template("BACKLOG.md")
    assert ".claude/atrio/PROFILE.md" in text
    for meaning in ("nothing else starts", "kept, not planned", "no P0 or P1 can move"):
        assert meaning not in text


def test_backlog_items_carry_the_kits_fields():
    text = template("BACKLOG.md")
    kit = (HERE.parent.parent / "board" / "decisions" / "2026-12-11-board-kit-shape.md")
    if kit.exists():  # the kit's decision, where this repository's board is present
        said = kit.read_text(encoding="utf-8").lower()
        for field in ("an id", "a size", "the risk class", "measured cost"):
            assert field in said
    columns = [c.strip() for c in text.split("| Id |")[1].split("\n")[0].split("|")[:-1]]
    assert ["Id"] + columns == ["Id", "Item", "Size", "Class", "Estimate central", "Estimate buffered", "Measured"]
    for field in ("id", "level", "size", "class", "central", "buffered", "measured cost"):
        assert field in text.lower()
    assert "S, M or L" in text and "fast, standard or high-assurance" in text
    assert text.count("| Id |") == 4


def test_profile_section_names_each_level_with_the_standards_meaning():
    text = template("profile-section.md")
    meanings = {"0": "nothing else starts before it", "1": "next", "2": "when no P0 or P1 can move",
                "3": "kept, not planned"}
    said = rule(1)
    for level, meaning in meanings.items():
        assert "P%s: %s" % (level, meaning) in said, "section 14 rule 1 changed: update the profile section"
        assert "- P%s: %s." % (level, meaning) in text
    assert [m for m in re.findall(r"^- (P\d):", text, re.M)] == ["P0", "P1", "P2", "P3"]


def test_profile_section_names_the_architecture_file_the_template_creates():
    text = template("profile-section.md")
    assert "`docs/architecture.md`" in text
    assert any(t[2] == "docs/architecture.md" for t in ad.TEMPLATES)


# ------------------------------------------------------------------------------------- section 13: the page

def test_ceos_page_has_rule_6_parts_as_headings_and_fits_its_cap():
    said = section(STANDARD, "6. **The CEO's page", "7. **A cap").lower()
    said = " ".join(said.split())  # the standard wraps its lines
    text = template("BOARD.md")
    parts = headings(text)
    assert parts == ["Milestone and what remains to it", "What is blocked",
                     "Decisions waiting for the CEO with recommendations", "Risks", "Spend against grant",
                     "Refresh time"]
    listed = said.split(" it holds ", 1)[1].split(". it cites ids")[0]
    assert len(re.split(r",(?: and)? ", listed.replace(" with recommendations", ""))) == 6, \
        "section 13 rule 6 no longer lists six parts: update the CEO's page template"
    for part in parts:
        assert part.lower() in said, "%r is not a part of section 13 rule 6" % part
    assert "about 60 lines" in said and len(text.splitlines()) <= 60


# ------------------------------------------------------------------------------- the architecture's rules page

def test_architecture_template_has_this_repositorys_five_headings_word_for_word():
    if not ARCHITECTURE.exists():
        pytest.skip("docs/architecture.md is not beside the skill: only a checkout of the repository has it")
    ours = [h for h in headings(ARCHITECTURE.read_text(encoding="utf-8").replace("\r\n", "\n"))
            if re.match(r"[1-5]\. ", h)]
    assert len(ours) == 5
    assert headings(template("architecture.md")) == ours


# -------------------------------------------------------------------------------------------- the board step

def make_project(tmp_path, records=None):
    project = tmp_path / "harbor"
    (project / ".git").mkdir(parents=True)
    if records:
        (project / ".claude").mkdir()
        (project / ".claude" / "atrio.json").write_text(json.dumps({"records": {"path": records}}), encoding="utf-8")
    return project


def run_board(project, *extra):
    done = subprocess.run([sys.executable, "-I", str(HERE / "atrio_adopt.py"), "board", "--project", str(project)]
                          + list(extra), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return done.returncode, done.stdout


def test_board_step_writes_every_listed_template_and_the_folders(tmp_path):
    project = make_project(tmp_path)
    code, said = run_board(project)
    assert code == 0, said
    for name in ("BACKLOG.md", "BOARD.md", "state/cto.md", "state/architect.md", "state/tl.md"):
        assert (project / "board" / name).is_file()
    assert (project / "docs" / "architecture.md").is_file()
    for folder in ("briefs", "reviews", "decisions"):
        assert (project / "board" / folder).is_dir()
    assert not (project / "board" / "profile-section.md").exists()  # pasted into the profile, never copied
    assert "# State of the architect" in (project / "board" / "state" / "architect.md").read_text(encoding="utf-8")
    assert "{role}" not in (project / "board" / "state" / "tl.md").read_text(encoding="utf-8")
    assert b"\r" not in (project / "board" / "BACKLOG.md").read_bytes()


def test_board_step_keeps_what_is_there_and_is_repeatable(tmp_path):
    project = make_project(tmp_path)
    (project / "board").mkdir()
    (project / "board" / "BACKLOG.md").write_text("the project's own queue\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 0
    assert "kept      board/BACKLOG.md" in said
    assert (project / "board" / "BACKLOG.md").read_text(encoding="utf-8") == "the project's own queue\n"
    code, again = run_board(project)
    assert code == 0 and "written" not in again


def test_board_step_follows_the_records_path_and_the_board_option(tmp_path):
    project = make_project(tmp_path, records="ops")
    assert run_board(project)[0] == 0
    assert (project / "ops" / "BACKLOG.md").is_file() and not (project / "board").exists()
    other = make_project(tmp_path / "second", records="ops")
    assert run_board(other, "--board", "ledger")[0] == 0
    assert (other / "ledger" / "BOARD.md").is_file()


def test_board_step_stops_when_a_template_is_missing(tmp_path):
    skill = tmp_path / "skill"
    (skill / ad.TEMPLATES_DIR).mkdir(parents=True)
    with pytest.raises(ad.Stop):
        ad.board(make_project(tmp_path), skill=str(skill), out=lambda _s: None)


def write_config(project, records):
    (project / ".claude").mkdir(exist_ok=True)
    (project / ".claude" / "atrio.json").write_text(json.dumps({"records": records}), encoding="utf-8")


def test_board_step_refuses_a_board_outside_the_project(tmp_path):
    project = make_project(tmp_path)
    code, said = run_board(project, "--board", "../escaped")
    assert code == 1 and said.startswith("STOP") and not (tmp_path / "escaped").exists()
    other = make_project(tmp_path / "second")
    write_config(other, {"path": "../escaped"})
    code, said = run_board(other)
    assert code == 1 and "STOP" in said and not (tmp_path / "second" / "escaped").exists()


def test_board_step_refuses_a_malformed_records_key(tmp_path):
    project = make_project(tmp_path)
    write_config(project, ["board"])
    code, said = run_board(project)
    assert code == 1 and "STOP" in said and not (project / "board").exists()


def test_board_step_stops_when_the_records_live_on_another_branch(tmp_path):
    project = make_project(tmp_path)
    write_config(project, {"branch": "records", "path": "board"})
    code, said = run_board(project)
    assert code == 1 and "STOP" in said and "records" in said and "by hand" in said
    assert not (project / "board").exists()


def test_board_step_stops_when_the_board_folder_is_a_file(tmp_path):
    project = make_project(tmp_path)
    (project / "board").write_text("not a folder\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 1 and said.startswith("STOP") and "Traceback" not in said


def test_board_step_stops_when_a_front_page_sits_at_the_project_root(tmp_path):
    project = make_project(tmp_path, records="ops")
    (project / "BOARD.md").write_text("the project's own front page\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 1 and said.startswith("STOP") and "BOARD.md" in said and "ops/BOARD.md" in said
    assert not (project / "ops").exists() and not (project / "docs").exists()
