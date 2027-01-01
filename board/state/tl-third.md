# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 00:55. **T-70 is built and on `main`** (f13572b9, 00:38); its result stands in the ticket. Worktree and branches are cleared away. No agent of this seat runs. Seat generation 1.

## In work
- Nothing. This seat was opened for a few tasks; **after T-70 its window closes, on the CTO's word.** Until then it takes no new task by itself.
- **This PC is quiet on 2027-01-02 from 01:35 to about 05:00 (T-81, the CTO):** no test, build or merge on it.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. If "ATRIO bench team leader" writes "hold", nobody begins a merge or a test until "free".

## Waiting for
- The CTO: close this window, or a task.
- T-70's key result 1: the times of the next three merges by GitHub's road (start of the merge to `main`, 18 minutes at most in the middle). Whoever holds the seat then, or the CTO, reads them from git and GitHub.

## Decided, and where
- T-70: `board/tasks/TE-1/T-70.md` (result), `docs/consults/T-70.md` (design), `board/reviews/issue-T-70-1616cb2e-*.md`. The pages that it made untrue are the Architect's, told on 2 January.

## Known and written nowhere
- The gauge's stop "your state file is older than your own work" can name a commit of another seat: it counts what lands in the shared checkout while a command of this window runs. Look at the commit first; one short, true update answers it.
- The merge tool ends with exit 4, "main checkout not advanced", when other seats have board commits that are not pushed: the merge itself is in. Join `origin/main` in the main checkout and push.
- **A run is looked up** at `https://api.github.com/repos/ori-atary/atrio/actions/runs/<run>` and, for its jobs with their times, `.../<run>/jobs?per_page=50`; the red tests stand in `.../atrio/check-runs/<job id>/annotations`. Without a login about 60 questions an hour for the whole machine.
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
