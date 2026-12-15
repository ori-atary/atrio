---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-record
head: 2eaf133c9308bea2e966d29f760305d993137fe1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-record at 2eaf133c

- **Brief:** `atrio-20261214-11`, the record lane. Class: standard (code: `tools/`, `skills/atrio/tools/`).
- **Head read:** `2eaf133c9308bea2e966d29f760305d993137fe1`, one commit after c2b022cc
  (`issue-atrio-20261214-11-record-c2b022cc.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Opus, 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
- It closes the hole where an id cut short at a dash passed, for brief, lane and consult names (`_named_by`). A
  title's id now ends at `:`, a space or the line end.
- It adds tests for three edges of the placeholder rule.
- `--caps` falls back to a root `BOARD.md`.

**Stage 1:** pass.

## The folds
All three work:
- `B-7` in `B-7-export.md` passes, `B` there fails, and `t-20261201` in `t-20261201-1.md` fails;
- the same holds for lane folders and consults;
- ids with regex characters work.

## Must fix
None.

## Should fix (filed for the CTO's backlog; tests only, no defect today)
1. **`tools/atrio_check.py:676-677`:** the rule "a name in the id's shape is compared exactly" has no test, so two
   mutations survive. Smallest fix: assert that `foo` fails in `foo-bar-20261201-1.md`, and that `t-20261201-1-x`
   passes in `t-20261201-1-x-y.md`.
2. **`tools/test_atrio_check.py:1241`:** the lookbehind's `-` and `=` are not reached by any test. Smallest fix: add
   `x <y -> z` and `a <b => c` as honest prose.

## Nice to have
- **`:870`:** `consult-atrio-20261299-2.md` now fails for its id, though no real record is affected.
- **`:780`:** the message "(or its start)" reads wrong for `B-7` in `B-7-2.md`.

## Evidence
- **Mutations:** 19, of which 15 are caught; the 4 survivors are Should-fix 1 and 2.
- **`--caps`:** byte-equal with c2b022cc and e4eb1f2 in plain mode B, with:
  - a board page;
  - neither page;
  - both pages;
  - no board folder;
  - the real tree.
  It changes only where a root page exists and no board page does. The other modes are byte-equal.
- **Records:** all 270 under `board/` and `docs/consults/` give identical results (72 hold at both heads).
- **With lane T overlaid** (0168c392): every filled form holds. 54 of 55 left placeholders fail; the one that
  passes is inside a code span, by design.
- **Text:** the copy is byte-equal, and both copies are ASCII.

## Tests
`test_atrio_check.py`, `test_atrio_governing.py`, `test_merge_config.py` and `test_skill_copy.py`: `589 passed`.
The worker's full suite at the head: `3076 passed, 3 skipped`.

## Not checked
- The full suite.
- A live run.
- A root page under a non-default records folder.
