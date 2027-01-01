# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 15:11: T-72 is taken and being built beside T-62's second reading. Seat generation 1.

## In work
- **T-72, in work at this seat** since 15:11: worktree `.worktrees/T-72`, branch `issue/T-72`. `new` and `check` are read: nothing in them contradicts the design, so there was no question. A reader's own wake-ups carry `origin.kind: task-notification` in its transcript and a real message does not: only the second counts as a message.
- **T-62, put down with `wait`** for its reading and its merge (private: ticket `T-62.md` and design `T-62-design.md` in `<private>/team-engine/tickets/`; risky by the list, size 1 x 1). Worktree `.worktrees/T-62`, branch `issue/T-62`, local head **3c01b3d2130b7f851281bb3985f37b0772068821**, **never pushed before its merge**; commit messages neutral.
  1. **Built, green, tried.** At 8caf3270 all of `tools/test_merge*.py` and `test_skill_copy.py`: 701 passed, 3 skipped, in four parts. The new tests were red without the change (27 red; 7 that hold what stays green); no old test was changed. All three key results tried with the program as its own process in made-up repositories: true.
  2. **The first reader `a29ac424201613a9f` passed 8caf3270 and is not asked again** (the CTO). The second, `a979c5d45541d7dee`, had one must-fix there (recorded); it is mended at the head above with its small ones (211 tests of the two files green, the new one red without the mend). **Running: the same second reader on the mend,** findings into `<private>/team-engine/tickets/T-62-reading-second-3c01b3d2.md`. Record the answer. Passed: change nothing more. Left out of the mends: points 1 and 4 of the first reader's file; they belong together and go to T-68 or a small ticket, privately (to the CTO with the result).
  3. **Its merge: as soon as both readers have passed the head AND the VS Code extension's whole test run has ended** (the CTO passes the line on, or ask "Atrio-vscode-tl team lead"). **It must begin by 15:45 and be over by about 16:30;** can it not begin by then, or T-66 holds the merge lock: leave it until after the restart and T-61, and tell the CTO. One line to both other Team Leads for a quiet PC, `tools/test_check_parts.py` alone right before it (10 seconds in the morning, 41 at noon), then `tools/merge.py issue/T-62 <head> --brief T-62 --local-branch` in the background. Measure its time: key result 2 of T-67 (under 40 minutes; T-50's took 61.5). T-72 goes on beside it with single test files only.
- **T-57** (e824477c) and **T-58** (10a908a0) are built, results in their tickets, worktrees and local branches gone. T-58's plain session: its folder stays until T-55 has its numbers, what is kept lies in `<private>/team-engine/plain/T-58/`.
- **T-60 is in** (05ff0755). The third Team Lead makes live runs of the public check for T-70, one after the other: one line to "Atrio TL 3rd" before any merge with `--on-github`.
- **My order (the CTO, 1 January, 14:36):** T-62 to the end of its readings; **T-72 next, by its number**; T-68 (`docs/consults/T-68.md`, the same files as T-62, so after its merge); T-38 (takes the line of `docs/adopting.md` on `check_parts.py` along); T-64. **T-72** (epic TE-4, design `docs/consults/T-72.md`): it does not touch `merge.py`. The Architect has not read `new` and `check` in `atrio_tasks.py` for it: what contradicts the page goes to the Architect before the building. The page changed after I had its path ("Changed on 2027-01-01", near its end): read it then. When taking it: `tools/atrio_status.py` into its `area` (the Architect).
- **A restart of the PC is planned for about 16:45** (the CTO; the CEO said yes), and T-61, timed, starts at 17:45. The restart ends this window and all that runs in it: before it nothing uncommitted, no agent, no merge under way.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each ("Atrio TL 1st" at `tl`, "Atrio TL 3rd" at `tl-third`), and one when it has ended. The first runs three test files of T-66 since about 13:45, about 20 minutes, and stops it if I ask. Their branches, worktrees and agents I leave alone.
- **No needless push while a merge runs;** a merge need not wait for the branch's own run on GitHub (the CTO).
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- Only the second reader of T-62: the PC is free since 14:42 (the CTO). One line to the CTO when the merge starts, and one with its time when it is in.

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
