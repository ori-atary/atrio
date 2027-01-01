---
brief: T-78
branch: issue/T-78
head: 0c84916b04ccf0a88d6935f90095485361146418
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: afa35c4bf55421445
began: 2027-01-01T22:52:11Z
ended: 2027-01-01T23:16:50Z
---

The merge tool's five own fetches now pass `--no-write-fetch-head`. What they fetch no longer lands in `FETCH_HEAD`, which a `git pull` in another window of the same checkout merges from.

**Should it be there?** Yes. It closes a way for code to reach `main` beside the merge tool (section 7 of the standard). It is the agreed design and nothing more. All four changed files are in the ticket's `area`, and none is under `not`.

## Key results
1. **True: the shared file says what it said before the run.**
   - **Old tool against new, in made-up repositories:** I tried ten cases:
     - a wrong head, a branch that is not there, and no verdict
     - a merge, and the same merge asked for again
     - a merge with no `FETCH_HEAD` there before
     - `--local-branch`, a run started from a worktree, and a base called `trunk`
     - the accident itself (below)
   - The new tool left the file as it was in every case. The old one changed it in every case but one, the repeated merge, where the same content was due anyway.
   - **The accident itself:** another window fetches `main`, the tool runs and refuses an unreviewed branch, then that window merges `FETCH_HEAD`. With the old tool the unreviewed code was in the checkout's `main`. With the new one it was not.
   - **A merge made again on a moved base:** seen through the builder's test only, with the option taken out as below.
2. **True: the tool's own refs are written as before, and no check is gone.** The old and the new tool left the same remote-tracking refs and the same exit codes in all ten cases. The diff takes no check out.

**Definition of done, the lowest git version:** met. Git's release notes for 2.29.0 name the option. The notes and the manual page of 2.28.0 do not. `docs/merge-tool.md` names 2.29.

## Tests
- **With the change taken away, the new test turns red.** I also took the option out of each of the five fetches alone: red each time, for the right reason.
- **No old test was changed, taken out or switched off.**
- `tools/test_merge.py` in six parts: 306 passed, 4 skipped, 3 failed. All three stopped at `git ls-files` with "not a git repository", because my copy was an unpacked archive:
  - `test_this_repositorys_gated_governing_and_instruction_files_are_inside_the_allowed_text`
  - `test_the_renamed_tree_stays_inside_the_allowed_text`
  - `test_a_rename_script_that_emits_text_outside_the_set_fails_the_renamed_tree_test`
- `tools/test_skill_copy.py`: 37 passed. The two copies of `merge.py` are equal.

## Should fix
**1. The page says "refuses" where the tool ends with an error.**
- *Where:* `docs/merge-tool.md`, "The tool's own fetches": "with an older git the tool refuses, since its first fetch fails".
- *What happens:* I made git answer the option as one it does not know. The tool printed `ERROR: git fetch --quiet --no-write-fetch-head failed (129): error: unknown option`, then git's whole usage text, and exited 1. The same page says that a refusal prints `REFUSED:` and exits 2. The output does not say that git is too old.
- *Why it is no must-fix:* nothing is merged or pushed, and the page names the version needed.
- *Smallest mend:* "with an older git the tool ends with an error (exit 1) at its first fetch, and nothing is pushed".

**2. Two more pages list what a user needs, without a git version.**
- *Where:* `README.md` ("You need: ... Git") has no version, and the needs in `docs/manual.md` name none.
- *Why:* the merge tool now needs 2.29, and the ticket plans the line for `docs/adopting.md` only.
- *Smallest mend:* put the version into these two when that line is written.

## What I did not check
- The three tests named above. I did not run them again in a real repository; the public check has to show them green. The added lines hold plain ASCII only.
- A real git older than 2.29: I only imitated its answer.
- Linux and macOS, and the whole suite.
- `--on-github` in a live run. By reading, that road has no fetch of its own beyond these five.
- A repository with submodules.

Load: one merge at a time under the run lock, with other windows pulling beside it. The change adds no call and nothing that grows.