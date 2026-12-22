---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-tidybranch87
head: db912a86f3e2905f56dad0992a152acef8ad3432
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4]
ceo_only: []
---
# Review: issue/atrio-20261222-6-tidybranch87 at db912a86 (pull request 11, item 87)

Reviewer: a fresh Opus 5.6 agent, about 112k tokens of context, no compaction. Its answer, word for word:

**Verdict: FAIL.** There are four Must-fixes. All four are in the worktree removal; the origin and local-ref deletes held up.

**Head read:** db912a86f3e2905f56dad0992a152acef8ad3432. The branch is still at it. I judged the whole difference from ea927bb3854523252d15fe3922c9124b2e7d7cc8.

**What this change does:** once a merge has landed, or on a re-run that finds it landed, the tool deletes the merged branch on origin, its worktree under `.worktrees/` and its local ref. Anything it cannot delete becomes a warning. A `--local-branch` merge skips origin.

**Stage 1:** pass. Item 87 asks for it, the merge tool is the right place, and high-assurance is the right class.

**Load judged:** Windows, about 35 linked worktrees, several role windows using Git Bash, and commits landing during a run.

## Must fix

Lines are in `tools/merge.py`; the copy needs the same changes. The common cause is that plain `git worktree remove` is trusted to be safe. It ignores everything git ignores, and it deletes through junctions.

1. **`:1497` (check missing in `_keeps_worktree`, `:1427`): files outside the worktree are deleted through a junction.**
   - **Failure:** the lane holds an ignored directory junction to a shared folder, as a dependency folder can be. The removal empties the target folder.
   - **Shown:** a whole command-line merge run exited 0, printed "removed the worktree", and left the target empty. Plain `git worktree remove` does the same without the tool.
   - **Fix:** before the rename, walk the folder without following links. Keep the worktree if it holds a junction (`st_reparse_tag` is a mount point). Add a test.
   - **If skipped:** data that was never part of the lane is lost. This also breaks convention 11.

2. **`:1497`, same missing check: another lane's worktree nested inside this one is deleted, even when dirty and locked.**
   - **Failure:** someone runs `git worktree add .worktrees/other` from inside a lane. `.worktrees/` is ignored, so `git status` shows the outer lane as clean.
   - **Shown:** the nested worktree's uncommitted edit and untracked file were lost, with and without `git worktree lock`, and also in the whole merge run. The only trace was "1 ignored files or folders went with it: .worktrees/".
   - **Fix:** keep the worktree if any other path in `git worktree list` lies under it. The walk from finding 1 can also keep it for any nested `.git`; an ignored nested clone was deleted too. Add a test.
   - **If skipped:** another lane's unfinished work is lost.

3. **`:1452`, `:1460`: a worktree with Git Bash sitting in it is judged free and deleted.** The earlier M3 is only partly closed.
   - **Failure:** Windows allows the rename when the only holder of the folder is a Git Bash shell, or a watcher handle on the folder's top level.
   - **Shown:** I tried a shell started in the lane, a shell that used `cd` into it, the Git Bash wrapper, and a shell running `sleep`. Each time the whole folder, an ignored result file and the local branch went.
   - **What is detected:** native Python in the folder or a subfolder, a shell in a subfolder, and any open file, even one opened with delete sharing.
   - **Why the tests miss it:** `tools/test_merge_branch_tidy.py:473` uses only native Python. The page's claim at `docs/merge-tool.md:599` is false for this shell.
   - **Fix:** on Windows, also open the folder with `CreateFileW`, sharing nothing. In my check that was refused (error 32) with the shell inside, and worked before and after. Add a Git Bash test.
   - **Outside Windows (your open point 1):** by reading, nothing in use is detected, so ensure 2 is unmet there too. A sentence on the page does not accept that limit. Either keep the worktree there, or you narrow ensure 2 with a dated line, plus the waiver §6 asks for.
   - **If skipped:** a live session loses its folder and its ignored results.

4. **`:1440`: an edit hidden by assume-unchanged or skip-worktree is deleted (your open point 2).**
   - **Shown:** the edit was lost with each flag, and the tool reported a normal removal.
   - **Likelihood:** the lowest of the four, but ensure 2 says nothing changed is ever deleted.
   - **Fix:** keep the worktree if `git ls-files -v` shows a lower-case tag, or an `S` entry whose file exists. Add a test.
   - **If skipped:** a deliberate local edit disappears without a word.

**How likely today:** a read-only scan of the live `.worktrees/` found no junctions, no nested repositories and no such flags. Findings 1, 2 and 4 are therefore not waiting to happen tonight. Finding 3 needs only an open shell.

## Should fix

- **S1, `docs/merge-tool.md:605`:** the page gives "a read-only file" as a reason for a partial removal. In my check, read-only files, tracked and ignored, were deleted normally. A path that is too long did cause a partial removal, so name that instead. If skipped, the page is untrue on ensure 5.

## Notes

- **N1, `:1464`:** the rename back has no retry. 150 renames and back on a folder of this repository's size gave no failure, so I ask for nothing.
- **N2, open point 3:** delete sharing on a file is detected. What stays open is the top-level handle in finding 3, and the short gap between the test and the removal.
- **N3, open point 4:** the test file passes at this head. The full suite is left to the merge run.

## The earlier review's findings

I undid each fix in a scratch copy, and at least one new test failed every time.

| Earlier finding | State at this head |
|---|---|
| M1, worktrees elsewhere | closed |
| M2, origin step after `--local-branch` | closed on all three paths |
| M3, worktree in use | **partly closed**, see finding 3 |
| M4, tags | closed |
| M5, page and race test | race test closed; page still wrong at `:599` and `:605` |
| S1, letter case | closed |
| S2, worktree moved by hand | closed |

## Contract

1. **Met.** All three deletes are tied to the merged head; the tests and the removed-old-value fault show it.
2. **Not met:** findings 1 to 4. No committed work was lost in any check.
3. **Met.** By reading, git and OS errors in the tidy-up become warnings and the merge's exit code is kept. The refusal, rejected-push and injected-failure tests pass.
4. **Met.** The `--local-branch` tests pass, and three injected faults were caught.
5. **Not met.** The copies are identical (same git blob), but the page is false at `:599` and `:605`, and findings 1 to 4 have no tests.
6. **Not met as worded.** A worktree elsewhere is kept with its branch, with a test. But "only the lane's own worktree is removed" fails through findings 1 and 2.
7. **Met.** The origin step is skipped whole, on a re-run without the option too.

- **Invariants:** convention 11 is not met, through findings 1 and 2. No governing path, new dependency, machine path or secret is in the diff or the commit messages.
- **Contract changes:** ensures 6 and 7 were added on 2026-12-22 at 19:24 UTC by the Team lead from the Architect's ruling; explained.

## Evidence

- `tools/test_merge_branch_tidy.py` on an export of the head: `49 passed in 302.18s (0:05:02)`.
- My own checks: 19 single cases, one whole merge run, one control with plain git, the exclusive-open check and the rename loop. All ran in throwaway repositories with a local bare origin; I have removed them.
- Injected faults: nine of nine caught.

**Assumed**
- The lane's worker has ended before the merge run, as convention 11 says. Finding 3 is about any other shell left in the folder.

**Not checked**
- The other merge tests and the full suite, as you asked.
- Anything outside Windows; that part of finding 3 is by reading.
- GitHub itself: how it shows a pull request whose branch is deleted right after the push, and what happens to pull requests based on that branch.
- The merge with today's `main`; I took your word that only `board/` and `docs/consults/` moved.
- Live tests.
