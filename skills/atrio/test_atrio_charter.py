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


# ------------------------------------------------------------ SKILL.md and the intake (brief atrio-20261216-2, lane K)

def skill():
    return (HERE / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text):
    return " ".join(text.split())


def skill_bullet(label):
    """The text of the bullet in SKILL.md that opens with the bold `label`, to the next bullet or blank line."""
    match = re.search(r"^\s*- \*\*%s[^*]*\*\*:?(.*?)(?=^\s*- \*\*|\n\n|\Z)" % re.escape(label), skill(), re.M | re.S)
    assert match, "SKILL.md has no bullet %r" % label
    return flat(match.group(1))


def budgets():
    """The budget table of SKILL.md: case -> the number in its row."""
    rows = re.findall(r"^[ \t]*\| ([A-Za-z ]+?) \| \+?(\d+) \|\s*$", skill(), re.M)
    return {case: int(n) for case, n in rows}


def test_skills_order_is_the_intakes_six_questions_by_the_names_the_intake_gives():
    found, _ = intake_questions()
    names = [name for _n, name in found]
    ordered = [part.strip().rstrip(".") for part in skill_bullet("Order").split(";")]
    assert ordered == names


def test_skills_budgets_are_the_ceos_five_numbers():
    assert budgets() == {"Empty": 15, "Early": 8, "Mature": 6, "Mode A": 6, "Team": 2}


def test_the_intakes_example_of_questions_remaining_is_a_budget_of_skill_md():
    example = re.search(r"question \d+ of at most (\d+)", template("intake.md"))
    assert example and int(example.group(1)) in budgets().values()


def test_each_case_the_intake_adds_questions_for_has_its_row_in_the_budget_table():
    part = template("intake.md").split("## Added by the case\n", 1)[1].split("\n## ", 1)[0]
    added = {"A team repository": "Team", "The empty folder": "Empty"}
    assert set(headings(part, "### ")) == set(added)
    assert set(added.values()) <= set(budgets())


def test_skills_marks_of_the_studys_guess_are_the_intakes_three_in_its_order():
    marks = ["stated", "inferred", "absent"]
    intake = template("intake.md").split("## The study's guess\n", 1)[1].split("\n## ", 1)[0]
    assert re.findall(r"^- (stated|inferred|absent):", intake, re.M) == marks
    assert re.search(r"`stated`, `inferred` or `absent`", skill())


def test_skills_rhythm_is_the_intakes_rhythm():
    for words in ("ask one question and wait", "up to three together", "never all at once"):
        assert words in flat(skill_bullet("Rhythm")).lower()
    assert "ask one question and wait" in flat(template("intake.md")).lower()
    assert "ask up to three together" in flat(template("intake.md")).lower()


def test_skills_stop_rule_names_the_three_ends_and_the_intakes_skip_words_make_an_unknown():
    stop = flat(skill_bullet("Stop rule")).lower()
    for words in ("explicit unknown", "budget is spent", '"enough"'):
        assert words in stop
    assert '"skip"' in template("intake.md").lower() and "unknown" in template("intake.md").lower()


def test_skill_md_cites_the_two_templates_and_does_not_restate_an_ask_line():
    text = skill()
    assert "templates/intake.md" in text and "templates/charter.md" in text
    asks = re.findall(r"^- Ask: (.+)$", template("intake.md"), re.M)
    assert len(asks) >= 8
    for ask in asks:
        assert ask not in text
    for field in ck.CHARTER_FIELDS:  # the nine fields live in the template; SKILL.md holds no list of them
        assert "## %s" % field not in text


def test_the_rule_of_what_is_asked_agrees_in_skill_md_and_the_intake():
    asked, intake = skill_bullet("What is asked"), flat(template("intake.md"))
    assert "`stated` is not asked" in asked and "A field the study marks stated is not asked" in intake
    assert "`inferred` field is asked with the guess as the recommended answer" in asked
    assert "inferred: it follows from what is there. Ask it, with the guess as the recommended answer" in intake
    assert "`absent` one is asked" in asked and "absent: nothing says it. Ask it" in intake


def test_the_spawn_lists_are_keyed_by_seat_kind():
    text = flat(skill())
    assert "keyed by seat kind (`cto`, `architect`, `tl`), never by the role skills' names" in text


def num(text):
    return int(text.replace(",", ""))


def sizing():
    """The rule's numbers, the set value and the two measured groups, all parsed from SKILL.md's text."""
    text = flat(skill())
    rule = re.search(r"(\d+) % of the model's context window plus the ([\d,]+) gap, which is ([\d,]+) for a "
                     r"([\d,]+)-token window", text)
    percent, gap, value, window = int(rule.group(1)), num(rule.group(2)), num(rule.group(3)), num(rule.group(4))
    groups = {}
    for role, peak, first, stated_gap, total, stated_value in re.findall(
            r"(reviewers|workers), [\d,]+ transcripts, largest peak ([\d,]+), so ([\d,]+) \+ ([\d,]+) = "
            r"([\d,]+), under \*\*([\d,]+)\*\*", text):
        groups[role] = tuple(num(n) for n in (peak, first, stated_gap, total, stated_value))
    return text, (percent, gap, value, window), groups


def test_every_sub_agent_kind_gets_the_roles_rule_and_each_measured_peak_plus_the_gap_is_under_it():
    text, (percent, gap, value, window), groups = sizing()
    assert gap == gauge().GAP_DEFAULT
    assert value == window * percent // 100 + gap  # the roles' rule, skills/compaction-roleopt/SKILL.md
    assert "65 % of the seat's `context_window` plus 34,000 tokens" in flat(
        (HERE.parent / "compaction-roleopt" / "SKILL.md").read_text(encoding="utf-8"))
    assert (percent, window, value) == (65, 1000000, 684000)
    assert ("The worker, reviewer and helper definitions** name `model:` and set `autoCompactWindow` by the same rule "
            "as the roles' (`skills/compaction-roleopt/SKILL.md`, \"The skills\")") in text
    assert "one gap below the setting" in text
    assert ("A helper takes the same rule for its own model's window. 684,000 is the value for the 1,000,000-token "
            "models the agents run on here; for a smaller window the rule gives less "
            f"({200000 * percent // 100 + gap:,} for 200,000), and the harness caps any value at the model's "
            "window.") in text
    assert ("when one shows, a fresh reviewer reads a smaller scope (STANDARD §5), the TL tells the CTO, and nothing "
            "raises the value") in text
    assert "raises the value when one shows" not in text and "of round " not in text
    assert "A helper is given the same value" not in text
    assert set(groups) == {"reviewers", "workers"}
    for peak, first, stated_gap, total, stated_value in groups.values():
        assert first == peak  # the first term of the sum is the stated peak
        assert stated_gap == gap
        assert total == peak + gap
        assert stated_value == value
        assert total < value
    assert "650,000" not in text
    assert "a ceiling and not a cost" in text and "compacts near 65 %" in text
    assert "rounded up" not in text and "a margin of 15 %" not in text


def test_the_text_says_how_workers_are_selected():
    text, _, _ = sizing()
    assert "`agentType` in the `agent-<id>.meta.json` beside its `agent-<id>.jsonl`" in text
    assert "and any names they had before a rename)" in text and "`atrio-worker`" in text
    assert "the agent type is not recorded" not in text


def test_the_cap_clause_is_the_harness_cap_at_the_window_not_the_window_less_the_gap():
    text = flat(skill())
    assert "the harness caps any value at the model's window." in text
    assert "minus the gap" not in text and "less the gap" not in text


def test_the_adopt_text_gives_the_cto_the_charter_in_its_write_allowlist():
    text = flat(skill())
    assert "the write allowlists per role (the CTO's holds `<board>/CHARTER.md`" in text
    assert "the CTO is the charter's one writer after `/atrio` writes it once, STANDARD §13 rule 8" in text


def gauge():
    spec = importlib.util.spec_from_file_location(
        "roleopt_gauge_tie", HERE.parent / "compaction-roleopt" / "roleopt_gauge.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_drain_bound_in_skill_md_is_the_gauges():
    assert f"its bound of {gauge().DRAIN_MINUTES} minutes (STANDARD" in flat(skill())


def test_the_helper_templates_hold_the_core_and_the_three_fitted_parts_and_skill_md_cites_them():
    assert headings(template("helper.md")) == ["The core", "Fitted to the CTO", "Fitted to the Architect", "Fitted to the TL"]
    assert "never send a message" in flat(template("helper.md"))
    text = skill()
    assert "templates/helper.md" in text and "templates/helper-note.md" in text
    assert "<p>-<role>-helper" in template("helper-note.md")
