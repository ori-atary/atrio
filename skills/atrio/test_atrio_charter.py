"""Ties between the charter template, the intake's order and the `charter` form of the record check (brief
atrio-20261216-2, lane T; consult atrio-20261216-1, parts 2 and 5).

The template holds the charter's nine fields, the intake holds the questions that fill them, and `atrio_check.py
--record` holds the form. Each of the three is checked against the other two here, so a change to one that leaves the
others behind fails a test. The check is read from the copy that travels with this skill (`tools/`).
"""
import importlib.util
import re
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"


def _load_check():
    spec = importlib.util.spec_from_file_location("atrio_check_of_the_skill", str(HERE / "tools" / "atrio_check.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ck = _load_check()


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def headings(text, prefix="## "):
    return [line[len(prefix):].strip() for line in text.splitlines() if line.startswith(prefix)]


def filled(text=None):
    """The charter template with every placeholder replaced by a plain word, the date and the path by real ones."""
    text = text or template("charter.md")
    text = text.replace("<the date, yyyy-mm-dd>", "2026-12-17").replace(
        "<the path of the /atrio record>", "board/records/start.md")
    return re.sub(r"<[^<>]+>", "text", text)


def faults_of(text):
    return ck.check_charter(text, "CHARTER.md")


def failures(text):
    return [m for level, m in faults_of(text) if level == "FAIL"]


# ------------------------------------------------------------------------------- the template and the form

def test_the_template_has_the_nine_fields_the_form_names():
    text = template("charter.md")
    assert text.startswith("# Charter:")
    assert headings(text) == list(ck.CHARTER_FIELDS) and len(ck.CHARTER_FIELDS) + 1 == 9


def test_the_form_is_picked_from_the_templates_title_and_the_template_alone_fails_as_unfilled():
    text = template("charter.md")
    assert ck.record_form(text) == "charter"
    assert any("angle brackets" in m for m in failures(text))


def test_the_filled_template_holds_the_form():
    assert failures(filled()) == [] and faults_of(filled()) == []


def test_the_template_sits_inside_the_cap_and_carries_no_header_key():
    text = template("charter.md")
    assert len(text.splitlines()) <= ck.CHARTER_CAP
    assert not text.startswith("---")  # a header with id:, kind: or verdict: would hand the page to another form


def test_the_template_cites_the_profile_and_restates_no_level():
    text = template("charter.md")
    assert ".claude/atrio/PROFILE.md" in text
    for meaning in ("nothing else starts", "kept, not planned", "no P0 or P1 can move"):
        assert meaning not in text


@pytest.mark.parametrize("field", ck.CHARTER_FIELDS)
def test_a_missing_field_fails(field):
    text = filled()
    cut = re.sub(r"^## %s\n.*?(?=^## |\Z)" % re.escape(field), "", text, flags=re.M | re.S)
    assert cut != text
    assert any(m.startswith("%s: absent" % field) for m in failures(cut))


def test_an_empty_field_fails():
    text = re.sub(r"(## Off-limits\n)\n- .*\n", r"\1\n", filled())
    assert any(m.startswith("Off-limits: empty") for m in failures(text))


def test_a_line_with_no_source_mark_fails_and_each_mark_is_accepted():
    text = filled().replace("- text (the CEO's words)\n\n## For whom", "- text\n\n## For whom")
    assert any("What it is: a line without its source mark" in m for m in failures(text))
    for mark in ("(from the study, confirmed)", "(the CEO's words)"):
        assert failures(filled().replace("- text (the CEO's words)\n\n## For whom", "- text %s\n\n## For whom" % mark)) == []
    unknown = filled().replace("- text (the CEO's words)\n\n## For whom", "- Unknown: to be settled by the CTO, by M1 (3)\n\n## For whom")
    assert failures(unknown) == []


def test_a_placeholder_fails():
    text = filled().replace("- text (the CEO's words)\n\n## For whom", "- <one line, left as the template has it> (the CEO's words)\n\n## For whom")
    assert any("angle brackets" in m for m in failures(text))
    assert any("angle brackets" in m for m in failures(filled().replace("# Charter: text", "# Charter: <name>")))


def test_an_unknown_without_role_milestone_and_id_fails():
    bad = filled().replace("Unknown: to be settled by text, by text (text)", "Unknown: later")
    assert any(m.startswith("Unknowns:") for m in failures(bad))


def test_a_change_line_needs_a_date_and_its_decision_file():
    good = filled().replace("- None yet.", "- 2026-12-18: the first milestone moved (board/decisions/2026-12-18-move.md)")
    assert failures(good) == []
    assert any(m.startswith("Changes:") for m in failures(filled().replace("- None yet.", "- the milestone moved")))


def test_the_line_under_the_title_needs_its_date_its_record_and_the_one_writer_rule():
    assert any("the line under the title" in m for m in failures(filled().replace("2026-12-17", "soon")))
    assert any("recorded word" in m for m in failures(filled().replace("recorded word", "word")))


def test_an_over_cap_page_warns_and_does_not_fail():
    padded = filled().replace("- text (the CEO's words)\n\n## For whom",
                              "- text (the CEO's words)\n" * 40 + "\n## For whom")
    found = faults_of(padded)
    assert [m for level, m in found if level == "FAIL"] == []
    assert any(level == "WARN" and "over the cap of about 60" in m for level, m in found)


@pytest.mark.parametrize("key", ["id: t-1", "kind: decision\ndate: 2026-12-17", "verdict: PASS"])
def test_a_charter_title_with_an_old_forms_header_key_keeps_the_old_form(key):
    assert ck.record_form("---\n%s\n---\n%s" % (key, filled())) != "charter"


# ---------------------------------------------------------------------------- the intake and the template

def intake_questions():
    text = template("intake.md")
    block = text.split("## The questions\n", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^### (\d+)\. (.+)$", block, re.M), block


def test_the_intake_asks_the_six_questions_in_the_designs_order():
    found, _ = intake_questions()
    assert [n for n, _name in found] == ["1", "2", "3", "4", "5", "6"]
    assert [name for _n, name in found] == [
        "Purpose and users", 'What "working" means', "What is off-limits", "What comes first",
        "The meaning of P0 to P3", "Who decides merge, push and release"]


def test_every_question_has_its_words_a_recommended_answer_and_what_it_fills():
    text = template("intake.md")
    parts = re.split(r"^### ", text.split("## The questions\n", 1)[1], flags=re.M)[1:]
    assert len(parts) >= 6
    for part in parts:
        for label in ("- Ask: ", "- Recommended answer: ", "- Fills: "):
            assert label in part, "%r lacks %r" % (part.splitlines()[0], label)


def test_what_a_question_fills_is_a_charter_field_or_a_cited_profile_part():
    text = template("intake.md")
    named = set()
    for fills in re.findall(r"^- Fills: (.*?)(?:\n- |\n\n|\Z)", text, re.M | re.S):
        for item in re.split(r";\s*", " ".join(fills.split()).rstrip(".")):
            if item in ck.CHARTER_FIELDS:
                named.add(item)
            else:
                assert item.startswith(("the profile's", "the CEO's line", "an Unknown for")), item
    assert named == set(ck.CHARTER_FIELDS) - {"Changes", "Unknowns"}, "every field but Changes and Unknowns has a question"


def test_the_intake_holds_the_questions_and_not_the_budgets_or_the_stop_rule():
    text = template("intake.md")
    assert "SKILL.md" in text
    assert not re.search(r"(?im)^#+ .*budget", text)
    assert "never show every question at once" in text.lower()
    assert "Unknown: to be settled by" in text


def test_the_intakes_unknown_line_is_one_the_form_accepts():
    line = "Unknown: to be settled by the role named, by the milestone named (the backlog id)"
    assert line in " ".join(template("intake.md").split())
    assert ck._CHARTER_UNKNOWN_FULL.match(line)


def test_the_record_path_is_read_from_the_line_under_the_title_and_not_from_the_preamble():
    text = filled()
    assert ".claude/atrio/PROFILE.md" in text  # the preamble holds a path that must not stand in for the record's
    assert failures(text) == []
    bare = text.replace(" in the record board/records/start.md", "")
    assert bare != text
    assert any("the line under the title" in m for m in failures(bare))


def test_a_change_line_with_an_impossible_date_fails():
    bad = filled().replace("- None yet.", "- 2026-13-45: moved (board/decisions/x.md)")
    assert any(m.startswith("Changes:") for m in failures(bad))


def test_a_bare_unknown_under_a_content_field_fails():
    bad = filled().replace("- text (the CEO's words)\n\n## For whom", "- Unknown\n\n## For whom")
    assert any(m.startswith("What it is: a line without its source mark") and "an Unknown line" in m
               for m in failures(bad))


def test_the_intakes_case_part_holds_the_team_and_empty_folder_questions():
    text = template("intake.md")
    part = text.split("## Added by the case\n", 1)[1].split("\n## ", 1)[0]
    assert "### A team repository" in part and "### The empty folder" in part
    flat = " ".join(part.split())
    assert "Which stack do you wish for" in flat
    assert "constraint" in flat and "never as a decision" in flat
