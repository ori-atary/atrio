---
date: 2026-12-17
kind: decision
---
# The compaction rule is accepted, for v2.7

**The CEO's words** (2026-12-17, about 11:07 local, in the CTO's window): "yes to both, tag v2.6.1 and accept the rule".

**What he accepted:** all seven points of consult `atrio-20261217-6`, "Who decides what" (`docs/consults/atrio-20261217-6.md`),
each of them recommended yes by the CTO:
1. **The rule:** warning at 55 %, hand-over at 60 % and compaction at 65 % of the model's window are the defaults.
   The compaction line is counted where the harness really fires. There are two minimums: M (the largest measured
   hand-over plus 30 %) and S (the longest step a role may start). A line only moves earlier when its minimum does not
   fit. Below the floor (about 310k today) a window cannot hold a role.
2. **The step rule:** after the warning, a role starts no step longer than S.
3. **A compacted reviewer's verdict does not count,** checked from its transcript.
4. **Every role on its own clock:** the check-in after a boot names the last message handled from each role, and the
   sender resends what came after it. A sub-agent's work counts only from what it pushed.
5. **The measures of part 5,** about 7.5M central.
6. **The TL's drain** at its warning, with the three refinements: the end of the turn rather than a stop, ids rather
   than names, and a time bound below the idle-compaction hour.
7. **The tests T1 to T3,** about 13M central, run in v2.7 before its lanes merge.

**Where it lands:** v2.7 (`2026-12-17-compaction-rules-in-v2-7.md`), the version the benchmarks start from. The
standard's text goes in lane S, the gauge in a code lane, and `/compaction-roleopt`'s and `/atrio`'s text in lane K.
The measures and tests come first. Lanes S and K still need his go on their reviewed heads, as CEO-gated paths.

**Cost:** inside v2.7's grant, which the CTO raises on the TL's estimate to at most 180M central (the standing envelope).
