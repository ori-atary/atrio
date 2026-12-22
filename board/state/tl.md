# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 15:50 UTC: `atrio-20261222-6/cto/34`, acked. **`hold/window-28-c` IS ON** from the push of this text: no merge, commit or push on `main`, and no merge run, until the CEO's `/atrio` window is done and the CTO ends it (this file is written on disk only). **GuardQuote28 is NOT pushed and not merged:** the merge tool takes a branch only from origin; the CEO is asked whether it may be public before the fix is in (road A), or the tool learns to take a local branch (road B, being built by `/cto/35`). **Now:** 1. the branch becomes ONE commit on 451b1b1d9ce79d27fd60b167159d43ea99c942ff, without the test lines `/cto/34` point 1 names (they go to item 171), and gets a short review; 2. item 171's lane opens on a LOCAL branch from that new head, never pushed. After GuardQuote28's merge: the window's dry run and short tests again, since the guard changed. The public checks on 09fe1035 and 28910dee are still to be read. Seat generation 3.
v2.7.2 and v2.8 are tagged. Open briefs: **`atrio-20261222-6`** (85M / 125M) and **`atrio-20261222-12`** (40M / 62M, and 3M / 5M apart).
**Limits until 2027-01-05:** twice a lane's central estimate; at it, one line to the CTO and go on. Never in a text that ships.

## Decisions and where each is recorded
- **Records:** lanes, contracts, dated state lines and spend in `board/briefs/<brief>/lanes.md`; reviews in `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter.
- **The order after the hold (`/cto/29`):** 1. NamedTests (done). 2. MergeLimit (done). 3. The CEO's `/atrio` window, both parts, if they are there. 4. GuardQuote28. PR 14 in a free gap after them.
- **Models:** workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; a worker may go to Opus after a failed round.
- **Tokens** to the CEO central and buffered, never dollars. `--max-budget-usd` is a technical cap only.
- **Messages to the CTO:** milestones only (STANDARD §7); all else is a lane line.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a scratch clone; no `GIT_*`; no `git stash`; never work around the guard; never name the start program in a shell command; stage by name, `git add` and `git commit` in calls of their own; LOCAL.md's machine rules; no co-author or attribution line; no Monitor tool until GuardQuote28 is merged.
- Keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.
- **Private guard gaps:** no detail in the board, a commit, a pull request or a pushed branch before the fix merges.

## Work in flight (agent task ids, brief ids)
**Running:** (a) agent aea7c0b8e7abc5e48 (Sonnet 5.6), since 15:49 UTC: GuardQuote28 folded into one commit; report `fixround6-report.md` (private); then a short review, then item 171's branch from its head. (b) **Lane LocalMerge** (`/cto/35`, 3M / 5M): the merge tool may take a branch that is only local; worktree `.worktrees/atrio-20261222-6-localmerge`, branch `issue/atrio-20261222-6-localmerge`, pushed as usual. When reviewed: the head and two plain lines to the CTO, who asks the CEO for the go; no merge without it.
**GuardQuote28 before the fold:** GuardQuote28 is at its final LOCAL head **c8f0b2ca815eeb645fed6ec2d9f94f29c4fdcbd5**: PASS-WITH-MINORS, no must-fix (`board/reviews/issue-atrio-20261222-6-guardquote28-c8f0b2ca.md`). It is being folded into one commit (`/cto/34`); the new head replaces this one. Never merge an older head of it. For item 171: the end of `fixround2-rulings.md` (private).

**The CEO's `/atrio` window** (brief 6 lane D; brief 12 section 7). All in `<scratch>/atrio-window-28/`: `window-steps.md`, `sources.md`, `apply.py`, `check.py`, the `.new` texts. Part A: role texts. Part B: seat `tl-plugin`, `/atrio-tl plugin`, brief `atrio-20261222-16` (on `main`; its area meets none of my work). Both fix rounds are in, both commits and both ways back were tried. **The texts are READY** (last check passed; the CTO told, `tl/31`). NamedTests is in, the dry run is clean, and the CTO has my word (`atrio-20261222-12/tl/33`): it asks the CEO for the time and sets a new hold. `apply.py` stops if `main` changes one of its 11 targets.

**Lane NamedTests MERGED** at f23a38e869fd8f1e3c8b84544ded3e98ca27d28e.

**Lane MergeLimit MERGED** at 09fe10353d6b6a3e2631174998742f97399324c4.

**Lane GuardQuote28 READY:** `issue/atrio-20261222-6-guardquote28`, c8f0b2ca815eeb645fed6ec2d9f94f29c4fdcbd5, LOCAL, never pushed before its merge. Choice A of `/cto/30` is done. At the CTO's word: its new review record and a new "Merging on its verdict" lane line on `main`, the Architect told, then `tools/merge.py` with the full head. Delete `<scratch>/gq` when item 171 is done (its replay uses it).
Private folder: `<scratch>/atrio-guardquote28-private/`.

**Item 171, P1,** the guard's follow-up: 9M / 14M, limit 18M, a lane of brief 6, open now by `/cto/34`, on a local branch from GuardQuote28's new head, never pushed, private until its fix merges. Its list: `fixround2-rulings.md` (its end names the first point, by `/cto/32`) and `review3.md`, both private.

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
- None.

## Message ids handled since the last hand-over
- `atrio-20261222-6/cto/26` to `/cto/35`; `atrio-20261222-14/cto/26`, `/cto/28`; `atrio-20261222-12/cto/7`; `atrio-20261222-6/architect/9`. Mine: up to `atrio-20261222-6/tl/35`.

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
