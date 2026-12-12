---
date: 2026-12-13
kind: direction
item: 45
---
# ATRIO in a company: personal trios first, then a Lead trio

**The CEO's direction** (2026-12-13, about 00:15, in the CTO's window): "the ATRIO for company, well, it all start with
the human working on the ai, so that's the fast start. and i belive personaly that if people work personally in a
standard like this, then talking about cross teammates can play a role of the superrior-trio, or other catchy name
for the trio that orchestrates the trio, in cases where we have a joint project, some product that entire team is
working on, with plenty of dev's, and the team leader (the real one, not the agentic tl session) has hes own trio,
managing the source of truth and the roadmap, with a very clear path,branch that manages that, [...] and any trio
uses that. but still each one of the real human developers that uses trio, conduct their task as an organisation,
and perform it well, while also being alinged to the general agenda of the real human team leader."

On recording it, about 00:25: "yes record that, we will go over it in the right time. but it's not a question of if,
but of when."

**The CTO's reading.** It fits the vision: every human holds their own wheel, and alignment comes from one shared
source of truth, not from agents negotiating. Little new machinery is needed: the lead's roadmap and source of truth
are protected paths in the shared repository whose owner is the human team lead, which every developer's trio reads
and never rewrites, as path classes already work. Working names: the Lead trio, or the Keystone trio.

**The CTO's challenges, and the CEO's answers** (the CEO, about 00:25: "i accept your calls, and your challenges are
indeed wise, here is my addresses to them that should be recorded as well to be talked in the right time"):

1. **Conflicts go human to human, never trio to trio.** A developer's CTO that meets a clash between its human's
   intent and the lead's roadmap stops and tells its human; it never argues with the Lead trio's CTO.
   *The CEO:* "conflicts should rise and we need to have an organised protocol for that, such that the team leader can
   determine and decide how to operate, while the team member should be accountable for the conflict uprise."
2. **One Architect owns the shared conventions,** so that many trios on one codebase do not drift: the Lead trio's
   Architect owns the module map and conventions; a developer's Architect advises locally.
   *The CEO:* "one lead architect - that should solve it, we add another level of hirarchy for the team members
   architect to consult with."
3. **No developer's trio merges into the shared main by itself;** each stops at a pull request, and the shared gate is
   the host's branch protection and CI, owned by the lead.
   *The CEO:* "tl of the team leader is much more weighted on the CR's and value challenging, and mostly on
   syncrhonization and architectural overview between the trio's and general progress of work, while also on the
   management, overview, resource and roadmap. the team leader tl do the merges eventually. he is "signing" which
   pushed code is actually trustable/mergable to main."
4. **Timing:** designed after M3, once two adoptions show how one owner experiences ATRIO. A short README line now says
   ATRIO starts personal and grows into a Lead trio (the CEO's text, proposed by the CTO).

**Open for the design, noted now:** the Lead TL's "signing" needs a mechanism, not only a rule: merges to the shared
main under an identity that only the lead's trio holds (today all seats on a machine share one credential); the
conflict protocol's form (who raises, in what file, decided by whom, by when); and how a developer's Architect consults
the lead Architect across machines.

**Backlog:** item 45.
