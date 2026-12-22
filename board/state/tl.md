# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 08:01 UTC (re-boot in place; ONE release, v2.8, no v2.8.1; item 154 has its PASS; SeatWords is built, with one gap to close). Seat generation 3.
v2.7.1 is tagged. Open briefs: **`atrio-20261219-1`** (v2.7.2; 580M central, **630M ceiling** since `/cto/25`, only for PR 12's merge, the cut's last commits, one delta review and the tag; anything more is asked first, every window counted; about 596M at 05:15 UTC: the spend tool's 546.1M plus 50.3M of lab and signing runs counted by hand) and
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
**HOLD `hold/quiet-0901` (the CTO, acked) GOES ON with the third merge run,** until about 07:42 UTC, 08:09 at the latest: no test run, build, install or probe by me or my agents, and no fetch at the run's end. It ends with my message to the CTO, the bench TL ("ATRIO bench TL agent") and the vscode TL waits for it too. If this run also times out, I bring the CTO the choice instead of a fourth try.
**WHEN IT ENDS:** (1) the message; (2) "the hold is over" to `acb0add70d1c9e73f` (it may start powershell.exe once or twice to print how harmless words are read), `a2ba75d4f588d5806` and `ac03c33bac2796049`; (3) SeatWords' eight text tests by me; (4) the two lab jobs.
**One worker and one shell task are running, two reviewers and one worker wait for the hold's end** (Sonnet 5.6; local commits only, NO push before v2.7.2's tag; each branch and worktree has the lane's name):
- **GuardQuote28** built at 404daa2492e8d579013c57cf375ce57c637c9284 (local; NEVER pushed before its merge; decided at 09:30 UTC). Two Opus reviewers have read it all and have NO verdict yet, only probes left: `acb0add70d1c9e73f` hunts passes (details only in `<scratchpad>/guardquote28-passes.md`), `a2ba75d4f588d5806` hunts wrong refusals and runs the replay. Both expect to confirm at least one must-fix, so plan one fix round. **Mine after the hold, one at a time, on the head that will merge:** `test_merge.py -k guard`, `test_atrio_check.py -k "guard or probe"`; delete `D:/tmp/gq` at the end.
- **PublicCheck154**: PASS-WITH-MINORS at 3eeca7d; S1, N1, N2 folded, head 54a574e7c4d8cfd8b99026b77b836c710d0ab57c (local; read by the joined review). Next the diff of `check.yml` to the CTO for the CEO's go. **Condition of its merge:** after its first push, a run is seen to start and a second push ends the first.
- **SeatWords**: the text is complete at c5dc4293ac523608683643fcf8ea69215d9a446e (local). After the hold its eight text tests (mine; adopt, charter, startload, templates, manual_numbers, roleopt_lines, docs_release_true, release_payload_words), and SeatWords and `check.yml` go to the CTO as ONE page. **After "released", to the Architect:** `docs/seat-files.md` still says that named seats are switched off; mend it before v2.8's tag.
- **SeatGuard** (item 161, `atrio-20261222-12/cto/5`, acked): the guard's seat refusals name a named seat's command; `atrio-20261222-12-seatguard`, from main fb8cc4f; a Sonnet worker writes it now (`ac267a63daa0d1025`), tests after the hold. It joins BEFORE GuardQuote28 and ships without it if need be; the live cycle's head has it.
- **SeatForms**: the fix round is written at 3dd6a4f30a64dc9da80cd474aaa4dd8cb657c764 (local), nothing of it run. After the hold a resumed `ac03c33bac2796049` runs its twelve test files, the comparison on the real board and each rule undone; the joined review reads the delta.
- **The named seat's live cycle:** the how is in `<scratchpad>/named-cycle-plan.md` (two turns, on WINDOWS in a scratch project, a second session holds plain `tl`), its pass conditions in 2.8.1's lane file. It starts when the joined head exists. A second run only if the first fails for a reason that is not the seat's own, 24M in all (`/cto/4`).
- **PR 15 (ed815f8) and PR 12 (ec019d2) are merged.** The Architect's docs for v2.7.2 are in (1cba18c) and its docs line for the cut is given. It HOLDS docs until my "released", after the tag.
- **THE CUT'S MERGE RUN,** task `b0ghtorj3`, since 2026-12-22 07:08 UTC (`b2oemow8p` was refused at 07:08 for time only, 3,600 s, no failed test, nothing changed; my agents' tests and another window's long file search ran beside it), about 32 min on a quiet machine: `tools/merge.py issue/atrio-20261219-1-cut272 001c1cf46daf63afc42d69bfab4427236c8f31b7 --brief atrio-20261219-1` (PASS, record and merging line on main; the merge go: `board/decisions/2026-12-22-go-v2-7-2-cut-merge.md`, last gated commit 3c47bca). The Architect holds docs until "released".
  **THE MOMENT it ends, before anything else: the merge commit to the CTO** (the bench TL waits for the machine); then the public check THERE, green on Linux, Windows and macOS. **No push of docs or code to `main` between that merge and the tag.** Then the CEO's go on the note with that commit, the tag (today: the docs say "since 2026-12-22"), "released" to the Architect, the final spend with 2.8's share apart. No detail of the three guard forms anywhere public.
  If the run ended while this window was away: read its output first. If it was refused, read why; a fetch that met another fetch is simply run again.
  The two docs phrases say "since 2026-12-22": check the date at the tag; merge and tag on one day.
- **The release note** is `skills/atrio/RELEASE.md` on the cut's branch; the draft in the brief's folder is superseded.
- **THE CEO CHOSE A** (`board/decisions/2026-12-22-v2-7-2-signed-on-linux-only.md`): v2.7.2 ships signed on Linux only, then 2.8. The mend of gate 1 (item 158) goes into the next signed release; no run and no mend before that.
  His yes to both platform texts: `board/decisions/2026-12-22-go-v2-7-2-platform-words.md`; they are in the cut, word for word.
- **LINUX IS SIGNED** at 7f109de: `board/reviews/signing-v2.7.2-linux-20261222.md`. It holds while nothing of the signed mechanism changes (the gauge, its hooks, their setup text,
  STANDARD §8): **until the tag nothing touches them**.
- **Evidence** (keep; it holds the account's address, never publish it): `<scratch>/atrio-linux-run2-evidence`, `<scratch>/atrio-signing-v272-win-20261222` (session 97c9a1b4),
  `<scratch>/atrio-signing-v272-win2-20261222` (session dc1a3b13); in the lab `~/atrio-trial/run1`, `run2`, `bootopen`, `bootopen2`, `bootopen3`. The lab's folders and sign-in stay until
  the bench TL's isolation check is planned (`/cto/19` (e)).
- **Public checks:** 70 waiting runs of replaced commits are cancelled on the CEO's yes (list in the lane file); 12 are left at 05:27 UTC. The yes covered that one clearing. The tag needs a green run on Linux, Windows and macOS at its own commit (the README's last sentence rests on it). The CTO has the count.

**Next, in this order** (CEO's word through `atrio-20261222-6/cto/8`: until the weekly reset at least TWO workers build side by side; v2.7.2 stays first):
1. **v2.8.1 is to be tagged TODAY** (`atrio-20261222-6/cto/9`): one joined branch for 2.8 and 2.8.1, one review, one merge run; merging it waits for the CEO's yes. Told the CTO: joined head about 08:45 UTC at the earliest, 10:15 with a second guard round.
   Joining: from A's head eff3746, then B, SeatWords, 154, SeatForms, SeatGuard, and **GuardQuote28 LAST, so it can be left out** without a new review of the rest; by cherry-pick (the merge tool refuses merge commits). Show A's texts unchanged by an empty diff of each gated file against eff3746, or the exact lines SeatWords added; the CTO then writes one new go record.
   **GuardQuote28 is decided at 09:30 UTC (11:30 local):** not clean by then, one line to the CTO with what is open. **Before the tag, no exception: one live cycle of a named Team Lead** on the joined head, beside its review (`atrio-20261222-12/cto/2`; contract in 2.8.1's lane file; an unclear record is a fail; if it fails the named seat does not ship today). After the tag, with the note saying so: the output trial, the `/atrio` window, the pilot's figures. The window's text (D and 2.8.1's part) is ready by the tag; the window never moves `main` between a merge and its tag.
   **When the merge run is over:** reviewers of PR 16 (df53066f5f8c91589f523300e9b2285e11531d27, no live start), PR 14 (fbc33afb942f836c44b8efe9a6134a218e59de3f, a document) and PR 11 (fc7f99432e5a1bdf829b62a1631743814c668e21); they merge after the tag. Then MergeFast's page (2.8.1's brief).
   Matcher28 waits with D for the release after 2.8.1. All these tokens count against 2.8 and 2.8.1.
   **Two lab jobs right after the merge commit's message** (`/cto/11`, `/cto/12`, in 2.8's brief): (1) one probe, 0.5M, 1M at most, on the lab's own sign-in, never the benchmark's key: can two long-lived print-mode sessions (stream-json input held open, cheapest tier, scratch folder) wake each other by message, and does a skill command sent afterwards run; one line to "ATRIO benchmark TL in atrio-bench" and the CTO, later to the Architect.
   (2) Then, aimed at 09:00 UTC: compare counts and hashes of the evidence kept outside the lab with `run1`, `run2`, `bootopen`, `bootopen2`, `bootopen3`, copy out what is missing, remove ONLY those trial folders and the lab's own sign-in folder; one line to both. PR 16's run then needs a new sign-in.
2. **The cut's merge ends:** as said above. Then the public check at the merge commit, read about every 20 minutes and not in a loop.
3. **After the tag:** lane A (Words28) at eff3746886d0d6c21c5bee9dadb0340075213ffb, the CEO's go is `board/decisions/2026-12-22-go-v2-8-wording.md` (a changed gated word sends it back to him); then B (Templates28) at
   93dcbea02a3045706a0c1ef6cbc121919d9b5ba7; both have their PASS on main. Then the outside PRs, below.
4. **A capped live test that a Monitor call reaches the hook** (Monitor149 is in). Until lane C is merged, no agent uses the Monitor tool to change files or push.
5. **2.8 D:** the role skills' text for the CEO's `/atrio` window (3M / 5M; the lane file's notes list its parts), merged together with Matcher28.
6. **2.8.1, brief `atrio-20261222-12`: the grant is in.** First write `board/briefs/atrio-20261222-12/lanes.md` (sizes, contracts). With the first group: **SeatWords** (on A's head eff3746; CEO-gated; it must NOT touch `skills/compaction-roleopt/SKILL.md` or STANDARD §8, its words go into `skills/atrio/SKILL.md`: `docs/consults/atrio-20261222-9.md`, "Forward lines") and **MergeFast** (a design page only: no change to `tools/merge.py` or its config). **SeatForms** (on B's head 93dcbea) after Matcher28: both change `tools/atrio_check.py`. Local commits only until v2.7.2's tag; no merge before 2.8's tag; no new signing.

2.8's lanes merge only after v2.7.2's tag (`/cto/2` of its brief). STANDARD §8 and the gauge stay untouched in 2.8.

**Outside PRs, all after v2.7.2's tag** (`atrio-20261222-6/cto/7`, in 2.8's brief): PR 16 (item 145, df53066) is ready: review, then its one capped run on 2.8's candidate before 2.8's tag, stop 17M, central 11M, and say before
the run whether 85M / 125M still holds; PR 14 as a document (`docs/consults/atrio-20261222-3.md`); PR 11 (`issue/duet-87-merge-deletes-branch`); then PR 13 once its author clears the conflict, also tried on a real window. The lab's
sign-in stays until PR 16's run and the bench TL's isolation check are recorded. The "Generated by" footer comes off each description before its merge (9, 10, 12 done). A review by Duet never stands for ours.
**Lane C of 2.8 also takes three further guard gaps,** in the installation folder's private area (the path is in `/cto/7` (e)): reproduce each, then fix it with a test. **No detail of them in the board, a commit, a PR or a pushed branch before the fix merges.**

**A signing or lab run, how** (`/cto/12`: no lab run may spend on the benchmark's key; never read or change the lab user's own settings):
- Config `<scratchpad>/sign_config_run3.json` (tuned; not the tracked one). Build a new folder, read the launch by `sign_fixture.py command`, start it capped in the background with
  DISABLE_AUTOUPDATER=1, medium effort and `ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5` in its environment; read the key source (`none`) from the first event at once.
- In the lab also: `env -i`, the config folder variable `~/atrio-lab/signin`, the program's folder on PATH; the clone `~/atrio-lab/atrio` pulled first. Launch lines: tasks `bzs1zzqh4` (lab), `bkp9dbp3l` (Windows).
- Then `sign_marks.py run`; one fresh reviewer; `sign_marks.py record`. Tokens: only input, output, cacheRead and cacheCreation of the stream's last `modelUsage`; add them by hand to every spend figure.

**For the backlog, not yet given to the CTO:** PR 12's two Shoulds and three nices (record at 99cb172d); finding 18's smaller gauge faults, first the gate skipped without a word when the state lock is busy (`docs/proposals/v2-7-2-trimmed.md`; no entry in the backlog today); Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 2026-12-22 06:50 UTC to the CTO and the Architect: the re-boot's check-in, with `ack atrio-20261222-6/cto/13`, `ack atrio-20261222-12/cto/3`, `/cto/4` (no reply needed).
- The Architect holds docs (`atrio-20261219-1/tl/20`). All older messages are answered.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`, `/cto/21`, `/cto/22`, `/cto/23`, `/cto/24`, `/cto/25`, `/cto/26`; `atrio-20261222-6/cto/1` to `/cto/13`; `atrio-20261222-12/cto/1` to `/cto/5`; `atrio-20261222-6/architect/1`; `atrio-20261222-12/architect/1`; `atrio-20261219-1/architect/5`; the night plan.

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
- [ ] v2.7.2: all lanes merged but the cut, which is merging; left: the green public check at the merge commit, the CEO's go on the note, the tag, the final spend.
- [ ] 2.8: A has the CEO's go, B its PASS; C, item 154, Matcher28 and three PR reviews open after the re-boot; D; merges after v2.7.2's tag; the pilot's figures.
