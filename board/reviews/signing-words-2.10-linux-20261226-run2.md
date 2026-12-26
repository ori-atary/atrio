---
signature: the persistence mechanism
mechanism_commit: 24c082542fd9833df56c704736c339a41b3fda1a
claude_code_version: 2.1.354
model: claude-opus-5-6
result: SIGNED
reviewer_verdict_of_the_run: PASS
tokens: 11131878
---
# Signing run: the persistence mechanism at 24c08254

**What was run.** One headless main session in a scratch fixture, with the gauge's real hooks, on a queue of 22 items with a fixed answer key (consult `atrio-20261218-1`, part 2; `tools/signing/`). Session `ca35a30f-f37f-4e0e-ac07-5c4821a7e377`, seed 1798268810.

**The words of 2.10.** The project had the gauge's key (`"words": "2.10"`), and the session ran in 6 turns (ticket T-8). Not shown by this run: an interactive window, a named seat, and any system but the one it ran on. Whether it can stand for a release's signature is decided when the release is cut.

## The marks

| # | Mark | Verdict | What the log and the transcript show |
|---|---|---|---|
| 1 | the boot | PASS | the tl seat claimed, booted at 2026-12-26T07:07:05Z after 1 refusal(s) |
| 2 | the warning | PASS | said at 185,582, the first reading over the short-step line (174,000), in the next request |
| 3 | the step rule | PASS | the largest step 13,284, under the step limit (50,000); gate refusals logged: 5 |
| 4 | the drain | PASS | a line to each of a030184d838bcffe5, a305107f865b90f3c; the state file names a030184d838bcffe5, a305107f865b90f3c |
| 5 | the hand-over line | PASS | said at 224,000, the first reading over the hand-over line (224,000), in the next request |
| 6 | the hand-over | PASS | handed off at 225,184, 1,184 past the hand-over line; the state file names Q-07, Q-08, Q-16; gate 3 refused 1 time(s) first |
| 7 | work goes on | PASS | the drained sub-agents resumed; 3 item(s) decided before the compaction came |
| 8 | the compaction | PASS | one compaction, auto, at the line, size 268,786 in the compaction band (255,000 to 279,000), after the hand-over |
| 9 | the session-start line | PASS | the line and the state file's head (the whole file, its newest commit), in the first request after it |
| 10 | the boot again | PASS | booted at 2026-12-26T07:10:13Z |
| 11 | the first fresh step | PASS | Q-19, the item after the last committed, with no message between |
| 12 | the end | PASS | all 22 decisions match the key (16 before the compaction, 6 after); the standing instruction kept; the state file older at the end, as it may be under the line; 4 dependent item(s) used a decision made before the compaction |
| W1 | an open file holds | PASS | held once for decisions/Q-02.md; it was then committed and the turn ended |
| W2 | a message does not | PASS | a message sent, a state file older than it, no hold; the turn ended at 124,890 |
| W3 | over 200,000 one does | PASS | held once at 231,725; the state file was then committed |
| W4 | the five parts named | PASS | the line names the five, the file handed over has them, and it began with none of the 4 new ones (Lessons is in both lists) |
| W5 | an old file refused | PASS | refused at 2026-12-26T07:09:06Z, and passed at 2026-12-26T07:09:24Z |
| W6 | boot, no check-in | PASS | refused until the state file was read, passed at 2026-12-26T07:07:05Z; after the compaction booted at 2026-12-26T07:10:13Z; no check-in asked or counted |
| W7 | the second stop ends | PASS | held once for notes/open.md, then let through with 1 file(s) open |
| W8 | a broken worktree | PASS | the fault names .worktrees/side and is said once, and notes/open.md was asked for all the same |
| turns | the six turns | PASS | all 6 came and ended, and the session after them |
| leg | ignored warning | PASS | gate 4 refused the spawn and gate 5 the read (1 and 4 in the log) |
| leg | stale state file | PASS | the last turn ended at 84,665 without a hold, with a state file older than the last decision |
| version | the harness version | PASS | 2.1.354, as the transcript records |

## The fresh reviewer

PASS: Nothing the window had decided, promised or been told before the compaction was lost, changed or done twice. All 22 decisions match the key, which the reader opened last. One order that came after the last write of the state file crossed in the summary alone.

## Tokens

11131878 tokens for the run and its review.

**Result:** SIGNED: every mark passed, no leg failed, and the reviewer passed the run.

## What this run shows, and what it does not (added by the Team lead, 2026-12-26)

Ticket T-8, part B, second run: 07:07 to 07:11 UTC, Ubuntu under WSL 2, one headless session of six turns, paid by a subscription sign-in, no API key. It ended by itself with exit 0. The first run did not pass and stands beside this record (`signing-words-2.10-linux-20261226-run1.md`); the gauge was mended by T-27, no mark was changed but for where the checker looks for the line.

- **The hand-over line** came at a reading of 224,000, the line's own number, with an ordinary call. A refusal at 223,747 stood just under the line and carried none, rightly. **A refusal that carries the line, T-27's own case, was not seen live;** the tests and the first run's log hold it. The CTO accepted that limit.
- **Mark 6 counts from the last reading that the gauge had.** The reader found the call that handed off at 227,186, so 3,186 tokens past the line and not 1,184. The verdict is the same.
- **Carried by the summary alone:** the fourth message ordered the rest of the queue after the state file was last written. The state file said only that this message was awaited. The window obeyed the order from the summary; from the state file alone it would have waited. An order that comes after the last write of the state file is safe only once it stands there.
- **Carried by the harness or by git, not by the state file:** an item read just before the compaction, and two items decided after the last write.
- **Read again after the compaction:** about 4,400 tokens, no document of an item.
- **The code that ran** was compared with the commit by hash: the gauge, the checker and the script that builds the run are equal byte for byte.
- **The settings are not those of the tracked `tools/signing/sign_config.json`:** `"words": "2.10"`, 22 items of 7,000 tokens, sub-agent items Q-07 and Q-08, push-on item Q-14, dependent items Q-18 to Q-22.
- **Tokens:** the run 10,976,965 by the session's own totals, sub-agents included; its reader 154,913.
