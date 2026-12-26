"""The docs name the newest release and the standard's version as `skills/atrio/RELEASE.md` says (brief
atrio-20261219-1, finding 3).

`docs/facts.md` and `docs/adopting.md` each name the newest release tag and the standard in force. Older releases may
be named as history ("the first release, `v2.6`"); only the phrases that say "newest" or "the standard" are pinned
here. Each pinned phrase must be present (so the test cannot pass by finding nothing) and must name RELEASE.md's
`version:`.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "skills" / "atrio"))
from standard_version import version_in  # noqa: E402

# The patterns are exact on purpose: a check that cannot find its phrase must fail (missing), not pass by finding
# nothing. If the Architect rewords either phrase in docs/facts.md or docs/adopting.md, change the pattern here to the
# new wording in the same commit; keep the version number as the only capture group.
NEWEST = re.compile(r"the newest, `v(\d+(?:\.\d+)*)`")
STANDARD = re.compile(r"\*\*The standard:\*\* v(\d+(?:\.\d+)*)")


def release_version(text=None):
    if text is None:
        text = (REPO / "skills" / "atrio" / "RELEASE.md").read_text(encoding="utf-8")
    return re.search(r"^version:\s*(\S+)", text, re.M).group(1)


def standard_version(text=None):
    """The standard's version: in the first line of STANDARD.md. A release that leaves the standard's text unchanged
    (v2.7.1) does not move it."""
    if text is None:
        text = (REPO / "skills" / "atrio" / "STANDARD.md").read_text(encoding="utf-8")
    version = version_in(text.splitlines()[0])
    assert version, "the first line of STANDARD.md names no version that can be read"
    return version


def problems(version, pages, standard=None):
    """[(page, phrase, found)] where a pinned phrase names a version other than `version`, or is missing.
    `pages` maps a page name to (text, phrases that must appear). The "standard" phrase is checked against `standard`
    (default: the version in STANDARD.md's first line), every other phrase against `version`."""
    if standard is None:
        standard = standard_version()
    bad = []
    for page, (text, patterns) in pages.items():
        for name, pat in patterns.items():
            found = pat.findall(text)
            if not found:
                bad.append((page, name, "missing"))
            want = standard if name == "standard" else version
            bad += [(page, name, v) for v in found if v != want]
    return bad


def read_pages():
    facts = (REPO / "docs" / "facts.md").read_text(encoding="utf-8")
    adopting = (REPO / "docs" / "adopting.md").read_text(encoding="utf-8")
    return {
        "docs/facts.md": (facts, {"newest": NEWEST, "standard": STANDARD}),
        "docs/adopting.md": (adopting, {"newest": NEWEST}),
    }


def test_docs_name_the_current_release():
    version = release_version()
    assert problems(version, read_pages()) == []


def test_the_standard_follows_its_own_file():
    assert standard_version("# The ATRIO standard (v2.7, in force)\n") == "2.7"
    assert standard_version("# The ATRIO standard, version 2.10\n") == "2.10"
    facts = {"p": ("**The standard:** v2.7 and the newest, `v2.7.1`", {"standard": STANDARD, "newest": NEWEST})}
    assert problems("2.7.1", facts, standard="2.7") == []
    assert problems("2.7.1", facts, standard="2.7.1") == [("p", "standard", "2.7")]
    assert problems("2.8", facts, standard="2.7") == [("p", "newest", "2.7.1")]


def test_the_check_fails_on_another_version():
    pages = read_pages()
    assert problems(release_version(), pages) == []
    assert problems("9.9", pages), "a version the docs do not name must be reported"
    assert problems(release_version("version: 3.1\n"), pages)
    wrong = {"page": ("the newest, `v1.0`", {"newest": NEWEST})}
    assert problems("2.7.1", wrong) == [("page", "newest", "1.0")]
    assert problems("1.0", wrong) == []
    assert problems("1.0", {"page": ("no phrase here", {"newest": NEWEST})}) == [("page", "newest", "missing")]
