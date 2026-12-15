---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-templates
head: e66f476f28a29bb00b19548a046bf6f36b2ad5df
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-templates at e66f476f

- **Brief:** `atrio-20261214-11`, lane T. Class: standard. `SKILL.md` is CEO-gated; at this head it last changed at
  5609bdc9.
- **Head read:** `e66f476f28a29bb00b19548a046bf6f36b2ad5df`.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
- Four forms (`brief.md`, `lanes.md`, `consult.md`, `review.md`), written by `atrio_adopt.py board` to
  `<board>/templates/`.
- Four mode A mapping rows and a mode B line in `SKILL.md`.
- `RELEASE.md` at version 2.6, with a Release 2.6 section.
- 17 tests.

**Stage 1:** pass. The forms go only to `<board>/templates/`, never into the folders the merge tool reads.

## Fidelity
- `consult.md` and `review.md` are identical to consult -12.
- `brief.md` is consult -10 plus `kind: brief` and -12's acceptance block. `lanes.md` is -10 plus -12's two blocks.
- The worker's three note lines are clear, and leaving one in a filled record fails `--record`.
- The review header has the keys `merge.read_verdict` parses.

## Against the neighbours
The reviewer overlaid S at e73d585 and the record lane at c854e719.
- `test_atrio_templates.py`: 39 passed, 0 skipped (28 passed, 11 skipped at the plain head).
- Filled forms exit 0 under both copies of the check; a planted gap in each exits 1.

## Must fix
None.

## Should fix
1. **`skills/atrio/test_atrio_templates.py:285, 408, 476`:** the tie tests skip when a name is missing. A renamed
   section or constant turns five tests into skips, and the suite stays green. Fix: fail instead of skip, once S and
   the record lane are on main. **Folded.**
2. **In the record lane's code (`tools/atrio_check.py`), not this head:**
   - the placeholder pattern (:554) misses wrapped placeholders and ones starting with `§` or a quote mark;
   - the acceptance block (:706) is never checked for placeholders;
   - `_decisions` (:694) reads a placeholder as "None".
   A brief left with its Decisions placeholder exits 0. **Folded in the record lane.**
3. **`skills/atrio/templates/lanes.md:18-19`:** one sentence beyond the fixed consult ("A merged lane's line names the
   docs..."). It agrees with S's §4 step 5. **For the CTO.**

## Nice to have
- **`RELEASE.md:103`:** the 2.5 section still says it reached you as a numbered release, though it was never tagged.
  **Folded.**
- **`SKILL.md:125`:** say that a header added to an old verdict file takes its values from that review's own text.
- **No test reads `SKILL.md`:** a broken mapping row passes the suite.

## Evidence
- **Mode B drill:** the four forms under `board/templates/`, byte-equal to the committed files. `reviews/` and
  `decisions/` hold only `.gitkeep`.
- **Mode A drill:** no existing file changed (same sha1), only the six missing files were written, and a second run
  wrote nothing.
- **`RELEASE.md`:** true against `git log` (the -8 merges a289abd and 205d6db) and against S's text.
- **Docs made untrue:** `docs/releases.md:9-10` and `docs/adopting.md:169`, for the Architect.

## Tests
- The six named files: 590 passed, 11 skipped; with the overlay, 601 passed.
- Mutations caught:
  - a dropped part in each form;
  - three header changes;
  - a form dropped from the list;
  - `review.md` pointed into `reviews/`.

## Not checked
- The full suite (the merge runs it).
- The record lane's own tests on the overlay.
- Any live `/atrio` run.
