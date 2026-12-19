---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-marksfix
head: 67c44e6289865ccf3dfd16a0231dc6f38cc21148
stage: 2
verdict: FAIL
must_fix: ["M1: mark 11's message scan still runs to the first queue Read, so a message after a decision made without a re-read fails the mark"]
---
# Review: issue/atrio-20261216-2-marksfix at 67c44e62

Lane MarksFix of v2.7 (`/cto/81` b, `/cto/82` ii), fast class: the marks checker's crash on a log event without gauge
lines, mark 11 by the first decision after the compaction, and mark 5's one reading of lag. A fresh Opus reviewer read
the head in a detached worktree (base 12db159).

**Stage 1 (value and placement): pass.** A narrow fix to the checker's own rules, in the shared check. The lag model
matches the lane's diagnosis (the lane line at 08:59 UTC).

## Must fix
- **M1** (`tools/signing/sign_marks.py:960-963` with `:974-978`): in the no-re-read case the scan for an outside
  message still runs until the first queue-file Read after the compaction; the decision rule does not move that stop.
  Reproduced: `no_reread` with one message after the decision commit and before the next Read gives
  "FAIL a message came after the compaction before the first fresh step"; the same message in the re-read run passes.
  Fix: stop the scan at the first step, whichever comes first: the first queue Read, or the first entry past the first
  decision's time (with `SLACK_S`); add a test with a message after a no-re-read decision.

## Should fix
- **S1** (`sign_marks.py:976`): the decision rule does not skip items left open before the compaction, while the Read
  rule does (`:969`): a run that first closes an earlier gap fails falsely. Fix: `and i not in opened` in the `later`
  filter.

## Nice
- **N1** (`sign_marks.py:628-629`): when the lag was used and the line was still late, the message names `first`, not
  the reading the allowance matched.

## Evidence
- Signing tests on the head: 174 passed.
- Mutation: with the three fixes taken out, exactly the three new tests fail (3 failed, 171 passed).
- `wrong_first_step` still tests a real skip; the lag tests keep both limits (two readings late fails; mark 2 keeps
  none). No governing or CEO-gated path; no machine path or personal data.
- Not checked by the reviewer: the branch's tool on the real signing run (the TL's run: 11 PASS, 2 FAIL, both gate 1's).
