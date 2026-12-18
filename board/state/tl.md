# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 18:06 UTC. Seat generation 3; re-booted in place at 17:25 after the hand-over of 16:35. v2.7 (`atrio-20261216-2`) is the one open brief.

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
- **Merged in v2.7:** T, Gauge, Guard, S, K, 83, 107, Records, Docs' code part, Log 357814f, GitEnv 7c11ace (17.8M vs
  6M/9M), Spend 290fe6d (3.0M vs 3M/5M), **Harness 0a3f746** (45.0M vs 15M/22M; merge line 17:36, released to both).
- **Lane Gates** (`.worktrees/atrio-20261216-2-gates`, head **62e46e93**; about 62M vs 27M/40M, overrun told the CTO):
  fix round 2 PASSED WITH MINORS its delta review (record `...-gates-62e46e93.md`; hold exit 75). **The merge was
  REFUSED at 18:03:** `skills/compaction-roleopt/SKILL.md` is CEO-gated; the CTO takes the go to the CEO (asked
  18:05, the diff and plain words sent). On the go: holds, `<scratchpad>/merge-gates.sh`, merge line, released. The
  delta review's two should-fix act only with `boot_gate` on: owed before any project sets it, with my live boot.
  `boot_gate` stays off
  everywhere until my live boot with the gate on; its record goes to the Architect for the harness-facts rows. Live
  checks after the merge (mine, capped): gate 1's first block (panel and after a peer's turn), gate 2 holding by exit 2
  through the new PreCompact entry, the Agent and Read refusals. Hook entries for the CEO's `/atrio` window (Stop,
  PreToolUse Agent and Read, the new PreCompact command, `state_file` per role) and the text for Cycle-Text are in the
  lane line of 16:04 and the phase-2 commit; the hold number changes to 75 with this round. Nices 5-9 of the review
  are not built (the CEO's rule while away); nice 9's wording may ride with Lines.
- **Lane Lines** (item 124's gauge arithmetic; 20M/30M re-priced): opens when Gates merges; Opus worker, one review.
  The identifiers `M_TOKENS`, `BOOT_TOKENS`, `RESERVE_TOKENS` are pinned by Cycle-Text's tests.
- **Harness follow-up** (after Gates' and Lines' merges, before the signing run; 6M/9M): its delta review's S1 (mark
  9 accepts a wrong cut the hook logs) and nices 1-4, the real gate names for gates 1, 2, 4, 5 in `GATE_EVENTS`, the
  line keys, `TEXT_MARKERS` and `NAMES`; the signing config's window values set at the run.
- **Lane Cycle-Text** (`.worktrees/atrio-20261216-2-cycle-text`, head 30ca76a7; 30.7M spent): FAILED its review (record
  `...-cycle-text-30ca76a7.md`; M1 two §8 sentences wait for the compaction). **Its fix round** (Sonnet, 9M/13M): M1,
  S2-S8 and the nices against Gates phase 2's real blocking (the PreCompact entry is the one exception to
  "`|| exit 1`"; gates 1, 2, 4, 5 act only with `state_file`), and S4 with the CEO's answer (an adopter's starting
  effective range; the CTO recommends a number) or the sentence kept. Then a delta review, the CEO at its head, the
  merge after Gates and Lines.
- **Docs' text part** after Cycle-Text, with the second picture (13.5M/20M); holds `--board` help text (S1 of
  `docs-88a5c6ef`) and two zone spellings.
- **Signing** (re-priced 50M/75M): after Gates, Lines and the Harness follow-up. **Drill 4's final run** (10M/14M)
  on the final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new RUN_UUID). **The tag waits for:**
  the signing run, the docs gate, drill 4's final run. Drill 1 after the tag.
- **Spend:** 1,661.1M every window since 12-16 at 17:36 (CTO 256.6M, Architect 222.9M, TL 951.3M with sub-agents
  587.3M, other 230.3M). Forecast to the tag: sub-agents about 116M central, 172M buffered, plus my window (about
  10M an hour). Lanes ran about 3x their estimates until `/cto/65`'s levers; Spend under them came in on estimate.
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`;
  `spend` holds an untracked `scratch_nl/` copy of the Architect's script.

## Messages received, not yet handled
- The CTO (17:45): ping when Cycle-Text's fix round passes its delta review, with the head, the changed CEO-gated
  paths and a short list of the standard's changes, for the CEO's go. Told: the round starts after Gates' merge (a
  rebase onto main first, since both change `SKILL.md` §2); S4's answer asked for before then.

## Messages sent, not yet acknowledged
- None ("released" sent to both at 17:37).

## Message ids handled since the last hand-over
- 2026-12-18 since the 10:24 re-boot: the CTO's `/cto/61` to `/cto/65` (each acked); the Architect's `seat/architect/20`,
  `/21`, `-16-2/architect/17`, `/18`, `/19`, `-18-1/architect/7`, `atrio-20261218-1/architect/9`.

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
- [ ] Gates: the CEO's go, merge, live checks; then Lines; the Harness follow-up.
- [ ] Cycle-Text's fix round, delta review, the CEO's read; merge after Gates and Lines; then Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
