"""The role templates in `templates/roles/` are this repository's own role pages with gaps (ticket T-33).

Filled with this repository's values they equal those pages, but for the lines of NAMED, without the hook lines and
without the part "This project". So a change of a page here changes its template too.
"""
import difflib
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402

REPO = HERE.parent.parent
TEMPLATES = HERE / "templates" / "roles"
OURS = {  # this repository's values
    "name": "atrio", "title": "atrio".upper(),  # the name check takes a quoted capital name for an identifier
    "board": "board", "branch": "main",
    "worker_model": "claude-sonnet-5-6", "reviewer_model": "claude-opus-5-6", "helper_model": "claude-sonnet-5-6",
    "standard": "skills/atrio/STANDARD.md", "tools": "tools", "merge_tool_page": "docs/merge-tool.md",
    "gauge": "skills/compaction-roleopt/roleopt_gauge.py",
}
ADVICE = ("A change of a role page under .claude/ changes its template in skills/atrio/templates/roles/ too, unless "
          "the line is true only in this repository: then it goes into NAMED, with its reason.")

ONLY_WHERE = "elsewhere nothing refuses, and the role would stop for nothing"
START = ("1. With the Write tool", "1. Only where `.claude/settings.json` names the guard: with the Write tool")
PUBLIC_FILE = ("The file is public:", "The file is in the repository:", "not every repository is public")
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
] + [(role + "-oldtonew", *PUBLIC_FILE) for role in ad.ROLES] + [
    ("reviewer", "copied into a public place.", "copied into the repository.", "not every repository is public"),
]


def our_page(template):
    place = next(p for t, p, _r in ad.ROLE_PAGES if t == template)
    return (REPO / place.format(name="atrio")).read_bytes().decode("utf-8")


def template_text(template):
    return (TEMPLATES / (template + ".md")).read_bytes().decode("utf-8")


def comparable(text):
    """A page without its hook lines and without the part "This project"."""
    text = re.sub(r"(?m)^hooks:\n(?:[ \t].*\n)+", "", text.replace("\r\n", "\n"))
    return text.split("\n## This project\n")[0].rstrip("\n")


def problems(template, page, text):
    """What keeps the filled template `text` from equalling our `page`, as lines; none when it does."""
    ours, theirs, out = comparable(page), comparable(ad.fill(text, OURS)), []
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
