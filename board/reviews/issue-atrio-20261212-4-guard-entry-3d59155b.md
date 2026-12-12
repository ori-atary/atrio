---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-guard-entry
head: 3d59155b918a2fb0860a3ae3d36479a2da05cb80
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane A (the guard's `session` entry) at 3d59155b, round 2: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. The reviewer ran on Fable, a model other than the worker's (Opus).
Class: high-assurance. The delta `c0b6d9d4..3d59155b` was read: 6b90105 (round 1's folds) and 3d59155 (the
governing test accepts the `session` line).

**Stage 1 passes.** With the `session` line in the settings file, round 1's head fails the governing test, and this
head passes all 392.

## Round 1's findings at this head
- Should 1 (RecursionError): folded, `tools/atrio_guard.py:167`.
- Should 2: routed to lane B.
- Should 3: folded, `tools/test_atrio_guard.py:1645`. Should 4: folded, `:1630`.
- Nice 5: folded, `tools/atrio_guard.py:1174-1175`; it opens the corner in Nice 3 below. Nice 6: no action.

## Must fix
None.

## Should fix
1. `tools/test_atrio_guard.py:1565`, `:1572`: the nested-file tests use 20,000 levels. On Python 3.14 the depth at
   which the JSON reader raises follows the thread's stack (16,913 here; 23,609 at 4 MB; 47,439 at 8 MB). On a
   larger stack the file parses, and both tests fail for a reason that is not the guard. Fix: a depth no stack takes
   (for example 1,000,000), or make `json.load` raise in the test. Follow-up lane A2.
2. `tools/test_atrio_governing.py:159-161`: dropping the `subagent` form once part C is live is recorded only in a
   comment. Fix: a backlog line. Filed for the CTO.

## Nice to have
3. `tools/atrio_guard.py:1174-1178`: an `agent_type` that is truthy but not text, with a `CLAUDE_PROJECT_DIR` that is
   not a main checkout, now passes where the `subagent` entry refused ("is not the main checkout"). No real call has
   this shape. Fix: `if agent: _check_root(root)` before `session_decide` (tried: 0 looser cases, 1,191 tests pass).
   Follow-up lane A2.
4. `tools/test_atrio_governing.py:166`, `:170`, `:182-190`: no wrong matcher, `type`, `shell` or `onFailure` in the
   negative table. Two rows. Follow-up lane A2.
5. `tools/test_atrio_governing.py:201`: a near-copy of the hook line. Follow-up lane A2.

## Independent evidence (the reviewer's own, outside the repository)
- The governing test accepts nothing but the two lines: 71 wrong lines and 26 wrong shapes, 0 accepted.
- Part C simulated: round 1's head goes red (1 failed), this head stays green (392 passed).
- Injected faults: 8 of 10 caught in the settings check (the 2 missed are Nice 4), 7 of 7 in the guard.
- `agent_type` differential, base `subagent` against head `session`, 13,056 cases: a named sub-agent shows 0
  differences beyond the entry name. The 890 looser cases are all the corner in Nice 3.
- Nested seat files through the hook line, up to 5,000,000 brackets: 42 of 42 as required. A plain window and a
  replaced TL get the named refusal, a sound holder keeps working, 0.10 to 0.14 s a call.
- Merge tool probes: the base's probe passes on the head tree; the head's probe passes with the `session` line (22
  calls).
- The worker's tests: 1,191 / 392 / 51 passed. A trial merge into `main` is clean.

**Not checked:** the full suite (the worker reports `2538 passed, 3 skipped`), any live run, Linux, macOS, Python 3.13.
