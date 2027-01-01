# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 16:14: T-72's two readers run; T-68 is built and committed, its tests run. Seat generation 1.

## In work
- **T-72, put down for its two readers, which run since 15:51** on head **86763300**: first `af55e0a618c30733b` (round 1), second `a1eb1d001a4fb87cd` (round 2, fable). Record each answer (`tools/record_review.py <id>`), mend all in one round when both have answered. Worktree `.worktrees/T-72`, branch `issue/T-72`, pushed. It is followed live by its own program: run `take`, `wait` and `built` for it and for T-68 from the worktree, `<PY> -I .worktrees/T-72/tools/atrio_tasks.py <command> --project <the main checkout>`, and commit the `.steps` file with the ticket (the old `check` calls it a note, no fault, until the merge). `data` named both readers under "being read" at 15:51, without anybody typing it.
  1. **Built:** `began:` and `ended:` in a review's record (e53f5f1d); the steps, `wait --on`, `queue` and `data` (b0ed8e5c); `docs/task-data.md`, `docs/tasks.md`, the index row, `docs/notes/tasks.md` (86763300). Both copies of each program are the same.
  2. **Tests:** `test_atrio_tasks.py` 416 passed, `test_record_review.py` 254 passed at its commit, pages, copies and paths 650 passed. `test_atrio_status.py` passed before the last mends in `atrio_tasks.py`: once more. Seen red: the recorder's new tests against the old program (7), and every row of the step table, taken out one at a time (13 mutations). Old tests changed: those of `wait` say `--on` now, because the ticket asks for it.
  3. **Tried on this repository** while a merge ran: `data` in 2.0 to 2.8 seconds; T-68, T-72 and T-58 agree with ticket, git and reviews.
  4. **Still to do, in this order:** the readings and mends; the run at GitHub for the head read with `checks.py`; `data` against a running merge of a task that is not private; the key results for real, with the steps of this very task, whose `take` was before the program (its first line is a `waits`); then `merge.py ... --on-github` after one line to "Atrio TL 3rd".
- **T-68, in work** since 15:51: worktree `.worktrees/T-68`, branch `issue/T-68`, committed, not pushed. Built: the early return in `remerge` is gone, the message and `docs/merge-tool.md` say it, both copies of `merge.py` are the same. Six new tests in `tools/test_merge_config.py` (8 cases), seen red before; `test_no_re_merge_with_the_projects_own_check` is replaced by the first of them, as the ticket says. **Still to do:** that file whole (over 10 minutes beside the readers; it ran in the background at 16:14, task `bd4np5osp`), `tools/test_merge.py`, `tools/test_merge_github.py`, `tools/test_skill_copy.py` whole; notes need nothing (T-70 holds `docs/notes/merge-tool.md`); then two readers at the same time (2 x 1, risky, short), and its merge after T-72's.
- **From others, 16:04:** T-66 merges with its tests at GitHub: nothing outside `board/` to `main` until the first Team Lead's line. And for T-72's one round of mends: if the Architect writes that `tools/test_atrio_tasks.py` and `tools/test_record_review.py` need one git setting right after `init`, put it in; if both readers have passed without a must-fix, leave it (the CTO).
  5. *Said nowhere else:* `wait` refuses without `--on` in every window from the merge on, and the role pages do not name it: one line to all Team Leads when it is in.
- **T-62 is in** (f3514f6c, 15:47) and built; worktree and branch are gone. Its merge took 30 minutes 32, so key result 2 of T-67 is true in this run. Result: `<private>/team-engine/tickets/T-62-result.md`. Achieved (the CTO). What it left out is T-76.
- **T-57** (e824477c) and **T-58** (10a908a0) are built, results in their tickets, worktrees and local branches gone. T-58's plain session: its folder stays until T-55 has its numbers, what is kept lies in `<private>/team-engine/plain/T-58/`.
- **T-60 is in** (05ff0755). The third Team Lead makes live runs of the public check for T-70, one after the other: one line to "Atrio TL 3rd" before any merge with `--on-github`.
- **My order (the CTO, 1 January, 14:36):** **T-72, by its number**; T-68 (`docs/consults/T-68.md`; T-62 is in, so it is free); T-38 (takes the line of `docs/adopting.md` on `check_parts.py` along). T-64 is in work at the first seat. **T-38's plain session does not start with the private script as it is:** its settings refuse the interpreter by its full path, so T-42's and T-58's sessions could run no test (the first Team Lead; `T-64.md`, "Found before building"); the CTO decides how T-38 goes on. **T-72** (epic TE-4, design `docs/consults/T-72.md`): it does not touch `merge.py`. The Architect has not read `new` and `check` in `atrio_tasks.py` for it: what contradicts the page goes to the Architect before the building. The page changed after I had its path ("Changed on 2027-01-01", near its end): read it then. When taking it: `tools/atrio_status.py` into its `area` (the Architect).
- **No restart for now** (the CTO, on the CEO's word): half an hour's notice of a new time, not before T-61 has ended. **From 17:40 until T-61 has ended: no whole test run and no merge on this PC;** `--on-github` is allowed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each ("Atrio TL 1st" at `tl`, "Atrio TL 3rd" at `tl-third`), and one when it has ended. The first runs three test files of T-66 since about 13:45, about 20 minutes, and stops it if I ask. Their branches, worktrees and agents I leave alone.
- **No needless push while a merge runs;** a merge need not wait for the branch's own run on GitHub (the CTO).
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- T-72's readers. **The CTO has decided:** what T-62 left out is T-76, a small private ticket after T-71; T-68 stays as its design has it.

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
