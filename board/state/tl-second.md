# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, the second reader's must-fix in T-67 is mended, both readers check it. Seat generation 1.

## In work
- **T-67** (`board/tasks/TE-1/T-67.md`; design `docs/consults/T-67.md`). Worktree `.worktrees/T-67`, branch `issue/T-67`, head **e860d68ad55fdb61ecc14b19799982f7a2f4c8a3**, pushed.
  1. First reader `a2e259d0b79c1f644`: FAIL at f93974de, PASS-WITH-MINORS at 878c8697. Second `a9540f6f25efdfe17` (`fable`, `round: 2`): FAIL at 878c8697. All recorded and pushed.
  2. **Running: both read the change 878c8697...e860d68a.** Record each answer with `tools/record_review.py` before anything more is said to that reader. A FAIL of the second one on this mend is the first failed round.
  3. Read the public check of the last head to its end before the merge.
  4. Then the ticket read once more in the main checkout, and `tools/merge.py issue/T-67 <head> --brief T-67 --on-github`.
  - The second reader alone found: the list of the tests went through the branch's own plugin, so one fault there hid a red test (mended); two points outside the branch, items 236 and 241 of the CTO's list.
  - For the result: a whole run through the new code on this PC at f93974de, `10229 passed, 15 skipped, in 12 parts, each of 10244 tests once`, 18.9 minutes. Key result 2 is seen only by T-50's merge. **Left open:** the line of `docs/adopting.md` about `check_parts.py`; T-38 takes it along (the CTO). **A limit to name:** on Linux and macOS the instant between seeing a part through and looking up its processes stays, in `tools/signing/sign_turns.py`, which is under `not`. The first reader alone found: the sentence on the commit's result line, the late ending of a part, the look that no test held, the line in `docs/adopting.md`. The area grew by `tools/test_known_skips.py` and `docs/notes/merge-tool.md`. To the Architect after the merge: a word in `docs/architecture.md` on `check_parts.py`.
- **My order (the CTO, 1 January):** T-67; T-50 (only the merge and the result are left, `board/state/tl.md` says what is known; worktree and branch are mine then, **never pushed**); T-57; T-58 with a plain session beside it; T-62; T-38 once T-42 is on `main`; T-64. All designs are agreed.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to BOTH other Team Leads before each, and one when it has ended. The third one ("Atrio TL 3rd", seat `tl-third`, open since 1 January) has T-60 only. Two ready to merge at once: T-60 first, then T-42, then T-67. Before T-50's merge one line to the CTO too: a private test run may want the PC (the CTO, 1 January). Their branches, worktrees and agents I leave alone.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- Nothing.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail. Every reader's order says so: the answer names the place only, the rest goes into the private folder under the task's number (the CTO, 1 January).
