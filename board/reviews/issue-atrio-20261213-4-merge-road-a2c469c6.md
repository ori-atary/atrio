---
brief: atrio-20261213-4
branch: issue/atrio-20261213-4-merge-road
head: a2c469c6c95e4e4ffbcb59ba437f4f5e11b80c2c
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261213-4-merge-road at a2c469c6

- **Brief:** `atrio-20261213-4`, lane M. Class: high-assurance.
- **Head read:** `a2c469c6c95e4e4ffbcb59ba437f4f5e11b80c2c`, one fold commit on `eda11e02` (its review:
  `issue-atrio-20261213-4-merge-road-eda11e02.md`).
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker is Opus), 2026-12-14, on the fold delta.
- **Verdict: PASS-WITH-MINORS.** Stage 1 is unchanged. No Must-fix, no Should-fix.

## The six findings of eda11e02
1. Resolved. In a real run, a gitlink pushed with `.gitmodules` `ignore = all` exits 3 at `board/sub` and
   `tools/sub` (eda11e02 merged both). The new test fails without the flag.
2. Resolved. The full file run left no new `atrio-merge-*` folder.
3. Resolved. A net-move-only mutant fails `test_any_other_move_keeps_exit_3[code-in-then-out]`.
4. Resolved. The old order fails the new test. A window of milliseconds remains.
5. Resolved. EIO, ENOSPC, EINVAL, EBADF, ENOLCK, EPERM and an error with no errno exit 1 ("cannot take the merge
   tool's run lock"). EACCES, EAGAIN and EDEADLOCK exit 5.
6. Resolved in the code: with the temp folder behind a junction, the dead worktree and folder are removed. Untested
   (N2).

## Nice to have (filed for the CTO in the brief's lanes.md, not folded)
- **N1, `tools/merge.py:1459-1464`:** the dead run's line is replaced before its clean-up. If `Scratch()` or
  `lock.write` raises, or the run is killed during the clean-up, the next run does not warn, and the first dead
  run's worktree and folder stay until pruned by hand. That needs two faults in a row.
- **N2, `tools/merge.py:1111-1112`, `1124`:** no test covers `realpath`; an `abspath` mutant passes all 17 lock tests.
- **Outside the delta, `tools/merge.py:1131`:** a crafted dead line whose `scratch` holds `\u0000` makes `rmtree` raise
  (exit 1, once). The same at eda11e02.

## Evidence
- **Merges again:** a board-only move during a real run, both bases named.
- **Removes nothing foreign:** ten odd dead lines.
- **The delta:** only the two files; no governing path, no dependency, nothing private, no `--status`, no parallel
  test process.
- **Tests at the head** (a clone outside the repository):
  - `tools/test_merge.py`: `290 passed, 3 skipped in 782.02s`;
  - `-m real_checkout`: `27 passed, 2691 deselected`;
  - the rest of `skills tools`: `2425 passed in 200.13s`;
  - mutants: 5 of 6 caught (the miss is N2).

## Not checked
- The POSIX lock branch (read, not run).
- 8.3 short names (a junction stood in for them).
- A kill during the re-merge or the push.
- The lock on the real repository with a live seat.

## For the docs (the Architect's)
- A lock call failing for a reason other than "held" exits 1.
- N1's limit.
