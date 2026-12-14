---
brief: atrio-20261214-8
branch: issue/atrio-20261214-8-board
head: ad647442e4e0013ec9493983804881fce69cc382
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-8-board at ad647442

- **Brief:** `atrio-20261214-8`, lane W1 (the board templates and `/atrio`'s wiring). Class: standard.
- **Head read:** `ad647442e4e0013ec9493983804881fce69cc382`, on 6d2c445.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: PASS-WITH-MINORS.** Stage 1 passes; no Must-fix.

## What it checked
- **The templates** match the standard word for word where they claim to: §8's eleven headings, §14's four levels
  in order, §13 rule 6's six parts, and the five headings of `docs/architecture.md`.
- **`SKILL.md` §4 and §5** (copy, arm, upgrade) are unchanged, and the four tools `copy` writes are the same.
- **All changed files** stay inside `allowed_text`; no governing path, nothing private.

## Should fix (folded)
1. **`atrio_adopt.py:200-210`:** the step re-reads `records` by hand. `{"records":{"path":"../escaped"}}` wrote a
   board outside the project, and a malformed `records` fell back to `board/` silently. Fix: use `records_place`, stop
   on `ConfigError`, and run the same check on `--board`.
2. **`test_atrio_templates.py:187`:** the test reads the list it tests, so an empty `BOARD_FOLDERS` passed. Fix:
   hard-code the folders.
3. **`SKILL.md:114-115`:** the board step waits on an approved mapping, but step 6's page for the CEO never shows the
   table. Fix: put the table on that page.
4. **`atrio_adopt.py:200`:** it ignores `records.branch`, so the step wrote into the checkout. `SKILL.md` also has no
   mapping row for an existing front page: the drill made `CEO.md` beside an existing `BOARD.md`. Fix: a row for
   `BOARD.md`, and a stop when `records` names a branch.
5. **`templates/BACKLOG.md:4-5`:** it names a unit that `LOCAL.example.md` never defines. Fix: "tokens, unless the
   installation profile names another".
6. **`test_atrio_templates.py:147`:** a seventh part added to §13 rule 6 passed. Fix: assert the count both ways.

## Also folded (the TL)
- **The page name:** the CEO's page is `BOARD.md` by the recorded decision
  `board/decisions/2026-12-11-board-kit-shape.md`, not `CEO.md` (the TL's coordination error; W2's Must-fix 1).

## Nice to have
- **Folded, since almost free:**
  - a board folder that exists as a file ends in a STOP line, not a traceback;
  - `SKILL.md` and the page template are kept within 120 characters;
  - the page template keeps "with recommendations";
  - the `LOCAL.example.md` line moves out from under "leave this empty";
  - the boot step's wording no longer reads as "skip the check when the guard is not armed".
- **Filed:** the state template's title ("State of the cto").

## Evidence
- **Drills, the reviewer's own:**
  - mode B: `board/` with every record and `docs/architecture.md`;
  - mode A with records in `ops`: every existing file kept with the same sha1, and a second run wrote nothing.
- **Mutations:** 10 of 12 killed. The two missed are Should-fix 2 and 6.

## Tests
- `templates` 17, `adopt` 28, `skill_copy` 6, `governing` 397, the name check 53, `install` 95: `596 passed`.

## For the merge
- W2 merges first.
- The CEO's go names the commit where `SKILL.md` last changed after this fold.
