---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-templates28
head: e384ed8cec96114c4553e91fa34c6c7fd57f2334
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-templates28 at e384ed8c

The first review of lane Templates28 (2.8's templates), against its contract. Base 541f935, one commit, four files. Reviewer: a
fresh Opus 5.6 agent, high effort, about 97k tokens of context, no compaction in its transcript. **The TL cut it short at its
own hand-over,** so one part of the evidence is by reading only (ensures 4).

**What this change does.** The brief form gets a Requires part, numbered ensures and a Reporting line; the lane file a Contract
block per lane; the review record a Contract part and two lists. Tests tie the words to the standard. No tool changes.

**Stage 1: pass.**

## Contract
- **Met:** 1 (as changed), 2, 3, 6; 5 for what was run (the board check was not).
- **4: met by reading only:** each tie asserts its phrase on both sides; none was tried by changing a phrase.
- **Changes since the lane opened:** one, to ensures 1, by the TL, dated and explained.
- **Invariants:** convention 14 holds by reading; nothing personal, no machine path, no repository name in the templates.

## Must fix
None.

## Should fix
1. `skills/atrio/templates/brief.md` 23-24: a Requires part written as a list is refused, with an error that names Grounding. Fix: "named in
   one sentence, not a list, with no mark in brackets (§4 step 1)".
2. `skills/atrio/templates/lanes.md` 38: the report never asks for what is assumed or not checked, which STANDARD §4 step 8 has the CTO
   accept on. Fix, inside the same line: "- **Not done:** <and why. Then what is assumed and what was not checked (§4 step 8).>"

## Nice to have
1. `test_the_brief_holds_its_requires_its_ensures_and_its_reporting`: tie "numbered items, each a check someone can run or read".
2. Backlog, a tool change: the record check does not know Requires, Reporting, Contract or Assumed, so an emptied one passes.

## Evidence
133 passed in the two template test files, on an export of the head. Five filled forms of a made-up project gave no faults on base
and head; the merge tool's reader read a PASS and a FAIL record right; every part refused when emptied on the base is still
refused on the head; no older test looks weakened, by reading.

**Not checked:** whether each new tie fails when a phrase changes; the `--record` command line from end to end; the board check; a
lane file with an unfilled hint; the templates against lane A's items 24 to 31 in their final words; the full suite,
`tools/test_merge.py`, `tools/test_atrio_check.py`, the guard's tests.
