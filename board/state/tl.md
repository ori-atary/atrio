# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-24 21:55 UTC: **the engine lanes pause (`/cto/47`): the CEO weighs three windows in which the TL builds (CEO-34, `board/decisions/2026-12-24-ceo-34-his-thoughts-one-workhorse.md`; the Architect's paper: `<private>/team-engine/one-session.md`).** Seat generation 3.

**NEXT, in this order:**
1. **The four engine workers end at a safe point** (list below). As each ends: read its hand-over, write the lane line, start NOTHING new on the engine (Owed, Delivery, design gate, Reply, Judge, Plan, section 90, the four points for three windows). Then refresh the private backup (restore tried, good): `git bundle` of the engine branches into `<private>/team-engine/backup-20261224/`. **The engine branches are never pushed** (told the CTO, `/tl/301`).
2. **The Windows test clean-up** (`tools/fixtures/engine_project.py` ends processes by number alone): NO ENGINE TEST ON WINDOWS until it is mended; then tell the Architect and the CTO.
3. **Short pieces** (`/cto/45`, `/46`; requests `board/briefs/atrio-20261223-1/short-requests.md`, clock from 21:32 UTC; frame `short345.md`): 150 PASSED at 22e6e7dd2d533534e08af9272c3397a6b0ffcffd. 73 BUILT at 6fda644518a143969380dff68bd3599ff34f5821, its reviewer runs. 186 is being built (on 286f4439). Each: one fresh reader (`review-short.md`; `mkrev4.py`), a finding back to the same worker; per piece in the lane file: minutes from request to merge (talk, work, look, waiting), what the reader found, whether it mattered. A reviewer's compaction: `atrio_spend.py compacted <id>` of short150 (`compact.py` counts each twice).
4. **Two larger pieces try the shape** (`/cto/48`; requests A and B in `short-requests.md`, clock from 21:46 UTC; frame `<scratchpad>/tl/briefs/larger.md`; the same split and lines as the short ones). **A, the checks before a merge** (core): `issue/atrio-20261223-1-premerge` on Wait's head; its worker ends first with a design of ten lines: send it to the Architect, wake the same worker with the answer; up to three review rounds. **B, the decision log** (183): `issue/atrio-20261223-6-log` on Asks1's head; up to two rounds. Rounds used up with a must-fix open: not merged, one line to the CTO. Nothing of the new shape's words or the guard merges before the CEO's yes. A 2.9 without the engine: 31 December, safe 4 January, no change of the gauge or §8 (2.10), so no signing.
5. **The merge road, when nothing of ours tests** (`atrio-20261223-5`; go given, `seat/tl/42`): Parts first: tell CTO and Architect (no push outside `board/`), a Merging line, `tools/merge.py issue/atrio-20261223-5-parts f2c062aabf9c309252af76baf51d5a10ee046596 --brief atrio-20261223-5`; "released"; the Architect then corrects the date "in parts since 2026-12-23". Then Wait (8817faeee290a9e013b5a21812296b19f73b02b3), the status page, the short pieces (94f9464f15837ce53a1cb78da8be51fbbd73df4e, 286f44395ea4e37fa9de354dbc9b6335b97a12ea, 150), then Asks1 (`atrio-20261223-4`, 8df22098b0c628d0a1286da2a3200ddf1d61284c, the first with `--on-github`; then P1 can be used, tell the CTO; P2, P3: `<private>/team-engine/asks-design.md`), Meeting (`atrio-20261223-6`, 49ef4708ffe5bce161086cb839cfd2d260eb6a23, after Wait, whose list of known skips takes its node skip). Delete `issue/atrio-20261223-5-parts-try` on origin.
6. **By me alone, after the short pieces** (`/cto/46`): does a resumed headless session still run the guard's hook? Scratch fixture, engine-made settings: a write inside and one outside; the same with --resume; the control without the hook; under $1 in all; result to the Architect (docs/harness-facts.md), one line to the CTO.
7. **Brief `atrio-20261223-3`:** GuardFit passed at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, LOCAL: three live checks (lane file) and a look that its push shows no open gap. Retro passed at 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5 with the CEO's go: merge shortly before the next release, after one run from an installed copy.

**Parked with the engine (what stands where):** lane There frozen at 0d3ecb9b41e702d9af024eb16d2cde9dd2dfef45 (suite green, review FAIL on two reply lines), 505dc40bffeaa1022252d0d08732eff019fc23a4 kept; its free chain waited for "signed in" (CEO-30) and may fall away. Lane Reply: commit 2 joined at 9fb0ce174f0ff775949af5bc50c29c9613be6d05, mends by `reply2.md` (`reply-new.md`, parts 10 to 12); then would come: MERGE BOOK into it (a rebase conflicts), whole file, review, the Judge, the measuring (set frozen, `<scratch>/reply-set`; no builder sees it). The bench reads the clock by three texts (lane file). Owed to the vscode TL if Reply goes on: the new book lines (lane file). Owed's head 3: points 8 to 10 at 9ae639b3 (both choices stand, `-1/architect/299`), left: `texts-true-mends.md`, review; its heads 1 and 2: `owed-sorted.md` and two points of `reply-new.md`, part 12. Delivery: contract `delivery.md`; commits 3 to 5 left (`/architect/177`, `/181`, `/184`). Design gate: `design-gate.md`. Contracts are in `<private>/team-engine/`. All of `<scratch>/step0` stays UNTOUCHED.

## Decisions and where each is recorded
- Lanes, contracts, dated lines, spend: `board/briefs/<brief>/lanes.md`; reviews: `board/reviews/`. The Architect changes the engine's contract, `<private>/team-engine/joined-2.md` (a later section wins; it ends with 98; debts: `owed-before-main.md`).
- Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round.
- To the CEO: time, never dollars or tokens. To the CTO: milestones; back to the CTO only for scope, a waiver, the CEO's yes, the CEO's money.
- A must-fix on the engine: a fault that loses or strands sound work, builds what was refused, says something untrue about `main`, or ends with nothing.
- **Never pushed:** every engine branch, GuardFit, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. The engine goes to `main` only on the CEO's yes. No lab run spends on the benchmark's key.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- **Told to end at a safe point, 21:44 UTC** (all Opus): aa62b615a3ba29974, Reply LIST (`issue/atrio-20261224-3-reply`); a87198217d06ecbb7, Reply BOOK (`-reply-book`); ad3295752b5742fc2, Delivery 1 and 2 (`-delivery`); a71b0393c46b7df8b, Owed's head 3: only the Windows fixture (`issue/atrio-20261223-1-owed3`).
- **Larger pieces, since 21:49 UTC:** A (Opus) and B (Sonnet), atrio-workers "Larger piece A", "Larger piece B" (ids: ListAgents).
- **Going on:** afec459d6969f7c89, short piece 186; a73981722ae726324, the review of 73. Finished workers for findings: a640e7621d1a159e3 (150), a062b0ecad8066bf9 (73).
- **Shell:** b9aueuq3r holds the test container until about 02:15 UTC (`<scratchpad>/tl/hold6.sh` by form 1).
- **For a quiet PC or `--on-github`:** PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal at the merge).
- **When a place is free:** PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27, no live start); PR 13 once its conflict is cleared; MergeFast's page; a capped live test that a Monitor call reaches the hook; brief 6's "Left for the backlog" to the CTO; old worktrees.
- Leftovers: backlog item 180. A signing run: `<scratchpad>/signing-prep.md`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- Received: `atrio-20261223-1/cto/26` to `/48`, `atrio-20261224-3/cto/1`, `/4` to `/6`, `/architect/3` to `/9`, `atrio-20261222-22/architect/165` to `/168`, `/172`, `/173`, `/175`, `/177`, `/179`, `/181`, `/184`, `/187`, `atrio-20261223-1/bench/go-on`, `seat/architect/42` to `/50`, `/52`, `/60`, `/62`, `/64`. Older ones: git, this file at 0e583d0c.
- Also received: `atrio-20261223-1/architect/299`.
- Mine, up to: `atrio-20261223-1/tl/302`, `atrio-20261224-3/tl/21`, `seat/tl/48`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/8`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`; the evidence folders `atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-*`, `atrio-named-*`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `lane.py <brief> "<text>"`, `compact.py <agent id>`, `last.py <agent id> <file>`.

## Honest misses
- A merge run beside the kill tests hit its 90-minute limit: give it a still PC.
- Three rounds mended one case each: after the second, change the rule. A request of mine was wrong in one fact: check each fact in a request.

## Lessons
- `git fetch`, `git log origin/main..main`, then the push in its own call; `[skip ci]` only on board-only pushes. `git add` by name and `git commit` in calls of their own.
- Never name the start program in a shell command, brief texts included: the Write tool.
- State file last: a sent message or a spawn makes it old (gate 1). Stamp from `date -u`.

## Local procedures
- **From the next new lane on, not lane There** (`/cto/28`, `atrio-20261222-22/cto/56`; consult `atrio-20261222-22-6`, sections 11 to 13, 16): briefs name test runs in parts under four minutes, none left out; each worker's last commit message holds the hand-over of section 12; an agent idle over five minutes with more than 200,000 tokens is not woken, a fresh one takes the job; only a lost fact is written down (`/cto/29`). Every brief from now: a worker reads only the output file whose id it was given, never a pattern (`/cto/34`).
- **Merge road:** the record and a "Merging on its verdict <record>" lane line on `origin/main`; the Architect asked for holds; everybody told; `tools/merge.py` in the background; "released" after it.

## Checklist
- [ ] v2.8's final spend told.
