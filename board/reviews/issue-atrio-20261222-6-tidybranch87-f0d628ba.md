---
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-tidybranch87
head: f0d628ba0821d570c7d432ee1c85d5b77359194e
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-6-tidybranch87 at f0d628ba (pull request 11, item 87)

Reviewer: a fresh Opus 5.6 agent, about 105k tokens of context, no compaction. Its answer, word for word, but for a scratch folder's name:

**Verdict: PASS-WITH-MINORS.** No Must-fix, two Should-fix, four notes.

**Head read:** `f0d628ba0821d570c7d432ee1c85d5b77359194e`. The branch is still at it, locally and on origin. I judged the whole difference from `ea927bb3854523252d15fe3922c9124b2e7d7cc8`.

**What this change does:** once a merge has landed, or on a re-run that finds it landed, the tool deletes the merged branch on origin and its local ref. Each goes only while it is at the merged head. The tool removes no worktree: a branch that a worktree has checked out stays, and one line names both. A `--local-branch` merge skips origin.

**Stage 1:** pass. Item 87 asks for it, the merge tool is the right place, and high-assurance is the right class. Dropping the worktree removal takes out the code that lost work in both earlier rounds.

**Load judged:** Windows, many linked worktrees, several role windows, and commits landing during a run.

## Your three questions

1. **Does a test fail if worktree removal comes back? Yes.**
   - I put `git worktree remove` back inside the local step: 3 tests failed.
   - I put it back silently after the tidy-up: 1 failed.
   - The `[clean]` case of the test at `tools/test_merge_branch_tidy.py:96` caught both.
2. **Is the printed promise true? In every ordinary case, yes; I found one exception (S1).**
   - It held in all seven of my cases:
     - a plain merge;
     - `--local-branch`;
     - `--local-branch` re-run without the option;
     - the main checkout holding the branch;
     - a folder deleted by hand and then pruned;
     - later merges landed in between;
     - origin gaining a branch of that name.
   - If someone commits in the worktree after the line is printed, the re-run keeps the branch with a warning, which is right.
3. **Do the tests that read the page pass? Yes:** `17 passed in 10.62s`. They include the page, copy-equality and rename-check tests.

## Must fix

None.

## Should fix

- **S1, `tools/merge.py:1425` (same line in the copy) and `docs/merge-tool.md:597`: the promise fails after a "backwards" merge on `main`.**
  - **Failure:** someone with an unpushed commit runs a plain `git pull` and pushes. The tool's merge then leaves `main`'s first-parent line. The re-run says "no merge of ... by this tool is on the integration branch", which is untrue, and keeps the branch.
  - **Shown:** my probe reproduced it. All 77 tool merges in the real history are on the first-parent line, so this is rare, and nothing is lost.
  - **Fix:** say "on the integration branch's first-parent line" in that message, and add a sentence at `:597` that such a branch is deleted by hand.
  - **If skipped:** a rare leftover branch with a misleading reason.
- **S2, `docs/merge-tool.md`, "A step it cannot take is said": one warning form is missing.**
  - **Failure:** the page says every such line starts `kept ...`. A git or OS error inside a step prints `warning: the tidy-up of <branch> stopped: ...` instead.
  - **Fix:** add that form to the paragraph.
  - **If skipped:** a reader looking for `kept` misses it.

## Notes

- **N1, `tools/merge.py:1437`:** if the local branch is a symbolic ref, `update-ref -d` deletes the branch it points to. My probe showed this. That branch is at the merged head too, so no commit is lost. `--no-deref` should prevent it; I did not test that fix.
- **N2, `docs/merge-tool.md`, the by-hand list:** consider adding commits made on a detached HEAD, which no branch holds. This is from general git knowledge; the guard refused my check.
- **N3, `docs/merge-tool.md:278`:** the re-wrap left a line of 157 characters.
- **N4, `docs/architecture.md`, convention 11:** it still says "Held by: nothing yet; the change is in review". Update it after the merge.

## The earlier Must-fixes

| Earlier finding | State |
|---|---|
| `fc7f9943` M1 (worktrees elsewhere), M3 (worktree in use) | gone with the removed code |
| `fc7f9943` M2 (origin step after `--local-branch`) | closed; two injected faults caught |
| `fc7f9943` M4 (tags) | closed; fault caught |
| `fc7f9943` M5 (page, race test) | closed; fault caught |
| `db912a86` 1 to 4 (junction, nested worktree, open shell, hidden edits) | gone with the removed code |

I put all four `db912a86` cases into one lane, with a Git Bash process sitting in it, and ran the whole command twice. Every file survived, including those behind the junction.

## Contract

1. **Met.** Both deletes are tied to the merged head. Removing the lease, the old value or either head check made a test fail.
2. **Met.** The only folder removals in the tool are its own scratch clean-up, which this change does not touch. Checked-out, rebasing and bisecting branches stay, and removing either check made tests fail. N1 is an exotic edge that loses no commit.
3. **Met.** The refusal, rejected-push and injected-error tests pass. A worktree path the console cannot print still gave exit 0.
4. **Met.** The `--local-branch` tests pass, including after a board-only re-merge and on a re-run without the option.
5. **Met.** Both copies are git blob `cb95345b`. The page matches what I saw, apart from the wording in S1 and S2. All 13 injected faults were caught.
6. **Met.** One line names the branch and every worktree holding it, and the page lists what to look for before clearing by hand.
7. **Met.** The origin step is skipped whole.

- **Invariants:** convention 11 is met. The diff holds no governing path, new dependency, machine path or secret, and the commit messages are clean.
- **Contract changes:** ensures 6 and 7 were added at 19:24 UTC. Ensures 1, 2 and 6 were replaced at 20:58 UTC by the Team lead, on `architect/12` and `/cto/44`. Both changes are dated and explained. The unmet lines of `db912a86` are answered by removing the code, so I see no waiver needed.

## What I ran

- `tools/test_merge_branch_tidy.py` on an export of the head: `37 passed in 225.26s (0:03:45)`.
- My own probes: `2 failed, 10 passed in 140.57s (0:02:20)`. The two failures are S1 and N1.
- Fault injection: 13 of 13 caught. One of these runs took 512 seconds while another test job was active on the machine.
- The page and copy tests: `17 passed in 10.62s`, in a detached worktree in a scratch folder.

I have removed that worktree and my scratch folder. Two commands were refused: wildcard staging in a throwaway repository, and a commit in another. I dropped both; the page tests ran in the detached worktree your brief allows.

**Assumed**
- Only `board/` and `docs/` files moved on `main` since the base; the file list agreed when I looked.

**Not checked**
- The other merge tests and the full suite, as you asked.
- Anything outside Windows.
- GitHub itself: how it shows a pull request whose branch is deleted right after the push, and what happens to pull requests based on that branch.
- The merge result with today's `main`.
- Live tests.
