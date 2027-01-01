# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 21:57: T-38's program and its tests stand on the branch; its plain session runs since 21:48. T-68 merges next, when "Atrio TL 3rd" writes. No agent runs; two background commands do: the plain session and its watcher. Seat generation 2.

## In work
- **T-68, passed by both readers, merges next (nothing more is changed in it).** It starts the minute "Atrio TL 3rd" writes that the first trial of T-70 at GitHub has ended (began 21:46, about 20 minutes); they hold the next trial back until my line that T-68 has ended, and after it "Atrio TL 1st" waits with two runs of `issue/T-59`. head **4d1d73f592c21516f5a4a73927bf3300894973e1**, worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended** in f90b7453 (the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion, seen red) and in 4d1d73f5 (the page names the CEO's answer, CEO-82). One round. `premerge.py private` clean.
  2. **Left:** both passed 4d1d73f5 (PASS, no findings, recorded). `take T-68` (T-38 down with `wait` first, if it is in work), push, `tools/merge.py issue/T-68 <full head> --brief T-68 --on-github` in the background, output to `<scratch>/t68_merge.txt`; one line to all four roles with the minute from which nobody pushes to `main` (20 minutes after the start), and one when it is in, to the Architect too for the docs. The merge tool will first clean up after my stopped run of T-77 (its branch `issue/candidate-T-77`); `test_merge_config.py` whole runs in it for the first time at this head. For the Architect (told at 20:07): line 289 of `docs/architecture.md` names only the decision of 12 December.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **T-38, in work** (2 x 1, risky, two readers): worktree `.worktrees/T-38`, branch `issue/T-38` from **0afa9c62e23f9973d323e631b4559dc84fdb35b1**; no code yet. Design `docs/consults/T-38.md` (its eight points of proof, the tests first and seen red), `install.py` and both pages are read; the facts fit.
  1. **The page:** `docs/adopting.md` is T-59's for now (the CTO, 21:46). It comes back into `area` and is written when T-59 is in, before my readers start.
  2. **The plain session** runs since 21:48 in the folder `T-38` for plain sessions, from the same commit, cap 45; beside it `check --follow`, which ends with STOP at paid use or something of ours: then end the session. After a quarter of an hour (22:03) and at the end look where the three skill links lead: since 21:44 to the installed copy beside this checkout (`atrio-installed`). Has one moved: stop the session, put it back.
     - *When it has ended:* the minute to "Atrio TL 1st" and "Atrio TL 3rd"; `atrio_plain.py check --dir`, then `keep --dir`; look at git's log in its `work`, never at its code while I build. Each line in the log with our address on GitHub is read: a clone, a fetch or a page read there makes the run not count.
     - *After both readers have passed:* `pair --team <that head>`, then the comparing reader with `<private>/team-engine/plain/compare.md`; what is kept goes to `<private>/team-engine/plain/T-38/`.
  3. **Built so far:** `skills/atrio/atrio_fetch.py` (`look`, `get <tag> <commit>`) and `test_atrio_fetch.py`, 25 tests. At the first run 23 passed; the other two were faults of the tests, mended and green alone. Not yet run whole after that. It uses `origin`, `UPSTREAM` and `_paths().run_git` of `atrio_adopt.py`; `tools/test_git_env.py` refuses any other way to start git.
  4. **Still to do:** the whole file once more; each refusal taken out once, to see a test red (the tests were written first, but never ran without the program); `tools/test_git_env.py`, `test_known_skips.py`, `test_release_payload_words.py` and `skills/atrio` whole; both commands once by hand against the real repository with a scratch config folder (proof 7); a fault of the installer in the middle, and `get` once more; two lines in `docs/releases.md` (before each release the change of the gauge under an open window is tried again, both ways; the note says what the new gauge does to a project that stays behind) and "How an upgrade goes" there; `docs/notes/fetch.md` into `area`; then `docs/adopting.md` with T-67's line and the list of files.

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
