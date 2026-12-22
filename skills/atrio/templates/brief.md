---
id: <p>-<yyyymmdd>-<n>
kind: brief
from: CTO
to: TL
date: <yyyy-mm-dd>
form: short
class: standard
items: [<backlog item ids>]
area: [<the paths this brief may change>]
---
# Brief <id>: <the outcome in one line>

<The front matter's `to:` names a seat in this repository: `TL`, or `TL` followed by the name for a named one. Its
`area:` lists the folders and files this brief may change (`[]` for none), as paths from the repository's root, with no
patterns. Delete this note.>

**Status and authority.** <New work, a fix, or the follow-up of which brief. Who asked, and the record that holds
their words. The budget, in the installation's unit (§10).> Not authorised: <what this brief does not permit>.

**Grounding.** <The facts the work rests on, one per line, each with its mark.>
- <the fact> (exists: <where it was read>)
- <the fact> (designed: <the record>)
- <the fact> (new)
- <the fact> (inferred from <what it is>; check: <how, and who>)
- <the fact> (unverified; check: <how, and who>)

**Requires.** <The Grounding facts marked exists or designed that the work cannot start without, named in one
sentence, not a list, with no mark in brackets (§4 step 1). Or "none".>

**The short version.** <What the CEO gets and why now, in three sentences or fewer.>

**Definition of Done.** <The brief's ensures. Numbered items, each a check someone can run or read, written in
the project's glossary words, with the evidence the CTO will accept (§4 steps 1 and 8).>
1. <the check>

**Out of scope.** <What is not built on the way (§14 rule 6).>

**Decisions for the CEO.** <"None", or at most three (§3 CTO). Each: the question, the options, "Default:", why.>

<The full form adds these five. Delete them in a short brief; set "form: full" when they stay.>
**Definitions.** <Each word this brief uses in a fixed sense.>
**Findings to fix first.** <By id: what must land before this work, or inside it.>
**Hard lines.** <The files this work must not touch. The project's gates, pins and protected paths are in the
profile and the guard's config: name them, do not copy them.>
**Operations and privacy.** <What the work must hold when it runs, and for the data it touches. High-assurance:
risk, failure and rollback (§4).>
**Weak spots.** <Where this brief may be wrong: its inferred and unverified facts, and what it assumed.>

**Messages.** <the id>/cto/1 (kind: brief). Ack with the id.

**Reporting.** Milestones only (STANDARD §7).

<At acceptance the CTO adds this last part. Until then the brief ends above; delete this block.>
## Product acceptance (CTO), <yyyy-mm-dd hh:mm>
**<Accepted or Sent back>,** on <the report's id> and its evidence.
- **Met:** <against the outcome.>
- **Limits accepted:** <each, and by whom (§5).>
- **Spend:** <the measured cost> against <the estimate>, <the unit>.
- **Findings filed:** <by id.>
