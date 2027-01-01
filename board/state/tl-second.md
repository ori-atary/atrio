# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 13:22: T-58 merges; T-62 is built on its branch, its test file runs. Seat generation 1.

## In work
- **T-62** (private: ticket and design in the private folder under its number). Worktree `.worktrees/T-62`, branch `issue/T-62`, **never pushed before its merge**; commit messages neutral, as T-50's were. **Built and committed there, not yet green:** the new tests were red without the change (27 red, 7 that hold what stays green), and run now with it (background command `b6njezo3m`, `<temp>/t62_green.txt`, `test_merge_two_readers.py` and `test_skill_copy.py`). One set-up was mended after that run began: `test_a_fail_under_another_brief_is_answered_by_the_same_readers_later_pass[no list-brief-1]` may be red in it, run it again. Then the other merge tests (`tools/test_merge*.py`), then the readers. Two readers, their findings into the private folder. **Its merge runs all tests here (half an hour or more): only when T-58 and T-60 are in and nothing else is ready** (the CTO), on a quiet PC, `tools/test_check_parts.py` alone right before it.
- **T-58** (`board/tasks/TE-1/T-58.md`, design `docs/consults/T-58.md`, risky: two readers). Worktree `.worktrees/T-58`, branch `issue/T-58`, base **ea4389de7f2ea3011bc09ab2d16531525fda9695**, head **6b88c6c1e9bdc9452ee44501147d96c97049cc55**, pushed. `_page` in `tools/atrio_meeting.py` and its copy; the folder's own page names both places, so a page that moves unties no hands. 851 tests of the three files green; the order of the two places and "no giving way when unreadable" each broken once, a test went red; tried with the command itself.
  - **Both readers pass it at the head above, recorded;** no agent runs. The comparison with the plain session stands in the ticket.
  - **Its merge runs since 13:04** (background command `bihynq2cx`), both other Team Leads have the line. Was it broken off: ask the merge tool, never assume. It ended: one line to both and to the CTO, `open` (below), the result, `built T-58 --went 1x1`, worktree and branch away. T-60 goes right after it.
  - For the CTO's list, with the result: one function for the page's place (after T-66); the gauge says nothing when its setting names a page that is not there; the check does not look at the root without a board folder; the manual's sentence for T-54; `docs/manual.md` changes only on the CEO's go, and the merge tool does not ask for it.
  - For the result too: the second reader proposes a line for `docs/trust.md`, part 3 (the CEO's): a change to a text that `open` writes unties every meeting folder written before it, and the result says so.
  - **Right after its merge:** the meeting's folder on this machine says "Hands NOT tied" until `tools/atrio_meeting.py open <project>` has run again, since its page has new words. So run it then, and tell the CTO; never while a meeting is open.
  - For the result: key result 2, each program that reads the page: `atrio_asks.py`, `atrio_status.py` (asks it), `atrio_check.py`, `atrio_adopt.py` with the gauge's `front_page` look in both places already. A meeting's folder is written again after this, as after each release. Is it worked out "in one way": by the same rule, and a test holds it equal to `_page_rel`; not one function, since the meeting's program imports no neighbour.
  - The plain session's folder stays until T-55 has its numbers; what is kept lies in `team-engine/plain/T-58/`.
- **T-57 is built** (e824477c, result in its ticket); worktree and local branch gone.
  - **The CEO said yes to a restart of the PC.** The CTO gives the moment, at least half an hour before. It ends this window and everything that runs in it: before it nothing uncommitted, no agent, no merge under way.
  - **From now until T-60 is in: no push outside `board/` and no whole test run here** (the CTO, 12:04). A reader with picked tests, and a push of `issue/T-57`, are neither. T-57 was let in before it (the CTO, 12:22).
- **Key result 2 of T-67 was missed in T-50's merge:** 61.5 minutes and not under 40. What is known of the cause stands at the end of T-67's ticket: the PC starts programs several times more slowly than in the morning. No whole run for the number alone; T-62's merge measures it, on a quiet PC, and right before it `tools/test_check_parts.py` alone (10 seconds in the morning, 41 at noon).
- **My order (the CTO, 1 January, about 13:25):** T-58's merge; T-62 to the end of its readings, its merge after T-60's; T-68 (`docs/consults/T-68.md`, the same files as T-62, so after T-62's merge); T-38 (takes the line of `docs/adopting.md` on `check_parts.py` along); T-64. While T-62 waits for its merge, T-38 can be taken. T-69 is dropped; T-70 is the third Team Lead's (the CEO's yes).
- **Until T-70 is in:** no needless push while a merge runs; a merge need not wait for the branch's own run on GitHub (the CTO).
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each ("Atrio TL 1st" at `tl`, "Atrio TL 3rd" at `tl-third`, which has T-60 only), and one when it has ended. Two ready to merge at once: T-60 first, then T-42, then mine. While anybody merges, nobody pushes outside `board/`. Their branches, worktrees and agents I leave alone.
- Each time in this file and in a ticket comes from the clock (`date`), never from a guess: two were ahead of it on 1 January.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- From the third Team Lead: the line that T-60 is in.

## Decided, and where
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order.
- T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- What was left open in T-67: its ticket, "Left open".

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons": how the tests run here, which untracked files are nobody's to commit, what outside the repository is kept.
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. A merge with `--on-github` has the joined commit tested again, so it need not wait for the branch's own check.
- The whole suite in 12 parts takes 19 minutes here; from the merge tool's start to `main` with `--on-github` it was 23.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail. Every reader's order says so: the answer names the place only, the rest goes into the private folder under the task's number (the CTO, 1 January).
- What the judge compares with must not come through the code that is judged: I missed it, the second reader found it (T-67).
- In a reader's header `round: 2` means the second reader. The same reader on the mends keeps `round: 1`.
- Tell readers to begin with the header itself, no code fence, no machine path. Record each answer before the next word to that reader.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it (`docs/manual.md`, T-58; the Architect saw it).
- After a commit, `git fetch` before `git status`: "ahead 1" was only a stale view.
- One command, one purpose: a hook takes a lone `.` beside a `git add` for a wildcard, and `rm` with a pattern beside other words is refused. Stage by full path in a command of its own; a script goes into a file, never `-` to the interpreter.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
