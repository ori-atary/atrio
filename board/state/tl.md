# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 19:16 UTC. Seat generation 3; handed over in place at 19:16 (past the short-step line
at 18:58, 286k; setting 400,000, hand-over line 330,000). v2.7 (`atrio-20261216-2`) is the one open brief.

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md` ("## Lanes"
  names each lane and branch; every lane has a state line; each bullet starts with its UTC time and "Lane <name>:",
  written in the commit of its event). Reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge
  tool's front matter.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Messages to the CTO only for events that change a decision:** merges, openings, verdicts, rulings needed,
  overruns; no acks of acks. Other projects by placeholder only.
- **The CEO's rule while away:** build only the DoD; no polish round; measure at each merge.
- **v2.7 rulings steering now** (all in the brief): `/cto/51` (items 114 and 115 in full before the tag; an overrun
  past 1.5x is news within the hour); `/cto/52` (each lane opens on its predecessor's report, one line to the CTO; a
  result that changes a gate's design goes to the Architect first); `/cto/57` (the git rule below; item 121 after
  the tag); `/cto/58` (after `handed-off`, work on in short steps, never wait for the compaction); `/cto/43` (drill
  4 once more on the final main); `/cto/59` (the signing run waits for Log's S1, now folded in Gates phase 1);
  `/cto/60` (at every merge: estimate, measured spend, rounds, the total with every window); `/cto/61`-`/cto/64`
  (windows 550,000/400,000; item 124 by consults `-18-3` and `-18-4`, the CEO's names with "the short-step line";
  identifiers in code are mine); **`/cto/65`** (levers: workers near 150k context, a fresh narrow worker per step;
  Sonnet for fix rounds and text; Opus for gate logic and the signing harness's checks; workers run targeted tests
  only, the merge check is the one full run; Gates keeps two top-tier reviews, every other lane one full review, a
  fix round a delta review of its own diff; the forecast re-stated at each merge). GitEnv's S1 and nice 1 are item
  125, after the tag.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo;
  never point git at another checkout; never set `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_COMMON_DIR`;
  never work around the guard; LOCAL.md's machine rules ("not even to print a version" for py/python/python3).

## Work in flight (agent task ids, brief ids)
- **Running after `handed-off`:** Cycle-Text fix round 2 BUILT at a1f5f0a (worker `a01769b7feec5d4a5`, ended); its Fable delta
  review FAILED on one clause (my wording); round 3 at **af10dc7d PASSED** (record `...-af10dc7d.md`); **the ping went to the CTO
  at 19:44**; waiting for the CEO's go. Lines' full review (Fable) `a43f2342dcce66698` runs (19:45). (NEXT 1; it pushed its
  own head). Lines' worker `abe2ebd5b75cef503` ended (branch pushed).
- **Merged in v2.7:** T, Gauge, Guard, S, K, 83, 107, Records, Docs' code part, Log 357814f, GitEnv 7c11ace, Spend
  290fe6d, Harness 0a3f746 (45.0M vs 15M/22M), Gates 2bf5064 (62.6M vs 27M/40M; live checks PASSED, lane line 18:55).
- **NEXT 1, Lane Cycle-Text fix round 2** (`.worktrees/atrio-20261216-2-cycle-text`, head **62a8b84**, rebased on
  df1872f; it FAILED its delta review, record `...-cycle-text-62a8b84c.md`). One narrow Sonnet worker, about 2M/3M:
  M1 gate 1's record (the gauge sees a sent message, a spawn or a tool write of a project file; a commit or push made
  in a shell is not seen; pin it), M2 `/cto/69`'s line beside the smaller-window sentence (a project whose model
  window lies close above its setting does not switch gate 2 on as it is), should-fix 1-7 and nice 1 (all in the
  record), every other line byte for byte. The branch is pushed, so a plain push works now. Then a Fable delta review
  of that diff only; then **the ping to the CTO** (head; CEO-gated paths `skills/atrio/STANDARD.md`,
  `skills/atrio/SKILL.md`, `skills/compaction-roleopt/SKILL.md`; the changed STANDARD sentences: the record's list
  plus round 2's); the CEO's go; the merge, **first** (see Lines).
- **NEXT 2, Lane Lines** (review PASS-WITH-MINORS at 22b6ea64, record `...-lines-22b6ea64.md`; rebase and fix round 1, Sonnet
  `a6f60e1046ae1f8e7`, commits without pushing: I push with a lease, then a capped Opus delta review, then the merge) (`.worktrees/atrio-20261216-2-lines`, head **22b6ea6**, from df1872f; 16.7M vs 20M/30M;
  CEO-gated paths none; lane line 19:15): one full review (Fable; the Architect (`-16-2/architect/32`) has no objection to
  the alarm at the setting and the 10,000-token repeat; the reviewer checks that the alarm text names both ways a window
  gets its setting (the launch flag, or the settings files for a panel window); it judges the alarm at the setting and the
  10,000-token repeat, both past the brief). **Merge order:** Cycle-Text first; then Lines rebased onto main with
  Cycle-Text's strict xfail marker (`test_atrio_templates.py`, "Lane Lines gives the gauge...") removed, since a strict
  xfail that passes fails; a rebase check; then the merge.
- **Item 128** (`/cto/66`, `/cto/68`; P1, before the tag, Sonnet, about 2M/3M; after Lines): the Gates delta review's
  two should-fix (a miss logged for a blocked stop; gate 1's boot reason on `stop_hook_active` alone), and with it my
  live boot with `boot_gate` on (fixture `<scratch>/atrio-livegates/` as a model); `boot_gate` stays off in every
  shipped default until that passes; its record to the Architect.
- **Harness follow-up** (after Lines; before the signing run; 6M/9M): its delta review's S1 (mark 9 accepts a wrong
  cut the hook logs) and nices 1-4, the real gate names in `GATE_EVENTS`, the line keys, `TEXT_MARKERS`, `NAMES`; the
  signing config's window values; a signing mark for gate 1 in the real role windows (panel, after a peer's turn;
  `/cto/68`); `check`'s band for a compaction held by gate 2; the run records its harness version (the command line
  ran 2.1.346, the panel 2.1.348 on 12-18).
- **Docs' text part** after Cycle-Text, with the second picture (13.5M/20M); holds `--board` help text (S1 of
  `docs-88a5c6ef`) and two zone spellings.
- **Signing** (50M/75M): after Lines, item 128 and the Harness follow-up. **Drill 4's final run** (10M/14M) on the
  final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new RUN_UUID). **The tag waits for:** the
  signing run, the docs gate, drill 4's final run. Drill 1 after the tag.
- **Spend:** 1,741.7M every window since 12-16 at 19:15. Forecast to the tag: sub-agents about 100M central, 150M
  buffered (Cycle-Text round 2 and its review, Lines' review and rebase check, item 128 and the live boot, the Harness
  follow-up, Docs' text part, Signing, drill 4), plus my window (about 10M an hour).
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`, `gates`;
  `spend` holds an untracked `scratch_nl/` copy of the Architect's script.

## Messages received, not yet handled
- None (the CTO's ping request of 17:45 was answered at 19:44).

## Messages sent, not yet acknowledged
- "TL handing over in place" to the CTO and the Architect at 19:16 (no ack needed).

## Message ids handled since the last hand-over
- 2026-12-18 since the 10:24 re-boot: the CTO's `/cto/61` to `/cto/65` (each acked); the Architect's `seat/architect/20`,
  `/21`, `-16-2/architect/17`, `/18`, `/19`, `-18-1/architect/7`, `atrio-20261218-1/architect/9`, `-16-2/architect/25`-`/32`; the
  CTO's `/cto/66`-`/cto/69` (each acked).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/add_state.py LANES TEXTFILE`** appends state bullets (`{T}` is HH:MM UTC). **`<scratchpad>/merge-*.sh`**
  run `tools/merge.py` for a lane (copy one, change branch and head). **`<scratchpad>/helper/logspend.py`**: each
  sub-agent's total since a time (set inside); `tools/atrio_spend.py agents` does the same now.
- **`<scratch>/atrio-probes/`**, **`<scratch>/atrio-drills/`**, **`<scratch>/atrio-livelog/`**, **`<scratch>/atrio-livegates/`**
  (fixtures; livegates: run A gates 1, 4, 5; run B gate 2; `read.sh a|b`). **`<scratchpad>/*-brief.md`**: the briefs
  of this session (gates-fix2, lines, cycletext-fix).

## Honest misses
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
- [ ] Cycle-Text: fix round 2, delta review, the ping, the CEO's go, the merge (first).
- [ ] Lines: review, rebase onto Cycle-Text without the xfail, rebase check, merge.
- [ ] Item 128 with the live boot; the Harness follow-up; Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
