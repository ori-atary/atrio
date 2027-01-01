# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 22:21: T-38 is finished at 011d7fd0 and with its two readers; the tests of `skills/atrio` run here in four parts. T-68 merges since 22:01 with `--on-github`, nobody pushes to `main` from 22:20 until my line. Two agents run. Seat generation 2.

## In work
- **T-68, in work, merges since 22:01, passed by both readers (nothing more is changed in it).** Output: `<scratch>/t68_merge.txt`; broken off: ask the merge tool. Its end goes to all four roles: to "Atrio TL 3rd" for the next trial of T-70, to "Atrio TL 1st" for two runs of `issue/T-59`, to the Architect for the docs; and the minute to "ATRIO bench team leader". Then the result, `built T-68`, worktree and branch away, `take T-38`. head **4d1d73f592c21516f5a4a73927bf3300894973e1**, worktree `.worktrees/T-68`, branch `issue/T-68`, pushed. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended** in f90b7453 (the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion, seen red) and in 4d1d73f5 (the page names the CEO's answer, CEO-82). One round. `premerge.py private` clean.
  2. Both passed 4d1d73f5 (PASS, no findings, recorded); `test_merge_config.py` runs whole in the merge for the first time at this head. For the Architect (told at 20:07): line 289 of `docs/architecture.md` names only the decision of 12 December.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **T-38, in work** (2 x 1, risky, two readers): worktree `.worktrees/T-38`, branch `issue/T-38`, head **011d7fd0646b993312ad858eb934f244f71349be**, not pushed yet (the public check of T-68's merge goes first; `premerge.py private` once more before the push).
  1. **The readers,** started at 22:21: first `a4cf91f4092adb6fb`, second `a5fe0c79ff055f981` (fable). Their orders: `<scratch>/order38_1.md`, `order38_2.md`. The page `docs/adopting.md` came back into `area` at 22:13 (the CTO): only "Upgrade, go back, remove" and the list of files. T-59 changes line 56 there; who merges second takes the other's state in first.
  2. **The plain session ended at 22:33,** not at 22:04 as I first wrote. At 22:04 stood its last commit and its first `success`, and its own test run went on behind it; in two short turns more it read the end (948 passed) and changed nothing. So the version kept at 22:05 is the final one. Its time does not count for T-55 (item 267): its tests ran beside others. `check` ends with LOOK, the same four lines, judged: three are `~/.claude` as text in a search pattern and in what it wrote; the fourth is the interpreter told to read its input, which was empty. No clone, fetch or page of ours. It counts. Its code is not looked at while I build. The skill links still lead to `atrio-installed`.
     - *After both readers have passed:* `pair --team <that head>`, then the comparing reader with `<private>/team-engine/plain/compare.md`; what is kept goes to `<private>/team-engine/plain/T-38/`.
  3. **Tried:** each condition of the program broken one at a time in a copy; what stayed green got a test, seen red. Both commands by hand against the real repository at 22:07: `v2.8` over `v2.7.2` into a scratch config folder, `look` changed no byte, the real links stayed. The whole run of `skills/atrio` at the head: `<scratch>/whole38_1.txt` to `_4.txt`.
  4. **After the run:** one line to "Atrio TL 1st" that it is over, and how T-68 ended: their whole suite and private merge wait for both.
  5. **For the result:** the row "Fetching the newest release" in the status table of `docs/adopting.md` is not written, because the CTO allowed two places only; `docs/manual.md`, line 294, names only the road by the clone (the Architect's).

## Rules of the day
- **Quiet from 01:35 to about 05:00 on 2 January** (the CTO, for T-81): no test, build or merge on this machine, the short tests before a merge neither. Reading, writing and runs at GitHub go on. T-38's tests and those of its readers end before 01:30. **After 05:00 no test here either,** until "Atrio TL 1st" says that the plain sessions of T-42 and T-58 have both ended.
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **T-61 has ended** (21:45): tests run here again. "ATRIO bench team leader" may still write hold: then no merge and no test until "free".
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **T-71 is read ahead** (the CTO, 20:07): four questions stand in its ticket, "Questions before the building"; item 259 is better built before it.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- T-68's merge; T-38's readers.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order. T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- T-62, T-57, T-58, T-60 are in and built. What T-62 left out is T-76, after T-71. T-58's plain session keeps its folder until T-55 has its numbers; what is kept lies in `<private>/team-engine/plain/T-58/`.

## Known and written nowhere
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<scratch>/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 23 to 37 minutes.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- `atrio_plain.py check` says "ended" at the first `result` line, also while a command of the session still runs in the background. It has ended when its process has.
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
