---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-cycle-text
head: 30ca76a79f61c28029d1c0a55b713135f971c2ea
stage: 2
verdict: FAIL
must_fix: [M1 two sentences of STANDARD 8 still have a role wait for the compaction]
ceo_only: [S4 a new project's starting effective range]
---
# Review: issue/atrio-20261216-2-cycle-text at 30ca76a7

Lane Cycle-Text of v2.7 (items 114 and 124, governing text, CEO-gated): one fresh Fable reviewer, base a279338,
read from a `git archive` export. Recorded by the TL from the reviewer's own result.

**Verdict: FAIL** on one small must-fix.

**Stage 1, value and placement: pass.** The persistence paragraph is consult `atrio-20261218-4` part 4 word for word
(161 words, compared by script); §8 and `/compaction-roleopt` hold no percent; only the picked names are used ("the
warning" survives only as the gauge's event); no governing path, no new dependency.

**Must fix**
1. Two sentences still state the old drain, against the decision `2026-12-18-persistence-full-build-and-grant.md`
   point 3 (nobody waits for a compaction): `STANDARD.md:528` "After the boot, it resumes each ended sub-agent by its
   id" and `:534` "<role> handing over in place; back after the compaction". A TL that follows them holds its
   drained sub-agents until a compaction (the stall item 114 was opened on), and the signing run's mark 7 fails.
   Consult `atrio-20261218-1` direction (d) gives the new line: "handed over in place; working on". Fix both;
   `test_atrio_templates.py:928`, `:947` follow; add a pin for `:534`.

**Should fix**
1. §11: nothing describes a tool as live before it is merged and tested. About a dozen sentences describe gates 1,
   2, 4, 5 and the plan's arithmetic as live: merge after Lane Gates' phase 2 and Lane Lines, and re-check then.
   Main's gauge ignores the template's new `autocompact` key and places other lines than the text says.
2. `skills/compaction-roleopt/SKILL.md:56-62`: every hook entry ends `|| exit 1`, "never 2"; gate 2 holds a
   compaction by exit 2 (probe P1), so the wrapper would undo it silently. Settle per entry with Gates phase 2.
3. Three gate sentences say more than the design: gate 5 at or past the hand-over line refuses every read by the
   letter (`:493-494`); "for a bounded time" where the bound is in tries (`:487`); "the turn does not end" against
   "it blocks once per stop" (`:497`, `:486`).
4. An adopter gets no starting effective range (`STANDARD.md:445-447`, `compaction-roleopt/SKILL.md:69-72`): nothing
   recommends one, though `/atrio` requires a recommended answer for every question. Whether to publish this
   repository's 330,000 is the CEO's call.
5. "Cites neither ... nor" lets a skill that cites only one pass (`skills/atrio/SKILL.md:255-256`,
   `test_atrio_charter.py:408`); finding 4 needs both.
6. The TL's lane-sizing rule sits in the CEO's set-up command (`skills/atrio/SKILL.md:262-263`), where no TL reads
   it: one sentence in the standard, cited from the skill.
7. The step rule after `handed-off` drops the consult's "and keeps the file current" (`STANDARD.md:509-510`).
8. The persistence paragraph is pinned only at its two ends (`test_atrio_templates.py:810-819`): a changed middle
   clause passed. Pin it whole.

**Nice**
- `STANDARD.md:562`: boot step 4 has no "on a refusal" clause, as hand-over step 4 (`:547`) has.
- `STANDARD.md:456`: the 46.0k over 1,117 steps is recorded in the lane file ("M and S under the Architect's
  definitions"); consult `-17-6` holds the rule and the 50k.
- `test_atrio_templates.py:966-970` fixes three identifiers for Lane Lines (`M_TOKENS`, `BOOT_TOKENS`,
  `RESERVE_TOKENS`).
- Three prose lines past 120 columns: `LOCAL.example.md:41`, `skills/atrio/SKILL.md:266`, `:275`.

**The values:** every number in the plan's table has a true source (boot load 1.3 x 94.5k over 29 boots; hand-over
room raised to cover the largest 15.7k; reserve chosen; harness gap the largest measured in role windows; the floor
sums right). The step limit: consult `-18-3`'s "44.7k rounded up to 5k gives 50,000" is wrong (it gives 45,000); the
head's sentence, 46.0k over 1,117 steps rounded up to 50,000 as the CEO accepted, is true. The consult needs a
forward line.

**Resting on unbuilt code:** Gates phase 2 (gates 1, 2, 4, 5, the registration: `STANDARD.md:427-428`, `:483-488`,
`:491-494`, `:497`, `:517`, `:549-550`; `compaction-roleopt/SKILL.md:43`, `:54-62`, `:101`;
`skills/atrio/SKILL.md:398-399`) and Lane Lines (`STANDARD.md:448-450`, `:461-463`, the table's values as the gauge's;
`compaction-roleopt/SKILL.md:30`, `:35-36`, `:44`, `:104-105`). Checked against Gates phase 1 at 597d0297 and
matching: gate 3, gate 6's four checks, the session-start text and its order, the keys `state_file`, `boot_gate`,
`front_page`, the `booted` command.

**Evidence the reviewer ran:** the targeted command: 322 passed, 1 skipped, 1 xfailed; the text tests against the
Gates phase-1 gauge: 158 passed, 1 skipped, 1 xfailed; injected faults in the values and the "not finished" sentence
were caught; a middle clause of the paragraph and `:534` reworded were not (S8, M1); the strict xfail passes with
Lane Lines simulated. No `claude` started.
