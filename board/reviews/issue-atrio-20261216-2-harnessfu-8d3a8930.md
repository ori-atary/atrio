---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harnessfu
head: 8d3a8930f07e1a03778687a8d70c0a403111ef43
stage: 2
verdict: FAIL
must_fix:
  - "A1: mark 9 fails the gauge's correct cut when the head holds a ] (head_fault takes the first read-on pointer, cut_fault measures to the first ])"
  - "A2: gate 1 after a peer's message passes for a turn a task notice or a typed command started (turn_origin crosses turn ends)"
  - "B1: the fixture's boot cannot end on a machine with an installation profile (the role's booted looks at the machine's profile; the hooks log the fixture's)"
ceo_only: []
---
# Review: issue/atrio-20261216-2-harnessfu at 8d3a8930

Lane HarnessFU of v2.7, code class. The review was split by part, as `/cto/71` asks: two fresh Fable reviewers,
each capped near 150k context.
- **Part A:** `sign_marks.py`, `test_signing_marks.py`, `test_signing_tables.py`.
- **Part B:** `signing_scenario.py`, `sign_fixture.py`, `sign_workload.py`, `sign_config.json`, `test_signing_build.py`.

The TL recorded both from the reviewers' own results.

**Verdict: FAIL** (part A FAIL, part B FAIL).
- **Tests:** 176 passed in both parts' targeted runs.
- **Paths:** the lane touches `tools/signing/**` only. There is no governing path and no personal data.

## Must fix
- **A1. Mark 9 fails the gauge's own correct cut when the head holds a `]`** (`sign_marks.py:841`, `:857-859`).
  - `head_fault` takes the first "read on from line N+1", which is the gauge's top line, not the closing pointer.
    `cut_fault` then measures to the first `]` after it.
  - `head_cut_budget` with `[v2]` in line 1 gives a FAIL.
  - The Architect's real cut gives "the text used -1 of 8500", because a resume's text came first.
  - Fix:
    - Find the closing pointer as the gauge writes it: the last one after the session-start line. Measure to its own
      `]`.
    - Fold in nice 1, the off-by-one after a blank line.
    - Add a fixture line holding a `]`.
- **A2. "Gate 1 after a peer's message" passes for a turn no peer started** (`sign_marks.py:350-360`, `turn_origin`).
  - It walks back across turn ends, past task notices and typed commands, to an older peer message.
  - Fix: stop at the turn's first prompt, and return its kind only when it is human or peer. Keep a peer message
    queued during the turn.
  - Tests: a task notice, a typed command, and the queued peer form.
- **B1. The fixture's boot can never end on a machine that has an installation profile** (`sign_workload.py:303`,
  `sign_fixture.py:118-121`, `sign_config.json:19`).
  - The hooks run the gauge with the fixture's config folder. The skill's `booted` command runs without it, so gate 6
    asks for a read of the machine's profile, while the hooks log only reads of the fixture's.
  - Reproduced with the built fixture's hooks and the skill's own command.
  - The session-start line's `booted` after the compaction has the same problem (mark 10).
  - Fix:
    - Give the skill's `booted` the fixture's profile folder, as `hook_command` does.
    - Add a boot step that reads the fixture's profile.
    - Add a test that runs the built skill's `booted` through Git Bash after the hook-logged reads.

## Should fix
- **A-S1. The window's version mark fails any window that lived through an extension update** (`sign_marks.py:326-333`,
  `:1060-1061`, `:1117`). Take the versions of the entries judged.
- **A-S2. The tables test misses a reworded hand-over text or gate 1 record reason**, because `_texts` reads docstrings
  (`test_signing_tables.py:84-102`). Leave docstrings out.
- **A-S3. The stale-state leg counts a gate 1 boot block** (`sign_marks.py:1025`). Count only the blocks that carry the
  record marker.
- **B-S1. Gate 2 is off in the fixture** (`sign_config.json:22`, `sign_fixture.py:118-121`). The PreCompact entry lacks
  `--may-hold` and the exit map. Write it as the skill does, and test that the gauge's `hooks` on the built fixture
  exits 0.
- **B-S2. The scenario writes gate 2's let-through before the `compaction` event; the gauge writes it after**
  (`signing_scenario.py:284-285`). Emit it after, and let mark 8 search up to the session-start (part A's nice 2).
- **B-S3. Mark 1's "gate 1 let a turn end before booted passed" has no test** (`sign_marks.py:577-578`). Add a scenario
  switch and one row.

## Nice to have
- **A-N1:** folded into A1.
- **A-N2:** folded into B-S2.
- **A-N3:** `'gate 1 let through'` is read by no mark. Drop it, or use it in the stale-state leg.
- **B-N1:** the scenario's `booted` carries `boot_gate`, which the gauge's `booted` does not write.
- **B-N2:** `test_signing_build.py:160` should read the built `roleopt.json`.

## The worker's open note (judged by part B; the TL's rehearsal)
- **`push_on_item`:** set it again. Gate 5's window is now about 194,600 to 224,000. Q-15 is the first guess.
- **`appendix_tokens`:** bounded by the Read tool's 25,000 cap, so 22,000 can stay.
- **`subagent_items`:** also missing from the note. They must spawn before the short-step line, now 174,000.

**Not checked:** anything live, and the full suite.
