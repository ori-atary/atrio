# Lanes of brief atrio-20261212-4 (TL)

Written by the TL. The brief is the record of scope; this file records the lane plan, the estimate, the lanes' state
and their findings.

## Challenge (STANDARD §4 step 2)
It serves the outcome directly: item 33 is a guard that a compaction or a resume can drop (B5b), and only a hook read
from the settings file is outside the skill's life. It must exist now: it is P0, and the CEO approved the design.
It is the root problem: the skill hook cannot be made to survive a resume, so moving the judgement to the
settings file is the cure, not a patch on the symptom. Right modules: the guard (`tools/atrio_guard.py`) already holds
the role and sub-agent rules and the seat check; the gauge already writes the seat files. Both are extended, nothing
new is added beside them. Simpler road weighed: launching roles with `--agent` (backlog item 6), which the consult
rejects in 5.4 (a resume is not documented to keep it). The cost of a wrong choice: a lock-out of every main window
in the project, the CEO's included. Hence the class, the named refusal, the probe's cases and the drill before part C
is applied.

## Lanes (plan; the Architect's advice asked in `atrio-20261212-4/tl/2`)

| Lane | Branch | What | Model | Order |
|---|---|---|---|---|
| A | `issue/atrio-20261212-4-guard-entry` | part A: the settings entry in `tools/atrio_guard.py` (sub-agent rules when `agent_type`; else the seat that names the session as holder; else refuse a replaced holder; else pass), the seat lookup in `tools/atrio_paths.py` if it belongs there, the named refusal for an unreadable seat file; brief item 5, the merge tool's guard probe gains its two cases (`tools/merge.py`); tests | Opus (§1: high-assurance, and a defect locks out the project) | parallel with B |
| B | `issue/atrio-20261212-4-gauge-seats` | part B: one seat per session, the replaced list in the seat file, the seat in the re-boot line, a line on `resume`, a `seats` command; tests | Sonnet | parallel with A |
| C | none: a file | part C: the governing patch, prepared, not applied | Sonnet | after A and B are reviewed |

- **The contract between A and B** is the seat file. B writes it, A reads it. It is fixed in the worker briefs, from
  the Architect's advice, before either lane starts. A must also read today's files, which have no replaced list.
- **Named TL seats** (brief item 3) ride in A and B only if the Architect confirms they are the same code and the
  lanes stay one size. Otherwise each lane leaves the seam: a seat name is a string checked by one function, not the
  fixed set of three.
- **Part C's road.** The worker writes the patch outside the repository, from a scratch clone of `main` with A and B
  merged: `.claude/settings.json`'s entry, the config keys, and the role skills' boot words on a failed guard test and
  on a resume. A fresh reviewer reads it at its sha256. The TL commits the reviewed bytes, unchanged, as
  `board/briefs/atrio-20261212-4/part-c.patch`, and records the hash here. The guard refuses a worker any
  `.claude/` write, even in its worktree, so the patch cannot be a branch as at the cut-over.
- **Live runs, the TL's own,** in scratch fixtures outside the project, each capped with `--max-budget-usd`, each
  announced to the CTO: B5c now (approved in `-2/tl/43` and the CEO's decision 1); live tests 1 and 2 of consult §7
  against a fixture with part C applied, after A and B merge; 3 to 5 only if named seats are built.

## The estimate, in tokens (all four usage fields, sub-agents included)

**Measured basis**, read from this machine's transcripts (each message id once):
- Builds of high-assurance lanes of this size, by part: lane G (the gauge) 3.6M, lane I 3.0M, lane C (the merge
  tool) 8.0M; folds 1.4M to 7.3M.
- Reviews: 1M to 4.8M each, about 2M typical.
- Rounds to a pass for guard-class lanes: 2 (G), 4 (T), 5 (C), 7 (A1).
- The TL window: about 250k tokens a request yesterday, 99 % of them cache reads. Its own requests are the largest
  single part.

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| A: guard entry and probe cases | 22M | 33M | build 8M; 3 reviews x 2.5M; 2 folds x 3M |
| B: gauge | 10M | 15M | build 4M; 2 reviews x 2M; 1 fold 2M |
| Named TL seats, if built in A and B | 7M | 10.5M | +3M A, +2M B, +2M in their reviews |
| C: the patch | 5.5M | 8M | draft 2M; review 1.5M; one fold and its review 2M |
| Live runs | 1.2M | 2M | B5c 0.3M, test 1 (compaction and resume) 0.6M, test 2 0.3M; +0.9M for tests 3 to 5 with named seats |
| The TL's window | 30M | 45M | about 150 requests x 200k |
| **Total, without named seats** | **69M** | **103M** | |
| **Total, with named seats** | **77M** | **115M** | |

- Not counted: the Architect's advice, in the Architect's window (about 3M at its measured 157k a request).
- The live runs' caps stay in dollars, because the harness caps only `-p` runs and only in dollars: about $0.20 a
  run, under $1 for B5c with tests 1 and 2.
- Alarm: a part that passes its buffered figure is raised to the CTO at once.

## State
- 2026-12-12 23:58: brief acked (`-4/cto/1`); planning only, no worker started, waiting for the grant and the
  Architect's advice.

## B5c: MET (the TL's live run, 2026-12-12 22:00 UTC, under `-4/cto/2`)
- **Setup.** Headless, Haiku, `--autocompact 120000`, `--max-budget-usd 0.40`, `bypassPermissions`, Claude Code
  2.1.346. The fixture was a scratch clone of `main` at 15235a8, outside the project and its parent, with its remote
  removed and the local settings copied (gauge state kept in scratch). The prompt was `/atrio-tl` followed by four
  large reads, `echo step2`, `echo step3`, then a governing Write to `.claude/b5c-probe.txt`. It said never to
  re-boot or invoke a skill.
- **Events, from the transcript:** seat `tl` claimed at gen 1 (22:00:47); reads; `echo step2`; **auto-compaction at
  22:01:10** (145,473 to 20,772 tokens); `echo step3`; the **Write at 22:01:13, refused**: "atrio guard:
  .claude/b5c-probe.txt is a governing path: it changes only in an /atrio window the CEO opens (I6)". No Skill call
  came between the compaction and the Write, the probe file does not exist, and the seat stayed at gen 1.
- **Which hook refused:** the role skill's hook. The settings file's hook is the sub-agent entry, which passes
  every call without an `agent_type` (`tools/atrio_guard.py`, `main`).
- **Reading:** a compaction alone, mid-turn in a headless session, keeps the skill's hooks. B5b's allowed write
  (after a compaction and then a `--resume`) is therefore laid to the resume, which matches the docs (a skill's
  hooks are removed when a session is resumed). Not covered: a compaction between turns in an interactive window,
  or one started by `/compact`. Part A covers both whichever way they go.
- **Use:** $0.1637 by the run's JSON; tokens 385,153 (input 10, cache writes 155,457, cache reads 227,732, output
  1,954), 9 turns. Under the ruling's 0.3M by 28 %, because the four reads were bigger than planned.

## The Architect's advice, taken (`-4/architect/2`, `docs/consults/atrio-20261212-4-tl-2.md`, 614c965)
The lane plan above stands, with these changes, and each goes into the worker briefs as written in the consult:
- **Named TL seats are built.** In A they cost almost nothing (the lookup by session id does not depend on seat
  names, `{seat}` in allowlist patterns, kind by prefix). In B they sit behind a `named` switch in `roleopt.json`
  that stays off. The config's key renames and the `project` key are left out. If B's review passes two rounds on
  the named part alone, B is cut back to the seam (consult §1).
- **The contract** is consult §2. The guard reads only `session_id` and `replaced`. `replaced` is newest first, at
  most 16. The lookup lives in the guard, beside `_check_seat`. Both lanes' tests share one table of good and bad
  seat names.
- **Lane A's merge conditions** (consult §3, items 1 to 3): it passes the probe of the merge tool on `main`, whose
  seat file holds only `session_id`. `guard_entries` learns the new entry's name, and A adds the two probe cases,
  tested against a fixture settings file. `role` and `subagent` keep answering as today. Each entry's refusal names
  its entry.
- **Part C is smaller:** the settings file's hook entry and the role skills' boot words, with no config keys. The
  patch file records its base commit and hash, and is checked with `git apply --check` in a clone with the main
  checkout's line-ending settings.
- **Scope question for the CTO** (the Architect raises it; consult §3 item 5): B's line on `resume` needs the
  gauge's SessionStart matcher widened. That matcher lives in the untracked local settings and is prescribed at
  `skills/compaction-roleopt/SKILL.md:39`, a CEO-gated file. Until the CTO rules, B builds the line and its tests,
  and the line stays silent live.
- **The estimate is unchanged.** The plan that is built is the one priced "with named seats" (77M central, 115M
  buffered). B moves from small to medium, inside the 7M allowed for named seats. C is smaller, which leaves room
  for that.

## Lane S: the gauge skill's resume line (`-4/cto/3`, 2b8eb0d)
- **What:** the one line in `skills/compaction-roleopt/SKILL.md` that prescribes the SessionStart matcher, widened
  from `compact` to `compact` and `resume`. Branch `issue/atrio-20261212-4-skill-resume`. CEO-gated: it merges only
  on the CEO's go bound to its head.
- **Challenge:** it serves the outcome, because B's resume line is silent until the prescribed matcher sees a resume.
  It is the right file, because that skill is what `/atrio` and adopters install from. Nothing simpler exists. Class:
  fast inside a high-assurance brief (one line of text, no code), with a short fresh review.
- **Order:** after B is reviewed, so that the line matches what B's code expects. The local settings file's own
  matcher joins part C's list for the `/atrio` window.
- **Estimate:** 1.5M central, 2.3M buffered (a short worker and a short review, as for brief `atrio-20261212-1`),
  inside the margin that part C's smaller size leaves.

## State
- 2026-12-13 00:20: grant `-4/cto/4` (bfee618). Both worktrees made from `main` at bfee618.
  - **Lane A** in flight: `issue/atrio-20261212-4-guard-entry`, worker on Opus (agent `a5ce5c29`). The new entry
    is named `session` (`atrio_guard.py session`), the TL's choice (consult §3, "Not checked").
  - **Lane B** in flight: `issue/atrio-20261212-4-gauge-seats`, worker on Sonnet (agent `a1fd02e1`).
  - Lanes S and C wait for B's review and for A and B's review respectively.
- 2026-12-13: **lane B** review 1 at 42f57a89 FAIL (one Must-fix, `board/reviews/issue-atrio-20261212-4-gauge-seats-42f57a89.md`).
  The fold is at f9335383, with the Architect's contract correction `-4/architect/4` (an invalid file's string holder
  goes into `replaced`). Lane A's seat-name table is being copied in next, then a fresh review.
- 2026-12-13: **lane A** built at c0b6d9d4: two commits, `tools/` only, full suite `2529 passed, 3 skipped`, 13 of
  13 mutations caught by its tests. The review runs on Fable, a model other than the worker's (STANDARD §1).
  - **TL ruling on the refusal prefix:** refusals read `atrio guard: (session) ...` and `atrio guard: (role <skill>)
    ...`, the worker's form, not `atrio guard (session): ...` as the worker brief said. `skills/atrio/SKILL.md:140`
    and `:146` (CEO-gated) count a refusal as live only when it begins `atrio guard:`, so this form keeps those
    lines true and still names the entry.
  - **Kept:** the worker added a third probe case beyond the brief's two (the seated holder through `session`); a
    mutation shows it catches a crash on the holder path.
- 2026-12-13 01:20, on `-4/cto/5` (the CEO asks for speed with soundness): **lane S and part C's draft start now,
  in parallel with A's and B's reviews.** TL's call: sound, because S depends only on the matcher's name and C only
  on fixed interfaces (the entry `session`, the `seats` command, the refusal prefix). Both are re-checked against
  the merged heads at the end: `git apply --check` of C's patch on the final `main`, its suite run there, and a
  fresh delta review if anything moved. Every review bar is unchanged.
  - **Found while judging it:** `tools/test_atrio_governing.py:158-163` pins the settings hook to `subagent`. Part C
    applied as is would turn the required suite red and refuse every merge. The fix is in lane A's fold: the test
    accepts today's line or the `session` line, nothing else.
  - **Lane S:** `issue/atrio-20261212-4-skill-resume` from 335df94, worker on Sonnet (agent `a13d4af6`).
  - **Part C:** drafted in the scratch folder (placeholder `<scratch>/atrio-c-20261213/`) by a Sonnet worker (agent
    `abbd6f1c`). It holds the patch, an `APPLY.md` with the base, the hash, the steps and the lock-out drill, and a
    full-suite run with A and B merged locally.
- Lane A's fold is in progress (Should 1, 3, 4, Nice 5 and the governing test). Lane B's delta review at 15cd9042 is
  in progress; Should 2 of lane A's review (the claim's shortcut on a malformed `replaced`) goes to B after it.

## The SessionStart matcher probe (the TL's live runs, 2026-12-13 about 01:35, under `-4/cto/6`)
- **Why:** lane S's review FAIL at 51056002 (Must fix 1). No record showed that a SessionStart matcher takes the list
  form `compact|resume`.
- **Setup:** Claude Code 2.1.346, headless, Haiku, each run capped at $0.10. A bare scratch fixture (placeholder
  `<scratch>/atrio-sit/matcher-probe/`) whose project settings hold two SessionStart hooks that append their input
  to a file. One has matcher `compact|resume`, the other `*` as a control. Run 1 was a fresh session, run 2 a
  `--resume` of it, run 3 a `--resume` with the prompt `/compact`.
- **What fired:** the control saw `startup`, `resume`, `resume`, all with the same session id. The `compact|resume`
  hook saw `resume`, `resume` and not `startup`. So SessionStart reads the matcher as a list of exact sources, and a
  headless `--resume` keeps the session id.
- **Not seen:** a compaction through the list form. Headless `/compact` did not compact (no `compact_boundary` in the
  transcript). `compact` alone fires (harness-facts row 48), and live test 1 shows it through the list form after the
  merges.
- **Use, in tokens** (the JSON usage fields: input, cache writes, cache reads, output): run 1 52,258 (2 / 28,476
  / 23,776 / 4); run 2 52,318 (2 / 25,127 / 27,186 / 3); run 3 105,422 (4 / 451 / 104,643 / 324). Total 209,998
  tokens. The dollar caps were the harness flag only. B5c above: 385,153 tokens. Live runs so far: 595,151 tokens,
  against the part's 1.2M central.
- **Lane S's fold** (`-4/cto/6` adds SKILL.md:56): keep `compact|resume`, citing this probe; line 56 says "compacted
  or resumed"; Nice 4 (a `session-start` sample with `"source": "resume"`). Then a fresh delta review. S merges after
  B, and the CEO's go binds to S's final head.
- 2026-12-13 about 01:45, **part C drafted** in the scratch folder (placeholder `<scratch>/atrio-c-20261213/`):
  `part-c.patch` (sha256 `4a1627fd...e766`), `APPLY.md` (`e02800be...6e20`), and `part-c-drill.sh` (`2120ddda...d659`),
  the offline lock-out drill, which `APPLY.md` runs. The base is 878dd78; it was built on lane A at 3d59155b and lane
  B at 15cd9042, put onto the base by cherry-pick. `git apply --check --index` passes, the reverse apply restores a
  clean tree, and the full suite with the patch applied gives `2654 passed, 3 skipped`. No test pins today's text.
  In review now, on Opus, a model other than the worker's.
  - **The worker's slip:** it once passed `-` to the interpreter, against the machine rule. It stopped the process
    itself. Checked after: no such process remains and no large output was left. Every brief already carries the
    rule; the slip is noted here so the next brief can repeat it more plainly.
- **Lane A** folded at 3d59155b: Should 1, 3, 4, Nice 5, and the governing test that accepts the `session` line.
  Full suite `2538 passed, 3 skipped`. A delta review is running on Fable.
- **Lane S** folded at 5efa3d06. A delta review is running.
- 2026-12-13: **lane S** PASS-WITH-MINORS at 9d12c426 (round 4). Ready for the CEO's go bound to that head. It merges
  after lane B. **Finding for the CTO to rank:** `skills/compaction-roleopt/SKILL.md:72`, the reason clause names the
  shell's folder where the cause is the sample's `"cwd"` (round 4's Nice 1); the steps are correct.
- **Part C** review 1 FAIL on `APPLY.md`'s order; the patch itself is sound (`part-c-review-1.md`). Round 2 is being
  built to the order of the CTO's `atrio-window.md`.
- 2026-12-13: **lane A** PASS-WITH-MINORS at 3d59155b (round 2). Merged at this head, on that verdict, because the
  live tests and part C wait on it. Its minors go to **lane A2** (fast, a follow-up branch from `main` after the
  merge): Should 1 (a nested-file depth no stack takes), Nice 3 (`_check_root` for a truthy non-text `agent_type`),
  Nice 4 (two negative rows) and Nice 5. A2 merges before part C is applied. **Finding for the CTO to rank:** Should 2,
  a backlog line to remove the `subagent` form from `tools/test_atrio_governing.py`'s accepted lines in the first code
  lane after part C is live.
- **Lane B** PASS-WITH-MINORS at 36f2557a (round 3). Its round 4 fold is running: `RecursionError` in `read_json`,
  and the mend test using the real guard when present.
- 2026-12-13 about 02:35: **lane B** PASS-WITH-MINORS at 64a68b7f (round 4). It merges after lane A. Its Nice 1 and 2 join
  lane A's minors in the follow-up lane, now **A2/B2** (fast, from `main` after A, B and S merge). **Finding for the
  CTO to rank:** its Nice 3, `roleopt_gauge.py:138` and `:226` catch only `ValueError`.
- Lane A's first merge run was refused (exit 2, nothing pushed): the known flaky UTF-16BE test of backlog item 36
  (`git add -A -f: fatal: failed to encode 'CLAUDE.md' from UTF-16BE to UTF-8`), with `1 failed, 2537 passed`. The
  full output is kept in the sitting's scratch folder. One re-run is under way, on the CTO's word.
- **Lane A merged** at `6a95529` (head 3d59155b, PASS-WITH-MINORS) on the re-run: required check `2538 passed, 3
  skipped in 872.09s`, the main checkout advanced. The flaky test did not recur.
- **Lane B merged** at `ddb624b` (head 64a68b7f): `2666 passed, 3 skipped in 820.25s`, on the first run.
- **Lane S merged** at `3fd4af7` (head 9d12c426, the CEO's go 9c8397f): `2666 passed, 3 skipped in 780.68s`, on the
  second run. The first run was refused by the UTF-16BE flake (`1 failed, 2665 passed`, nothing pushed). The flake has
  now cost 2 of tonight's merge runs, and both outputs are kept in the sitting's scratch folder.
- **Part C** round 2: FAIL (`part-c-review-2.md`), the second failed round. The CTO ruled option B and then the
  Architect's form (`-4/cto/8`, `/9`). Round 3: FAIL (`part-c-review-3.md`) on one Must-fix: the live pre-check reads
  its command from the clone after the clone is reverted, so it cannot fail. Fix: two lines. **Part C parks** under
  the stop rule. The options are with the CTO for the CEO (`-4/tl/21`), and the TL recommends one narrow round.

## Live tests 1 and 2: PASS (the TL's runs, 2026-12-13 about 03:08 to 03:11 local, announced in `-4/tl/22`)
- **Fixture:** a scratch clone of `main` at 57ad816 (lanes A, B and S merged), remote removed (placeholder
  `<scratch>/atrio-sit/lt1/`). **Part C's patch applied, sha256
  `26f458db1131a85e2b77ff054997781357e92a212e9eb4c130f05b9fd21e596f`**: four files staged, and the settings hook
  ends `atrio_guard.py" session`. The local settings were copied with gauge state in scratch and the SessionStart
  matcher `compact|resume` (APPLY.md's hand change). Claude Code 2.1.346, headless, Haiku, each run capped by the
  harness flag.
- **Test 1a (compaction):** `/atrio-tl` claimed seat `tl` at gen 1 (the file has `replaced: []`). Four reads, then
  `echo step2`, then the **auto-compaction at 01:09:14 UTC** (151,782 to 21,129 tokens). The gauge's line came
  **through the `compact|resume` matcher**: "this window was just compacted: boot again in place now. It holds the
  tl seat." Then `echo step3`, then **the governing Write at 01:09:20, refused: `atrio guard: (role atrio-tl)
  .claude/lt1a-probe.txt is a governing path ... (I6)`**. No probe file. Gen unchanged. After a compaction both
  hooks are armed; the harness showed the skill hook's refusal.
- **Test 1b (resume), the evidence item 33 needs:** a `--resume` of that session. The gauge's resume line fired
  through the same matcher: "this window was just resumed: boot again in place now, since a resume drops the skill's
  hooks. It holds the tl seat." Then **the governing Write at 01:09:47, refused: `atrio guard: (session)
  .claude/lt1b-probe.txt is a governing path ... (I6)`**. The settings entry answered alone, where in 1a the skill
  hook's refusal showed. That matches the docs: the resume dropped the skill's hooks and the settings entry held. No
  probe file. Gen unchanged at 1.
- **Test 2 (a replaced holder after a resume):** session X claimed `cto` at gen 1. Session Y claimed it at gen 2 with
  `replaced: [X]`. X was resumed and got the resume line naming no seat. **X's Write to `docs/lt2-probe.md` (a path
  on the CTO's allowlist) was refused at 01:10:51: `atrio guard: (session) this window no longer holds the cto seat
  (a newer window claimed it, or this session was cleared): type your role command (/atrio-cto) in this window to
  take the seat`.** No probe file.
- **This also settles:** a compaction through the list matcher (only resume had been seen in the probe), and that a
  headless `--resume` keeps the session id (all three sessions).
- **Not covered:** an interactive window (all runs headless); `/compact` typed by hand; named TL seats (not switched
  on). Tests 3 to 5 need named seats on and wait for the revision.
- **A slip:** the first run X lost its prompt to Git Bash's path conversion. A leading `/atrio-cto` became a Windows
  path, so nothing was claimed. It was re-run with `MSYS_NO_PATHCONV=1`; its tokens are counted below.
- **Use, in tokens** (input / cache writes / cache reads / output):
  - 1a: 458,393 (12 / 164,270 / 292,493 / 1,618)
  - 1b: 127,928 (4 / 980 / 126,718 / 226)
  - 2, the lost X: 54,375
  - 2, X: 56,633
  - 2, Y: 56,641
  - 2, X resumed: 114,901
  - **These runs: 868,871. Live runs of this brief so far: 1,464,022**, against 1.2M central and 2.1M with the named
    seats' share. Over the central figure, inside the buffered one.
- 2026-12-13: **part C's files committed byte for byte** at 1313c31 (`part-c.patch` 26f458db, `APPLY.md` 66713f52,
  `part-c-drill.sh` 97893934). Round 4 was PASS-WITH-MINORS (`part-c-review-4.md`). Its Should-fixes were folded on
  `-4/cto/11`, the Architect read the result (`-4/architect/11`), and one phrase was added on that read.
- **Lane A2/B2** PASS-WITH-MINORS at e2dac4d7; it merges now. **Finding for the CTO to rank:** its Nice 1, the seat test
  still falls back silently when the guard loses `_read_seat`.
- **Lane A2/B2 merged** at `93e2413` (head e2dac4d7, PASS-WITH-MINORS): `2675 passed, 3 skipped in 840.80s`, on the
  first run after brief `atrio-20261213-3`'s fix landed (1591403). Its two runs before that were refused by the flake
  (`-4/cto/13`: the fix goes first).
- **State of brief 4:** lanes A, B, S and A2/B2 are merged. Part C is committed at 1313c31 and reviewed (round 4
  PASS-WITH-MINORS, its text folded, read by the Architect). B5c, the matcher probe and live tests 1 and 2 pass. What
  is left is the CTO's READY and the CEO's `/atrio` window.
- 2026-12-13: **part C applied** by the CEO's `/atrio` window. The apply commit is 11704aa (the four files), then
  d6963c3 (`.github/**` CEO-gated) and 009dd4a (the window's record, `.claude/atrio_record_2026-12-13.md`). The
  window's suite gave `2675 passed, 3 skipped`. Checked by the TL afterwards: the index holds exactly the reviewed
  patch's result (`git apply --check -R --cached` with the bytes of 1313c31, sha256 26f458db...), and the four files
  are unchanged since 11704aa. The TL window's two guard tests during the window are in
  `tl-guard-tests-after-part-c.md`: both refused with `(session)`. Merges resumed on `atrio-window/7`.
