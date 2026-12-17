---
date: 2026-12-17
kind: direction
---
# The compaction rules are fixed in v2.7, the version the benchmarks start from

**The CEO's words** (2026-12-17, about 09:28 local, in the CTO's window): "Just make sure that the compaction rules are well
fixed at the 2.6.1 or the 2.7 standard version, which will be the version I'll aim to start with the benchmarks."

**The CTO's reading:**
- **v2.7.** v2.6.1 is merged (e212cc8) and holds the guard fix alone. The benchmark design freezes on the first release
  that holds v2.7 (`2026-12-17-benchmark-design-accepted.md`, point 6).
- **What v2.7 carries,** on consult `atrio-20261217-6`'s answer:
  - the context lines: 55 / 60 / 65 %, with fixed token minimums counted back from the real fire point;
  - each role and sub-agent compacting on its own clock, announced and acknowledged;
  - the TL's drain before its hand-over.
- **Where the parts go:** the standard's text in lane S; the gauge's change in a code lane; `/compaction-roleopt`'s
  skill in lane K, under the CEO's go on K.
- **Tests first:** the consult's tests (about 14M) run before those lanes merge, so the rule rests on evidence.
- **Cost:** v2.7's grant rises inside the standing envelope, up to twice its first grant (90M to at most 180M central).
  The CTO sets the figure on the TL's estimate.
