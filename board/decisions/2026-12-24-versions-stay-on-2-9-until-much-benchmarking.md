---
date: 2026-12-24
kind: decision
brief: none
---
# ATRIO goes on as 2.9.x; version 3 waits until after a lot of benchmarking

**The CEO's words** (2026-12-24, about 00:28 local, in the CTO's window):

> just making sure were aligned, as we progress atrio versioning, lets now progress on 2.9.X, waiting with 3 for after alot of benchmarking, while raising the x

**What it decides:**
1. The next release is 2.9. Every release after it raises the last number: 2.9.1, 2.9.2 and so on.
2. Version 3 comes only after a lot of benchmarking. It has no date: the "few weeks" of
   `2026-12-17-v2-7-the-working-version-v3-0-public.md` no longer holds. The rest of that decision stands: version 3 is
   the public one.
3. When version 3 comes is the CEO's word. The CTO brings the benchmark results to him and does not propose a date.

**What the CTO concludes from it, not said by the CEO:**
- What waits for version 3 today goes on waiting: the plugin (`2026-12-22-one-release-2-8-key-today-and-double-budgets.md`,
  point 5), the newcomer's read of the docs, the dropping of old settings (backlog items 103 and 130).
- A 2.9.x release breaks nothing in a project that uses 2.9. A change that would break something waits for version 3, or
  goes to the CEO first.
- An improvement that a benchmark shows to be needed goes into the next 2.9.x and is measured again there.
- `docs/releases.md` gives a third number only to a release that changes no rule, so a changed standard would be 2.10. By
  this decision it is 2.9.x as well, and the standard's first line carries that number. The Architect puts the page right.
- "A lot" is not yet a number. The CTO proposes one after the first long test.
