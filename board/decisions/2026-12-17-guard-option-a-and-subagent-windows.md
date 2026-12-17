---
date: 2026-12-17
kind: decision
---
# The guard lane takes option (a); sub-agents get the roles' window

**The CEO's words** (2026-12-17, about 20:30 local, in the CTO's window):
> Go with a
> Also
> Workers should have more context - I believe 1m with the 55,60,65 principles, aswell for reviewers, with their own
> role-specific compaction role optimisation. I guess the same should be applied for helpers.
>
> Can we hard code the policy of no helper talking with other agents? Or entities rather then their role boss By
> config or somehow?

**What it decides:**
1. **The guard lane, option (a)** (brief `atrio-20261216-2`, `/cto/25`). One small round drops the line-continuation
   join, keeps round 3's resolved should-fixes, and then a delta review, the merge and L1-L4 follow. The join comes
   back as item 83's first job, in the monotone design: it is accepted on a replay of the review's 3,340 calls.
   The Architect and the TL recommended the same.
2. **Sub-agents run on the roles' window.** Every worker, reviewer and helper definition sets `autoCompactWindow`
   to the roles' value for a 1,000,000-token window, 650,000, so it compacts near 65 % as the roles do. That replaces
   lane K's measured sizing (400,000 and 500,000). The setting is a ceiling, not a cost.
3. **Each sub-agent kind gets its own warning and hand-over lines at 55 % and 60 %,** fitted to its role. This is
   a new lane of the context gauge; the CTO places it, sizes it and tells the CEO (`/cto/26`).
4. **The helper's silence** is held by its tools and by the guard's config, as lane G builds it. The CTO's reply of the
   same hour says what that covers and where the shell is the one soft spot.

**Forward line, 2026-12-17 20:46 local (the CTO):** point 2's number, 650,000, was the CTO's, not the CEO's. His words were "1m with the 55,60,65 principles". The v2.7 rule (STANDARD §8, `/compaction-roleopt`) sets a seat's value as 65 % of its window plus the measured gap of 34,000, which is 684,000 for 1,000,000. At 650,000 the harness compacts near 616,000, about 62 %. So sub-agents take the same rule as the roles: **684,000** for a 1,000,000-token window, compacting near 65 % (`atrio-20261216-2/cto/28`).
