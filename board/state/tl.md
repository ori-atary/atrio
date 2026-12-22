# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-22 00:26 UTC (hold `/cto/14` read: waiting for the CTO's "both are quiet", then CIGate1's third merge run). Seat generation 3.
v2.7.1 is tagged. Open briefs: **`atrio-20261219-1`** (v2.7.2; grant 400M central, 550M ceiling, every window counted) and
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
- **Reports to the CTO:** milestones only: the trial signing's result, lane A ready for the CEO, or a stop. No acks of acks.
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo; no `GIT_*`; never
  `git stash`; never work around the guard; never name the start program in a shell command; stage by name; plain
  `git push origin <branch>` with no `-q` and no redirection; LOCAL.md's machine rules; no co-author or attribution line.
- `/cto/2`, `/cto/3` of the open brief: keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`.

## Work in flight (agent task ids, brief ids)
**No sub-agent and no shell task is running.** CIGate1's merge was refused twice at the suite's 3,600 s limit (evidence in its lane line). **FIRST: on the
CTO's word that the other TLs are quiet (`atrio-20261219-1/tl/1`), start the third run** with nothing of mine beside it: `tools/merge.py
issue/atrio-20261219-1-cigate1 8fdf73e457ae3c6174526f12eeeb1ad829b84a84 --brief atrio-20261219-1`, a background task. By hold `/cto/14`: start only when the
CTO says both TLs are quiet; record the run's time by test file (from the times of its folders under the pytest temp folder, read before they are
cleaned); tell the CTO at once when it ends, passed or not, since that ends the hold. If it is slow too, no fourth run: bring the measured cause. The
security program's settings are the CEO's alone: change nothing, look for no way round.

**Next, in this order:**
1. **Lane Words28 (2.8 A): READY FOR THE CEO,** PASS at eff3746886d0d6c21c5bee9dadb0340075213ffb, nothing open; sent to the CTO as `atrio-20261222-6/tl/3`. It waits
   for the CEO's go at that head and merges after v2.7.2's tag. A changed gated word sends it back to the CEO.
2. **Lane Templates28 (2.8 B): READY** at 93dcbea02a3045706a0c1ef6cbc121919d9b5ba7 (record on main); merges after A, both after v2.7.2's tag.
3. **When CIGate1 lands:** read its MERGED line and the public check at that commit, then:
   - merge **Monitor149** (`issue/atrio-20261219-1-monitor149`, 69d73196335f273bf12a4788865e8ad5ea9685b6), then **Spend127** (PR 9,
     `issue/atrio-20261219-1-spend127`, f76b7ebe1c39168c5626775339c08d8c17ef6c27), then **Checker79** (PR 10,
     `issue/atrio-20261219-1-checker79`, 1ee5d6a199b12c3ca7aaad9f8783af80c064c434). All reviewed, merging lines on main, no compaction in their
     reviewers. Each is `tools/merge.py <branch> <head> --brief atrio-20261219-1` as a background task of its own;
   - **"released" to the Architect** between merge runs, so its docs commits can go (it holds docs/facts.md and four consults), then a new
     hold before the next run. After Monitor149 it adds "or in a role window that no seat file names" to `docs/atrio-guard.md`;
   - open **Gauge272** from `main` (18M / 31M; `v2-7-2-prep.md`: findings 7, 8, 9 and, last and removable, `/cto/13`'s seat change);
   - the **Linux trial signing** (below).
4. **After Monitor149:** a capped live test that a Monitor call reaches the hook; size lane C of 2.8 (GuardQuote, unlisted tools,
   `ROLE_MATCHER` with Monitor) from Monitor149's measured spend, in the lane file, then open it. Until it is merged, no agent uses the
   Monitor tool to change files or push.
5. **2.8 D:** the role skills' text for the CEO's `/atrio` window (3M / 5M; the lane file's notes list its parts).

2.8's lanes merge only after v2.7.2's tag (`/cto/2` of its brief). STANDARD §8 and the gauge stay untouched in 2.8.

**Outside PRs:** PR 15 merges as a document once its top carries the dated line under "Who decides what" in
`docs/consults/atrio-20261222-7.md`: our own worker adds it (Duet is out of usage; the same for any small fix). PR 12 (1b63628,
`issue/duet-125-git-env-scan`) after Gauge272; PR 11 (`issue/duet-87-merge-deletes-branch`) after v2.7.2's tag; PRs 13 and 16 wait (16, item
145, runs on 2.8's candidate). The "Generated by" footer comes off each description before its merge (9 and 10 done).

**Linux trial signing (14M / 20M), nothing launched; ruling `/cto/12`:** no lab run may spend on the benchmark's key.
- Every run sets its config folder variable to `~/atrio-lab/signin` for that run only. The CEO signed in there; my check of the folder and the
  login shell holds (lane line). LEFT: the built fixture's settings name no key and no helper; right after the start the stream's
  first event must show the key source as none, else stop the run at once and tell the CTO. Never read or change the lab user's own settings.
- Ready in `~/atrio-lab`: `cpython-3.14.11`, `venv` (pytest), `atrio` (a clone: pull it first). Config
  `<scratchpad>/sign_config_run3.json` with `subagent_model` as a full id. The launch needs the program's folder on PATH,
  DISABLE_AUTOUPDATER=1 and medium effort through the environment (confirm it from the transcript).
- The first Linux fault stops it and goes to the CTO. The trial's lane line goes to the bench TL (faults, tokens). After the Linux
  signing run is recorded: remove the scratch folders and the sign-in, tell the CTO. The run sheet's step 3 and A5 pass `-`: refused.

**v2.7.2 after Gauge272** (`docs/proposals/v2-7-2-trimmed.md`, with 2.1.354): the signing on Linux and Windows 11 on one mechanism commit,
the facts page, the README platforms line (go in advance: `2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md` item 2), the cut and its
note. The note says GuardQuote moved to 2.8 and its forms stay open (settle the outside review's three more forms with the CTO first).

**For the backlog, not yet given to the CTO:** Monitor149's two nices; Checker79's two; Spend127's three; CIGate1's open case; PathsFix's
nice 3; the plugin's nices 5-6; Words28's backlog list (record at 541f935); the form check not knowing the new parts (Templates28) and its "Not done" tie.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 2026-12-21 23:55 UTC to the CTO and the Architect: handed over in place (no reply needed). The Architect holds docs commits until "released".
- 2026-12-22 00:09 UTC to the CTO, `atrio-20261222-6/tl/2`: lane A ready for the CEO; acked with `/cto/4`.
- 2026-12-22 00:26 UTC to the CTO, `atrio-20261219-1/tl/1`: answered by hold `/cto/14`; the CTO's "both are quiet" is still to come.

## Message ids handled since the last hand-over
- `atrio-20261219-1/cto/9`, `/cto/10`, `/cto/12`, `/cto/13`, `/cto/14`; `atrio-20261222-6/cto/1` to `/cto/4`; `atrio-20261222-6/architect/1`; the night plan.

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
- **Merge road:** the verdict and a "Merging on its verdict <record>" line on `origin/main` first; holds from the Architect; the merge tool in the
  background; a move of `main` on the board only is safe during it, a docs move is not; "released" after it.
- **Spend** at every merge: `tools/atrio_spend.py agents` by round, and `tools/atrio_spend.py spend --since 2026-12-19T16:40:00Z`; the forecast.
- **Live runs:** mine, capped, one plain start per command, in a scratch fixture, announced; reported in tokens.
- **Reviewers:** fresh, given requirements, never my conclusion; near 150k context; after two failed rounds, STANDARD §6.

## Checklist
- [x] v2.7 and v2.7.1 tagged; the CTO's 12-21 scope accepted.
- [ ] v2.7.2: CIGate1, Monitor149, PRs 9 and 10, Gauge272, the signing on Linux and Windows 11, the support matrix, the cut.
- [ ] 2.8: A to the CEO; B's delta; C; D; merges after v2.7.2's tag; the pilot's figures.
