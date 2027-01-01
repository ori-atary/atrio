---
kind: ask
id: CEO-87
rev: 1
short: the go for T-59's question
type: decision
state: answered
request: none
blocks: no
private: no
asked: 2027-01-02 00:32
closed: 2027-01-02 00:39
---
# May `/atrio` ask in every project what the organisation around it demands, as the page says it now (T-59)?

## Why it matters
You chose this question on 31 December (CEO-75). What an organisation forbids often stands in no code. If nobody asks, the team breaks such a rule without knowing it. The page of `/atrio` is a file of yours, so it changes only with your yes.

## Options
- A: Yes, the page goes in as it stands, if the live try that runs now shows the same.
- B: No, or not yet: say in the note what should be different.

## Recommended
A: a fresh reader passed it, all tests are green on all three systems, and the Architect and I have nothing against it. Against it: each setup has one question more, also where the answer is "no organisation restrictions". And a small gap is left: in a public project the page does not say what to write when a rule is written nowhere. That is mended in the next change of this page (T-63).

## Waits for it
T-59's merge.

## Goes on without it
The live try, and all other work.

## Answer
> Choice: B, yes to the direction, with two refinements and one addition; then go on without asking again within this scope.
> 
> The CEO's words (2027-01-02, in the CTO's window):
> 
> CTO,
> 
> I reviewed the organisational intake introduced in section 4 of templates/intake.md, together with its integration into SKILL.md and STANDARD.md.
> 
> My decision is to approve the direction, subject to two minor refinements.
> 
> ## Assessment
> 
> The current implementation addresses the organisational knowledge gap we previously identified while preserving ATRIO's lightweight adoption experience.
> 
> I particularly support the following decisions:
> 
> - Organisational requirements are always explicitly addressed, even when repository evidence exists.
> - Unknown is distinguished from an explicit declaration of no restrictions.
> - Repository evidence is gathered before asking the CEO.
> - Organisational constraints have a single source of truth in PROFILE.md, accessible to every role.
> - Public repositories are protected against disclosure of internal policy content.
> 
> Preserve these principles.
> 
> ## 1. Expand organisational discovery beyond restrictions
> 
> The current question focuses predominantly on restrictions, mandatory reuse and approval authorities.
> 
> Organisations also possess existing capabilities that can materially influence architectural decisions and prevent unnecessary development.
> 
> Consider the following revised wording:
> 
> "What does the organisation around this project demand? What is forbidden, what must be reused, which existing services, tools or standards should we know about, who must approve, and where is it written down?"
> 
> Examples include:
> 
> - Existing authentication and authorisation services.
> - Shared libraries and internal frameworks.
> - Logging, monitoring and observability infrastructure.
> - Approved technology stacks.
> - Existing deployment platforms and CI/CD infrastructure.
> - Internal engineering standards and reusable organisational capabilities.
> 
> The objective is to enable ATRIO to leverage the organisation's existing investments from the beginning.
> 
> Maintain a clear distinction between mandatory constraints and available or recommended capabilities. An available capability must not automatically become a Hard Rule.
> 
> Determine the appropriate placement within the existing architecture without introducing unnecessary duplication.
> 
> ## 2. Define the operational semantics of Unknown
> 
> Recording an Unknown is valuable, but its behavioural consequences must also be clear.
> 
> I propose the following principle:
> 
> "An Unknown does not stop unrelated work. Before making a decision that materially depends on an unresolved organisational constraint, the responsible role must resolve it or escalate it to the CEO."
> 
> This should prevent both:
> 
> - Agents interpreting missing organisational knowledge as permission.
> - Agents unnecessarily blocking unrelated progress because organisational knowledge is incomplete.
> 
> Ensure this behaviour survives session changes, context compaction and handovers between roles.
> 
> Review whether the existing standard already provides sufficient coverage. If it does, reuse or reference it instead of introducing redundant rules.
> 
> ## Additional consideration
> 
> For public repositories, ensure that even references to internal policies do not expose sensitive information through internal URLs, infrastructure names, filesystem paths or confidential document identifiers. Allow a sanitised reference where necessary.
> 
> ## Scope and strategic direction
> 
> Keep the implementation proportional.
> 
> We are approaching the proof phase. I do not want to reopen the core architecture, introduce additional mandatory documents, significantly increase onboarding friction or expand the questioning budget.
> 
> A richer organisational knowledge layer, including optional reference templates that organisations can populate using their own AI tools, remains a potential future enhancement. Defer that work for now.
> 
> Review these recommendations critically against the current architecture, implement the smallest coherent changes, maintain consistency across affected documentation and verify the resulting behaviour.
> 
> You have my approval to proceed within this scope. Escalate only if you identify a material architectural conflict or a decision that exceeds it.
