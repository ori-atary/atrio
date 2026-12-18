# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 21:20 UTC. Seat generation 3; handed over in place at 19:16 and re-booted after the
compaction near 21:10 (setting 400,000, hand-over line 330,000). v2.7 (`atrio-20261216-2`) is the one open brief.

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
- **Merged in v2.7:** T, Gauge, Guard, S, K, 83, 107, Records, Docs' code part, Log 357814f, GitEnv 7c11ace, Spend
  290fe6d, Harness 0a3f746, Gates 2bf5064, **Cycle-Text 63beb2d** (47.6M; the CEO's go `/cto/70`; lane line 20:53).
- **NOW 1, Lane Lines** (`.worktrees/atrio-20261216-2-lines`, head **35928d7**, on e6b1ce3; CEO-gated paths none):
  full review PASS-WITH-MINORS at 22b6ea64 (record `...-lines-22b6ea64.md`); rebase and fix round 1 by Sonnet
  `a6f60e1046ae1f8e7` (ended; 590 targeted tests pass); I rebased once more onto e6b1ce3 (docs only, no conflict) and
  pushed with a lease (lane line 21:15). **Its capped Opus delta review `a18c620eaf069f26e` runs.** Then: the record,
  the verdict line on origin/main, holds from the CTO and the Architect, `<scratchpad>/merge-ct.sh` copied with the new
  branch and head, the merge line with spend, "released". Nice 4 (the signing files' old percent arithmetic) goes to
  the Harness follow-up.
- **NOW 2, `/cto/72`** (acked): the plan for the CEO's next `/atrio` window, `board/briefs/atrio-20261216-2/atrio-window-plan.md`,
  drafted and trialled on a scratch copy of `.claude/` by Opus worker `ae2d84034b2b5d056` (writes to
  `<scratchpad>/atrio-window/`; I read it, then commit the plan). One window: the hooks, roleopt.json after Lines, the
  role skills with `booted` and `boot_gate` together, the agents' wording, the profile's paragraphs; a token figure.
  It opens after Lines and item 128 merge and my live boot with `boot_gate` on passes: **state that order and its
  hours in my next report to the CTO.**
- **Item 128** (`/cto/66`, `/cto/68`; P1, before the tag, Sonnet, about 2M/3M; after Lines): the Gates delta review's
  two should-fix (a miss logged for a blocked stop; gate 1's boot reason on `stop_hook_active` alone), and with it my
  live boot with `boot_gate` on (fixture `<scratch>/atrio-livegates/` as a model); `boot_gate` stays off in every
  shipped default until that passes; its record to the Architect. `/cto/68`: gate 1 in interactive windows is a
  signing mark.
- **Harness follow-up** (after Lines; before the signing run; 6M/9M): its delta review's S1 (mark 9 accepts a wrong
  cut the hook logs) and nices 1-4, the real gate names in `GATE_EVENTS`, the line keys, `TEXT_MARKERS`, `NAMES`; the
  signing config's window values; a signing mark for gate 1 in the real role windows (panel, after a peer's turn;
  `/cto/68`); `check`'s band for a compaction held by gate 2; the run records its harness version; Lines' nice 4.
- **Docs' text part** with the second picture (13.5M/20M, re-priced by `/cto/71`); holds `--board` help text (S1 of
  `docs-88a5c6ef`) and two zone spellings.
- **Signing** (50M/75M, reviews re-priced by `/cto/71`): after Lines, item 128 and the Harness follow-up. **Drill 4's
  final run** (10M/14M) on the final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new RUN_UUID).
  **The tag waits for:** the signing run, the docs gate, drill 4's final run. Drill 1 after the tag.
- **Spend:** 1,780.6M every window since 12-16 at 19:15 (at Cycle-Text's merge). Forecast to the tag: sub-agents about
  90M central, 135M buffered, plus the `/cto/72` plan (about 6M/9M), plus my window (about 10M an hour).
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`, `gates`,
  `cycle-text`; `spend` holds an untracked `scratch_nl/` copy of the Architect's script.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None (the re-boot check-ins went to the CTO and the Architect near 21:13; no ack needed).

## Message ids handled since the last hand-over
- 2026-12-18 since the 10:24 re-boot: the CTO's `/cto/61` to `/cto/65` (each acked); the Architect's `seat/architect/20`,
  `/21`, `-16-2/architect/17`, `/18`, `/19`, `-18-1/architect/7`, `atrio-20261218-1/architect/9`, `-16-2/architect/25`-`/32`; the
  CTO's `/cto/66`-`/cto/72` (each acked).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/add_state.py LANES TEXTFILE`** appends state bullets (`{T}` is HH:MM UTC). **`<scratchpad>/merge-*.sh`**
  run `tools/merge.py` for a lane (copy one, change branch and head). **`<scratchpad>/helper/logspend.py`**: each
  sub-agent's total since a time (set inside); `tools/atrio_spend.py agents` does the same now.
- **`<scratch>/atrio-probes/`**, **`<scratch>/atrio-drills/`**, **`<scratch>/atrio-livelog/`**, **`<scratch>/atrio-livegates/`**
  (fixtures; livegates: run A gates 1, 4, 5; run B gate 2; `read.sh a|b`). **`<scratchpad>/*-brief.md`**: the briefs
  of this session (gates-fix2, lines, cycletext-fix). **`<scratchpad>/atrio-window/`**: the `/cto/72` plan's draft
  and its trial copy of `.claude/`.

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
- [ ] Lines: delta review of fix round 1 at 35928d7, record, merge.
- [ ] `/cto/72`: the window plan drafted, trialled, committed; order and hours to the CTO.
- [ ] Item 128 with the live boot; the Harness follow-up; Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
