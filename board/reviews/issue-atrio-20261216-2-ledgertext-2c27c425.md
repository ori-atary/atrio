---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-ledgertext
head: 2c27c42518efeaf3d163f2e062023c23f702c0ab
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-ledgertext at 2c27c425

Lane LedgerText of v2.7, step 2 (`/cto/89`): the delta review over 88963c6..2c27c42 (step 1's record
`...-ledgertext-88963c66.md`). A fresh Opus reviewer read the head in an export.

**What it does:** mark 6 accepts a `handed-off` after the warning and before the line when no sub-agent runs at the
hand-over, and names it; an early hand-over before the warning or with a sub-agent running still fails; mark 5 is
unchanged and strict. `leg_stale` keeps only gate 1's record blocks at or after the last first-decision commit. The
prompt asks the role to keep working until the gauge says its hand-over line, and its last line no longer overrides a
gate. Step 1's minors are folded. The scenario gains `early_hand_over`, `drain_completes`, `mid_block`; the line is
not said after a hand-over, as in the real gauge (`roleopt_gauge.py:210`).

**Stage 1:** in scope of `/cto/89`; all five files in `tools/signing/`; no governing or CEO-gated path; clean.

## Requirements
- (a) met: early runs with the drain empty or complete pass mark 6; with agents running it fails; mark 5 fails with no
  line event in all three.
- (b) met: a block counts as the final stop's when no first-decision commit follows it (`>=`, the safe direction);
  the same-second edge cannot arise in practice (obeying a block and deciding another item takes a model turn).
- (c) met in the text, with the risk below.
- The scenario's old teeth hold: the default run's marks are identical; `double_block` still fails the leg.

## Must fix
None.

## Should fix
1. `tools/signing/sign_workload.py:301-302`: "first attempt to end" can be met by a mid-run stop (a role waiting for a
   sub-agent's notice), after which the DONE end is current and the leg returns NOT EXERCISED. Tie the line to the
   DONE end. **Taken before run 3** (a fix round), since a paid run with a leg known to be at risk is fixed first.
2. `tools/signing/sign_marks.py:735-736`: the "before the warning" FAIL branch has no test (checked by fault
   injection only). **Taken in the same fix round.**

## Nice
- `sign_marks.py:710`: mark 4's NOT EXERCISED text ("no sub-agent was running at the warning") contradicts mark 6's
  "with the drain complete" in one scenario; truer: "no sub-agent was still running when the drain began".
- The prompt's "hand over then, not before" and the gauge's drain text differ, by the ruling; mark 6 absorbs it.

## Evidence
- Signing tests on the head: 183 passed. Every mark printed per scenario; fault injections as listed.
- Not checked: a live role with the new prompt: the third signing run.
