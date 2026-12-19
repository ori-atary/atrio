---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs-tie
head: ad8a714659e8803994e119463b569fd9db30357e
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-docs-tie at ad8a7146

Lane Docs-Text of v2.7, its code branch, standard class: the delta review of fix round 1 (`69dc046..ad8a714`),
answering record `...-docs-tie-69dc0467.md`. A fresh Opus reviewer; the TL recorded it from the reviewer's own result.

## Items
1. **Should-fix 1, closed.** `skills/compaction-roleopt/test_manual_numbers.py` gains six cases, each reading its
   value from STANDARD.md (the version, the 1,000,000-token window, 1.5x, "at most half", "about 60 lines", "55
   minutes") and finding it in the manual, and one test that the manual's 200,000-token window is below the gauge's
   `FLOOR_SETTING`.
2. **Nice 1, closed.** The file skips itself when `install.py` is not beside `skills/`.
3. **Nice 3, mostly closed.** The `--board` help is reordered, wrapped and true for every case it names; see nice 1.

## Must fix
None.

## Should fix
None.

## Nice to have
1. The help's STALE clause does not name every case (`tools/atrio_check.py:39-41`, and the copy): any word after the
   clock other than `local` is read as a zone (`_zone_in`, `:1249`), so `08:30 after review` reports zone " after".
   One phrase fixes it: "any word after the clock but `local` (a zone such as `Z`, `UTC`, `+02:00`, or other text)".

## Outside this diff
In a skills-only copy, `skills/compaction-roleopt/test_roleopt_named_seats.py::test_the_repository_config_stays_off`
fails (1 failed, 447 passed, 21 skipped); it likely reads the repository's own config, which an installed copy lacks.
Not confirmed.

## Not checked
The full suite; the cause of the out-of-diff failure; the manual's other numbers outside the list (for example the
example tag `v2.7` at `docs/manual.md:57`).

## Evidence
- Targeted at the head, in an export: `test_manual_numbers.py`, `tools/test_atrio_check_board.py`,
  `tools/test_skill_copy.py`: 179 passed.
- Mutations, one fresh copy each: each of the six STANDARD values and each of the seven manual values fails exactly
  its case (1 failed, 28 passed); `FLOOR_SETTING = 150_000` gives 6 failed, among them the small-window test.
- The skip: a skills-only copy and a full copy without `install.py` each give 1 skipped.
- `_refresh_of` on 16 sample lines matches the help except nice 1; the `items:` clause matches `board_faults`; the
  two `atrio_check.py` copies are byte-identical.
- ASCII; no machine path, personal data or secret; no dependency; no governing path; lines within 118.

**Verdict:** PASS-WITH-MINORS, at `ad8a714659e8803994e119463b569fd9db30357e`.
