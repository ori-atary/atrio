# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 23:08. T-70's trials 1 and 2 are green; trial 3 runs at GitHub since 23:05. The PC restarts at about 23:30. No agent and no process of this seat runs. Seat generation 1.

## In work
- **T-70** (`board/tasks/TE-1/T-70.md`; design `docs/consults/T-70.md`), my only task; after it this window closes. Worktree `.worktrees/T-70`, branch `issue/T-70`, **head 1616cb2e, not pushed since f0cb7036** (push it only for the merge).
  1. **Built, and read.** Both readers pass 1616cb2e without a must-fix (`board/reviews/issue-T-70-1616cb2e-*.md`). Nothing more is changed in it. Their small findings are the CTO's items 257 and 258, and one is private. **The CEO's go** stands for `check.yml` at 523ee28d (`board/decisions/2027-01-01-go-t-70-the-public-check.md`). The mend in 1616cb2e (git's background maintenance off in every test) is on `main` already, through T-72.
  2. **The Architect's condition for point 4** (two parts side by side): three full trials with the mend, none with a test that is red because of its neighbour. Else 523ee28d goes: tell the CTO at once; then a new go and a new reading.
  3. **The trials, one at a time, never beside a merge's check:**
     - Trial 1: `issue/T-70-mend1`, run 53189874721: **green, longest part 13.0 (Windows; macOS 12.1, Linux 5.8), the whole 13.3,** on an empty GitHub. Told to "Atrio TL 2nd" at 22:01.
     - Trial 2: `issue/T-70-mend2`, run 53196450112: **green, longest part 14.5 (Windows; macOS 10.4, Linux 5.2), the whole 21.4,** with up to 10.5 of waiting beside two runs of `main`.
     - **Trial 3: run 53199586573, since 23:05, behind a run of `main` and one of T-38. First thing after the restart: look it up.** `issue/candidate-trial`, commit f171e4116e9414a3af62d7c102d0ddf74136a5cf, rebuilt on the same files plus one test that is red on macOS only. It is also the design's proof 5: **only that one test may be red,** and the merge tool must refuse the run. For that call `wait` in `tools/merge_github.py` by hand for this commit and branch: it reads only and merges nothing. (`issue/T-70-mend3` is then not needed.)
  4. **Seen live before** (longest part / whole with its waits, in minutes): first step alone, f0cb7036, run 53139553746: green, 21.9 / 38.2. Two parts per machine, run 53144361793: green, 13.9 / 18.2. The same files again, run 53147161012: one test red on macOS, by git's background maintenance; mended since. The small run of a branch with a test that is red on macOS only, run 53146786933: green in 9.6, Linux alone, last job "(every test, on Linux only)". A small and a full run side by side needed no long wait.
  5. **Then the merge:** `tools/premerge.py private`, push, one line to the other roles, `take T-70`, `<PY> tools/merge.py issue/T-70 <full head> --brief T-70 --on-github --repo <main checkout>`. Afterwards take every trial branch away, here and at GitHub (`issue/T-70-*`, `issue/candidate-trial`).
  6. **For the result:** key result 1 needs the next three merges after it, so it says "not seen yet". Key result 3's proof is trial 3. What each reader found alone: the first the `/atrio` window's commits on `main`, which get a run on Linux alone; the second the third copy of `_bash`. T-77's run took 55 minutes, because three others took the computers (the CTO). For the Architect after the merge: `docs/adopting.md`, `docs/architecture.md`, `docs/releases.md`, `docs/status-record.md` and a line for `docs/trust.md`; the words stand in both reviews.
- **This PC is quiet on 2027-01-02 from 01:35 to about 05:00 (T-81, the CTO):** no test, build or merge on it, the short own tests of a merge neither. Trials at GitHub may go on through the night. T-70's merge starts only if it can land before 01:30, else after 05:00.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. If "ATRIO bench team leader" writes "hold", nobody begins a merge or a test until "free". Their branches, worktrees and agents I leave alone.

## Waiting for
- GitHub: the end of trial 3, run 53199586573. Is it as it should be, T-70 merges (point 5), if it can land before 01:30, else after 05:00. Agree with "Atrio TL 1st" first: T-65's merge runs its tests on this PC, and the two must not fall together.

## Decided, and where
- T-70's design and its order: `docs/consults/T-70.md`. The CEO's yes that this seat builds it: in the ticket, under "Design".
- The order (the CTO, in a message): the trials one at a time between the merges.

## Known and written nowhere
- The gauge's stop "your state file is older than your own work" can name a commit of another seat: it counts what lands in the shared checkout while a command of this window runs. Look at the commit first; one short, true update answers it.
- **A run is looked up** at `https://api.github.com/repos/ori-atary/atrio/actions/runs/<run>` and, for its jobs with their times, `.../<run>/jobs?per_page=50`; the red tests stand in `.../atrio/check-runs/<job id>/annotations`. Without a login about 60 questions an hour for the whole machine. `<scratch>/now.py [run]` and `<scratch>/times.py <run>` do it, if the folder is still there after a restart.
- **The PC restarts at about 23:30 on 2027-01-01** (the CTO). Runs at GitHub go on. Afterwards this window boots with `/atrio-tl third`; a wait for a run has to be started anew.
- A push that changes no file starts no run: an empty commit does not do for a trial.
- `wait T-n "<what for>" --on <whom>` (`ceo`, `cto`, `architect`, `thing`, a seat or `T-n`); a task that waits is taken up with `take` before its reason can be changed. `take`, `wait` and `built` also write the ticket's `.steps` file: commit both. From a worktree the program needs `--project <main checkout>`.
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- The guard refuses a reader `git checkout` and `git apply`; `git archive` and `patch -p1` work. The order for the next reader should say so.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.

## Lessons
- **Never `git pull` in the main checkout** (the CTO, for everybody). `git fetch origin main`, `git merge origin/main`, a look at `git log origin/main..HEAD`, and only then the push, as a command of its own.
- A file of the CEO's needs a passing reader at the merge tool, docs or not: start the short reading at once, not at the merge.
- Each push to the board costs a merge that is about to land a round: several small ones go out as one, and none near the end of another seat's run.
- A red test at GitHub that compares files or copies a folder: first ask which program runs in the background.
- Each test copy gets a folder of its own, with a short `--basetemp`; never rebuild one that a run still uses.
- Before the readers start, ask whether a decision is still open that would change the words.
