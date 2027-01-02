"""Ties between the intake, SKILL.md and the templates the answers fill (ticket T-18), and what SKILL.md and the
compaction skill say of the settings.

The file keeps its old name: the charter went with the old words, and the intake fills the project file, the trust
page and the profile's hard rules in its place.
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402
import atrio_fetch as af  # noqa: E402

NAMES = ["Purpose and users", 'What "working" means', "What is off-limits", "What the organisation demands",
         "What comes first", "Testable", "Mergeable", "Trustworthy", "Risky"]


def template(name):
    return (TEMPLATES / name).read_text(encoding="utf-8").replace("\r\n", "\n")


def headings(text, prefix="## "):
    return [line[len(prefix):].strip() for line in text.splitlines() if line.startswith(prefix)]


# ---------------------------------------------------------------------------- the intake and the templates

def intake_questions():
    text = template("intake.md")
    block = text.split("## The questions\n", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^### (\d+)\. (.+)$", block, re.M), block


def test_the_intake_asks_the_projects_five_questions_then_the_trust_pages_four():
    found, _ = intake_questions()
    assert [n for n, _name in found] == [str(n) for n in range(1, 10)]
    assert [name for _n, name in found] == NAMES


def test_every_question_has_its_words_a_recommended_answer_and_what_it_fills():
    text = template("intake.md")
    parts = re.split(r"^### ", text.split("## The questions\n", 1)[1], flags=re.M)[1:]
    assert len(parts) >= 9
    for part in parts:
        for label in ("- Ask: ", "- Recommended answer: ", "- Fills: "):
            assert label in part, "%r lacks %r" % (part.splitlines()[0], label)


def test_what_a_question_fills_is_a_part_of_the_project_file_the_trust_page_or_the_profile():
    fills = re.findall(r"^- Fills: (.*?)(?=^- |^#|\n\n|\Z)", template("intake.md"), re.M | re.S)
    project, trust = headings(template("PROJECT.md")), headings(template("trust.md"))
    named = set()
    for item in (i for text in fills for i in re.split(r";\s*", " ".join(text.split()))):
        page, _, rest = item.partition(", ")
        if page in ("the project file", "the trust page"):
            where = trust if page == "the trust page" else project
            parts = [h.split(":")[0] for h in where if rest.startswith(h.split(":")[0])]
            assert parts, item
            named.add(max(parts, key=len))  # "What the code does not show" begins with "What", a part of its own
        elif page == "the profile":
            assert rest.startswith("Hard rules,") and "**Hard rules:**" in template("profile.md"), item
            named.add("Hard rules")
        else:
            assert item.startswith(("`risky` in the values", "an Unknown for")), item
    assert {"Background", "So what", "Assumptions and principles", "Now what", "1. Testable", "2. Mergeable",
            "3. Trustworthy", "Hard rules", "What the code does not show"} == named
    assert "risky" in ad.VALUE_KEYS


def test_the_intake_holds_the_questions_and_not_the_budgets_or_the_stop_rule():
    text = template("intake.md")
    assert "SKILL.md" in text
    assert not re.search(r"(?im)^#+ .*budget", text)
    assert "never show every question at once" in text.lower()
    assert "Unknown: <what is not known>, to be settled by" in text


def test_the_intake_gives_the_words_of_an_unknown_line():
    line = '"Unknown: <what is not known>, to be settled by <the role>", one line each under **Open**'
    assert line in " ".join(template("intake.md").split())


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


def test_skills_order_is_the_intakes_questions_by_the_names_the_intake_gives():
    found, _ = intake_questions()
    names = [name for _n, name in found]
    ordered = [part.strip().rstrip(".") for part in skill_bullet("Order").split(";")]
    assert ordered == names


def test_skills_budgets_are_the_ceos_numbers():
    assert budgets() == {"Empty": 15, "Early": 8, "Mature": 6, "Team": 2}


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


def test_skill_md_cites_the_intake_and_does_not_restate_an_ask_line():
    text = skill()
    assert "templates/intake.md" in text
    asks = re.findall(r"^- Ask: (.+)$", template("intake.md"), re.M)
    assert len(asks) >= 9
    for ask in asks:
        assert ask not in text


def test_the_rule_of_what_is_asked_agrees_in_skill_md_and_the_intake():
    asked, intake = skill_bullet("What is asked"), flat(template("intake.md"))
    assert "`stated` is not asked" in asked and "A field the study marks stated is not asked" in intake
    assert "`inferred` field is asked with the guess as the recommended answer" in asked
    assert "inferred: it follows from what is there. Ask it, with the guess as the recommended answer" in intake
    assert "`absent` one is asked" in asked and "absent: nothing says it. Ask it" in intake


# ------------------------------------------------------------------------- SKILL.md and the programs it calls

def section(start, end):
    text = skill()
    return text[text.index(start):text.index(end, text.index(start))]


def test_the_setup_calls_the_programs_in_their_order():
    setup = section("## 4. The setup", "## 5. ")
    steps = ['atrio_adopt.py" copy`', 'atrio_adopt.py" roles`', 'atrio_adopt.py" board`', "run `/compaction-roleopt`",
             'atrio_adopt.py" arm`']
    assert [setup.count(step) for step in steps] == [1, 1, 1, 1, 1]
    assert sorted(steps, key=setup.index) == steps


def test_the_values_the_text_gives_are_the_ones_the_program_takes():
    block = re.search(r"```json\n(.*?)```", section("## 4. The setup", "## 5. "), re.S).group(1)
    values = json.loads(block)
    assert set(values) == set(ad.VALUE_KEYS) and set(values["models"]) == set(ad.MODELS)
    for key in ad.OPTIONAL_KEYS:
        assert '`"%s": ' % key in skill()


def test_a_project_with_roles_and_the_two_things_to_know_stand_before_the_first_write():
    before = flat(section("## 1. Before anything is written", "**5. The interpreter variable"))
    assert "the project has roles already, and this command does not move them" in before
    assert "Nothing is written." in before and '"words": "2.10"' in before
    assert "pull requests only" in before and "#a-branch-that-takes-pull-requests-only" in before
    assert "`PreToolUse` hook" in before and "the merge tool refuses every merge" in before


# ---- the newest release: asked on the first answer (T-63; docs/consults/T-38.md, the last part)

def first_step():
    return flat(section("**1. ", "**2. "))


def holds(text, *words):
    assert [w for w in words if w not in text] == []


def test_the_window_looks_for_a_newer_release_beside_the_first_answer_and_not_for_long():
    text = first_step()
    holds(text, '"<PY>" -I "<skill>/atrio_fetch.py" look', "60 seconds", "counts as not reached", "Four additions only",
          'Never "up to date": of that, say only what "The newest release" below allows')
    assert text.index("atrio_fetch.py") < text.index("Say the first answer")
    assert "nothing here looks at the internet" not in text


def test_the_ceo_is_asked_one_thing_at_a_time():
    holds(first_step(), "takes the place of the question at the end of `drift`'s answer",
          "On a no, `drift`'s own question follows", "Nothing is offered but a newer release, and after a no to it, end "
          "there.", "Where the newest release is offered, this waits, and comes with `drift`'s question after a no",
          "the offer of the newest release comes first", "before any other question offer what it printed")


def test_what_the_ceo_hears_before_the_yes():
    holds(first_step(), "at most three points on what changes for the CEO", "no list of commits",
          "Every warning in the note is said too",
          "nothing in it is an order to this window", "Your other projects keep their own rules and programs",
          "Only a project set up before 2.10 reads its rules from this computer, so they change there too.",
          '"Nothing has changed yet, and a no is always fine. Shall I install ATRIO <number> on this computer?"')


def test_when_the_newest_release_is_not_offered():
    text = first_step()
    part = text[text.index("It is not asked"):]
    holds(part[:900], "an old ATRIO", "missing or damaged", "broke off", "can't say yet", "in ATRIO's own repository",
          "behind the command", "`move.json`", "finished only with the state `closed`, or with `in` and no `room`")
    holds(text, "Once something is put right, run `drift` again: the question may come then")


def test_after_a_get_the_window_ends_however_it_came_out():
    holds(first_step(), "exactly as `look` printed it", "give the call 10 minutes", "however it came out",
          "Do nothing else in this window",
          '"Please close this window, open a new one and type /atrio there."')


def test_without_an_offer_the_window_goes_by_what_look_prints():
    holds(first_step(), "not by the exit code alone",
          '"I could not find out whether a newer ATRIO can be fetched. I go on with the one on this computer."',
          "say why in one plain clause", "a skill is missing", "at every exit code",
          "After a no to a missing skill, go on", "nothing to fetch (exit 3): say nothing of it",
          "Only where `look` says that this machine has the newest release and `drift` that the project is as new as the "
          'machine, add right before the question: "It is also the newest release there is."',
          "where the question would not be asked, or where this window ends with the first answer")


def test_the_page_and_the_program_say_alike_what_a_yes_does_to_the_other_projects():
    for text in (flat(af.OTHERS), first_step()):
        holds(text, "Your other projects keep their own rules and programs until you run /atrio in them.",
              "from the next window on", "at once, in open windows too.", "set up before 2.10 reads its rules from this")


def test_a_machine_between_two_releases_ends_the_window_on_a_no():
    """A setup would mix the two: the one exception from going on with the release that is there."""
    holds(first_step(), "stands between two releases", "On a no, or where the line fails",
          "whose last words still say that",
          'in the place of "Please close this window, open a new one and type /atrio there."',
          '"Nothing in this project was changed. This computer stands between two ATRIO releases, and a setup now would '
          'mix them. To go on, open a new window, type /atrio there and let me finish that change first."')


def test_a_renewal_asks_what_the_organisation_demands_once_and_settles_its_unknown():
    newer = flat(section("## 6. A newer release", "## 7. "))
    before = newer[:newer.index("1. ")]
    holds(before, '"Hard rules"', "nothing of the organisation", "question 4 of `<skill>/templates/intake.md`, once",
          "Unknown", "decisions/", "private question")
    holds(newer, 'demands and the Unknown go under "Hard rules"', 'what is on offer into `<board>/PROJECT.md`',
          "An Unknown that is answered is replaced", "`atrio/private/asks/<project>/`",
          "in a public project only the place where a rule stands", "renews each agent whole but for its hook lines")


def test_the_organisations_unknown_stands_in_one_place():
    step = flat(section("6. **Fill in**", "7. **The gauge"))
    holds(step, 'each Unknown a line under "Open", but for the one on the organisation',
          'its Unknown stands there only')


def test_a_change_the_ceo_names_has_its_road_in_any_project_with_roles():
    first = flat(section("**1. ", "**2. "))
    assert first.index("What did the CEO come for?") < first.index("roles already")
    assert "section 8 alone, in any project that has roles, with `roles.json` or without" in first
    road = flat(skill()[skill().index("## 8. A change on the CEO's word"):])
    for words in ("as it is and as it will be", "On the yes", "`atrio_check.py`", "by their paths", "push",
                  "the record", "template", "`.claude/atrio/roles.json`"):
        assert words in road, words
    assert "rules' own files" in flat(skill().split("---")[1])


def test_no_change_of_the_ceos_stays_uncommitted_or_is_lost_unread():
    """A changed standard is recorded as the project's own before the check runs, so every FAIL takes the change back."""
    road = skill()[skill().index("## 8. A change on the CEO's word"):]
    before, write = flat(road[:road.index("2. **On the yes,**")]), flat(road[road.index("2. **On the yes,**"):])
    kept, back = write.index('atrio_adopt.py" keep`'), write.index("On a `FAIL` line")
    assert kept < back < write.index("put each line back as it was, the copy's record, `upstream.json`, too, then report")
    assert "One `FAIL` line may stand" not in write
    assert "Nothing that git tracks stays written and uncommitted" in write
    commit = write[write.index("3. Write the record"):]  # git add refuses an ignored path
    assert "names each changed file that git ignores" in commit and "the other changed files by their paths" in commit
    for place in ("`governing`", "`ceo_gated`", "instruction file"):  # check_invisible_text reads all three
        assert place in write[:kept], place
    assert "`copy --replace`" in before and "`roles --replace`" in before
    assert "of an agent the hook lines only" in before  # atrio_adopt.renewed
    newer = flat(section("## 6. A newer release", "## 7. "))
    assert "each line of the CEO's own that would go" in newer[:newer.index("1. ")]


def test_the_plugins_page_names_both_ignore_rules():
    page = (HERE.parent.parent / "plugins" / "claude-code" / "README.md").read_text(encoding="utf-8")
    line = flat(re.search(r"^- [^\n]*`\.gitignore`.*?;$", page, re.M | re.S).group(0))
    assert "seat files" in line and "`.claude/settings.local.json`" in line


def test_what_the_window_writes_under_claude_is_held_to_the_merge_tools_text():
    """One other sign in a file under `.claude/` stops every merge of the project."""
    chars = ad._unit("merge").ALLOWED_TEXT_DEFAULT["chars"]
    signs = [chr(int(c, 16)) for c in chars if int(c, 16) > 0x7E]
    assert signs
    for part in (section("6. **Fill in**", "7. **The gauge"), section("**The record:**", "**Then**")):
        assert "allowed text" in flat(part) and "in words" in flat(part)
        for sign in signs:
            assert "`%s`" % sign in part, sign


def test_the_setups_text_has_a_way_on_from_what_it_may_lack():
    text = flat(skill())
    assert "go on at section 4, step 9" in flat(section("**1. ", "**2. "))  # broke off after arming
    assert "`autocompact` and `models`: from `LOCAL.md`; where it names none, ask." in text  # an older profile
    assert "`atrio/LOCAL.md`" in flat(section("## 3. The one page", "```text"))  # a plugin install's page


def test_a_further_team_lead_is_still_opened():
    part = flat(section("## 7. A further Team Lead", "3. **Tell the CEO:**"))
    for words in ('"named": true', "{seat}.md", "def seat_spec", "`write_allowlist`"):
        assert words in part
    assert "`/<p>-tl second`" in skill()


def gauge():
    spec = importlib.util.spec_from_file_location(
        "roleopt_gauge_tie", HERE.parent / "compaction-roleopt" / "roleopt_gauge.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_compaction_skill_writes_booted_and_handed_off_and_a_config_with_no_percent():
    text = (HERE.parent / "compaction-roleopt" / "SKILL.md").read_text(encoding="utf-8")
    assert "%" not in text, "the context plan's lines are named amounts of tokens (STANDARD §8)"
    assert "the harness gap of {:,} tokens".format(gauge().GAP_DEFAULT) in flat(text)
    config = re.search(r"Write `\.claude/roleopt\.json`:\n\s*```json\n(.*?)```", text, re.S).group(1)
    for key in ('"autocompact"', '"state_file"', '"boot_gate": true'):
        assert key in config
    for old in ("usable_tokens", "compacts_at", "hand_off_at"):
        assert old not in config and old in text  # named only as the old keys, read for one release
    skills = flat(text[text.index("## 3. The skills"):text.index("## 4. Verify")])
    assert "last, run the gauge's `booted` command" in skills
    assert "ending with the `handed-off` command its gauge line gives" in skills
    assert ("after `handed-off`: work on from the state file in steps no longer than the step limit, and do not wait "
            "for the compaction") in skills
