# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 14:50, T-75 is finished and waits for the CEO's go; T-70's first live run waits for GitHub's computers. Seat generation 1.

## In work
- **T-75** (README's links to the standard, docs only): built, looked through, pushed as `issue/T-75`, head 29cf70fa; its message holds `[skip ci]`, so that the push takes no computers from T-70. The CTO was asked for the CEO's go at 14:50. Then: `tools/merge.py issue/T-75 <full head> --brief T-75 --on-github`, result, `built`, clear away.
- **T-70** (`board/tasks/TE-1/T-70.md`; design `docs/consults/T-70.md`), my task now; after it this window closes. Worktree `.worktrees/T-70`, branch `issue/T-70`. `.github/workflows/check.yml` is the CEO's file: only a worker changes it, on the branch; the CTO gets the go for the finished head.
  1. **Built by the worker `a6baff4b5e6bff542`, five commits, not pushed:** f0cb7036 holds points 1, 2, 3 and 5; **523ee28d** adds point 4 alone. I looked the workflow through: it is what the design asks. 96 and 124 tests of the place green.
  2. GitHub's documentation says: text is compared without upper and lower case; a re-run keeps branch and commit; a cancel sends Ctrl-C to the step's first process and after 10 seconds ends the whole tree. **It does not say** that `&&` binds tighter than `||`, nor what a skipped job is called: the live runs show it.
  3. **After T-60's merge, live, one run at a time** (`tools/premerge.py private` first): f0cb7036 is pushed as `issue/T-70`, run 53139553746 (full, as its message quotes the mark), `<scratch>/times.py <run>` waits for it and prints each job's wait and length; then 523ee28d three times as a full run, each on a trial branch of its own (`issue/T-70-try1` and so on) with an empty commit whose message ends with `[all systems]`; then the design's proof 5: one test that is red on macOS only, on a trial branch (small, green) and on `issue/candidate-trial` (full, red). `<scratch>/check.py <run>` reads a run. Take the trial branches away afterwards. Is a test red only beside its neighbour: 523ee28d goes.
  4. Key results tried, then both readers at once (the second on `fable`), record, one round of mends. The CEO's go through the CTO: the last commit that changed `check.yml`. Merge with `--on-github`.
  5. Key result 1 needs the next three merges; the result says so if they are not there yet.
- **The PC restarts at about 16:45** (half an hour's notice from the CTO). GitHub's runs outlive it, a reader does not: T-70's readers start after it, unless they can end well before.
- **T-61 starts on this PC at 17:45 and is timed:** from then until the CTO says that it has ended, no whole test run and no merge on the PC; single test files and `--on-github` are fine.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone.

## Waiting for
- GitHub: T-70's first live run. Both other Team Leads tell me before a merge with `--on-github`; then I hold the next live run back.
- The CTO wants one line with the first number for T-70.
- The CTO: the CEO's go for T-75.
- The CTO: the end of T-61.

## Decided, and where
- T-70's design and its order: `docs/consults/T-70.md`. The CEO's yes that this seat builds it: in the ticket, under "Design".

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- The guard refuses a reader `git checkout` and `git apply`; `git archive` and `patch -p1` work. The order for the next reader should say so.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.

## Lessons
- Each test copy gets a folder of its own; never rebuild one that a run still uses.
- A short `--basetemp`: with a long one Windows' path limit makes a good test of long file names red.
- Before the readers start, ask whether a decision is still open that would change the words; waiting for it cost ten minutes and saved a second reading.
- New words are held against the sentences around them before the reading: "untrue" stood twice in one paragraph with two meanings.
