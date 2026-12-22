---
brief: atrio-20261222-12
branch: issue/atrio-20261222-12-namedtests
head: 3cba2b64a9b7362ff1de641985a70227c27b99cc
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261222-12-namedtests at 3cba2b64

A fresh Opus 5.6 agent, high effort, about 79k tokens of context, no compaction. Class: fast, tests only.

**What this change does.** Two tests refused the values that section 7 of `skills/atrio/SKILL.md` writes into this
repository's settings. They now accept those values as well as today's. No setting changes.

**Stage 1: pass.** Needed: both old tests fail on the planned settings. **Contract:** ensures 1 to 4 are met; no governing or
CEO-gated path in the diff.

**Must fix:** none.

**Should fix**
1. `skills/compaction-roleopt/test_roleopt_named_seats.py:83-86`, `tools/test_atrio_governing.py:364-368`: a half-applied
   section 7 now passes both tests and failed before. With `roleopt.json` as after section 7 and `atrio.json` still listing
   `board/state/tl.md`, the guard refuses a named Team Lead its own state file (shown on the real gauge and guard code). Fix:
   where the role is named, also assert that `board/state/{seat}.md` is in its `write_allowlist`.

**Nice to have**
1. `test_roleopt_named_seats.py:86`: the `state_file` check takes a wrong path with `{seat}` in it, and `null` ends in a bare
   `TypeError`; assert the exact value.
2. Line 84: `"named": "yes"` passes, though the gauge takes only `true`.
3. The messages do not name the file to mend.

**Ran:** today's settings: 11 selected governing tests, 90 named-seat tests, all passed; the planned settings: the same, and 1
and 6 more; 22 settings through the old and the new tests. No other test was found that refuses section 7's values.
**Assumed:** the two planned settings files are what the CEO's window will write.
**Not checked:** the rest of `test_atrio_governing.py`; `test_atrio_check.py`, `test_merge.py` and the guard's test files by
running; the whole suite and CI on this head; a live named window.
