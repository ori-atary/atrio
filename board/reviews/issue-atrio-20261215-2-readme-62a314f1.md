---
brief: atrio-20261215-2
branch: issue/atrio-20261215-2-readme
head: 62a314f189f69da8901e956f3fb16707c4a95624
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261215-2-readme at 62a314f1

- **Brief:** `atrio-20261215-2`. Class: standard. `README.md` merges on the CEO's go (the brief, item 7), and
  `CLAUDE.md` is CEO-gated. Both last changed at this head.
- **Head read:** `62a314f189f69da8901e956f3fb16707c4a95624`. A delta from `7b33d69a`
  (`issue-atrio-20261215-2-readme-7b33d69a.md`): the CEO's picks (`board/decisions/2026-12-15-readme-picks.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Opus, 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
It folds the CEO's picks into `README.md`, `CLAUDE.md` and the lane report, and changes nothing else:
1. **C1 to C9:** option A, word for word as the report gives it, and each true against its source (STANDARD L152,
   L295 and L314; `docs/facts.md` L73-86 and L116).
2. **C10, C11 and C12:** unchanged.
3. **Claim row 43:** cites the CEO's P4 (`2026-12-13-launch-2027-and-platforms.md`) and reads "true".
4. **README L80-81:** ", where `/atrio` can arm them".
5. **The Details line:** one link added, to `docs/facts.md#limitations`.
6. **`CLAUDE.md`:** only L6 changed.
- **Also:** a section 3a in the lane report records the fold.

## Must fix
None.

## Should fix
None.

## Nice to have
1. **`CLAUDE.md` L6-7:** the subject is now two files, but the next words still say "Read it at session start and
   weigh work against it". The fix, "them", changes words the pick froze: **for the CEO**, through the CTO.

## Evidence
- **The diff:** `git diff 7b33d69a 62a314f1`, three files.
- **The anchor:** `## Limitations` is at `docs/facts.md` L96 on main and on the branch. The README rendered on GitHub
  at the branch links it, and the rendered page has the anchor.
- **Merging onto main:** `git merge-tree` of main (48db214c) with the head is clean.
- No machine path, personal data or governing path.

## Tests
On the merged tree:
- `test_atrio_templates.py` and `rename/test_real_files.py`: 31 passed;
- `test_atrio_guard.py`: 1204 passed;
- `test_merge.py`: 290 passed, 3 skipped.
The worker's full suite at the head: `2987 passed, 3 skipped`.

## Not checked
- The README on github.com after the merge.
- The full suite on the merged tree (the merge tool runs it).
