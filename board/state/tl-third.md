# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 10:28, the first reader passes T-60 at 0a10e483 (recorded, e968e71d). Seat generation 1.

## In work
- **T-60** (`board/tasks/TE-1/T-60.md`, with my questions, the CTO's and the CEO's answers; design `docs/consults/T-60.md`). Worktree `.worktrees/T-60`, branch `issue/T-60`, head **0a10e483aaa1052331de998a511a9474ae0481c8**, **not pushed**: the program (a15b0639), the five templates, with the CEO's answers 1 to 4 (5 stays out).
  1. The page of words is on `main` (3d693709), exactly the version that both halves come from. A copy, the patch for the CEO's window, the program that makes both halves (`words.py`) and the readers' order lie in `<private>/team-engine/T-60/`.
  2. Seen in a joined copy: the patch applies, the tests of the pages are green. On the branch alone exactly six tests are red, in `skills/atrio/test_role_templates.py`; that is meant.
  3. **The first reader `ad74424ff05b747e3`: PASS-WITH-MINORS,** three small points: the rule on untrue sentences beside "the docs true"; who checks a mend when the public check is red after the pass; `wait` where only the design is missing. **Still reading: the second, `a80de1048e279d718`** (`fable`, `round: 2`); record its answer first (`tools/record_review.py <id>`), commit, push.
     - It passes too: change nothing, the three points go into the result and onto the CTO's list.
     - It fails: mend all in one round, both halves together, words through the Architect's page first; the first reader is not asked again unless a new file of the list `risky` comes in.
  4. When the first Team Lead says that T-42's merge has ended: the patch tried on the new `main`, the branch pushed, the public check read (only the six red tests are allowed); tell the CTO "readers passed, patch tried"; the CTO opens the window and holds the other merges; after the window's commit I merge at once with `--on-github`. Before that the patch is tried once more on the newest `main` (`<scratch>/joined.sh`).
  - After T-60 I take nothing further: one line to the CTO.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone (`tl`: T-42, T-50's copy until it goes over; `tl-second`: T-67).

## Waiting for
- The second reader. The first Team Lead: the end of T-42's merge; no push outside `board/` before. T-50's merge comes after T-60 if T-60 has passed by then (asked of the second Team Lead). My own tests of the place on the joined copy (`<scratch>/place.sh`) still run.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.
