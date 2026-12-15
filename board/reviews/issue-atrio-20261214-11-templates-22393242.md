---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-templates
head: 223932424532feeb949f09be2b90c752edae20a3
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-templates at 22393242

- **Brief:** `atrio-20261214-11`, lane T. Class: standard. `SKILL.md` is CEO-gated; it last changed at this head.
- **Head read:** `223932424532feeb949f09be2b90c752edae20a3`, a delta from `e66f476f`
  (`issue-atrio-20261214-11-templates-e66f476f.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Opus, 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
- A project with a board but no role skill now takes mode A (F1).
- The board step keeps a root `BOARD.md` (F2), and appends the seats ignore rule to `.gitignore` (F6).
- Mode A writes the project profile (F4).
- The tie tests fail instead of skipping.
- `RELEASE.md`'s 2.5 line is now true.

## The folds
All six are done:
- F1 at `SKILL.md:60`;
- F2 at `atrio_adopt.py:246-267`, with `SKILL.md:101-103`;
- F4 at `SKILL.md:142-145`;
- F6 at `atrio_adopt.py:297-318`, with `SKILL.md:203`;
- Should-fix 1: 11 tie tests fail at the bare head, and none skip;
- `RELEASE.md:103`.
Ten mutations of F2's and F6's code are each caught.

## Must fix
None.

## Should fix (all folded: mode A is the first adopter's path)
1. **`SKILL.md:136`, mode A step 7.4,** says role skills are "rewritten". After F1, a board-only project takes mode
   A, and nothing writes its missing role skills or agent definitions, so §4's gate fails.
2. **`SKILL.md:136` against `:142`:** the profile is written at step 7.6, while steps 7.3 and 7.4 draft from it.
3. **Brief placeholders that pass `--record`:** `<fact>`, `<what>` and `<id>` in a code span
   (`templates/brief.md:16-20`, `:19`, `:39`). They are single words, which the check's rule (`atrio_check.py`
   636-646) does not flag.
4. **Text made untrue:**
   - `RELEASE.md:79-80`, "keeps every file", while `.gitignore` gains a line;
   - `docs/adopting-existing-roles.md:8` and `:105-107`, for the Architect.

## Nice to have
- **`atrio_adopt.py:308`:** a rule with leading spaces counts as present, but git does not ignore it. **Folded.**
- **A `.gitignore` symlink:** the line is appended to its target, which may lie outside the project. Refuse it.
- **§13 rule 7:** list an uncapped root page.

## Evidence
- **F6:**
  - CRLF, no final newline, an empty file and no file: the rule is appended once;
  - the rule already present in its three forms: kept;
  - a second run writes nothing;
  - `.gitignore` as a folder: a clear stop, after the board files.
- **F2:** a root `BOARD.md` in CRLF, with an `ops/` board: kept, every sha1 unchanged, no second page, and a
  second run writes nothing.
- **The neighbours overlaid** (S at e73d5850, the record lane at c2b022cc): every filled form exits 0, and each
  lane, consult and review placeholder left in exits 1. The brief's exceptions are Should-fix 3.

## Tests
- The four named files, with the overlay: `475 passed`, none skipped.

## Not checked
- A real symlink (no privilege on this machine).
- The full suite.
- A live run.
