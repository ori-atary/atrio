---
date: 2026-12-24
kind: decision
brief: none
---
# The long test comes first, then the release of 2.9

**The CEO's words** (2026-12-24, about 00:35 local, in the CTO's window), after the CTO gave him both orders with the
reasons for each:

> keep this order, long test first then release 2.9

**What it decides:**
1. The long test runs on the frozen test version of 2.9, which is not released.
2. Release 2.9 follows the test, with what the test teaches.
3. SWE-Chain, if he grants it, runs on the released 2.9.

**What he was told with it:** the released 2.9 will not be exactly the version that was tested. The CTO lists what
changed in between, and at least the three bugs run again on the released version.

**What it does not decide:** the merge of the engine and the release itself. Each still needs his yes after the test.
