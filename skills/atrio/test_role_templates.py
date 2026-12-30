"""The role templates in `templates/roles/` are this repository's own role pages with gaps (ticket T-33).

Filled with this repository's values they equal those pages, but for the lines of NAMED, without the hook lines and
without the part "This project". So a change of a page here changes its template too. The two settings files that
`roles` writes are held against ours in the same way.
"""
import difflib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402

REPO = HERE.parent.parent
TEMPLATES = HERE / "templates" / "roles"
OURS = {  # this repository's values, but for the models: our_models
    "name": "atrio", "title": "atrio".upper(),  # the name check takes a quoted capital name for an identifier
    "board": "board", "branch": "main",
    "standard": "skills/atrio/STANDARD.md", "tools": "tools", "merge_tool_page": "docs/merge-tool.md",
    "gauge": "skills/compaction-roleopt/roleopt_gauge.py",
}
ADVICE = ("A change of a role page under .claude/ changes its template in skills/atrio/templates/roles/ too, unless "
          "the line is true only in this repository: then it goes into NAMED, with its reason.")

ONLY_WHERE = "elsewhere nothing refuses, and the role would stop for nothing"
START = ("1. With the Write tool", "1. Only where `.claude/settings.json` names the guard: with the Write tool")
PUBLIC_FILE = ("The file is public:", "The file is in the repository:", "not every repository is public")
FINAL_WORD = "final_word.py is not among the files that a project gets"
# (template, what our page says, what the template says instead, why)
NAMED = [(role, *START, ONLY_WHERE) for role in ad.ROLES] + [
    ("tl", "the rest runs on the public check.", "the rest where `PROFILE.md` says.",
     "no project gets our public check"),
    ("tl", "a pushed branch is public.", "what is pushed, others can read.", "not every repository is public"),
    ("tl", "`<PY> tools/merge.py issue/<TID> <full head> --brief <TID> --on-github` (`docs/merge-tool.md`): all tests "
           "then run on GitHub. A private task cannot go there: `--local-branch` in place of `--on-github`, and its "
           "tests run on this machine, only while no merge and no live test is on, and after one line to the other two "
           "roles.",
     "`<PY> tools/merge.py issue/<TID> <full head> --brief <TID>` (`docs/merge-tool.md`): it runs the project's test "
     "command on the joined code. A private task adds `--local-branch`.",
     "merge_github.py knows only this repository's check"),
    ("cto", "run `<PY> -I tools/final_word.py directive <the file Executive summary X>`: it writes the directive into"
            " `",
     "take `Executive summary X` from the meeting's folder, unchanged, into `", FINAL_WORD),
    ("cto", "` from what the CEO said, and nobody writes one by hand. Was the word said in the separate window: "
            "`tools/final_word.py directive <file> --meeting`; must it not be public: `tools/final_word.py "
            "directive <file> --private \"<neutral title>\"`. The summary begins `# Executive summary: X` and "
            "stands whole in the chat, a line `---` before and after it. When the program refuses, do what it "
            "says, and ask at most once more for the word. Then the project file",
     "`. Then the project file", FINAL_WORD),
    ("cto", "Record it in one line; if new work comes from it, or an epic's objective or key results change by it: "
            "`<PY> -I tools/final_word.py answer \"<your question>\"`. A task without an epic names in `from:` "
            "the record it comes from, or `repair: <what was promised>`.",
     "Record it in one line.", FINAL_WORD),
] + [(role + "-oldtonew", *PUBLIC_FILE) for role in ad.ROLES] + [
    ("reviewer", "copied into a public place.", "copied into the repository.", "not every repository is public"),
]

# (key of .claude/atrio.json, why what `roles` writes says something else there)
NAMED_KEYS = {
    "paths": "each project's own folders; the fixed patterns have a test of their own",
    "allowed_text": "the signs this repository's own files hold",
    "final_word_from": "final_word.py is not among the files that a project gets",
    "merge_road": "a note for the reader of our file; no program reads it",
    "records": "ours stands at the default, `board`",
    "required_check": "ours leaves it out: the merge tool's default is this repository's own suite, and --on-github is "
                      "refused where the key is set",
}


def our_page(template):
    place = next(p for t, p, _r in ad.ROLE_PAGES if t == template)
    return (REPO / place.format(name="atrio")).read_bytes().decode("utf-8")


def our_models():
    """The model of each kind as our own agents name it: a new one there is no change of a template."""
    return {kind + "_model": re.search(r"^model: (\S+)", our_page(agent), re.M).group(1)
            for kind, agent in (("worker", "worker"), ("reviewer", "reviewer"), ("helper", "tl-helper"))}


def template_text(template):
    return (TEMPLATES / (template + ".md")).read_bytes().decode("utf-8")


def comparable(text):
    """A page without its hook lines and without the part "This project"."""
    text = re.sub(r"(?m)^hooks:\n(?:[ \t].*\n)+", "", text.replace("\r\n", "\n"))
    return text.split("\n## This project\n")[0].rstrip("\n")


def problems(template, page, text):
    """What keeps the filled template `text` from equalling our `page`, as lines; none when it does."""
    ours, theirs, out = comparable(page), comparable(ad.fill(text, dict(OURS, **our_models()))), []
    for name, here, there, why in NAMED:
        if name != template:
            continue
        if ours.count(here) != 1 or theirs.count(there) != 1:
            out.append("%s: the named line %r (%s) no longer differs as named: take it out or mend it" % (
                template, here, why))
        ours = ours.replace(here, there)
    if ours != theirs:
        out += list(difflib.unified_diff(ours.split("\n"), theirs.split("\n"), "our page " + template, "template",
                                         lineterm="", n=0))
    return out


@pytest.mark.real_checkout
@pytest.mark.parametrize("template", [t for t, _p, _r in ad.ROLE_PAGES])
def test_a_filled_template_equals_our_page_but_for_the_named_lines(template):
    found = problems(template, our_page(template), template_text(template))
    assert not found, ADVICE + "\n" + "\n".join(found)


@pytest.mark.real_checkout
def test_there_is_a_template_for_each_role_page_and_agent_of_ours_and_no_other():
    ours = {p.relative_to(REPO).as_posix() for p in list(REPO.glob(".claude/skills/atrio-*/SKILL.md"))
            + list(REPO.glob(".claude/agents/atrio-*.md"))} - {".claude/skills/atrio-status/SKILL.md"}
    assert {p.format(name="atrio") for _t, p, _r in ad.ROLE_PAGES} == ours and len(ours) == 11, ADVICE
    assert sorted(p.name for p in TEMPLATES.iterdir()) == sorted(t + ".md" for t, _p, _r in ad.ROLE_PAGES)


@pytest.mark.real_checkout
def test_every_named_line_has_its_template_and_its_reason():
    templates = {t for t, _p, _r in ad.ROLE_PAGES}
    assert all(name in templates and here != there and why for name, here, there, why in NAMED)


@pytest.mark.real_checkout
def test_one_word_changed_in_a_page_or_in_a_template_is_seen():
    page, text = our_page("tl"), template_text("tl")
    assert problems("tl", page, text) == []
    assert problems("tl", page.replace("You build", "You make"), text)
    assert problems("tl", page, text.replace("You build", "You make"))


@pytest.mark.real_checkout
def test_a_named_line_that_no_longer_differs_is_seen():
    for template, here, there, _why in NAMED:
        page, text = our_page(template), template_text(template)
        same_page = page.replace(here, there)
        same_template = text.replace(there.replace("tools/", "{{tools}}/").replace("`docs/merge-tool.md`",
                                                                                  "`{{merge_tool_page}}`"),
                                     here.replace("tools/", "{{tools}}/").replace("`docs/merge-tool.md`",
                                                                                 "`{{merge_tool_page}}`"))
        assert same_page != page and same_template != text, (template, here)
        for changed in ((same_page, text), (page, same_template)):
            assert any("no longer differs" in line for line in problems(template, *changed)), (template, here)


@pytest.mark.real_checkout
def test_the_templates_hold_no_hook_and_end_the_role_pages_with_this_project():
    for template, _place, role_page in ad.ROLE_PAGES:
        text = template_text(template).replace("\r\n", "\n")
        assert "\nhooks:" not in text, template
        assert ("\n\n## This project\n- " in text) == role_page, template


def settings_by_our_values():
    """(ours, what `roles` would write here) for .claude/atrio.json and .claude/roleopt.json."""
    ours = [json.loads((REPO / ".claude" / n).read_text(encoding="utf-8")) for n in ("atrio.json", "roleopt.json")]
    written = ad.role_settings({"name": "atrio", "board": "board", "integration_branch": "main", "paths": {},
                                "required_check": ["a", "check"], "risky": ours[0]["risky"], "autocompact": 400000})
    return list(zip(ours, written))


@pytest.mark.real_checkout
def test_the_settings_filled_with_our_values_equal_ours_but_for_the_named_keys():
    """These lists decide who may do what in every new project."""
    (ours, written), (our_gauge, gauge) = settings_by_our_values()
    advice = "a change of .claude/atrio.json or roleopt.json that every project needs goes into role_settings " \
             "of atrio_adopt.py too; one that is true only here goes into NAMED_KEYS, with its reason"
    assert {k for k in set(ours) | set(written) if ours.get(k) != written.get(k)} == set(NAMED_KEYS), advice
    assert gauge == our_gauge, advice


@pytest.mark.real_checkout
def test_the_fixed_patterns_are_the_ones_of_ours_that_hold_in_every_project():
    ours, fixed = (config["paths"] for config in settings_by_our_values()[0])
    # `.claude/**` stands in ours beside `**/.claude/**`, which holds the folder at the root as well
    assert set(fixed["governing"]) == set(ours["governing"]) - {".claude/**"}
    assert set(fixed["ceo_gated"]) == {p for p in ours["ceo_gated"] if p.startswith("**/")}
    assert fixed["docs"] == ["README.md", "docs/**", "board/**"] and fixed["code"] == []
