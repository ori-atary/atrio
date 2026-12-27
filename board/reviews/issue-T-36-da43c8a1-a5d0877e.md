---
brief: T-36
branch: issue/T-36
head: da43c8a17335d20d3befbdefc559728934e82dfe
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a5d0877e8ef2f72dc
---

I am the first reader, asked again after the mends; "round: 2" means that here.

**What the change does.** ATRIO can work on a branch of its own beside one that takes pull requests only. A refused push names that way out, and the setup keeps the worker from pushing to either branch.

## My three findings
1. **"Re-runs" in `docs/merge-tool.md`: mended.** It now says not to run again when the message of exit 3 says that the base did not move, and why. This agrees with the exit table, "When `main` moves during a run" and the tool's own message.
2. **Refusals that sent people to `main`: mended in both places and in both copies of the tool.**
   - In my trial project, a task branch with a board file is now told "directly on the integration branch".
   - The refusal of the marked tests now names the project's own branch. I called that function with a failing result and `work`, and it said "work needs a fix first".
3. **The move of `work` to `main`: mended.** The page now begins with `git pull --ff-only origin work`. I repeated the case with a commit pushed to `work` from a second clone. The first command fetched it, the second refused as the page says, and the page's remedy joined the two and could be pushed.

## What the commit holds besides
- **`protected_branch` refuses `origin/...` and `refs/...`: right.** Such a name would go into the worker's list as a name that nobody pushes to, and the push to the real branch would pass. The message says what to write instead.
- **Upper and lower case are now compared with the guard's own function: right.** Setup and guard now judge a name alike.
- **The commit message explains a departure from the design,** which had the refused push judged in `board_only_move`. The reason is true: with a project's own check the tool returned before it looked whether the base had moved.

I found nothing that the commit breaks or makes untrue.

## Key results at this head
1. **From ticket to merge beside a protected `main`: true.** The branch's test passes. In a project set up by `atrio_adopt.py` itself, the merge went to `work` and `main` did not move. There I again wrote the review record by hand and made no ticket.
2. **A refused push names the way out: true.** The tests for it pass at this head. My own run of the tool as a program was at the earlier head, and this commit does not touch that code.

Both lines of the definition of done that belong to this ticket are met: `no_push_to` holds both branches, and the way is on both pages.

## Tests
- **In a clean copy of this head:** 229 passed (merge config, setup, role templates, skill copy, release docs). Another 36 passed around rejected pushes, moved bases, main-only files and marked tests.
- **Mends taken out one at a time:** the `origin/` refusal, the `refs/` refusal, the equality check, the new words of the main-only refusal, and the first pull. Each turned at least one test red.
- **Old tests:** `test_a_branch_that_carries_a_record_into_the_records_folder_is_refused` gained one more expected phrase. No old test was weakened, removed or switched off.
- **The guard:** it lets the Team Lead's window run all three commands of the move, and still refuses the worker's push to either branch.

I worked only in new folders with a name of their own. Nothing of mine is still running, and I changed nothing in the repository or its worktrees.

## Not checked
- The whole suite, Linux and macOS.
- A real host with branch protection.
- A live Claude Code session.
- `--on-github` against a protected branch, beyond the existing tests.
- The new words of the marked-tests refusal have no test of their own; I saw them only in my own call.