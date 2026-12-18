# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 17:05 UTC. Seat generation 3; handed over in place at 16:35 (the gauge's warning at
15:59; setting 400,000, hand-over line 330,000). v2.7 (`atrio-20261216-2`) is the one open brief.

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
- **Merged in v2.7:** T, Gauge, Guard, S, K, 83, 107, Records, Docs' code part, Log 357814f, **GitEnv 7c11ace**
  (17.8M vs 6M/9M), **Spend 290fe6d** (3.0M vs 3M/5M; `tools/atrio_spend.py`).
- **Lane Harness:** refused twice: at 287c2a7d (GitEnv's scan; fixed at b63058c0, delta review PASS-WITH-MINORS) and at
  b63058c0 (my merge of main into the branch: the tool demands a linear branch). Rebased onto origin/main and pushed
  with a lease: **58c35c44** (`tools/signing` identical to b63058c0). **Running:** a rebase check (Sonnet reviewer
  `a2ab86a431eea2479`). On PASS: its record at 58c35c44, holds, the merge again (`<scratchpad>/merge-harness2.sh` with
  the head changed), then its merge line (44.2M + the two small rounds vs 15M/22M) and "released".
- **Running, Gates:** fold built at d27f2a8b by worker `abdd4bafb6cb8341a` (ended); I merged origin/main into the branch
  (3b58454, WRONG: the merge tool demands a linear branch; when the worker below ends, rebase the branch onto
  origin/main, which drops 3b58454; the differential test's conflict resolves to the branch's side, its own `run_git`). A Sonnet worker `ab8544771644ebcbf` registers the gauge's copy in
  `tools/test_git_env.py`. Then Gates' second top-tier review (Fable) of the whole branch from e41ec8e.
- **Lane Gates** (`.worktrees/atrio-20261216-2-gates`, head 2e304076; 27M/40M, about 41M spent): phase 1 FAILED its
  first top-tier review (record `...-gates-597d0297.md`; M1 gate 6 fails closed when the log cannot answer); phase 2
  built (gates 1, 2, 4, 5, the registration, the CEO's names; the review's should-fix 4 and gates 1, 4 failing open
  done). **Now (worker above):** `git merge origin/main` into the branch (no rebase: pushed), add the
  gauge's `run_git` copy to `tools/test_git_env.py`'s equality test; the phase-1 fold: M1, should-fix 1-3 and 5,
  nices 7-10; the check-in rule `-18-1/architect/7` (944b194): the first `booted` of a boot with fewer recipients
  than other roles is refused once, naming the count and the act; a later `booted` passes, its line carrying the
  count, `check` a note only; the profile's read only where the file exists. Then the second top-tier review of the
  whole branch (Fable), then the merge. `boot_gate` stays off everywhere until my live boot with the gate on; its
  record goes to the Architect for the harness-facts rows. Live checks after the merge (mine, capped): gate 1's
  first block (panel and after a peer's turn), gate 2 holding by exit 2 through the new PreCompact entry, the Agent
  and Read refusals. Hook entries for the CEO's `/atrio` window (Stop, PreToolUse Agent and Read, the new PreCompact
  command, `state_file` per role) and the text for Cycle-Text are in the lane line of 16:04 and the phase-2 commit.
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
- **Spend:** 1,621.2M every window since 12-16 at 16:31 (CTO 254.8M, Architect 217.0M, TL 919.1M with sub-agents
  571.3M, other 230.3M). Forecast to the tag: sub-agents about 133M central, 195M buffered, plus my window (about
  10M an hour). Lanes ran about 3x their estimates until `/cto/65`'s levers; Spend under them came in on estimate.
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend` (and `harness` once
  merged); `spend` holds an untracked `scratch_nl/` copy of the Architect's script.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- To the CTO and the Architect at 16:32: "keep holding" for Harness's merge; owed: "released" after it.

## Message ids handled since the last hand-over
- 2026-12-18 since the 10:24 re-boot: the CTO's `/cto/61` to `/cto/65` (each acked); the Architect's `seat/architect/20`,
  `/21`, `-16-2/architect/17`, `/18`, `/19`, `-18-1/architect/7`.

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
- [x] Log, GitEnv, Spend merged; Gates phase 2 built; Harness passed.
- [ ] Harness's merge line, "released".
- [ ] Gates: phase-1 fold, second top-tier review, merge, live checks; then Lines; the Harness follow-up.
- [ ] Cycle-Text's fix round, delta review, the CEO's read; merge after Gates and Lines; then Docs' text part.
- [ ] Signing; drill 4's final run; the tag; drill 1 after it.
