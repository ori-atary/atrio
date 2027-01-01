# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 17:36: T-66 runs at GitHub again since 17:34, T-72 after it; the CTO is asked to let T-77 begin. Seat generation 1.

## In work
- **T-72, in work, passed by both readers** at **c035a71e** (PASS-WITH-MINORS twice, recorded: 22e2a820, 09a6a5a0). **Nothing more is changed in it.** Not pushed: T-66's merge runs since 16:53; push right after it is in. The first look at 86763300 was FAIL by both (four and three must-fixes, one the same). Worktree `.worktrees/T-72`, branch `issue/T-72`.
  1. **Mended in one round:** rows 4 to 9 of the step table (the Architect agreed and pinned it, 16:33), `ended` from the record, a hidden ticket's faults, a broken `integration_branch`, and the small ones. 1141 tests of the place passed after the last edit of the code. New tests seen red, or red with their condition taken out.
  2. **For the result:** should-fix 8 of the second reader (a test of `data` from a bare copy, in `skills/atrio/test_atrio_adopt.py`) is outside the area; section 3 of `docs/architecture.md` is the Architect's once T-72 is in; the first reader sent its first answer twice, and the record holds the first of them (must-fixes the same). What each found that the other did not: first 2 and 4; second 2 and 3; both: `ended`; the FAIL of a replaced reader was a must-fix for the first and a should-fix for the second.
     What was new and small in the second look is T-77's key result 3 (the CTO, 17:10), and a test from a bare copy is item 256.
  3. **Still to do, in this order:** push (`premerge.py private` was clean for this head), the run at GitHub read with `checks.py`; `data` against a running merge of a task that is not private (seen for T-66 at 16:45; at 17:09 T-72 itself was `waiting for its turn`, with the sentence, the seat and the time); the key results for real; then `merge.py ... --on-github` after one line to "Atrio TL 3rd". The steps of this very task were written by the branch's own program from 15:48 on, `take` came before it: the result says so.
  4. *Said nowhere else:* `wait` refuses without `--on` in every window from the merge on, and the role pages do not name it: one line to all Team Leads when it is in.
  5. Run `take`, `wait` and `built` from the worktree until the merge: `<PY> -I .worktrees/T-72/tools/atrio_tasks.py <command> --project <the main checkout>`, and commit the `.steps` file with the ticket.
- **T-77 comes right after T-72** (1 x 1, risky, the same file, design at the end of `docs/consults/T-72.md`; the CTO allows building it on T-72's head; `take` refuses while the ticket says `needs: [T-72]`, and the CTO is asked since 17:36 to take that out. Yes: put T-72 down with `wait ... --on T-66`, `take T-77`, worktree from c035a71e), then T-68's merge. Held against `merge.py` already: it looks only at verdicts whose commit the branch still holds (`placed`, `check_conditions`), so a FAIL that a rebase took off blocks nothing there, and the first way stands.
- **T-68, waits for T-72 to merge first, and for CEO-82;** worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1: the page's old rule; the CEO's condition), second `a24a89ce0bab3005d` (round 2, fable: the same two, and a lost assertion). No fault in the code.
  1. **Mended in f90b7453:** the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion (seen red). Not sent to the readers yet: one round.
  2. **Left: CEO-82** (the CTO sends the record). On yes: where the page rests the carried result on decision 3 of 2026-12-12 (about line 253), the new record is named for a project's own check: the condition that every check that reads a main-only path runs again does not reach a project's own tests, because a commit on the board goes in without any check, so a board that breaks a test breaks it with or without this merge. On no: T-68 does not go in. Then `test_merge_config.py` whole once more, and each reader gets the new head with its own findings.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **No push to `main` from 18:05** until the first Team Lead's line that T-66 is in (four board pushes in a row kept it out at 17:30): commit locally. Nothing outside `board/` before it either. If the Architect writes that `tools/test_atrio_tasks.py` and `tools/test_record_review.py` need one git setting right after `init`: nothing came before the round, so it goes into T-77.
- **T-62 is in** (f3514f6c, 15:47) and built; worktree and branch are gone. Its merge took 30 minutes 32, so key result 2 of T-67 is true in this run. Result: `<private>/team-engine/tickets/T-62-result.md`. Achieved (the CTO). What it left out is T-76.
- **T-57** (e824477c) and **T-58** (10a908a0) are built, results in their tickets, worktrees and local branches gone. T-58's plain session: its folder stays until T-55 has its numbers, what is kept lies in `<private>/team-engine/plain/T-58/`.
- **T-60 is in** (05ff0755). The third Team Lead makes live runs of the public check for T-70, one after the other: one line to "Atrio TL 3rd" before any merge with `--on-github`.
- **My order (the CTO, 1 January, 14:36):** **T-72, by its number**; T-68 (`docs/consults/T-68.md`; T-62 is in, so it is free); T-38 (takes the line of `docs/adopting.md` on `check_parts.py` along). T-64 is in work at the first seat. **T-38's plain session does not start with the private script as it is:** its settings refuse the interpreter by its full path, so T-42's and T-58's sessions could run no test (the first Team Lead; `T-64.md`, "Found before building"); the CTO decides how T-38 goes on. **T-72** (epic TE-4, design `docs/consults/T-72.md`): it does not touch `merge.py`. The Architect has not read `new` and `check` in `atrio_tasks.py` for it: what contradicts the page goes to the Architect before the building. The page changed after I had its path ("Changed on 2027-01-01", near its end): read it then. When taking it: `tools/atrio_status.py` into its `area` (the Architect).
- **No restart for now** (the CTO, on the CEO's word): half an hour's notice of a new time, not before T-61 has ended. **From 17:40 until T-61 has ended: no whole test run and no merge on this PC;** `--on-github` is allowed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each ("Atrio TL 1st" at `tl`, "Atrio TL 3rd" at `tl-third`), and one when it has ended. The first runs three test files of T-66 since about 13:45, about 20 minutes, and stops it if I ask. Their branches, worktrees and agents I leave alone.
- **No needless push while a merge runs;** a merge need not wait for the branch's own run on GitHub (the CTO).
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The first Team Lead's line that T-66 is in; CEO-82 for T-68. **The CTO has decided:** what T-62 left out is T-76, a small private ticket after T-71; T-68 stays as its design has it.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order.
- T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`; what was left open: its ticket.

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 23 to 37 minutes.
- One test of `test_merge_two_readers.py` takes 5 to 20 seconds here while others work: run picked ones, and the whole file in the background.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail: the place only, the rest in the private folder under the task's number. Every reader's order says so.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it (`docs/manual.md`, T-58; the Architect saw it).
- Times come from `date`, numbers from a count, never from a guess: three were wrong on 1 January.
- What the judge compares with must not come through the code that is judged (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. `round: 2` means the second reader; the same reader on the mends keeps its number. Record each answer before the next word to that reader.
- After a commit, `git fetch` before `git status`.
- One command, one purpose: a hook takes a lone `.` or a pattern beside a git command for a wildcard. Stage by full path; a script goes into a file, never `-` to the interpreter.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
