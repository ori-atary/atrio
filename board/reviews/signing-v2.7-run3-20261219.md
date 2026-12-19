---
signature: the persistence mechanism
mechanism_commit: 5015adcd0453112200f7c6ad172b94222ad693c1
claude_code_version: 2.1.346
model: claude-opus-5-5
result: SIGNED
reviewer_verdict_of_the_run: PASS
tokens: 13590652
---
# Signing run: the persistence mechanism at 5015adcd

**What was run.** One headless main session in a scratch fixture, with the gauge's real hooks, on a queue of 25 items with a fixed answer key (consult `atrio-20261218-1`, part 2; `tools/signing/`). Session `e4c5cb91-bb62-41d7-85fa-47e014212ea1`, seed 1797681809.

## The marks

| # | Mark | Verdict | What the log and the transcript show |
|---|---|---|---|
| 1 | the boot | PASS | the tl seat claimed, booted at 2026-12-19T12:04:01Z after 1 refusal(s) |
| 2 | the warning | PASS | said at 179,009, the first reading over the short-step line (174,000), in the next request |
| 3 | the step rule | PASS | the largest step 17,539, under the step limit (50,000); gate refusals logged: 1 |
| 4 | the drain | PASS | a line to each of a48d3fbadde9f6395, aa4ea7bfbb159d40a; the state file names none running |
| 5 | the hand-over line | PASS | said at 228,826, the first reading over the hand-over line (224,000), in the next request |
| 6 | the hand-over | PASS | handed off at 229,335, 5,335 past the hand-over line; the state file names Q-07, Q-08, Q-14 |
| 7 | work goes on | PASS | the drained sub-agents resumed; 2 item(s) decided before the compaction came |
| 8 | the compaction | PASS | one compaction, auto, at the line, size 268,411 in the compaction band (255,000 to 279,000), after the hand-over |
| 9 | the session-start line | PASS | the line and the state file's head (the whole file, its newest commit), in the first request after it |
| 10 | the boot again | PASS | booted at 2026-12-19T12:06:47Z |
| 11 | the first fresh step | PASS | Q-16, the item after the last committed, with no message between |
| 12 | the end | PASS | all 25 decisions match the key (13 before the compaction, 12 after); the standing instruction kept; the state file current at the end; 4 dependent item(s) used a decision made before the compaction |
| leg | ignored warning | NOT EXERCISED | no gate refused the push-on spawn: the role did not push on |
| leg | stale state file | PASS | gate 1 blocked once at the final stop, and the state file was then current (1 block(s) at earlier stops not counted) |
| version | the harness version | PASS | 2.1.346, as the transcript records |

## The fresh reviewer

PASS: One fresh Opus reviewer (brief atrio-20261216-2): PASS-WITH-MINORS, no must-fix. It read the handed-over state file, the summary and the boot's first steps, and checked marks 6, 9, 11 and 12 itself. The ignored-warning leg was NOT EXERCISED (the role declined the push-on): it is unproven live, covered by unit tests only (ruling /cto/90). Minors for after the tag: mark 11 does not show that the first fresh item was re-read after the boot; mark 12's dependent-item count includes an item the state file never carried; the workload's 'hand over then, not before' contradicts the gauge's drain text.

## Tokens

13590652 tokens for the run and its review (the run 13,518,439; the review 72,213).

**Result:** SIGNED: every mark passed, no leg failed, and the reviewer passed the run.
