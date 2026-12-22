# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 13:20 UTC (handed over in place; `hold/bench-atrio-run` ENDED by `atrio-20261222-14/cto/28`, the machine is free). **NamedTests' MERGE RUN IS ON** (`tools/merge.py` in the background, output in `<scratchpad>/merge-namedtests.log`; `hold/namedtests-run` sent to the Architect, and the CTO pushes nothing): push nothing to `main`, start no large test, until it ends. Then: the result to the CTO, who asks the CEO for the window's time; "hold/namedtests-run ends" to the Architect. **First sub-agent after the re-boot: GuardQuote28, choice A, below.** Seat generation 3.
v2.7.2 and v2.8 are tagged. Open briefs: **`atrio-20261222-6`** (85M / 125M) and **`atrio-20261222-12`** (40M / 62M, and 3M / 5M apart).
**Limits until 2027-01-05:** twice a lane's central estimate; at it, one line to the CTO and go on. Never in a text that ships.

## Decisions and where each is recorded
- **Records:** lanes, contracts, dated state lines and spend in `board/briefs/<brief>/lanes.md`; reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **The order after the hold (`/cto/29`):** 1. NamedTests' merge run. 2. The CEO's `/atrio` window, both parts. 3. MergeLimit. 4. GuardQuote28. PR 14 in a free gap after them.
- **Models:** workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; a worker may go to Opus after a failed round.
- **Tokens** to the CEO central and buffered, never dollars. `--max-budget-usd` is a technical cap only.
- **Messages to the CTO:** milestones only (STANDARD §7); all else is a lane line.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a scratch clone; no `GIT_*`; no `git stash`; never work around the guard; never name the start program in a shell command; stage by name, `git add` and `git commit` in calls of their own; LOCAL.md's machine rules; no co-author or attribution line; no Monitor tool until GuardQuote28 is merged.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.
- **Private guard gaps:** no detail in the board, a commit, a pull request or a pushed branch before the fix merges.

## Work in flight (agent task ids, brief ids)
**No sub-agent runs.**

**The CEO's `/atrio` window** (brief 6 lane D; brief 12 section 7). All in `<scratch>/atrio-window-28/`: `window-steps.md`, `sources.md`, `apply.py`, `check.py`, the `.new` texts. Part A: role texts. Part B: seat `tl-plugin`, `/atrio-tl plugin`, brief `atrio-20261222-16` (on `main`; its area meets none of my work). Both fix rounds are in, both commits and both ways back were tried. **The texts are READY** (last check passed; the CTO told, `tl/31`). **Next:** NamedTests' merge, then my word to the CTO, who sets the hold on the other roles (step 1) and asks the CEO for the time. `apply.py` stops if `main` changes one of its 11 targets.

**Lane NamedTests READY:** `issue/atrio-20261222-12-namedtests`, 6b8ff79306104dee34362339bafc3343512267aa, PASS (`board/reviews/issue-atrio-20261222-12-namedtests-6b8ff793.md`). Its "Merging on its verdict" line first.

**Lane MergeLimit READY** (60 to 90 min): `issue/atrio-20261222-6-mergelimit`, a8e0632deea1c9e173f5dd9cd9052ab07884da04, PASS-WITH-MINORS; the CEO's yes is in `board/decisions/2026-12-22-go-merge-limit-90-minutes.md`. Push nothing to `main` during its run.

**Lane GuardQuote28:** `issue/atrio-20261222-6-guardquote28`, e170db3ca1ebc2d024805a8c46966744e4db61b8, LOCAL, never pushed before its merge. 30a73acb passed two reviews with minors (`board/reviews/issue-atrio-20261222-6-guardquote28-30a73acb.md`); **e170db3c FAILED** its delta review: three must-fixes, all in the one loosened reading (`board/reviews/issue-atrio-20261222-6-guardquote28-e170db3c.md`; `review3.md` in the private folder, with tried mends). **`/cto/30`: A.** A fresh worker takes that one reading out (back to 30a73acb's), keeps the array change, the refusal's words, the test note and the page, and makes the page true for it, with the way round (the file tool, or a command of its own); local commit only; 1M / 2M with one short delta review. **If that review fails, the lane merges at 30a73acb.** The reading is item 171's first point. My rulings: a few forms stay refused, named on the page. After the hold, mine on this head: `tools/test_atrio_guard*.py` (four files), `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`, the replay in `<scratch>/gq` (then delete that folder).
Private folder: `<scratch>/atrio-guardquote28-private/`.

**Item 171, P1,** the guard's follow-up: 9M / 14M, limit 18M, a lane of brief 6, opened when GuardQuote28 is merged, private until its fix merges. Its list: OUT in `fixround2-rulings.md`, and `review3.md`.

**Lane HarnessMap43 (PR 14) READY:** `issue/duet-43-harness-map`, 9e7eb21ec2d9f46a6cb835314e7d36e5ddbfd448, PASS (`board/reviews/issue-duet-43-harness-map-9e7eb21e.md`). It still needs a suite run. Take the "Generated by" footer off PR 14 first; its line in `docs/INDEX.md` is the Architect's, at the merge.

**Next, when a place is free**
1. v2.8's final spend to the CTO; the merged lanes' worktrees and branches may go.
2. Reviews: PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start; its capped run needs a new sign-in by the CEO, 11M / stop 17M), PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); PR 13 once its author clears the conflict. The footer comes off each; a review by Duet never stands for ours.
3. MergeFast's page (brief 12), with parallel tests and why the machine's speed varies; the output trial; Matcher28.
4. A capped live test that a Monitor call reaches the hook.
5. "Left for the backlog" in brief 6's lane file: give it to the CTO after the window.

**A signing or lab run** (no lab run may spend on the benchmark's key; never read or change the lab user's own settings): the how is in `<scratchpad>/signing-prep.md`, `<scratchpad>/sign_config_run3.json` and brief 6's lane file ("How a signing run is started"). v2.7.2 is signed on Linux only; the mend of gate 1 (item 158) goes into the next signed release.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `atrio-20261222-6/tl/31` to the CTO (the window's texts are ready; what it needs).

## Message ids handled since the last hand-over
- `atrio-20261222-6/cto/26` to `/cto/30`; `atrio-20261222-14/cto/26`, `/cto/28`; `atrio-20261222-6/architect/9`. Mine: up to `atrio-20261222-6/tl/32`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **`merged.tar`** and `.claude/settings.local.json.bak-*` in the main checkout: not mine, never stage them (the CTO is told).
- **Evidence, never published** (it holds the account's address): `<scratch>/atrio-linux-evidence-20261222`, `atrio-linux-run2-evidence`, `atrio-signing-v272-win-20261222`, `atrio-signing-v272-win2-20261222`, `atrio-named-run1` (its tools: `atrio-named-tools`, `atrio-named-src`).
- **Helpers in `<scratchpad>`:** `lane.py <brief> "<text>"` (a dated lane line), `compact.py <agent id>` (real compactions), `last.py <agent id> <file>` (an agent's last message).

## Honest misses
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
