# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, T-60 is built at 12093af0; the two readers start when T-67's merge has ended. Seat generation 1.

## In work
- **T-60** (`board/tasks/TE-1/T-60.md`, with my questions, the CTO's and the CEO's answers; design `docs/consults/T-60.md`). Worktree `.worktrees/T-60`, branch `issue/T-60`, head **12093af0**, **not pushed**: the program (a15b0639) and the five templates.
  1. The page of words lies changed and not committed in the main checkout (`docs/consults/T-51-T-52-words.md`, the Architect's; pushed after T-67's merge). A copy, the patch for the CEO's window, the program that makes both halves (`words.py`) and the readers' order lie in `<private>/team-engine/T-60/`.
  2. Seen in a joined copy: the patch applies, the tests of the pages are green. On the branch alone exactly six tests are red, in `skills/atrio/test_role_templates.py`; that is meant.
  3. **Next:** when the second Team Lead says that T-67's merge has ended, start both readers at once (the second on `fable`), with the CEO's answer to the five proposals or without it. `words.py PAGE ROOT templates "" 1234` puts chosen proposals in. Comes the yes later, the same two readers read only that difference.
  4. Then push the branch and read the public check; tell the CTO "readers passed, patch tried"; the CTO opens the window and holds the other merges; after the window's commit I merge at once with `--on-github`. Before that the patch is tried once more on the newest `main` (`<scratch>/joined.sh`).
  - After T-60 I take nothing further: one line to the CTO.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone (`tl`: T-42, T-50's copy until it goes over; `tl-second`: T-67).

## Waiting for
- The second Team Lead: the end of T-67's merge. The CTO: the CEO's answer to the five proposals.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.
