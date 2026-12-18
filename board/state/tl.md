# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 18:44 UTC. Seat generation 3; re-booted in place at 17:25 after the hand-over of 16:35. v2.7 (`atrio-20261216-2`) is the one open brief.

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
  290fe6d, Harness 0a3f746 (45.0M vs 15M/22M), **Gates 2bf5064** (62.6M vs 27M/40M; merge line 18:42, released).
- **Gates live checks PASSED** (lane line 18:55; fixture `<scratch>/atrio-livegates/`). **Still owed:** gate 1 in the panel and after a
  peer's turn (interactive windows, not mine to start); `boot_gate`
  stays off everywhere until my live boot with it on (record to the Architect for harness-facts rows). Hook entries
  for the CEO's `/atrio` window: SKILL.md §2 as merged (seven entries; PreCompact maps 75 to 2) and `state_file`
  per role. **Item 128** (`/cto/66`; P1, before the tag, Sonnet, small, about 2M/3M): the delta review's two
  should-fix (a miss logged for a blocked stop; gate 1's boot reason on `stop_hook_active` alone), after Lines; with it my live boot with `boot_gate` on (`/cto/68`); the gate stays off in every shipped default until that passes.
- **Lane Lines RUNNING** (`.worktrees/atrio-20261216-2-lines`, from df1872f; Opus worker `abe2ebd5b75cef503`, brief
  `<scratchpad>/lines-brief.md`; 20M/30M; CEO-gated paths none): the lines in tokens down from `autocompact`, old
  keys one release, printed lines in the names. Then one full review, the merge.
- **Harness follow-up** (after Gates' and Lines' merges, before the signing run; 6M/9M): its delta review's S1 (mark
  9 accepts a wrong cut the hook logs) and nices 1-4, the real gate names for gates 1, 2, 4, 5 in `GATE_EVENTS`, the
  line keys, `TEXT_MARKERS` and `NAMES`; the signing config's window values set at the run; a signing mark for gate 1 in the real role windows (panel, and after a peer's turn; `/cto/68`); `check`'s band for a compaction held by gate 2; the signing run records its Claude Code version (the command line ran 2.1.346 while the panel ran 2.1.348 on 12-18).
- **Lane Cycle-Text fix round 1 BUILT at 62a8b84** (pushed with a lease; delta review `a2b596505cec183cb` runs) (was worker
  `ad7b1e6e5bcef08b7`, brief `<scratchpad>/cycletext-fix-brief.md`; 9M/13M): rebases onto main keeping Gates'
  entries, then M1, S1-S8, S4 by `/cto/67`, the nices; commits WITHOUT pushing: **I push the rebased head with
  `--force-with-lease`**. Then a delta review (3M/5M), then the ping to the CTO (head, the CEO-gated paths
  STANDARD.md, skills/atrio/SKILL.md, compaction-roleopt/SKILL.md, the standard's changed sentences), the CEO's go,
  the merge after Lines.
- **Docs' text part** after Cycle-Text, with the second picture (13.5M/20M); holds `--board` help text (S1 of
  `docs-88a5c6ef`) and two zone spellings.
- **Signing** (re-priced 50M/75M): after Gates, Lines and the Harness follow-up. **Drill 4's final run** (10M/14M)
  on the final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new RUN_UUID). **The tag waits for:**
  the signing run, the docs gate, drill 4's final run. Drill 1 after the tag.
- **Spend:** 1,688.9M every window since 12-16 at 18:42 (CTO 264.8M, Architect 229.5M, TL 963.9M with sub-agents
  592.3M, other 230.8M). Forecast to the tag: sub-agents about 114M central, 169M buffered, plus my window (about
  10M an hour). Lanes ran about 3x their estimates until `/cto/65`'s levers; Spend under them came in on estimate.
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`, `gates`;
  `spend` holds an untracked `scratch_nl/` copy of the Architect's script.

## Messages received, not yet handled
- The CTO (17:45): ping when Cycle-Text's fix round passes its delta review (what to send: above). Before the ping, a narrow
  step adds `/cto/69`'s line (beside the smaller-window sentence: a project whose model window lies close above its
  setting does not switch gate 2 on as it is; bounded by tries, not tokens; item 129 after the tag), with a small delta review.

## Messages sent, not yet acknowledged
- None ("released" sent to both at 17:37).

## Message ids handled since the last hand-over
- 2026-12-18 since the 10:24 re-boot: the CTO's `/cto/61` to `/cto/65` (each acked); the Architect's `seat/architect/20`,
  `/21`, `-16-2/architect/17`, `/18`, `/19`, `-18-1/architect/7`, `atrio-20261218-1/architect/9`, `-16-2/architect/25`-`/28`; the
  CTO's `/cto/66`, `/cto/67` (both acked).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/add_state.py LANES TEXTFILE`** appends state bullets (`{T}` is HH:MM UTC). **`<scratchpad>/merge-*.sh`**
  run `tools/merge.py` for a lane (copy one, change branch and head). **`<scratchpad>/helper/logspend.py`**: each
  sub-agent's total since a time (set inside); `tools/atrio_spend.py agents` does the same now.
- **`<scratch>/atrio-probes/`**, **`<scratch>/atrio-drills/`**, **`<scratch>/atrio-livelog/`** (fixtures).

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
- **A worker cannot force-push** (the guard): it merges main into its branch instead of rebasing.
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
  After two failed rounds: options to the CTO, challenged with the Architect.

## Checklist
- [x] Log, GitEnv, Spend, Harness merged; Gates' second top-tier review passed.
- [x] Gates: fix round 2 and its delta review passed.
- [x] Gates merged.
- [ ] Gates' live checks; Lines (running), its review and merge; item 128; the Harness follow-up.
- [ ] Cycle-Text's fix round (running), my lease push, delta review, the ping, the CEO's go; merge after Gates and Lines; then Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
