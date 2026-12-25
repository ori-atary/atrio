---
brief: T-11
branch: issue/T-11-r2
head: 9e0aa7c4cb76b83bdcfe961a16e65e385106c860
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: ad6cc06a2aedf9053
---
**What this change does.** It adds `tools/atrio_tasks.py` (`new`, `check`, `show`), its tests, `docs/tasks.md`, and lines in the index and two tool lists. **Stage 1: pass.** It is wanted, in the right place, no more than asked, and class normal is right.

**Must fix**
1. **`docs/tasks.md:34` is false: "Only the CTO's window makes tickets, and only in the main checkout"** (`tools/atrio_tasks.py`, `may_write`). Three runs wrote a ticket:
   - In the main checkout with a Team Lead's session, `new task x --project board --folder tasks` wrote T-24. Seat files are looked for under `--project`, and a subfolder has none. Plain `new` was refused.
   - In a full clone, plain `new` with a Team Lead's session wrote T-24, the number the main checkout gives next. Seat files are ignored by git, so a clone has none.
   - With the CTO's session, `--folder .worktrees/lane/board/tasks` wrote into a linked worktree.

   Fix: read the seats at git's top folder too, refuse a `--folder` that lies in another checkout, and say in the docs that without seat files (a clone) nobody is refused. Practical harm is small: the first and third need unusual options, and a clone's ticket stays there until pushed. It is a must-fix because the ticket's rule names a false statement, and this is the role refusal.

**Should fix**
- `check` says false things when a list cannot be read. With TE-1's header broken, its tasks are each called "in no list: add it to TE-1's tasks". A UTF-16 `BACKLOG.md` does the same to TE-1, T-21 and T-23. The true fault is named too. Fix: skip "in no list" for a list that could not be read.
- The next `new epic` here gives TE-3, although no TE-2 was made and the directive says VS Code follows as TE-2. The cause is an example, "epics (TE-1, TE-2)", in `board/BACKLOG.md`, an older file of the same name. The docs state the rule, so it is no must-fix. The CTO should know before the next epic; the docs do not say how a number that is only listed gets its ticket.
- A key result written `- text` before the numbered ones is dropped without a word: T-5 with its first result so marked gave "no fault".

**Nice to have**
- A number committed only on a branch that is later deleted is given again (T-60, then T-51). The docs say "used from its first commit"; add "while a branch or tag holds it".
- `approved:` may name the epic's own ticket, and then every word "stands there".
- No test holds the refusal when git times out: with `SubprocessError` taken out of `_git`, the three tests I selected with `-k git` still passed.

**The ticket, line by line**
- Key result 1: met. No number was given twice after a committed deletion, a folder move (committed or not), a move between epics, a number only listed, an unmerged branch or a detached head. A shallow clone, missing git and a missing HEAD refuse.
- Key result 2: met. Each must-have I took out of T-5 and TE-1 was named. On a copy of the real tickets: "19 tickets, no fault", and one true note. The second review's must-fixes are resolved in the forms it gave: an epic in `needs` is refused, and so is a linked worktree.
- Key result 3: met. `show TE-1` alone says: 1 of 21 done, 4 in work, 11 planned in order, 5 without a ticket, size 34, which are risky, and what waits for what. T-4 is next but waits for T-2; T-5 is the first that can start.
- Each refusal has a test: met for what I took out, except the time-out. Linux: by reading only.
- Standard library only, commits nothing, sends nothing: met.
- `docs/tasks.md`: indexed, 90 lines; not true at must-fix 1. The state table matches the program.
- `new` overwrites nothing and writes gaps, no invented text. In the epic only the `tasks:` line changed, with LF, CRLF, mixed ends, a byte-order mark and no last newline.
- Out of scope respected. No machine path, session id or private text in the difference.

**My scenarios,** in scratch repositories: about 75 changed or broken ticket folders through `check` and `show`, no traceback; numbers through moves, branches and four kinds of clone; seats by session, subfolder, clone and worktree; 12 forms of an epic's file. Eight runs at once gave 1 ticket and 7 refusals. A run killed between its two writes left the ticket and the lock; the next `new` named the file to delete, and `check` named the ticket. A bar, Hebrew, an escape and a direction character in a long title did not break `show`.
**Tests, on Windows:** `test_atrio_tasks.py` and `test_known_skips.py`: 173 passed in 250 s. I took out 23 rules one at a time; 22 made a test fail.

**Assumed:** the docs sentence is meant for every way of calling the program, not only the plain one.
**Assumed:** a number that is only mentioned may be skipped, as the docs say.
**Not checked:** runs on Linux and macOS; by reading I saw no fault in separators, letter case or line ends.
**Not checked:** the full suite, the public run, a real git time-out.
**Not checked:** `new` itself on the real repository; I called only its numbering function there, which writes nothing (T-24 and TE-3, about 2 s).

**The ticket as a contract.** Easier: the CTO's rulings under "Acceptance" and the one table of states settled most questions at once. Harder: "main checkout only" does not say what holds in a clone or where no seat file exists. "Next number" does not say whether a mere mention uses a number up.