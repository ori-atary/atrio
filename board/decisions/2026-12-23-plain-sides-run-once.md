---
date: 2026-12-23
kind: decision
brief: atrio-20261222-24
---
# What runs without the trio runs once; only ATRIO's side is run again

**The CEO's words** (2026-12-23, shortly before 10:04 local, in the CTO's window; typed): "Did we already ran the plain normal model on long run 1, 2, and 3? Because if we did, we don't need to do it again, right? Just making sure we don't waste extra money. Everything of the normal model checks should be without a trio. Those that are without a trio should be only one time. We don't need to run them again. We can always compare to how they performed. And when a trio is here, then as we change engine, it's reasonable to test again."

**What it decides:**
1. The plain sides are not run again: each one's finished runs are the measure for every later version of ATRIO.
2. ATRIO's side may run again when its engine changes, behind the gate of `2026-12-23-the-key-is-spent-only-behind-a-gate.md`.

**The CTO's reading, told to him:** it takes back the one new plain run of the three-bug benchmark that `atrio-20261222-14/cto/45` had added; the run of 2026-12-22 counts, and the record says that the driver has changed since. A plain side would be run again only if the tasks, the model or the version of Claude Code changed, since old and new could then not be compared; that would be asked of him first.
