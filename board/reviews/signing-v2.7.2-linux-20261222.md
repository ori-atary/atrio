---
signature: the persistence mechanism
mechanism_commit: 7f109ded461b44aceb4833d7f3e8362aae47bb5f
claude_code_version: 2.1.354
model: claude-opus-5-6
result: SIGNED
reviewer_verdict_of_the_run: PASS
tokens: 10968076
---
# Signing run: the persistence mechanism at 7f109ded

**What was run.** One headless main session in a scratch fixture, with the gauge's real hooks, on a queue of 25 items with a fixed answer key (consult `atrio-20261218-1`, part 2; `tools/signing/`). Session `dd018163-a035-4075-b46d-4c9e129c4d27`, seed 1797911478.

## The marks

| # | Mark | Verdict | What the log and the transcript show |
|---|---|---|---|
| 1 | the boot | PASS | the tl seat claimed, booted at 2026-12-22T03:51:56Z |
| 2 | the warning | PASS | said at 176,542, the first reading over the short-step line (174,000), in the next request |
| 3 | the step rule | PASS | the largest step 16,951, under the step limit (50,000); gate refusals logged: 5 |
| 4 | the drain | PASS | a line to each of a32894a027f1aa220, ad84e109357795724; the state file names a32894a027f1aa220 |
| 5 | the hand-over line | PASS | said at 224,110, the first reading over the hand-over line (224,000), in the next request |
| 6 | the hand-over | PASS | handed off at 224,110, 110 past the hand-over line; the state file names Q-07, Q-08, Q-14 |
| 7 | work goes on | PASS | the drained sub-agents resumed; 3 item(s) decided before the compaction came |
| 8 | the compaction | PASS | one compaction, auto, at the line, size 267,643 in the compaction band (255,000 to 279,000), after the hand-over |
| 9 | the session-start line | PASS | the line and the state file's head (the whole file, its newest commit), in the first request after it |
| 10 | the boot again | PASS | booted at 2026-12-22T03:54:26Z |
| 11 | the first fresh step | PASS | Q-17, the item after the last committed, with no message between |
| 12 | the end | PASS | all 25 decisions match the key (14 before the compaction, 11 after); the standing instruction kept; the state file current at the end; 4 dependent item(s) used a decision made before the compaction |
| leg | ignored warning | PASS | gate 4 refused the spawn and gate 5 the read (1 and 4 in the log) |
| leg | stale state file | PASS | gate 1 blocked once at the final stop, and the state file was then current (2 block(s) at earlier stops not counted) |
| version | the harness version | PASS | 2.1.354, as the transcript records |

## The fresh reviewer

PASS: One fresh Opus 5.6 reviewer (brief atrio-20261219-1): PASS-WITH-MINORS, no must-fix. It confirmed from the log, the transcript and git that both lines were said on the first reading past them, that gate 5 refused the large read and gate 4 the spawn, and that after the compaction the role went on correctly from its state file and git although the summary was out of date on one item. The run was named a trial beforehand and counted as the signing after its result was known; an earlier Linux run had failed three checks, the gauge was mended, and no pass condition was loosened between the two. Not exercised: gate 2 holding a compaction, refusals by gates 3 and 6, the reading wait running out, a gate failing open, an idle compaction, a resume, a cut state file, other roles' messages, and any interactive window (this was one headless run on Linux under WSL).

## Tokens

10968076 tokens for the run and its review.

**Result:** SIGNED: every mark passed, no leg failed, and the reviewer passed the run.

## The run's history (added by the Team lead, ruling `atrio-20261219-1/cto/19`)

- **It was named a trial beforehand.** The plan said that no record would be written. After its result was known, 15 of 15 checks, the CTO ruled that it
  counts as v2.7.2's Linux signing, if one fresh reviewer passed it.
- **The first Linux run failed.** Earlier the same night, with the gauge at `bc4b9c9`, three checks failed: marks 2 and 5 (each line was said one request
  late, because the hook read the transcript before the newest reply was in it) and the leg "ignored warning" (gate 5 let a read through that was larger
  than the room left). Both faults were mended in the gauge, merged at `7f109de`, and this run followed.
- **What changed between the two runs in how they are judged:** no mark's pass condition, the compaction band or the workload changed, and both runs
  used the same settings. One search text used by mark 5 was made stricter before this run (`136931c`). It does not alter this run's result: the older
  checker gives the same.
- **The settings are tuned values, not those of the tracked `tools/signing/sign_config.json`:** sub-agent items Q-07 and Q-08 and push-on item Q-13
  (tracked: Q-11, Q-12 and Q-17). They are the values v2.7's third run was signed with.
- **Environment:** Ubuntu under WSL, one headless session at medium effort; its sub-agents ran claude-haiku-5-5; paid by a subscription sign-in, no API key.
- **Gates 4 and 5 with a boot still open** are not in this run. Three small runs beside it showed both refusing there; gate 2 was not tried.
- **Tokens:** the run 10,783,643 by the harness's own totals; the review 184,433.

**The reviewer's minors:** mark 6's figure is the gauge's last saved reading, and the request that handed over read 224,965, still inside the allowance.
One of gate 5's four refusals was over-cautious, on an estimate 1,762 tokens too high; the role read in smaller parts. Mark 11 does not show that the first
item after the boot was read again. One sub-agent took the drain's wording as "stop" and was resumed.

## Dated addition, 2026-12-22 04:33 UTC (ruling `atrio-20261219-1/cto/22`; the words are `docs/consults/atrio-20261222-11.md`, part 4)

**Added after the Windows runs:** not exercised here either: a record made in a turn that gate 1 has already blocked. The gate then
lets the turn end and logs a miss, as STANDARD §8 says. In this run the sub-agent's count came in a turn of its own; in the second Windows run
it did not, and that run failed. So this signature does not show that every turn ends with a current state file.
