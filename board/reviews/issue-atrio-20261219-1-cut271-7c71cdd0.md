---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-cut271
head: 7c71cdd04a5e176f86a3f332eb4726b6fb7e5c6c
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-cut271 at 7c71cdd0

The one review of the v2.7.1 release cut. A fresh Sonnet reviewer, given the branch, the head, `docs/releases.md` step
2, the CEO's go on the badge and the Architect's wording; read with git and a detached worktree, removed after. The diff
touches README.md, docs/adopting.md, docs/facts.md, skills/atrio/RELEASE.md, tools/test_docs_release_true.py.

1. The cut: `version: 2.7.1` (the only `version:` line under `skills/`); the 2.7.1 section has the four parts step 2
   requires, names the two known defects as fixed in v2.7.2 with their records, and stands on v2.7's signature: from
   tag v2.7 to main, `skills/compaction-roleopt` and STANDARD.md change only a test file. Its four lanes match the four
   merges since v2.7; its test figure matches the lane file.
2. The badge: 938e1e0 touches README.md alone and adds the decision's line byte for byte; no later commit touches
   README.md.
3. The docs: facts.md keeps "**The standard:** v2.7", adds "Release v2.7.1 leaves its text unchanged.", v2.7 loses "the
   newest", v2.7.1 has its entry; adopting.md names v2.7.1. The test pins the standard's phrase to STANDARD.md's first
   line and the rest to RELEASE.md, failing on a wrong version both ways.
4. Public words: no machine path, model id or personal data.
5. Tests at the head: 36 passed (the docs test, the payload words, the adopt test).

**Minors (named, no round, per the CTO):**
A. RELEASE.md's sentence on the docs test ("the docs name the newest release and the standard as this file says") is
   loose: the standard's version comes from STANDARD.md.
B. None to fix: the 2.7.1 section sits above 2.7 and its "below" references are right.

Not checked: the full suite (the merge runs it); the install from a scratch clone (after the tag).
