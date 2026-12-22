# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 04:17 UTC (`atrio-20261219-1/cto/20`: the second Windows signing run is going). Seat generation 3.
v2.7.1 is tagged. Open briefs: **`atrio-20261219-1`** (v2.7.2; 580M central, 620M ceiling since `/cto/20`, every window counted; about 537M at 04:16 UTC, the lab and signing runs included, which the spend tool does not see) and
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
- **Reports to the CTO** (`/cto/16`): only the trial's result, the tag's door, a stop, a gated path, or 620M at risk. All else is a lane line. v2.7.2
  ships without the plugin files and its note says so.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo; no `GIT_*`; never
  `git stash`; never work around the guard; never name the start program in a shell command; stage by name; plain
  `git push origin <branch>` with no `-q` and no redirection; LOCAL.md's machine rules; no co-author or attribution line.
- `/cto/2`, `/cto/3` of the open brief: keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
**One shell task is running** (the second Windows signing run); no sub-agent. Gauge272 is MERGED (7f109de). **Until the tag nothing touches the gauge, its hooks, their setup text or STANDARD §8.**
- **The second Windows signing run,** since about 04:18 UTC, about 9 min: `<scratch>/atrio-signing-v272-win2-20261222`, session dc1a3b13-76f7-442c-847c-8dd87b9bea06, one sentence added
  to its prompt (lane line); key source `none`. When it ends: `sign_marks.py run --work <it> --claude-version 2.1.354 --json <it>/marks.json`, then `<scratch>` tokens by hand.
  - A pass: one fresh Opus reviewer, who ALSO reads the failed run (`<scratch>/atrio-signing-v272-win-20261222`, session 97c9a1b4) at its second read: was gate 5 right, did those reads cause
    the second compaction? A "no" signs nothing: to the CTO. A "yes": `sign_marks.py record` to `board/reviews/signing-v2.7.2-windows-20261222.md`, with a history section (the failed run,
    its cause, the added sentence, that Linux had none), as in the Linux record.
  - Not signed: STOP, no third run; to the CTO, who asks the CEO. Either way `ack atrio-20261219-1/cto/20` goes with the result.
- **LINUX IS SIGNED:** `board/reviews/signing-v2.7.2-linux-20261222.md` (reviewer PASS-WITH-MINORS), history included. The evidence copy `<scratch>/atrio-linux-run2-evidence` holds the
  account's address: never publish it; remove it after the tag.
- **Token counts:** sum only inputTokens, outputTokens, cacheReadInputTokens and cacheCreationInputTokens; `labmarks*.sh` adds the 1h cache part twice (corrected in the lane file).
- **When Windows is signed:** the CTO; both records to the Architect; then the cut and its
  draft note, which also names gate 5's clause as a known small untruth (`/cto/19` (d)). The lab's folders and sign-in STAY until the bench TL's isolation check is planned.
- **The first Linux trial ended NOT PASSED** (12 of 15; lane lines). Its fixture and marks: `~/atrio-trial/run1` in the lab; my timing probes: `~/atrio-trial/probe`.
- Public checks: all of tonight's runs on GitHub were still queued at 02:29 UTC, and at 03:02 the last 40 on `main`. One must be read green at the cut's commit before the tag.

**Next, in this order:**
1. **Lane Words28 (2.8 A): READY FOR THE CEO,** PASS at eff3746886d0d6c21c5bee9dadb0340075213ffb (`/cto/5` withdrawn by `/cto/6`; 62f1b76 kept for item 155); sent to the CTO as `atrio-20261222-6/tl/4`. It waits
   for the CEO's go at that head and merges after v2.7.2's tag. A changed gated word sends it back to the CEO.
2. **Lane Templates28 (2.8 B): READY** at 93dcbea02a3045706a0c1ef6cbc121919d9b5ba7 (record on main); merges after A, both after v2.7.2's tag.
3. **The merges:** CIGate1 (c53c4c9), Monitor149 (9822878), Spend127 (d8fa334) and Checker79 (7fe176b) and Gauge272 (7f109de) are in.
4. **Monitor149 is in, so:** a capped live test that a Monitor call reaches the hook; size lane C of 2.8 (GuardQuote, unlisted tools,
   `ROLE_MATCHER` with Monitor) from Monitor149's measured spend, in the lane file, then open it. Until it is merged, no agent uses the
   Monitor tool to change files or push.
5. **2.8 D:** the role skills' text for the CEO's `/atrio` window (3M / 5M; the lane file's notes list its parts).

2.8's lanes merge only after v2.7.2's tag (`/cto/2` of its brief). STANDARD §8 and the gauge stay untouched in 2.8.

**Outside PRs:** PR 15 merges as a document once its top carries the dated line under "Who decides what" in
`docs/consults/atrio-20261222-7.md`: our own worker adds it (Duet is out of usage; the same for any small fix). PR 12 (1b63628,
`issue/duet-125-git-env-scan`) after Gauge272; PR 11 (`issue/duet-87-merge-deletes-branch`) after v2.7.2's tag; PRs 13 and 16 wait (16, item
145, runs on 2.8's candidate). The "Generated by" footer comes off each description before its merge (9 and 10 done).

**Linux trial signing (first run 9.9M, not passed); ruling `/cto/12`:** no lab run may spend on the benchmark's key.
- Every run sets its config folder variable to `~/atrio-lab/signin` for that run only. The CEO signed in there; my check of the folder and the
  login shell holds (lane line). The fixture is built in `~/atrio-trial/run1` and names no key and no helper.
  Started with a clean environment (`env -i`); the first event showed key source `none`. Never read or change the lab user's own settings.
- Ready in `~/atrio-lab`: `cpython-3.14.11`, `venv` (pytest), `atrio` (a clone: pull it first). The sub-agent's alias `haiku` is pinned by `ANTHROPIC_DEFAULT_HAIKU_MODEL`
  for the run only (the Agent tool takes no full id); the transcript must show the full id. The launch needs the program's folder on PATH,
  DISABLE_AUTOUPDATER=1 and medium effort through the environment (confirm it from the transcript).
- The first Linux fault stops it and goes to the CTO. The trial's lane line goes to the bench TL (faults, tokens). After the Linux
  signing run is recorded: remove the scratch folders and the sign-in, tell the CTO. The run sheet's step 3 and A5 pass `-`: refused.

**v2.7.2 after Gauge272** (`docs/proposals/v2-7-2-trimmed.md`, with 2.1.354): the signing on Linux and Windows 11 on one mechanism commit,
the facts page, the README platforms line (go in advance: `2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md` item 2), the cut and its
note. The note says GuardQuote moved to 2.8 and its forms stay open (settle the outside review's three more forms with the CTO first).

**For the backlog, not yet given to the CTO:** Gauge272's items 3 and 8 and its Nices (records at 5e85486e, 29178139, 5c11fd2f, 136931c1); Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (records at 541f935, 62f1b76b); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 2026-12-22 04:16 UTC to the CTO, `atrio-20261219-1/tl/12`: the stop, answered by `/cto/20`.
- 2026-12-22 04:04 UTC to the CTO, `atrio-20261219-1/tl/11`: the trial passed; answered by `/cto/19`.
- 2026-12-22 03:58 UTC to the CTO, `atrio-20261222-6/tl/4`: lane A's new head 62f1b76; answered by `/cto/6`, which withdraws it.
- 2026-12-22 03:51 UTC to the CTO `atrio-20261219-1/tl/9` (merged, the trial next) and to the Architect `tl/10` (released): no reply needed.
- 2026-12-22 03:18 UTC to the CTO and the Architect: booted again, the merge run starts (no reply needed); `/cto/18` acked with it.
- 2026-12-22 01:55 UTC to the CTO and the Architect: handed over in place (no reply needed).
- 2026-12-22 00:09 UTC to the CTO, `atrio-20261222-6/tl/2`: lane A ready for the CEO; acked with `/cto/4`.
- 2026-12-22 01:17 UTC to the CTO, `atrio-20261219-1/tl/4`: the trial's result; answered by `/cto/17`.
- 2026-12-22 01:17 UTC to the Architect, `atrio-20261219-1/tl/5`: answered by `architect/5`.
- 2026-12-22 01:03 UTC to the CTO, `atrio-20261219-1/tl/3`: answered by `/cto/16`.
- 2026-12-22 01:00 UTC to the CTO, `atrio-20261219-1/tl/2`: CIGate1 merged; acked with `/cto/15`.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`, `/cto/15`, `/cto/16`, `/cto/17`, `/cto/18`, `/cto/19`, `/cto/20`; `atrio-20261222-6/cto/1` to `/cto/6`; `atrio-20261222-6/architect/1`; `atrio-20261219-1/architect/5`; the night plan.

## Messages drafted, not sent
- None.

## Files outside the repo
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
- [ ] v2.7.2: CIGate1, Monitor149, PRs 9 and 10, Gauge272, the signing on Linux and Windows 11, the support matrix, the cut.
- [ ] 2.8: A to the CEO; B's delta; C; D; merges after v2.7.2's tag; the pilot's figures.
