---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-gauge-seats
head: 36f2557ac6393a2723d21a6dace76a052954468a
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane B (the gauge's seats) at 36f2557a, round 3: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: high-assurance. The delta `15cd9042..36f2557a` was read:
2210599 (the mend of a malformed `replaced` on the holder's re-claim; a refusal takes no role) and 36f2557 (the
docstring). Only `roleopt_gauge.py` and its tests change.

**Stage 1 passes.**

## The two items
- Lane A's review Should 2 (the shortcut on a malformed `replaced`): **folded**, except for the deep form (Should 1
  below). 17 malformed forms x 6 generation variants x 4 seats against lane A's real reader at 3d59155b. In every
  case, the command lane A's refusal names leaves a file the reader reads as sound, with the holder as holder.
- Round 2's Nice 1 (a refused claim takes the role): **folded**, `:432`, `:438`, `:445`, `:536`.

## Must fix
None.

## Should fix
1. `roleopt_gauge.py:72`: `read_json` catches `(OSError, ValueError)` but not `RecursionError`. A seat file whose
   `replaced` is about 20,000 nested brackets makes the holder's claim fail. Because `seats_held` reads every seat
   file, a deep `cto.json` also fails every other claim, and `seats` stops. Lane A's reader calls that file
   unreadable and names the claim as the way back, so with the `session` entry live every window without a sound seat
   is refused and the way back does not work. Only a hand-made file causes it. Fix: catch `RecursionError` at :72
   and add the deep form to `test_corrupt_file_repaired`. Fold before the merge.

## Nice to have
1. `test_roleopt_seats.py:423-433`: the mend test checks against a copy of lane A's rule. Once both lanes are on
   `main`, load `tools/atrio_guard.py` when it is present, keeping the copy as the fallback.
2. `docs/consults/atrio-20261212-4-tl-2.md` §2 says a re-claim writes nothing; the holder's claim now writes when
   `replaced` is malformed. A forward line for the Architect.

## Independent evidence (the reviewer's own, outside the repository)
- E1: the head's gauge against lane A's real reader (an export at 3d59155b, imported): 3,782 of 3,787 checks pass
  over 408 malformed files.
  - Before the command, the real `seat_lookup` refuses and the real `session` entry denies with "cannot be read".
  - The gauge runs that very command.
  - After it, the file reads as sound, the holder is placed as holder, the generation and old string ids are kept,
    and a second command writes nothing.
  - The 5 failures are all the deep form.
- E2, a race with an injected malformed file: 12 rounds of the holder's mend against another session's claim, with two
  reader threads running throughout. No torn or unreadable read, no leftover `.tmp`, and a sound final file in the
  right order.
- E3: eight mutations of the delta, all caught by the lane's tests. The lane's tests: `195 passed, 10 skipped` in an
  export.

**Not checked:** the live harness (SessionStart `resume`), the full suite, the non-Windows lock branch, lane A after
3d59155b.
