# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 12:38 UTC (GuardQuote28 passed both reviews and is in its last small round; NamedTests and PR 14 are READY; the window's texts passed their delta review and a last short check of the changed lines runs; `hold/bench-atrio-run` is ON, acked: until it ends by name no merge run, no large test run, no container). **Order after the hold (`/cto/29`): NamedTests' run, the CEO's window (both parts), MergeLimit, GuardQuote28; PR 14 in a free gap after them.** The hold may last longer: the benchmark's setup is being repeated. Seat generation 3.
v2.7.2 and v2.8 are tagged. Open briefs:
**`atrio-20261222-6`** (2.8; 85M / 125M). **`atrio-20261222-12`** (several Team Leads and MergeFast's page; 40M / 62M, and 3M / 5M apart). v2.7.2 comes first wherever they compete.
**ONE RELEASE, v2.8** (`board/decisions/2026-12-22-one-release-2-8-key-today-and-double-budgets.md`): both briefs ship in it from one approved joined branch, after v2.7.2's tag; texts that ship say 2.8. Where this file says 2.8.1, read v2.8.
**Limits until 2027-01-05:** twice a lane's central estimate; at it, one line to the CTO and go on. A FAIL, a gated text and a hard line still stop. Nothing of this enters a text that ships.

## Decisions and where each is recorded
- **Records:** lane plans, contracts, states, figures and spend in `board/briefs/atrio-20261219-1/lanes.md` and
  `board/briefs/atrio-20261222-6/lanes.md`. A "## Lanes" list names each lane as "**Lane Name**" with ONE branch; every lane has
  state lines "- <date> <HH:MM> UTC Lane <name>: ..." with the same name. Reviews in
  `board/reviews/<branch with / as ->-<head8>.md` with the merge tool's front matter (`ceo_only` is `[]` or must-fix NUMBERS).
- **The night plan** (`2026-12-22-the-night-with-the-cto.md`): the CTO decides what is theirs tonight; bring it anything that would
  stop the road. For the CEO in the morning: gated text, v2.7.2's note and tag, anything on the benchmark's key.
- **Models** (`2026-12-22-go-models-5-6.md`): workers and helpers Sonnet 5.6 medium, reviewers Opus 5.6 high; the definitions carry
  it. A worker may go to Opus after a failed round. Signing on Claude Code 2.1.354 (installed in the terminal and the lab).
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only ($50 a signing run; a miss or
  a run past 1.5x is reported before anything follows; another run needs the CTO).
- **Reports to the CTO** (`/cto/16`): only the trial's result, the tag's door, a stop, a gated path, or the ceiling at risk. All else is a lane line. v2.7.2
  ships without the plugin files and its note says so.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo; no `GIT_*`; never
  `git stash`; never work around the guard; never name the start program in a shell command; stage by name; plain
  `git push origin <branch>` with no `-q` and no redirection; LOCAL.md's machine rules; no co-author or attribution line.
- `/cto/2`, `/cto/3` of the open brief: keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
**v2.8 IS TAGGED** at cbc69bdf2e2a4f2cc5b4f19c8b9436c4ef83c5ae (14:05 local; `board/decisions/2026-12-22-go-v2-8-release-note-and-tag.md`); the CTO told the Architect and the bench TL. Docs and code may go to `main` again. Left: its final spend to the CTO; the merged lanes' worktrees and branches may go.
**The CEO's `/atrio` window** (part A: lane D's role texts with item 167; part B: section 7, seat `tl-plugin`, `/atrio-tl plugin`, brief `atrio-20261222-16`): the texts, `window-steps.md`, `sources.md` (its Open list), `apply.py` and `check.py` are in `<scratch>/atrio-window-28/`, drafted by worker `abeb628815bfea701` (done). Fix round 1 is done (`fixround1-rulings.md`; the state before it in `before-fix1/`). The delta review passes all three parts with minors (`findings-delta1.md`). The last small edits are in, and both commits and both ways back were tried on a scratch copy. **Running: reviewer `ad83d0c1c34e7801c` (Opus), the changed lines only.** Then my "ready" to the CTO, who asks the CEO for no time before it. On a no to part B, part A alone. Its Open list: items for the CTO's backlog when the window is over.
**Lane NamedTests IS READY** at 6b8ff79306104dee34362339bafc3343512267aa, PASS (`board/reviews/issue-atrio-20261222-12-namedtests-6b8ff793.md`; push its "Merging on its verdict" line first); brief `atrio-20261222-12`, `issue/atrio-20261222-12-namedtests`: two tests part B turns red. Its merge goes first after the hold; the window waits for that merge. Brief 16 is on `main`; its area meets none of my open work.

**Lane MergeLimit IS READY** (60 to 90 minutes): `issue/atrio-20261222-6-mergelimit`, a8e0632deea1c9e173f5dd9cd9052ab07884da04, pushed, PASS-WITH-MINORS, its public check green. The CEO said yes at a8e0632d (`/cto/26`); the go record comes from the CTO before its run. **It waits for a time the CTO names (`/cto/26`),** the benchmark needs the machine first; it then moves onto the new `main` if the merge tool asks for it. During its run push nothing to `main`: two board commits made v2.8's run merge twice.

Lane **GuardQuote28**, worktree and branch `issue/atrio-20261222-6-guardquote28`, head 30a73acb5506d2a67be71ec121faa6ed6497a346 (rebased onto `main` 451b1b1d; before it 4a62e607), OUT of v2.8, local, NEVER pushed before its merge. Fix round 1 is done and its four test files pass (1527, 628, 1271 with 1 skipped). Findings and the report ONLY in `<scratch>/atrio-guardquote28-private/` (`passes.md`, `refusals.md`, `fixround1-report.md`; the report also holds one new gap outside the lane: read, the CTO told in general words). My ruling on its S2: it stays refused, a named limit.
**Both reviews pass 30a73acb with minors** (`board/reviews/issue-atrio-20261222-6-guardquote28-30a73acb.md`; `review2-*.md` in the private folder). **Running: worker `ae4f284c08eb12d75` (Opus), fix round 2, the last,** on `fixround2-rulings.md` there; it commits locally only. Then a fresh Opus delta review (what gets past and ordinary work, on the changed reading). No round after this one (`/cto/29`). The leftovers and six older gaps are **item 171, P1,** 9M / 14M, limit 18M, a lane of this brief that opens when GuardQuote28 is merged; private until its fix merges; their findings go only into `review2-passes.md` and `review2-refusals.md` in the private folder, the board record names no form. AFTER the hold, mine on this head: its four guard test files again, `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`, the replay in `<scratch>/gq` (delete that folder at the end).
**Lane HarnessMap43 (PR 14) IS READY:** `issue/duet-43-harness-map`, 9e7eb21ec2d9f46a6cb835314e7d36e5ddbfd448, PASS (`board/reviews/issue-duet-43-harness-map-9e7eb21e.md`). It merges after NamedTests (the CTO), when no other run waits; take the "Generated by" footer off PR 14 first. The line in `docs/INDEX.md` is the Architect's (told).

**Next, after v2.8's tag:**
1. The CEO's `/atrio` window (above); backlog items 164 to 167.
2. The output trial; the `/atrio` window (lane D and 2.8.1's part; its text is ready by the tag; it never moves `main` between a merge and its tag); the pilot's figures; Matcher28 with D. Parallel tests and why the machine's speed varies: with MergeFast's page.
3. **Reviews whenever a place is free:** PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start), PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); then MergeFast's page (2.8.1's brief). PR 16's capped run now needs a NEW sign-in by the CEO.
4. **A capped live test that a Monitor call reaches the hook** (Monitor149 is in). Until the guard lane is merged, no agent uses the Monitor tool to change files or push.


STANDARD §8 and the gauge stay untouched in 2.8. **LINUX IS SIGNED** at 7f109de (`board/reviews/signing-v2.7.2-linux-20261222.md`); v2.7.2 ships signed on Linux only (`board/decisions/2026-12-22-v2-7-2-signed-on-linux-only.md`); the mend of gate 1 (item 158) goes into the next signed release.
**The lab is clean** (08:15 UTC, `/cto/11`, `/cto/12` done, told to both): the trial folders and the lab's own sign-in are gone. **Evidence** (keep; it holds the account's address, never publish it): `<scratch>/atrio-linux-evidence-20261222` (all lab runs and transcripts, 1,188 files checked by hash),
`<scratch>/atrio-linux-run2-evidence`, `<scratch>/atrio-signing-v272-win-20261222` (session 97c9a1b4), `<scratch>/atrio-signing-v272-win2-20261222` (session dc1a3b13). `<scratch>/atrio-named-run1` (the named seat's live run, session 72401dc1; its tools in `<scratch>/atrio-named-tools`, the head's copy in `<scratch>/atrio-named-src`).

**Outside PRs, after v2.7.2's tag** (`atrio-20261222-6/cto/7`): PR 16 (item 145): review, then its one capped run on 2.8's candidate before 2.8's tag, stop 17M, central 11M, and say before the run whether 85M / 125M still holds; PR 14 as a document (`docs/consults/atrio-20261222-3.md`); PR 11; then PR 13 once its
author clears the conflict, also tried on a real window. The "Generated by" footer comes off each description before its merge (9, 10, 12 done). A review by Duet never stands for ours.
**The three private guard gaps: no detail of them in the board, a commit, a PR or a pushed branch before the fix merges.**

**A signing or lab run, how** (`/cto/12`: no lab run may spend on the benchmark's key; never read or change the lab user's own settings):
- Config `<scratchpad>/sign_config_run3.json` (tuned; not the tracked one). Build a new folder, read the launch by `sign_fixture.py command`, start it capped in the background with
  DISABLE_AUTOUPDATER=1, medium effort and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5` in its environment; read the key source (`none`) from the first event at once.
- In the lab also: `env -i`, the config folder variable `~/atrio-lab/signin`, the program's folder on PATH; the clone `~/atrio-lab/atrio` pulled first. Launch lines: tasks `bzs1zzqh4` (lab), `bkp9dbp3l` (Windows).
- Then `sign_marks.py run`; one fresh reviewer; `sign_marks.py record`. Tokens: only input, output, cacheRead and cacheCreation of the stream's last `modelUsage`; add them by hand to every spend figure.

**For the backlog, not yet given to the CTO:** the guard-test paragraph's three nices (record at 1995a319); the worker's and reviewer's definitions ask for one "not checked" line where v2.8's §5 asks for a line each (governing, an `/atrio` window); a project's own check with a hung child is not ended at the merge tool's limit on Windows (MergeLimit's record); the two-seats refusal's way back may not work in the same window (SeatGuard's lane line); PR 12's two Shoulds and three nices (record at 99cb172d); finding 18's smaller gauge faults, first the gate skipped without a word when the state lock is busy (`docs/proposals/v2-7-2-trimmed.md`; no entry in the backlog today); Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged

- None.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`, `/cto/21`, `/cto/22`, `/cto/23`, `/cto/24`, `/cto/25`, `/cto/26`; `atrio-20261222-6/cto/1` to `/cto/29`; `atrio-20261222-12/cto/1` to `/cto/6`; `atrio-20261222-6/architect/1`; `atrio-20261222-12/architect/1`, `/architect/2`; `atrio-20261222-6/architect/3`, `/architect/4`, `/architect/5`, `/architect/6`, `/architect/8`, `/architect/9`; `atrio-20261222-12/architect/3`; `atrio-20261219-1/architect/5`; the night plan.

## Messages drafted, not sent
- None.

## Files outside the repo
- **`merged.tar` in the main checkout's root,** untracked, 8.4 MB, left by the cut's reviewer by mistake: the guard refuses me its removal (it holds copies of governing files). Never stage it; the CTO or the CEO removes it (the CTO is told).
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/sign_config_run3.json`** the tuned config; **`<scratchpad>/signing-prep.md`** the signing checklist.
- **`<scratch>/atrio-signing-run2-20261219`** and the older signing fixtures; **`<scratch>/cigate1-live/`** the gate-1 live fixture (`run.sh`, `check.sh`).

## Honest misses
- 2026-12-21: I recorded three verdicts before looking for a compaction in the reviewer's transcript (STANDARD §5); checked after, none.
- 2026-12-21: two agents' long test runs beside a merge; the merge timed out after an hour (their load was not the main cause: see CIGate1's lane line).
- 2026-12-21, 12-20, 12-19: a push check and the push in one command, or another role's commit carried by my push. Two calls, always.
- 2026-12-20: lane lines stamped by hand, a day late. Stamp from `date -u`.
- 2026-12-19: a merge refused on a record's form, and one on a test that pins a replaced sentence. Run the tests that read the changed
  paths; after any record fix, a new merging line.

## Lessons
- **"Wildcard staging" refusals** come from a hook in the CEO's user settings, not from our guard: it reads the whole call as one line. Put `git add <file>` and `git commit` in calls of their own.
- **[skip ci]** ends the subject of the last commit of a push that holds board files only (`/cto/18`); never on code, docs, merges, issue branches or the cut.
- **A gauge lane's tests include `tools/signing`:** its tests read the gauge's source. Say so in each brief. A background task's exit code is its last command's.
- **Before a push,** `git fetch`, then `git log origin/main..main` in its own call. Another role's commit there is usually a race: look again
  after a few seconds; never push it on purpose.
  **The CTO's board commits are the exception:** if one lies under mine, push it with mine, no asking (the CTO's word, 2026-12-22).
- **The shared main checkout:** if behind, `git merge --ff-only`. Leave others' uncommitted files alone. A new file needs `git add` first.
- **A worker cannot force-push:** after a rebase I push with `--force-with-lease=<branch>:<old head>`.
- **One long test run at a time:** while a merge runs, no agent runs the guard's, `test_atrio_check.py`'s or `test_merge.py`'s tests; say it in each brief.
- **Before recording a verdict,** count `compact_boundary` in the reviewer's `subagents/agent-*<id>.jsonl`.
- **Fix rounds go to fresh narrow agents.** The review's and the Architect's findings go into one list.
- **Check each lane's paths against `ceo_gated`** at its opening and before its merge; a go record is `kind: go`, `paths` a list.
- **Gate 1:** a sent message and a spawn are records too: the state file is written and pushed LAST.
- **No PowerShell tool, connectors or shipped skills on this checkout:** Bash only. gh by its full path under Program Files.
- **A text that quotes a launch line** goes through the Write or Edit tool: the guard refuses a shell command that holds the program's name.
- **Board edits by script file, not inline:** quotes and backticks broke an inline one.

## Local procedures
- **A lab run's launch:** the program in its plain capped form on the visible command line, `env -i` with each variable named, the prompt piped in and the stream
  piped out through `tee` in the lab (the shell cannot open the lab's file share); lab scripts go in by `bash -s < file`. The line is in the transcript, task `bab24chz0`.
- **Merge road:** the verdict and a "Merging on its verdict <record>" line on `origin/main` first; holds from the Architect; the merge tool in the
  background; a move of `main` on the board only is safe during it, a docs move is not; "released" after it.
- **Spend** at every merge: `tools/atrio_spend.py agents` by round, and `tools/atrio_spend.py spend --since 2026-12-19T16:40:00Z`; the forecast.
- **Live runs:** mine, capped, one plain start per command, in a scratch fixture, announced; reported in tokens.
- **Reviewers:** fresh, given requirements, never my conclusion; near 150k context; after two failed rounds, STANDARD §6.

## Checklist
- [x] v2.7 and v2.7.1 tagged; the CTO's 12-21 scope accepted.
- [x] v2.7.2: tagged at 5d3e75f, final spend told.
- [x] v2.8: tagged at cbc69bdf, public check green.
