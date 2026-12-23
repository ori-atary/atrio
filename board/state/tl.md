# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-23 04:46 UTC: **brief `atrio-20261223-1` (the team engine, on local branches) goes before all else;** booted again in place; one builder runs; this window drains for its hand-over. The CEO wants the long test rerunnable by about 06:00 local on 2026-12-23. Seat generation 3.
**What I owe:** 1. To the CTO: the frozen head, with my word that it holds both Team Lead calls, the Architect's call and the stage 1 stop (all four are seen live but the stage 1 stop, which the tests show); a delay at once (told, `tl/70`: freeze near 07:30 local, first run 08:00 to 08:30; `/cto/8`: wait for both mends; after them ONLY a fault that loses or strands sound work, or ends a message with nothing, holds the freeze; one that costs time is a known limit, mended after). 2. To the bench ("ATRIO bench team leader"): the version as a FOLDER and `<private>/team-engine/build/side-c-install.md` with the head in it; its start of the practice chain clears the Linux machine of us. 3. To the Architect: nothing until its answer on `tl/42`.
**PR 14's merge run is over (refused: the suite timed out under load);** all three are told, main is free. Run it again on a quiet machine after the test version; its verdict stands.
Open briefs: `atrio-20261223-1` (first), `atrio-20261222-6`, `atrio-20261222-12`; `atrio-20261222-21` (the probe) is done and accepted.
**Estimates, not limits (`atrio-20261222-6/cto/45`, `board/decisions/2026-12-22-budgets-go-quiet-estimates-stay.md`):** each piece is estimated in tokens and in time and measured, my window included; at twice the estimate one dated lane line on why and a fresh look at the road, then on. Inside a brief I decide alone, a third failed review too. Back to the CTO only for: a changed scope, a waiver, the CEO's yes, the CEO's own money. The technical cap on each started run stays.

## Decisions and where each is recorded
- **Records:** lanes, contracts, dated state lines and spend in `board/briefs/<brief>/lanes.md`; reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **The order (`atrio-20261223-1/cto/1`):** 1. the team engine. 2. PR 11's merge run. 3. PR 16's review.
- **Models:** workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; a worker may go to Opus after a failed round.
- **To the CEO:** time, and a warning at the last tenth of the weekly use; token estimates are kept inside, never dollars. `--max-budget-usd` is a technical cap only.
- **Messages to the CTO:** milestones only (STANDARD §7); all else is a lane line.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a scratch clone; no `GIT_*`; no `git stash`; never work around the guard; never name the start program in a shell command; stage by name, `git add` and `git commit` in calls of their own; LOCAL.md's machine rules; no co-author or attribution line; no Monitor tool.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.
- **Private guard gaps:** no detail in the board, a commit, a pull request or a pushed branch before the fix merges.

## Work in flight (agent task ids, brief ids)
**The engine.** Contract: `<private>/team-engine/joined-2.md` (a later section wins over an earlier one; it ends with 33; sections 20, 21, 22.A, 23, 24.A, 26 and parts A of 18 and 19 before the first run, parts B before `main`) and `task-command.md` (third version); the workers' page `build/lane-common.md`; the container and its ONLY three command forms `build/linux.md`; the lanes' story in `board/briefs/atrio-20261223-1/lanes.md`. **All branches local, never pushed.** The Architect changes the contract only for a misfit or a fault that loses work.
- **Joined:** `issue/atrio-20261223-1-joined`, worktree `.worktrees/atrio-20261223-1-joined`, head **864ba0a5, the CANDIDATE** (the guard mend; cleared by the Architect, `/architect/41`); before it e55297c3, cleared, then **FAULT 4** live (`o2`: a card rightly sent back is no allowed answer, the whole message lost). **FAULT 5** live (`o4`, two wishes, nothing merged): the small job's total, 30 requests, was used up by one question and two mends, and the part that depended on it never began. Mend, my decision, told to the Architect (`tl/55`): 60 requests and 2M tokens for a small job in all, 600 and 20M for a part (`/architect/39`, contract section 28), in the setup's defaults; if the head changes only these numbers and their tests, FREEZE without waiting for the Architect. The bench sets up again any project made with an older version (say so when the folder is sent). **Task round 6 DONE at 80053c1e** (both totals; task, setup, engine, words, leash, run, world, stand-in and guard-engine tests pass on Linux; the whole-engine file runs, id bofkzuj8r; the bench's folder for it is made). **FAULT 6** live (`o6`): in a product set up by us the guard lets no builder delete or move any file (`**/.claude/**` in the config, `_leading_part`), so a leftover scratch file failed sound work. **Lane GuardRemove DONE at 864ba0a5** (guard, setup tests pass on Linux). The whole-engine file on 80053c1e: 84 pass, 1 old scenario fails (mended at 3c720b2a). **FAULT 7** live (`o7`, id over): the guard mend holds, but a change of tests alone is taken for "solved already" and never merges. **FAULT 8** (`o8`, first start): a refused card gets one rewrite only, a second slip of form breaks the message; its own second start runs it again (id b5dsr7o0t, on 864ba0a5). **Lane TestsOnly DONE at 1c273569** (joined head; b37fbc82 and two mended assertions; engine 204, words 259, world, task and six whole-engine scenarios pass on Linux; cleared by the Architect, `/architect/43`): `proof: none` gets the ordinary review, a folder of tests counts as tests, up to three rewrites, "solved already?" once in a job; the program numbering lines itself waits until after the freeze. Live and tried by hand: `o9` (the message of `o7`) on b37fbc82 MERGED in 10 minutes; `o8` (the message of `o6`) on 864ba0a5 MERGED after its second start. **Left to the freeze:** lane Finds joined, its head read by the Architect and by both reviewers, the tests with the whole-engine file on it, one live message, the bench's folder, list and `side-c-install.md` made again (they hold 864ba0a5). **The fresh review of 864ba0a5: FAIL in both halves** (`board/reviews/issue-atrio-20261223-1-joined-864ba0a5.md`; A aa1b8d4e43766ffab: engine, runs, world, guard, merge; B a9746a9c20a9943fe: task, words, setup). **RUNNING: lane Kills, abebba9784618a761** (Opus, worktree and branch `...-kills`, on 1c273569): A's points but the temp copies, by contract section 33 (`/architect/44`, passed on). **Lane Finds DONE and joined: the joined head is b1a54b59** (section 32, all nine points; the Architect reads 1c273569..b1a54b59, `tl/72`); its tests run in my background (`<scratchpad>/tl/tj.sh`, first line `W=<folder>`; logs `/work/j90-*.log`; a session holds the container open: it stops when none is). **Next, in this order:** 1. Kills' commits (1c273569..its head) picked onto the joined branch; the difference to the Architect. 2. On that head: `tj.sh` in a new folder, `test_skill_copy.py`, the guard's files, the whole-engine file (`wh.sh`, 18 minutes). 3. One FRESH Opus reviewer for 864ba0a5..final head, given the review record, never my view (A and B are too full to resume). 4. One live message (`outside.py <head> <name>`). 5. The bench's folder, list and `side-c-install.md` on the final head. FREEZE by `/cto/8`'s bar. When the bench names its start, everything of ours leaves the Linux machine. Then: its tests, `o9` = the message of `o7` live on the new head, the bench's folder, list and `side-c-install.md` made again (they hold 864ba0a5), `o8` sound: **FREEZE**. Live messages lie in `<scratch>/atrio-engine-live/<name>`, `reply.txt` in each; `bash <scratchpad>/tl/show.sh <name>` shows the end. `o3`, a bug report on e55297c3, MERGED in 18 minutes and works by hand. `o5` on ad18ea2e MERGED in 17 minutes and works by hand; `o6` ended by fault 6. Owed before `main`: a reply names the limit as the reason (`o4`'s said that the facts do not say why). All sound and the tests green: **FREEZE**: the bench's folder is prepared as `<scratch>/atrio-side-c-<head8>` with its `.sha256` and named in `side-c-install.md`: both hold 864ba0a5 now; another head: make both again; the head to the CTO with my word on the four calls, and to the Architect. Beside the first run on Windows: suite and kill loop, a fresh Opus reviewer. Before `main`: section 24.C with 25 and points 24 to 27 of sections 28 to 30, and the two setup faults of the install trial.
- **Live on ead3b8ae DONE** (folder `c`): no side point stopped a job: section 20's words work (to tell the Architect). **Install trial DONE:** the version as a folder outside the product works on Linux; the bench's install lines and first words stand in `<private>/team-engine/build/side-c-install.md` (put the frozen head in, send).
- **Live jobs, how:** `<private>/team-engine/live/make.py <commit> <name>`, then `start <job>`; an answer: `start <job> --answer <n> <word> --as cto|architect [--from <file>]`; the book: `.git/atrio-engine/<job>/journal.jsonl`; a run's last answer: `<scratchpad>/tl/lastres.py <file> <chars>`. All kinds of end are seen live; results in the lane file.
- **Task round 4 DONE** at 73a2b914. `<scratch>/atrio-engine-live/t` holds the evidence of faults 2 and 3. The detached worktree `.worktrees/atrio-20261223-1-trial` may go.
- **Stand-in round 4 DONE** at 3c720b2a on `issue/atrio-20261223-1-standin` (to join: the mended class scenario): on 5092f533 both kill loops to the merge clean, 188 of 188, and the merge call's two harder loops (main moved, restart killed), 44 points each. Open: the mend job's loop, cut by its time limit after 188 points, no fault; the two harder loops on the request.
- Words round 4 (a89cf13a) and World round 2 (75f9b5a4) are DONE and joined.
- **The bench's plain sides ended at 03:05 local.** The Linux machine is ours until the bench names the start of its practice chain (about 15 minutes' notice); while a run of side C goes: no kill loop, no suite, nothing of ours there (`atrio-20261222-24/cto/6`, `/bench/11`). The suite and the kill loop then run on Windows.
- **Tests run only in the Linux container** (a process start: 4 s on Windows tonight, 0.1 s there). Scripts are written with the Write tool and fed in with form 1; the guard refuses a command text that names `python3`. `<scratchpad>/tl/t1.sh` runs all of the engine's test files in `/work/joined` in a minute (that folder needs `git init`). A stopped container: form 3.
- **Live jobs:** `<private>/team-engine/live/make.py <commit> [name]` makes the throwaway repository (tried); cards `live-fix`, `live-solved`, `live-stop`, `live-ask` and the rules table in `<scratchpad>/live-jobs/`. Announced and capped; the plain one shows both Team Lead calls, `live-ask` the Architect. Seen live: the start line (`trial1/`), and a headless window is woken when its background command ends; such a window starts with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`.
- **Order (`/cto/5`):** before ATRIO's first run: the lanes' tests, the kill loop on Linux, the live jobs. Beside it: the full suite, the kill loop on Windows, a fresh Opus reviewer, the Architect's attack. Runs 2 and 3 wait for the PASS; a mend that changes what the version does voids the early run. The trial of how often a sound request is stopped runs beside, on old reports.
- **Role texts:** the guard keeps `.claude/` closed on a branch too: they go in as a template file, the setup writes the two definitions; the windows' own texts wait for an `/atrio` window after the CEO's yes. What `/cto/4` asks and cannot be had goes to the CTO by number.
**PR 11** (item 87): PASS-WITH-MINORS at f0d628ba0821d570c7d432ee1c85d5b77359194e (`board/reviews/issue-atrio-20261222-6-tidybranch87-f0d628ba.md`), ready for its merge run after the engine. Its pull request's text still describes the worktree removal: correct it at the merge.

**Lane GuardQuote28 STOPPED** unmerged at e68c21050954cab9cdaa81509387d43144d3a7f5 (`/cto/39`): `issue/atrio-20261222-6-guardquote28` stays LOCAL as a source, **never pushed**; one must-fix with a tried fix (`gq28-review.md`, `<scratch>/gq28-rv/fix`). It is taken up again only on a word of the CTO.

**Before each merge run:** the review record and a "Merging on its verdict <record>" lane line on `origin/main`, the Architect asked for holds, everybody told to push nothing; after it one line to the CTO and the Architect.

**Item 171, lane GuardGaps171 CLOSED** unmerged (`/cto/39`): `issue/atrio-20261222-6-guardgaps171` stays local at 8d5005afef61500aa14c4ea0e61ab50ceb5def2f as a source, **never pushed**. The guard's reader is frozen: a form is added only when it was typed for real or did harm, and passed. Every guard review: the CEO's bar, about 1M, two rounds at most. The two readings and the push check are backlog item 172, not now.
Private folder: `<scratch>/atrio-guardquote28-private/`. No detail of it on the board, in a commit, a PR or a pushed branch.

**Lane README-r2 MERGED** at 3ea9fc03. The CEO's text, for the CTO: docs/vision.md:125 and :400 lack the README's new caution. No benchmark figure or comparison goes into any push (`atrio-20261222-17/cto/6`).

**Merged today:** NamedTests at f23a38e8, MergeLimit at 09fe1035, both public checks green. To read: the public check on 28910dee (51099163995).

**Next, when a place is free**
1. v2.8's final spend to the CTO; the merged lanes' worktrees and branches may go.
2. Reviews: PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start; its capped run needs a new sign-in by the CEO, 11M / stop 17M), PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); PR 13 once its author clears the conflict. The footer comes off each; a review by Duet never stands for ours.
3. MergeFast's page (brief 12), with parallel tests and why the machine's speed varies; the output trial; Matcher28.
4. A capped live test that a Monitor call reaches the hook.
5. "Left for the backlog" in brief 6's lane file, with "every role window may run the merge tool": give it to the CTO after the window.

**A signing or lab run** (no lab run may spend on the benchmark's key; never read or change the lab user's own settings): the how is in `<scratchpad>/signing-prep.md`, `<scratchpad>/sign_config_run3.json` and brief 6's lane file ("How a signing run is started"). v2.7.2 is signed on Linux only; the mend of gate 1 (item 158) goes into the next signed release.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- `atrio-20261223-1/cto/1` to `/cto/8`; `atrio-20261222-22/architect/4` to `/architect/44` (its C1 to C13 passed on); `atrio-20261222-6` up to `/cto/45` and `/architect/13`; `atrio-20261222-21/cto/1`, `/cto/2`; `atrio-20261222-17` up to `/cto/8`; `atrio-20261222-24/bench-tl/1`, `/bench-tl/3`, `/bench/10`, `/bench/11`, `/cto/6`. Mine: up to `atrio-20261223-1/tl/72`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **The private guard folder** `<scratch>/atrio-guardquote28-private/` and the tried fixes (`<scratch>/gg171-*`, `gq28-*`): keep until the CEO has answered on the open points; copies of the answers are in the installation's `private/requests` folder.
- **`merged.tar`** and `.claude/settings.local.json.bak-*` in the main checkout: not mine, never stage them (the CTO is told).
- **Evidence, never published** (it holds the account's address): `<scratch>/atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-win-20261222`, `atrio-signing-v272-win2-20261222`, `atrio-named-run1` (its tools: `atrio-named-tools`, `atrio-named-src`).
- **Helpers in `<scratchpad>`:** `lane.py <brief> "<text>"` (a dated lane line), `compact.py <agent id>` (real compactions), `last.py <agent id> <file>` (an agent's last message).

## Honest misses
- 2026-12-22: the probe passed its 6M limit and I saw it only at about 13M: my own window's cost was never read. Count the window too, at each lane's step.
- 2026-12-22: item 171's review briefs did not carry the CEO's bar of 2026-12-11, so crafted shapes were counted as must-fixes. Every guard review's brief names that bar.
- 2026-12-22: GuardGaps171 passed its 18M limit inside one fix round (14.2M) and I told nobody until both reviews were in. Read a lane's spend at each round's end, before its review starts.
- 2026-12-22: I called GuardQuote28 ready without seeing that the merge tool cannot take a branch that is only local. Check the road before "ready".
- 2026-12-22: I wrote "no compaction" into PR 14's review record before looking; checked before the push, none.
- 2026-12-22: twice another role's commit went out with my push, landing between the check and the push; both were meant for main.
- 2026-12-21: two agents' long test runs beside a merge; the merge timed out after an hour (their load was not the main cause).
- 2026-12-20: lane lines stamped by hand, a day late. Stamp from `date -u`.
- 2026-12-19: a merge refused on a record's form, and one on a test that pins a replaced sentence: run the tests that read the changed paths.

## Lessons
- **A reviewer of a later lane reads the base too:** a must-fix in the base stops the base's merge; reproduce it at once, then stop the run.
- **Before a push:** `git fetch`, then `git log origin/main..main` in its own call; push in the next. Another role's commit there is usually a race: look again after some seconds. The CTO's board commits may go with mine.
- **`[skip ci]`** ends the subject of a push of board files only; never on code, docs, merges, issue branches or the cut.
- **"Wildcard staging" refusals** come from a hook in the CEO's user settings, not from our guard.
- **One long test run at a time.** A lane under the gauge also runs `tools/signing`'s tests.
- **`compact_boundary` in a transcript** may be quoted text: count records, not words.
- **Fix rounds go to fresh narrow agents;** a worker cannot force-push, I do, with `--force-with-lease=<branch>:<old head>`.
- **Gate 1** also counts a sent message, a spawn and another role's commit: the state file is written and pushed last.
- **Bash only;** gh by its full path; board edits by script file; a text that holds a launch line through the Write tool.

## Local procedures
- **Merge road:** the verdict and a "Merging on its verdict <record>" line on `origin/main`; holds from the Architect; `tools/merge.py` in the background; "released" after it.
- **Spend** at every merge: `tools/atrio_spend.py agents` by round, and `tools/atrio_spend.py spend --since 2026-12-19T16:40:00Z`.
- **Live runs:** mine, capped, one plain start per command, in a scratch fixture, announced.

## Checklist
- [x] v2.7.2 tagged at 5d3e75f, v2.8 at cbc69bdf.
- [ ] v2.8's final spend told.
