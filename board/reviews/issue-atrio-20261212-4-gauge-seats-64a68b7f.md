---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-gauge-seats
head: 64a68b7f6932bc3c01fa384aca5c62c0f3701bd5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane B (the gauge's seats) at 64a68b7f, round 4: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: high-assurance. The delta `36f2557a..64a68b7f` was read:
4aa68ff (`RecursionError` in `read_json`; the mend test uses the guard's real reader when present) and 64a68b7 (the
deep test file at 1,000,000 levels). Only `roleopt_gauge.py:72` and the seat tests change.

**Stage 1 passes:** the fix is in the one shared reader, so the root cause is fixed once.

## Round 3's items
- Should 1 (`RecursionError` in `read_json`): folded, `roleopt_gauge.py:72`, tests `test_roleopt_seats.py:103-107`,
  `:509-518`. It covers `seats_held`, `seat_holder` and `claim_seat`.
- Nice 1 (the guard's real reader): folded, `test_roleopt_seats.py:426-457`. The test takes the real path when lane
  A's guard is present (E1, E2).
- Nice 2 (the consult's forward line): on `main` at f90b273.

## Must fix
None.

## Should fix
None.

## Nice to have
1. `test_roleopt_seats.py:438`, `:453`: the fallback to the copied rule is silent when `tools/atrio_guard.py` fails to
   import or loses `_read_seat`. The copy also lacks `RecursionError`. Fix: let import errors raise when the guard
   defines `_read_seat`, and add `RecursionError` to the copy. Goes to the follow-up lane A2/B2.
2. `test_roleopt_seats.py:103`: "deeper than any thread's stack" is not true. At 200 MB and 255 MB stacks the file
   parses, which is harmless because a parsed array reads the same. The commit message of 64a68b7 also overstates.
   Fix: reword the comment. Goes to A2/B2.
3. `roleopt_gauge.py:138`, `:226` (already on `main`): two other JSON reads catch only `ValueError`. A deeply nested
   profile block or transcript line gives a gauge fault line instead of a skip. Filed for the CTO's backlog.

## Independent evidence (the reviewer's own, outside the repository)
- E1: lane B's head with lane A's `tools/` (3d59155b) in one tree: 197 passed, 10 skipped. `guard_reads_sound` calls
  lane A's `_read_seat` 4 of 4 times. Without lane A it falls back as designed.
- E2: two injected faults. A `_read_seat` that refuses sound files fails 7 mend tests; removing the `RecursionError`
  catch fails both deep tests.
- E3, from consult §2, against lane A's real reader: four deep forms, 56 of 56 checks pass.
  - A deep `cto.json` refuses an unplaced window.
  - It blocks no other claim, and `seats` lists it as unreadable.
  - A claim repairs it.
  - No `.tmp` file is left.
  - With the catch removed, the architect claim breaks.
- E4: json gives up at about 16,900 levels on the main thread. 1,000,000 levels raises at 128 MB and parses at 200 MB.

**Not checked:** the full suite (the worker's run at 4aa68ff gave `2516 passed, 3 skipped`; the merge tool runs it),
the live harness, the non-Windows lock branch, Linux stack limits.
