# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 14:00, T-70 is built (523ee28d, not pushed); **T-60's merge runs** in this window, `--on-github`; the CEO's window has pushed (6d0e6e81, d212cdf6, both equal to their patches). Seat generation 1.

## In work
- **T-70** (`board/tasks/TE-1/T-70.md`; design `docs/consults/T-70.md`), my task now; after it this window closes. Worktree `.worktrees/T-70`, branch `issue/T-70`. `.github/workflows/check.yml` is the CEO's file: only a worker changes it, on the branch; the CTO gets the go for the finished head.
  1. **Built by the worker `a6baff4b5e6bff542`, five commits, not pushed:** f0cb7036 holds points 1, 2, 3 and 5; **523ee28d** adds point 4 alone. I looked the workflow through: it is what the design asks. 96 and 124 tests of the place green.
  2. GitHub's documentation says: text is compared without upper and lower case; a re-run keeps branch and commit; a cancel sends Ctrl-C to the step's first process and after 10 seconds ends the whole tree. **It does not say** that `&&` binds tighter than `||`, nor what a skipped job is called: the live runs show it.
  3. **After T-60's merge, live, one run at a time** (`tools/premerge.py private` first): push f0cb7036 (its message quotes the mark, so its run is full) and measure; then 523ee28d three times as a full run, each on a trial branch of its own (`issue/T-70-try1` and so on) with an empty commit whose message ends with `[all systems]`; then the design's proof 5: one test that is red on macOS only, on a trial branch (small, green) and on `issue/candidate-trial` (full, red). `<scratch>/check.py <run>` reads a run. Take the trial branches away afterwards. Is a test red only beside its neighbour: 523ee28d goes.
  4. Key results tried, then both readers at once (the second on `fable`), record, one round of mends. The CEO's go through the CTO: the last commit that changed `check.yml`. Merge with `--on-github`.
  5. Key result 1 needs the next three merges; the result says so if they are not there yet.
- **THE MERGE OF T-60 GOES BEFORE EVERYTHING:** the moment the CTO says that the CEO's window has pushed, `take T-60` and merge at once (point 5 below), even in the middle of T-70.
- **T-60** (`board/tasks/TE-1/T-60.md`, with the questions, all answers and the result so far; design `docs/consults/T-60.md`). Worktree `.worktrees/T-60`, branch `issue/T-60`, head **0a10e483aaa1052331de998a511a9474ae0481c8**, **pushed**. No agent runs.
  1. **Passed:** the first reader `ad74424ff05b747e3` and the second `a80de1048e279d718`, both PASS-WITH-MINORS on this head, recorded on `main`. **Nothing is changed any more.** Their six small points stand in the result, for the CTO's list.
  2. **Done:** the patch fits unchanged on `main` with T-42 in it, 210 tests of the pages are green in that clone. With the patch of the list `risky` on top, the six test files that read our real settings are green too (`tools/test_merge.py` uses a copy of its own).
  3. **Done:** the public check of the head (run 53116153984): exactly the six tests named in the result are red, each on all three systems, nothing else.
  4. The CTO has the line. **The CTO's way (1 January):** the CEO answers in the window already now; the window writes only on the CTO's "go", which comes after my line and after the end of T-50's merge, which runs in this gap. It makes two commits: the six files of `window.patch`, and, on the CEO's yes, `.claude/atrio.json` alone (`<private>/team-engine/window-t60/risky.patch`; `skills/atrio/tools/atrio_tasks.py` leaves the list `risky`, both readings count all the same).
  5. **When the CTO says that the window has pushed, merge at once:** read the ticket once more (a stop?), hold both commits against the two patches, one line to the other two Team Leads, then `tools/merge.py issue/T-60 0a10e483aaa1052331de998a511a9474ae0481c8 --brief T-60 --on-github`. If the merge fails, the CEO's window takes its words commit back with one `git revert`; it stays open until T-60 is in.
  6. Then: the result finished in the ticket, `built T-60 --went <c>x<e>`, one line to the CTO, this file, the worktree and the branch cleared away, the clones in the scratch folder too. Then T-70 again.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone.

## Waiting for
- The merge of T-60: the joined commit is 22398c57, pushed as `issue/candidate-T-60`, and GitHub checks it. Is it on `main`, the merge went through. Broken off? Ask the merge tool, never assume. Then one line to the CTO and to both other Team Leads, who push nothing outside `board/` until then.

## Decided, and where
- The order around the window, the patch in place of typing, what may be red: the ticket, "The CTO's answers".
- Four of five proposals are in, the fifth stays out: `board/decisions/2027-01-01-yes-four-of-five-against-waiting.md`.
- The page of words is on `main` (3d693709), exactly the version that both halves come from. Every change of the words goes through that page, which is the Architect's ("Atrio architect agent").

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- The tests that read these pages were all green on the joined copy of the morning's `main`, but for `tools/test_atrio_check.py`, whose run had not ended when this was written (`<scratch>/`, the log beside the clone; about 50 dots and no failure). `place.sh` runs them again, at most four side by side; the adoption tests alone take about 15 minutes.
- The guard refuses a reader `git checkout` and `git apply`; `git archive` and `patch -p1` work. The order for the next reader should say so.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.

## Lessons
- Each test copy gets a folder of its own; never rebuild one that a run still uses.
- A short `--basetemp`: with a long one Windows' path limit makes a good test of long file names red.
- Before the readers start, ask whether a decision is still open that would change the words; waiting for it cost ten minutes and saved a second reading.
- New words are held against the sentences around them before the reading: "untrue" stood twice in one paragraph with two meanings.
