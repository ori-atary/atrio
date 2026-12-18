---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gates
head: e87ad4d2d59430c47ea82432524c4ff31444f221
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-gates at e87ad4d2

Lane Gates of v2.7 (item 114), high-assurance: the second top-tier review (Fable), whole branch, held to the four
limits of architecture rule 4. The branch is 8 commits, no merge commit, on base 95b35af. It was read from a clone
and an export outside the repository. Recorded by the TL from the reviewer's own result.

**Verdict: PASS-WITH-MINORS.** No must-fix; four should-fix, five nice.

## What the change does
- **Gate 1 (Stop hook):** blocks a turn's end once when the state file is older than the turn's newest record (a
  sent message, a spawn, a write of a project file).
- **Gate 2 (`pre-compact --may-hold`):** holds an automatic compaction during a turn, past the short-step line and
  before `handed-off`, by exit 3, which the entry maps to exit 2. After 10 holds it lets the compaction through and
  logs a miss.
- **Gate 3 (`handed-off`):** refuses a state file that is missing, older than the line, without its headings, far
  over its cap, or not committed.
- **Gate 4 (pre-tool, agent tool):** refuses a TL's spawn from the short-step line to `handed-off`; another seat's
  spawn while its state file is older than the line; and any spawn while booting with the boot gate on.
- **Gate 5 (pre-tool, read tool):** refuses a Read larger than the room left before the hand-over line.
- **Gate 6 (`booted`):** ends a boot only when the records show its steps. A log that cannot answer is a fault that
  passes. The check-in is asked once.
- **Also:** the step limit measured after the fact; the session-start text within 9,000 characters; the CEO's names
  in the printed lines; a `hooks` verify; the seven entries in `skills/compaction-roleopt/SKILL.md` §2; and the
  gauge's copy of the shared git rule with its equality test.

## Stage 1, value and placement: pass
- **A project without the keys is unchanged:** every gate passes silently for a role with no `state_file` or
  `boot_gate`.
- **No hook is near the 15 s limit:**
  - Stop and pre-tool each take 0.09 s.
  - Gate 5's worst case is 0.88 s.
  - A lock left by a killed hook costs 2.6 s, for at most 30 s.
  - Sixteen hooks at once all exit 0. No git runs in any hook.
- **Every refusal names its act, and that act clears it.**
- **Costs by design, for the role-skill text:**
  - A turn that writes the state file and then sends its report is blocked once, so a role writes its state file
    last.
  - Every Read in an adopting project starts one more interpreter, about 0.09 s.
- **No governing path:** the diff touches `skills/compaction-roleopt/` and `tools/test_git_env.py` only.

## The first review's findings (`issue-atrio-20261216-2-gates-597d0297.md`)
- **M1:** fixed and reproduced. Gate 6 with an unwritable or missing log fails open. Mutations m08, m09, m10 and
  m12 are killed.
- **S1:** fixed per `-18-1/architect/7`:
  - The profile is read only where it exists.
  - The check-in is refused once per boot, then left as a note with the count.
- **S2-S5 and N7-N11:** fixed; their mutations are killed.
- **S6:** rightly left to the TL. `boot_gate` defaults off, and nothing in the diff switches it on. The live boot
  and the harness-facts rows are still owed before any project sets the key.

## Must fix
None.

## Should fix
1. **The hold's exit number is the one a Windows interpreter abort also gives** (`roleopt_gauge.py:249`,
   `:2397-2399`, docstring `:74-76`, `SKILL.md:53-56`).
   - **How it fails:** an interpreter that dies of a fatal error before any gauge code runs exits 3. The entry maps
     that to exit 2, the harness's block. That hold is outside the 10-hold bound, and it applies to manual and idle
     compactions too.
   - **Likelihood:** no input to the gauge was found that causes it, so this is defence, not a live bug.
   - **Fix:** a hold number that neither Python nor the C runtime exits with on its own. Fold it before any
     project's entry is written.
2. **Gate 1's one block per stop rests only on the harness's `stop_hook_active`** (`:1184-1192`).
   - **How it fails:** four stops without the flag give four blocks. `docs/harness-facts.md` has the flag seen in
     print mode only. Where it is missing, a role that answers the block without a write could be blocked without
     end.
   - **Fix:** never block twice for the same record. Close it as a let-through, with a test.
3. **Gate 2's bound starts again after a miss** (`:1208-1211`): after a let-through the next try is "hold 1 of 10"
   again. The fix is not to clear `holds` at the miss.
4. **A missing negative test for gate 4's boot hold** (`:1232`): mutation m29 (hold every booting window, gate on
   or off) survives. The fix is one test with a state file, the gate off and the window booting, where the spawn
   runs.

## Nice to have
5. Gate 5 sizes more than the Read tool returns. Cap the estimate at the tool's per-call limit once that is a row in
   `docs/harness-facts.md`.
6. Mutations m15 (`:1272`) and m13 (`:1042-1045`, shadowed by `log_fault_at`) survive.
7. A dead call at `:1210`: it passes `say_later` the result of `log_event(..., say=False)`, which is always empty.
8. A wrong gate number at `:1777`: a fault in the step measure is reported as gate 5's.
9. Stale wording: "the gauge, which only watches" (`:695-696`), and `status` printing "warning" (`:1993`).

## The four limits (architecture rule 4)
1. **Acts at tool level, never by reading a shell command: held.** The step measure reads git log file times only.
2. **Fails open on its own fault: held inside the gauge.** The one path outside the gauge is should-fix 1.
3. **Cleared by its act, or bounded: held,** with should-fix 2 and 3.
4. **Never decides who may write, spawn, message, merge or push: held.** No gate reads a seat's authority. Gate 4's
   TL case is the drain of the role's own cycle, and `handed-off` clears it. Sub-agents are never gated.

## Evidence the reviewer ran
- **Targeted tests in a clone:** 481 passed, including the differential tests, none skipped.
- **Mutations:** 38 run, 34 killed. m05 survives as an equivalent mutant; m13, m15 and m29 survive (above).
- **Own scenarios:** 74 written from the consult and rule 4, 0 FAIL. They drive the hooks as subprocesses and
  through the entries as `SKILL.md` gives them. `hooks` verify: all present.
- **Hygiene:** no personal data, machine path or secret; no new dependency; the git copy's equality test passes.

**Not checked:**
- a live window (the Stop block in the VS Code panel and after a peer-started turn; the exit-2 hold; the pre-tool
  deny);
- the full suite;
- non-Windows;
- this repository's `.claude/` entries;
- `SKILL.md` against Lane Cycle-Text's text.
