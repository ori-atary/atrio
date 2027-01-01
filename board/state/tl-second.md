# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 10:30: T-50's merge is held by the CTO, T-57 is taken. T-67 is accepted but for the minutes of T-50's merge. Seat generation 1.

## In work
- **T-57** (`board/tasks/TE-1/T-57.md`), taken at 10:30. Worktree `.worktrees/T-57`, branch `issue/T-57`. Size 2 x 1, not risky: one reader.
- **T-50, HELD by the CTO until the CTO lifts it** (1 January: T-60 goes first, then a private test run wants the PC). Not taken. (Private; only the merge and the result are left, it came over from the first Team Lead). Worktree `.worktrees/T-50`, branch `issue/T-50`, **local only, never pushed**, head **cb8766588167c35f09ff0413380fb0b72395fded**, both readers' PASS (f71c94f3, 7924559c). Its papers: `<private>/team-engine/tickets/`, `T-50-result.md` with three marks `@@` to fill; the public ticket gets one neutral line.
  1. **Wait for the first Team Lead's line that T-42's merge has ended** (it began about 10:18, 25 minutes). Until then push nothing outside `board/`.
  2. In that gap, straight on `main`: one line into `docs/notes/merge-tool.md`: the list of tests is read from what a plain collection prints, so a project whose `conftest.py` prints when pytest is set up is refused in parts.
     The Architect pushes docs for T-42 and T-67 in the same gap and tells me when they are on `main`; T-50's merge starts after that, or before it if they take longer than ten minutes (then one line to the Architect first).
  3. Ask the third Team Lead: has T-60 passed by then, the CEO's window and T-60 go first. One line to the first one and to the CTO too: a private test run may want the PC.
  4. `take T-50`, read its ticket once more, look with `git merge-tree` whether it still joins `main` without a conflict (with T-67 it did), then `tools/merge.py issue/T-50 <head> --brief T-50 --local-branch`, in the background. Does git not join them, it needs a new head and both readers again.
  5. **Write down the minutes from start to `main`:** that is key result 2 of T-67 (under 40). It goes into T-67's ticket as a dated line too, and to the CTO.
- **Then my order (the CTO, 1 January):** T-57; T-58, with a plain session beside it (`docs/consults/T-51.md`, start sheet in `<private>/team-engine/plain/T-58/`; if that start is not tried yet, T-62 goes first); T-62 (private); T-38, once T-42 is on `main`; it takes the line of `docs/adopting.md` on `check_parts.py` along; T-64. All designs are agreed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each ("ATRIO team lead task runner" at `tl`, "Atrio TL 3rd" at `tl-third`, which has T-60 only), and one when it has ended. Two ready to merge at once: T-60 first, then T-42, then mine. While anybody merges, nobody pushes outside `board/`. Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- From the first Team Lead: the line that T-42's merge has ended. From the Architect: that the docs are on `main`.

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
