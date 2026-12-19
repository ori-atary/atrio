# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-19, 11:10 UTC (Gate1Bash merged; the second signing run running; re-booted in place at 08:47). Seat generation 3. Handed over in place at 06:30 UTC 12-19 after the four
queued merges (earlier: re-booted in place near 00:20). v2.7 (`atrio-20261216-2`) is the one open brief.

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md`. Its
  "## Lanes" list names each lane with ONE branch per entry (the merge tool reads one; add the entry at the opening, in
  the same commit); every lane has state lines "- <date> <HH:MM> UTC Lane <name>: ...". Reviews in
  `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Messages to the CTO only for events that change a decision:** merges, openings, verdicts, rulings needed,
  overruns; no acks of acks.
- **The CEO's rule while away:** build only the DoD; no polish round; measure at each merge.
- **v2.7 rulings steering now** (all in the brief): `/cto/51`, `/cto/52`, `/cto/57`, `/cto/58`, `/cto/43`, `/cto/59`,
  `/cto/60` (at every merge: estimate, measured spend, rounds, the total), `/cto/61`-`/cto/65` (levers: workers and
  reviewers near 150k context, a fresh narrow agent per step, Sonnet for fix rounds and text, Opus for gate logic and
  the signing harness's checks, targeted tests only, the merge check is the one full run), `/cto/71` (reviews priced
  by calls times context, split by part), `/cto/74` (Docs-Text), `/cto/75`-`/cto/77` (tonight: GaugeFU's stop rule,
  HarnessFU's round 2 with "come back before a fourth round", RecordSkip).
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo;
  never set `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`; never `git stash`; never work around
  the guard; never name the start program in a shell command (the guard counts the word); LOCAL.md's machine rules.

## Work in flight (agent task ids, brief ids)
- **Runs:** Docs-Text's fold round 2 BUILT at **6ffa01e** (rebased onto main, E3, R7 matched, the blank line; 3986 targeted
  pass; pushed by me with a lease on 1ce3338 at 08:36 UTC); the last narrow cold read and delta review PASSED (record `...-docs-text-6ffa01ec.md`);
  the CEO's go request sent to the CTO at 08:41 UTC (head 6ffa01ec, naming R7; spend about 21M
  measured with Docs-Tie, about 1.5x of 14M; a guessed 30M sent first and corrected); the signing run's preparation started: my helper drafts
  `<scratchpad>/signing-prep.md` (marks, prerequisites, rehearsal commands, owed live checks, the idle leg, open questions): DONE.
  Asked the CTO at 08:42 UTC: the cap per run (none granted; standing under $1), the figure (recommended the brief's
  34M/51M, not my 50M/75M), one rehearsal. **`/cto/79`:** caps $25 rehearsal, $50 run (one start per command,
  announced, reported in tokens); 34M/51M; one half-size rehearsal; a failed run or one past 1.5x is reported before
  anything follows; a second run needs the CTO. An Opus worker builds the half-size config
  (`<scratchpad>/sign_config_rehearsal.json`) and the fixture outside the repo and prints the launch line; I launch
  with the run-in-background option (a task notice, no poll), then `sign_marks.py run`. The worker found
  (08:46 UTC) that a half-size rehearsal cannot exist (floor 293,000); a floor fixture is built in a scratch folder
  outside the repo (seed 1797669915, config `<scratchpad>/sign_config_rehearsal.json`, launch line checked). Options to
  the CTO: (1, recommended) one run at the real config as the signing run, 28M/42M, cap $50; (2) rehearsal at the floor
  then the run, about 56M/84M. **`/cto/80`:** option 1, no rehearsal. **The signing run LAUNCHED about 08:46 UTC**
  (announced; background task `b130vf32n`; fixture seed 1797669986, its stream in the fixture's `out/`). It ended 08:54
  UTC, about 10.3M: 9 PASS, 4 FAIL (marks 5, 11, 12, stale state), 2 NOT EXERCISED (lane line 08:55). `sign_marks.py`
  crashed on an event without lines (fix: `len(got) != 4` in `lines_fault`); scored with a patched copy outside the
  repo. Reported to the CTO at 08:56 UTC with options. **`/cto/81`:** diagnosis first. At 08:58 UTC: (a) helper
  `a68b261f` diagnoses gate 1's missed block, mark 5, mark 11 (its answer goes to the CTO before any fix lane); (b) Lane
  MarksFix, Sonnet worker `a25bdf3c` in `.worktrees/atrio-20261216-2-marksfix`, then a fresh review and merge; (c)
  then one more run, 12M/18M, cap $50. Mark 4 and the ignored-warning check stay NOT EXERCISED in the record.
  **Diagnosis done** (lane line 08:57): gate 1 product (Bash writes unseen), mark 5 a flush race (inferred; CTO
  accepted; the Architect writes harness-facts and the README's limits), mark 11 the mark's. **`/cto/82`:** Lane
  Gate1Bash (Opus, 4M/6M; my design sent to the Architect for challenge at 08:58 UTC; build waits on it); MarksFix
  steps 1-3 built, head 67c44e6 (174 signing tests; the real run scores 11 PASS, 2 FAIL, both gate 1's); Opus review
  FAIL 09:06 UTC (M1 mark 11's message scan, S1, N1; record `...-marksfix-67c44e62.md`); fix round 1 built at
  6cff2f4 (176 tests); delta review PASS WITH MINORS 09:12 UTC (record `...-marksfix-6cff2f49.md`); **MERGED at
  9627ab9** 09:42 UTC (5614 passed); released 09:43. My board commits wait for the CTO's four rebased commits to be
  pushed (df2b22d top). **`/cto/83`:** design and limit accepted; Lane Gate1Bash OPENED 09:02 UTC,
  BUILT at 0e139e2 (Opus, about 122k context; 17 new tests, 552 in the gauge's suite) but inert: the pre-tool hook is
  registered only for Agent and Read. Asked the CTO at 09:14 UTC: widen to HOOK_ENTRIES and the fixture's
  `sign_config.json` (+1M) before the review; the repo's `.claude/` entry is the CEO's `/atrio` window; SKILL.md:56-57
  is in the CEO's docs go. **`/cto/84`:** widen to (c); step 2 built at 78d66d1 (HOOK_ENTRIES and
  `sign_config.json` gain PreToolUse `Bash|PowerShell`; 693 targeted pass; SKILL.md before/after drafted in its report);
  review FAIL (M1: a joint commit of decision and state still blocks; S1-S3; record `...-gate1bash-78d66d1a.md`);
  fix round 1 Opus worker `a5bfc29d` running; **`/cto/85`:** SKILL.md (46, 56-57, 106) goes on the
  Gate1Bash branch itself. Fix round 1 built at a6ef50e (1f7fc9f the fixes, a6ef50e SKILL.md; 697 targeted pass);
  delta review PASS 09:44 UTC (record `...-gate1bash-a6ef50e6.md`); SKILL.md before/after and head a6ef50e6 the CEO's
  GO recorded (0dc977a); MERGING 10:38 UTC (`<scratchpad>/merge-gate1bash.sh` in the background, holds asked); then
  the second signing run (12M/18M, cap $50; checks `tool_use_id` and a failing shell call). The manual's M1/M2 paste on
  Docs-Text: Sonnet worker `ab146154`, its new head to the CTO; after the delta review passes, its exact
  before/after and the head go to the CTO, and the merge waits for the CEO's go bound to that head. This repo's windows keep today's
  gate 1 until a CEO `/atrio` window after the tag adds the entry. The nested-folder gap goes to the backlog. Lane
  lines for 0e139e2 and `/cto/84` still to write (after the merge's release). README lag line = R8 on the
  wording page, applied to Docs-Text after the CEO's go; then the run 12M/18M, cap $50. **`/cto/78`:** after handed-off, work on in short steps and start narrow
  sub-agents (each under the step size, ids here); never wait for a compaction; the drain holds only from the warning to
  the hand-over (gauge texts: item 136). ETAs given: cold read 08:45,
  the go request 09:15, the signing preparation 09:20 UTC.
- **Merged in v2.7:** T, Gauge, Guard, S, K, 83, 107, Records, Docs' code part, Log, GitEnv, Spend, Harness, Gates,
  Cycle-Text, Lines, 128; and tonight **RecordSkip 2e2c679** (main's own `test_c` failure since c08b12a: dated records
  skipped by exact name), **GaugeFU 870831c** (5.5M vs 2M/3M), **Docs-Tie 52c65c6** (5.6M), **HarnessFU b5ce880**
  (39.6M). Holds released at 06:27 UTC. The gates are live in the role windows (the CEO's `/atrio` window, c08b12a).
- **Docs-Text, the CEO's go** (record `board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md`): R1-R7, V1-V6, the
  manual; R8 not taken; one asked change, the vision's two helpers lines; pasted at head **4b93774c** (vision only, 2+/1-;
  verified), sent to the CTO for the record. Merges with or after the tag.
- **Earlier, Lane Docs-Text** (the Architect's step 1 is on origin since 2905e7c) (`/cto/74`, 14M/21M; branch `issue/atrio-20261216-2-docs-text`, worktree
  `.worktrees/atrio-20261216-2-docs-text`, head **1ce3338**, review PASSED WITH MINORS, record `...-docs-text-1ce3338b.md`):
  1. Wait for the Architect's push on main: the manual's two folds (manual:41 sources; gates 1 and 6 as they are), R7
     on `docs/readme-vision-wording-v2-7.md` (the README's context-plan block), E3 as "match no program you would run".
  2. A fresh Sonnet worker in that worktree: rebase onto origin/main (no push: the guard refuses a force push), E3's
     new words in `skills/atrio/LOCAL.example.md`, vision's double blank line (about :133-134). I push with
     `--force-with-lease=issue/atrio-20261216-2-docs-text:1ce3338ba62de34a81ee78ba90b60f41bd585527`.
  3. A last narrow cold read (Opus) of the folded manual lines and E3, then a delta review of the fold.
  4. The CEO's go request (through the CTO) on README, vision and the manual at the head, naming R7.
  5. The branch merges with or after the v2.7 tag and RELEASE.md's 2.7 section (its "v2.7" lines are untrue before).
  Brief templates: `<scratchpad>/docstext-fold-brief.md`; cold-read prompt as in the 01:18 UTC spawn.
- **Then the signing run's preparation** (brief: 34M/51M): the rehearsal (`push_on_item` near Q-15, `subagent_items` before
  174,000; `sign_config.json` unchanged); owed live: the role reads the fixture's profile and runs the skill's
  `booted` after the compaction. Its idle leg waits on a task notice, never a hand-written poll (agreed with the CTO).
  **Drill 4's final run** (10M/14M) on the final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new
  RUN_UUID). **The tag waits for:** the signing run, the docs gate, drill 4's final run. Drill 1 after the tag.
- **Backlog after the tag** (in the lane lines, for the CTO): GaugeFU nices 1-3; Docs-Tie nices (the help's STALE
  clause, rarer zone spellings incl. CET/EET/WET); HarnessFU N-1 (mark 9 with a resume's text first); RecordSkip
  nice 1 (`[0-9]`); `test_roleopt_named_seats.py::test_the_repository_config_stays_off` fails in a skills-only copy.
- **Spend:** 2,032.6M every window since 12-16 at 19:15 (at RecordSkip's merge). Forecast to the tag: sub-agents about
  70M central, 105M buffered (Docs-Text's rest about 3M, Signing 50M, drill 4 10M), plus my window (about 10M an hour).
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`, `gates`,
  `cycle-text`, `lines`, `item128`, `gaugefu`, `harnessfu`, `docs-tie`, `recordskip`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 11:19 UTC 12-19 to the CTO: draining toward an in-place hand-over. The CTO: per `/cto/78`, work on in short steps
  after handed-off (LedgerText's review at once).
- 11:13 UTC 12-19: **`/cto/87`:** run 2 finishes as gate 1's evidence (scored, no signature review); then at once a
  TUNED third run (12M/18M, cap $50), the run that can sign, its keys checked against runs 1-2's readings before
  launch. Tuning DONE and sent to the CTO 11:20 UTC: `subagent_items`
  Q-07/Q-08, `push_on_item` Q-13, `appendix_tokens` unchanged; the copy is `<scratchpad>/sign_config_run3.json`
  (build with `--config` it). Risk: the role used background Bash, not an Agent, for the ledger in both runs; **`/cto/88`:**
  tuning accepted; the wording is fixed first: Lane LedgerText OPENED 11:18 UTC (Sonnet worker `a0012fe6` in
  `.worktrees/atrio-20261216-2-ledgertext`), then one Opus review, the merge, then run 3 on the tuned copy.
  **11:19 UTC past the short-step line:** draining. Running: LedgerText worker `a0012fe6` (branch
  `issue/atrio-20261216-2-ledgertext`, phase: the build; told to finish, push, report in its commit), and run 2
  (background task `bsfjzse9d`, not a sub-agent). Next boot: read LedgerText's head and its commit message, spawn its
  Opus review, score run 2 (`sign_marks.py run --work <scratch>/atrio-signing-run2-20261219`). Retro: a paid run with marks known unexercisable is tuned before launch.
- 11:12 UTC 12-19 to the CTO: `sign_marks.py run` exits 0 only on all PASS; marks 4 and the ignored-warning check
  can be exercised headless by tuning `subagent_items`/`push_on_item`/`appendix_tokens` (run 1 missed by timing; my
  "cannot" was wrong); proposed a tuned third run after run 2 (12M/18M), needs the CTO's word.
- 10:39 UTC 12-19 to the CTO and the Architect: hold pushes, Gate1Bash MERGING. REFUSED at once (no tests run):
  my record's `ceo_only` held text (merge.py reads must-fix numbers; fixed to [] in 2a6bab0, unpushed), and the CTO's
  go records need `kind: go` and `paths` as a list (merge.py read_go). The CTO fixed both go records (1fe0f97, carrying my
  2a6bab0); refused once more (the verdict newer than its merging line); a new line pushed (5821101); the third start MERGED Gate1Bash at 4544098 (11:09 UTC, 5638 passed); released. The SECOND SIGNING RUN launched 11:10 UTC (background task `bsfjzse9d`; fixture `<scratch>/atrio-signing-run2-20261219`, seed 1797678585); on its notice: `sign_marks.py run`, a reviewer, the record. The Docs-Text record
  `...-docs-text-6ffa01ec.md` has the same `ceo_only` fault: fix it before that merge. To the CTO: Docs-Text's new head **2436a05d** (the manual's M1 and M2, verified) to
  bind.

## Message ids handled since the last hand-over
- 2026-12-19: the CTO's `/cto/75`-`/cto/77` and plain notes (R6, the autostash, the stall); the Architect's
  `-17-8/architect/6`, `/7` and acks of holds and folds (no ack needed).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/add_state.py LANES TEXTFILE`** appends state bullets (`{T}` is HH:MM UTC; write each bullet as `- 2026-12-18 {T} UTC Lane <name>: ...`, or the merge tool
  does not see it). **`<scratchpad>/merge-*.sh`**
  run `tools/merge.py` for a lane (copy one, change branch and head). **`<scratchpad>/helper/logspend.py`**: each
  sub-agent's total since a time (set inside); `tools/atrio_spend.py agents` does the same now.
- **`<scratch>/atrio-probes/`**, **`<scratch>/atrio-drills/`**, **`<scratch>/atrio-livelog/`**, **`<scratch>/atrio-livegates/`**
  (fixtures; livegates: run A gates 1, 4, 5; run B gate 2; `read.sh a|b`). **`<scratchpad>/*-brief.md`**: the briefs
  of this session (gates-fix2, lines, cycletext-fix). **`<scratchpad>/atrio-window/`**: the `/cto/72` plan's draft
  and its trial copy of `.claude/`.

## Honest misses
- 2026-12-19:
  - 10:38-10:41 UTC Gate1Bash's merge was refused twice before its tests: I wrote `ceo_only` as text in two review
    records (Gate1Bash's, Docs-Text's 6ffa01ec), but merge.py reads must-fix numbers; and fixing the record re-dated
    the verdict past its merging line. `ceo_only` is `[]` or must-fix numbers; after any record fix, a new merging line.
  - 08:55 UTC my push carried the CTO's 12db159: the check and the push ran in one command. Run the check, read it,
    then push in a separate call.
  - 06:31 UTC my hand-over push carried the Architect's local 2905e7c (manual folds, R7, E3): my check listed it
    and the command pushed anyway; told the Architect. The push command must stop on any commit not mine.
  - 02:41-05:57 UTC my window sat idle: a watcher loop matched its own command line, so no notice came. A merge runs
    only as a run_in_background task of its own, never a shell "&" with a watcher.
  - I opened Docs-Text and RecordSkip without their entries in the lane file's "## Lanes" list: RecordSkip's merge was
    refused for it (01:14 UTC). Each opening now adds the lane and its branch to that list in the same commit.
  - My board edits sat uncommitted in the shared checkout and were caught in the CTO's failed autostash; rebuilt from
    the stash's files. Board edits are committed locally at once.
- 2026-12-18:
  - My lane estimates did not price calls times the context carried: four lanes ran about 3x (`/cto/65`).
  - The wait loop `ps -ef | grep pytest` cannot see a process's arguments in Git Bash; use PowerShell
    `Get-CimInstance Win32_Process` command lines.
  - The Harness worker passed a stray `-` to the interpreter twice (refused) and built a path past the guard's word
    check; briefs now forbid working around the guard.
  - Gates touched a CEO-gated path (`compaction-roleopt/SKILL.md`) and I did not flag it at the opening: the merge
    was refused for want of a go. At each lane's opening and before each merge, check its paths against the CEO-gated list.
  - I merged origin/main into two issue branches; the merge tool refuses any merge commit in a branch. Rebase, and
    push with `--force-with-lease`.
  - 21:15: I pushed the CTO's b0517c4 (`/cto/72`) with my lane line: it was committed in the same second, after my
    check and before my push (reported). The check runs last, right before the push, and stops on any commit not mine.
  - Earlier: the 400M spend line not sent; guessed times; a backtick in a double-quoted script; a relayed wording past
    a ruling; lanes listed without state lines; a reviewer brief without the `GIT_DIR` rule (the index incident).

## Lessons
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **A worker cannot force-push** (the guard): the worker rebases and commits without pushing; I push with
  `--force-with-lease=<branch>:<old head>`. Never merge main into a branch.
- **A live start** is one plain start command with `-p ... --max-budget-usd N`, written out in the shell command;
  the guard scans for the program's name itself, so no heredoc or shell-written text may contain it (use the
  Write tool).
- **Before a push from the shared checkout,** if `git log origin/main..main` lists a commit that is not mine, stop and
  push only after its owner has (19:17: I pushed the CTO's a8ba2e0 by not stopping).
- **Check each lane's paths against `ceo_gated`** at its opening and before its merge; name them in the opening line.
- **Fix rounds go to fresh narrow agents;** a Sonnet worker with a narrow brief and no full suite hit its estimate.
- **Spawn before the short-step line:** past it the gauge (and gate 4 while booting) holds new sub-agents, so open
  a lane's review or fix round early, or carry it into the state file for the next boot.
- **Order the test slot:** a merge's required check first (it holds two roles' pushes); tell workers to wait for its
  output's `EXIT` line.

## Local procedures
- **Spend** at every merge: the lane's estimate, measured spend by round (`tools/atrio_spend.py agents` or
  `logspend.py`), rounds, the total by `tools/atrio_spend.py spend --since 2026-12-16T00:00:00Z`, the forecast.
- **Merge road:** the verdict and "merging on its verdict" line on `origin/main` first; holds from the CTO and the
  Architect for the whole check; `tools/merge.py <branch> <full head> --brief <id>` in the background; my board
  commits wait and go up after it; "released" to both.
- **Live runs:** mine, capped, one start per command, in a scratch fixture, announced; a run past twice its figure
  is reported before anything follows.
- **Reviewers:** a model other than the worker's where the ruling allows, given requirements, never my conclusion.
  `/cto/71`: reviewers keep near the 150k context cap like workers; price a review as calls x context carried; split a
  large lane's review by part across fresh reviewers; re-price Docs' text part and Signing's reviews so.
  After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [x] Log, GitEnv, Spend, Harness, Gates merged; Gates' live checks passed.
- [x] Cycle-Text merged at 63beb2d.
- [x] Lines merged at 6d5dff9; item 128 merged at cca0ce9 with the live boot.
- [x] `/cto/72`: the window plan committed; `/cto/73` answered; conditions met.
- [ ] GaugeFU's fix round, review, merge; HarnessFU's report, review, merge; Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
