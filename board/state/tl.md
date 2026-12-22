# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 09:26 UTC (`/cto/19` acked; the review and the live run's verdict are open). Seat generation 3.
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
**Three agents are running.** (1) Reviewer `ac498136c97f2ff20`: the ONE review of v2.8's joined branch at 6d2708c (`issue/atrio-20261222-6-joined28`, pushed, on today's `main`, with the cut); it waits for my commit that fills `LIVE-RUN-RESULT` in `skills/atrio/RELEASE.md`: send it the new head by SendMessage. (2) Reviewer `ac2bfa5f0f9551f42`: judges the named seat's live run (`<scratch>/atrio-named-run1`, session 72401dc1, about 12.2M tokens) against the pass conditions; I record its verdict on the board, the CTO and the Architect get it. (3) Worker `a825b527bacb7adaa`: **GuardQuote28**'s fix round (Opus), runs in its worktree, local, NEVER pushed; write it "quiet" before a merge run. The go record (for the final head) and the CEO's yes on the version lines (099379b, comes out alone on a no) are with the CTO (`/tl/12`); the docs line is asked of the Architect (`/tl/13`). `check.yml`'s condition is MET: run 51021231584 started, 51017703965 was cancelled by it. Lane **MergeLimit**, pushed at a8e0632deea1c9e173f5dd9cd9052ab07884da04, READY (PASS-WITH-MINORS; before its run add the line "Merging on its verdict" to the lane file), `issue/atrio-20261222-6-mergelimit`: NO merge before the CEO's yes, which the CTO sends; then its merge run BESIDE the reviews.
**The note's last commit (`/cto/18`), `skills/atrio/RELEASE.md` only:** the live run's result in place of `LIVE-RUN-RESULT`; under "Several Team leads" the weak spot (a later `/compaction-roleopt` or `/atrio` audit can undo the settings, the named command would then take the first TL's seat: run section 7 again); only if MergeLimit merged first, that the merge tool waits 90 minutes. The CTO checked 6d2708c's gated texts; its go record will name 099379b. The live verdict goes to the CTO the moment it stands. The CEO has answered neither question yet.
**The one fix round of the joined branch** (a fresh Sonnet worker, once the review is in): the review's findings; the Architect's list, word for word in the lane file under "Lane Joined28: the one fix round"; the note's last commit. Its items 6 to 8 change `docs/manual.md`: ONE commit of their own, merged only on the CEO's go, asked through the CTO (`/tl/14`). The CTO asks him for ALL of v2.8's changes to `docs/manual.md` in one question (`/cto/19`): no merge of the joined branch before that go; the go record names the manual too. Then the new head to the Architect (docs line), the CTO and the reviewer.
**v2.7.2 IS TAGGED at 5d3e75f** (10:48 local, `atrio-20261222-6/cto/15`; the public check green on all three systems); "released" to the Architect as `atrio-20261222-12/tl/3`; both of its docs items are done. Its final spend is told (`atrio-20261219-1/tl/23`): about 640M of 752M, an estimate.
**THE CEO'S THREE GOES ARE IN:** `board/decisions/2026-12-22-go-v2-8-several-team-leads-wording.md` (c5dc429), `2026-12-22-go-v2-8-public-check-triggers.md` (e8e3e25), beside `2026-12-22-go-v2-8-wording.md` (eff3746). His conditions: the named Team Lead's whole live cycle before the tag, or both of its texts stay out;
`check.yml` seen working on GitHub before its merge. **When the joined head stands: its hash to the CTO at once** (it writes the one go record), then the review and the live cycle side by side, and look that the push's run started; a gated line that had to change goes to the CTO first.
**Before the merge run:** the 60-minute proposal to the CTO, and the CTO's hold on the other teams.

**v2.8's lanes** (each branch and worktree is `atrio-<brief>-<lane in lower case>`; local, unpushed unless said):
- **Words28** eff3746886d0d6c21c5bee9dadb0340075213ffb: PASS, the CEO's go is `board/decisions/2026-12-22-go-v2-8-wording.md`. **Templates28** 93dcbea02a3045706a0c1ef6cbc121919d9b5ba7: PASS.
- **SeatWords** c5dc4293ac523608683643fcf8ea69215d9a446e (from eff3746): reviewed, all findings in, eight text tests green. The CEO's go is in.
- **PublicCheck154** 54a574e7c4d8cfd8b99026b77b836c710d0ab57c (from 32eee6b): reviewed, small findings in. The CEO's go is in. **Condition of the merge:** after the first push a run is seen to start, and a second push ends the first.
- **SeatForms** 3dd6a4f30a64dc9da80cd474aaa4dd8cb657c764 (from 93dcbea): twelve test files green. Ask the joined review to undo each new rule once (`tl-<name>`, the leading `/`, whole-repository entries, `[none]`, clashes first).
- **SeatGuard** d84fca0e042d013a6f99d4ab367418744dd41332 (from main fb8cc4f; item 161): six test files green.
- **GuardQuote28 IS OUT OF v2.8** (`atrio-20261222-6/cto/14`): 404daa2492e8d579013c57cf375ce57c637c9284, local, NEVER pushed before its merge. Both first reviews fail it: 5 must-fixes, 10 should-fixes, kept ONLY in `<scratch>/atrio-guardquote28-private/`
  (`passes.md`, `refusals.md`). One fix round by a fresh worker (Opus is allowed after a failed round) starts once the joined branch is IN REVIEW, then a fresh review; the second reviewer had a compaction, so its findings are input and no verdict.
  On the head that will merge, mine: `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`, the replay in `<scratch>/gq` (delete that folder at the end).

**Next, in this order:**
1. **The joined branch** (built, above): I compared its gated files with their approved heads myself, all equal but for `main`'s own approved lines. Left: the CTO's one go record; the cut on top; a second push seen to end the first run (`check.yml`'s condition); the one review and the merge run. How it was built and what the review reads:
   (`main` says v2.7, eff3746 says v2.8). Show each gated file equal to its approved head by an empty diff; the CTO then writes one new go record. Every "2.8.1" in a text that ships becomes "2.8". Push; one Opus 5.6 review, which also reads the late deltas of SeatWords (c66face..c5dc429), PublicCheck154
   (3eeca7d..54a574e), SeatForms (c390255..) and all of SeatGuard; one merge run.
2. **Beside that review: the named Team Lead's live cycle,** the condition of the tag. The how: `<scratchpad>/named-cycle-plan.md`, copy in `<scratch>/atrio-named-cycle-plan.md`; the pass conditions: 2.8.1's lane file. On WINDOWS in a scratch project, 12M; a second run only if the first fails for a reason that is not the
   seat's own, 24M in all (`atrio-20261222-12/cto/4`). An unclear record is a fail; if it fails, SeatWords is left out and comes back to the CTO.
3. **The 60-minute limit** (`atrio-20261222-6/cto/17`, acked; 2M, 4M at most; v2.8 never waits for it): a quiet machine, and lane MergeLimit merged FIRST (the tool that runs is `main`'s). The scanner's settings are the CEO's alone: nothing is proposed there. Parallel tests: next release, with MergeFast's page.
4. **v2.8's cut goes INTO THE JOINED BRANCH, before its review** (the Architect, `atrio-20261222-6/architect/3`: one merge run): a fresh worker, once the joined head stands: version lines of `README.md` (16, 33) and `docs/vision.md` (18, 581), gated, ONE commit of their own, exact words in `atrio-20261222-6/cto/16` (acked; the CEO is asked; on a no the commit comes out); `RELEASE.md`; the plugin manifests; what `test_docs_release_true.py` ties to it; the Architect's docs commit 027d85b9d8d6b5b670b9e1af7b3d9e13f69e2e77 (eight pages; local branch `issue/atrio-20261222-6-docs28`) by cherry-pick; in `docs/adopting.md` the newest tag, the installer, Releases and plugins rows and the test count are the cut's. If the live cycle fails, the Architect gives the words without the named seat. **The Architect reads the head once the cut is in** and gives the docs line. The note (the note says that the guard work moved again, nothing more; that several Team Leads are new, with one live cycle seen and no gain measured), then its tag, after the CEO's go.
5. **After v2.8's tag:** the output trial, the `/atrio` window (D and 2.8.1's part; its text is ready by the tag; it never moves `main` between a merge and its tag), the pilot's figures, Matcher28 with D.
6. **Reviews whenever a place is free:** PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start), PR 14 (fbc33afb942f836c44b8efe9a6134a218e59de3f, a document), PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); then MergeFast's page (2.8.1's brief). PR 16's capped run now needs a NEW sign-in by the CEO.
7. **A capped live test that a Monitor call reaches the hook** (Monitor149 is in). Until the guard lane is merged, no agent uses the Monitor tool to change files or push.

STANDARD §8 and the gauge stay untouched in 2.8. **LINUX IS SIGNED** at 7f109de (`board/reviews/signing-v2.7.2-linux-20261222.md`); v2.7.2 ships signed on Linux only (`board/decisions/2026-12-22-v2-7-2-signed-on-linux-only.md`); the mend of gate 1 (item 158) goes into the next signed release.
**The lab is clean** (08:15 UTC, `/cto/11`, `/cto/12` done, told to both): the trial folders and the lab's own sign-in are gone. **Evidence** (keep; it holds the account's address, never publish it): `<scratch>/atrio-linux-evidence-20261222` (all lab runs and transcripts, 1,188 files checked by hash),
`<scratch>/atrio-linux-run2-evidence`, `<scratch>/atrio-signing-v272-win-20261222` (session 97c9a1b4), `<scratch>/atrio-signing-v272-win2-20261222` (session dc1a3b13).

**Outside PRs, after v2.7.2's tag** (`atrio-20261222-6/cto/7`): PR 16 (item 145): review, then its one capped run on 2.8's candidate before 2.8's tag, stop 17M, central 11M, and say before the run whether 85M / 125M still holds; PR 14 as a document (`docs/consults/atrio-20261222-3.md`); PR 11; then PR 13 once its
author clears the conflict, also tried on a real window. The "Generated by" footer comes off each description before its merge (9, 10, 12 done). A review by Duet never stands for ours.
**The three private guard gaps: no detail of them in the board, a commit, a PR or a pushed branch before the fix merges.**

**A signing or lab run, how** (`/cto/12`: no lab run may spend on the benchmark's key; never read or change the lab user's own settings):
- Config `<scratchpad>/sign_config_run3.json` (tuned; not the tracked one). Build a new folder, read the launch by `sign_fixture.py command`, start it capped in the background with
  DISABLE_AUTOUPDATER=1, medium effort and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5` in its environment; read the key source (`none`) from the first event at once.
- In the lab also: `env -i`, the config folder variable `~/atrio-lab/signin`, the program's folder on PATH; the clone `~/atrio-lab/atrio` pulled first. Launch lines: tasks `bzs1zzqh4` (lab), `bkp9dbp3l` (Windows).
- Then `sign_marks.py run`; one fresh reviewer; `sign_marks.py record`. Tokens: only input, output, cacheRead and cacheCreation of the stream's last `modelUsage`; add them by hand to every spend figure.

**For the backlog, not yet given to the CTO:** a project's own check with a hung child is not ended at the merge tool's limit on Windows (MergeLimit's record); the two-seats refusal's way back may not work in the same window (SeatGuard's lane line); PR 12's two Shoulds and three nices (record at 99cb172d); finding 18's smaller gauge faults, first the gate skipped without a word when the state lock is busy (`docs/proposals/v2-7-2-trimmed.md`; no entry in the backlog today); Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged

- **Promised to the Architect:** the live cycle's record when it is in (it then corrects `docs/gauge-failures.md`), and a line BEFORE v2.8's merge run starts (it pushes no docs from then on). Its two docs pages are on `main` (941de8b, e690203).

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`, `/cto/21`, `/cto/22`, `/cto/23`, `/cto/24`, `/cto/25`, `/cto/26`; `atrio-20261222-6/cto/1` to `/cto/19`; `atrio-20261222-12/cto/1` to `/cto/5`; `atrio-20261222-6/architect/1`; `atrio-20261222-12/architect/1`, `/architect/2`; `atrio-20261222-6/architect/3`, `/architect/4`; `atrio-20261222-12/architect/3`; `atrio-20261219-1/architect/5`; the night plan.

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
- [ ] 2.8: six lanes built and reviewed; left: the CEO's three goes, the joined branch and its review, the live cycle, the time limit, the merge, the cut, the tag.
