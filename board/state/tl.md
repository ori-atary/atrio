# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git (the long form of earlier parts: this file at e351925e).
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-23 20:38 UTC: "GO ON" came (`/bench/72`); the mend's tests run in the container. The Architect ruled on trial A-1 (section 75) and the CTO on the chain. The CEO wants speed and the timeline; the engine and the benchmark are his top priority. Seat generation 3.

**NEXT, in this order:**
1. **The gate before the key** (`atrio-20261223-1`). Frozen 19:18 UTC: 991b0d16fbd610ffa9d10b7e5b7d330d7aeabfca on `issue/atrio-20261223-1-never` (local); folder `<scratch>/atrio-side-c-991b0d16/`; review `board/reviews/issue-atrio-20261223-1-never-991b0d16.md`; kill file 15 of 15 on the same engine files (it counts on while they stay the same).
   - The bench: trial C passed (`/bench/60`); the clean chain runs since 19:23 UTC; trials B and E are the bench's. For the Architect at the end: `<scratch>/step0/chain` and `chain2` (`product`, `origin.git`, `replies/NN`, `kept/NN-*.tar`; read only the tars while tasks run).
   - **TRIAL A-1 WAS A NO (a STOP line), so 991b0d16 is not the version for the key:** a killed start lost its half-built job (books `A-1.tar`). **Ruled: section 75 of `joined-2.md` (`/architect/107`).** The mend is written, NOT RUN: 5dd30bf9, same branch, local; read by its reviewer (`<scratchpad>/tl/rev-5dd3.md`): **the second round, section 77 (`/architect/112`), stands at d6cb2a46481e8c20c31c70139baf474644302c35 (brief `kill2.md` there; the Architect: no change, `/architect/114`); one commit comes on top (a reply broken off while an old job merges). Then that head to the Architect and a fresh reviewer** (as `review-kill.md` there; Q4: the clock's words stay). After the "go on": bundle to `/work/never-kill.bundle`, tests, review, the suite, freeze (`freeze.py`): about 1 h 15 min after the "go on" (told, `tl/206`).
   - **The review must show (`atrio-20261222-22/cto/31`): only the task command and its tests changed, and every fixed page text is the same letter for letter;** if not, the whole chain runs again. The chain is read by a fresh reviewer with `gate-list.md`, five points with their places for each task; the Architect gets the filled page. On the new head run clean: trials A, B, E, one small chain task (and D); trial C stands. A later change is asked of the CTO again.
   - **"Go on" since 20:36 UTC (`/bench/72`):** the three bugs have ended; the clean chain goes on beside us on 991b0d16 (tasks 4, 5, 6, 8), so at most 5 processes in the container and no heavy run on Windows without asking the bench. The review also says whether a changed line is on the path of a run that nobody kills (`/cto/12`): if none is, the three bugs' result stands. **Freeze told for about 22:00 UTC (`tl/219`).** At the freeze write "frozen" to the bench: it sets up fresh projects for B, E and one small task.
   - **Mine, STOPPED, to be made again on the mended version (in `<scratchpad>/tl/`: `H=<head> mkA2.sh` makes `trial-A-n1` to `-n3`, `make.py <head> trial-D2` the other; then `trialsAD2.sh` runs all; the suite: `full-kill.sh` on `/work/never-kill.bundle`).** Trial D: card `live-core` (core: yes; asks for what `git_hours.py` on `main` already does), start: `tools/atrio_engine.py start live-core`, three tries at most, each on a fresh repository (`<private>/team-engine/live/make.py <head> trial-D2`). Books to `<scratch>/step0/trials/A2-1.tar` to `A2-3.tar`, `D2.tar`.
   - The bench's lead fills the gate list; it goes to the CTO, who alone opens the key. A line that fails: mend, review, freeze again.
2. **Lane Wait** (`atrio-20261223-5`, `issue/atrio-20261223-5-wait`): both reviews of 9937ae4d passed (`board/reviews/issue-atrio-20261223-5-wait-9937ae4d.md`, `-second.md`). **The mend is complete at 8817faeee290a9e013b5a21812296b19f73b02b3** (public check 51421518235 green); a fresh reviewer reads 9937ae4d..8817faee (`<scratchpad>/tl/briefs/review-wait3.md`). Then Parts (f2c062aa, the CEO's go stands at 071edd0b) and Wait in ONE merge run on a quiet PC with today's tool; the try branch `issue/atrio-20261223-5-parts-try` on origin is then deleted.
3. **Asks1** (`atrio-20261223-4`) passed at 8df22098b0c628d0a1286da2a3200ddf1d61284c; its merge run timed out at 18:06 UTC. Again after point 2, as the first merge with `--on-github`; then tell the CTO that P1 can be used, and open P2 and P3 (`<private>/team-engine/asks-design.md`, `asks-form.md`; P2: one capped live start, no signing run, the check's 5 seconds against git's 10; P3: a worker's state line names one lane only).
4. **Lane Owed** on 991b0d16 (the list: `board/briefs/atrio-20261223-1/lanes.md`), and **brief `atrio-20261223-6`:** lane B, Meeting (the page), runs on `issue/atrio-20261223-6-meeting`; lane A (the log) after Asks1, contract first.
5. **Brief `atrio-20261223-3`:** GuardFit passed at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, LOCAL: before its merge three live checks (the hook's real input, a quiet push, an unlisted tool) and a look that its push shows no open gap. Retro passed at 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5 with the CEO's go: merge shortly before the next release, after one run from an installed copy.

## Decisions and where each is recorded
- Lanes, contracts, dated lines, spend: `board/briefs/<brief>/lanes.md`; reviews: `board/reviews/`. The Architect changes the engine's contract, `<private>/team-engine/joined-2.md` (a later section wins; it ends with 78; the debts: `owed-before-main.md` beside it).
- Workers Sonnet 5.6 medium, reviewers Opus 5.6 high; Opus for a worker after a failed round.
- To the CEO: time, never dollars or tokens. To the CTO: milestones; back to the CTO only for scope, a waiver, the CEO's yes, the CEO's money.
- A must-fix on the engine: a fault that loses or strands sound work, builds what was refused, says something untrue about `main`, or ends a message with nothing.
- **Never pushed:** every engine branch, GuardFit, GuardQuote28 (e68c2105), GuardGaps171 (8d5005af). No detail of a guard gap and no benchmark figure in anything pushed. The engine goes to `main` only on the CEO's yes. No lab run spends on the benchmark's key.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
- **Running:** a557b9f278e3d3671 (Opus, the second round, since 20:28 UTC) and ada8a686c2515fee3 (Sonnet, lane Meeting, brief `meeting.md` there), and ab38ee1ba9f7a0169 (lane Wait's reviewer at 8817faee, its last checks); all have "go on". a557 ends its turn when the whole test file is green: then bundle, reviewer, suite, the head to the Architect; wake it for its points 2 and 3 (`kill2.md`). Done: afc01a3cbece82532 (its scripts `<scratchpad>/reviewkill/checks`).
- **Shell:** bnq06m5ea holds the test container open to about 02:30 UTC (then `<scratchpad>/tl/hold.sh` by form 1; stopped otherwise: ask the bench).
- **Waiting for a quiet PC or `--on-github`:** PR 14's merge run (its verdict stands); PR 11 at f0d628ba0821d570c7d432ee1c85d5b77359194e (correct its text on the worktree removal at the merge).
- **When a place is free:** PR 16's review (df53066f5f8c91589f523300e9b2285e11531d27, no live start); PR 13 once its author clears the conflict; MergeFast's page; a capped live test that a Monitor call reaches the hook; brief 6's "Left for the backlog" to the CTO; worktrees of merged and ended lanes.
- Leftovers in backlog item 180: `atrio-20261219-1`, `atrio-20261222-6`, `atrio-20261222-12`. A signing run's how: `<scratchpad>/signing-prep.md` and brief `atrio-20261222-6`'s lane file.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- `atrio-20261223-4/architect/1`, `/cto/1`, `/cto/2`; `atrio-20261223-3/cto/1`; brief `atrio-20261223-5`, `/cto/1`, `/cto/2`; brief `atrio-20261223-6`, `/cto/1`.
- `atrio-20261223-1/cto/1` to `/cto/12`; `atrio-20261222-22/architect/4` to `/architect/57`, and `/architect/` 59 to 61, 63, 65 to 66, 70, 72 to 73, 77, 80, 82 to 84, 87, 89 to 91, 93 to 107, 109 to 114, `/cto/15`, `/cto/19`, `/cto/21`, `/cto/22`; `atrio-20261222-6` up to `/cto/45` and `/architect/13`; `atrio-20261222-21/cto/1`, `/cto/2`; `atrio-20261222-17` up to `/cto/8`; `atrio-20261222-24`: the bench's up to `/bench/72` (53 to 55, 62 to 64, 67, 69, 71 never came to me), the CTO's up to `/cto/9`. Mine: up to `atrio-20261223-1/tl/219`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/3`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- Keep, never publish: `<scratch>/atrio-guardquote28-private/`, `gg171-*`, `gq28-*`; the evidence folders `atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-*`, `atrio-named-*`. `.claude/settings.local.json.bak-*` is not mine.
- `<scratchpad>`: `lane.py <brief> "<text>"`, `compact.py <agent id>`, `last.py <agent id> <file>`.

## Honest misses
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
