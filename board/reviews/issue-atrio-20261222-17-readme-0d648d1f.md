---
brief: atrio-20261222-17
branch: issue/atrio-20261222-17-readme
head: 0d648d1fc5c67b89c12877e09d28af258453a96a
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-17-readme at 0d648d1f

README.md and the manual's opening, as `docs/proposals/readme-and-manual-opening-v2-8.md` words them.
Reviewer: a fresh Opus 5.6 agent, high effort, about 97k tokens of context, no compaction.

**Must fix:** none.
**Should fix**
- S1. `docs/INDEX.md:63`, not in this diff: it says the proposal is not applied, which this merge makes untrue. The Architect's line, at the merge.
**Nice to have:** none.

**The text against the page:** README.md equals the page's block character for character. In docs/manual.md nothing changed but the opening and 25 links; the page asks for the links in general, not one by one (the opening's `docs/facts.md` is one of them, and two carry an anchor).
**Links:** every relative link, image and anchor resolves, and so do the tracked links into both files. Not fetched: atriostandard.com and its /docs, github.com/ori-atary, four img.shields.io badges, this repository's Actions page, badge and issues.
**Truth:** no untrue sentence found against the facts page, the release records and the signing records. Every old limitation is still there; the one on `/atrio` is added.

**Ran:** in an export without git: test_manual_numbers 30 passed, test_docs_release_true 3 passed; 19 tests that need git could not run there. The builder ran them in the worktree at this head: test_name_check 53, test_real_files 9, test_rename 271 passed.
**Not checked:** outside addresses, GitHub's own rendering, whether the website links to the two README anchors that are gone (`#persistence-the-compaction-role-optimisation`, `#how-work-flows`), the full suite.
