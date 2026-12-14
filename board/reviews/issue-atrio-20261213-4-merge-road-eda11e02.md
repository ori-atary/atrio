---
brief: atrio-20261213-4
branch: issue/atrio-20261213-4-merge-road
head: eda11e02cc0510ebab3e40e56d33f4b27c4beb28
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261213-4-merge-road at eda11e02

- **Brief:** `atrio-20261213-4`, lane M (run lock and board-only re-merge). Class: high-assurance.
- **Head read:** `eda11e02cc0510ebab3e40e56d33f4b27c4beb28` (base `4e5bd9c`).
- **Reviewer:** a fresh `atrio-reviewer` on Fable (the worker was Opus), 2026-12-14.
- **Verdict: PASS-WITH-MINORS.** Stage 1 (value, placement, class) passes. No Must-fix.

## Should fix
1. `tools/merge.py:191` (`tree_diff`) omits `--ignore-submodules=none`, which `raw_diff` passes. With a
   `.gitmodules` entry set to `ignore = all`, a gitlink pushed at `board/sub` or `tools/sub` during a run was merged
   again as "board only" (exit 0). Not reachable in this repository today, which has no `.gitmodules`. Fix: add the
   flag, and a test with a `.gitmodules` fixture.
2. `tools/test_merge.py:1586-1596`: the lock test kills a holder that owns a scratch worktree, and nothing removes the
   worktree, so every suite run leaves one `atrio-merge-*` folder in the temp folder. Fix: remove it at the end of the
   test.

## Nice to have
3. `tools/test_merge.py:1794-1810`: no test proves the per-commit walk. A mutant that checks only the net move passes
   all 14 re-merge tests. Add "code in, then out again" expecting exit 3. The head itself behaves correctly here.
4. `tools/merge.py:1446-1452`: between taking the lock and writing its own line, a refused second run is told the
   dead run's seat and start time. Write the line before the clean-up.
5. `tools/merge.py:1042`: any `OSError` from the lock call reads as busy (exit 5). Catch only the "held" errors.
6. `tools/merge.py:1113`: paths are compared with `abspath`, so a temp folder reached through a short name or a link
   can leave a dead worktree registered. Use `realpath` on both sides.

## Evidence (the reviewer's own fixtures, the tool as a subprocess, moves pushed from inside the suite)
- **Merged again (exit 0):** a board-only move (change, add, delete, an empty commit, a mode change), with the
  records re-read on the new base. The tree equals an independent `git merge-tree`.
- **Refused on the new base (exit 2):** a verdict withdrawn, doubled or turned FAIL; a board change that breaks a
  marked test.
- **Exit 3:**
  - code, in any order with board commits, and code in then out (net nothing);
  - docs, renames across `board/`, CEO-gated and governing paths under `board/`, an uppercase `BOARD/`, a non-ASCII
    name, a symbolic link, gitlinks without `ignore = all`;
  - three rebuilds and no fourth, with the lock held at every push.
- **The lock:**
  - a second run mid-suite gets exit 5 and names the seat and start time;
  - when the holder's whole process tree is killed, the next run warns and cleans up;
  - a dead line naming any folder not of the tool's shape removes nothing;
  - a second handle in the same process, or a child that outlives the holder, does not hold the lock.
- **Tests at the head:**
  - `tools/test_merge.py`: `286 passed, 3 skipped in 783.14s`;
  - `-m real_checkout`: `27 passed, 2687 deselected`;
  - mutations: 8 of 9 caught (the missed one is finding 3).

## Not checked
- The POSIX lock branch (read, not run).
- The full suite (the worker's `2711 passed, 3 skipped` taken as given).
- A kill during the re-merge or the push.
- The lock on the real repository with a live seat.
- Temp folders reached through short names or links.

## For the docs (the Architect's, not this lane)
`docs/merge-tool.md` lines 38, 81-87, 97-98, 193, 360-365, 380 and "The merge commit" section become untrue. Worth
adding: after killing a run, end its suite too, or the orphan suite runs beside the next one and its folder stays.
