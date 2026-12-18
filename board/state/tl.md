# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 09:00 UTC. Seat generation 3; re-booted in place 05:50; handed over in place at 09:01
(the gauge's warning at 54 %). v2.7 (`atrio-20261216-2`) is the one open brief.

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md` (its
  "## Lanes" list names each lane's fixed name and branch; every listed lane has a state line; each bullet starts with
  its UTC time and "Lane <name>:", written in the commit of its event). Reviews in `board/reviews/<branch with / as
  ->-<head8>.md`, with the merge tool's front matter.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Other projects** by placeholder only; sub-project TLs get no action, one line to the CTO (`/cto/34`).
- **The CEO's rule while away** (`atrio-20261214-1/cto/5`): build only the DoD; no polish round; measure at each merge.
- **v2.7 rulings steering now** (all in the brief): `/cto/51` (items 114 and 115 full build before the tag; grant 680M
  central, 800M ceiling); `/cto/52` (my plan 102M/153M; each lane opens on its predecessor's report, one line to the
  CTO at each opening; a probe result that changes a gate goes to the Architect first); `/cto/55` (Docs' text part
  waits for Cycle-Text); `/cto/56` (finding 4 of the CEO's `/atrio` window, role skills over about 80 lines, into
  Cycle-Text); `/cto/57` (item 120 widened, a lane before the tag; the standing git rule below; item 121 after the
  tag); `/cto/58` (after `handed-off`, work on from this file in steps no longer than S, keeping it current; never
  wait idle for the compaction); `/cto/43` (drill 4 runs once more on the final main before the tag, about 7M; DoD 4
  allows what the one page lists and the human approves); `/cto/50` (`/atrio` step 6 naming step 7's files waits for
  after the tag unless drill 4's final run shows its false fault). Drill 1 after the tag (`/cto/37`).
- **Standing brief rule** (`/cto/57`): every worker and reviewer brief says git work happens only in a detached
  worktree or a clone outside the repository, git is never pointed at another checkout, and `GIT_DIR`/`GIT_WORK_TREE`
  are never set. Plus LOCAL.md's machine rules, "not even to print a version" for py/python/python3.

## Work in flight (agent task ids, brief ids)
- **Merged in v2.7:** T 26002e1; Gauge 7fe93ef; Guard 78395cb; S 3f2df79; K 75c393c; **83 dc71a84**; **107 0c57a1b**
  (on the CEO's go); **Records 0fe9553**; **Docs' code part 76c5c45** (required check 5150 passed, 4 skipped).
  The Architect wrote the docs for 83, 107 and Records; it pushes `docs/atrio-check.md`'s three lines and the `-18-1`
  consult line after Docs' code merge (released 09:00).
- **Lane Log** (`issue/atrio-20261216-2-log`, `.worktrees/atrio-20261216-2-log`): c64cbec1 PASSED WITH MINORS (top-tier;
  record pushed). **Its fold:** worker `a68d821a5aaa4d86b` stopped on the drain at d3ad0cd2 (the gauge code done;
  the checker, the tests, the mutations and the byte check not done; 3 old tests fail on purpose); a fresh Opus worker
  finished it at 420aecc9 (386 pass, 23/23 mutations, pre-compact equal on 768 inputs); delta review PASSED WITH MINORS (record `...-log-420aecc9.md`; S1 and nice 2-3 proposed for Gates' first step). Live-test fixture: worker `a480b325751fcffae` (Sonnet) builds `<scratch>/atrio-livelog/`; live test PASSED ($1.31); **MERGING at 420aecc9** (output `<scratchpad>/log-merge.txt`; holds asked; re-check if interrupted). The fold: the review's S1 (a resume keeps the state it left and
  returns to it; `check` does not start a cycle at a resume), S2 (a way out of `compacting` with no session-start), S3
  (three fail-open tests), S4 and the Architect's (2) ("boot implied" while gate 6 is off; `check` notes "boot not
  confirmed"), nice 5-7, the transcript's compaction record as the checker's second source of the kind
  (`precomputed: true` = idle), a reserved null field for the state file's write time (`-18-1/architect/6`).
  **Next:** read its head and report; an Opus delta review (git rule in the brief); my live hook test (capped, a
  P1-like fixture from `<scratch>/atrio-probes/` with the branch's gauge, announced); the merge (holds from the CTO and
  the Architect for the whole check).
- **Then, on Log's merge:** open **item 120's lane** (6M/9M, Opus worker + Opus review: one shared helper drops
  inherited `GIT_*` for every git call in tools/ and skills/: atrio_check, the gauge's existing calls, atrio_adopt,
  install.py, the five test files that run `git init`; as merge.py's `_DROPPED_ENV`) and **Lane Gates** (25M/38M, Opus
  worker, top-tier reviews; uses the helper for its own git calls), with **Lane Cycle-Text** (8M/12M, CEO-gated, plus
  finding 4) and **Lane Harness** (15M/22M, on Log's checker) beside Gates. Then **Lane Signing** (my runs: two
  rehearsals 6M/9M, the signing run 28M/42M).
- **For Gates' brief:** the session-start hook's whole output within 9,000 characters (boot line; the CTO's "Next for
  the CEO"; the state file's head with what is left; the board note dropped first; log the sizes); gate 2 for the line
  only (P1), no idle half; gate 1 fails open, its first block in a panel window is the live check; gate 6 on per role
  by a config key written with the skill text; the state file's path a key per role (gates 1 and 3 say nothing where
  absent); the Stop and pre-tool entries here land through the CEO's `/atrio` window (`-18-1/architect/5`, `/6`).
- **Lane Docs' text part** (`issue/atrio-20261216-2-docs-text`): after Cycle-Text; holds the `--board` help text (S1 of
  `docs-88a5c6ef`) and two rare zone spellings (its nice 2).
- **Lane Probes DONE** (P1 retried at the next request, P3 print-mode yes, P4 9,000 characters whole, P5 no in both
  headless forms, P2 skipped; 7.0M); records in `<scratch>/atrio-probes/out/`. **L1, L4 PASS** and the guard's hand
  checks 14 of 14 on the real config (`<scratchpad>/real_hand_checks.py`).
- **Drill 4** ran on 47219d6 (6.92M; stranger check PASS; its line-3 fault folded into 107). Its final run comes on
  the final main before the tag (`/cto/43`): `<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new RUN_UUID.
- **The tag waits for:** the signing run, the docs gate (Docs' text part), drill 4's final run, item 120.
- **Spend:** v2.7 about 593M on my side at 09:00 (550M at 07:57, plus 42.8M since: my window is now near 0.5M a
  request); my plan forecasts about 655M central against 680M and 800M. Measure at every merge.
- **Merged worktrees left for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`,
  `-16-2-t`, `-16-2-gauge`, `-16-2-guard`, `-16-2-s`, `-16-2-k`, `-16-2-83`, `-16-2-107`, `-16-2-records`,
  `-16-2-docs`.

## Messages received, not yet handled
- None (`/cto/58` acked in the hand-over line).

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- 2026-12-18 after the 05:50 re-boot: `-16-2/cto/39` to `/cto/58`, `seat/cto/14`; the Architect's `-16-2/architect/10`,
  `/11`, `-18-1/architect/5`, `/6`, `-18-2/architect/1`, `-17-10/architect/2`.
- The last handled: from the CTO `/cto/59`; from the Architect `-16-2/architect/14`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/spend.py`** `[--since ISO] FILE...`; a sub-agent's transcript is `<session>/subagents/agent-<id>.jsonl`.
  **`<scratchpad>/add_state.py LANES TEXTFILE`** appends state bullets; `{T}` is HH:MM UTC, so write
  "- 2026-12-18 {T} UTC Lane …".
- **`<scratch>/atrio-probes/`** (probes, reader), **`<scratch>/atrio-drills/`** (drills), **`<scratch>/atrio-l14/`**
  (L1-L4 fixture). Older scratch is in git history.

## Honest misses
- 2026-12-18:
  - The 400M spend line was not sent (not measured at S's and K's merges). Measure at every merge.
  - Guessed times twice (02:35, 03:36): use `date -u` or `add_state.py`'s `{T}`.
  - A shell edit with backticks in a double-quoted script ran a command: use script files.
  - Lane 107 round 4: I relayed an adviser's per-file wording where `/cto/43` said per line. Hold every relayed
    addition to the ruling's exact words.
  - The new lanes had no state lines until `--board` showed 5 gaps; a lane gets its state line in the commit that
    lists it.
  - My reviewer brief did not forbid `GIT_DIR`; the index incident followed (repaired 08:55, record in
    `issue-atrio-20261216-2-log-c64cbec1.md`).
- 2026-12-17: details in git history.

## Lessons
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`; `git reset` with no paths only for a broken index. A new file needs `git add` before
  `git commit -- <path>`.
- **A worker cannot force-push** (the guard): after a rebase the TL pushes with `--force-with-lease`.
- **Reviewers' targeted runs include the name check**, in a detached worktree (it needs a checkout).
- **Resumed windows cost more per request;** fix rounds go to fresh narrow agents.
- **CEO-gated text:** I write the sentences, the worker pastes them by script, I diff the pasted lines myself.

## Local procedures
- **Spend:** at each merge and before each round, measure the lane's sub-agents and my window; tell the CTO.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id>`, in the background, behind a wait loop for no
  pytest. The verdict and the lane's "merging on its verdict" line go on `origin/main` first. The CTO and the
  Architect hold every push for the whole check (pushes during 83's check forced a rebuild); my own board commits
  wait too and go up after the merge.
- **The test slot:** one full suite at a time, mine (inside the merge tool).
- **Processes:** stop only my own; report one of unknown origin.
- **Live runs:** mine, capped, one start per command, in a scratch fixture, announced; a sub-agent designs and reads;
  I read every task and hook file first; a run past twice its figure is reported before anything follows.
- **Reviewers:** a model other than the worker's, given requirements, never my conclusion. After two failed rounds:
  options to the CTO, challenged with the Architect. A change past a ruling's words goes to the CTO first.

## Checklist
- [ ] Log fold: its report, the delta review, my live hook test, the merge (measure spend).
- [ ] Item 120 and Gates open on Log's merge; Cycle-Text and Harness beside Gates; one line to the CTO at each.
- [ ] Docs' text part after Cycle-Text; Signing after Gates and Harness; drill 4's final run; the tag; drill 1 after it.
