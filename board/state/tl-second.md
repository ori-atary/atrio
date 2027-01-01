# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-01, 20:55: T-77 is on `main` since 20:49, not by the merge tool (4e972fb2); the run of its merge decides whether it stays. No agent runs; one background command does, T-77's merge. "ATRIO bench team leader" may write hold: then nobody begins a merge until "free". Seat generation 2.

## In work
- **T-77, in work, passed by both readers, on `main` since 20:49 but not by the merge tool** (1 x 1, risky, TE-4): head **0ff34980**, worktree `.worktrees/T-77`, branch `issue/T-77`, cut from T-72's head c035a71e, not pushed (push after T-72 and T-64 are in, or when GitHub is free), `premerge.py private` clean. Design: the last part of `docs/consults/T-72.md` on `main`, and the Architect's rule in the ticket's last paragraph.
  1. **Built:** the order of the first five rows (`going in`, stopped, `being read`, `waiting`, `in`); what a task waits for stands beside every step; a FAIL that a rebase took off the branch is answered by later passes, held against `merge.py` (`placed` and `check_conditions` look only at commits the branch holds); a main line under `issue/` refuses; a waiver is named as a limit; the two lines without a test have one. Both copies are the same.
  2. **Tests:** whole at 618015e3: 514 passed. After the mends only picked ones, 96 passed, because T-61 runs: `test_atrio_tasks.py` whole is for GitHub, or for here when T-61 has ended. New ones seen red. Changed of T-72's, as ticket and Architect ask: `test_step_waiting_comes_before_all_others` (now `..._before_what_the_records_say`), two assertions in `test_step_being_read` and `test_a_reader_who_was_thanked_before_the_merge_reads_no_more`, `test_another_branch_of_the_task_changes_no_reading`.
  3. **Seen on the real board:** T-66 and T-72 `going in`, T-64 `waiting for its turn`, T-70 `waiting` (it was `being read` from a thanked reader before the mend).
  4. **Readings:** both said FAIL at 618015e3 and passed 0ff34980 with minors, all four recorded. First look, found by both: a second rule for `stopped`. Second only: a thanked reader, no harmless neighbour of the refusal, two lines of the page. Left, found by both, for the CTO's list: no test holds that `at_work` looks only at the branch the reader was told (a trial branch beside it, and a word after the record). That is item 261. The Architect's rule holds for every task: the CTO's word is the ticket's last paragraph.
  5. **How it came in** stays private (the CTO, 20:51): `<private>`, under T-77. Checked: `main` holds exactly the two passed commits; the run tests 66348772, which differs from `main` in board files only.
  6. **My merge runs since 20:48** in the background (`<scratch>/t77_merge.txt`, actions/runs/53183198247). It is slow: GitHub also runs the checks of 4e972fb2 and of the branch. Is the command gone after a compaction, look with `<scratch>/checks.py 66348772d277db06a2f18f4a0ea3168f7a468c03`. Even if green the tool will not push, since `main` moved in code.
     - *Green:* the result says openly that it came onto `main` beside the merge tool and before its tests had ended, and what the run showed, not how (the CTO, 20:51); then `built T-77`, worktree and branch away.
     - *Red:* "Atrio TL 3rd" takes it back at once, and T-77 comes again from a new branch.
     - *Either way one line to the CTO and all three others:* until then they push no code and no docs to `main`. In it the order at GitHub: T-68's merge first (the CTO); then the trial `issue/T-70-mend1` of "Atrio TL 3rd", who would like it before T-68; then the two runs of `issue/T-59` of "Atrio TL 1st", who waits for my line.
  7. **Once it stands:** the minute to "ATRIO bench team leader"; one line to "Atrio-vscode-tl team lead": the order of the rows, and `waiting` stands beside every step (definition of done).
- **T-68, passed by both readers, waits for T-77 (nothing more is changed in it):** head **4d1d73f592c21516f5a4a73927bf3300894973e1**, worktree `.worktrees/T-68`, branch `issue/T-68`, not pushed; merges after T-77. Both readers said FAIL at d241118e, both recorded: first `aff4d4a844f6ac915` (round 1), second `a24a89ce0bab3005d` (round 2, fable). Both found the page's old rule and the CEO's condition; the second alone a lost assertion. No fault in the code.
  1. **Mended** in f90b7453 (the old rule in `docs/merge-tool.md`, two comments in both copies of `merge.py`, the assertion, seen red) and in 4d1d73f5 (the page names the CEO's answer, CEO-82). One round. `premerge.py private` clean.
  2. **Left:** both passed 4d1d73f5 (PASS, no findings, recorded). `take T-68` when T-77 is `built`, push, merge with `--on-github`; `test_merge_config.py` whole runs in it for the first time at this head. For the Architect (told at 20:07): line 289 of `docs/architecture.md` names only the decision of 12 December.
  3. **For the result:** `test_no_re_merge_with_the_projects_own_check` is replaced, as the ticket says; finding A24 and its line in `docs/INDEX.md` still call this open (the Architect's). Whole at d241118e: `test_merge_config.py` 52 passed; `test_skill_copy.py`, `test_merge.py`, `test_merge_github.py` 466 passed, 3 skipped.
- **Next: T-38,** prepared (ticket, design `docs/consults/T-38.md`, `install.py`, both pages read; the facts fit). It starts together with its plain session when T-61 has ended; the CTO says the minute (in the ticket). Use what is there: `origin`, `installed_version`, `UPSTREAM` and `_paths().run_git` of `skills/atrio/atrio_adopt.py`; `tools/test_git_env.py` refuses any other way to start git. Into `area`: `docs/notes/fetch.md` (the CTO's yes). Along with it: the line of `docs/adopting.md` on `check_parts.py`, and its list of files names the new program. The plain session starts with T-64's `tools/atrio_plain.py`. **The minute it has ended goes to "Atrio TL 1st"** (the CTO, 19:23): their T-65 runs only picked tests until then, and its private merge waits for it.

## Rules of the day
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **Until T-61 has ended (22:46 at the latest) no test at all on this PC,** picked ones neither, by me or a reader: push the branch and let GitHub run them. A merge with `--on-github` is allowed; "ATRIO bench team leader" gets the minute it landed. No restart before T-61 has ended, and half an hour's notice.
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **T-71 is read ahead** (the CTO, 20:07): four questions stand in its ticket, "Questions before the building"; item 259 is better built before it.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- T-77's merge; the minute T-61 has ended (the CTO), for T-38.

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
