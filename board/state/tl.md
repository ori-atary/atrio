# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 21:06 UTC: (`/cto/45` read, no ack needed; the Architect holds nothing against PR 14, `/architect/13`, its INDEX line follows my word that the run is over) (`tl/49` is sent) **`hold/bench-early-look` is ON again (the CTO allowed the bench one more round tonight): no merge run and no large test run until the bench says it is over or off. I owe the bench a new "quiet" when PR 11's worker has ended (`atrio-20261222-21/tl/6`). PR 11 is narrowed to the two branch deletes, no worktree removed (`atrio-20261222-6/architect/12`, `/cto/44`); its contract is changed and a fresh worker is on it. The probe is done and ACCEPTED by the CTO; 2.9's design is with the Architect.** Before: (the bench is told, and waits for my "quiet" after its word) `atrio-20261222-21/cto/2`: the bench runs an early private look at 2.9 tonight with a copy of the probe's script. **I tell "ATRIO bench team leader" and the CTO at once:** (1) whether the guard checks 1b and 1c passed; (2) whether the script carried its own bug, with the final script's path. `hold/bench-early-look`: about 30 quiet minutes from the bench's word to its word that it is over: no merge run, no large test run. `atrio-20261222-6/cto/43`: the guard stays as it is until 2.9 (the CEO's yes); PR 14 is free: its edit says that judging unlisted tools comes with 2.9, then a short check and its run, behind the probe; 2.9's program is named "the team engine", and I note what surprised me in the probe for its design (`<private>/probe-2-9/surprises.md`). The probe's challenge and contract are in its lane file; its worker is running. **new brief `atrio-20261222-21` (the probe of 2.9's line, 3M / 6M) is acknowledged and comes FIRST,** before PR 11's run and PR 14. TidyBranch87's fix round is pushed at 84e848c0, its long test run is still on. PR 11's review FAILED and its fix round is open; the public checks on 3ea9fc03, 091078c8 and 04acbae3 are green. `/cto/42`: PR 14 waits for the CEO's answer on the guard, then one edit, one short check, one run. The hand-over in place is marked. **The README is MERGED** at 3ea9fc034bf7e8ff4f8665b6e884d41eda2d5eb2 (6264 passed, 5 skipped, 36:37), the report on it is at the end of `board/briefs/atrio-20261222-17/lanes.md`, accepted by the CTO (a3b68f71). LocalMerge is merged at f958cf9d, its public check green. **Both guard lanes are closed unmerged** (`atrio-20261222-6/cto/39`, `/cto/41`): `main` keeps its guard; what stays open is with the CTO and the CEO, privately. No merge run is on, no sub-agent runs, `main` is free for everybody.. Seat generation 3.
v2.7.2 and v2.8 are tagged. Open briefs: **`atrio-20261222-6`** (85M / 125M), **`atrio-20261222-12`** (40M / 62M, and 3M / 5M apart) and **`atrio-20261222-21`** (3M / 6M).
**Estimates, not limits (`atrio-20261222-6/cto/45`, `board/decisions/2026-12-22-budgets-go-quiet-estimates-stay.md`):** each piece is estimated in tokens and in time and measured, my window included; at twice the estimate one dated lane line on why and a fresh look at the road, then on. Inside a brief I decide alone, a third failed review too. Back to the CTO only for: a changed scope, a waiver, the CEO's yes, the CEO's own money. The technical cap on each started run stays.

## Decisions and where each is recorded
- **Records:** lanes, contracts, dated state lines and spend in `board/briefs/<brief>/lanes.md`; reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **The order (`atrio-20261222-21/cto/1`):** 1. the probe of 2.9's line. 2. TidyBranch87 (PR 11): its review may run beside the probe, its merge run waits. 3. PR 16's review; PR 14 as `/cto/43` says. Both guard lanes are stopped.
- **Models:** workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; a worker may go to Opus after a failed round.
- **To the CEO:** time, and a warning at the last tenth of the weekly use; token estimates are kept inside, never dollars. `--max-budget-usd` is a technical cap only.
- **Messages to the CTO:** milestones only (STANDARD §7); all else is a lane line.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a scratch clone; no `GIT_*`; no `git stash`; never work around the guard; never name the start program in a shell command; stage by name, `git add` and `git commit` in calls of their own; LOCAL.md's machine rules; no co-author or attribution line; no Monitor tool.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.
- **Private guard gaps:** no detail in the board, a commit, a pull request or a pushed branch before the fix merges.

## Work in flight (agent task ids, brief ids)
**Running:** lane TidyBranch87 (PR 11, item 87): a fresh Sonnet worker ae7bef7ec56cb5270 since 2026-12-22 20:59 UTC ("take worktree removal out"), from db912a86f3e2905f56dad0992a152acef8ad3432 on `issue/atrio-20261222-6-tidybranch87`; 5.1M used before it, 2M / 3M for this round with its review.
2. PR 14: PASS-WITH-MINORS at c2be42da2cd1ae3a718ad78747cfef524f60c2d5 (`board/reviews/issue-duet-43-harness-map-c2be42da.md`), READY: its merge run after the bench's hold; the Architect is asked for the INDEX line and a forward line in its consult (`atrio-20261222-6/tl/49`).
**Next steps:** 1. The bench's word that its look is over. 2. TidyBranch87's report, its spend, then a fresh Opus review of the new head; the merge run after the bench's word. 3. The list "Next, when a place is free".

**Lane GuardQuote28 STOPPED** unmerged at e68c21050954cab9cdaa81509387d43144d3a7f5 (`/cto/39`): `issue/atrio-20261222-6-guardquote28` stays LOCAL as a source, **never pushed**; one must-fix with a tried fix (`gq28-review.md`, `<scratch>/gq28-rv/fix`). It is taken up again only on a word of the CTO.

**Before each merge run:** the review record and a "Merging on its verdict <record>" lane line on `origin/main`, the Architect asked for holds, everybody told to push nothing; after it one line to the CTO and the Architect.

**Item 171, lane GuardGaps171 CLOSED** unmerged (`/cto/39`): `issue/atrio-20261222-6-guardgaps171` stays local at 8d5005afef61500aa14c4ea0e61ab50ceb5def2f as a source, **never pushed**. The guard's reader is frozen: a form is added only when it was typed for real or did harm, and passed. Every guard review: the CEO's bar, about 1M, two rounds at most. The two readings and the push check are backlog item 172, not now.
Private folder: `<scratch>/atrio-guardquote28-private/`. No detail of it on the board, in a commit, a PR or a pushed branch.

**Lane README-r2 MERGED** at 3ea9fc03. The CEO's text, for the CTO: docs/vision.md:125 and :400 lack the README's new caution. No benchmark figure or comparison goes into any push (`atrio-20261222-17/cto/6`).

**Lane HarnessMap43 (PR 14) HELD** (`tl/46`; line 11 of the page is no longer true, one small edit and a short check first): `issue/duet-43-harness-map`, 9e7eb21ec2d9f46a6cb835314e7d36e5ddbfd448, PASS (`board/reviews/issue-duet-43-harness-map-9e7eb21e.md`). It still needs a suite run. Take the "Generated by" footer off PR 14 first; its line in `docs/INDEX.md` is the Architect's, at the merge.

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
- `atrio-20261222-6/cto/31` to `/cto/45`; `atrio-20261222-21/cto/1`, `/cto/2`; `atrio-20261222-17/cto/4` to `/cto/8`; `atrio-20261222-6/architect/10` to `/architect/13`. Mine: up to `atrio-20261222-21/tl/6`, `atrio-20261222-6/tl/49` and `atrio-20261222-17/tl/6`.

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
