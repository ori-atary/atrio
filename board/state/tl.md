# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 06:08 UTC (the cut of v2.7.2 is merging). Seat generation 3.
v2.7.1 is tagged. Open briefs: **`atrio-20261219-1`** (v2.7.2; 580M central, **630M ceiling** since `/cto/25`, only for PR 12's merge, the cut's last commits, one delta review and the tag; anything more is asked first, every window counted; about 596M at 05:15 UTC: the spend tool's 546.1M plus 50.3M of lab and signing runs counted by hand) and
**`atrio-20261222-6`** (2.8; 85M / 125M).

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
**One shell task is running, no sub-agent.** Gauge272, PR 15 and PR 12 are merged.
- **PR 15 (ed815f8) and PR 12 (ec019d2) are merged.** The Architect's docs for v2.7.2 are in (d5cdb1d) and it plans no push before the cut's merge; still ask for the hold when that merge starts.
- **THE CUT'S MERGE RUN,** task `b2oemow8p`, since 2026-12-22 06:07 UTC (a first start, `bszhhbhtf`, ended at once: its fetch met another fetch; nothing changed), about 40 min: `tools/merge.py issue/atrio-20261219-1-cut272 001c1cf46daf63afc42d69bfab4427236c8f31b7 --brief atrio-20261219-1` (PASS, record and merging line on main; the merge go: `board/decisions/2026-12-22-go-v2-7-2-cut-merge.md`, last gated commit 3c47bca). The Architect holds docs until "released".
  After it, to the CTO: the merge commit, and that the run is over (the bench TL waits for that gap); then the public check THERE, green on Linux, Windows and macOS. **No push of docs or code to `main` between that merge and the tag.** Then the CEO's go on the note with that commit, the tag (today: the docs say "since 2026-12-22"), "released" to the Architect, the final spend with 2.8's share apart. No detail of the three guard forms anywhere public.
  The two docs phrases say "since 2026-12-22": check the date at the tag; merge and tag on one day. The Architect's `docs/facts.md` lines (29, 111, 115, 118, 158) land with the cut or before the tag.
- **The release note** is `skills/atrio/RELEASE.md` on the cut's branch; the draft in the brief's folder is superseded. The support matrix is done (`docs/facts.md`). Stale docs rows at the tag, for the Architect when the hold ends: `docs/facts.md` "Version", "Install", "Platforms"; `docs/adopting.md` line 18 and its release rows.
- **THE CEO CHOSE A** (`board/decisions/2026-12-22-v2-7-2-signed-on-linux-only.md`): v2.7.2 ships signed on Linux only, then 2.8. The mend of gate 1 (item 158) goes into the next signed release; no run and no mend before that.
  **The CEO's yes to both platform texts:** `board/decisions/2026-12-22-go-v2-7-2-platform-words.md`. They go into the cut word for word, `README.md` and `docs/vision.md` in ONE LAST commit of their own; that head goes to the CTO, who compares and writes the merge go. His go on the note comes last, with the commit to tag.
- **LINUX IS SIGNED** at 7f109de: `board/reviews/signing-v2.7.2-linux-20261222.md`. It holds while nothing of the signed mechanism changes (the gauge, its hooks, their setup text,
  STANDARD §8): **until the tag nothing touches them**.
- **Evidence** (keep; it holds the account's address, never publish it): `<scratch>/atrio-linux-run2-evidence`, `<scratch>/atrio-signing-v272-win-20261222` (session 97c9a1b4),
  `<scratch>/atrio-signing-v272-win2-20261222` (session dc1a3b13); in the lab `~/atrio-trial/run1`, `run2`, `bootopen`, `bootopen2`, `bootopen3`. The lab's folders and sign-in stay until
  the bench TL's isolation check is planned (`/cto/19` (e)).
- **Whatever is chosen, the release note says:** the Linux run was named a trial beforehand and the first Linux run failed (`/cto/19` (a)); the failed Windows runs, their causes and the
  added sentence (`/cto/20` (d)); gate 5's clause in §8 as a known small untruth (`/cto/19` (d)). Then the cut and its draft note, to the CTO.
- **Public checks:** 70 waiting runs of replaced commits are cancelled on the CEO's yes (list in the lane file); 12 are left at 05:27 UTC. The yes covered that one clearing. The tag needs a green run on Linux, Windows and macOS at its own commit (the README's last sentence rests on it). Tell the CTO the count (70) with the next message.

**Next, in this order:**
1. **Lane Words28 (2.8 A): THE CEO'S GO IS IN** at eff3746886d0d6c21c5bee9dadb0340075213ffb (`board/decisions/2026-12-22-go-v2-8-wording.md`; PASS, record on main). It merges after v2.7.2's tag, not before.
   A changed gated word sends it back to the CEO.
2. **Lane Templates28 (2.8 B): READY** at 93dcbea02a3045706a0c1ef6cbc121919d9b5ba7 (record on main); merges after A, both after v2.7.2's tag.
3. **The merges:** CIGate1 (c53c4c9), Monitor149 (9822878), Spend127 (d8fa334) and Checker79 (7fe176b) and Gauge272 (7f109de) are in.
4. **Monitor149 is in, so:** a capped live test that a Monitor call reaches the hook; size lane C of 2.8 (GuardQuote, unlisted tools,
   `ROLE_MATCHER` with Monitor) from Monitor149's measured spend, in the lane file, then open it. Until it is merged, no agent uses the
   Monitor tool to change files or push.
5. **2.8 D:** the role skills' text for the CEO's `/atrio` window (3M / 5M; the lane file's notes list its parts).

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

**v2.7.2 after Gauge272** (`docs/proposals/v2-7-2-trimmed.md`, with 2.1.354): the signing on Linux and Windows 11 on one mechanism commit,
the facts page, the README platforms line (go in advance: `2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md` item 2), the cut and its
note. The note says GuardQuote moved to 2.8 and its forms stay open (settle the outside review's three more forms with the CTO first).

**For the backlog, not yet given to the CTO:** PR 12's two Shoulds and three nices (record at 99cb172d); finding 18's smaller gauge faults, first the gate skipped without a word when the state lock is busy (`docs/proposals/v2-7-2-trimmed.md`; no entry in the backlog today); Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 2026-12-22 06:06 UTC to the CTO, `atrio-20261219-1/tl/21` (acks `/cto/26`): answered; its commits are pushed.
- 2026-12-22 06:01 UTC to the Architect, `atrio-20261219-1/tl/20`: correct `docs/gauge-failures.md` 262-264 (gate 4), push, then hold docs until "released" after the tag. Done at 1cba18c; it HOLDS docs until my "released".
- 2026-12-22 06:00 UTC to the CTO, `atrio-20261219-1/tl/19` (acks `/cto/25` and `atrio-20261222-6/cto/7`; the 70 cancelled runs): the note's two sentences. Answered by `/cto/26`: yes to all.
- 2026-12-22 05:52 UTC to the Architect, `atrio-20261219-1/tl/18`: done: v2.7.2's docs are on `main` at d5cdb1d, no further docs push before the cut's merge. **Its docs line for the cut is GIVEN** (05:56 UTC, for `main` at d5cdb1d with the cut at 3c47bca: docs and manual true; the CTO has it). Its state file stays uncommitted on disk until the merge is in: leave it.
- 2026-12-22 05:15 UTC to the CTO, `atrio-20261219-1/tl/17` (acks `/cto/23`, `/cto/24`): the spend; answered by `/cto/25`: 630M. At the tag, give the final figure with 2.8's share estimated apart; from the tag on 2.8 counts against its own 85M / 125M.
- 2026-12-22 05:03 UTC to the CTO, `atrio-20261219-1/tl/16`: the public check's queue; may I cancel the out-of-date runs. Answered by `/cto/24`: wait for the CEO's yes.
- 2026-12-22 04:41 UTC to the CTO, `atrio-20261219-1/tl/15` (acks `/cto/21`, `/cto/22`): answered by `/cto/23`, whose ack goes with the cut's reviewed head.
- 2026-12-22 04:34 UTC to the Architect, `atrio-20261219-1/tl/14`: hold docs; acked, it holds.
- 2026-12-22 04:27 UTC to the CTO, `atrio-20261219-1/tl/13` and its addition (option B changes a sentence of §8), with the ack of `/cto/20`: the stop; answered by `/cto/21`: the CEO chose A.
- 2026-12-22 04:37 UTC to the CTO and the Architect: booted again in place, `booted` passed (no reply needed). All older messages are answered.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`, `/cto/21`, `/cto/22`, `/cto/23`, `/cto/24`, `/cto/25`, `/cto/26`; `atrio-20261222-6/cto/1` to `/cto/7`; `atrio-20261222-6/architect/1`; `atrio-20261219-1/architect/5`; the night plan.

## Messages drafted, not sent
- None.

## Files outside the repo
- **`merged.tar` in the main checkout's root,** untracked, 8.4 MB, left by the cut's reviewer by mistake: the guard refuses me its removal (it holds copies of governing files). Never stage it; the CTO or the CEO removes it.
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
- [ ] v2.7.2: merged CIGate1, Monitor149, PRs 9 and 10, Gauge272; Linux signed; Windows stopped; left: the CEO's choice, the support matrix, PR 12, the cut.
- [ ] 2.8: A to the CEO; B's delta; C; D; merges after v2.7.2's tag; the pilot's figures.
