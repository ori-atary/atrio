# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 10:32 UTC (v2.8's merge run is running since 12:29 local; `/cto/26` acked). Seat generation 3.
v2.7.2 is tagged. Open briefs: 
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
**THE MERGE RUN OF v2.8: RUNNING since 12:29 local, task `b72jvmaxz`** (`/cto/25`), from the main checkout: `tools/merge.py issue/atrio-20261222-6-joined28 1995a3194783cd942f535a96d65098f2614d9ea1`, in the background; output in `<scratch>/atrio-merge-v28.txt`. The go is `board/decisions/2026-12-22-go-v2-8-joined-branch.md`; `hold/v28-run` is on for everyone. After it: "over", the commit and the public check's link to the CTO. **Refused for time (`/cto/26`):** tell the CTO; it pushes MergeLimit's go record; MergeLimit merges first (its "Merging on its verdict" line, then the run), then v2.8 moves onto the new `main` and runs again, with no further word. **Merged:** MergeLimit waits for a time the CTO names. After a compaction, look at the output and `origin/main` before anything else.
**v2.8:** Branch `issue/atrio-20261222-6-joined28`, head 1995a3194783cd942f535a96d65098f2614d9ea1, pushed, on `main` but for board commits; it holds the six lanes, the cut, the fix round and, as its LAST commit alone, the gated paragraph on the guard's test (`/cto/23`). **On the CEO's no to that paragraph, v2.8 merges at 1cdb712a2cc386e2a4b8163ebe219ab6bfdb095a.**
**No agent is running.** Verdict at 1995a319: PASS-WITH-MINORS, `board/reviews/issue-atrio-20261222-6-joined28-1995a319.md`; its one should-fix (the gated paragraph's retry has no end in rare states) is backlog item 166 (`/cto/24`). It goes in only if the benchmark's practice stalls at the guard's test before v2.8's run starts, on the CEO's word (one commit, one small review; the words are in the record). The benchmark's next practice sets up from this head and shows whether the words cure the fault. Verdict at 1cdb712a: PASS, `board/reviews/issue-atrio-20261222-6-joined28-1cdb712a.md`; the whole branch at deaf5b2b: PASS-WITH-MINORS, `...-deaf5b2b.md`. The Architect's docs line is in (`atrio-20261222-6/architect/6`, and it covers this paragraph); any other change to docs, the manual or the note goes to it as a diff first.
The CEO's conditions are met: `check.yml` was seen on GitHub (run 51021231584 started, and the older 51017703965 was cancelled by it); the named seat's live cycle is ruled PASSED (`atrio-20261222-12/cto/6`; `board/reviews/live-cycle-named-tl-20261222.md`).
**Still needed, through the CTO:** the CEO's yes on the guard-test paragraph; the CEO's yes on the version lines (099379b, README and vision; comes out alone on a no) and on ALL of v2.8's manual changes (the last manual commit, 1cdb712a, comes out alone; earlier ones sit in the lanes' commits, a no there needs a new commit); then the CTO's one go record.
**The run starts on the CTO's word only (`/cto/21`):** the CEO's yes, the go record, the hold, and no measured benchmark run going (the plain arm may run from 11:53 local; the CTO says when it ends). **Then, in this order:** "quiet" to any running worker; ask the CTO for the quiet hold (`/cto/17`); a line "Merging on its verdict <the record at the merging head>" on lane Joined28 in the lane file, pushed; the public check of the merging head looked at; the merge tool in the background. Its limit is 60 minutes, and the same suite took 36 and 56 minutes on this machine.
**After it:** the suite's count and the spend in the lane file; the tag as `docs/releases.md` says, after the CEO's go on the note through the CTO; no docs or code to `main` between merge and tag; "v2.8 is tagged" to the Architect (it pushes no docs until then; the dates and commit in `docs/facts.md` and `docs/adopting.md` are its).

**Lane MergeLimit IS READY** (60 to 90 minutes): `issue/atrio-20261222-6-mergelimit`, a8e0632deea1c9e173f5dd9cd9052ab07884da04, pushed, PASS-WITH-MINORS, its public check green. The CEO said yes at a8e0632d (`/cto/26`); the go record comes from the CTO before its run. It merges AFTER v2.8, or before a second try if v2.8's run is refused for time (`/cto/21`); the note does not name the 90 minutes.

Lane **GuardQuote28**, worktree and branch `issue/atrio-20261222-6-guardquote28`, head 4a62e60706f86cb9857ae6dd28119a2086670600, OUT of v2.8, local, NEVER pushed before its merge. Fix round 1 is done and its four test files pass (1527, 628, 1271 with 1 skipped). Findings and the report ONLY in `<scratch>/atrio-guardquote28-private/` (`passes.md`, `refusals.md`, `fixround1-report.md`; the report also holds one new gap outside the lane: read it, tell the CTO in general words only). My ruling on its S2: it stays refused, a named limit.
Next for it: after v2.8's merge a fresh worker moves it onto `main` (SeatGuard changed four texts in the same file); then two fresh reviews, one for what gets past and one for ordinary work refused. On the head that will merge, mine: `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`, the replay in `<scratch>/gq` (delete that folder at the end).

**Next, after v2.8's tag:**
1. **To prepare by the tag** (`atrio-20261222-12/cto/6`): the steps for section 7's first real run in the CEO's `/atrio` window, and what to watch (no window has done section 7 yet; its sentence for a missing state file is untested; backlog items 164 and 165).
2. The output trial; the `/atrio` window (lane D and 2.8.1's part; its text is ready by the tag; it never moves `main` between a merge and its tag); the pilot's figures; Matcher28 with D. Parallel tests and why the machine's speed varies: with MergeFast's page.
3. **Reviews whenever a place is free:** PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start), PR 14 (fbc33afb942f836c44b8efe9a6134a218e59de3f, a document), PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); then MergeFast's page (2.8.1's brief). PR 16's capped run now needs a NEW sign-in by the CEO.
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

- None. **Promised to the Architect:** a line when v2.8 is tagged.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`, `/cto/21`, `/cto/22`, `/cto/23`, `/cto/24`, `/cto/25`, `/cto/26`; `atrio-20261222-6/cto/1` to `/cto/26`; `atrio-20261222-12/cto/1` to `/cto/6`; `atrio-20261222-6/architect/1`; `atrio-20261222-12/architect/1`, `/architect/2`; `atrio-20261222-6/architect/3`, `/architect/4`, `/architect/5`, `/architect/6`, `/architect/8`; `atrio-20261222-12/architect/3`; `atrio-20261219-1/architect/5`; the night plan.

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
- [ ] v2.8: joined, cut, live cycle and reviews done; left: the CEO's two answers, the go record, the merge run, the tag.
