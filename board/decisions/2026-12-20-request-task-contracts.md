---
date: 2026-12-20
kind: decision
---
# The CEO's request: requires and ensures on every brief (task contracts)

**The CEO's words** (2026-12-20, 01:11 local, in the CTO's window, with a written request; the full text is kept in the
installation's private requests folder): "another thing i want to add to the backlog is this". From the request: "i do
like the logic, having requires and ensures and having a high view on that before even compiling." "Add it to the CTO
list". "Add the six to it". Priority: after v2.7.1; the CTO decides whether it lands in 2.8 or v3. Form: a request for
a design.

**The outcome asked:** every brief from the TL to a worker states **requires** (what must be true to start) and
**ensures** (what will be true when done, each a check someone can run or read). The worker refuses to start on an
unmet requires. The review records each ensures as met or not met, and a lane with an unmet line does not merge. The
same shape rises to an Architect design or a CTO request, and the briefs under it inherit from them.

**Six ideas to weigh, from a public research-preview language's design:**
1. a brief says what the work may touch, as well as what it delivers;
2. requires and ensures are written in the project's glossary;
3. standing invariants that every review checks;
4. lanes are accepted by their contract, not by reading the diff;
5. nothing hidden: every report lists what it left unverified and what it assumed;
6. no moving the goalposts: a worker never edits its own contract.

**Constraints:**
- The lines live in the existing files.
- Plain-language checks, with no new language or dependency.
- Not a security claim: never "verified", "proven" or "guaranteed" in public text.
- Spend in tokens, and the per-lane overhead stated before rollout.

**Recommendations in the request:**
- a section in the brief;
- the TL writes the lines, inheriting from the Architect's design;
- a pilot on one release's lanes, compared before it becomes the default.

**The CTO's note:** this fits item 142 (the TL's independence). A contract the CTO sets and a review checks is what
lets the people above the TL judge by promises rather than by every step (idea 4). Backlog item 143, P1, designed
with item 142.

**Addendum (2026-12-20, 01:17 local).** The CEO: "sounds good. they do should be designed together (142 and 143) and planned for 2.8". Items 142 and 143 are designed together and planned for release 2.8.
