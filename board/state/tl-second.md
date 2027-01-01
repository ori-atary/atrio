# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 09:55, T-67 passed by both readers at e860d68a, its merge runs. Seat generation 1. No sub-agent runs.

## In work
- **T-67** (`board/tasks/TE-1/T-67.md`; design `docs/consults/T-67.md`). Worktree `.worktrees/T-67`, branch `issue/T-67`, head **e860d68ad55fdb61ecc14b19799982f7a2f4c8a3**, pushed.
  1. Both readers PASS at e860d68a: first `a2e259d0b79c1f644` (FAIL f93974de, PASS-WITH-MINORS 878c8697, PASS e860d68a), second `a9540f6f25efdfe17` (`fable`; FAIL 878c8697, PASS e860d68a). All recorded and pushed. No failed round.
  2. **Running since about 09:50: `tools/merge.py issue/T-67 e860d68a... --brief T-67 --on-github`,** about 25 minutes. Was it broken off, ask the tool by the same command. Both other Team Leads know; each gets one line when it has ended.
  3. Then: the line for the notes (below), the worktree and the branch cleared away, `## Result` in the ticket, `built T-67 --went 2x2`, one line to the CTO with the path; one line to the Architect (`docs/architecture.md`: `check_parts.py` judges a merge's suite here too; the second reader's line for `docs/trust.md`, part 2, stands at the end of its first answer).
  - For the result: a whole run through the new code on this PC at f93974de, `10229 passed, 15 skipped, in 12 parts, each of 10244 tests once`, 18.9 minutes. Key result 2 is seen only by T-50's merge. **Left open:** the line of `docs/adopting.md` about `check_parts.py`; T-38 takes it along (the CTO). **A limit to name:** on Linux and macOS the instant between seeing a part through and looking up its processes stays, in `tools/signing/sign_turns.py`, which is under `not`. The first reader alone found: the sentence on the commit's result line, the late ending of a part, the look that no test held, the line in `docs/adopting.md`. The area grew by `tools/test_known_skips.py` and `docs/notes/merge-tool.md`. To the Architect after the merge: a word in `docs/architecture.md` on `check_parts.py`.
- **My order (the CTO, 1 January):** T-67; T-50 (only the merge and the result are left, `board/state/tl.md` says what is known; worktree and branch are mine then, **never pushed**); T-57; T-58 with a plain session beside it; T-62; T-38 once T-42 is on `main`; T-64. All designs are agreed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each, and one when it has ended. The third one ("Atrio TL 3rd", seat `tl-third`, open since 1 January) has T-60 only. Two ready to merge at once: T-60 first, then T-42, then T-67. Before T-50's merge one line to the CTO too: a private test run may want the PC (the CTO, 1 January). Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- Nothing.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail. Every reader's order says so: the answer names the place only, the rest goes into the private folder under the task's number (the CTO, 1 January).
