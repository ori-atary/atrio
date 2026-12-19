---
date: 2026-12-19
kind: decision
---
# Measure the 400,000 role windows before going smaller

**The CEO's words** (2026-12-19, morning, in the CTO's window, after the CTO's breakdown of v2.7's spend): "Don't do
any changes. Let's just measure the improvement and consider even minimizing more the context window of the roles. It
will be measured against how much we improved in tokens waste and, of course, in general performance."

**What it means:**
- The role windows stay at 400,000 (`2026-12-18-smaller-role-windows-and-carry-on.md`). Nothing changes now.
- The CTO measures the change from the larger windows to 400,000 with `tools/atrio_spend.py`: tokens per unit of
  work and per hour of running, before and after 2026-12-18 15:00 local, and general performance (work merged, missed
  steps, hand-overs and re-boots that went wrong).
- On that evidence the CTO brings a recommendation on a smaller window. The spend tool's model puts the cheapest
  priced point near 225k. Any change goes through the CEO's go and his `/atrio` window. Backlog item 135.

## Addendum, the same morning: one size need not fit all three

**The CEO's words:** "keep in mind that the CTO is the front of the entire project. That's what the user feels. So
reducing that one and having too many hands over might feel off. So I would think really carefully if I want to reduce
it even more. The team leader, that's more of a functional thing, because I guess his window gets the most filled and
he's the one wasting the most. ... if it makes things better without harming the general performance, it might be
good. And regarding the architect, I don't really know. You call it."

**What it means for the recommendation (item 135):**
- **CTO:** the CEO's front. A smaller window only with strong evidence that the extra hand-overs do not show to the
  CEO; the default is to keep 400,000.
- **TL:** the first candidate for a smaller window, judged on tokens saved against general performance.
- **Architect:** the CTO's call, on the same measures.

## Second addendum: the retro's form, and the default

**The CEO's words:** "we'll make an efficient, high quality retro assessing what has changed before and after the
moving to 400K. And what can we learn from that, and what are the recommended steps, and ... courses of actions, and
there's always the course of actions of just keeping it as 400, which we'll have to have a really serious opportunities
or pains we want to solve to change from that course. ... Let's put this aside and address it in the future."

**What it means:** item 135 is part of v2.7's retro. It brings courses of action per seat, one of them always "keep
400,000", which stands unless another answers a serious gain or pain. It weighs the earlier case for a larger TL window
(the TL's fallback, void since `2026-12-18-smaller-role-windows-and-carry-on.md`).
