---
brief: T-57
branch: issue/T-57
head: 9440eeb562a681a46e8f0d96c9eb9827a3b237be
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: aac4ba9b428da51cc
---
**What it does:** the status page now takes the tickets "of then" from the last commit before the period that changed something in the tickets' folder. It no longer follows first parents, which led onto the old `main` after a pull request.

**Should it be there?** Yes. It is the repair the ticket asks for, in the right function, and no larger. It rests on rule 6 of `docs/architecture.md` (no branch carries a path under `board/`). Size 2 and not risky is right.

**Key result 1: true, except for the rare case in finding 1.**
- The new test uses a real bare remote, a second clone and real merge commits. With the old program it is red: T-2 is named again.
- My own check was 12 made-up histories with task branches, pull requests, and board commits that fell between a request and the move of `work`. I compared the state the program would pick with the true one at 928 moments. The new way was never wrong; the old way was wrong 881 times.

**Definition of done, "says what it said before": true on this repository's own history.** Old and new way pick the same tickets at all 6,329 moments I compared. Finding 2 is the one exception I found.

**Tests:** all 61 in `tools/test_atrio_status.py` pass at this head. Both new tests are red with the old program.

**Old tests:** one was changed, `test_tickets_that_git_leaves_out_of_an_archive_are_not_known`. It got one line of set-up and its assertions are untouched. The CTO allowed it in the ticket, dated and with the reason. None was removed or switched off.

**Should fix**
1. **`tools/atrio_status.py`, `finished`, the `rev-list` line: a finished task can be missing.**
   - **Input:** T-1 is built and a pull request is merged. T-1 is then reopened and built again, so that the tickets' folder is byte for byte what it was at that request. A second request follows, and the period begins while T-1 was open.
   - **What happens:** the page names nothing as finished. The same steps without a protected branch name T-1.
   - **Why:** when a merge holds the same tickets as its first parent, git follows only that parent and skips the commits on `work` in between. The docstring's "last commit before `start` that changed a ticket" is then not true.
   - **How often:** 13 of 928 moments in histories where states go back and forth. In real use it is rare, because tickets usually gain text. The old program missed it too.
   - **Smallest mend:** add `"--full-history"` to that `rev-list` call, and a test of this case. I tried it: 0 of 928 wrong, still no difference on this repository's history, and the new test and the nearby old ones stay green.

**Minor**

2. **The other direction of the archive case is not named anywhere.**
   - **Input:** `.gitattributes` left the tickets out of an archive when a ticket last changed, and that was lifted later, before the period.
   - **What happens:** the old program named what was finished. The new one says "git does not hand out the tickets of that time".
   - **Weight:** the answer is honest, and it ends once the period begins after a newer ticket change. The CTO's note covers only the opposite direction.
   - **Smallest mend:** one sentence in the ticket's result. No code.

**Outside the ticket's `area`:** `docs/notes/status.md`. The change there is needed, because the old note would now be untrue. Nothing under `not` was touched.

**Load I judged by:** this repository, with about 5,500 commits. The change adds no extra git call.

**Not checked:** a project on a real host with a protected branch, Linux and macOS, and the whole test suite. I ran only this program's tests.