# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 08:43: T-83 is pushed with its mends, and GitHub checks it. T-59's merge runs since 08:26. Both readers of T-79 run their tests. No merge of mine. Seat generation 2.

## In work
- **T-83, in work** (2 x 1, not risky, one reader): branch `issue/T-83`, worktree `.worktrees/T-83`, head **78f45dc094524abda8be6e29855ac275db6ab0a3**, pushed 08:43. `<private>/T-38/watch.sh <full head>` waits for the whole check.
  1. Seen: the tests alone (dbb2ba5b) red at GitHub, nine, each for the expected reason; the change 4dff2002 green on three systems at 08:35. By breaking the code: "a stop counts as over", find 256 and find 261 (in `at_work`) each turned its test red. The new program read the real board without a fault.
  2. **The reader** `a577597cd7833cb93` (order `<private>/T-83/order83.md`) gave findings from reading only, no verdict, so nothing is recorded. Two must-fixes, both mended in 6ad9419e: the test for find 261 held the twin line in `_step`; the queue's words promised too much. Should-fix 3 (`docs/tasks.md`: not for a private task) is mended too.
  3. **The status page** (78f45dc0, the CTO's yes of 08:41): it says too that a wait is over, by `tasks._over`; its test was seen red, all 64 of the page are green. The CTO writes both files into `area` and the answer into the ticket once T-59 is in; leave the header to them.
  4. **Next:** the check green, then the same reader gets the new head and does its runs (list in its answer), after the restart; during the lean run reading only. Then record, and merge after T-79.
  5. For the result: one line of `test_wait_frees_the_seat_and_two_is_the_most` went, because the ticket asks for the new behaviour. Assumed by me: "is in by now" is read from the other task's ticket, not from git, so between its merge and its `built` the wait does not show as over; the page says so. A stop is never replaced by `wait`, also not by another stop. The row "stuck" of `docs/status.md` does not name the new words.
- **T-79, waits for a free PC** (1 x 1, risky, two readers): branch `issue/T-79`, worktree `.worktrees/T-79`, head **21457b2886893493ff762214de4dbb731958d6b9**, the whole public check green on three systems at 07:14.
  1. **The readers:** first `a0401d0c729e5ea38`, second `aa05f811c1f40d121` (fable). Both gave findings from reading only, no must-fix, no verdict, so nothing is recorded; all is mended.
  2. **Both run their tests now,** the first since 08:13, the second since 08:34 (told to answer by 08:58 or to say it could not finish; then call it again after the restart). Record each verdict with `tools/record_review.py <id>` from the main checkout before the next word to it. One line to the CTO when both are in.
  3. **My own trial is done** (08:16), in a copy of 21457b28: the conditions not asked again, the comparison left out, the ancestor not asked, each after the marked tests ran. Each turned its own test red, for the right reason; unchanged, all three are green.
  4. **Merge after the restart:** put T-83 down with `wait`, `take T-79`, read the ticket for a stop, then `tools/merge.py issue/T-79 <head> --brief T-79 --repo <main checkout> --on-github`. Start and end of its local part in one line to "ATRIO bench TL agent", start and end to the CTO and both other Team Leads.
  5. For the result: four tests seen red at cdfed37a at GitHub; two old tests changed from three rebuilds to ten, as the ticket asks; a project with its own check gets ten tries too, since the loop is shared; `pytest.ini` came into `area` for a comment; `docs/architecture.md`, the row "One merge run at a time per checkout", still tells the old rule (the Architect's). *Both readers:* the comments with the old rule. *The first alone:* the `Base:` line said too much after a second move; no test held the exact comparison on a later try. *The second alone:* a history rewritten between two tries.
- **T-38 and T-78 are achieved** (the CTO). Kept for T-55: the branch `issue/T-38` (it holds 681aaa4b) and the plain session's version in `<private>/team-engine/plain/T-38/`.

## Rules of the day
- **VS Code is restarted between about 09:00 and 09:30** (the CTO): that ends this window and every agent. No new agent from 09:00 until booted again.
- **Lean run 3 starts about 09:45:** the PC is quiet then, reading only, no tests here; a merge with `--on-github` may run.
- **T-59's merge runs: push nothing to `main`** until "Atrio TL 1st" says it is in. A reader's record is saved at once, committed and pushed afterwards.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- Both verdicts on T-79; GitHub's check of T-83's head; the line that T-59 is in.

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
