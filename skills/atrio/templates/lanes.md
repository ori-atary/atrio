# Lanes of brief <id>

**Challenge.** <§4 step 2: one to three lines per lane, and each lane's class.>

<A full brief adds these five.>
**Reused.** <What exists and is extended, with its path.>
**Method and architecture.** <How it is built. The standing rules it meets, by the rules page's numbers; the
consult's file, where the Architect was asked.>
**Contracts between lanes.** <Who owns which file. What each lane hands the next. The merge order.>
**Testing.** <The tests, and what is shown live.>
**Phases and estimate.** <By part, central and buffered, in the installation's unit; measured at each merge (§10).>

<One contract per lane (§4 step 2). Only a line's writer changes it, with a dated line: the TL for its own lines,
the CTO, the Architect or the CEO for a line it inherited. For an inherited line, its writer rules in its own file
(§13 rule 3) and the TL copies the change in, citing it.>
### Contract: lane <name>
- May touch: <paths, as globs>; <tools or outside calls beyond the worker's usual, or "none">
- Requires: <each a check: a commit on the integration branch, a file present, a test green>
- Ensures: <each a check, citing the Definition-of-Done item, consult or request line it serves>
- Invariants: all <or all but the ones named here, and why not>

<The TL's own question to the Architect, when there is one. Delete this block when there is none.>
## Consult <id>/tl/<n>
<The questions. What is already decided or ruled out. What waits on the answer.>

## Lane states
<In flight, blocked, held, merged (§13 rule 1). A merged lane's line names the docs the merge made untrue, or
"none", for the Architect (§4 step 5).>

<At the end the TL writes the report. Until then delete this block.>
## Report
- **Definition of Done:** <each item, met or not, with the lane ensures that met it, and its evidence: the merge,
  the review record, the line.>
- **Merged:** <the commits.>
- **Cost:** <the measured cost> against <the estimate>, <the unit>, by part (§10).
- **Docs made untrue:** <the pages, for the Architect.>
- **Findings outside the lanes:** <for the CTO to rank.>
- **Not done:** <and why. Then what is assumed and what was not checked (§4 step 8).>
