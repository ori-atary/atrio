# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 00:40. The CTO's answer on T-38: mend first, no merge tonight. T-70 merges at GitHub: nothing pushed to `main` from 00:30 until the line of "Atrio TL 3rd". T-59's live try runs on this PC until about 01:30 ("Atrio TL 1st" says when it ends): no test of mine beside it. No agent runs, no background command. Seat generation 2.

## In work
- **T-78, built, waits** (1 x 1, risky, two readers): `.worktrees/T-78`, branch `issue/T-78`, head 0c84916b, **not pushed**. Its one test was green, and red without each of the five fetches; after that only lines were wrapped (same syntax tree), so it runs once more. Then: `premerge.py private`, push, the tests of `tools/test_merge.py`, both readers, merge. T-38 has to wait meanwhile, or T-78: one in work at a time. For the result: `docs/adopting.md` gets its line on git 2.29 with the next change there.
- **T-38, in work, mended and not run:** the round of mends the CTO allowed (the ticket, "Answer: mend first"; the design, last part) is written and committed in the worktree, **not pushed**. Next, when the PC is free:
  a. run `skills/atrio/test_atrio_fetch.py`; then the new tests against the program of 681aaa4b, to see each red;
  b. try both commands by hand with the real repository: does GitHub answer with redirects forbidden;
  c. T-59 goes in first: take its state in, ask the CTO for `docs/adopting.md` in `area`, and write there: what a broken-off change looks like (the two lines), and who is not offered;
  d. the name check, `premerge.py private`, push; then the same two readers, on the change only, each also breaking 1 and 2 off by hand and following the printed line. A FAIL for one of these is the second failed round: back to the CTO.
  What follows here up to "Tried" is from before the mends, and 681aaa4b stays kept for T-55.
  1. **The readers:** first `a4cf91f4092adb6fb`, second `a5fe0c79ff055f981` (fable). Their orders: `<private>/T-38/order38_1.md`, `order38_2.md`.
     - At 011d7fd0 both FAIL (five and seven must-fixes), all mended in one round (5e9dbeca). There the first passed (PASS-WITH-MINORS) and is not asked again; the second said FAIL: all seven gone, and one new fault that a mend had made (finding 13, a damaged marker). All four answers are recorded.
     - **That was the first failed round.** The rule behind it: a value was replaced after its check. Mended at 6511985f: the one check stands where release and commit are final; five forms of a damaged marker are tested, seen red; 118 tests of the place passed.
     - **Passed at 6511985f** by the second (PASS-WITH-MINORS, 23:01, recorded), who had read 5e9dbeca as well. Nothing more is changed in it.
     - **The public check was red at 6511985f** on all systems by one test, `test_repository_name_check` in `tools/rename`: a message began with "ATRIO's". One line reworded (681aaa4b). The second reader passed it (recorded). No test ran here at this head, only the check's own pattern over the six files.
     - **The merge's turn** (the CTO, 2 January, after 00:14; this replaces "when T-59 and T-65 are in"): after T-70's merge the Architect pushes four pages of docs; T-38 merges when those are on `main`, and only if it can end before 01:30, else after 05:00. It needs no `take`. When it is in: one line to the CTO, who takes `docs/adopting.md` out of `area`; only then `take` and `built`. The header is not changed by hand.
     - **T-70 merges since 00:14:** no run of mine at GitHub, and nothing pushed to `main` from 00:30 until the line of "Atrio TL 3rd".
     - **Next, in this order:** (1) the comparison with the plain session, point 2, which the ticket wants before the merge: after T-65's merge; (2) `<private>/T-38/checks.py <head>`: is the public check green on all systems; (3) the merge with `--on-github` after the restart, when T-59 and T-65 are in, or the CTO says otherwise. Its marked tests run on this computer for about a minute, so not from 01:35 to about 05:00. Does T-59's line in `docs/adopting.md` not join by itself, `origin/main` goes in first and the readers look at that place again.
     - *Both found:* the config folder behind a link, the go-back line, the secret in git's settings, the certificate check without a test, a space in the path. *The first alone:* the half-copied release folder, two more protections without a test. *The second alone:* `~` in the page's commands, three refusals without a way out, the plugin's sentence as a must-fix, the words on plugin updates, which release the machine runs.
     - *Left for the result:* the program's temporary folder and its removal are a third copy of what `tools/merge.py` has.
     - The first one's sixth point, one sentence in `plugins/claude-code/README.md`, goes along (in `area` since 22:40). The seventh is the Architect's: the program in the module map of `docs/architecture.md`.
     - *A departure from the design,* agreed by the Architect with a dated line there: where git's settings turn our address into another, the program no longer shows the other one.
     - `take T-38` is refused while T-59 has `docs/adopting.md` in work, so the ticket keeps its old `waits:` line until then; the CTO's word of 22:13 lets the work go on. Only "Upgrade, go back, remove" and the list of files are written there; who merges second takes the other's state in first.
  2. **The plain session ended at 22:33,** not at 22:04 as I first wrote. At 22:04 stood its last commit and its first `success`, and its own test run went on behind it; in two short turns more it read the end (948 passed) and changed nothing. So the version kept at 22:05 is the final one. Its time does not count for T-55 (item 267): its tests ran beside others. `check` ends with LOOK, the same four lines, judged: three are `~/.claude` as text in a search pattern and in what it wrote; the fourth is the interpreter told to read its input, which was empty. No clone, fetch or page of ours. It counts. Its code is not looked at while I build. The skill links still lead to `atrio-installed`.
     - **Compared** by `a260f5d29012e742c`; A was the team's. Kept in `<private>/team-engine/plain/T-38/`: `compared.md`, `plain.patch`, `key.json`, `pair38.txt`, `check-end.txt`. Ours is kept as 681aaa4b. Fault 4 lies in a shared tool: `<private>/T-38/shared-run-git.md`, told to the CTO. Does the CTO say mend: 1, 2, 3, 5, 6, with 8, 13 and 18, each test first and seen red, then both readers; the plain version's code may be read now.
     - *For the result:* some lines of the team's version name T-38 and its design page and could have told the reader whose it is. Its point 19 is T-67's line, point 16 is the design's proof 7, and point 14 is the Architect's.
  3. **Tried:** each condition of the program broken one at a time in a copy; what stayed green got a test, seen red, or went. By hand with the real repository and a scratch config folder at 22:46: `v2.8` over `v2.7.2` and back, each time by the printed line, in PowerShell and in Git Bash, with a space in the path; the machine's links stayed. The whole run of `skills/atrio` at 011d7fd0: 924 passed, 1 skipped; after the mends the test file again and the tests that hold git calls, the payload, the docs and the plugins.
  4. **For the result:** the row "Fetching the newest release" in the status table of `docs/adopting.md` is not written, because the CTO allowed two places only; `docs/manual.md`, line 294, names only the road by the clone (the Architect's).

## Rules of the day
- **Quiet from 01:35 to about 05:00 on 2 January** (the CTO, for T-81): no test, build or merge on this machine, the short tests before a merge neither. Reading, writing and runs at GitHub go on. T-38's tests and those of its readers end before 01:30. **After 05:00 no test here either,** until "Atrio TL 1st" says that the plain sessions of T-42 and T-58 have both ended.
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **T-61 has ended** (21:45): tests run here again. "ATRIO bench team leader" may still write hold: then no merge and no test until "free".
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **T-71 is read ahead** (the CTO, 20:07): four questions stand in its ticket, "Questions before the building"; item 259 is better built before it.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- A free PC (T-59's try, then the quiet from 01:35, then the plain sessions of T-42 and T-58); the end of T-70's merge; T-59, which goes in before T-38.

## Decided, and where
- The new words of all roles: 6d0e6e81. For this seat above all: every question at once before the building, both readers at the same time, nothing changed after a PASS, the line to the CTO before the state file.
- The order and who merges first: `board/tasks/TE-1/TE-1.md`, last lines of the order. T-67's two points outside its branch: items 236 and 241 of `board/BACKLOG.md`.
- T-62, T-57, T-58, T-60, T-68 are in and built. What T-62 left out is T-76, after T-71. T-58's plain session keeps its folder until T-55 has its numbers; what is kept lies in `<private>/team-engine/plain/T-58/`.

## Known and written nowhere
- `<scratch>` may be empty after the restart; what is needed of it lies in `<private>/T-38/`.
- What holds for every Team Lead's seat on this machine stands in `board/state/tl.md`, "Known and written nowhere" and "Lessons".
- The public check of a head is read with `<private>/T-38/checks.py <full head>`: one line for each job. From the merge tool's start to `main` with `--on-github` it was 23 to 37 minutes.
- The plain session and the blind comparison: `<private>/team-engine/plain/T-42/start.md` with `T-58/start.md`. For T-58 5 minutes of building and 20 of comparing.
- `atrio_plain.py check` says "ended" at the first `result` line, also while a command of the session still runs in the background. It has ended when its process has.
- Docker is installed here, and its engine was not running on 1 January.

## Lessons
- **Before a push, `tools/rename/test_name_check.py` too** (two seconds for its test of the repository): it reads every tracked file, so each new file and each message can turn it red (T-38).
- **No `git pull` in the main checkout** (the CTO's word for all): `git fetch origin main`, then `git merge origin/main`, and `git log -1` before the push.
- **A gap in the merge tool, the guard or the public check that is still open** stands in no public record in detail: the place only, the rest in the private folder under the task's number. Every reader's order says so.
- Before a page of docs is changed: its row in `docs/INDEX.md` says whether it waits for the CEO's go. The merge tool does not stop it.
- A rule that changes stands in more than one place: search for the old one in the page, the comments and the module's head before the readers do (T-68). Does a design lean on a decision of the CEO's, read that decision's conditions yourself.
- Times come from `date`, numbers from a count, never from a guess. What the judge compares with must not come through the code that is judged (T-67).
- Tell readers to begin with the header itself, no code fence, no machine path. `round: 2` means the second reader; the same reader on the mends keeps its number. Record each answer before the next word to that reader.
- One command, one purpose: a hook takes a lone `.` or a pattern beside a git command for a wildcard. Stage by full path; a script goes into a file, never `-` to the interpreter. After a commit, `git fetch` before `git status`.
- Is a test that runs at GitHub only said to be seen, say from what: a green job is no look into its log.
