# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 11:00: T-50's merge runs (the CTO lifted the hold), T-57 waits for it. T-67 and T-42 are on `main`. Seat generation 1. No agent runs.

## In work
- **T-50's merge runs** (private). `tools/merge.py issue/T-50 cb8766588167c35f09ff0413380fb0b72395fded --brief T-50 --local-branch`, started about 11:00 with its times in its output. Worktree `.worktrees/T-50`, branch **local only, never pushed**. Was it broken off: the same command says where it stands, but a red test is not started again before T-60 is in.
  1. **The moment it ends, whichever way: one line to the CTO, to "Atrio TL 3rd" and to the first Team Lead.** The CEO's window and T-60 wait for it.
  2. The minutes from start to `main` are key result 2 of T-67 (under 40): a dated line in T-67's ticket.
  3. Fill the three marks `@@` in `<private>/team-engine/tickets/T-50-result.md`; one neutral line in the public ticket; `built T-50`; the worktree and the local branch cleared away; a line to the CTO with the path.
- **T-57 waits** for it (`board/tasks/TE-1/T-57.md`). Worktree `.worktrees/T-57`, branch `issue/T-57`, two commits, **not pushed**: the state "then" is read from the last commit that changed a ticket, without `--first-parent`, with one test on a real remote (red without it). **The CTO's yes of 11:03** stands in the ticket: that old test gets one line more in its set-up, and beside it a new case shows the new answer (the leaving out came later than the last ticket change, and what was finished is named all the same). That case is in (9440eeb5), red without the change. Still to do: the file's 60 tests once more at the last commit, take out the second change (`first`) once, `tools/premerge.py private`, push, one reader (its order names that old test and says that open gaps are named by place only), merge `--on-github`.
- **Then my order (the CTO, 1 January):** T-57; T-58, with a plain session beside it (`docs/consults/T-51.md`, start sheet in `<private>/team-engine/plain/T-58/`; if that start is not tried yet, T-62 goes first); T-62 (private); T-38, once T-42 is on `main`; it takes the line of `docs/adopting.md` on `check_parts.py` along; T-64. All designs are agreed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each ("ATRIO team lead task runner" at `tl`, "Atrio TL 3rd" at `tl-third`, which has T-60 only), and one when it has ended. Two ready to merge at once: T-60 first, then T-42, then mine. While anybody merges, nobody pushes outside `board/`. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The end of T-50's merge.

## Decided, and where
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order.
- T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- What was left open in T-67: its ticket, "Left open".

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons": how the tests run here, which untracked files are nobody's to commit, what outside the repository is kept.
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. A merge with `--on-github` has the joined commit tested again, so it need not wait for the branch's own check.
- The whole suite in 12 parts takes 19 minutes here; from the merge tool's start to `main` with `--on-github` it was 23.
- T-57: the two places are `finished` and `_commits(..., "--first-parent", ...)` in `tools/atrio_status.py`; read, nothing built.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail. Every reader's order says so: the answer names the place only, the rest goes into the private folder under the task's number (the CTO, 1 January).
- What the judge compares with must not come through the code that is judged: I missed it, the second reader found it (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. Record each answer before the next word to that reader.
- After a commit, `git fetch` before `git status`: "ahead 1" was only a stale view.
- One command, one purpose: a hook takes a lone `.` beside a `git add` for a wildcard, and `rm` with a pattern beside other words is refused. Stage by full path in a command of its own; a script goes into a file, never `-` to the interpreter.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
