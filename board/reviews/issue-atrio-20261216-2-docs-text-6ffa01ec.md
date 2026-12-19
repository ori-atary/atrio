---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs-text
head: 6ffa01ec69138832d1ed1d41471107f45a1426dd
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
<!-- ceo_only held text until 2026-12-19; the merge tool reads only [] or must-fix numbers. Its content stands: README.md
and docs/vision.md need the CEO's go, with the manual, naming R7; that go is board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md. -->

# Review: issue/atrio-20261216-2-docs-text at 6ffa01ec

Lane Docs-Text of v2.7: the last narrow cold read and delta review after fold round 2 (the branch rebased onto main,
which holds the Architect's manual folds at 2905e7c; E3's new wording; one blank line). A fresh Opus reviewer; the TL
recorded it from the reviewer's own result. Merge base 1b461d1. This verdict does not stand in for the CEO's go.

## Items
1. **`docs/manual.md:41-42`** (the numbers' sources): true now. Versions and the context plan's numbers come from
   `docs/facts.md`; the 6, 8 and 15 question budgets (+2 for a team) from `skills/atrio/SKILL.md:330-336`; the page of
   about 60 lines from STANDARD §13 rule 6; 200,000 tokens, about an hour and 55 minutes from `docs/harness-facts.md`
   rows 100-101, which part 8 names under "More" (:231-232).
2. **`docs/manual.md:214-218`** (gates 1 and 6): match STANDARD §8 and `roleopt_gauge.py` (gate 1 once per record, a
   second stop let through and logged; gate 6 refuses `booted` until the steps are on record and asks for the
   check-in once; every gate fails open).
3. **`docs/manual.md:135-137`** (the pointer into `docs/adopting.md`): true (`adopting.md:34-35`, `:154-155`).
4. **`skills/atrio/LOCAL.example.md:62-63`** (E3): word for word as the wording page; the claim holds
   (`tools/test_atrio_guard_forms.py` 577 passed, among them the public example's test).
5. **`README.md:132-138`**: lead-in and `alt` match R7 word for word.
6. **`docs/vision.md:134-135`**: one blank line before "## The organisation".
7. **No regressions** against 1ce3338: README, `docs/atrio-check.md` and `docs/diagrams/*` identical; vision differs
   by the blank line only, `LOCAL.example.md` by E3 only. No governing path; no machine path in the messages.

## Must fix
None.

## Should fix
None.

## Nice to have
- `docs/manual.md:214` (on main): "each one once" reads against :216 (`booted` is refused each time until its steps
  are on record); "each block of a turn's end once" would be tighter. The Architect's.
- `docs/vision.md:339-340`, `:342-343`: double blank lines around the lifecycle image, also on main.

## Not checked
A live session; the full suite; a clean merge onto today's main (the merge's required check does it); the svgs
themselves.

**Verdict:** PASS, at `6ffa01ec69138832d1ed1d41471107f45a1426dd`.
