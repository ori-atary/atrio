# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 12:37: T-57 merges; T-58 passed both readers, a fresh reader compares it with the plain session's. Seat generation 1.

## In work
- **T-58** (`board/tasks/TE-1/T-58.md`, design `docs/consults/T-58.md`, risky: two readers). Worktree `.worktrees/T-58`, branch `issue/T-58`, base **ea4389de7f2ea3011bc09ab2d16531525fda9695**, head **2de69c0de0e1632a6119a0b673bbdc1efb94e548**, pushed. `_page` in `tools/atrio_meeting.py` and its copy; the folder's own page names both places, so a page that moves unties no hands. 851 tests of the three files green; the order of the two places and "no giving way when unreadable" each broken once, a test went red; tried with the command itself.
  - **Both readers pass it at the head above,** all three answers are recorded (`board/reviews/issue-T-58-*`). The first found one small point, mended; the second found none (for the trial in the result). **Running: the comparing reader,** "Compare two versions"; the pair lies beside the plain session's copy, the key is opened only after its answer. That answer goes as `compared.md` into `team-engine/plain/T-58/`, with `key.json`. Then the lines in the ticket, then `tools/merge.py issue/T-58 <head> --brief T-58 --on-github`.
  - For the result too: the second reader proposes a line for `docs/trust.md`, part 3 (the CEO's): a change to a text that `open` writes unties every meeting folder written before it, and the result says so.
  - **Right after its merge:** the meeting's folder on this machine says "Hands NOT tied" until `tools/atrio_meeting.py open <project>` has run again, since its page has new words. So run it then, and tell the CTO; never while a meeting is open.
  - For the result: key result 2, each program that reads the page: `atrio_asks.py`, `atrio_status.py` (asks it), `atrio_check.py`, `atrio_adopt.py` with the gauge's `front_page` look in both places already. The last sentence of `docs/notes/project-copy.md` becomes untrue: the Architect takes it out (the ticket). A meeting's folder is written again after this, as after each release. Is it worked out "in one way": by the same rule, and a test holds it equal to `_page_rel`; not one function, since the meeting's program imports no neighbour.
  - **The plain session has ended** (12:22 to 12:27, plain, nothing outside, no paid use), its change is kept unread in the private start sheet's folder. Once BOTH readers have passed mine: steps 6 and 7 of `team-engine/plain/T-42/start.md`, base ea4389de, the comparing reader with `compare.md`, then `## Beside a plain session` in the ticket. I read none of its code before.
- **T-57** (`board/tasks/TE-1/T-57.md`, with the CTO's yes of 11:03). Worktree `.worktrees/T-57`, branch `issue/T-57`, head **9805bbbceb5abe38f37fb0ed9c8477fc60e691cb**, pushed. The state "then" on the status page is read from the last commit that changed a ticket, without `--first-parent` and with `--full-history`. All 61 tests of the file green at this head; the case of the mend was red without it.
  1. **Read to the end, both answers recorded:** round 1 PASS-WITH-MINORS at 9440eeb5, the mend PASS at 9805bbbc (`board/reviews/issue-T-57-9805bbbc-aac4ba9b.md`). Its header says `round: 2` because I asked for it; it is the SAME reader on the mend, no second one, and its text says so. The result says it too.
  2. **Its merge runs** since about 12:22 (background command `bv4q006oh`; the candidate is GitHub's run 53125200873). Was it broken off: ask the merge tool, never assume. It ended: one line to both other Team Leads and the CTO, `take T-57` (T-58 down for that moment), the result, `built T-57 --went 2x1`, worktree and branch away.
  3. For the result: one old test got one line more in its set-up (`test_tickets_that_git_leaves_out_of_an_archive_are_not_known`), and a new case beside it shows the new answer. The reader's finding 2, one sentence: where `.gitattributes` left the tickets out when one last changed and that was lifted later, the page now says "git does not hand out the tickets of that time", until a ticket changes again. `docs/notes/status.md` was changed too, outside `area`, because its old line became untrue. Not tried: a real project with a protected branch. The git question takes about 0.1 seconds here, with the option and without.
  - **A restart of the PC is proposed to the CEO,** right after T-60 is in. Nobody prepares for it before the CEO's yes (the CTO).
  - **From now until T-60 is in: no push outside `board/` and no whole test run here** (the CTO, 12:04). A reader with picked tests, and a push of `issue/T-57`, are neither. T-57 was let in before it (the CTO, 12:22).
- **Key result 2 of T-67 was missed in T-50's merge:** 61.5 minutes and not under 40. What is known of the cause stands at the end of T-67's ticket: the PC starts programs several times more slowly than in the morning. No whole run for the number alone; T-62's merge measures it, on a quiet PC, and right before it `tools/test_check_parts.py` alone (10 seconds in the morning, 41 at noon).
- **Then my order (the CTO, 1 January):** T-57; T-58, with a plain session beside it (`docs/consults/T-51.md`, start sheet in `<private>/team-engine/plain/T-58/`; if that start is not tried yet, T-62 goes first); T-62 (private); T-38, once T-42 is on `main`; it takes the line of `docs/adopting.md` on `check_parts.py` along; T-64. All designs are agreed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each ("ATRIO team lead task runner" at `tl`, "Atrio TL 3rd" at `tl-third`, which has T-60 only), and one when it has ended. Two ready to merge at once: T-60 first, then T-42, then mine. While anybody merges, nobody pushes outside `board/`. Their branches, worktrees and agents I leave alone.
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
- T-57: the two places are `finished` and `_commits(..., "--first-parent", ...)` in `tools/atrio_status.py`; read, nothing built.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail. Every reader's order says so: the answer names the place only, the rest goes into the private folder under the task's number (the CTO, 1 January).
- What the judge compares with must not come through the code that is judged: I missed it, the second reader found it (T-67).
- In a reader's header `round: 2` means the second reader. The same reader on the mends keeps `round: 1`.
- Tell readers to begin with the header itself, no code fence, no machine path. Record each answer before the next word to that reader.
- After a commit, `git fetch` before `git status`: "ahead 1" was only a stale view.
- One command, one purpose: a hook takes a lone `.` beside a `git add` for a wildcard, and `rm` with a pattern beside other words is refused. Stage by full path in a command of its own; a script goes into a file, never `-` to the interpreter.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
