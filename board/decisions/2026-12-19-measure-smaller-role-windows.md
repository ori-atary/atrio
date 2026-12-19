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
