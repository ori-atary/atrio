---
date: 2026-12-20
kind: decision
---
# The TL's independence: fewer CTO and Architect touch points, above all for patches

**The CEO's words** (2026-12-20, 01:04 local, in the CTO's window, after a night of v2.7.1 work in which the roles' own
windows took about 65% of the spend): "we must bring the team leader some space of independece. it's not effecive for
both agentic environment and a real organization having the architect and espcially the CTO getting "under the
underwear" of the team leader on every step he does, escpically for shipping and minor or a patch, and not a major".

**What it means:**
- The CTO sets the brief, the grant and the acceptance, and takes the CEO's gos. Inside a brief the TL runs lanes,
  fix rounds, overruns within the grant, merges and the order of work without asking or reporting each step.
- The TL reports at milestones (a brief accepted, a release ready, a grant at risk, a CEO-gated path), not per lane
  event. The CTO does not confirm pushes, holds or routine merges. The Architect advises when asked, not at each merge.
- Patch and minor releases (x.y.z) are the TL's to drive to the tag's door. The CTO's part is the CEO's go and the
  tag. A major release keeps today's closer touch.
- How the standard and the skills say this (CEO-gated text) is drafted with v2.7's retro and item 135, and brought to
  the CEO for his go. Until then the CTO applies it in practice from now on.

**Addendum, the same night.** The CEO: "that must be record for the future at the core of ATRIO, it was frustrating today". So this goes into the standard and the role skills as backlog item 142, P0, the first brief after the weekly reset, on his go for the CEO-gated text.
