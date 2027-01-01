# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, about 10:10, both readers of T-60 read 0a10e483. Seat generation 1.

## In work
- **T-60** (`board/tasks/TE-1/T-60.md`, with my questions, the CTO's and the CEO's answers; design `docs/consults/T-60.md`). Worktree `.worktrees/T-60`, branch `issue/T-60`, head **0a10e483aaa1052331de998a511a9474ae0481c8**, **not pushed**: the program (a15b0639), the five templates, with the CEO's answers 1 to 4 (5 stays out).
  1. The page of words lies changed and not committed in the main checkout (`docs/consults/T-51-T-52-words.md`, the Architect's; pushed after T-67's merge). A copy, the patch for the CEO's window, the program that makes both halves (`words.py`) and the readers' order lie in `<private>/team-engine/T-60/`.
  2. Seen in a joined copy: the patch applies, the tests of the pages are green. On the branch alone exactly six tests are red, in `skills/atrio/test_role_templates.py`; that is meant.
  3. **Running on 0a10e483:** the first reader `ad74424ff05b747e3`, the second `a80de1048e279d718` (`fable`, `round: 2`). Each answer: `tools/record_review.py <id>` before anything is said to that reader, commit, push. Mend what both found in one round, both halves together: the templates and the patch come from the Architect's page, so a mend of words goes through that page first.
  4. Then push the branch and read the public check; tell the CTO "readers passed, patch tried"; the CTO opens the window and holds the other merges; after the window's commit I merge at once with `--on-github`. Before that the patch is tried once more on the newest `main` (`<scratch>/joined.sh`).
  - After T-60 I take nothing further: one line to the CTO.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone (`tl`: T-42, T-50's copy until it goes over; `tl-second`: T-67).

## Waiting for
- Both readers. The second and the first Team Lead: the ends of the merges of T-67 and then T-42, which go first.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.
