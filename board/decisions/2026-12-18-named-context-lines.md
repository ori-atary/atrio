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
4. **A consult first** (`atrio-20261218-2`, the Architect), then the change goes into v2.7's open lanes: Cycle-Text
   (the standard), the gauge, and Lane Docs' text part (README, docs, pictures). Nothing is rewritten before the CEO
   accepts the consult's answer.
