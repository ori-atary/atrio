---
brief: atrio-20261214-8
branch: issue/atrio-20261214-8-board
head: 4b181d31f6cd21defacde9ee9f21f231ef6b6822
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-8-board at 4b181d31

- **Brief:** `atrio-20261214-8`, lane W1. Class: standard.
- **Head read:** `4b181d31f6cd21defacde9ee9f21f231ef6b6822`, on `ad647442` (its review:
  `issue-atrio-20261214-8-board-ad647442.md`). `SKILL.md` last changed here.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: PASS-WITH-MINORS.** No Must-fix.

## The folded items: all resolved
- **The board place:** read through `records_place`. It stops on `../escaped`, an absolute path, a malformed
  `records`, an unparseable config, a records branch, and a board folder that is a file. Each fix fails its test when
  undone.
- **The tests:** the folders are hard-coded, and §13 rule 6's count is checked both ways.
- **`SKILL.md`:**
  - step 6's page lists the mapping, which has a row for an existing `BOARD.md`;
  - the boot check runs either way;
  - lines are within 120 characters, inside the allowed text;
  - §4 to §6 are identical to main;
  - the mapping as a bullet list stays clear for the CEO.
- **`BOARD.md` everywhere:** no `CEO.md` is left, and it matches W2's `PAGE_NAME`.
- **The Nice-to-have items:** all present.

## Should fix (folded, code only, so the CEO's go still names this head)
- **`atrio_adopt.py:226-238`:** with a front page at the project root (`/BOARD.md`) and records in `ops`, the step
  writes `ops/BOARD.md` beside it: a second front door, against `SKILL.md:101`. Fix: a STOP line when a root
  `BOARD.md` exists and `<board>/BOARD.md` does not, with a test.

## Nice to have (folded, since almost free)
- **`test_atrio_templates.py:150`:** assert the exact heading text, so dropping "with recommendations" fails.
- **`atrio_adopt.py:200`:** the unused `skill` parameter.

## Evidence (the reviewer's own drills)
- **Mode B:** the full board and `docs/architecture.md`; a second run wrote nothing.
- **Mode A** (`ops`, with an existing `BOARD.md`, queue, roadmap, architecture page and a decision): every existing
  file was kept with the same sha1, and only the missing records were written.
- **Mutations:** 10 of 12 killed. The two missed are covered by the folds above.

## Tests
- templates 21, adopt 28, skill_copy 6, governing 397, the name check 53, install 95: `600 passed`.
