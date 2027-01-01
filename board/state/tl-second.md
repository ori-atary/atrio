# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 21:47: T-77 is `built` and stays on `main` (its run was green at 21:44), worktree away, the VS Code Team Lead told. T-61 has ended: merges and tests may go on here. T-68 merges next. T-38 may start and can't be taken yet. No agent and no background command runs. Seat generation 2.

## In work
- **T-68, passed by both readers, merges next (nothing more is changed in it).** It starts the minute "Atrio TL 3rd" writes that the first trial of T-70 at GitHub has ended (began 21:46, about 20 minutes); they hold the next trial back until my line that T-68 has ended, and after it "Atrio TL 1st" waits with two runs of `issue/T-59`. head **4d1d73f592c21516f5a4a73927bf3300894973e1**, worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended** in f90b7453 (the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion, seen red) and in 4d1d73f5 (the page names the CEO's answer, CEO-82). One round. `premerge.py private` clean.
  2. **Left:** both passed 4d1d73f5 (PASS, no findings, recorded). `take T-68` (T-38 down with `wait` first, if it is in work), push, `tools/merge.py issue/T-68 <full head> --brief T-68 --on-github` in the background, output to `<scratch>/t68_merge.txt`; one line to all four roles with the minute from which nobody pushes to `main` (20 minutes after the start), and one when it is in, to the Architect too for the docs. The merge tool will first clean up after my stopped run of T-77 (its branch `issue/candidate-T-77`); `test_merge_config.py` whole runs in it for the first time at this head. For the Architect (told at 20:07): line 289 of `docs/architecture.md` names only the decision of 12 December.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **Next: T-38,** prepared (ticket, design `docs/consults/T-38.md`, `install.py`, both pages read; the facts fit). The CTO, 21:45: it may start, the building and its plain session at the same moment. **`take` refused it at 21:45:** `docs/adopting.md` belongs to T-59, in work at `tl`. Asked the CTO at 21:46: the page out of `area` for now, back and written when T-59 is in, before the readers start. Nothing starts before the answer. *The plain session:* `<private>/team-engine/plain/T-38/start.md` with `T-42/start.md`, `docs/notes/plain-session.md` and the head of `tools/atrio_plain.py`; before the start note where each link in the skills folder leads, since it builds something that installs. Use what is there: `origin`, `installed_version`, `UPSTREAM` and `_paths().run_git` of `skills/atrio/atrio_adopt.py`; `tools/test_git_env.py` refuses any other way to start git. Into `area`: `docs/notes/fetch.md` (the CTO's yes). Along with it: the line of `docs/adopting.md` on `check_parts.py`, and its list of files names the new program. The plain session starts with T-64's `tools/atrio_plain.py`. **The minute it has ended goes to "Atrio TL 1st"** (the CTO, 19:23): their T-65 runs only picked tests until then, and its private merge waits for it.

## Rules of the day
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **T-61 has ended** (21:45): tests run here again. "ATRIO bench team leader" may still write hold: then no merge and no test until "free".
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **T-71 is read ahead** (the CTO, 20:07): four questions stand in its ticket, "Questions before the building"; item 259 is better built before it.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- T-70's first trial, for T-68; the CTO on T-38's page.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order. T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- T-62, T-57, T-58, T-60 are in and built. What T-62 left out is T-76, after T-71. T-58's plain session keeps its folder until T-55 has its numbers; what is kept lies in `<private>/team-engine/plain/T-58/`.

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 23 to 37 minutes.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **No `git pull` in the main checkout** (the CTO's word for all): `git fetch origin main`, then `git merge origin/main`, and `git log -1` before the push.
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail: the place only, the rest in the private folder under the task's number. Every reader's order says so.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it.
- A rule that changes stands in more than one place: search for the old one in the page, the comments and the module's head before the readers do (T-68). Does a design lean on a decision of the CEO's, read that decision's conditions yourself.
- Times come from `date`, numbers from a count, never from a guess. What the judge compares with must not come through the code that is judged (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. `round: 2` means the second reader; the same reader on the mends keeps its number. Record each answer before the next word to that reader.
- One command, one purpose: a hook takes a lone `.` or a pattern beside a git command for a wildcard. Stage by full path; a script goes into a file, never `-` to the interpreter. After a commit, `git fetch` before `git status`.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
