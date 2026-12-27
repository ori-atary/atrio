"""Tests that tie the board's templates to the standard's wording (brief atrio-20261214-8, lane W1).

A template is a mechanism only if a test holds it to the standard's text. Every test here walks the template list of
atrio_adopt.py, so a later template is one more entry there, plus its own tie. The `board` step is tested at the end
on scratch projects with invented names.

A test marked with WORDS_210 holds the words before 2.10: it is skipped once the standard is 2.10 or higher (ticket
T-25; `standard_version.py` decides), and `test_words_210.py` holds what goes on.
"""
import importlib.util
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402
from standard_version import BEFORE_210, WORDS_210  # noqa: E402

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


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_standard_still_lists_eleven_state_headings():
    assert len(standard_state_headings()) == 11


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_state_file_is_born_with_section_8_headings_word_for_word():
    assert headings(template("state.md")) == standard_state_headings()


def test_charter_and_intake_are_listed_with_no_placement():
    placed = {t[0]: t[1:] for t in ad.TEMPLATES}
    assert placed["charter.md"] == (None, None, False) and placed["intake.md"] == (None, None, False)


def test_the_helper_templates_are_listed_with_no_placement():
    placed = {t[0]: t[1:] for t in ad.TEMPLATES}
    assert placed["helper.md"] == (None, None, False) and placed["helper-note.md"] == (None, None, False)


def test_state_file_keeps_inside_its_cap_and_names_the_role():
    text = template("state.md")
    assert len(text.splitlines()) <= 150
    assert "{{role}}" in text


def test_state_file_is_born_with_the_five_parts_the_gauge_asks_for():
    assert tuple(headings(template("state.md"))) == GAUGE.STATE_HEADINGS_210


def test_no_page_of_the_board_asks_for_an_estimate_or_a_level():
    """CEO-51: a task carries a size and no estimate; its place in the order is its rank."""
    for name in ("PROJECT.md", "BOARD.md", "BACKLOG.md", "order.md", "state.md"):
        assert not re.search(r"estimate|spend|grant|\bP[0-3]\b", template(name), re.I), name


def test_the_ceos_page_has_what_the_programs_read():
    """The asks' program writes under the first, the gauge gives the CTO the second, the status page reads "Blocked",
    and the board's check a line `Refreshed:`, which has no time until the CTO writes one."""
    text = template("BOARD.md")
    assert headings(text) == ["Decisions waiting", GAUGE.NEXT_HEADING, "In flight", "Blocked", "Risks"]
    assert len(re.findall(r"^Refreshed: <yyyy-mm-dd> <hh:mm> local$", text, re.M)) == 1


OURS = {"name": "atrio", "branch": "main", "setting": "400,000", "compaction": "366,000", "hand_over_line": "330,000",
        "short_step_line": "280,000", "gauge": "skills/compaction-roleopt/roleopt_gauge.py",
        "gauge_failures_page": "docs/gauge-failures.md", "seat_files_page": "docs/seat-files.md",
        "measured_page": "docs/consults/atrio-20261218-3.md"}


def test_the_trust_page_has_three_headings_a_line_under_each_and_no_example():
    text = template("trust.md")
    assert headings(text) == ["1. Testable: the builder", "2. Mergeable: the reader's second stage",
                              "3. Trustworthy: the CTO, before accepting"]
    for part in text.split("\n## ")[1:]:
        assert len([line for line in part.splitlines()[1:] if line.strip()]) == 1, part
    assert not re.search(r"^\s*[-*] |\bT-\d", text, re.M)


def test_the_project_file_has_the_parts_of_the_ceos_structure_and_the_one_the_team_lead_reads_first():
    read_first = re.search(r'its part "([^"]+)"', (TEMPLATES / "roles" / "tl.md").read_text(encoding="utf-8")).group(1)
    assert headings(template("PROJECT.md")) == ["Background", "Assumptions and principles", "What", "So what",
                                                "Now what", read_first, "Where to look"]


def test_the_glossary_ends_with_an_empty_table_for_the_projects_own_words():
    assert template("glossary.md").split("\n## ")[-1].startswith("The words of this project\n")
    assert template("glossary.md").endswith("\n\n| Word | Meaning |\n|---|---|\n")


def pages_apart(gauge, glossary):
    """Which of the two templates, filled with this repository's values, no longer equals our page."""
    docs = HERE.parent.parent / "docs"
    ours = [(docs / name).read_text(encoding="utf-8").replace("\r\n", "\n") for name in ("gauge.md", "glossary.md")]
    cut = "\n## The words of this project\n"
    assert cut in ours[1] and cut in glossary
    return [name for name, same in (("gauge.md", ad.fill(gauge, OURS) == ours[0]),
                                    ("glossary.md", glossary.split(cut)[0] == ours[1].split(cut)[0])) if not same]


@pytest.mark.real_checkout
def test_the_gauges_page_and_the_upper_glossary_equal_ours():
    gauge, glossary = template("gauge.md"), template("glossary.md")
    assert pages_apart(gauge, glossary) == [], "a change of docs/gauge.md or of the glossary's upper part changes its " \
                                               "template in skills/atrio/templates/ too"
    assert pages_apart(gauge.replace("fills up", "is full"), glossary) == ["gauge.md"]
    assert pages_apart(gauge, glossary.replace("Any piece of work", "A piece of work")) == ["glossary.md"]


# ----------------------------------------------------------------------------------------- section 14: levels

def levels_in_standard():
    return re.findall(r"P(\d): ", rule(1))


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_standard_orders_four_levels():
    assert levels_in_standard() == ["0", "1", "2", "3"]


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_backlog_has_the_four_levels_in_the_standards_order():
    assert headings(template("BACKLOG.md")) == ["P" + n for n in levels_in_standard()]


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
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

@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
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
    (project / ".claude" / "atrio").mkdir(parents=True)
    (project / ".claude" / "atrio" / "roles.json").write_text(json.dumps({
        "name": "harbor", "title": "Harbor", "board": records or "board", "integration_branch": "main",
        "required_check": ["{python}", "-m", "unittest"], "autocompact": 400000, "paths": {}, "risky": [],
        "models": {"worker": "w", "reviewer": "r", "helper": "h"}, "this_project": {}}), encoding="utf-8")
    if records:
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
    for name in ("BACKLOG.md", "BOARD.md", "PROJECT.md", "tasks/BACKLOG.md", "state/cto.md", "state/architect.md",
                 "state/tl.md"):
        assert (project / "board" / name).is_file()
        assert "{{" not in (project / "board" / name).read_text(encoding="utf-8"), name
    for name in ("architecture.md", "trust.md", "glossary.md", "gauge.md"):
        assert "{{" not in (project / "docs" / name).read_text(encoding="utf-8"), name
    assert (project / "docs" / "notes").is_dir() and (project / "docs" / "consults").is_dir()
    assert "# The order" in (project / "board" / "tasks" / "BACKLOG.md").read_text(encoding="utf-8")
    for folder in ("briefs", "reviews", "decisions"):
        assert (project / "board" / folder).is_dir()
    assert not (project / "board" / "profile-section.md").exists()  # pasted into the profile, never copied
    for name in ("profile-section.md", "charter.md", "intake.md"):  # read by the window, never copied
        assert not list(project.rglob(name)), "`board` copied %s" % name
    assert not (project / "board" / "CHARTER.md").exists()  # the charter is born only after the human confirms it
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
    assert "`ops/tasks/BACKLOG.md`" in (project / "ops" / "BACKLOG.md").read_text(encoding="utf-8")
    other = make_project(tmp_path / "second", records="ledger")
    (other / ".claude" / "atrio.json").unlink()
    assert run_board(other, "--board", "ledger")[0] == 0
    assert (other / "ledger" / "BOARD.md").is_file()


@pytest.mark.parametrize("before_roles", (True, False))
def test_board_step_never_writes_a_second_board_beside_the_one_the_values_name(tmp_path, before_roles):
    project = make_project(tmp_path, records="ops")
    if before_roles:  # `roles` writes atrio.json: without it the folder would be `board`
        (project / ".claude" / "atrio.json").unlink()
    before = everything_in(project)
    code, said = run_board(project, *([] if before_roles else ["--board", "ledger"]))
    assert code == 1 and "to %s/" % ("board" if before_roles else "ledger") in said and "says ops/" in said, said
    assert everything_in(project) == before


def everything_in(project):
    return sorted((str(p.relative_to(project)), p.read_bytes() if p.is_file() else None) for p in project.rglob("*"))


@pytest.mark.parametrize("roleopt, why", [
    ({"roles": {}}, "old words"), ({"words": "2.8"}, "old words"), ([], "not a JSON object"),
    ("{broken", "not a JSON object"), (None, "roles.json is not there")])
def test_board_step_writes_nothing_with_the_old_words_or_without_the_values(tmp_path, roleopt, why):
    project = make_project(tmp_path)
    if roleopt is None:
        (project / ".claude" / "atrio" / "roles.json").unlink()
    else:
        (project / ".claude" / "roleopt.json").write_text(
            roleopt if isinstance(roleopt, str) else json.dumps(roleopt), encoding="utf-8")
    before = everything_in(project)
    code, said = run_board(project)
    assert code == 1 and why in said, said
    assert everything_in(project) == before


def test_board_step_goes_on_where_the_gauge_has_the_new_words(tmp_path):
    project = make_project(tmp_path)
    (project / ".claude" / "roleopt.json").write_text('{"words": "2.10"}', encoding="utf-8")
    assert run_board(project)[0] == 0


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


def test_board_step_keeps_a_front_page_at_the_project_root_and_writes_no_second_one(tmp_path):
    project = make_project(tmp_path, records="ops")
    (project / "BOARD.md").write_text("the project's own front page\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 0, said
    assert "kept      BOARD.md (the project's front page, at its root" in said
    assert (project / "BOARD.md").read_text(encoding="utf-8") == "the project's own front page\n"
    assert not (project / "ops" / "BOARD.md").exists()
    assert "stands on `BOARD.md`" in (project / "ops" / "PROJECT.md").read_text(encoding="utf-8")
    assert (project / "ops" / "BACKLOG.md").is_file() and (project / "docs" / "architecture.md").is_file()
    code, again = run_board(project)
    assert code == 0 and "written" not in again and not (project / "ops" / "BOARD.md").exists()


def test_board_step_writes_the_front_page_when_the_root_one_is_absent_or_the_board_has_its_own(tmp_path):
    project = make_project(tmp_path, records="ops")
    (project / "ops").mkdir()
    (project / "ops" / "BOARD.md").write_text("already in the board\n", encoding="utf-8")
    (project / "BOARD.md").write_text("a root page too\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 0 and "kept      ops/BOARD.md" in said
    assert (project / "ops" / "BOARD.md").read_text(encoding="utf-8") == "already in the board\n"


SEATS = ".claude/atrio/seats/"


def test_board_step_adds_the_seats_ignore_rule_once_and_touches_no_other_line(tmp_path):
    project = make_project(tmp_path)
    code, said = run_board(project)
    assert code == 0 and "written   .gitignore" in said
    assert (project / ".gitignore").read_bytes() == (SEATS + "\n").encode()
    code, again = run_board(project)
    assert code == 0 and "kept      .gitignore" in again and "written" not in again
    assert (project / ".gitignore").read_bytes() == (SEATS + "\n").encode()


def test_board_step_appends_the_rule_after_the_projects_own_lines_in_their_line_ending(tmp_path):
    project = make_project(tmp_path)
    (project / ".gitignore").write_bytes(b"node_modules/\r\n# mine\r\nbuild")  # no final newline, CRLF
    assert run_board(project)[0] == 0
    assert (project / ".gitignore").read_bytes() == b"node_modules/\r\n# mine\r\nbuild\r\n" + SEATS.encode() + b"\r\n"
    other = make_project(tmp_path / "second")
    (other / ".gitignore").write_bytes(b"dist/\n")
    assert run_board(other)[0] == 0
    assert (other / ".gitignore").read_bytes() == b"dist/\n" + SEATS.encode() + b"\n"


def test_board_step_never_duplicates_the_rule_however_it_is_spelled(tmp_path):
    for spelling in (SEATS, ".claude/atrio/seats", "/" + SEATS, SEATS + "  "):
        project = make_project(tmp_path / ("p%d" % len(spelling)))
        before = ("keep\n" + spelling + "\nmore\n").encode()
        (project / ".gitignore").write_bytes(before)
        code, said = run_board(project)
        assert code == 0 and "kept      .gitignore" in said
        assert (project / ".gitignore").read_bytes() == before


def test_board_step_does_not_ignore_more_of_claude_than_the_seats(tmp_path):
    project = make_project(tmp_path)
    run_board(project)
    assert (project / ".gitignore").read_text(encoding="utf-8").split() == [SEATS]


# ------------------------------------------------------------------ the forms of the handoffs (brief -11, lane T)
#
# `brief.md`, `lanes.md`, `consult.md` and `review.md` carry the words of consults -10 and -12. Where the standard has
# the section that holds a form's parts ("Handoffs", brief-building in section 4, the consult's answer in section 3),
# the form is held to that text. A standard or a check without it fails these tests, never skips them: a renamed
# section or constant must show. They need the standard of v2.6 and the setup check with --record beside them.

def lowered(text):
    return " ".join(text.lower().split())  # the standard wraps its lines


def handoffs_say(what):
    assert "## 15. Handoffs" in STANDARD, "this standard has no section 15: %s" % what


def bold_parts(text):
    return re.findall(r"(?:^(?:- )?|(?<=> ))\*\*([^*\n]+?)[.:]?\*\*", text, re.M)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_every_section_a_template_cites_exists_in_the_standard():
    sections = len(re.findall(r"^## \d+\. ", STANDARD, re.M))
    for name in ("brief.md", "lanes.md", "consult.md", "review.md"):
        for number in re.findall(r"§(\d+)", template(name)):
            assert 0 <= int(number) < sections, "%s cites section %s, which the standard does not have" % (name, number)
        for kind, number in re.findall(r"§(1[34]) rule (\d+)", template(name)):
            body = STANDARD[STANDARD.index("## %s. " % kind):]
            assert re.search(r"^%s\. " % number, body, re.M), "%s cites %s rule %s" % (name, kind, number)
        for step in re.findall(r"§4 steps? (\d+)", template(name)):
            assert re.search(r"^%s\. \*\*" % step, section(STANDARD, "## 4.", "## 5."), re.M)


def test_the_four_forms_name_each_other_and_the_board_consistently():
    brief, lanes = template("brief.md"), template("lanes.md")
    assert brief.startswith("---\nid: <p>-<yyyymmdd>-<n>\nkind: brief\n")
    assert "# Brief <id>:" in brief and "# Lanes of brief <id>" in lanes
    assert template("consult.md").startswith("# Consult <id>:")
    assert template("review.md").startswith("---\nbrief: <id>\n")


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_brief_holds_the_short_parts_and_the_full_form_adds_five():
    handoffs_say("brief-building lives in section 4 step 1 of v2.6")
    said = lowered(section(STANDARD, "## 4.", "## 5."))
    text = template("brief.md")
    parts = bold_parts(text)
    short = ["Status and authority", "Grounding", "Requires", "The short version", "Definition of Done", "Out of scope",
             "Decisions for the CEO"]
    full = ["Definitions", "Findings to fix first", "Hard lines", "Operations and privacy", "Weak spots"]
    assert parts[:len(short)] == short
    assert parts[len(short):len(short) + len(full)] == full
    assert parts[len(short) + len(full):][:2] == ["Messages", "Reporting"]  # Reporting is section 7's
    for name in [n for n in short if n != "The short version"]:
        assert name.lower().replace("decisions for the ceo", "decisions") in said, name
    for name in full:
        assert name.lower() in said, "%r is a part of the full form in section 4 step 1" % name
    for mark in ("exists", "designed", "new", "inferred", "unverified"):
        assert "(%s" % mark in text and "%s (" % mark in said, mark
    assert "Not authorised:" in text and "Default:" in text


def test_the_brief_names_a_seat_and_an_area():
    front, rest = template("brief.md").split("\n---\n", 1)
    assert "\nto: TL\n" in front and "\narea: [<" in front
    note = one_line(rest)
    assert "`to:` names a seat in this repository: `TL`, or `TL` followed by the name for a named one" in note
    assert "`area:` lists" in note and "(`[]` for none)" in note


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_lane_file_holds_the_challenge_the_five_tl_parts_and_the_report():
    handoffs_say("brief-building lives in section 4 step 1 of v2.6")
    said = lowered(section(STANDARD, "## 4.", "## 5."))
    parts = bold_parts(template("lanes.md"))
    assert parts[:6] == ["Challenge", "Reused", "Method and architecture", "Contracts between lanes", "Testing",
                         "Phases and estimate"]
    for word in ("what is reused", "the method", "contracts between lanes", "the testing", "phases"):
        assert word in said, word
    assert headings(template("lanes.md")) == ["Consult <id>/tl/<n>", "Lane states", "Report"]
    report = template("lanes.md").split("## Report", 1)[1]
    assert [p for p in bold_parts(report)] == ["Definition of Done", "Merged", "Cost", "Docs made untrue",
                                               "Findings outside the lanes", "Not done"]
    # section 4 step 7 lists the same items in the report the lane file holds
    for word in ("definition of done", "merges", "measured cost", "findings outside the lanes", "what was not done"):
        assert word in said, word


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_a_merged_lanes_line_names_the_docs_the_merge_made_untrue():
    handoffs_say("the habit lives in section 4 step 5 of v2.6")
    assert "names in the lane file the docs the merge made untrue" in lowered(section(STANDARD, "## 4.", "## 5."))
    lane_states = template("lanes.md").split("## Lane states", 1)[1].split("## Report", 1)[0]
    assert "docs the merge made untrue" in " ".join(lane_states.split()) and '"none"' in lane_states


# ------------------------------------------------------------------------------------- v2.8: the task contracts
# Brief atrio-20261222-6, lane Templates28. Each phrase is held in the standard's part and in the template, so a change
# on either side fails (docs/architecture.md, convention 14).

def one_line(text):
    return " ".join(text.split())


def held(part, name, *phrases):
    said, form = one_line(part).lower(), one_line(template(name)).lower()
    for phrase in phrases:
        assert phrase.lower() in said, "the standard no longer says %r" % phrase
        assert phrase.lower() in form, "%s no longer says %r" % (name, phrase)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_brief_holds_its_requires_its_ensures_and_its_reporting():
    step = section(STANDARD, "1. **Brief", "2. **Challenge")
    held(step, "brief.md", "The Grounding facts marked exists or designed that the work cannot start without",
         "numbered items, each a check someone can run or read", "written in the project's glossary words")
    for words in ("are the brief's requires", "Its Definition of Done is its ensures"):
        assert words in one_line(step), words
    text = template("brief.md")
    assert text.index("**Grounding.**") < text.index("**Requires.**") < text.index("**The short version.**")
    assert "**Definition of Done.** <The brief's ensures." in text and re.search(r"^1\. <", text, re.M)
    assert "**Reporting.** Milestones only (STANDARD §7)." in text
    # below Messages: the record check does not know "Reporting" as a part, so higher up its line would count as the
    # text of the part above it, and that part could be emptied unnoticed
    assert text.index("**Messages.**") < text.index("**Reporting.**")
    coordination = one_line(section(STANDARD, "## 7.", "## 8."))
    assert "**Milestones, not steps.** Inside a brief the TL messages the CTO only at" in coordination


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_lane_file_holds_one_contract_per_lane_and_the_reports_ensures():
    steps = section(STANDARD, "2. **Challenge", "3. **Class.**")
    held(steps, "lanes.md", "or outside calls beyond",
         "citing the Definition-of-Done item, consult or request line it serves",
         "Only a line's writer changes it, with a dated line: the TL for its own lines, the CTO, the Architect or the "
         "CEO for a line it inherited",
         "For an inherited line, its writer rules in its own file (§13 rule 3) and the TL copies the change in, "
         "citing it")
    for word in ("what the lane may touch", "its requires", "its ensures", "invariants it is checked against (all"):
        assert word in one_line(steps), word
    block = template("lanes.md").split("### Contract: lane <name>\n", 1)[1].split("\n\n", 1)[0]
    assert re.findall(r"^- ([^:]+):", block, re.M) == ["May touch", "Requires", "Ensures", "Invariants"]
    assert "- Invariants: all " in block
    held(section(STANDARD, "## 4.", "## 5."), "lanes.md", "the lane ensures that met it")
    reported = one_line(section(STANDARD, "## 4.", "## 5."))
    assert "each item of the Definition of Done, met or not, with its evidence" in reported
    report = template("lanes.md").split("## Report", 1)[1]
    line = one_line(report.split("**Definition of Done:**", 1)[1].split("**Merged:**", 1)[0])
    assert "each item, met or not, with the lane ensures that met it" in line and "evidence" in line


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_review_record_holds_the_contract_part():
    reviewer = section(STANDARD, "### The reviewer", "## 6.")
    held(reviewer, "review.md", "contract, after Stage 1",
         "each ensures line of the lane's contract, met or not met, with its evidence", "invariant the lane touches",
         "assumed and did not check", "change to the contract since the lane opened, with its writer",
         "An unmet ensures line, an ensures line or a check the worker left undone and did not say so, and an "
         "unexplained change to the contract are each a Must-fix")
    text = template("review.md")
    assert text.index("**Stage 1") < text.index("## Contract") < text.index("## Must fix")
    for label in ("Assumed", "Not checked"):
        assert re.search(r"^\*\*%s\.\*\*\n- <" % label, text, re.M), "%s is not a list" % label


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_consult_form_holds_what_section_3_asks_of_an_answer():
    handoffs_say("a consult's answer is described in section 3 Architect of v2.6")
    said = lowered(section(STANDARD, "### Architect", "### Team lead"))
    assert "a consult's answer" in said
    for word in ("the answer first", "what was read and what was not", "question by question",
                 "what each role decides next", "leaves unanswered", "dated lines"):
        assert word in said, word
    text = template("consult.md")
    assert headings(text) == ["<Each question, in the asker's words>", "Who decides what", "Not answered here",
                              "Forward lines"]
    assert bold_parts(text.split("## ", 1)[0]) == ["The answer", "Read for it", "Not read"]
    assert "STANDARD <" in text and "§2 for a departure from a rule" in text


def test_the_review_record_has_the_merge_tools_header_and_no_other():
    sys.path.insert(0, str(HERE / "tools"))
    try:
        import merge
    finally:
        sys.path.pop(0)
    text = template("review.md")
    rec = merge.parse_front_matter(text)
    assert rec is not None and list(rec) == ["brief", "branch", "head", "stage", "verdict", "must_fix", "ceo_only"]
    assert rec["must_fix"] == [] and rec["ceo_only"] == [] and rec["stage"] == "2"
    assert merge.read_verdict(rec) is None, "an unfilled template must never count as a verdict"
    filled = dict(rec, brief="atrio-20261201-1", branch="issue/atrio-20261201-1-x", head="a" * 40,
                  verdict="PASS-WITH-MINORS")
    assert merge.read_verdict(filled)["verdict"] == "PASS-WITH-MINORS"
    # from 2.10 on the reader's page names all the verdicts, and the standard does not
    said = (ROOT / ".claude/agents/atrio-reviewer.md").read_text(encoding="utf-8") if WORDS_210 else STANDARD
    for word in ("PASS", "PASS-WITH-MINORS", "FAIL"):
        assert word in rec["verdict"] and word in lowered(said).upper()


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_review_record_follows_the_reviewers_output_in_the_standard():
    said = lowered(section(STANDARD, "### The reviewer", "## 6."))
    body = template("review.md").split("\n---\n", 1)[1]
    assert headings(body) == ["Contract", "Must fix", "Should fix", "Nice to have", "Evidence",
                              "Assumed and not checked"]
    for word in ("what this change does", "must fix / should fix / nice to have", "head commit",
                 "what it assumed and what it did not check, each on its own line"):
        assert word in said, word
    for part in ("What this change does", "Read", "Stage 1, value and placement", "Not checked", "Verdict"):
        assert part in bold_parts(body), part
    handoffs_say("the reviewer's output gains the stage-1 line and the evidence in v2.6")
    assert "the evidence" in said and "stage-1 answer" in said


def test_the_forms_carry_the_part_names_the_record_check_reads():
    sys.path.insert(0, str(HERE / "tools"))
    try:
        import atrio_check
    finally:
        sys.path.pop(0)
    names = {"brief.md": ("BRIEF_SHORT", "BRIEF_FULL"), "lanes.md": ("LANE_FULL", "REPORT_PARTS"),
             "review.md": ("REVIEW_HEADINGS",)}
    assert hasattr(atrio_check, "BRIEF_SHORT"), "the setup check beside this skill has no --record mode"
    for name, constants in names.items():
        text = template(name)
        for constant in constants:
            for part in getattr(atrio_check, constant):
                assert "**%s" % part in text or "## %s" % part in text, "%s lacks %r, which --record reads" % (name, part)
    for part in atrio_check.ACCEPT_PARTS:
        assert "**%s:**" % part in template("brief.md")


def test_the_forms_never_land_in_a_folder_the_merge_tool_reads():
    for name, where, path, _ in ad.TEMPLATES:
        if name in ("brief.md", "lanes.md", "consult.md", "review.md"):
            assert where == "board" and path == "templates/" + name
            assert path.split("/")[0] not in ("reviews", "decisions", "briefs")


def test_board_step_writes_the_four_forms_into_the_templates_folder(tmp_path):
    project = make_project(tmp_path)
    code, said = run_board(project)
    assert code == 0, said
    for name in ("brief.md", "lanes.md", "consult.md", "review.md"):
        assert (project / "board" / "templates" / name).read_text(encoding="utf-8") == template(name)
    for folder in ("reviews", "decisions"):
        assert [p.name for p in (project / "board" / folder).iterdir()] == [".gitkeep"]
    code, again = run_board(project)
    assert code == 0 and "written" not in again and "kept      board/templates/review.md" in again


def test_a_projects_own_brief_files_are_kept_never_renamed(tmp_path):
    project = make_project(tmp_path)
    (project / "board" / "templates").mkdir(parents=True)
    (project / "board" / "templates" / "brief.md").write_text("the project's own brief form\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 0 and "kept      board/templates/brief.md" in said
    assert (project / "board" / "templates" / "brief.md").read_text(encoding="utf-8") == "the project's own brief form\n"
    assert (project / "board" / "templates" / "lanes.md").is_file()


# --------------------------------------------------------------- a filled form holds its form under the record check

SAMPLE = "sample text"
HEAD = "a" * 40


def fill(text, replacements, keep=None):
    """Replace the placeholders that need a particular value, then every other `<...>` with sample text. `keep` is
    one placeholder left as the template has it, where it first stands."""
    for pattern, value in replacements:
        text, count = re.subn(pattern, value, text, flags=re.S | re.M)
        assert count, "the template has no %r to fill: update this test" % pattern
    kept = []

    def sample(found):
        if keep is not None and found.group(0) == keep and not kept:
            kept.append(1)
            return keep
        return SAMPLE
    text = re.sub(r"<[^<>]*>", sample, text)
    assert keep is None or kept, "the template has no %r to leave: update this test" % keep
    return text


def drop(text, start, end):
    """The text without the lines from the one that starts with `start` up to the one that starts with `end`."""
    return re.sub(r"^%s.*?(?=^%s)" % (re.escape(start), re.escape(end)), "", text, flags=re.M | re.S)


COMMON = [(r"<the measured cost>", "4M"), (r"<the estimate>", "5M"), (r"<the unit>", "tokens")]


def record_check():
    sys.path.insert(0, str(HERE / "tools"))
    try:
        import atrio_check
    finally:
        sys.path.pop(0)
    assert hasattr(atrio_check, "FORMS"), "the setup check beside this skill has no --record mode"
    return atrio_check


def faults_of(check, text, path, form):
    assert check.record_form(text) == form
    return [f for f in check.FORMS[form][1](text, str(path)) if f[0] == "FAIL"]


def brief_fills(text, form, keep=None):
    text = fill(text, [(r"^id: <p>-<yyyymmdd>-<n>", "id: t-20261201-1"), (r"^date: <yyyy-mm-dd>", "date: 2026-12-01"),
                       (r"^form: short", "form: " + form), (r"# Brief <id>:", "# Brief t-20261201-1:"),
                       (r"^area: \[<[^\]\n]*>\]", "area: [src/x]"), (r"^<The front matter[^\0]*?Delete this note\.>\n", ""),
                       (r"<New work[^<>]*>", "New work, asked by the CEO. The budget is 5M tokens."),
                       (r'<"None", or at most[^<>]*>', "None.")]
                + ([(r"<Accepted or Sent back>", "Accepted"), (r"<the report's id>", "the report in the lane file"),
                    (r"<yyyy-mm-dd hh:mm>", "2026-12-02 10:30")] + COMMON
                   if "## Product acceptance" in text else []), keep)
    return text


def test_a_filled_brief_holds_its_form_short_and_full(tmp_path):
    check = record_check()
    path = tmp_path / "t-20261201-1.md"
    whole = template("brief.md")
    no_acceptance = whole.split("<At acceptance the CTO adds")[0]
    short = drop(no_acceptance, "<The full form adds", "**Messages.**")
    assert faults_of(check, brief_fills(short, "short"), path, "brief") == []
    assert faults_of(check, brief_fills(no_acceptance, "full"), path, "brief") == []
    assert faults_of(check, brief_fills(whole, "full"), path, "brief") == [], "a full brief with its acceptance"


def test_a_placeholder_left_in_a_filled_brief_fails_the_check(tmp_path):
    check = record_check()
    path = tmp_path / "t-20261201-1.md"
    whole = template("brief.md").split("<At acceptance the CTO adds")[0]
    assert faults_of(check, brief_fills(whole, "full"), path, "brief") == []
    for left in ("<the fact>", "<where it was read>", "<the record>", "<what it is>", "<how, and who>", "<the id>"):
        got = faults_of(check, brief_fills(whole, "full", keep=left), path, "brief")
        assert got, "a brief that still holds %s passed the check" % left


def test_no_record_template_puts_a_placeholder_inside_code():
    """The record check reads nothing inside code (its known limit, backlog item 84), so a template placeholder written
    in a code span or block would pass the check unfilled. The brief's Messages line held one until item 84."""
    for name in ("brief.md", "lanes.md", "consult.md", "review.md", "charter.md"):
        text = re.sub(r"^```.*?^```", "", template(name), flags=re.S | re.M)
        spans = [span for span in re.findall(r"`[^`\n]*`", text) if re.search(r"<[^<>\s][^<>]*>", span)]
        blocks = [b for b in re.findall(r"^```.*?^```", template(name), flags=re.S | re.M) if "<" in b]
        assert spans == [] and blocks == [], (name, spans, blocks)


def test_a_brief_missing_a_part_of_its_form_fails_the_check(tmp_path):
    check = record_check()
    full = brief_fills(template("brief.md").split("<At acceptance the CTO adds")[0], "full")
    path = tmp_path / "t-20261201-1.md"
    for part in ("Weak spots", "Definitions", "Out of scope"):
        gone = re.sub(r"^\*\*%s\.\*\*.*?(?=^\*\*|\Z)" % part, "", full, flags=re.M | re.S)
        assert faults_of(check, gone, path, "brief"), part


def test_a_brief_whose_done_items_were_all_deleted_fails_the_check(tmp_path):
    check = record_check()
    path = tmp_path / "t-20261201-1.md"
    whole = template("brief.md").split("<At acceptance the CTO adds")[0]
    short = drop(whole, "<The full form adds", "**Messages.**")
    for text, form in ((short, "short"), (whole, "full")):
        emptied, count = re.subn(r"(?<=^\*\*Definition of Done\.\*\*) <[^<>]*>\n1\. <the check>$", "", text,
                                 flags=re.M)
        assert count == 1, "the template's hint and item are not where this test removes them"
        got = faults_of(check, brief_fills(emptied, form), path, "brief")
        assert got == [("FAIL", "Definition of Done: empty")], (form, got)


def test_a_filled_lane_file_holds_its_form_short_and_full(tmp_path):
    check = record_check()
    folder = tmp_path / "t-20261201-1"
    folder.mkdir()
    path = folder / "lanes.md"
    full = fill(template("lanes.md"), [(r"# Lanes of brief <id>", "# Lanes of brief t-20261201-1")] + COMMON)
    assert faults_of(check, full, path, "lanes") == []
    short = template("lanes.md")
    short = drop(short, "<A full brief adds", "<One contract per lane")
    short = fill(short, [(r"# Lanes of brief <id>", "# Lanes of brief t-20261201-1")] + COMMON)
    assert faults_of(check, short, path, "lanes") == []
    assert faults_of(check, full.replace("**Testing.**", "**Tests.**"), path, "lanes"), "a full part gone"
    assert faults_of(check, full.replace("**Docs made untrue:**", "**Docs:**"), path, "lanes"), "a report part gone"


def test_a_placeholder_left_in_a_filled_lane_file_fails_the_check(tmp_path):
    check = record_check()
    folder = tmp_path / "t-20261201-1"
    folder.mkdir()
    path = folder / "lanes.md"
    title = [(r"# Lanes of brief <id>", "# Lanes of brief t-20261201-1")] + COMMON
    assert faults_of(check, fill(template("lanes.md"), title), path, "lanes") == []
    for left in ("<the measured cost>", "<the estimate>", "<the unit>"):
        got = faults_of(check, fill(template("lanes.md"), [r for r in title if r[0] != left], keep=left), path, "lanes")
        assert got, "a lane file that still holds %s passed the check" % left


def test_a_filled_consult_holds_its_form(tmp_path):
    check = record_check()
    path = tmp_path / "t-20261201-2.md"
    text = fill(template("consult.md"), [(r"# Consult <id>:", "# Consult t-20261201-2:"), (r"on <date>", "on 2026-12-01")])
    assert faults_of(check, text, path, "consult") == []
    assert faults_of(check, text.replace("## Who decides what", "## Who"), path, "consult"), "a part gone"


def test_a_filled_review_record_holds_its_form(tmp_path):
    check = record_check()
    path = tmp_path / "issue-t-20261201-1-x-aaaaaaaa.md"
    branch = "issue/t-20261201-1-x"
    text = fill(template("review.md"), [
        (r"^brief: <id>", "brief: t-20261201-1"), (r"^branch: issue/<slug>", "branch: " + branch),
        (r"^head: <full sha>", "head: " + HEAD), (r"^verdict: <[^<>]*>", "verdict: PASS"),
        (r"# Review: <branch> at <head8>", "# Review: %s at %s" % (branch, HEAD[:8])),
        (r"<Pass or fail, in a line[^<>]*>", "Pass. Value and placement hold."),
        (r'<Numbered\.[^<>]*>', "None"), (r"<the header's word>, at <full head>", "PASS, at " + HEAD)])
    assert faults_of(check, text, path, "review") == []
    assert faults_of(check, text.replace("## Should fix", ""), path, "review"), "a heading gone"
    assert faults_of(check, text.replace("**Verdict:** PASS", "**Verdict:** FAIL"), path, "review"), "verdicts differ"


def test_board_step_adds_the_rule_when_the_only_one_has_a_leading_space(tmp_path):
    project = make_project(tmp_path)
    (project / ".gitignore").write_bytes(("  " + SEATS + "\n").encode())  # git does not ignore that
    assert run_board(project)[0] == 0
    assert (project / ".gitignore").read_bytes() == ("  " + SEATS + "\n" + SEATS + "\n").encode()


def test_board_step_adds_the_rule_when_the_only_one_ends_in_a_tab(tmp_path):
    project = make_project(tmp_path)
    (project / ".gitignore").write_bytes((SEATS + "\t\n").encode())  # git keeps the tab in the pattern
    assert run_board(project)[0] == 0
    assert (project / ".gitignore").read_bytes() == (SEATS + "\t\n" + SEATS + "\n").encode()


# ------------------------------------------------------------------------------------------------ v2.7, lane S
# Brief atrio-20261216-2, lane S: the charter's rule, the standing envelope, the compaction lines and the role
# helpers. Each test holds a word of the standard to its twin (the charter template, the state template, or a
# number the test computes again), so a changed word fails it.

def flat(text):
    return " ".join(text.split())


def rule13(number):
    """The text of one numbered rule of section 13."""
    body = section(STANDARD, "## 13.", "## 14.")
    found = re.search(r"^%d\. (.*?)(?=^\d+\. |\Z)" % number, body, re.M | re.S)
    assert found, "section 13 has no rule %d" % number
    return flat(found.group(1))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ROOT = HERE.parent.parent
GAUGE = load(ROOT / "skills" / "compaction-roleopt" / "roleopt_gauge.py", "roleopt_gauge_for_standard_tests")
CHECK = load(ROOT / "tools" / "atrio_check.py", "atrio_check_for_standard_tests")


def section_15():
    return STANDARD[STANDARD.index("## 15. Handoffs"):]


def table_row(text, start):
    found = [line for line in text.splitlines() if line.startswith(start)]
    assert len(found) == 1, "expected exactly one table row that starts %r, found %d" % (start, len(found))
    return flat(found[0])


def numbers_in(text):
    return [int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*", text)]


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_standard_names_v2_8_and_keeps_to_its_character_set_and_words():
    assert STANDARD.splitlines()[0].startswith("# The ATRIO standard (v2.8,")
    allowed = set("\n\t§…≠→·─│└├")
    for char in STANDARD:
        assert char in allowed or 0x20 <= ord(char) <= 0x7E, "the standard holds %r" % char
    assert not re.search(r"\bsecure\b|cross-platform", STANDARD, re.I)


# -- the charter

@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_charter_rule_cites_its_template_and_holds_its_marks_cap_and_headings():
    rule8 = rule13(8)
    charter = template("charter.md")
    assert "skills/atrio/templates/charter.md" in rule8
    for mark in ("the CEO's words", "from the study, confirmed"):
        assert mark in charter and mark in rule8
    assert "Unknown" in rule8 and "Unknown: to be settled by" in charter
    assert "about 60 lines" in rule8 and "about 60 lines" in flat(charter)
    assert "<board>/CHARTER.md" in rule8
    for heading in ("Unknowns", "Changes"):
        assert heading in headings(charter)
    assert "dated line under Changes" in rule8
    assert "only on the CEO's recorded word" in rule8 and "only on the CEO's recorded word" in flat(charter)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_charter_rule_gives_it_one_writer_and_no_restating_and_no_guess_as_a_fact():
    rule8 = rule13(8)
    assert "confirmed with the CEO before it is written" in rule8
    assert "The `/atrio` window writes it once, after the CEO confirms it" in flat(rule8)
    assert "from then on the CTO is its one writer" in flat(rule8)
    assert "cites a section of it and never restates it" in rule8
    assert "a guess is never written as a fact" in rule8
    files = section(STANDARD, "## 12.", "## 13.")
    assert "(written once by `/atrio`, then one writer: the CTO)" in table_row(files, "<board>/CHARTER.md")
    assert "§13 rule 8" in table_row(files, "<board>/CHARTER.md")
    assert "templates/charter.md" not in table_row(files, "<board>/CHARTER.md")  # one home: rule 8 holds the path
    assert "where the project has one" in flat(section(STANDARD, "## 4.", "## 5."))
    assert "in its outcome and its grounding, the section of the project's charter" in flat(section(STANDARD, "## 4.", "## 5."))
    assert "where the project has one" in flat(section(STANDARD, "**The boot", "Sub-agents survive"))


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_charter_is_read_at_the_boot_cited_by_the_brief_and_has_its_handoff_row():
    boot = section(STANDARD, "**The boot", "Sub-agents survive")
    assert "where the project has one, its charter (§13 rule 8)" in flat(boot)
    brief = section(STANDARD, "1. **Brief (CTO", "   **Grounding.**")
    assert "the section of the project's charter that it serves, where the project has one (§13 rule 8)" in flat(brief)
    row = table_row(section_15(), "| The charter |")
    assert "§13 rules 3, 8" in row and "written once after the CEO confirms it" in row
    assert row.startswith("| The charter | `/atrio`:") and "later the CTO" in row


# -- the standing token envelope

@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_standing_envelope_sits_in_section_10_beside_the_alarm_it_does_not_replace():
    spend = flat(section(STANDARD, "## 10.", "## 11.")).replace("**", "")
    assert "A part at 1.5x of its estimate is a dated line in its record" in spend
    assert "the alarm goes to the CTO when the whole forecast passes the grant" in spend
    assert "A standing envelope. The CEO may set one: tokens per item and per period." in spend
    assert "Inside it the CTO grants and raises without asking" in spend
    assert "Any other raise, outside a standing envelope, goes to the CEO in one line" in spend
    assert "reports each period" in spend
    assert "It answers those raises in advance; the dated line at 1.5x and the alarm at the grant stay" in spend
    assert "The project profile names it and where its current figures live" in spend


# -- the compaction rules: the context plan (brief atrio-20261216-2, Lane Cycle-Text; consults atrio-20261218-3 and
# atrio-20261218-4, the names the CEO picked)

PLAN_NAMES = ("The boot load", "The working room", "The short-step line", "The step limit", "The hand-over line",
              "The hand-over room", "The reserve", "The compaction point", "The harness gap",
              "The auto-compact setting")


def section_8():
    return section(STANDARD, "## 8.", "## 9.")


def plan_rows():
    """The context plan's table in section 8: name to (what it is, value), in the table's order."""
    rows = {}
    for line in section(STANDARD, "**The context plan,**", "- **The effective range**").splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if line.startswith("| The "):
            rows[cells[0]] = (cells[1], cells[2])
    return rows


def plan_value(name):
    return numbers_in(plan_rows()[name][1])[0]


PERSISTENCE_PARAGRAPH = (
    "## 8. Hand-over in place Every long session fills its context, and Claude Code then compacts it: the context "
    "resets. ATRIO's rule is that a role never meets that reset unprepared. Each role works to a context plan, fixed "
    "before it starts. It begins every cycle already carrying its boot load, and what lies between that and the "
    "hand-over line is its working room. One step limit before the hand-over line it crosses the short-step line, and "
    "from there it starts nothing longer than the step limit, so no piece of work is caught half-done. At the "
    "hand-over line it stops work and writes what it knows into its state file. The hand-over room pays for that "
    "writing, and the reserve above it is never planned for. Only then comes the compaction point, where Claude Code "
    "compacts the window, a harness gap under the auto-compact setting. The same window boots again as the same role "
    "and reads its file. The context resets; the role's knowledge persists.")


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_section_8_names_no_percent_and_opens_with_the_persistence_principle():
    text = section_8()
    assert "%" not in text, "a line of the context plan is a named amount of tokens, never a percent"
    principle = flat(section(STANDARD, "## 8.", "Every role window is launched"))
    assert principle.startswith("## 8. Hand-over in place Every long session fills its context, and Claude Code "
                                "then compacts it: the context resets.")
    assert principle.endswith("The context resets; the role's knowledge persists.")
    assert principle == PERSISTENCE_PARAGRAPH, "the paragraph is consult atrio-20261218-4, part 4, word for word"
    for name in PLAN_NAMES + ("The context plan",):  # the effective range belongs to the plan's sizing, not here
        assert name[len("The "):] in principle, name
    assert "warning line" not in flat(text) and "safety buffer" not in flat(text)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_context_plan_holds_the_names_the_ceo_picked_bottom_up_with_a_kind_for_each_value():
    rows = plan_rows()
    assert tuple(rows) == PLAN_NAMES
    kinds = {name: value.split(": ", 1)[1] for name, (_, value) in rows.items() if ": " in value}
    assert kinds == {"The boot load": "a load", "The step limit": "a limit", "The hand-over room": "an allowance",
                     "The reserve": "chosen", "The harness gap": "the harness's, measured"}
    assert rows["The hand-over line"][1] == "the end of the effective range"
    assert "a hand-over that uses it is a finding" in rows["The reserve"][0]
    assert "from the start of the old-to-new to `handed-off`" in rows["The hand-over room"][0]
    assert "the sum of everything below it" in rows["The auto-compact setting"][0]
    text = flat(section_8())
    assert "It runs from zero to the hand-over line" in text
    assert ("The auto-compact setting is the effective range plus the hand-over room, the reserve and the harness "
            "gap") in text
    assert "The gauge warns when a role crosses the short-step line" in text


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_each_value_follows_its_kind_from_the_measures_the_standard_cites():
    text = flat(section_8())
    assert "A load is 1.3 times its measured average" in text
    assert "An allowance is 1.3 times its measured average, and never below the largest measured" in text
    assert "A limit is a percentile" in text and "consult `atrio-20261218-3`" in text
    boot_avg = float(re.search(r"boot load from \d+ boots after a compaction, average ([\d.]+)k", text).group(1))
    assert plan_value("The boot load") == math.ceil(1.3 * boot_avg) * 1000
    avg, largest = re.search(r"hand-over room from \d+ hand-overs, average ([\d.]+)k, largest ([\d.]+)k", text).groups()
    room = plan_value("The hand-over room")
    assert room >= 1.3 * float(avg) * 1000 and room >= float(largest) * 1000
    p99, later = re.search(r"99th percentile of the three roles' steps, rounded up to the next 5k: ([\d.]+)k over "
                           r"[\d,]+ steps .*?; [\d,]+ steps to [\d-]+ give ([\d.]+)k, under it", text).groups()
    assert plan_value("The step limit") == math.ceil(float(p99) / 5) * 5000 >= float(later) * 1000
    assert "One set of values serves every project and every model" in text and "sets its own" not in text


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_lines_are_placed_down_from_the_setting_and_the_floor_is_a_sum_of_the_stated_values():
    text = flat(section_8())
    assert ("the compaction point is the setting less the harness gap; the hand-over line is the compaction point "
            "less the reserve and the hand-over room; the short-step line is the hand-over line less the step "
            "limit") in text
    floor = re.search(r"the effective range is at least the boot load plus two step limits, ([\d,]+) tokens, and "
                      r"the auto-compact setting at least ([\d,]+) tokens", text)
    assert floor, "the floor names its two amounts"
    least_range, least_setting = (int(n.replace(",", "")) for n in floor.groups())
    assert least_range == plan_value("The boot load") + 2 * plan_value("The step limit")
    assert least_setting == least_range + sum(plan_value(n) for n in ("The hand-over room", "The reserve",
                                                                       "The harness gap"))


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_past_the_short_step_line_and_after_handed_off_a_role_starts_no_step_longer_than_the_step_limit():
    step = flat(section(STANDARD, "**The step rule.**", "**Each party"))
    assert "Past the short-step line, a role starts no step longer than the step limit" in step
    assert "split, with a record between the parts" in step
    assert "spawning a lane is a step" in step
    assert ("After `handed-off`, the role works on from its state file in steps no longer than the step limit, "
            "keeps the file current, and does not wait for the compaction") in step  # atrio-20261216-2/cto/58


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_cycle_has_its_six_states_and_the_two_commands_are_its_only_doors():
    cycle = section(STANDARD, "**The cycle, held by code.**", "**The gates.**")
    rows = re.findall(r"^\| ([a-z, ]+) \| ([a-z ]+) \|", cycle, re.M)
    assert [to for _, to in rows] == ["warned", "at the line", "handed off", "compacting", "booting", "working"]
    pairs = {(a.strip(), to) for froms, to in rows for a in froms.split(",") if a.strip() != "any"}
    assert pairs == set(GAUGE.ALLOWED), "the table is the gauge's own"
    assert {s for pair in pairs for s in pair} == set(GAUGE.CYCLE)
    row = table_row(cycle, "| warned, at the line | handed off |")
    assert "`handed-off`" in row and "the one door (gate 3)" in row
    row = table_row(cycle, "| booting | working |")
    assert "`booted`" in row and "which ends every boot (gate 6)" in row
    assert "a resume goes to booting from any state" in flat(cycle)
    assert "it stops drift, not an attack" in flat(cycle).lower()


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_gates_are_six_each_at_a_tool_and_each_fails_open():
    gates = section(STANDARD, "**The gates.**", "**The session-start text.**")
    names = re.findall(r"^\d\. \*\*(.+?)\*\*", gates, re.M)
    assert names == ["The turn's end", "The compaction", "The hand-over", "The spawn", "The big read", "The boot"]
    text = flat(gates)
    assert "never by reading a shell command" in text
    assert "Every gate fails open" in text and "never that it is true" in text
    assert "missing, written before the warning, without the template's headings, far over its cap, or not committed" in text
    start = flat(section(STANDARD, "**The session-start text.**", "**The step rule.**"))
    assert "within the harness's cap on a hook's output" in start and "dropped first" in start
    assert "\"Next for the CEO\"" in start and "naming the line to read on from" in start


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_hand_over_ends_with_handed_off_and_the_boot_with_booted():
    oldtonew = flat(section(STANDARD, "`/<p>-<role>-oldtonew`", "**Between hand-overs,**"))
    assert oldtonew.endswith("4. Run the gauge's `handed-off` command. On a refusal, fix what it names and run it again.")
    boot = section(STANDARD, "**The boot", "Sub-agents survive")
    steps = re.findall(r"^\d\. ", boot, re.M)
    assert len(steps) == 4 and flat(boot).endswith("4. Run the gauge's `booted` command. It ends the boot. On a refusal, "
                                                   "fix what it names and run it again.")
    assert "Read the installation profile, the state file" in flat(boot)
    assert "on from the line the session-start text names" in flat(boot)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_each_party_keeps_its_own_clock_and_the_checkin_names_the_last_message_handled():
    clock = flat(section(STANDARD, "**Each party on its own clock.**", "**The TL's drain.**"))
    assert "nothing that matters lives only in a message or a memory" in clock
    assert "never waits on another's compaction" in clock
    boot = flat(section(STANDARD, "**The boot", "Sub-agents survive"))
    assert "naming the last message id handled from that role" in boot
    assert "resends each pointer sent after that id and not yet acknowledged" in boot
    assert "a pointer seen twice is handled once" in boot


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_drain_has_its_five_steps_with_the_three_refinements():
    drain = section(STANDARD, "**The TL's drain.**", "`/<p>-<role>-oldtonew`")
    steps = re.findall(r"^\d\. (.*?)(?=^\d\. |^\n|^After its hand-over)", drain, re.M | re.S)
    assert len(steps) == 5
    start, record, send, bound, never_stop = [flat(s) for s in steps]
    assert "starts no new sub-agent" in start
    assert "by its id" in send and "end your turn" in send and "put your report in your last commit message" in send
    minutes = int(re.search(r"(\d+) minutes after the warning", bound).group(1))
    assert minutes < 55, "the bound stays under the 55 minutes at which the shortest idle compaction came"
    assert "default" not in bound and "55 minutes" in bound and "hand-over line" in bound
    assert "with no wake-up it may idle-compact before the bound" in bound and "step 2's state file is then the record" in bound
    assert "To a worker: finish your current phase, push" in send
    assert "To a reviewer or a helper: return your answer now, or end your turn" in send
    assert "a review cut short is run again fresh" in send
    assert "never stops a sub-agent from its own side" in never_stop
    assert "id, branch and phase" in record and "state file" in record  # recorded before the wait
    assert "each answer is also recorded in the TL's state file (§7)" in send
    assert "Nothing waits on a sub-agent past the bound" in flat(drain)
    retire = flat(section(STANDARD, "**To a new window**", "## 9."))
    assert "verify each worker's work is pushed" in retire
    assert "answer counts only if it arrived" in flat(drain)
    after = flat(drain.split("After its hand-over", 1)[1])
    assert ", it resumes each ended sub-agent by its id" in after and "fresh one from the branch" in after
    assert "After the boot" not in flat(drain) and "back after the compaction" not in flat(section_8())
    assert ("Tell the other two roles, in one line: \"<role> handed over in place; working on\"") in flat(
        section(STANDARD, "`/<p>-<role>-oldtonew`", "**Between hand-overs"))  # consult atrio-20261218-1, (d)

def test_the_standards_unchanged_numbers_are_the_gauges_and_the_charters_cap_is_the_checks():
    if WORDS_210:  # test_words_210.py holds the gauge's numbers; the charter's cap stands in its template only
        cap_said = flat(template("charter.md"))
    else:
        assert plan_value("The step limit") == GAUGE.S_TOKENS
        assert plan_value("The harness gap") == GAUGE.GAP_DEFAULT
        drain = flat(section(STANDARD, "**The TL's drain.**", "`/<p>-<role>-oldtonew`"))
        assert int(re.search(r"(\d+) minutes after the warning", drain).group(1)) == GAUGE.DRAIN_MINUTES
        cap_said = rule13(8)
    cap = int(re.search(r"about (\d+) lines", cap_said).group(1))
    assert cap == CHECK.CHARTER_CAP


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_context_plans_values_are_the_gauges():
    assert plan_value("The hand-over room") == GAUGE.M_TOKENS
    assert plan_value("The boot load") == GAUGE.BOOT_TOKENS
    assert plan_value("The reserve") == GAUGE.RESERVE_TOKENS


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_drain_names_what_the_state_template_asks_for_each_running_sub_agent():
    state = flat(template("state.md"))
    assert "its id, its branch and its phase" in state
    assert "id, branch and phase" in flat(section(STANDARD, "**The TL's drain.**", "`/<p>-<role>-oldtonew`"))


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_a_sub_agents_work_counts_only_from_what_it_pushed_and_a_compacted_verdict_does_not_count():
    worker = flat(section(STANDARD, "**Commits and the report:**", "### The reviewer"))
    assert "A sub-agent's work counts only from what it hands over" in worker
    assert "A reviewer or a helper pushes nothing: its final answer is its work" in worker
    assert "its last\ncommit message carries its report".replace("\n", " ") in worker
    assert "says so first in its report" in worker
    assert "(a reviewer's counts only as the transcript check in §5 allows)" in worker
    assert "A report that reaches a TL that is compacting is a pointer, never the record (§7)" in worker
    reviewer = flat(section(STANDARD, "The TL records the verdict", "## 6."))
    assert "A compacted reviewer's verdict does not count" in reviewer
    assert "reads the reviewer's transcript for a compaction entry" in reviewer
    assert "a fresh reviewer reads a smaller scope" in reviewer


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_drain_has_its_handoff_row_citing_section_8_and_5():
    row = table_row(section_15(), "| A drain |")
    assert "by its id" in row and "last commit message" in row and row.endswith("§8; §5 |")
    assert "a worker's pushed branch" in row and "a reviewer's or helper's final answer" in row


# -- the role helpers

@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_helper_has_its_row_its_tier_and_its_limits_in_section_1():
    org = section(STANDARD, "## 1.", "## 2.")
    row = table_row(org, "| Helper |")
    assert "`<p>-<role>-helper`" in row and "economical (Sonnet)" in row and row.endswith("| its role only |")
    text = flat(org)
    assert "neither a worker nor a reviewer" in text
    assert "its final answer is its only output" in text
    assert "never a verdict, a review or evidence for acceptance (§5, §6)" in text
    assert "Each role starts its own helper, never another role's; its spawn list is in §2 (I1, I2)" in text
    assert "writes nothing" in text and "inferred until the role checks" in text


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_invariant_i9_is_held_by_the_definition_and_the_guard_and_i1_i2_name_the_spawn_lists():
    table = section(STANDARD, "| # | Invariant", "**What no guard covers.**")
    assert re.findall(r"^\| (I\d) \|", table, re.M) == ["I%d" % n for n in range(1, 10)]
    i9 = table_row(table, "| I9 |")
    assert "| A helper talks only to the role it serves |" in i9
    assert "the definition's tools" in i9 and "and the guard" in i9
    assert "every sub-agent to messaging only its parent" in i9 and "the connectors its entry lists" in i9
    assert "enforced for every tool but the shell" in i9 and "drift guard" in i9
    for name in ("| I1 |", "| I2 |"):
        assert "spawn list in `.claude/atrio.json`" in table_row(table, name) and "read-only" in table_row(table, name)
        assert "fail closed" not in table_row(table, name)  # the guard's own table says what a missing entry gets
        assert "its own helper and read-only agents" in table_row(table, name)
        assert "enforced for the file tools; for the Agent tool where the config holds the spawn list" in table_row(table, name)
    assert "worker, reviewer, its own helper and read-only agents" in table_row(table, "| I2 |")
    assert "No timer exists for delivery" in section(STANDARD, "## 7.", "## 8.")
    assert "§3's \"within the hour\" is a deadline, not a wait" in flat(section(STANDARD, "## 7.", "## 8."))
    assert "drain bound (§8)" in flat(section(STANDARD, "## 7.", "## 8."))


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_section_12_lists_the_three_helper_definitions_on_the_economical_tier():
    files = section(STANDARD, "## 12.", "## 13.")
    row = table_row(files, ".claude/agents/<p>-{cto,architect,tl}-helper.md")
    assert "(model: sonnet, effort: medium)" in row and "leave out every tool that reaches anyone" in row
    assert "a spawn list per role" in flat(files) and "each helper's tool list" in flat(files)


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_ctos_and_architects_talks_to_cells_and_the_vocabulary_name_the_helper():
    org = section(STANDARD, "## 1.", "## 2.")
    assert "the Architect, its helper |" in table_row(org, "| CTO |")
    assert "the TL, its helper;" in table_row(org, "| Architect |")
    assert "CEO, CTO, Architect, TL, worker, reviewer, helper." in STANDARD


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_opening_gives_each_role_its_own_helper_and_not_the_team_lead():
    opening = flat(STANDARD.split("\n## ", 1)[0])
    assert "the Team lead's sub-agents (worker, reviewer) and each role's own helper" in opening
    assert "(worker, reviewer, helper)" not in opening


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_invariant_i4_states_what_the_guard_enforces_for_a_reviewer():
    row = next(line for line in STANDARD.split("\n") if line.startswith("| I4 |"))
    assert ("file tools: writes only outside the repository; commands: no write to a governing or CEO-gated path, "
            "no commit or push") in row


@pytest.mark.skipif(WORDS_210, reason=BEFORE_210)
def test_the_gate_sentences_say_what_the_merged_gauge_does_and_no_more():
    gates = flat(section(STANDARD, "**The gates.**", "Every gate fails open"))
    assert ("Gates 1, 2, 4 and 5 act on the state file, and only where the role has a `state_file` key; during a "
            "boot, gates 1 and 4 hold with `boot_gate` alone (gate 6).") in gates
    assert ("The gate notes a sent message, a spawn, a tool write of a project file, or a commit of the role's own "
            "made in a shell; a shell write that is not committed, and a push, are not seen.") in gates
    assert ("It blocks at most once for each record, and never while the turn already goes on after a block: a second "
            "stop for the same record is let through and logged as a miss.") in gates
    assert "an automatic compaction past the short-step line waits for `handed-off`" in gates
    assert "the check-in is asked for once" in gates
    assert f"held at most {GAUGE.GATE2_HOLDS} times in a cycle" in gates
    assert ("held at most 10 times in a cycle; after that the rest of the cycle is let through, each try logged as a "
            "miss") in gates
    assert ("between the short-step line and the hand-over line, a read larger than the room left before the "
            "hand-over line is refused, except of the state file") in gates
    assert "bounded time" not in gates and "the turn does not end" not in gates


def test_a_new_project_gets_this_repositorys_lines_as_its_starting_point_and_the_tl_sizes_its_lanes():
    if not WORDS_210:  # from 2.10 on docs/gauge.md states the numbers, and test_words_210.py holds them
        plan = flat(section(STANDARD, "- **The effective range**", "- **The gauge places"))
        assert ("starts from this standard's reference repository's measurements, made on a model with a 1,000,000-token "
                "window: the auto-compact setting 400,000, which puts the hand-over line, the end of the effective range, "
                "at 330,000, the short-step line at 280,000 and the compaction point near 366,000") in plan
        assert "A model with a smaller window derives its own, by the named lines." in plan
        assert "The project changes them after its own retro." in plan
        assert ("A project whose model window lies close above its auto-compact setting does not switch the compaction "
                "gate (gate 2) on as it is: gate 2 is bounded by ten tries, not by tokens, and ten holds grew the context "
                "by about 44,000 tokens, to past the setting.") in plan  # ruling /cto/69
        gap, reserve, room, step = (plan_value(n) for n in ("The harness gap", "The reserve", "The hand-over room",
                                                            "The step limit"))
        assert 400000 - gap - reserve - room == 330000 and 330000 - step == 280000 and 400000 - gap == 366000
        assert ("The TL sizes each lane so that its sub-agent ends under the roles' hand-over line, for a sub-agent has no "
                "hand-over line.") in flat(section(STANDARD, "**Each party on its own clock.**", "**The TL's drain.**"))
    assert GAUGE.GATE2_HOLDS == 10
    assert GAUGE.place_lines(400000) == (280000, 330000, 366000)
    skill = flat((ROOT / "skills" / "compaction-roleopt" / "SKILL.md").read_text(encoding="utf-8"))
    assert "400,000" in skill and "330,000" in skill  # the roleopt skill's starting numbers
    assert "During a boot, gates 1 and 4 hold with `boot_gate` alone (gate 6)." in skill
    assert "**Each entry** has `\"shell\": \"bash\"` and `\"timeout\": 15`. **Each but `PreCompact`** has this" in skill
    assert "and each role has `state_file` and `boot_gate`;" in skill
