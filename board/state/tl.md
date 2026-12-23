# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-23 18:46 UTC: section 72 is built at 991b0d16 and is being checked. **Brief `atrio-20261223-1` (the team engine, on local branches) goes before all else;** then `atrio-20261223-3` to `-6`. The CEO is awake, wants speed and the timeline; the engine and the benchmark are his top priority today. Seat generation 3.
**NEXT, in this order:**
1. **The paid version is NOT frozen.** Branch `issue/atrio-20261223-1-never` (local). Head d47833dbffc5942fc61e770afc56ba0aa988b063: suite 61 of 61 files green, the kill file 15 of 15 (at db7c8a6c, same engine files), read and cleared by the Architect (`/architect/99`), but its review is **FAIL** (`board/reviews/issue-atrio-20261223-1-never-d47833db.md`): after a pause a "Cancel", "Stop" or "no" that stands in the first message is not read, and the refused work is merged.
   - **8bda5604d50d0bcaaa81894671b6bc1429fd9a5a** (sections 67, 68): the four mends hold, the Architect's word is there (`/architect/101`), 60 of 61 files green (`test_a_builders_run` is red by its own fault). Its review is **FAIL** (`board/reviews/issue-atrio-20261223-1-never-8bda5604.md`): after several pauses a refusal said again in the same words, with a change of mind between, is not read. NOT frozen; its folder is not to be used.
   - **c5e3279094548ee338358314baa8f3a8510a1fc3** (section 70): 60 of 61 files green, no mend asked by the Architect (`/architect/103`), but its review is **FAIL** (`board/reviews/issue-atrio-20261223-1-never-c5e32790.md`): a refusal first cut before it was read, then said again after a change of mind, is not read. NOT frozen; its folder `<scratch>/atrio-side-c-c5e32790` is for use only if the CTO waives (offered in `tl/190`; no answer means mending).
   - **Mended at 991b0d16fbd610ffa9d10b7e5b7d330d7aeabfca** (section 72, `/architect/104`: only the last start's own message is the same message, everything else is read; one commit, the task command and its tests; 47 of the classes that matter passed; the sweep `<scratchpad>/walk/sweep.py`: 4.46 million sequences, none wrong, and it finds the faults of both older heads).
   - **On it since 18:46 UTC, side by side:** a fresh reviewer (`<scratchpad>/tl/briefs/review-walk.md`), the full suite without the kill file (`<scratchpad>/tl/full-walk.sh`, background shell), the Architect (DONE, `/architect/105`, section 73: no mend asked, his word stands once the review and the suite pass). The kill file counts while the engine's files stay the same.
   - **Owed before `main`:** should-fixes 2, 5, 6 of the d47833db review; the plan lost when both courses after a pause break; should-fix 3 of the 8bda5604 review; `hang=2` in `test_a_builders_run`; the Writer that answers a refusal and names no leftover (section 71); seen live: a real Writer that gets a repeated message writes no part twice (section 72); section 73 point 2, an old "Yes." given to a later stop of an older job (about three lines; into this version only if another mend is needed anyway).
   - **Then freeze**: folder `<scratch>/atrio-side-c-<head8>/` by `git -c core.autocrlf=false archive <head> tools`, its `.sha256`; `<private>/team-engine/build/side-c-install.md` lines 3 and 5; "frozen" to the bench in `tl/133`'s form, to the CTO, to the Architect. The bench runs trial C once more on it, then the clean chain.
   - **Told: about 22:45 local (20:45 UTC)** (`tl/190` to the CTO, `tl/191` to the bench). The bench's question on the temp folders is answered.
2. **What stands for db7c8a6c:** the Architect cleared it (`/architect/95`, `/96`); the full suite green in the container (60 of 61 files; `test_a_builders_run`, known to fail at random, passed 5 of 5 alone); **the kill file, whole, passed there: 15 of 15** (1 h 55 min; it counts for d47833db, whose engine files are the same); trial C passed (`/bench/57`: the right end after two tries, 131 s on the loaded PC; over about 15 s between the last session and `ended` on a quiet PC is a finding for before `main`). Before the clean chain: usd_per_run unset, projects set up freshly by the final version; a run of the row `small` has 30 minutes.
3. **Agents running, three (two are lane Wait's reviewers, point 6d):** the reviewer of point 1. **The merge run of Asks1 is over: REFUSED at 18:06 UTC,** the suite passed the tool's limit of 90 minutes on the loaded PC; nothing merged, no test known to have failed, its verdict at 8df22098 stands. Again on a quiet PC after the clean chain. `main` is released (`atrio-20261223-4/tl/7`, `/tl/8`).
4. **My live jobs have ended:** `o13`, `o14` (sections 56, 57 seen live: "not built, you said no"). From the freeze to the end of the bench's chain nothing live of mine on this PC but trials A and D, one at a time, when the bench says so (`/bench/56`: after the chain's first two tasks).
5. **The container** stops when no session is attached: my background form 1 (b3ktkvakx) holds it open until about 20:30 UTC; start it again then (`<scratchpad>/tl/hold.sh` or a `sleep 14400` by form 1; no restart while tests run). If it has stopped otherwise, ask the bench (`/bench/36`). `test_a_builders_run` fails at random there by its own fault: lane Owed.
6. **Brief `atrio-20261223-3`:** **GuardFit has passed** at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, LOCAL (`board/reviews/issue-atrio-20261223-3-guardfit-c856b77e.md`; the whole answers in the private guard folder). Before its merge: my three live checks (the hook's real input, a quiet push, an unlisted tool), a quiet PC, and the push of a branch that was local (look first that it shows no open gap; else ask the CTO). **Retro** has passed (3bbb7036c0779073c25aa8f32b2b9eea02da6cc5, `board/reviews/issue-atrio-20261223-3-retro-3bbb7036.md`) and has the CEO's go (`atrio-20261223-3/cto/1`): merge shortly before the next release, after one run from an installed copy.
6b. **Brief `atrio-20261223-4`:** **Asks1 (P1) has PASSED at 8df22098b0c628d0a1286da2a3200ddf1d61284c** (`board/reviews/issue-atrio-20261223-4-asks1-8df22098.md`; its merge run on a quiet PC, after the clean chain; look first for CEO-gated paths). Its story: `issue/atrio-20261223-4-asks1`, pushed: FAIL at 42da9bdd and at cfd20ab8 (`board/reviews/issue-atrio-20261223-4-asks1-cfd20ab8.md`); round three FAIL at 26645835 on one line of the money pattern (`board/reviews/issue-atrio-20261223-4-asks1-26645835.md`), the rest holds; mended at 8df22098; with a simpler money rule and the flag `--not-compared` (`atrio-20261223-4/tl/4`; the Architect: right), passed at the fourth. Tell the CTO when P1 can be used. Then P2 and P3 side by side (`<private>/team-engine/asks-design.md`, `asks-form.md`); P2: no signing run, one capped live start of a new window (`atrio-20261223-4/architect/1`), and the check's 5 seconds against git's 10 (N6 of the first review); P3: a worker's state line names one lane only (`/cto/1`).
6d. **Brief `atrio-20261223-5`:** **Parts has passed at f2c062aabf9c309252af76baf51d5a10ee046596** and has the CEO's go (`board/decisions/2026-12-23-go-check-in-parts.md`, `/cto/1`): its merge run on a quiet PC, not beside the clean chain or a counted run; its try branch `issue/atrio-20261223-5-parts-try` on origin is to be deleted. **Lane Wait is BUILT at 9937ae4d207b4eac0eb8b13adef0439fb26e9391** (`issue/atrio-20261223-5-wait`, pushed; public check 51411290555 green; a real try of push, wait, read and delete was green, run 51408593831; flag `--on-github`); two fresh reviewers read it (`<scratchpad>/tl/briefs/review-wait.md`: FIRST the whole, SECOND only the ways to `main`). Parts and Wait go in ONE merge run on a quiet PC, then Asks1 as the first merge through GitHub's check.
6e. **Brief `atrio-20261223-6`:** taken, no lane open: lane B (the page) after the engine's freeze, lane A (the log) after Asks1 is on `main`; contracts first.
6c. **Lane Owed** opens on the paid version's head: what is owed before `main` (list below), part B of section 47, and the CEO's two rules by section 45, lanes A and B.
7. **The gate before the key** (see also `board/decisions/2026-12-23-benchmarks-on-the-subscription-first.md`) (`atrio-20261223-1/cto/10`, `board/decisions/2026-12-23-the-key-is-spent-only-behind-a-gate.md`; the key is closed until the CTO opens it): the bench runs the practice chain on Windows, on the subscription (`/bench/31`, `tl/114`), first on the version without part A as an early look; only a clean chain on the version WITH part A opens the key; **before that clean chain the token limits in the settings are set wide, at least twice the largest run of the early look (`/cto/22`; a run above half its number doubles it), and the projects are set up freshly by the final version, `usd_per_run` unset (`tl/123` to the bench);** beside it four short trials: I run A (three kills) and D (the stop of stage 1 on a core card), the bench B (a time too short) and C (an invalid key) (`/bench/33`, `tl/118`); A runs by `<scratchpad>/tl/trialA.py <top folder> builder|merge-before|merging` on folders made with `live/outside.py` (written, not tried); my books go to `<scratch>/step0/trials/A-1.tar` to `A-3.tar` and `D.tar`, the bench's to `<scratch>/step0/chain/kept`. The bench's Team Lead, who did not build the version, reads all of it against `<private>/team-engine/gate-list.md`, each line with its place in the journal. The filled list goes to the CTO. A line that fails: mend, and run again on the subscription.
**What I owe:** the paid version at the time of `tl/172`, or a word before it slips; one line to the bench and the CTO when the suite on the new head is green. The bench runs ONE practice chain on the new version, then the three bugs, then run 1 (`/bench/28`). On the Linux machine only tests in our own container (`/bench/18`: about 4 of the 20 cores stay free); nothing of ours beside a timed run; no heavy test on this PC beside one; no kill loop on this PC until the last timed run has ended. The bar of `/cto/8` holds: only a fault that loses or strands sound work, or ends a message with nothing, holds the freeze.
**PR 14's merge run is over (refused: the suite timed out under load);** main is free. Run it again on a quiet machine after the test version; its verdict stands.
Open briefs: `atrio-20261223-1` (first), `atrio-20261223-3`, `atrio-20261223-4`, `atrio-20261223-5`, `atrio-20261223-6` (all behind the engine; -6: lane B after the freeze, lane A after Asks1 is on `main`). Accepted in part, leftovers in backlog item 180: `atrio-20261219-1`, `atrio-20261222-6`, `atrio-20261222-12`.
**Estimates, not limits:** each piece is estimated in tokens and in time and measured, my window included; at twice the estimate one dated lane line and a fresh look, then on. Inside a brief I decide alone. Back to the CTO only for: a changed scope, a waiver, the CEO's yes, the CEO's own money. The technical cap on each started run stays.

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
**The engine.** Contract: `<private>/team-engine/joined-2.md` (a later section wins; it ends with 59; 47 is fewer sessions; 45 is the design gate (lane A) and time in place of tokens (lane B), for the branch after the new version) and `task-command.md`; the workers' page `build/lane-common.md`; the container and its ONLY three command forms `build/linux.md`; the story in `board/briefs/atrio-20261223-1/lanes.md`. **All branches local, never pushed.** The Architect changes the contract.
- **22e13d6a** (`issue/atrio-20261223-1-joined`) was frozen at 06:05 UTC and is NOT the version for run 1: the bench's practice ended right work as "cannot" (`/bench/15`). Its review stands (`board/reviews/issue-atrio-20261223-1-joined-22e13d6a.md`); its suite on Linux: 57 of 61 files green; red are two house checks (being mended) and two gauge tests at random under load.
- **The practice, read by me:** task 1 lost right work (section 40); task 2 merged, but its reply set off an unasked job, and two rounds went to hand-edited data (section 41); task 3 merged, 13 minutes before its first build, two of three extra rounds for the card's form (section 42); task 4 merged, a false "Not finished" (section 43). Evidence: `<scratch>/atrio-practice-c1-read`, `-c2-read`, `-c3-end`, `-c4-read` and `atrio-practice-c-task0N-reports`.
- **Live on 22e13d6a and before:** `o1`, `o3`, `o5`, `o8` to `o11` merged and work by hand; `o1` had shown task 1's fault and I had read only its end.
- **Owed before `main`:** section 24.C with points 19 to 27 of sections 25 to 30, the F of section 31, a change that hides only some of the old tests (section 35), a reply that names the limit as the reason, call 2's text reaching the reply (section 50), the two points of section 51.4 with its warning, what sections 52 to 55 call owed, the test `test_a_builders_run`, the last mutant's test, the two setup faults of the install trial, the whole kill file on Windows and Linux, the full suite on Windows.
- **Live jobs, how:** `<private>/team-engine/live/make.py <commit> <name>`, then `start <job>`; an answer: `start <job> --answer <n> <word> --as cto|architect [--from <file>]`; the book: `.git/atrio-engine/<job>/journal.jsonl`; a run's last answer: `<scratchpad>/tl/lastres.py <file> <chars>`; the sessions of a task in order: `<scratch>/atrio-engine-live/sess.py <sessions folder>`.
- The worktrees of the engine's ended lanes may go once the version is frozen.
- **Tests run only in the Linux container** (a process start: 4 s on Windows tonight, 0.1 s there). Scripts are written with the Write tool and fed in with form 1; the guard refuses a command text that names `python3`. `<scratchpad>/tl/t1.sh` runs all of the engine's test files in `/work/joined` in a minute (that folder needs `git init`). A stopped container: form 3.
- **Live jobs:** `<private>/team-engine/live/make.py <commit> [name]` makes the throwaway repository (tried); cards `live-fix`, `live-solved`, `live-stop`, `live-ask` and the rules table in `<scratchpad>/live-jobs/`. Announced and capped; the plain one shows both Team Lead calls, `live-ask` the Architect. Seen live: the start line (`trial1/`), and a headless window is woken when its background command ends; such a window starts with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`.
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
- None. (The bench's runner puts back `.git/atrio-engine/` and the origin, `/bench/58`.)

## Message ids handled since the last hand-over
- `atrio-20261223-4/architect/1`, `/cto/1`, `/cto/2`; `atrio-20261223-3/cto/1`; brief `atrio-20261223-5`, `/cto/1`, `/cto/2`; brief `atrio-20261223-6`, `/cto/1`.
- `atrio-20261223-1/cto/1` to `/cto/10`; `atrio-20261222-22/architect/4` to `/architect/57`, `/architect/59`, `/architect/60`, `/architect/61`, `/architect/63`, `/architect/65`, `/architect/66`, `/architect/70`, `/architect/72`, `/architect/73`, `/architect/77`, `/architect/80`, `/architect/82`, `/architect/83`, `/architect/84`, `/architect/87`, `/architect/89`, `/architect/90`, `/architect/91`, `/architect/93`, `/architect/94`, `/architect/95`, `/architect/96`, `/architect/97`, `/architect/98`, `/architect/99`, `/architect/100`, `/architect/101`, `/architect/102`, `/architect/103`, `/architect/104`, `/architect/105`, `/cto/15`, `/cto/19`, `/cto/21`, `/cto/22`; `atrio-20261222-6` up to `/cto/45` and `/architect/13`; `atrio-20261222-21/cto/1`, `/cto/2`; `atrio-20261222-17` up to `/cto/8`; `atrio-20261222-24`: the bench's up to `/bench/58` (53 to 55 never came to me), the CTO's up to `/cto/9`. Mine: up to `atrio-20261223-1/tl/192`, `atrio-20261223-6/tl/1`, `atrio-20261223-5/tl/3`, `atrio-20261223-4/tl/8`, `atrio-20261222-21/tl/8`, `atrio-20261222-6/tl/52`, `atrio-20261222-17/tl/6`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **The private guard folder** `<scratch>/atrio-guardquote28-private/` and the tried fixes (`<scratch>/gg171-*`, `gq28-*`): keep until the CEO has answered on the open points; copies of the answers are in the installation's `private/requests` folder.
- **`merged.tar`** and `.claude/settings.local.json.bak-*` in the main checkout: not mine, never stage them (the CTO is told).
- **Evidence, never published** (it holds the account's address): `<scratch>/atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-win-20261222`, `atrio-signing-v272-win2-20261222`, `atrio-named-run1` (its tools: `atrio-named-tools`, `atrio-named-src`).
- **Helpers in `<scratchpad>`:** `lane.py <brief> "<text>"` (a dated lane line), `compact.py <agent id>` (real compactions), `last.py <agent id> <file>` (an agent's last message).

## Honest misses
- 2026-12-23: live job `o1` had shown the fault that the practice found; I had read its end and not its stops. Read every stop of a live job.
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
