"""The tests of the standard's words from version 2.10 on, and of the switch that turns them on (ticket T-25).

`standard_version.py` says which words this checkout has. The switch's own tests always run: a wrong switch would turn
tests off, and the run would still look green. So does the test of how a number is read. The others are skipped while
the words are older. They hold numbers, names, commands and header lines against the file that owns them, and compare
no whole sentence. Still, some changes of a sentence turn a test red, true ones too:
- In `docs/gauge.md` a clause with a number keeps its word from `stated()` and takes no second one: where that is
  "most", "up to" is red. A number that does not stand beside its own word needs an entry there, be it a plain
  count or a right amount said again.
- In the pages: a section or a command that is not there, a character or a word the standard may not hold, a part of
  the state file, a length or a wait that a hand-over page gives, and the few names that a test below looks for.
What a sentence says beside these is not seen, not even when its meaning is turned round.
"""
import argparse
import ast
import importlib.util
import json
import re
import shlex
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import standard_version as sv  # noqa: E402
from standard_version import FROM_210, WORDS_210  # noqa: E402

CLAUDE = ROOT / ".claude"
GAUGE_PROGRAM = "skills/compaction-roleopt/roleopt_gauge.py"
GAUGE_PAGE = "docs/gauge.md"

# ---------------------------------------------------------------------------------------------------- the switch

OLD = "# The ATRIO standard (v%s, in force from its release tag)"
NEW = "# The ATRIO standard, version %s"


@pytest.mark.parametrize("form", [OLD, NEW])
@pytest.mark.parametrize("version, new", [("2.8", False), ("2.9", False), ("2.10", True), ("2.10.1", True),
                                          ("2.11", True), ("3.0", True), ("3", True), ("2.1", False), ("2", False),
                                          ("1.99", False)])
def test_the_version_decides_in_both_forms_of_the_line(form, version, new):
    assert sv.version_in(form % version) == version
    assert sv.is_210(form % version) is new


@pytest.mark.parametrize("line", [
    "", " ", "#", "# The ATRIO standard", NEW % "", NEW % "x", NEW % "2.1O", NEW % "2.10x", NEW % "2.10-draft",
    NEW % "2..10", NEW % ("9" * 5000), "The ATRIO standard, version 2.10", "# The ATRIO standard version 2.10",
    "# Another standard, version 2.10", " " + NEW % "2.10", "\ufeff" + NEW % "2.10", NEW % "\u0662.\u0661\u0660"])
def test_a_damaged_line_is_the_old_words(line):
    assert sv.is_210(line) is False


@pytest.mark.parametrize("raw, new", [
    (b"", False), (b"\n" + (NEW % "2.10").encode(), False), (b"\xff\xfe\x00", False),
    ((NEW % "2.10").encode() + b" \xff", False), ((NEW % "2.10").encode(), True),
    ((NEW % "2.10").encode() + b"\r\nrest\r\n", True), ((NEW % "2.10").encode() + b"\n\xff", True),
    ((OLD % "2.8").encode() + b"\n" + (NEW % "2.10").encode(), False)])
def test_only_the_files_first_line_counts(tmp_path, raw, new):
    path = tmp_path / "STANDARD.md"
    path.write_bytes(raw)
    assert sv.is_210(sv.first_line(path)) is new


def test_a_missing_or_unreadable_file_is_the_old_words(tmp_path):
    assert sv.is_210(sv.first_line(tmp_path / "none.md")) is False
    assert sv.is_210(sv.first_line(tmp_path)) is False  # a folder: it is there and cannot be read


def test_the_standard_beside_this_file_names_a_version():
    """A first line in a third form would run the old tests on the new words. They would fail; this one says why."""
    line = sv.first_line()
    assert sv.version_in(line), "STANDARD.md's first line names its version in no known form: %r" % line
    assert WORDS_210 is sv.is_210(line)


# ------------------------------------------------------------------------------------- the pages and the programs

def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")


def load(rel):
    name = "words_210_" + Path(rel).stem
    if name not in sys.modules:
        sys.path.insert(0, str(ROOT / "tools"))  # the tools import each other by name
        try:
            spec = importlib.util.spec_from_file_location(name, str(ROOT / rel))
            sys.modules[name] = module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        except BaseException:
            sys.modules.pop(name, None)
            raise
        finally:
            sys.path.pop(0)
    return sys.modules[name]


def pages():
    """The standard, the gauge's page and the page of each role and each sub-agent: its path and its text."""
    found = sorted(CLAUDE.glob("skills/*/SKILL.md")) + sorted(CLAUDE.glob("agents/*.md"))
    assert len(found) >= 11, "three roles, their three hand-over pages and five sub-agents"
    return {rel: read(rel) for rel in ["skills/atrio/STANDARD.md", GAUGE_PAGE]
            + [p.relative_to(ROOT).as_posix() for p in found]}


# ------------------------------------------------------------------------------ the character set and the version

@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_standard_names_2_10_and_keeps_to_its_character_set_and_words():
    text = read("skills/atrio/STANDARD.md")
    assert text.splitlines()[0] == NEW % "2.10"
    allowed = set("\n\t§…≠→·─│└├")
    for char in text:
        assert char in allowed or 0x20 <= ord(char) <= 0x7E, "the standard holds %r" % char
    assert not re.search(r"\bsecure\b|cross-platform", text, re.I)


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_every_section_a_page_names_is_in_the_standard():
    """In a list too, as far as its line goes: what follows on the next line is not read."""
    held = set(re.findall(r"^## (\d+)\. ", read("skills/atrio/STANDARD.md"), re.M))
    named = {(rel, n) for rel, text in pages().items()
             for some in re.findall(r"(?:\bsections? |§ ?)(\d+(?:(?:,|,? and|,? or| to) \d+)*)", text)
             for n in re.findall(r"\d+", some)}
    assert held and named
    assert not [n for n in sorted(named) if n[1] not in held], "a page names a section that is not there"


# ------------------------------------------------------------------------------------------------- the numbers

def words_in_code(code):
    """Of the code between two marks, its plain words and whole numbers: a path, a date, a ticket, a version and an
    option's name are neither. Of numbers only digits are seen, with a comma or a `_` between them: `650k`, `1.5`,
    `40/90` and `10:30` are not."""
    words = re.split(r"[\s=]", re.sub(r"(?<=\d)_(?=\d)", "", code.group(1)))
    return " ".join(w for w in words if re.fullmatch(r"\W*\d[\d,]*\W*|[A-Za-z]+", w))


def clauses(text):
    """The page cut at its punctuation and its table cells, without links' targets, dates, versions of three parts,
    ticket numbers, sections and list numerals: what is left of digits is a number the page states. The lines of a
    paragraph or a list item are joined first, so the page's width does not matter."""
    text = re.sub(r"^(?! *#)(.*\S.*)\n(?! *(?:$|#|[-*+] |\d+\. ))", r"\1 ", text, flags=re.M)
    text = re.sub(r"`([^`\n]+)`", words_in_code, text)
    for gone in (r"\]\([^)]*\)", r"\d{4}-\d{2}-\d{2}(?: to \d+)?", r"\b\d+(?:\.\d+){2,}\b", r"\bTE?-\d+",
                 r"\bsection \d+", r"^ *\d+\. "):
        text = re.sub(gone, " ", text, flags=re.M)
    return [" ".join(c.split()) for c in re.split(r"[.:;|()\n]|,(?!\d)", text) if c.strip()]


# "one" and "once" are not read: they are more often a plain word than an amount. Nor are "half", "third" and the like.
NUMBER_WORDS = dict(zip("two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                        "seventeen eighteen nineteen".split(), range(2, 20)),
                    twenty=20, thirty=30, forty=40, fifty=50, sixty=60, seventy=70, eighty=80, ninety=90, twice=2,
                    dozen=12, hundred=100, thousand=1000, million=1_000_000)


def numbers_in(clause):
    """The numbers of a clause in their order, in digits or as a word."""
    return [NUMBER_WORDS.get(n) or int(n.replace(",", "")) for n in re.findall(
        r"\d[\d,]*|\b(?:%s)\b" % "|".join(NUMBER_WORDS), clause.lower())]


@pytest.mark.parametrize("text, numbers", [
    ("from 7\nto 8, 9", [[7, 8], [9]]), ("# a 7\nb 8", [[7], [8]]), ("- a 7\n- b 8", [[7], [8]]),
    ("| a 7 |\n| b 8 |", [[7], [8]]), ("`--limit 650000`", [[650000]]), ("`--limit=650000`", [[650000]]),
    ("`90 minutes`", [[90]]), ("`77,000`", [[77000]]), ("`44_000`", [[44000]]),
    ("from 2.1.354 on", []), ("1.5 tokens", [[1], [5]]),
    ("`docs/a-20261218-3.md` `2026-12-10` `T-25` `2.10` `--top-5`", [])])
def test_what_is_read_as_a_number_of_the_page(text, numbers):
    assert [numbers_in(c) for c in clauses(text) if numbers_in(c)] == numbers


def in_row(text, first_cell):
    """The number in the second cell of the one table row whose first cell is `first_cell`, a pattern."""
    found = re.findall(r"^\| *%s *\|([^|\n]*)\|" % first_cell, text, re.M | re.I)
    assert len(found) == 1 and len(numbers_in(found[0])) == 1, "one row %r with one number, not %r" % (
        first_cell, found)
    return numbers_in(found[0])[0]


def setting_in(text):
    return in_row(text, r"[^|\n]*`--autocompact`[^|\n]*")


# what the page states from a measurement, and the consult that holds it
MEASURED = {1_000_000: "docs/consults/atrio-20261218-3.md", 44_000: "docs/consults/atrio-20261218-1.md"}


def stated(gauge):
    """What the page states outside the table of the lines: a clause with a number holds exactly one of these words,
    and then exactly the numbers beside it here."""
    return {"compaction": [gauge.GAP_DEFAULT], "reserve": [gauge.M_TOKENS + gauge.RESERVE_TOKENS],
            "step": [gauge.S_TOKENS], "state file": [gauge.STATE_ASKED_OVER], "most": [gauge.GATE2_HOLDS],
            "minutes": [gauge.DRAIN_MINUTES], "windows": [1_000_000], "setting": [gauge.FLOOR_SETTING],
            "cost": [gauge.GATE2_HOLDS, 44_000], "lines": [2], "hand-overs": [2]}


# no amounts of the gauge: held where the page counts them, never asked for
PLAIN_COUNTS = {"lines", "hand-overs"}
LINES_ROW = r"^\| *(?:short-step line|hand-over line|compaction|[^|\n]*`--autocompact`[^|\n]*) *\|.*$"


def places(text, gauge):
    """[(clause, its numbers, the words of `stated` in it)], each clause with a number outside the table of the lines."""
    rest = re.sub(LINES_ROW, "", text, flags=re.M | re.I)
    return [(clause, numbers_in(clause), [w for w in stated(gauge) if re.search(r"\b%s\b" % w, clause.lower())])
            for clause in clauses(rest) if numbers_in(clause)]


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_gauge_pages_lines_are_the_ones_the_gauge_places_at_this_repositorys_setting():
    text = read(GAUGE_PAGE)
    setting = setting_in(text)
    assert setting == json.loads(read(".claude/roleopt.json"))["autocompact"]
    lines = tuple(in_row(text, name) for name in ("short-step line", "hand-over line", "compaction"))
    assert lines == tuple(load(GAUGE_PROGRAM).place_lines(setting))


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_each_amount_the_gauge_page_states_is_the_gauges():
    """Each place is held to its own constant: another place with the right number does not make up for a wrong one."""
    gauge, text = load(GAUGE_PROGRAM), read(GAUGE_PAGE)
    setting = setting_in(text)
    short, hand, compaction = gauge.place_lines(setting)
    rows = [numbers_in(" ".join(clauses(row))) for row in re.findall(LINES_ROW, text, re.M | re.I)]
    assert rows == [[short, gauge.S_TOKENS], [hand], [compaction], [setting]], "the table of the lines"
    found = places(text, gauge)
    for word, amounts in stated(gauge).items():
        said = [(clause, numbers) for clause, numbers, words in found if words == [word]]
        assert said or word in PLAIN_COUNTS, "%s states no number beside the word %r" % (GAUGE_PAGE, word)
        assert all(numbers == amounts for _, numbers in said), "%r is %s, and the page says %r" % (word, amounts, said)


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_gauge_page_states_no_number_that_is_not_the_gauges():
    strange = [place for place in places(read(GAUGE_PAGE), load(GAUGE_PROGRAM)) if len(place[2]) != 1]
    assert not strange, "a number that no place in `stated` accounts for, or more than one: %r" % strange
    for value, consult in MEASURED.items():
        assert "{:,}".format(value) in read(consult), "%s no longer holds %s" % (consult, value)


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
@pytest.mark.parametrize("seat", ["cto", "architect", "tl"])
def test_a_hand_over_page_asks_for_the_state_file_the_gauge_takes(seat):
    """Its parts, by their names and in their order, and its length: gate 3 refuses a file without them."""
    gauge = load(GAUGE_PROGRAM)
    text = read(".claude/skills/atrio-%s-oldtonew/SKILL.md" % seat)
    assert tuple(re.findall(r"^ +- \*\*([^*\n]+?):?\*\*", text, re.M)) == gauge.STATE_HEADINGS_210
    assert re.findall(r"(\d+) lines", text) == [str(gauge.STATE_CAP_LINES)]


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_team_leads_hand_over_page_waits_as_long_as_the_gauge():
    text = read(".claude/skills/atrio-tl-oldtonew/SKILL.md")
    assert re.findall(r"(\d+) minutes", text) == [str(load(GAUGE_PROGRAM).DRAIN_MINUTES)]


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_team_leads_page_ties_a_tasks_size_to_the_hand_over_line_and_the_worker():
    """Only that both names stand in one line of the file: what it says of them is not read."""
    text = read(".claude/skills/atrio-tl/SKILL.md")
    assert [line for line in text.splitlines() if "hand-over line" in line and "`atrio-worker`" in line]


# --------------------------------------------------------------------------------------------- the reader's header

@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_the_header_in_the_readers_page_is_the_one_the_merge_tool_reads():
    """Filled in, it is read by the program that copies the answer and by the merge tool, with every verdict word that
    the page offers, and those are all the words the tool knows."""
    record, merge = load("tools/record_review.py"), load("tools/merge.py")
    blocks = re.findall(r"^```\n---\n(.*?)^---\n```$", read(".claude/agents/atrio-reviewer.md"), re.M | re.S)
    assert len(blocks) == 1, "the reader's page shows its header once, in a block of code"
    header = dict(line.split(": ", 1) for line in blocks[0].splitlines())
    offered = header["verdict"].split(" | ")
    assert sorted(offered) == sorted(merge._VERDICTS)
    # `round` is for the people who read the record: no program asks for it
    real = {"brief": "T-1", "branch": "issue/T-1", "head": "a" * 40, "round": "1", "stage": "2", "ceo_only": "[]"}
    for word in offered:
        filled = dict(real, verdict=word, must_fix="[1]" if word == "FAIL" else "[]")
        text = "---\n" + "".join("%s: %s\n" % (key, filled[key]) for key in header) + "---\nThe answer.\n"
        read_back = record.read_answer(text)
        assert read_back == merge.read_verdict(merge.parse_front_matter(text)) and read_back["verdict"] == word
        assert set(read_back) <= set(header), "the tool reads a key that the page does not show"


# --------------------------------------------------------------------------------------------------- the commands

class _Caught(Exception):
    pass


def parser_of(rel, monkeypatch):
    """The program's own argument parser, caught when it would read its arguments: nothing after that runs."""
    def caught(self, *_args, **_kw):
        raise _Caught(self)
    module = load(rel)
    with monkeypatch.context() as patch:
        patch.setattr(argparse.ArgumentParser, "parse_args", caught)
        with pytest.raises(_Caught) as found:
            module.main([])
    return found.value.args[0]


def subcommands(parser):
    """{name: its own parser}, empty for a program without any."""
    return {name: sub for action in parser._actions if isinstance(action, argparse._SubParsersAction)
            for name, sub in action.choices.items()}


def takes(parser, words):
    """Whether the program takes what a page gives. A command alone is only named there, `atrio_asks.py new`, so it need
    only be one the program has; with anything behind it, it is an example that must work whole."""
    if len(words) == 1 and subcommands(parser) and not words[0].startswith("-"):
        return words[0] in subcommands(parser)
    try:
        parser.parse_args(words)
    except SystemExit:
        return False
    return True


def gauge_words():
    """(the gauge's commands, the flags its code holds): it reads its arguments by hand."""
    tree = ast.parse(read(GAUGE_PROGRAM))
    entry = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "_main")
    modes = {c.value for n in ast.walk(entry) if isinstance(n, ast.Compare) and ast.unparse(n.left) == "mode"
             for c in n.comparators if isinstance(c, ast.Constant)}
    docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and isinstance(n.body[0], ast.Expr)}
    flags = {flag for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
             and id(n) not in docs for flag in re.findall(r"--[a-z][a-z-]*", n.value)}
    return modes, flags


def spans(text):
    """What a page gives as code: each span in a line, and each line of a fenced block."""
    body = text.split("\n---\n", 1)[1] if text.startswith("---\n") else text
    fence = re.compile(r"^ *```[^\n]*\n(.*?)^ *```", re.M | re.S)
    lines = [line.strip() for block in fence.findall(body) for line in block.splitlines() if line.strip()]
    return re.findall(r"`([^`\n]+)`", fence.sub("", body)) + lines


PROFILE = ".claude/atrio/PROFILE.md"
CLAUDE_CODES_OWN = {"--max-budget-usd"}  # the profile names it for a live test; no program here takes it


def pages_with_commands():
    """The pages, and the project's profile, where the pages send their reader for the test command."""
    return dict(pages(), **{PROFILE: read(PROFILE)})


TASKS = "tools/atrio_tasks.py"
PROGRAM = re.compile(r"(?:^|[\s\"/])((?:tools|skills/[a-z-]+)/[a-z_/]+\.py)(?=[\s\"]|$)")
# a command of the ticket program that a page gives without the program: a word or two, then an argument
BARE = re.compile(r"(?!git )[a-z]+(?: [a-z]+)? (?:<|\"|TE?-\d|--)")


def commands_given():
    """[(page, program, arguments as the page writes them)] for each command in a page's code: it names the program's
    path, or has the form of `BARE`."""
    found = []
    for page, text in pages_with_commands().items():
        for span in spans(text):
            program = PROGRAM.search(span)
            if program:
                found.append((page, program.group(1), span[program.end():].strip()))
            elif BARE.match(span):
                found.append((page, TASKS, span))
    return found


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_each_command_a_page_gives_is_one_its_program_takes(monkeypatch):
    given = commands_given()
    assert {program for _, program, _ in given} >= {TASKS, GAUGE_PROGRAM, "tools/merge.py", "tools/premerge.py",
                                                    "tools/record_review.py"}
    modes, flags = gauge_words()
    for page, program, arguments in given:
        assert (ROOT / program).is_file(), "%s names %s, which is not there" % (page, program)
        words = shlex.split(re.sub(r"<[^<>]*>", "T-1", arguments))
        if not words:
            continue
        if program == GAUGE_PROGRAM:
            assert words[0] in modes and {w for w in words if w.startswith("--")} <= flags, (page, arguments)
            continue
        assert takes(parser_of(program, monkeypatch), words), "%s gives a command that %s does not take: %s" % (
            page, program, arguments)


@pytest.mark.parametrize("arguments, taken", [
    ("new", True), ("new decision words", True), ("nonesuch", False), ("new nonesuch words", False),
    ("new decision", False), ("new --nonesuch", False)])
def test_a_command_named_alone_must_be_there_and_one_with_arguments_must_work(monkeypatch, arguments, taken):
    assert takes(parser_of("tools/atrio_asks.py", monkeypatch), arguments.split()) is taken


@pytest.mark.skipif(not WORDS_210, reason=FROM_210)
def test_each_command_or_flag_a_page_names_alone_is_there(monkeypatch):
    """A command or a flag in code with neither its program nor an argument. Of the bare words only the ticket
    program's own and the gauge's can be told from other words in code, so they are listed here: a mistyped one is
    not seen."""
    alone = {span for text in pages_with_commands().values() for span in spans(text)}
    modes, flags = gauge_words()
    assert alone & {"booted", "handed-off"} <= modes
    parsers = [parser_of(rel, monkeypatch) for rel in sorted({p for _, p, _ in commands_given()} - {GAUGE_PROGRAM})]
    tasks = {name: sub for parser in parsers if parser.prog == "atrio_tasks.py"
             for name, sub in subcommands(parser).items()}
    words = alone & {"new", "check", "show", "queue", "next", "take", "wait", "built", "pause", "go"}
    assert words and words <= set(tasks), "not a command of %s: %s" % (TASKS, sorted(words - set(tasks)))
    for parser in parsers + list(tasks.values()):
        flags |= {option for action in parser._actions for option in action.option_strings}
    named = {span for span in alone if re.fullmatch(r"--[a-z][a-z-]*", span)} - CLAUDE_CODES_OWN
    assert named and named <= flags, "no program takes %s" % sorted(named - flags)
