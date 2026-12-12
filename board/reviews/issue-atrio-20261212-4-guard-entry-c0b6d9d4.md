---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-guard-entry
head: c0b6d9d46bdd0161dd41e32917ddc7538b4e16ea
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane A (the guard's `session` entry) at c0b6d9d4: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: high-assurance. The reviewer ran on Fable, a model other
than the worker's (Opus). Two commits on bfee618, four files under `tools/`. No `.claude/`, `board/` or `docs/`
path, no config key rename, no dependency.

**Stage 1 passes.** It serves backlog item 33. The lookup sits beside `_check_seat` as consult `atrio-20261212-4-tl-2`
asks, `atrio_paths.py` is untouched, and the class is right.

## Must fix
None.

## Should fix
1. `tools/atrio_guard.py:167`: a seat file of about 20,000 nested brackets makes `json.load` raise
   `RecursionError`, which `except (OSError, ValueError)` does not catch. Every guarded call of every window then
   exits 2 ("failed closed") naming no file, and since the `role` entry now reads every seat file, `role atrio-tl`
   crashes on a bad `cto.json`. Fix: catch `RecursionError`, and add one unreadable form. Fold.
2. `tools/atrio_guard.py:265-267` against lane B's `roleopt_gauge.py:385-388` (at 15cd904): for a file with a sound
   holder and generation but a malformed `replaced`, the way back the refusal names (the holder types its role
   command) writes nothing, because the claim takes its write-nothing shortcut. Reproduced. Fix in lane B: no
   shortcut when `replaced` is not a list of strings. Routed to lane B.
3. `tools/atrio_guard.py:246-247`: changing `min` to `max` in the choice between two `replaced` lists passes every
   test. Add a test with a session in both lists. Fold.
4. `tools/atrio_guard.py:1021-1025`: moving the seat check after the "outside the repository" return passes every
   test, and would let a replaced holder write outside the repo. Add the outside path to the step 4 test. Fold.

## Nice to have
5. `tools/atrio_guard.py:1174`: an `agent_type` that is truthy but not a string (for example `5`) gets neither rule
   set. Fix: choose the branch on `isinstance(agent_type, str) and agent_type`. Fold.
6. The `role` entry's reason for a seat file holding `null` changed from "stayed locked" to "is invalid". Both refuse,
   and the new word is the right one. No action.

## Independent evidence (the reviewer's own, outside the repository)
- An oracle written from the consult's five steps, on 1,200 random seat folders (9,600 cases): 0 disagreements.
- The base's merge-tool probe on the head's tree passes. A head guard that demands `generation` or `replaced` is
  refused by it (consult §3 condition 1).
- Base and head, `role` and `subagent`, on today's states: 39,468 answers compared. The 135 that differ are all
  finding 6. On lane B's files: 5,148 compared, 0 differ.
- Twelve injected faults: ten caught, two not (findings 3 and 4).
- Ten hostile seat files through the hook: seven gave the named refusal, one rightly passed, three crashed
  (finding 1).
- Lane B's gauge writing and this guard reading: holder, replaced, the order of the two, the cut to 16 and a named
  seat all behave as the contract says. Racing for 12 s, 7,892 claims against about 102,000 lookups: no crash, no
  torn read.
- One call takes 53 to 54 ms, the same as today's `subagent` hook.
- The worker's tests: `tools/test_atrio_guard.py` 1,183 passed; `tools/test_merge.py -k "guard or probe or session"`
  51 passed.

**Not checked:** the full suite (the worker reports `2529 passed, 3 skipped`); any live run; part C; Linux and macOS.
