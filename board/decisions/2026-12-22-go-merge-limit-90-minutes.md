---
date: 2026-12-22
kind: go
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-mergelimit
head: a8e0632deea1c9e173f5dd9cd9052ab07884da04
paths: [tools/merge.py, skills/atrio/tools/merge.py]
---
# The CEO's go on the merge check's time limit: 60 to 90 minutes

**The CEO's words** (2026-12-22, 12:31 local, in the CTO's window): "Yes to both", to two questions; the second was "Can we raise the merge check's time limit from
60 to 90 minutes? I recommend yes. If today's check is cut off, I could then fix that and retry without waiting for you."

**What he was told:** on a slow day the check needs about 58 minutes, so a run can be cut off; what the check tests stays the same. It is the exact change that
`2026-12-22-go-2-8-1-merge-check-and-benchmark-stage-1a.md`, point 2, asks to be shown to him first.

**The order** (`atrio-20261222-6/cto/21`): after v2.8's merge, or before its second run if the first is refused for time.
