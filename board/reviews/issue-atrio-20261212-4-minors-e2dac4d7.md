---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-minors
head: e2dac4d7daac82c86ab1dde72d33ac550f49baf1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane A2/B2 (the minors of lanes A and B) at e2dac4d7: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result (Fable, a model other than the worker's). Class: fast. One commit on
5c24ec6, four files: `tools/atrio_guard.py` (+2), `tools/test_atrio_guard.py`, `tools/test_atrio_governing.py`,
`skills/compaction-roleopt/test_roleopt_seats.py`. A trial merge into `main` at c55b2fd is clean.

**Stage 1 passes:** every item comes from a review record, and nothing else is added. The one production line can only
add a refusal.

## The items
- Guard-entry Should 1 (depth): done, `tools/test_atrio_guard.py:1565`, `:1572`.
- Guard-entry Nice 3 (root check for a truthy non-text `agent_type`): done, `tools/atrio_guard.py:1177-1178`.
- Guard-entry Nice 4 (negative rows): done, five rows, `tools/test_atrio_governing.py:193-206`.
- Guard-entry Nice 5 (near-copy): done, `:217`, byte for byte the old line.
- Gauge-seats Nice 1 (silent fallback): done as its fix text asks, `test_roleopt_seats.py:437-438`, `:452`. Nice 1
  below remains.
- Gauge-seats Nice 2 (comment): done, `:103`.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `skills/compaction-roleopt/test_roleopt_seats.py:438`: when the guard imports but has lost `_read_seat`, the test
   still falls back silently to the copied rule. All 60 seat tests passed with `_read_seat` renamed. Fix:
   `return mod._read_seat`. Filed for the CTO's backlog: low cost, because the guard's own tests still cover the
   reader.

## Independent evidence (the reviewer's own, outside the repository)
- A differential of the guard: 84,456 calls through base and head (23 `agent_type` values, 12 roots, 6 sessions,
  17 calls).
  - Only the `session` entry with a truthy non-text `agent_type` on a non-main root changes. Of those, 5,340 go from
    allow to the root refusal, and 750 were already refused and now name the root.
  - The `role` and `subagent` entries: 0 differences.
  - Named sub-agents: 6,120 cases, 0 differences. Main windows: 9,792 cases, 0. Non-text on a main root: 0.
  - No crash.
- Injected faults:
  - in the guard: 4, 5 and 2 tests fail for three faults;
  - in the settings check: each of four dropped checks fails a new row (the base catches none).
- Seat test: a guard that fails to import now fails 7 tests (the base passed silently), and the copied rule returns
  `False` on a deep file (the base raised).
- Targeted tests at the head: 1,652 passed.

**Not checked:** the full suite (the worker reports `2675 passed, 3 skipped`; the merge tool runs it), any live run,
Linux, macOS, other Python versions.
