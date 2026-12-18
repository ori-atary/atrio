# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 16:00 UTC. Seat generation 3; re-booted in place 05:50 and 10:24 (after the hand-over
of 09:01). v2.7 (`atrio-20261216-2`) is the one open brief.

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md` (its
  "## Lanes" list names each lane's fixed name and branch; every listed lane has a state line; each bullet starts with
  its UTC time and "Lane <name>:", written in the commit of its event). Reviews in `board/reviews/<branch with / as
  ->-<head8>.md`, with the merge tool's front matter.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Other projects** by placeholder only; sub-project TLs get no action, one line to the CTO (`/cto/34`).
- **Messages to the CTO only for events that change a decision** (the CTO, 10:00 UTC): each exchange costs both windows a
  full context read. Merges, openings, verdicts, rulings needed, overruns; no acks of acks.
- **The CEO's rule while away** (`atrio-20261214-1/cto/5`): build only the DoD; no polish round; measure at each merge.
- **v2.7 rulings steering now** (all in the brief): `/cto/51` (items 114 and 115 full build before the tag; grant 680M
  central, 800M ceiling); `/cto/52` (my plan 102M/153M; each lane opens on its predecessor's report, one line to the
  CTO at each opening; a probe result that changes a gate goes to the Architect first); `/cto/55` (Docs' text part
  waits for Cycle-Text); `/cto/56` (finding 4 of the CEO's `/atrio` window, role skills over about 80 lines, into
  Cycle-Text); `/cto/57` (item 120 widened, a lane before the tag; the standing git rule below; item 121 after the
  tag); `/cto/58` (after `handed-off`, work on from this file in steps no longer than S, keeping it current; never
  wait idle for the compaction); `/cto/43` (drill 4 runs once more on the final main before the tag, about 7M; DoD 4
  allows what the one page lists and the human approves); `/cto/50` (`/atrio` step 6 naming step 7's files waits for
  after the tag unless drill 4's final run shows its false fault). Drill 1 after the tag (`/cto/37`). `/cto/61`: role windows 550,000/400,000.
  `/cto/62`: the CEO accepted consult `atrio-20261218-3`; item 124 is scoped by its parts 3 and 6 (10M/15M, no new
  lane): the gauge's change (`place_lines` without percents, token keys, old keys read one release as a fallback) in
  Gates or a lane right after it, my call, one gauge owner at a time, before the signing run; the standard and two
  skills in Cycle-Text (may open on its predecessor's report); README, vision, picture in Docs' text part; the
  Architect's measure script folds into item 122's tool.
- **Standing brief rule** (`/cto/57`): every worker and reviewer brief says git work happens only in a detached
  worktree or a clone outside the repository, git is never pointed at another checkout, and `GIT_DIR`/`GIT_WORK_TREE`
  are never set. Plus LOCAL.md's machine rules, "not even to print a version" for py/python/python3.

## Work in flight (agent task ids, brief ids)
- **Merged in v2.7:** T 26002e1; Gauge 7fe93ef; Guard 78395cb; S 3f2df79; K 75c393c; **83 dc71a84**; **107 0c57a1b**
  (on the CEO's go); **Records 0fe9553**; **Docs' code part 76c5c45** (required check 5150 passed, 4 skipped).
  The Architect wrote the docs for 83, 107 and Records; it pushes `docs/atrio-check.md`'s three lines and the `-18-1`
  consult line after Docs' code merge (released 09:00).
- **Lane Log MERGED** at 357814f (head 420aecc9; 5197 passed, 4 skipped; merge line in the lane file with its spend,
  17.6M against 15M/22M). Its delta review's S1 and nice 2-3 go into Lane Gates' first step.
- **Switched** to the 400,000 setting at 13:15 (the CEO's `/autocompact 400000`; `/cto/61`, `/cto/63` acked).
- **`/cto/65`** (acked): levers accepted (workers near 150k, a fresh narrow worker per step; Sonnet for fix rounds and
  text; Opus for gate logic and the signing harness's checks; workers run targeted tests only, the merge check is the
  one full run). Gates keeps two top-tier reviews; every other lane one full review; a fix round a delta review of
  its own diff. Re-state the forecast at each merge: sub-agents to the tag 157M central / 230M buffered (sent 16:00),
  plus my window 80M-120M. S4 went to the CEO (CTO recommends the starting number); Cycle-Text's fix carries his
  answer or keeps the sentence. GitEnv's S1 and nice 1 are item 125, after the tag.
- **GitEnv MERGED** at 7c11ace (17.8M vs 6M/9M, 3.0x; overrun sent to the CTO 15:50 with levers: workers capped
  near 150k, Sonnet for fix rounds and text, workers run no full suite; one review per lane is the CTO's call).
- **DRAIN since 15:59 UTC done:** every sub-agent ended (Gates phase 2 `adeb50a2b5b205f79`, Harness delta reviewer
  `a2ceb1f23bc8fc4f5`). **Lane Spend MERGING** at 0e828ac3 (my background merge, output `<scratchpad>/spend-merge.txt`;
  holds asked of the CTO and the Architect). Then at once **Harness's merge** at
  287c2a7dbf9891f7b9dea953e74e91b42fa7a3b0 under the same holds (script: copy `<scratchpad>/merge-spend.sh` with the
  branch and head changed). Re-check either if interrupted. At each: the merge line with spend and the forecast
  (`/cto/65`), then "released" to both.
- **Running** (state lines in the lane file):
  - **Gates** (27M/40M; 36.5M at 15:48 before phase 2's end): phase 1 at 597d0297 FAILED its first top-tier review
    (M1 gate 6 fails closed; record `...-gates-597d0297.md`); phase 2 built at 2e304076 (see the lane file). Hook
    entries for the CEO's `/atrio` window and text for Cycle-Text are in that worker's report (lane line 16:0x).
    Then Lines (re-priced 20M/30M) right after Gates merges.
  - **Gates phase-1 fold (NEXT, after the re-boot):** a fresh Opus worker; first `git merge origin/main` into the
    branch (no rebase: pushed) and add the gauge's `run_git` copy to `tools/test_git_env.py`'s equality test; then review `...-gates-597d0297.md` M1,
    should-fix 1-3, 5 and nices 7-10 (4 and 11 are phase 2's); the check-in rule per `-18-1/architect/7` (944b194):
    the first `booted` of a boot with fewer recipients than other roles is refused once, naming the count and the act;
    a later `booted` passes whatever the count, its line carrying the count, `check` a note only; the profile's read
    only where the file exists. `boot_gate` stays off until my live boot with the gate on; its record to the Architect
    for the harness-facts rows.
  - **Harness:** 287c2a7d PASSED WITH MINORS its delta review (record committed); merges after Spend. A follow-up
    step at Gates' and Lines' merges: its S1 (mark 9 accepts a wrong cut), nices 1-4, the gate names, the line keys.
  - **Spend:** merging (above); its S1/S2 and nices for the backlog.
  - **Cycle-Text** (9.5M/14.5M; 30.7M so far): FAILED at 30ca76a7 (M1: two §8 sentences wait for the compaction).
    Plan: one fix round after Gates phase 2 is built (M1, S2-S8, nices), delta review, the CEO at its head; merge
    after Gates and Lines. S4 (an adopter's starting effective range) asked of the CEO via the CTO. Its first worker
    `aa92906b73b249692` stopped; do not resume it (no full suite: the merge runs it).
  - Docs' text part after Cycle-Text, with the second picture (+1M/1.5M).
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
- **Spend:** at 10:25 every session since 2026-12-16 came to 1,408.7M (CTO 236.3M, Architect 196.8M, TL 754.9M,
  non-seat 220.6M). Earlier: v2.7 about 613M on my side at 09:54 (my window, my sub-agents and my runs added since 03:55's 465M;
  measured at 09:58 by helper: since 2026-12-16 every session here came to 1,386.5M: CTO 228.1M, Architect 190.8M,
  TL 747.0M (main 313.9M, sub-agents 433.1M), non-seat 220.4M (three `/atrio` windows; 478ea6fa 187.5M is the bench TL, brief -17-9, not v2.7);
  since 12-18 00:00 450.3M; sent to the CTO, who splits it by brief; method `<scratchpad>/helper/w.py`). **My window is the
  biggest single cost and no lane estimate counted it:** 130.5M since 00:00 UTC, 89.2M since 05:50 (about 22M an hour
  at about 550k context). Remaining lanes 112M/166M plus my window (one to two days, 100M to 200M). Lever sent to the
  CTO: hand over in place at about 300k (a seat value in the profile: the CEO's).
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
- The last handled: from the CTO `/cto/65` (acked); from the Architect `-16-2/architect/14`.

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
- **Spend** (`/cto/60`, for the CTO's `retro.md`): at every merge the lane file's line gives the lane's estimate
  (central and buffered), its measured spend, its rounds, and the measured total with the role windows counted
  (`<scratchpad>/helper/w.py`, all sessions, by seat; until item 122's tool lands). Item 122 (the script as a tool in
  tools/) is a small lane before the tag: 3M/5M, Sonnet worker plus an Opus review.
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
- [x] Log merged at 357814f; spend measured.
- [x] Holds released, "safe step" sent at 10:27; switched at 13:15.
- [x] GitEnv, Gates, Harness opened 13:16-13:19.
- [ ] Reviews and merges of GitEnv, Gates (2 phases), Harness; then Lines, Spend; Cycle-Text on the CEO's pick.
- [ ] Docs' text part after Cycle-Text; Signing after Gates and Harness; drill 4's final run; the tag; drill 1 after it.
