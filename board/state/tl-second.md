# TL state, second seat

Written only by the Team Lead at seat `tl-second`, rewritten in place; history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2027-01-02, 01:20. T-78 has passed both readers; the two answers on T-38 are due. No test and no merge on this PC from 01:35 to about 05:00, and none begun before that would end in time. Seat generation 2.

## In work
- **T-78, passed, waits for its merge** (1 x 1, risky): `issue/T-78`, head **e9035dc9ce6c6fc49b71283ad25e4b1c7b67e622**. First reader `afa35c4bf55421445` passed 0c84916b, second `a8868e9771d082267` passed e9035dc9 (one sentence of docs later); all recorded and pushed. Nothing more is changed in it. After 05:00, when "Atrio TL 1st" says that the plain sessions of T-42 and T-58 have ended: read the ticket, then `tools/merge.py issue/T-78 <head> --brief T-78 --on-github`. `built` needs `take T-78` first, and that needs T-38 put down. For the result: the second reader alone found the untrue sentence on an older git as a must-fix, the first had it as a should-fix; git 2.29 belongs into `docs/adopting.md`, `README.md`, `docs/facts.md`, `docs/manual.md` and the plugin's README too (none in `area`).
- **T-38, in work, the last round is being read** (2 x 1, risky): `issue/T-38`, head **8f591312**, pushed 01:16. At f9058b81 both readers said FAIL: the eight points gone, one new fault by a mend (a link under a second name). The CTO chose another way (the ticket, last part): the links counted are the installer's. **It is the last round:** a must-fix of whatever kind after it, and nothing is mended; the CTO decides whether T-38 goes in without points 1 and 2. Orders `<private>/T-38/order38_1c.md`, `order38_2c.md`. Record with `bash <private>/T-38/rec.sh <agent id> "<subject>"`.
  Both pass: merge with `--on-github`, not from 01:35 to about 05:00. Whichever of T-59 and T-38 is ready first goes in first; the other takes its state in. `docs/adopting.md` belongs to the change, though the header leaves it out.
  For the result: 79 tests in the file, the relative target skipped here (no right to symbolic links); 25 conditions broken one at a time, all red; walked by hand; `test_only_the_links_...` was turned round (the CTO wants it named).
  What follows here up to "Tried" is from before the mends; 681aaa4b stays kept for T-55.
  1. **The readers:** first `a4cf91f4092adb6fb`, second `a5fe0c79ff055f981` (fable). Their orders: `<private>/T-38/order38_1.md`, `order38_2.md`.
     - At 011d7fd0 both FAIL (five and seven must-fixes), all mended in one round (5e9dbeca). There the first passed (PASS-WITH-MINORS) and is not asked again; the second said FAIL: all seven gone, and one new fault that a mend had made (finding 13, a damaged marker). All four answers are recorded.
     - **That was the first failed round.** The rule behind it: a value was replaced after its check. Mended at 6511985f: the one check stands where release and commit are final; five forms of a damaged marker are tested, seen red; 118 tests of the place passed.
     - **Passed at 6511985f** by the second (PASS-WITH-MINORS, 23:01, recorded), who had read 5e9dbeca as well. Nothing more is changed in it.
     - *Both found:* the config folder behind a link, the go-back line, the secret in git's settings, the certificate check without a test, a space in the path. *The first alone:* the half-copied release folder, two more protections without a test. *The second alone:* `~` in the page's commands, three refusals without a way out, the plugin's sentence as a must-fix, the words on plugin updates, which release the machine runs.
     - *Left for the result:* the program's temporary folder and its removal are a third copy of what `tools/merge.py` has.
     - The first one's sixth point, one sentence in `plugins/claude-code/README.md`, goes along (in `area` since 22:40). The seventh is the Architect's: the program in the module map of `docs/architecture.md`.
     - *A departure from the design,* agreed by the Architect with a dated line there: where git's settings turn our address into another, the program no longer shows the other one.
  2. **The plain session** ended at 22:33 and counts; the version kept at 22:05 is its final one (948 passed). Its time does not count for T-55 (item 267): its tests ran beside others. `check` ends with LOOK, four lines, judged: no clone, fetch or page of ours.
     - **Compared** by `a260f5d29012e742c`; A was the team's. Kept in `<private>/team-engine/plain/T-38/`: `compared.md`, `plain.patch`, `key.json`, `pair38.txt`, `check-end.txt`. Ours is kept as 681aaa4b. Fault 4 is T-84, private.
     - *For the result:* some lines of the team's version name T-38 and its design page and could have told the reader whose it is. Its point 19 is T-67's line, point 16 is the design's proof 7, and point 14 is the Architect's.
  3. **Tried:** each condition of the program broken one at a time in a copy; what stayed green got a test, seen red, or went. By hand with the real repository and a scratch config folder at 22:46: `v2.8` over `v2.7.2` and back, each time by the printed line, in PowerShell and in Git Bash, with a space in the path; the machine's links stayed. The whole run of `skills/atrio` at 011d7fd0: 924 passed, 1 skipped; after the mends the test file again and the tests that hold git calls, the payload, the docs and the plugins.
  4. **For the result:** the row "Fetching the newest release" in the status table of `docs/adopting.md` is not written, because the CTO allowed two places only; `docs/manual.md`, line 294, names only the road by the clone (the Architect's).

## Rules of the day
- **Quiet from 01:35 to about 05:00 on 2 January** (the CTO, for T-81): no test, build or merge on this machine, the short tests before a merge neither. Reading, writing and runs at GitHub go on. T-38's tests and those of its readers end before 01:30. **After 05:00 no test here either,** until "Atrio TL 1st" says that the plain sessions of T-42 and T-58 have both ended.
- **While a merge runs:** pushes of the board alone only, and none at its end (from about 20 minutes after its start until the line that it is in).
- **One at a time on this machine:** whole test runs, merges, live tests; one line to both other Team Leads before each. Their branches, worktrees and agents I leave alone.
- **T-71 is read ahead** (the CTO, 20:07): four questions stand in its ticket, "Questions before the building"; item 259 is better built before it.
- **More than 15 minutes with nothing to do:** one line to the CTO, saying what I wait for.

## Waiting for
- The two readers of T-38 (`a4cf91f4092adb6fb`, `a5fe0c79ff055f981`) at 8f591312; the public checks; the end of the quiet hours.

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
