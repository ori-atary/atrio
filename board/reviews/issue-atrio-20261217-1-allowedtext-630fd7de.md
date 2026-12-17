---
brief: atrio-20261217-1
branch: issue/atrio-20261217-1-allowedtext
head: 630fd7de677dcc22e4e86d018d6103f3e3aa8032
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261217-1-allowedtext at 630fd7de

A fresh Opus reviewer's result, recorded by the TL. Class: fast. The worker was on Sonnet.

**What this change does.** It changes one test, `test_allowed_text_is_the_rulings_set` in
`tools/test_atrio_governing.py` (lines 476-486), by +7 and -1 lines. The test now expects the eleven characters of the
CEO's ruling of 2026-12-17 in `allowed_text.chars`, instead of the old six. It also checks that the five new characters
are allowed, and that eight characters next to them stay refused: U+00B6, U+00B8, U+2501, U+2503, U+2513, U+2515,
U+251B and U+251D. With the test matching the config again, the suite on `main` goes green and merges can run.

**Read.** STANDARD §5 and §6, the brief, the CEO's decision file, and the head (`git show`, and `git diff --stat`
against 1821d1c and `main...head`: one file, one commit). Also the whole text-check section of the test module
(`_allowed()`, `_governed_files`), `.claude/atrio.json` at the head, `tools/merge.py` (`allowed_text`,
`disallowed_characters`, `ALLOWED_TEXT_DEFAULT`; identical to `skills/atrio/tools/merge.py`),
`docs/merge-tool.md` lines 325-345, and every mention of `allowed_text` in the repository.

**Stage 1 (value and placement):** pass. The change makes the one test the brief names match the CEO's recorded
ruling, which unblocks every merge. It touches no other file: no config, no merge tool, no guard, no other test and no
governing path. The fast class fits.

**Stage 2 (the code):** pass. The sorted lists must be equal, so the test fails on an added character, a dropped one,
a duplicate, a lowercase or six-digit spelling, or a swapped neighbour. With the exact range check and
`cr_before_lf`, that pins the whole allowed set. Every new character has at least one neighbour checked, the DoD's
examples U+2501 and U+00B8 included. The commit holds no personal data, machine path or secret, and adds no
dependency.

## Must fix
None.

## Should fix
None.

## Nice to have
1. **The neighbour checks add nothing beyond the exact-list check** (`tools/test_atrio_governing.py:484-486`). They
   test the set the test builds itself with `_allowed()`, not the merge tool's view. Once the list matches, they
   cannot fail on their own, so they meet the DoD as written but do not show that the merge tool refuses a neighbour.
   The smallest fix: also assert that `merge.disallowed_characters(chr(n), merge.allowed_text(CONFIG))` is non-empty
   for each neighbour (the module already imports `merge`). The cost of leaving it is low. The reviewer ran that check
   against the real tool, and it holds today.
2. **`docs/merge-tool.md:332-339` is now out of date.** 1821d1c caused this, not this branch. The page still gives
   the config as the six old characters, and says the built-in default (`ALLOWED_TEXT_DEFAULT`, `tools/merge.py:91`)
   "is exactly that set", which stopped being true when the config went to eleven. This branch may not touch the page,
   so it goes to the Architect and the backlog.

## Evidence
- **The changed module, in a detached worktree at the head** (`git rev-parse HEAD` printed the head above):
  `397 passed in 4.52s`.
- **Config edits in a copy outside the repository, running only this test:** with no edit, `1 passed`. Each of
  these gave `1 failed`:
  - add `2501`;
  - remove `2514`;
  - go back to the old six;
  - `00B7` twice;
  - `00b7` in lowercase;
  - `002500`;
  - `251D` in place of `251C`;
  - widen the range to `0020-00B8`;
  - add the range `2500-257F`.
- **The real merge tool, given the head's config:**
  - none of the five new characters is refused;
  - none of the ten characters directly above or below them is allowed;
  - its non-ASCII set is exactly 0xA7, 0xB7, 0x2026, 0x2192, 0x2260, 0x2500, 0x2502, 0x2514 and 0x251C;
  - it finds 0 refused characters in `README.md` and in `docs/vision.md`.
- **The worker's full suites:** before the fix, `1 failed, 3101 passed, 3 skipped` (the one test); on the head,
  `3102 passed, 3 skipped in 1481.24s`.
- **The merge onto main is clean:** `git merge-tree --write-tree main 630fd7de`. No commit on `main` after 1821d1c
  touches the test file or the config. The reviewer's worktree was removed.

**Not checked.** The full suite was not re-run by the reviewer. The merge tool was not run end to end on a real
merge.

**Verdict:** PASS-WITH-MINORS, at `630fd7de677dcc22e4e86d018d6103f3e3aa8032`.
