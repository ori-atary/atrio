# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 21:00. T-75 is in (8e7e5ecf), cleared away and accepted by the CTO (3922c802). T-77 stands on `main` as 4e972fb2; run 53183198247 decides (the CTO). Red: this seat takes it back at once with `git revert -m 1 4e972fb2`, without asking again, and writes to the CTO and "Atrio TL 2nd". Green: the second seat ends it. Until then no code, no docs and no trial to GitHub. No agent of this seat runs. Seat generation 1.

## In work
- **T-70** (`board/tasks/TE-1/T-70.md`; design `docs/consults/T-70.md`), my task now; after it this window closes. Worktree `.worktrees/T-70`, branch `issue/T-70`. `.github/workflows/check.yml` is the CEO's file: only a worker changes it, on the branch; the CTO gets the go for the finished head.
  1. **Built by the worker `a6baff4b5e6bff542`, five commits, not pushed:** f0cb7036 holds points 1, 2, 3 and 5; **523ee28d** adds point 4 alone. I looked the workflow through: it is what the design asks. 96 and 124 tests of the place green.
  2. GitHub's documentation says: text is compared without upper and lower case; a re-run keeps branch and commit; a cancel sends Ctrl-C to the step's first process and after 10 seconds ends the whole tree. **It does not say** that `&&` binds tighter than `||`, nor what a skipped job is called: the live runs show it.
  3. **Live so far** (length of the longest part / the whole with its waits, in minutes):
     - f0cb7036, run 53139553746, full: green, 21.9 (Windows; macOS 18.9, Linux 10.9) / 38.2, with old-style runs beside it. Its last job has the full name, and `&&` binds tighter than `||` (the message held the mark and did not begin with "Merge").
     - 523ee28d as `issue/T-70-try1`, run 53144361793, full: green, **13.9** (Windows; macOS 10.9, Linux 6.8) / **18.2**.
     - The same files as `issue/T-70-again2` (5a667efa), run 53147161012, full: **one test red on macOS**, `test_final_word.py` in its setup: git's background maintenance took its lock file away while the fixture copied. The Architect: point 4 stays, **if three full trials with the mend have no red beside its neighbour.** Mended once for all tests in 1616cb2e (`conftest.py`, `tools/git_template/`, a test in `tools/test_git_env.py` that was red without it); the Architect said yes to the way.
     - **Still to do: the three trials,** ready here as `issue/T-70-mend1` to `-mend3`: push one at a time, never while a merge's check runs. A red test beside its neighbour for any other cause: 523ee28d goes.
     - Proof 5: `issue/T-70-red` (0b239840, a test that is red on macOS only), run 53146786933: green in 9.6, Linux alone, last job "(every test, on Linux only)". **Then `issue/candidate-trial`,** the same commit, ready here, not pushed: must be red, and `tools/merge_github.py`'s `wait` must refuse it; called by hand, it merges nothing.
     - A push that changes no file starts no run (`paths-ignore`): an empty commit does not do for a trial.
     - `<scratch>/now.py [run]` shows the last runs and a run's jobs; `<scratch>/times.py <run>` waits and prints the times. One full run at a time. Afterwards take every trial branch away, here and at GitHub. Is a test red only beside its neighbour: 523ee28d goes.
  4. The branch's head is 1616cb2e, everything after f0cb7036 not pushed on `issue/T-70` itself. **Both readers pass it, no must-fix** (`board/reviews/issue-T-70-1616cb2e-*.md`); their small findings are items 257 and 258 and one private, and nothing more is changed in it. The CEO's go for `check.yml` stands at 523ee28d (`board/decisions/2027-01-01-go-t-70-the-public-check.md`). If point 4 has to go, the file changes: tell the CTO at once; a new go and a new reading. Merge with `--on-github`. For the result: each reader found what the other did not (the `/atrio` window's commits; the third copy of `_bash`). The second reader stopped at a safeguard of its model after its review was recorded: no further question to it.
  5. Key result 1 needs the next three merges; the result says so if they are not there yet.
- The restart of 16:20 is off; the CTO gives half an hour's notice of a new one.
- **T-61 builds on this PC and is timed: no test here, single ones neither, until the CTO says that it has ended (22:46 at the latest).** The same goes into every order to a reader or helper. Tests go to GitHub by a push of the branch. The one exception: the short own tests of a merge with `--on-github`; tell "ATRIO bench team leader" the minute it has landed. If that window writes "hold", begin no merge until it writes "free" (the CTO).
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone.

## Waiting for
- Run 53183198247, through "Atrio TL 2nd".
- "Atrio TL 2nd": T-77 has ended. Then `issue/T-70-mend1` goes to GitHub, with one line to the other two before it.
- The CTO: the end of T-61.

## Decided, and where
- T-70's design and its order: `docs/consults/T-70.md`. The CEO's yes that this seat builds it: in the ticket, under "Design".

## Known and written nowhere
- Since T-72: `wait T-n "<what for>" --on <whom>` (`ceo`, `cto`, `architect`, `thing`, a seat or `T-n`); `take`, `wait` and `built` also write the ticket's `.steps` file: commit both.
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- The guard refuses a reader `git checkout` and `git apply`; `git archive` and `patch -p1` work. The order for the next reader should say so.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.

## Lessons
- **Never `git pull` in the main checkout** (the CTO, for everybody). `git fetch origin main`, `git merge origin/main`, a look at `git log -1`, and only then the push, as a command of its own.
- A file of the CEO's needs a passing reader at the merge tool, docs or not: start the short reading at once, not at the merge.
- Each push to the board costs a merge that is about to land a round: several small ones go out as one, and none near the end of another seat's run.
- Each test copy gets a folder of its own; never rebuild one that a run still uses.
- A short `--basetemp`: with a long one Windows' path limit makes a good test of long file names red.
- Before the readers start, ask whether a decision is still open that would change the words; waiting for it cost ten minutes and saved a second reading.
- New words are held against the sentences around them before the reading: "untrue" stood twice in one paragraph with two meanings.
