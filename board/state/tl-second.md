# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 18:59: T-72 did NOT go in (one test red on macOS at GitHub); T-64 merges since 18:54; T-77 is passed and merges after T-64 and T-75. No agent runs. Seat generation 1.

## In work
- **T-77, in work, passed by both readers; nothing more is changed in it** (1 x 1, risky, TE-4): head **0ff34980**, worktree `.worktrees/T-77`, branch `issue/T-77`, cut from T-72's head c035a71e, not pushed (push after T-72 and T-64 are in, or when GitHub is free), `premerge.py private` clean. Design: the last part of `docs/consults/T-72.md` on `main`, and the Architect's rule in the ticket's last paragraph.
  1. **Built:** the order of the first five rows (`going in`, stopped, `being read`, `waiting`, `in`); what a task waits for stands beside every step; a FAIL that a rebase took off the branch is answered by later passes, held against `merge.py` (`placed` and `check_conditions` look only at commits the branch holds); a main line under `issue/` refuses; a waiver is named as a limit; the two lines without a test have one. Both copies are the same.
  2. **Tests:** whole at 618015e3: 514 passed. After the mends only picked ones, 96 passed, because T-61 runs: `test_atrio_tasks.py` whole is for GitHub, or for here when T-61 has ended. New ones seen red. Changed of T-72's, as ticket and Architect ask: `test_step_waiting_comes_before_all_others` (now `..._before_what_the_records_say`), two assertions in `test_step_being_read` and `test_a_reader_who_was_thanked_before_the_merge_reads_no_more`, `test_another_branch_of_the_task_changes_no_reading`.
  3. **Seen on the real board:** T-66 and T-72 `going in`, T-64 `waiting for its turn`, T-70 `waiting` (it was `being read` from a thanked reader before the mend).
  4. **Readings:** both said FAIL at 618015e3 and passed 0ff34980 with minors, all four recorded. First look, found by both: a second rule for `stopped`. Second only: a thanked reader, no harmless neighbour of the refusal, two lines of the page. Left, found by both, for the CTO's list: no test holds that `at_work` looks only at the branch the reader was told (a trial branch beside it, and a word after the record). That is item 261. The Architect's rule holds for every task: the CTO's word is the ticket's last paragraph.
  5. **Then:** push the branch when T-72 is in, its whole suite green at GitHub first, and its merge after T-64 and T-75 (the CTO, 18:24). Afterwards one line to the Team Lead of the VS Code extension ("Atrio-vscode-tl team lead"): the order of the rows, and `waiting` stands beside every step (definition of done).
- **T-72, passed by both readers, is NOT in:** the merge that began at 18:09 ended at 18:53 with exit 2, `main` unchanged. Head **c035a71e**, pushed, unchanged. The run: actions/runs/53163766469, candidate 81b71ba7.
  0. **Why:** one test on macOS, `test_a_step_answers_no_commit_from_before_it`: `asked` compares all files of the made-up repository, `.git` too, before and after a look, and something differed. The same head alone was green everywhere. It fits T-70's cause (git's background maintenance after a commit, mended by 1616cb2e on `issue/T-70`), but the public note is cut off before the file's name. The whole report needs a sign-in; the merge tool's read token was not used for it, the CTO is asked (18:58). Proposed: the same head again right after T-64. Red again at the same place: T-72's own, one mend and its reader. `<scratch>/annot.py <job id>` shows a job's public notes.
  1. **The next try:** read the ticket, `tools/merge.py issue/T-72 <full head> --brief T-72 --on-github` from the main checkout in the background; one line to all four roles ("Atrio TL 1st", "Atrio TL 3rd", "Atrio ARCHITECT", "ATRIO CTO") with the time from which nobody pushes, 20 minutes after the start. Is it in: one line to all four with the new `--on` of `wait`, and the minute to "ATRIO bench team leader". Then T-77 down with `wait ... --on tl-third`, `take T-72`, the result, `built T-72 --went 2x2` or as it was, worktree and branch away.
  2. **For the result:** both said FAIL at 86763300 (four and three must-fixes), all mended in one round. Found by both: `ended` from the record. First only: the FAIL of a replaced reader (a should-fix for the second), a second branch, a hidden ticket's words among the faults. Second only: a broken `integration_branch`, a rule of `began_after` without a test. 1141 tests of the place passed after the last edit of the code. Live: T-72 `being read` with two readers, `waiting for its turn` at 17:09 with sentence, seat and time, T-66 `going in`. `take` came before the program, the steps from 15:48 on are its own. Left: a test of `data` from a bare copy (item 256), section 3 of `docs/architecture.md` (the Architect). The first reader sent its first answer twice; the record holds the first, with the same must-fixes.
  3. *Said nowhere else:* `wait` refuses without `--on` in every window from the merge on, and the role pages do not name it: one line to all Team Leads when it is in.
- **Until T-72 is in,** run `take`, `wait` and `built` with `<PY> -I .worktrees/T-77/tools/atrio_tasks.py <command> --project <the main checkout>`, and commit the `.steps` file with the ticket.
- **T-68 is off this seat** (the CTO, 18:11: `planned`) until CEO-82 is answered; then it comes back. Head f90b7453, worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended in f90b7453:** the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion (seen red). Not sent to the readers yet: one round.
  2. **Left: CEO-82** (the CTO sends the record). On yes: where the page rests the carried result on decision 3 of 2026-12-12 (about line 253), the new record is named for a project's own check: the condition that every check that reads a main-only path runs again does not reach a project's own tests, because a commit on the board goes in without any check, so a board that breaks a test breaks it with or without this merge. On no: T-68 does not go in. Then `test_merge_config.py` whole once more (20 minutes beside others; not while T-61 runs), and each reader gets the new head with its own findings.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **Next: T-38,** to be taken as soon as T-64 is in; until then read and prepare, no code. It takes the line of `docs/adopting.md` on `check_parts.py` along. Its plain session does not start with the private script as it is: the CTO decides how it goes on (`T-64.md`, "Found before building").

## Rules of the day
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **Until T-61 has ended (22:46 at the latest) no test at all on this PC,** picked ones neither, by me or a reader: push the branch and let GitHub run them. A merge with `--on-github` is allowed; "ATRIO bench team leader" gets the minute it landed. No restart before T-61 has ended, and half an hour's notice.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- T-64's merge, then the CTO's word on T-72; CEO-82 for T-68.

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
