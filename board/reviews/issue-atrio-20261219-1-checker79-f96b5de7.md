---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-checker79
head: f96b5de7ecfe75c8877da2e80056ef8aa0524db8
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-checker79 at f96b5de7

The fresh review of atrio PR 10 (backlog items 79, 84 and 117, `tools/atrio_check.py` and its copy), base 05a5560.
Reviewer: claude-opus-5-6, high effort, about 67k tokens of context.

**Verdict: PASS-WITH-MINORS.** Must fix: none. Stage 1 passes: it does what the three items ask, in the right files;
class code; no gated or governing path, no new dependency.

**Should fix (the TL takes it into one fix round before the merge: it opens a silent pass):**
1. `tools/atrio_check.py` lines 1332-1337 and 1343, and the copy: the first refresh line that matches after Markdown is
   stripped wins, so a marked-up line above the real one hides it, and a stale board that failed before now passes.
   Reproduced with the newest decision of 2026-12-17 and the real line `Refreshed: 2026-12-10 08:00 local.`: the base
   says STALE, the head passes, when one of these stands above it:
   - `> Refreshed: 2026-12-20 08:00`
   - `- Refreshed: 2026-12-20 08:00 local, planned`
   - `- Refreshed: 2099-12-31 23:59` inside a fence
   - an example in double backticks (`CODED_LABEL`, line 1237, knows single ones only)

   A quoted newer date above the real one under `## Refresh time` does the same. Fix: look for a plain line first, with
   the base's patterns on the raw text, and use the stripped reading only when there is none, for both forms, with a
   test row for each case. This repository's own board has no such line.

**Nice to have:** `docs/atrio-check.md` lines 192-193 ("read like any other") is true at this head; the claim that it was
so before holds only for a plain line in a fence. The fix above settles it.

**Checked:** 489 records and one `--board` run, base against head: no difference in exit code or output; the two copies
are byte-equal; the template's line fills in, and an unfilled one fails; f96b5de alone is one doc sentence and two test
rows, no code; 35 of the new tests fail on the base code; two rules removed by hand make their four tests fail.

**Not checked:** the three touched test files in full at the head (no result when the review ended); the full suite; the
PR's own claims; a live hook run of `--board`.
