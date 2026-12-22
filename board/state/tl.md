# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 17:24 UTC: `atrio-20261222-6/cto/37`: `hold/window-28-c` ended, the CEO's `/atrio` window is done (d836ea3, record 3bfc42e). **LocalMerge's merge run is on,** started right after the push of this text and the Architect's: output `<scratch>/atrio-merge-localmerge.txt`; after a compaction look there and at `git log origin/main` first. Nobody pushes to `main` during it. Then GuardQuote28 by the private road. **The README's run does not start:** it waits for the CEO's word on two lines about cost. The public check on d836ea3 (51121617713) is mine to watch. The new role texts hold from my next boot. Seat generation 3.
v2.7.2 and v2.8 are tagged. Open briefs: **`atrio-20261222-6`** (85M / 125M), **`atrio-20261222-12`** (40M / 62M, and 3M / 5M apart) and, for one lane, **`atrio-20261222-17`** (3M / 5M).
**Limits until 2027-01-05:** twice a lane's central estimate; at it, one line to the CTO and go on. Never in a text that ships.

## Decisions and where each is recorded
- **Records:** lanes, contracts, dated state lines and spend in `board/briefs/<brief>/lanes.md`; reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **The order (`/cto/36`):** 1. the CEO's `/atrio` window (done). 2. LocalMerge's merge run (on). 3. GuardQuote28's, by the private road. 4. the README's. PR 14 in a free gap after them.
- **Models:** workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; a worker may go to Opus after a failed round.
- **Tokens** to the CEO central and buffered, never dollars. `--max-budget-usd` is a technical cap only.
- **Messages to the CTO:** milestones only (STANDARD §7); all else is a lane line.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a scratch clone; no `GIT_*`; no `git stash`; never work around the guard; never name the start program in a shell command; stage by name, `git add` and `git commit` in calls of their own; LOCAL.md's machine rules; no co-author or attribution line; no Monitor tool until GuardQuote28 is merged.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.
- **Private guard gaps:** no detail in the board, a commit, a pull request or a pushed branch before the fix merges.

## Work in flight (agent task ids, brief ids)
**Running:** GuardGaps171's fix round only (below). No merge run is on. The hand-over is marked.
**First steps after the re-boot:** 1. GuardGaps171's fix round, running; 2. the merge runs in their order.

**The CEO's `/atrio` window is DONE:** d836ea3, record 3bfc42e. No second Team Lead now (`82fb539`).

**Lane LocalMerge READY, the CEO's go is in** (`board/decisions/2026-12-22-go-local-branches-in-the-merge-tool.md`, head 6a1c4337): `issue/atrio-20261222-6-localmerge`, branch head 0ec1f9b63d6f3b95fea687ec0b374d99c52ff409, pushed; PASS-WITH-MINORS at 6a1c43379450a644eff499f3abed459120d7b5f1 (`board/reviews/issue-atrio-20261222-6-localmerge-6a1c4337.md`), then one docs commit, which keeps the verdict. Its run: `tools/merge.py issue/atrio-20261222-6-localmerge 0ec1f9b63d6f3b95fea687ec0b374d99c52ff409 --repo <main checkout>`.

**Lane GuardQuote28 READY:** `issue/atrio-20261222-6-guardquote28`, 161a0a887968793aae2ec1e5b7d5ce85fc781491, one commit on 451b1b1d, LOCAL, **never pushed**; PASS (`board/reviews/issue-atrio-20261222-6-guardquote28-161a0a88.md`); my large guard tests passed on the same guard code. Its run, only after LocalMerge is merged: the same command with this branch, this head and `--local-branch`. Never merge or push an older head of it.

**Before each merge run:** the review record and a "Merging on its verdict <record>" lane line on `origin/main`, the Architect asked for holds, everybody told to push nothing; after it one line to the CTO and the Architect.

**Item 171, lane GuardGaps171** (9M / 14M, limit 18M; brief 6): `issue/atrio-20261222-6-guardgaps171`, 2329cf2917a9e2763aa88f306aff8ab89cf1c900 on 161a0a88, LOCAL, **never pushed**, private until it merges. Its brief is `item171-brief.md` (three phases) in the private folder. **Phase 1 is built; both reviews FAILED it.** Side A (what gets past, `171-review-a.md`): two must-fixes, one of them a loosening, seven should-fixes; tried fixes for both musts and four shoulds; its question 5 (cuts of the public test inputs) is not finished. Side B (ordinary work refused, `171-review-b.md`): one must-fix (the folder-target rule), three should-fixes; tried fix `<scratch>/gg171-rb/mkfix.py`, replayed on all past commands. **The fix round for both runs** since 16:58 UTC (agent ad013be81a319a3b6, Opus 5.6; `171-fixround1-report.md`); then a delta review by two sides again, then phases 2 and 3 with fresh workers. My ruling: a settings-file backup into a folder stays refused, as with its name written out, and the refusal says the way round (another name). Before its merge it is folded into one commit.
Private folder: `<scratch>/atrio-guardquote28-private/`. No detail of it on the board, in a commit, a PR or a pushed branch. Delete `<scratch>/gq` when item 171 is done.

**Lane README READY** (`atrio-20261222-17/cto/4`; 3M / 5M): `issue/atrio-20261222-17-readme`, 0d648d1fc5c67b89c12877e09d28af258453a96a, pushed; both texts equal the approved page; PASS-WITH-MINORS (`board/reviews/issue-atrio-20261222-17-readme-0d648d1f.md`). The go is written (`board/decisions/2026-12-22-go-readme-and-manual-opening.md`); its merge run is the fourth. The CEO may add one line on cost: the CTO says so before the run; it then needs a new head, a review and a new go. At the merge the Architect changes the proposal's line in `docs/INDEX.md:63`.

**Lane HarnessMap43 (PR 14) READY:** `issue/duet-43-harness-map`, 9e7eb21ec2d9f46a6cb835314e7d36e5ddbfd448, PASS (`board/reviews/issue-duet-43-harness-map-9e7eb21e.md`). It still needs a suite run. Take the "Generated by" footer off PR 14 first; its line in `docs/INDEX.md` is the Architect's, at the merge.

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
- `atrio-20261222-6/cto/31` to `/cto/37`; `atrio-20261222-17/cto/4`. Mine: up to `atrio-20261222-6/tl/37` and `atrio-20261222-17/tl/1`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **`merged.tar`** and `.claude/settings.local.json.bak-*` in the main checkout: not mine, never stage them (the CTO is told).
- **Evidence, never published** (it holds the account's address): `<scratch>/atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-win-20261222`, `atrio-signing-v272-win2-20261222`, `atrio-named-run1` (its tools: `atrio-named-tools`, `atrio-named-src`).
- **Helpers in `<scratchpad>`:** `lane.py <brief> "<text>"` (a dated lane line), `compact.py <agent id>` (real compactions), `last.py <agent id> <file>` (an agent's last message).

## Honest misses
- 2026-12-22: I called GuardQuote28 ready without seeing that the merge tool cannot take a branch that is only local. Check the road before "ready".
- 2026-12-22: I wrote "no compaction" into PR 14's review record before looking; checked before the push, none.
- 2026-12-22: twice another role's commit went out with my push, landing between the check and the push; both were meant for main.
- 2026-12-21: two agents' long test runs beside a merge; the merge timed out after an hour (their load was not the main cause).
- 2026-12-20: lane lines stamped by hand, a day late. Stamp from `date -u`.
- 2026-12-19: a merge refused on a record's form, and one on a test that pins a replaced sentence: run the tests that read the changed paths.

## Lessons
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
