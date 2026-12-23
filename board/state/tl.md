# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git (the long form of earlier parts: this file at e351925e).
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-23 21:40 UTC: the kill trials on 89288fc6 have ended. Section 82 is there (`/architect/120`) and is being built. The CEO wants speed and the timeline; the engine and the benchmark are his top priority. Seat generation 3.

**NEXT, in this order:**
1. **The gate before the key** (`atrio-20261223-1`). The next version is not frozen; 991b0d16 (frozen 19:18 UTC) is out, trial A-1 failed on it.
   - **89288fc6a94fb78e729020e8b56392c20b9d3f4a** on `issue/atrio-20261223-1-never` (local) mends the restart (sections 75 to 79): whole test file green (246), suite green but for `test_a_builders_run` (its own race, `hang=2` mends it), the Architect has no change. Folder `<scratch>/atrio-side-c-89288fc6/`, bundle `/work/never-kill.bundle`.
   - **The round now, section 82 of `joined-2.md`** (M1 needs `atrio_engine_words.py`; M2, M3 the task command; M4 the racing test): brief `<scratchpad>/tl/briefs/round3.md`. Its worker runs since 21:21 UTC, from 89288fc6. 89288fc6 FAILED its review on one narrow must-fix (`board/reviews/issue-atrio-20261223-1-never-89288fc6.md`): it is in the worker's round as M5 with two test points; its should-fix 1 stays out (section 83, `/architect/122`). Reviewer's brief: `review-round3.md` there. Then: a fresh reviewer on `89288fc6..<new head>` , the suite (`full-kill.sh`, a new bundle), the Architect reads the difference, freeze (as `freeze.py`: record, folder, `.sha256`, `side-c-install.md`). **Freeze told for about 23:30 UTC (`tl/228`).** The kill file (two hours, container) runs after it beside the chain and must be green before a paid run.
   - At the freeze write "frozen" to the bench with commit, folder and list of hashes: it then runs the WHOLE chain and trial B by itself, about 75 minutes (`/bench/76`). The key: the CTO alone opens it. `<scratch>/step0/chain` and `chain2` stay UNTOUCHED until the CTO says so (`/cto/15`).
   - **Trials on 89288fc6 ended:** A-1 clean; A-2 was never killed and A-3 only after the merge, by my script's fault (`tl/231`). **On the new head, all again:** `H=<head> mkA3.sh` (folders `trial-A-m1` to `-m3`), `make.py <head> trial-D3`, then `trialsAD3.sh` in the background (all in `<scratchpad>/tl/`; it uses the mended `trialA2.py`: look in each `kill.txt` WHERE the kill fell). Trial D: card `live-core`, three tries at most, each on a fresh repository. Books to `<scratch>/step0/trials/`.
2. **The merge road** (`atrio-20261223-5`): **after the freeze and the practice (`/cto/3`), two runs.** Parts first: the run at f2c062aa was refused, since its verdict must name 071edd0bdcb4603e868b06d4bc418be3c1297793, the last commit that is not docs: a fresh reader confirms the review at that head (record for it, the CEO's go stands there, the Architect has no hold), then `tools/merge.py issue/atrio-20261223-5-parts f2c062aabf9c309252af76baf51d5a10ee046596` with a Merging line. Then Wait alone (8817faeee290a9e013b5a21812296b19f73b02b3, `board/reviews/issue-atrio-20261223-5-wait-8817faee.md`; no go needed then). Then the try branch `issue/atrio-20261223-5-parts-try` on origin is deleted.
3. **Asks1** (`atrio-20261223-4`) passed at 8df22098b0c628d0a1286da2a3200ddf1d61284c; its merge run timed out at 18:06 UTC. Again after point 2, as the first merge with `--on-github`; then tell the CTO that P1 can be used, and open P2 and P3 (`<private>/team-engine/asks-design.md`, `asks-form.md`; P2: one capped live start, no signing run, the check's 5 seconds against git's 10; P3: a worker's state line names one lane only).
4. **Lane Owed** on 991b0d16 (the list: `board/briefs/atrio-20261223-1/lanes.md`), and **brief `atrio-20261223-6`:** lane B, Meeting (the page), FAILED its review at c783d5cb (`board/reviews/issue-atrio-20261223-6-meeting-c783d5cb.md`: "Leave it open" is overruled by words; the check lets wrong values pass): a fresh worker mends both with its should-fixes 1 to 7 and the three nice-to-haves, then a fresh review (briefs `meeting-mend.md`, `review-meeting.md`); after lane Wait's merge its node skip joins the list of known skips; lane A (the log) after Asks1, contract first.
5. **Brief `atrio-20261223-3`:** GuardFit passed at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, LOCAL: before its merge three live checks (the hook's real input, a quiet push, an unlisted tool) and a look that its push shows no open gap. Retro passed at 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5 with the CEO's go: merge shortly before the next release, after one run from an installed copy.

## Decisions and where each is recorded
- Lanes, contracts, dated lines, spend: `board/briefs/<brief>/lanes.md`; reviews: `board/reviews/`. The Architect changes the engine's contract, `<private>/team-engine/joined-2.md` (a later section wins; it ends with 83; the debts: `owed-before-main.md` beside it).
- Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round.
- To the CEO: time, never dollars or tokens. To the CTO: milestones; back to the CTO only for scope, a waiver, the CEO's yes, the CEO's money.
- A must-fix on the engine: a fault that loses or strands sound work, builds what was refused, says something untrue about `main`, or ends a message with nothing.
- **Never pushed:** every engine branch, GuardFit, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. The engine goes to `main` only on the CEO's yes. No lab run spends on the benchmark's key.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- **Running:** a2552830743cdcbe5 (Opus, section 82 on `issue/atrio-20261223-1-never`); ae5934e34b17ad762 (Sonnet, lane Meeting's mend, `issue/atrio-20261223-6-meeting` from c783d5cb).
- **Shell:** bnq06m5ea holds the test container open to about 02:30 UTC (then `<scratchpad>/tl/hold.sh` by form 1).
- **Waiting for a quiet PC or `--on-github`:** PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal at the merge).
- **When a place is free:** PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27, no live start); PR 13 once its author clears the conflict; MergeFast's page; a capped live test that a Monitor call reaches the hook; brief 6's "Left for the backlog" to the CTO; worktrees of merged and ended lanes.
- Leftovers in backlog item 180: `atrio-20261219-1`, `atrio-20261222-6`, `atrio-20261222-12`. A signing run's how: `<scratchpad>/signing-prep.md` and brief `atrio-20261222-6`'s lane file.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261223-1/tl/228` (CTO: he rules whether the three bugs' result carries over).

## Message ids handled since the last hand-over
- `atrio-20261223-4/architect/1`, `/cto/1`, `/cto/2`; `atrio-20261223-3/cto/1`; brief `atrio-20261223-5`, `/cto/1` to `/cto/3`, `/architect/1`; brief `atrio-20261223-6`, `/cto/1`.
- `atrio-20261223-1/cto/1` to `/cto/17`; `atrio-20261222-22/architect/4` to `/architect/57`, and `/architect/` 59 to 61, 63, 65 to 66, 70, 72 to 73, 77, 80, 82 to 84, 87, 89 to 91, 93 to 107, 109 to 115, 117, 120, 122, `/cto/15`, `/cto/19`, `/cto/21`, `/cto/22`; `atrio-20261222-6` up to `/cto/45` and `/architect/13`; `atrio-20261222-21/cto/1`, `/cto/2`; `atrio-20261222-17` up to `/cto/8`; `atrio-20261222-24`: the bench's up to `/bench/77` (53 to 55, 62 to 64, 67, 69, 71, 73, 75 never came to me), the CTO's up to `/cto/9`. Mine: up to `atrio-20261223-1/tl/231`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/4`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`; the evidence folders `atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-*`, `atrio-named-*`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `lane.py <brief> "<text>"`, `compact.py <agent id>`, `last.py <agent id> <file>`.

## Honest misses
- 2026-12-23: two of three kill trials did not kill where they should: my script knew only `PASS`. Try a trial script on finished books first.
- 2026-12-23: a worker started before its brief existed, since the guard refused the command that wrote it: write the brief, see it stand, then start.
- 2026-12-23: three rounds mended one case each: after the second, change the rule, not the case.

## Lessons
- `git fetch`, `git log origin/main..main`, then the push in its own call; `[skip ci]` only on board-only pushes. `git add` by name and `git commit` in calls of their own.
- Never name the start program in a shell command, brief texts included: the Write tool.
- State file last: a sent message or a spawn makes it old (gate 1). Stamp from `date -u`.

## Local procedures
- **Merge road:** the record and a "Merging on its verdict <record>" lane line on `origin/main`; the Architect asked for holds; everybody told; `tools/merge.py` in the background; "released" after it.

## Checklist
- [ ] v2.8's final spend told.
