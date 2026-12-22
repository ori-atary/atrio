---
brief: atrio-20261222-6
branch: issue/duet-87-merge-deletes-branch
head: fc7f99432e5a1bdf829b62a1631743814c668e21
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5]
ceo_only: []
---
# Review: issue/duet-87-merge-deletes-branch at fc7f9943 (pull request 11, item 87)

Reviewer: a fresh Opus 5.6 agent, about 99k tokens of context, no compaction. Its answer, word for word but for a folder's name:

**Verdict: FAIL.** Five Must-fix. I did not test the merge with `main`: the guard refused it (rule I4) and I did not work around it. Points about the merged result come from reading both sides.

**What this change does:** after a merge lands, or on a re-run that finds it landed, the tool deletes the branch on origin, its worktrees and its local ref. Failures are warnings.

**Stage 1:** pass. Item 87 asks for it, the placement and class are right, and the Architect has agreed with conditions.

**Load judged:** Windows, 34 linked worktrees, several role windows, commits during a run, folders held open.

## Contract
1. **Met.** The deletes are tied to the merged head.
2. **Not met:** M3. No committed work was lost in any check.
3. **Not met:** M4, on what is pushed. By reading, exit codes and refusals are unchanged, a failed tidy included.
4. **Met, by reading.** The branch is not pushed. My wire log shows only `ref-prefix refs/heads/`, so its name is not sent. Its commits are in `main` before the local copy goes. A re-run finds the merge commit and retries.
5. **Not met:** M5. The copies are identical at the head.
6. **Not met:** M1.
7. **Not met:** M2.

- **Invariant touched:** architecture convention 11.
- **Contract change:** 6 and 7 were added at 19:24 UTC by the Team lead from the Architect's ruling; explained.

## Must fix
Lines are in `tools/merge.py` at the head; its copy needs the same.

- **M1, `:1334`, `:1436`: removes worktrees outside `.worktrees/`.** My check lost a clean one kept elsewhere.
  - Fix: warn and keep it and the local branch unless its resolved path is under `<main>/.worktrees/`; add a test.
  - If skipped: somebody's own folder is deleted.
- **M2, `:1510`: the origin step always runs.** After a `--local-branch` merge it would ask origin and print "is no longer on origin" about a branch never there.
  - Fix: pass `local` through `_landed`, `remerge` and the re-run path, and skip `_delete_on origin`; add a test.
  - If skipped: a false line, and an origin branch of that name at that head could be deleted.
- **M3, `:1436`: a worktree in use is emptied.** With a process sitting in the folder, every file went, an ignored one included. With one file open, `.git`, `.claude` and `board` went. The local ref was deleted both times.
  - Fix: first rename the folder and back; if refused, warn and keep. Windows refused the rename in both cases and nothing was lost.
  - If skipped: a session still in that lane loses its files.
- **M4, `:1404`: the delete push can publish tags.** With `push.followTags` set, my private annotated tag reached origin. `main` prevents this with `--no-follow-tags` on its own push.
  - Fix: add that flag here, with a test.
  - If skipped: an unpublished release tag can go public.
- **M5, page and tests.**
  - `main`'s `docs/merge-tool.md` says the tool pushes "the merge commit to the integration branch and nothing else" and never sends tags. The first becomes false on ordinary runs, the second until M4 is fixed. The `--local-branch` section must say the local branch and worktree are deleted. "Its worktrees" must follow M1.
  - `:1466`: with the old value removed from `update-ref -d`, all 31 tests still pass. It protects a commit made between the look and the delete. Add a race test like the lease's.

## Should fix
- **S1, `:1334`, `:1348`: names compare by exact case.** Given `issue/DOCS`, the tidy-up deleted `issue/docs` while a dirty worktree had it checked out. `--local-branch` on Windows could reach this. Fix: compare with `_FOLD`. If skipped: that worktree is left on no branch.
- **S2, `:1436`: a hand-moved worktree with edits loses its git entry and branch,** reported as "removed". Fix: keep it when the folder is missing. If skipped: the edits stay on disk, cut off from git.

## Nice to have
- **N1, page:** say that `git worktree lock` keeps a worktree and its local branch, but not origin's.
- **N2, size:** the safety checks are needed. `busy_on_branch` and the config clean-up (about 45 lines) might become `git branch -d` after the head check. I only proved that `git branch -D` refuses during a rebase. If skipped: more code reading git's internals.

## Evidence
- Author's tests: `31 passed in 155.68s`.
- My checks: `7 failed, 1 passed`.
- Injected faults: five of six caught (lease, `--force`, worktree head, rebase, merge proof); `noold` survived: `31 passed in 131.03s`.
- Other merge tests at the head: `3 failed, 347 passed, 3 skipped in 1037.54s`. The three need a git checkout; they fail the same way on an export of `main`.

**Head read:** fc7f99432e5a1bdf829b62a1631743814c668e21
**`main` merged with:** none; read against 21a9747e857af2694dff7d1a439911619b59496a

**Assumed**
- The merge is textually clean, as the lane file says.

**Not checked**
- Any test on the merged result; the next round needs a TL-made detached worktree.
- A full `--local-branch` run with the tidy-up.
- Deletes against GitHub itself, including open pull requests based on a deleted branch.
- Live tests.
