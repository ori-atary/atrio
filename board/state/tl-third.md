# TL state, third seat

Written only by the Team Lead at seat `tl-third`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, the program part of T-60 stands at a15b0639; the templates wait for the Architect's page. Seat generation 1.

## In work
- **T-60** (`board/tasks/TE-1/T-60.md`, with my questions and the CTO's answers; design `docs/consults/T-60.md`). Worktree `.worktrees/T-60`, branch `issue/T-60`, **not pushed**.
  1. Done: a15b0639, the program, its copy, its tests (seen red before), `docs/tasks.md`.
  2. **Waits for the Architect:** the page of words without T-51 (`docs/consults/T-51-T-52-words.md`, still 741fc530). `<scratch>/words.py PAGE ROOT ours|templates` puts the page into our pages or the templates; `<scratch>/trial.sh PAGE` does both in a copy and runs the tests of the pages. Tried with the old page: only the two tests that look for `tools/atrio_plain.py` fail.
  3. Then: the templates, what the CEO decides by itself each in a commit of its own; the patch for the standard and our pages, from the same program; the tests in the joined copy; each key result tried; then both readers, who also hold the patch against the page word for word.
  4. The order around the window: readers pass, the window commits to `main`, I merge at once with `--on-github`. The CTO holds the other merges meanwhile.
  - No push outside `board/` while T-67's merge runs; the second Team Lead says when it has ended.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to the other two Team Leads before each, and one when it has ended. Their branches, worktrees and agents I leave alone (`tl`: T-42, T-50's copy until it goes over; `tl-second`: T-67).

## Waiting for
- The Architect: the page without T-51. The CTO: the CEO's answers on what is decided by itself.

## Known and written nowhere
- `board/state/tl.md`, "Known and written nowhere" and "Lessons", hold for this seat too.
- A gap in the merge tool, the guard or the public check that is still open stands in no public record in detail.
