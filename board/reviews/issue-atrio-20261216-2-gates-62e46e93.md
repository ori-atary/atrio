---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gates
head: 62e46e935e1a21c527930cd64ec931a437162ef8
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-gates at 62e46e93 (delta from e87ad4d2)

Lane Gates of v2.7 (item 114), high-assurance: a delta review (Fable) of fix round 2, one commit on e87ad4d2 (whose
second top-tier review passed, record `issue-atrio-20261216-2-gates-e87ad4d2.md`), held to that review's should-fix 1
to 4, the Architect's `atrio-20261218-1/architect/9` and architecture rule 4. Recorded by the TL from the
reviewer's own result.

**Verdict: PASS-WITH-MINORS.** No must-fix; two should-fix, five nice.

## What the delta does
- **S1:** the gauge holds a compaction by exit 75 instead of 3; `SKILL.md`'s PreCompact line, the docstring and
  `hooks` follow.
- **S2:** gate 1 keeps the time of the record it blocked for (`blocked_for`); a later stop with that record still
  open, or any stop under `stop_hook_active`, ends the turn and logs a `gate miss`, which `check` prints.
- **S3:** gate 2 no longer clears its hold count at a miss; every later try of the cycle passes and is logged.
- **S4:** a negative test for gate 4's boot hold.
- **Past the brief, in scope:** `hooks` reports a PreCompact entry that maps another number as one that cannot hold.
  Without it, an entry mapping 3 would be called "present" while the gauge counts holds that never happen.

## Stage 1: pass
Three files under `skills/compaction-roleopt/`; no governing path, no new dependency; nothing outside S1 to S4 but
the `hooks` check and the `check` text S2 needs.

## Must fix
None.

## Should fix
1. **A `gate miss` is logged for a stop that was blocked** (`roleopt_gauge.py:1173-1175`; new in this delta). With
   the boot gate on, booting, one write of a project file and four stops without the flag, all four stops are
   blocked for the boot, yet three misses are logged, and `check` reports let-throughs that did not happen. Smallest
   fix: log the miss only when nothing else blocks (`if (again or blocked) and not why:`), with a test. Nothing is
   affected while `boot_gate` is off.
2. **Gate 1's boot reason still rests on `stop_hook_active` alone** (`:1164-1167`; already so at e87ad4d2). With the
   boot gate on and booting, six stops without the flag give six blocks; the docstring (`:1184-1187`, "so it never
   loops") and the block text (`:1208`) are not true there. Smallest fix: block once per boot and log the
   let-through; or settle it with the live boot check, before any project sets `boot_gate`. It is still cleared by
   its act (`booted`).

## Nice to have
3. Stale block text at `:1208`: "said once for this stop" is now once per record.
4. The dead call `say_later(st, log_event(..., say=False))` copied to `:1174` (still at `:1225`).
5. `hooks` accepts one spelling of the hold (`:2351-2352`); naming the number in its message would cover other
   spellings and a wrong number.
6. The reason for 75 can now be the measured one (`:246-253`, `SKILL.md:53-55`); a row in `docs/harness-facts.md`
   would keep it.
7. `handed-off`'s clear of the hold count (`:1894`) is not pinned by a test (equivalent in effect today).

## Can a Windows status reach the entry as 75?
Measured through `SKILL.md`'s PreCompact line in Git Bash 5.2.37 (msys), with a script in the gauge's place that
exits by `os._exit(<code>)` (a plain exit; nothing aborted):
- A status of 0xC0000000 or above arrives as 127 or as 128 plus a signal, never as its low byte: 0xC000014B
  (STATUS_PIPE_BROKEN) arrives as 127, 0xC0000005 as 139. The entry leaves with 1.
- A status below 0xC0000000 arrives as its low byte (331, 0x8007004B and similar arrive as 75). None was found that
  Windows, the C runtime or Python gives by itself: Win32 errors 73 to 79 are unassigned, and the C runtime has no
  errno 75.
- No number is unreachable this way; 75 sits in the cleanest group (73 to 79). A status whose low byte is 0 reads as
  success, which can only let a compaction through.

## Evidence the reviewer ran
- **Targeted tests in a clone at the head:** 486 passed. In an export without history, 466 passed and 20 skipped
  (the differential tests).
- **New tests against e87ad4d2's gauge:** 8 failed, 48 passed. The gate 1 tests fail for S2's reason. The S3 test
  fails on the old clear put back. The S4 test passes there, as a negative test should, and fails on m29.
- **Mutations:** 19 run, 18 killed; the survivor is nice 7.
- **Own scenarios from the record and rule 4:** 43 run, 40 pass. Two failures are should-fix 1 and 2. The third was
  the reviewer's own wrong expectation: gate 2 holds with an unwritable log, since its bound lives in the state file.
- **Fails open:** through the real entry line, every fault tried leaves 0 or 1, never 2: a missing script or
  interpreter, a state file or config that is not JSON, a hold count that is text, stdin that is not JSON. In gate
  1, broken fields give at most one block, and a miss that cannot be logged still lets the turn end.
- **Every refusal names its act.** The four limits held.
- **Hygiene:** no personal data, machine path or secret. `git diff --check` is clean and the added lines are ASCII.

**Not checked:** a live window (the Stop block, `stop_hook_active` outside print mode, the exit-2 hold, a real
compaction after a let-through); the full suite; non-Windows shells; `SKILL.md` against Lane Cycle-Text's text.
