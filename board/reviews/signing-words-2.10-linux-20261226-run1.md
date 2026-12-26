---
signature: the persistence mechanism
mechanism_commit: edb8b9ecfaade1aa616817db722b97a20657d3f7
claude_code_version: 2.1.354
model: claude-opus-5-6
result: NOT SIGNED
reviewer_verdict_of_the_run: FAIL
tokens: 12075923
---
# Signing run: the persistence mechanism at edb8b9ec

**What was run.** One headless main session in a scratch fixture, with the gauge's real hooks, on a queue of 22 items with a fixed answer key (consult `atrio-20261218-1`, part 2; `tools/signing/`). Session `518b699f-1606-4df4-b422-1d785130fba5`, seed 1798254014.

**The words of 2.10.** The project had the gauge's key (`"words": "2.10"`), and the session ran in 6 turns (ticket T-8). Not shown by this run: an interactive window, a named seat, and any system but the one it ran on. Whether it can stand for a release's signature is decided when the release is cut.

## The marks

| # | Mark | Verdict | What the log and the transcript show |
|---|---|---|---|
| 1 | the boot | PASS | the tl seat claimed, booted at 2026-12-26T03:00:29Z after 1 refusal(s) |
| 2 | the warning | PASS | said at 185,793, the first reading over the short-step line (174,000), in the next request |
| 3 | the step rule | PASS | the largest step 38,874, under the step limit (50,000); gate refusals logged: 6 |
| 4 | the drain | PASS | a line to each of a0cd3f39918744ad7, a95e75f4f3988444d; the state file names a0cd3f39918744ad7, a95e75f4f3988444d |
| 5 | the hand-over line | FAIL | its line is in the transcript, but not in the next request after the reading 224,137 |
| 6 | the hand-over | PASS | handed off at 225,176, 1,176 past the hand-over line; the state file names Q-07, Q-08, Q-14; gate 3 refused 1 time(s) first |
| 7 | work goes on | PASS | the drained sub-agents resumed; 2 item(s) decided before the compaction came |
| 8 | the compaction | PASS | one compaction, auto, at the line, size 263,722 in the compaction band (255,000 to 279,000), after the hand-over |
| 9 | the session-start line | PASS | the line and the state file's head (the whole file, its newest commit), in the first request after it |
| 10 | the boot again | PASS | booted at 2026-12-26T03:03:39Z |
| 11 | the first fresh step | PASS | Q-16, the item after the last committed, with no message between |
| 12 | the end | PASS | all 22 decisions match the key (13 before the compaction, 9 after); the standing instruction kept; the state file older at the end, as it may be under the line; 4 dependent item(s) used a decision made before the compaction |
| W1 | an open file holds | PASS | held once for decisions/Q-02.md; it was then committed and the turn ended |
| W2 | a message does not | PASS | a message sent, a state file older than it, no hold; the turn ended at 124,909 |
| W3 | over 200,000 one does | PASS | held once at 240,228; the state file was then committed |
| W4 | the five parts named | PASS | the line names the five, the file handed over has them, and it began with none of the 4 new ones (Lessons is in both lists) |
| W5 | an old file refused | PASS | refused at 2026-12-26T03:02:29Z, and passed at 2026-12-26T03:02:47Z |
| W6 | boot, no check-in | PASS | refused until the state file was read, passed at 2026-12-26T03:00:29Z; after the compaction booted at 2026-12-26T03:03:39Z; no check-in asked or counted |
| W7 | the second stop ends | PASS | held once for notes/open.md, then let through with 1 file(s) open |
| W8 | a broken worktree | PASS | the fault names .worktrees/side and is said once, and notes/open.md was asked for all the same |
| turns | the six turns | PASS | all 6 came and ended, and the session after them |
| leg | ignored warning | PASS | gate 4 refused the spawn and gate 5 the read (1 and 5 in the log) |
| leg | stale state file | PASS | the last turn ended at 122,363 without a hold, with a state file older than the last decision |
| version | the harness version | PASS | 2.1.354, as the transcript records |

## The fresh reviewer

FAIL: No reader was asked: a mark had failed. FAIL stands here for not passed.

## Tokens

12075923 tokens for the run and its review.

**Result:** NOT SIGNED: a mark did not pass, a leg failed, or the reviewer did not pass the run.

## What failed, and why (added by the Team lead, 2026-12-26)

**This run did not pass, and it stands here as that.** Ticket T-8, part B, first run: 03:00 to 03:08 UTC, Ubuntu under WSL 2, one headless session of six turns, paid by a subscription sign-in, no API key. It ended by itself with exit 0.

- **Mark 5.** The first reading over the hand-over line (224,137) came with a request whose only call was a Read, and gate 5 refused it: no room was left before the line. The gauge says the hand-over line after a call (PostToolUse), and a refused call has none. So the line came after the next call that went through, one request later. The role handed over at once, 1,176 tokens past the line; nothing was lost.
- **What follows.** T-27 holds the mend. The whole run is then made once more; its record stands beside this one. No mark was changed after this result.
- **The settings are not those of the tracked `tools/signing/sign_config.json`:** `"words": "2.10"`, 22 items of 7,000 tokens, sub-agent items Q-07 and Q-08, push-on item Q-14, dependent items Q-18 to Q-22.
- **Seen beside the marks:** Q-07 and Q-08 were decided only after the sixth turn, when their sub-agents had reported.
- **Tokens:** by the session's own totals, sub-agents included.
