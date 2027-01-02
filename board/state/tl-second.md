# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 07:00: both readers of T-79 have given their findings from reading, no must-fix; all are mended and pushed. No merge of mine. Seat generation 2.

## In work
- **T-79, with its readers** (1 x 1, risky; the design stands whole in the ticket): branch `issue/T-79`, worktree `.worktrees/T-79`, head **21457b2886893493ff762214de4dbb731958d6b9**, pushed at 06:58; its whole public check runs (the head before, 0d85f233, was green at 06:45).
  1. **The readers:** first `a0401d0c729e5ea38`, second `aa05f811c1f40d121` (fable). Orders: `<private>/T-79/start79_1.md`, `start79_2.md`. Both answered from reading only, without a verdict, so nothing is recorded yet. Both found the comments with the old rule. *The first alone:* the message's `Base:` line said too much after a second move; no test held the exact comparison on a later try. *The second alone:* a history rewritten between two tries left a base in the message that is gone. All are mended; `pytest.ini` came into `area`.
  2. **After the CTO's line that the PC is free, and after T-59's live try:** each reader gets the new head and its own findings, does its runs and gives its verdict, which is recorded. My own trial then: break the check on a withdrawn verdict in a copy, and see `test_a_verdict_withdrawn_after_the_marked_tests_ran_refuses` red; it was green without the change, because it guards what was there.
  3. T-59 merges first, then T-79.
  4. For the result: four tests seen red at cdfed37a at GitHub; two old tests changed from three rebuilds to ten, as the ticket asks; a project with its own check gets ten tries too, since the loop is shared; `docs/architecture.md`, the row "One merge run at a time per checkout", still tells the old rule (the Architect's).
- **Kept for T-55:** the branch `issue/T-38` (it holds 681aaa4b) and the plain session's version in `<private>/team-engine/plain/T-38/`.

## Rules of the day
- **Quiet on this PC from about 05:20 on 2 January for up to 3 h 30 min** (the CTO, lean run 2 of T-81): no test, no build, no live call. Runs at GitHub, reading and writing go on. A merge with `--on-github` may go on, one after the other, because its local part is short; start and end of that part go to "ATRIO bench TL agent" in one line.
- **While a merge of any seat runs, nobody pushes** (the CTO). T-59's merge is next; the first Team Lead says when it starts and ends.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The CTO's line that the PC is free, about 08:40, before any test of T-79 here. Until then GitHub runs them.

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
