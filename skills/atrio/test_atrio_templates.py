"""Tests that tie the board's templates to the standard's wording (brief atrio-20261214-8, lane W1).

A template is a mechanism only if a test holds it to the standard's text. Every test here walks the template list of
atrio_adopt.py, so a later template is one more entry there, plus its own tie. The `board` step is tested at the end
on scratch projects with invented names.

What the standard says in numbers, commands and header lines is held by `test_words_210.py`.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402
from standard_version import WORDS_210  # noqa: E402

STANDARD = (HERE / "STANDARD.md").read_text(encoding="utf-8").replace("\r\n", "\n")
TEMPLATES = HERE / ad.TEMPLATES_DIR
ARCHITECTURE = HERE.parent.parent / "docs" / "architecture.md"


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def headings(text, prefix="## "):
    return [line[len(prefix):].strip() for line in text.splitlines() if line.startswith(prefix)]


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


def test_decision_and_intake_are_listed_with_no_placement():
    placed = {t[0]: t[1:] for t in ad.TEMPLATES}
    assert placed["decision.md"] == (None, None, False) and placed["intake.md"] == (None, None, False)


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
    for folder in ("reviews", "decisions"):
        assert (project / "board" / folder).is_dir()
    assert not (project / "board" / "briefs").exists()  # a ticket replaces the brief
    for name in ("decision.md", "intake.md"):  # read by the window, never copied
        assert not list(project.rglob(name)), "`board` copied %s" % name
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


# ------------------------------------------------------------------------- the forms of the records (brief -11, lane T)
#
# `review.md` and `decision.md`: the headers that programs read, and what the record check asks of them.

def lowered(text):
    return " ".join(text.lower().split())  # the standard wraps its lines


def test_the_two_record_forms_open_with_the_headers_their_programs_read():
    assert template("review.md").startswith("---\nbrief: <TID>\n")
    assert template("decision.md").startswith("---\ndate: <yyyy-mm-dd>\nkind: ")


OLD_WORDS = re.compile(r"estimate|charter|\bP[0-3]\b|\blanes?\b|\bbriefs?\b|high-assurance|\u00a7", re.I)
WITH_OLD_WORDS = {"glossary.md: It replaces the brief.", "review.md: brief: <TID>",
                  "roles/reviewer.md: brief: <TID>"}


def test_no_template_asks_for_what_the_words_of_2_10_no_longer_have():
    """`brief:` is the key that the merge tool reads in a verdict's header; the ticket's number stands under it."""
    found = set()
    for path in sorted(TEMPLATES.rglob("*.md")):
        name = path.relative_to(TEMPLATES).as_posix()
        for line in path.read_text(encoding="utf-8").splitlines():
            # the merge tool's own option, named in the Team Lead's page
            if OLD_WORDS.search(line.replace("--brief <TID>", "")):
                known = [w for w in WITH_OLD_WORDS if w == name or (w.startswith(name + ": ")
                                                                  and line.rstrip(" |").endswith(w.split(": ", 1)[1]))]
                found.add(known[0] if known else "%s: %s" % (name, line))
    assert found == WITH_OLD_WORDS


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


def test_the_forms_carry_the_part_names_the_record_check_reads():
    text, parts = template("review.md"), record_check().REVIEW_HEADINGS
    assert parts
    for part in parts:
        assert "## %s" % part in text, "review.md lacks %r, which --record reads" % part


def test_the_forms_never_land_in_a_folder_the_merge_tool_reads():
    placed = {t[0]: t[1:] for t in ad.TEMPLATES}
    assert placed["review.md"] == ("board", "templates/review.md", False)  # not in reviews/ or decisions/
    assert placed["decision.md"] == (None, None, False)


def test_board_step_writes_the_review_form_into_the_templates_folder(tmp_path):
    project = make_project(tmp_path)
    code, said = run_board(project)
    assert code == 0, said
    assert [p.name for p in (project / "board" / "templates").iterdir()] == ["review.md"]
    assert (project / "board" / "templates" / "review.md").read_text(encoding="utf-8") == template("review.md")
    for folder in ("reviews", "decisions"):
        assert [p.name for p in (project / "board" / folder).iterdir()] == [".gitkeep"]
    code, again = run_board(project)
    assert code == 0 and "written" not in again and "kept      board/templates/review.md" in again


def test_a_projects_own_review_form_is_kept_never_replaced(tmp_path):
    project = make_project(tmp_path)
    (project / "board" / "templates").mkdir(parents=True)
    (project / "board" / "templates" / "review.md").write_text("the project's own review form\n", encoding="utf-8")
    code, said = run_board(project)
    assert code == 0 and "kept      board/templates/review.md" in said
    assert (project / "board" / "templates" / "review.md").read_text(encoding="utf-8") == "the project's own review form\n"
    assert (project / "board" / "BOARD.md").is_file()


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


def test_no_record_template_puts_a_placeholder_inside_code():
    """The record check reads nothing inside code (its known limit, backlog item 84), so a template placeholder written
    in a code span or block would pass the check unfilled. The note at the end of decision.md, itself one placeholder
    in angle brackets that the writer deletes whole, is left out."""
    for name in ("review.md", "decision.md"):
        whole = re.sub(r"^<[^\0]*Delete this note\.>\n?", "", template(name), flags=re.M)
        text = re.sub(r"^```.*?^```", "", whole, flags=re.S | re.M)
        spans = [span for span in re.findall(r"`[^`\n]*`", text) if re.search(r"<[^<>\s][^<>]*>", span)]
        blocks = [b for b in re.findall(r"^```.*?^```", whole, flags=re.S | re.M) if "<" in b]
        assert spans == [] and blocks == [], (name, spans, blocks)


def test_a_filled_review_record_holds_its_form(tmp_path):
    check = record_check()
    path = tmp_path / "issue-t-20261201-1-x-aaaaaaaa.md"
    branch = "issue/t-20261201-1-x"
    text = fill(template("review.md"), [
        (r"^brief: <TID>", "brief: t-20261201-1"), (r"^branch: issue/<slug>", "branch: " + branch),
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


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


ROOT = HERE.parent.parent
GAUGE = load(ROOT / "skills" / "compaction-roleopt" / "roleopt_gauge.py", "roleopt_gauge_for_standard_tests")

# -- the gauge's lines for a new project

def flat(text):
    return " ".join(text.split())


def test_a_new_project_gets_this_repositorys_lines_as_its_starting_point_and_the_tl_sizes_its_lanes():
    # the numbers on docs/gauge.md are held by test_words_210.py
    assert GAUGE.GATE2_HOLDS == 10
    assert GAUGE.place_lines(400000) == (280000, 330000, 366000)
    skill = flat((ROOT / "skills" / "compaction-roleopt" / "SKILL.md").read_text(encoding="utf-8"))
    assert "400,000" in skill and "330,000" in skill  # the roleopt skill's starting numbers
    assert "During a boot, gates 1 and 4 hold with `boot_gate` alone (gate 6)." in skill
    assert "**Each entry** has `\"shell\": \"bash\"` and `\"timeout\": 15`. **Each but `PreCompact`** has this" in skill
    assert "and each role has `state_file` and `boot_gate`;" in skill

# -- every setup asks what the organisation demands (ticket T-59)

DEMANDS = "What the organisation demands"


def skill_page():
    return (HERE / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")


def between(text, start, end):
    assert start in text, start
    rest = text.split(start, 1)[1]
    assert end in rest, end
    return rest.split(end, 1)[0]


def intake_questions_by_name():
    """The questions that every case is asked: name -> text, in the page's order."""
    block = between(template("intake.md"), "\n## The questions\n", "\n## ")
    parts = re.split(r"^### \d+\. (.+)$", block, flags=re.M)[1:]
    return {name: flat(text) for name, text in zip(parts[::2], parts[1::2])}


def demands():
    questions = intake_questions_by_name()
    assert DEMANDS in questions, "the intake has no question %r" % DEMANDS
    return questions[DEMANDS]


def skill_order():
    found = between(skill_page(), "- **Order:**", "- **Rhythm:**")
    return [part.strip().rstrip(".") for part in flat(found).split(";")]


def test_every_case_is_asked_what_the_organisation_demands_right_behind_what_is_off_limits():
    names = list(intake_questions_by_name())
    assert DEMANDS in names and names.index(DEMANDS) == names.index("What is off-limits") + 1
    assert skill_order() == names


def test_the_question_asks_what_is_forbidden_reused_there_to_use_approved_and_where_it_is_written():
    text = demands()
    assert "- Ask: What does the organisation around this project demand?" in text
    for words in ("What is forbidden", "what must be reused",
                  "which existing services, tools or standards should we know about", "who must approve",
                  "where is it written down"):
        assert words in text, words


def test_a_team_is_asked_who_commits_and_nothing_of_the_organisation_a_second_time():
    part = between(template("intake.md"), "\n## Added by the case\n", "### The empty folder")
    assert re.findall(r"^- Ask: (.+)$", part, re.M) == ["Who else commits here?"]
    assert "organisation" not in part


def test_the_three_answers_to_pick_and_not_knowing_is_never_no_restrictions():
    text = demands()
    assert '"No organisation restrictions", and the matter of restrictions is closed' in text
    assert "the rules and what is on offer, each with the place where it is written" in text
    assert "Something on offer can be named beside the first answer too: say so when you show the three." in text
    assert '"I don\'t know", which is written as Unknown, never as no restrictions' in text
    assert 'with nothing found, "I don\'t know"' in text


def test_the_answer_fills_the_hard_rules_of_the_profile_which_the_reader_and_the_worker_are_sent_to():
    assert "- Fills: the profile, Hard rules, with what is demanded;" in demands()
    assert re.search(r"^\*\*Hard rules:\*\* ", template("profile.md"), re.M)
    for page in ("roles/reviewer.md", "roles/worker.md"):
        text = template(page)
        assert "PROFILE.md" in text and '"Hard rules"' in text, page
    step = flat(between(skill_page(), "6. **Fill in**", "7. **The gauge"))
    assert 'under "Hard rules" also what the CEO answered on the organisation\'s demands' in step


def test_what_is_only_on_offer_goes_into_the_project_file_and_never_becomes_a_hard_rule():
    text = demands()
    assert "What is only there to be used, or recommended, is on offer and never becomes a hard rule" in text
    assert "the project file, What the code does not show, with what is on offer" in text
    assert ("Each of its lines says that it is on offer, and either that it is not demanded or that this is an Unknown "
            'under "Hard rules".') in text
    assert text.count("not demanded") == 1  # never said without its other case
    assert "Where the answer does not say which it is, write it as on offer, and whether it must be used as an " \
        "Unknown." in text
    assert "## What the code does not show\n" in template("PROJECT.md")
    for role in ("cto", "architect", "tl"):  # each of the three reads the page at its start
        assert "{{board}}/PROJECT.md" in template("roles/%s.md" % role), role


def test_an_unknown_demand_says_itself_what_it_stops_and_where_its_answer_goes():
    text = demands()
    assert ('"Unknown: <what is not known>. It stops no other work. Before a decision that depends on it, look in '
            '`<board>/decisions/` whether it is answered; if not, find it out or ask the CEO. Its answer is written here '
            'only in an `/atrio` window, on the CEO\'s word."') in text
    rules = flat(between(template("intake.md"), "\n## The rules of asking\n", "\n## "))
    assert 'An Unknown of question 4 stands under "Hard rules" of the profile instead, in the words given there.' \
        in rules


def test_in_a_public_project_the_profile_always_keeps_a_later_answer_out_of_the_files():
    """The intake page is read once, by the setup's window. Only the profile reaches whoever asks later. Tied to single
    lines, the words missed a rule whose place is known, and what is on offer: so they stand once, in every case."""
    text = demands()
    assert 'In a public project "Hard rules" always begins with these words, whatever the answer was:' in text
    assert ('"This project is public: ask the CEO about the organisation\'s rules and services as a private question, so '
            'that their words stay in the private folder. In the project\'s files and commits write only what follows '
            'for the work and the place, in words that give nothing away."') in text  # no list: a list leaves one out
    assert text.count("private question") == 1
    assert 'Where you cannot tell whether it is public, they begin "This project may be public".' in text
    asks = (HERE / "tools" / "atrio_asks.py").read_text(encoding="utf-8")
    assert '(short "private": a private one)' in asks  # the private question that the line names


def test_the_question_is_always_asked_on_both_pages():
    rules = flat(between(template("intake.md"), "\n## The rules of asking\n", "\n## "))
    assert "One question is always asked, stated or not: what the organisation demands" in rules
    asked = flat(between(skill_page(), "- **What is asked:**", "- **Budgets,**"))
    assert "One question is always asked, also where `stated`: %s." % DEMANDS in asked


def test_five_questions_are_about_the_project_on_both_pages():
    assert "The first five are about the project. The last four" in flat(template("intake.md"))
    assert "for the five about the project" in flat(skill_page())
    assert list(intake_questions_by_name()).index("Testable") == 5


def test_where_nobody_said_whether_it_is_public_the_question_says_so_in_fixed_words():
    """Left to judge it, a session took a project whose remote is a folder as not public, for a bare "yes" to confirm."""
    text = demands()
    assert ('Where neither the repository nor the CEO has said in words whether the project is public, this stands with '
            'the question, word for word and with no guess beside it: "I can\'t tell whether this project is public. '
            'Unless you say that it is private, I treat it as public."') in text
    assert "A remote that is a folder, or no remote, says nothing about it" in text
    assert 'neither does a "yes" to your recommended answers: then it is treated as public' in text


def test_a_public_project_gets_the_place_of_a_rule_and_never_its_text():
    assert "In a public project write only the place where a rule stands, never its text" in demands()
    assert "no internal address, server name, file path or document number" in demands()
    assert "A rule that is written nowhere: only that there is one, and that the CEO is to be asked." in demands()
    assert "The same holds for what is on offer, and for every file: the trust page and the record too." in demands()
    page = flat(between(skill_page(), "## 3. The one page", "```text"))
    assert "where the project is public, that no internal rule goes into its files, only the place where it stands" \
        in page
    record = flat(between(skill_page(), "**The record:**", "**Then**"))  # committed, and holds each answer
    assert "In a public project it holds of an organisation's rule only the place where it stands" in record
