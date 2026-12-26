"""The tie between the manual's numbers and the places they come from (brief atrio-20261216-2, scope /cto/74 item 2).

docs/manual.md and docs/facts.md state numbers that the code and the standard own: the auto-compact floor and
reference setting, the three lines, the step limit, the version floors, the intake's question budgets and the launch
line. Each expected value here is read from its source (the gauge's constants and `place_lines`, `install.py`'s
floors, STANDARD section 8, the intake's table in `skills/atrio/SKILL.md`, the example profile), never copied. A
source that moves while a document still states the old value fails the test of that value. From version 2.10 of the
standard on, its numbers stand in docs/gauge.md, and the tests read them there (ticket T-25; skills/atrio/standard_version.py).

It sits beside the gauge, which owns most of the values.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

if not (ROOT / "install.py").exists():
    pytest.skip("install.py is not beside the skills: only a checkout of the repository has the manual and its tie",
                allow_module_level=True)

sys.path.insert(0, str(ROOT))
import install  # noqa: E402  (the Python and Claude Code floors)

sys.path.insert(0, str(ROOT / "skills" / "atrio"))
from standard_version import BEFORE_210, WORDS_210  # noqa: E402


def _load_gauge():
    spec = importlib.util.spec_from_file_location("roleopt_gauge_for_manual_numbers", HERE / "roleopt_gauge.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gauge = _load_gauge()


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")


def flat(text: str) -> str:
    """The text with every run of white space made one space, so that a phrase wrapped over two lines is found."""
    return " ".join(text.split())


MANUAL = _read("docs/manual.md")
FACTS = _read("docs/facts.md")
STANDARD = _read("skills/atrio/STANDARD.md")
GAUGE_PAGE = _read("docs/gauge.md") if WORDS_210 else ""  # where the standard's numbers stand from 2.10 on
SKILL = _read("skills/atrio/SKILL.md")
LOCAL_EXAMPLE = _read("skills/atrio/LOCAL.example.md")

MANUAL_FLAT, FACTS_FLAT, STANDARD_FLAT, LOCAL_FLAT = (flat(t) for t in (MANUAL, FACTS, STANDARD, LOCAL_EXAMPLE))

DOCS = [pytest.param(MANUAL_FLAT, id="manual"), pytest.param(FACTS_FLAT, id="facts")]


def n(value: int) -> str:
    """A number in the documents' own format: thousands separated by commas."""
    return f"{value:,}"


def reference_setting() -> int:
    """The reference auto-compact setting, as STANDARD section 8 states it ("the auto-compact setting 400,000")."""
    if WORDS_210:
        found = re.search(r"^\|[^|\n]*`--autocompact`[^|\n]*\|\s*([\d,]+)", GAUGE_PAGE, re.M)
    else:
        found = re.search(r"auto-compact setting ([\d,]+), which puts", STANDARD_FLAT)
    assert found, "STANDARD section 8 no longer states the reference auto-compact setting in the form the test reads"
    return int(found.group(1).replace(",", ""))


def reference_lines() -> tuple[int, int, int]:
    """(short-step line, hand-over line, compaction point) at the reference setting, derived by the gauge."""
    return gauge.place_lines(reference_setting())


def table_cells(doc: str, label: str) -> list[str]:
    """The cells after the label of a manual table row."""
    found = re.search(r"^\|\s*%s\s*\|(.*)\|\s*$" % re.escape(label), doc, re.M)
    assert found, "no table row for %r" % label
    return [cell.strip() for cell in found.group(1).split("|")]


# the minimum auto-compact setting: 293,000

def test_the_floor_setting_is_the_gauges_floor_and_the_standards():
    floor = gauge.FLOOR_SETTING
    assert floor == gauge.FLOOR_RANGE + gauge.M_TOKENS + gauge.RESERVE_TOKENS + gauge.GAP_DEFAULT
    if WORDS_210:
        assert n(floor) in re.findall(r"\d[\d,]*\d", GAUGE_PAGE), "docs/gauge.md states another floor than the gauge"
    else:
        assert "at least %s tokens" % n(floor) in STANDARD_FLAT, \
            "STANDARD section 8 states another floor than the gauge"


@pytest.mark.parametrize("doc", DOCS)
def test_the_floor_setting_is_stated_as_the_gauge_has_it(doc):
    assert "at least %s tokens" % n(gauge.FLOOR_SETTING) in doc, "the stated floor differs from the gauge's"


def test_the_manual_names_the_floor_again_under_a_smaller_window():
    assert "setting of %s tokens" % n(gauge.FLOOR_SETTING) in MANUAL_FLAT


# the reference setting: 400,000

@pytest.mark.parametrize("doc", DOCS)
def test_the_reference_setting_is_the_standards(doc):
    assert "setting at %s" % n(reference_setting()) in doc


def test_the_manual_states_its_reference_setting_where_the_table_stands():
    assert "With the reference setting of %s:" % n(reference_setting()) in MANUAL_FLAT


# the three lines at the reference setting: 280,000, 330,000, about 366,000

def test_the_manuals_table_states_the_lines_the_gauge_places_at_the_reference_setting():
    warn, hand, compaction = reference_lines()
    assert table_cells(MANUAL, "The short-step line")[0] == n(warn)
    assert table_cells(MANUAL, "The hand-over line")[0] == n(hand)
    assert table_cells(MANUAL, "The compaction point")[0] == "near " + n(compaction)


def test_the_facts_state_the_lines_in_the_order_the_gauge_derives_them():
    warn, hand, compaction = reference_lines()
    assert "At %s that is %s, %s and %s." % (n(reference_setting()), n(compaction), n(hand), n(warn)) in FACTS_FLAT


def test_the_standard_states_the_lines_the_gauge_places():
    warn, hand, compaction = reference_lines()
    if WORDS_210:
        stated = [table_cells(GAUGE_PAGE, name)[0] for name in ("Short-step line", "Hand-over line", "Compaction")]
        assert [re.search(r"\d[\d,]*", cell).group(0) for cell in stated] == [n(warn), n(hand), n(compaction)]
        return
    assert "at %s, the short-step line at %s and the compaction point near %s" % (n(hand), n(warn), n(compaction)) \
        in STANDARD_FLAT


def test_the_facts_state_the_gaps_between_the_lines_from_the_gauges_constants():
    assert "%s tokens under the setting" % n(gauge.GAP_DEFAULT) in FACTS_FLAT
    assert "hands over %s under that" % n(gauge.RESERVE_TOKENS + gauge.M_TOKENS) in FACTS_FLAT


# 50,000: the step limit

def test_the_manuals_short_step_row_states_the_step_limit():
    assert table_cells(MANUAL, "The short-step line")[1] == "starts nothing longer than %s tokens" % n(gauge.S_TOKENS)


def test_the_facts_state_the_step_limit_and_what_the_floor_is_made_of():
    assert "and %s under the hand-over line it starts no long step" % n(gauge.S_TOKENS) in FACTS_FLAT
    assert "(%s tokens, from measured boots) and two %s-token steps" % (n(gauge.BOOT_TOKENS), n(gauge.S_TOKENS)) \
        in FACTS_FLAT
    assert "gives %s there and %s for the setting" % (n(gauge.FLOOR_RANGE), n(gauge.FLOOR_SETTING)) in FACTS_FLAT


# Claude Code 2.1.340

CLAUDE_FLOOR = ".".join(str(part) for part in install.MIN_CLAUDE)


@pytest.mark.parametrize("doc", DOCS)
def test_the_claude_code_floor_is_the_installers(doc):
    assert "Claude Code** %s or later" % CLAUDE_FLOOR in doc, "the document states another Claude Code floor"


def test_the_example_profile_states_the_same_claude_code_floor():
    assert "Code %s or later" % CLAUDE_FLOOR in LOCAL_FLAT


def test_the_facts_start_the_reference_runs_at_the_floor():
    assert "versions %s to " % CLAUDE_FLOOR in FACTS_FLAT


# Python 3.13

@pytest.mark.parametrize("doc", DOCS)
def test_the_python_floor_is_the_installers(doc):
    assert "Python %d.%d or later" % install.MIN_PYTHON in doc, "the document states another Python floor"


# the intake's question budgets: 6, 8 and 15

def budgets() -> dict[str, int]:
    rows = dict(re.findall(r"^\s*\|\s*(Empty|Early|Mature)\s*\|\s*(\d+)\s*\|", SKILL, re.M))
    assert set(rows) == {"Empty", "Early", "Mature"}, "the intake's budget table in SKILL.md changed its form"
    return {key: int(value) for key, value in rows.items()}


def test_the_manual_states_the_intakes_budgets():
    b = budgets()
    assert "%d questions for a mature project, %d for an early one and %d for an empty folder" % (
        b["Mature"], b["Early"], b["Empty"]) in MANUAL_FLAT


# the launch line's form

def launch_lines(doc: str) -> list[str]:
    return re.findall(r"^claude --model .*$", doc, re.M)


def test_the_launch_line_in_the_manual_is_the_example_profiles():
    in_example = launch_lines(LOCAL_EXAMPLE)
    in_manual = launch_lines(MANUAL)
    assert len(in_example) == 1 and len(in_manual) == 1, (in_example, in_manual)
    assert in_manual == in_example


def test_the_launch_line_uses_the_flag_the_standard_and_the_gauge_name():
    line = launch_lines(MANUAL)[0]
    assert line.endswith("--autocompact <autocompact>")
    assert "`--autocompact`" in GAUGE_PAGE if WORDS_210 else "(`--autocompact`)" in STANDARD_FLAT
    assert "--autocompact <tokens>" in (HERE / "roleopt_gauge.py").read_text(encoding="utf-8")


# the manual's other numbers and its version, each read from STANDARD: v2.8, a 1,000,000-token window, 1.5 times,
# at most half, about 60 lines, 55 minutes

def _standard(pattern: str) -> str:
    found = re.search(pattern, STANDARD_FLAT) or re.search(pattern, flat(GAUGE_PAGE))
    assert found, "STANDARD no longer states %r in the form the test reads" % pattern
    return found.group(1)


# a case with a mark holds a number that the words of 2.10 no longer have; tools/test_known_skips.py lists each
MANUAL_TIES = [
    pytest.param(r"^# The ATRIO standard(?: \(v|, version )(\d+\.\d+)", "It describes v%s", id="version"),
    pytest.param(r"\b(\d,\d{3},\d{3}) tokens" if WORDS_210 else r"([\d,]+)-token window: the auto-compact setting",
                 "%s-token window with the setting at", id="window"),
    pytest.param(r"A part at ([\d.]+)x of its estimate", "A part at %s times its estimate", id="alarm",
                 marks=pytest.mark.skipif(WORDS_210, reason=BEFORE_210)),
    pytest.param(r"by at most (\w+) the original", "by at most %s", id="raise",
                 marks=pytest.mark.skipif(WORDS_210, reason=BEFORE_210)),
    pytest.param(r"The CEO's page:\*\* about (\d+) lines", "about %s lines, kept by the CTO", id="page-lines",
                 marks=pytest.mark.skipif(WORDS_210, reason=BEFORE_210)),
    pytest.param(r"under the (\d+) minutes at which the shortest idle", "the shortest wait measured was %s minutes",
                 id="idle-minutes", marks=pytest.mark.skipif(WORDS_210, reason=BEFORE_210)),
]


@pytest.mark.parametrize("pattern, phrase", MANUAL_TIES)
def test_the_manual_states_what_the_standard_states(pattern, phrase):
    assert phrase % _standard(pattern) in MANUAL_FLAT, "the manual states another value than STANDARD"


def test_the_manual_states_the_length_of_the_ceos_page_that_the_check_allows():
    spec = importlib.util.spec_from_file_location("atrio_check_for_manual_numbers", ROOT / "tools" / "atrio_check.py")
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    assert re.findall(r"BOARD\.md`, about (\d+) lines", MANUAL_FLAT) == [str(check.PAGE_CAP)]


def test_the_drain_ends_before_the_shortest_idle_wait_the_manual_gives():
    """A Team Lead that waits longer for its agents could be compacted while it stands idle."""
    found = re.findall(r"shortest wait measured was (\d+) minutes", MANUAL_FLAT)
    assert len(found) == 1 and gauge.DRAIN_MINUTES < int(found[0]), found


def test_the_manuals_small_window_is_below_the_gauges_floor():
    found = re.search(r"A model with a ([\d,]+)-token window is below that floor", MANUAL_FLAT)
    assert found, "the manual no longer names the window that is below the floor"
    assert int(found.group(1).replace(",", "")) < gauge.FLOOR_SETTING


def test_the_manual_says_the_gauge_goes_on_below_the_floor():
    """The gauge warns once below the floor and work continues; the manual must not say it stops a role."""
    assert "cannot hold a role" not in MANUAL_FLAT
    assert "The gauge says so once, keeps the lines as far as the setting allows, and work goes on." in MANUAL_FLAT
