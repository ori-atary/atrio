# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 14:42: booted after the restart of VS Code (14:17). T-79 is in `main` and built. The third lean run is on: no test, trial or live call on this PC until the CTO's line; GitHub is free. Seat generation 2.

## In work
- **T-83, waits for a free PC** (2 x 1, not risky, one reader): branch `issue/T-83`, worktree `.worktrees/T-83`, head **01ff43519a24f245980319942dfca9c27bc6bfb2**, pushed 14:37; GitHub checks it.
  1. Seen: the tests alone (dbb2ba5b) red at GitHub, nine, each for the expected reason; 78f45dc0 green on three systems at 09:00. By breaking the code: "a stop counts as over", find 256 and find 261 (in `at_work`) each turned its test red. The new program read the real board without a fault.
  2. **The reader** `a577597cd7833cb93` has read up to 78f45dc0, no verdict yet, nothing recorded. Its first four findings are gone. Two new should-fixes, mended in 01ff4351: the status page says "T-2 is built by now" and not "over"; `docs/status.md` names the records (that page came into `area`). **Not tried here:** the test of the status page after that last mend; GitHub runs it.
  3. **Next, on the CTO's line:** the check of 01ff4351 green, then the same reader reads `78f45dc0..01ff4351`, does its runs (list in its second answer, order `<private>/T-83/order83_2.md` and the rules of `order83.md`) and gives its verdict. Record it, `take T-83`, merge.
  4. For the result: one line of `test_wait_frees_the_seat_and_two_is_the_most` went, because the ticket asks for the new behaviour. Assumed by me: "is in by now" is read from the other task's ticket, not from git, so between its merge and its `built` the wait does not show as over; the page says so. A stop is never replaced by `wait`, also not by another stop. Two rows in `docs/architecture.md` are the Architect's (the CTO knows): "One merge run at a time per checkout", and the readers of `.steps`.
- **T-85, in work** (1 x 1, not risky, one reader): branch `issue/T-85`, worktree `.worktrees/T-85`.
  1. The tests alone, d745dde2, are pushed; GitHub has to show them red: the words test for `SKILL.md`, `data.md`, `progress.md` and `timeline-hours.json`, the records on the board, the budget.
  2. The new words, fea001a6, are committed and not pushed. Push them once red is seen. One test will be red then, as expected: `test_the_old_examples_draw_as_before`, because the example's words changed. Its comment says: look at the page in a browser, then put the new number in. That needs the PC.
  3. **Still to do on a free PC:** that number, the walk through a made-up project of 2.10 (key result 2), the tests of the place. Then the reader, and **the CEO's go for `skills/roadmap-page/SKILL.md`** for the finished text, through the CTO.
  4. For the result: a project from before 2.10 finds no word on its old records there any more.
- **T-38 and T-78 are achieved** (the CTO). Kept for T-55: the branch `issue/T-38` (it holds 681aaa4b) and the plain session's version in `<private>/team-engine/plain/T-38/`.

## Rules of the day
- **The third lean run, since about 14:20, up to 3 h 30** (the CTO): no test, trial or live call on this PC until the CTO's line. Reading, git, small edits and GitHub are free. That holds for the name check before a push too, which is a test.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The CTO's line that the PC is free.
- GitHub: T-83 at 01ff4351, T-85's tests red at d745dde2. `<private>/T-38/watch.sh <full head>` waits for each; `checks.py <full head>` beside it asks once.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order. T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- T-62, T-57, T-58, T-60, T-68 are in and built. What T-62 left out is T-76, after T-71. T-58's plain session keeps its folder until T-55 has its numbers; what is kept lies in `<private>/team-engine/plain/T-58/`.

## Known and written nowhere
- `<scratch>` may be empty after the restart; what is needed of it lies in `<private>/T-38/`.
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<private>/T-38/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 17 (GitHub to itself, since T-70) to 37 minutes. Its local part is 11 seconds, and 65 when a push to the board falls into the merge.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- `atrio_plain.py check` says "ended" at the first `result` line, also while a command of the session still runs in the background. It has ended when its process has.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **Before the readers start, and again before a merge is asked for, the public check of that very head has ended green.** A head was called ready while its check still ran, and it was red for a skip missing in `tools/test_known_skips.py` (T-38). A new skip in a test needs its line there.
- A fault's rule stands in more than one function: when a reader finds one, search the file for its twin and tell the CTO in the same message, also when the order says "nothing else" (T-38, `linked` and `as_installed`).
- A push stands behind `&&` after its checks, never behind `;`. A pytest `--basetemp` in this session's scratch folder lies inside a git repository, and two tests of `test_atrio_adopt.py` then fail for that alone.
- **Before a push, `tools/rename/test_name_check.py` too** (two seconds for its test of the repository): it reads every tracked file, so each new file and each message can turn it red (T-38).
- **No `git pull` in the main checkout** (the CTO's word for all): `git fetch origin main`, then `git merge origin/main`, and `git log -1` before the push.
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail: the place only, the rest in the private folder under the task's number. Every reader's order says so.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it.
- A rule that changes stands in more than one place: search for the old one in the page, the comments and the module's head before the readers do (T-68). Does a design lean on a decision of the CEO's, read that decision's conditions yourself.
- Times come from `date`, numbers from a count, never from a guess. What the judge compares with must not come through the code that is judged (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. `round: 2` means the second reader; the same reader on the mends keeps its number. Record each answer before the next word to that reader.
- One command, one purpose: a hook takes a lone `.` or a pattern beside a git command for a wildcard. Stage by full path; a script goes into a file, never `-` to the interpreter. After a commit, `git fetch` before `git status`.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
