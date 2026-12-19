---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-cigate1
head: b406dac3d1da39f73906012b10da00c8b19e7403
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261219-1-cigate1 at b406dac3

One fresh Opus reviewer, given the branch, the head, the public run's failure and the lane's acceptance (the test
passes in CI for the right reason; the gate's meaning unchanged unless the gate is wrong). Read from exports outside
the repository, removed after.

**What the change does:** in `test_a_decision_committed_after_a_state_only_commit_still_counts` the state file's last
write is set to `when - 5` before Stop; the gauge is unchanged.

**Must fix**
1. The test hides a real gate defect (`skills/compaction-roleopt/roleopt_gauge.py:1302`, `:1313`; the test at
   `skills/compaction-roleopt/test_roleopt_gate1_shell.py:240-246`). `shell_record` sets the record's time to
   `max(ct, start)`, the commit time cut to the second, or the pre-tool time, which is always before any state write in
   that call. When a role commits `board/state/tl.md` and then a decision in one quick call, in the same second, the
   record is not later than the state file's write, and gate 1 lets the turn end with a state file older than the
   decision: the case the docstring says is caught, on any machine. On the base too; `now + 1` partly hid it, the
   backdating hides it fully. Evidence: real commit times, state then decision in one call, 6 runs at the head: 5
   failed (e.g. record 1797712858.714 against the state file's write 1797712858.751). Fix: in the gate, when the walk
   returns a counting commit and the working-tree state file still matches HEAD's copy, the state file cannot cover
   that commit: time the record at the post-tool time. Then the test with real commit times, no backdating, and a
   slow-runner variant.

**Should fix**
2. `test_roleopt_gate1_shell.py:243-244` and the commit message call the slow-runner result correct behaviour; it is
   finding 1. Change the wording with the fix.

**Nice**
3. `test_roleopt_gate1_shell.py:240`: `int(time.time()) + 1` gives a margin of 0 to 1 s; a very slow process start
   would make `rec()` None. Finding 1's rewrite removes it.

**Siblings:** M1, M3, G1, `fresh()` and the deliberate backdating in `test_roleopt_gates.py` are not timing-sensitive.

**Evidence:** the brief's tests at the head 56 passed; the stated cause reproduced at the base with a 1.2 s delay
(1 failed); the real case at the head 5 of 6 failed. No personal data, machine path, secret, dependency or governing
path. Not checked: a CI run of the head; `test_roleopt_gates_phase2.py`'s gate-1 tests; Linux file-time resolution.
