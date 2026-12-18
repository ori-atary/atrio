---
date: 2026-12-18
kind: directive
---
# The context lines get names, not percents

**The CEO's words** (2026-12-18, about 14:50 local, in the CTO's window):
> I've really tried to stick to the 55, 60 and 65%, but that's not the case. We need to give language rather than
> numbers, because the world is more complicated, and we should just say, like, to give it a name, [...] the maximum
> effective, cost-effective range per model. [...] every model has different capability of how much it runs, how much
> context does it need, when does it become stupid, I mean, when does it make more probable mistakes and waste
> tokens. [...] It's like the handover action, how much does it take to make the handover, and then the compaction
> after doing the handover, and then extra buffer [...] And after that buffer should be the maximum effective range.
> And I forgot giving the warning part, which is also a number. It's not a percent. [...] So we need to give it a
> names rather than percents. [...] it's better making sure the fundamentals are rooted well to the ground before
> we're starting to have a big forest spreading around.

And, on the CTO's plan (a consult first, then the change folded into v2.7's open lanes):
> Yes, and currently for the project we'll do the same parameters size for all models, Sonnet, Fable, Opus, as we're
> Claude Code driven currently, but we will make it a little bit more science-based or empiric, and we will not forget
> to give a 30% buffer for our average measured stuff.

**What it decides:**
1. **Each context line is a named amount of tokens,** counted down from a per-model top: the model's maximum
   effective range, then the compaction, the safety buffer, the hand-over, the warning; the boot load at the bottom.
   No line is a percent of the window in the standard, the docs or the pictures.
2. **The values are empirical:** each comes from a measure, with its source. A measured average gets a 30 % buffer.
3. **For now one set of values for every model** this project's windows use (Sonnet, Fable, Opus).
4. **A consult first** (`atrio-20261218-3`, the Architect), then the change goes into v2.7's open lanes: Cycle-Text
   (the standard), the gauge, and Lane Docs' text part (README, docs, pictures). Nothing is rewritten before the CEO
   accepts the consult's answer.

**The consult's three points, accepted** (2026-12-18, about 15:20 local; the CEO: "Yes", to the CTO's "Yes to all
three?" on `docs/consults/atrio-20261218-3.md`):
1. The effective range ends at the hand-over line; everything above it (allowance, buffer, harness gap) is overhead
   the tools add, and the setting is the effective range plus those.
2. Three kinds of value: a load (30 % over the average: the boot load 123,000), an allowance (30 % over the average,
   never below the largest measured: the hand-over allowance 16,000), a limit (a percentile: the longest step
   50,000). The safety buffer is chosen: 20,000.
3. Workers, reviewers and helpers keep 684,000 in v2.7 as a declared backstop; the TL sizes a lane to end under the
   hand-over line; their peaks are measured at the retro.

The lane work (about 10M central, 15M buffered) goes into Lane Gates or the lane after it (the gauge), Cycle-Text
(the standard and the two skills) and Lane Docs' text part (README, vision, the picture), by `atrio-20261216-2/cto/62`.

**The names get their own study** (2026-12-18, about 15:35 local, the CEO):
> Don't forget the task for change from percentage to actual reasonable name, doing high quality research and effort
> on naming with meaning as it will be the base for explaining the persistence principle of ATRIO

Consult `atrio-20261218-4` (the Architect) researches and proposes the names; the CEO picks the set before the
standard's text is written (`atrio-20261216-2/cto/63`).

**The names picked** (16:11 local; the CEO: "yes to all three, short-step line and the picture", on
`docs/consults/atrio-20261218-4.md`):
1. **The set:** the context plan; the effective range; the boot load; the working room; the step limit; the
   short-step line; the hand-over line; the hand-over room; the reserve; the compaction point; the harness gap; the
   auto-compact setting. The sorting rule: what the harness owns keeps the harness's words; what the role does is
   named for the act.
2. **The short-step line,** not the warning line. The gauge still warns when a role crosses it; its state "warned"
   and its event names stay.
3. **The second picture,** the context plan as one column, the role's lines and the harness's in two colours, in
   Lane Docs' text part (about 1M central, 1.5M buffered). Item 124's lane work is about 11M central, 16.5M buffered.
