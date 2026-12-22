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

**Addendum, 2026-12-22, 23:02 local.** The CEO, on the bench Team Lead stopping after a second failed review to ask the CTO for one more round: "hey - classic example of push back and forth in vain - that tl should have known already - that he can move independently". The cause was the CTO's own ruling (`atrio-20261222-14/cto/38`, point 5), which ordered that stop although STANDARD §6 leaves the next round to the Team Lead inside its size. So, from now on: **a brief or a ruling of the CTO sets no stop that sends a Team Lead back to ask while it is inside its grant.** It comes back for these only: the grant would be passed, the scope would change, a waiver, the CEO's own yes, or money beyond what he agreed to. This holds for the team engine too: trouble goes to the Team Lead, who decides it.

**Second addendum, 2026-12-22, 23:03 local.** The CEO: "but you saw live how it affects the ATRIO - he was not aware not for his independence and freedom and nor the budget space". Checked by the CTO: STANDARD §3 and §6 give the Team Lead that freedom, but neither the role skill `atrio-tl` nor the bench Team Lead's says it, and no brief shows what is left of its grant. A right that its holder does not read at the start is not there. The mend: brief `atrio-20261222-23`, for an `/atrio` window; and the team engine shows its Team Lead, with every call, what is left and that the choice is its own.
