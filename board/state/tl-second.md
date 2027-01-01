# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 17:51: T-77's first reader said FAIL, its second still reads; T-72 waits for T-66's merge, T-68 for CEO-82. Seat generation 1.

## In work
- **T-77, in work, built** (1 x 1, risky, TE-4): head **618015e3**, worktree `.worktrees/T-77`, branch `issue/T-77`, cut from T-72's head c035a71e, not pushed, `premerge.py private` clean. Design: the last part of `docs/consults/T-72.md` on `main`.
  1. **Built:** the order of the first five rows (`going in`, stopped, `being read`, `waiting`, `in`); what a task waits for stands beside every step; a FAIL that a rebase took off the branch is answered by later passes, held against `merge.py` (`placed` and `check_conditions` look only at commits the branch holds); a main line under `issue/` refuses; a waiver is named as a limit; the two lines without a test have one. Both copies are the same.
  2. **Tests:** `test_atrio_tasks.py`, `test_atrio_status.py`, `test_docs_release_true.py` whole: 514 passed at 17:42. The new ones were red before, or red with their condition taken out (6 mutations). One old test of T-72 changed, as the ticket asks: `test_step_waiting_comes_before_all_others` has no running merge any more and is called `..._before_what_the_records_say`.
  3. **Seen on the real board:** T-66 `going in`, T-72 and T-68 `waiting` with the sentence, whom and since. T-70 shows `being read` from a reader who passed and was written to afterwards: the limit that the page names.
  4. **Its two readers run since 17:45:** first `ab0add9ed49589c69` (round 1), second `a215e6dbd4bc0d5ce` (round 2, fable), on `git diff c035a71e..618015e3`. **The first said FAIL** (recorded, e9cdbf17), one must-fix: `_step` has its own `stopped\b`; mend: `if _STOPPED.match(waits):` in both copies (the rule `take` uses), and `'Stopped: by hand'`, `" stopped"`, `"**stopped** by the CEO"` without a recorded time in `test_a_stopped_task_waits_also_with_a_reader_at_work`. Record the second's answer (`tools/record_review.py <id>`), then mend all in one round. Then its merge, after T-72's. If T-72 changes before its merge, this branch follows first. Afterwards one line to the Team Lead of the VS Code extension ("Atrio-vscode-tl team lead"): the order of the rows, and `waiting` stands beside every step (definition of done).
- **T-72, passed by both readers** at **c035a71e** (PASS-WITH-MINORS twice, recorded: 22e2a820, 09a6a5a0). **Nothing more is changed in it.** Put down at 17:36 for the merge of T-66. Worktree `.worktrees/T-72`, branch `issue/T-72`, not pushed.
  1. **When the first Team Lead says that T-66 is in:** `take T-72` (T-77 down with `wait` first, if it is still in work), push the branch, one line to all roles from when nothing may be pushed to `main` (about 25 minutes after the start, until it is in; the CTO asks for it) and to "Atrio TL 3rd" because of GitHub, read the ticket once more, then `merge.py issue/T-72 <full head> --brief T-72 --on-github`. Before T-75.
  2. **For the result:** both said FAIL at 86763300 (four and three must-fixes), all mended in one round. Found by both: `ended` from the record. First only: the FAIL of a replaced reader (a should-fix for the second), a second branch, a hidden ticket's words among the faults. Second only: a broken `integration_branch`, a rule of `began_after` without a test. 1141 tests of the place passed after the last edit of the code. Live: T-72 `being read` with two readers, `waiting for its turn` at 17:09 with sentence, seat and time, T-66 `going in`. `take` came before the program, the steps from 15:48 on are its own. Left: a test of `data` from a bare copy (item 256), section 3 of `docs/architecture.md` (the Architect). The first reader sent its first answer twice; the record holds the first, with the same must-fixes.
  3. *Said nowhere else:* `wait` refuses without `--on` in every window from the merge on, and the role pages do not name it: one line to all Team Leads when it is in.
- **Until T-72 is in,** run `take`, `wait` and `built` with `<PY> -I .worktrees/T-77/tools/atrio_tasks.py <command> --project <the main checkout>`, and commit the `.steps` file with the ticket.
- **T-68, waits for T-72 to merge first, and for CEO-82;** head f90b7453, worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended in f90b7453:** the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion (seen red). Not sent to the readers yet: one round.
  2. **Left: CEO-82** (the CTO sends the record). On yes: where the page rests the carried result on decision 3 of 2026-12-12 (about line 253), the new record is named for a project's own check: the condition that every check that reads a main-only path runs again does not reach a project's own tests, because a commit on the board goes in without any check, so a board that breaks a test breaks it with or without this merge. On no: T-68 does not go in. Then `test_merge_config.py` whole once more (20 minutes beside others; not while T-61 runs), and each reader gets the new head with its own findings.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **Afterwards:** T-38 (takes the line of `docs/adopting.md` on `check_parts.py` along). Its plain session does not start with the private script as it is: the CTO decides how it goes on (`T-64.md`, "Found before building").

## Rules of the day
- **No push to `main` from 18:05** until the first Team Lead's line that T-66 is in: commit locally. Nothing outside `board/` before it either.
- **From 17:45 until T-61 has ended: no whole test run and no merge on this PC;** `--on-github` is allowed. No restart before T-61 has ended, and half an hour's notice.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The first Team Lead's line that T-66 is in; CEO-82 for T-68.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order. T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- T-62, T-57, T-58, T-60 are in and built. What T-62 left out is T-76, after T-71. T-58's plain session keeps its folder until T-55 has its numbers; what is kept lies in `<private>/team-engine/plain/T-58/`.

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 23 to 37 minutes.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail: the place only, the rest in the private folder under the task's number. Every reader's order says so.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it.
- A rule that changes stands in more than one place: search for the old one in the page, the comments and the module's head before the readers do (T-68). Does a design lean on a decision of the CEO's, read that decision's conditions yourself.
- Times come from `date`, numbers from a count, never from a guess. What the judge compares with must not come through the code that is judged (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. `round: 2` means the second reader; the same reader on the mends keeps its number. Record each answer before the next word to that reader.
- One command, one purpose: a hook takes a lone `.` or a pattern beside a git command for a wildcard. Stage by full path; a script goes into a file, never `-` to the interpreter. After a commit, `git fetch` before `git status`.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
