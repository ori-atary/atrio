---
date: 2026-12-14
kind: direction
---
# Brief-building joins the CTO's role, in the first release

**The CEO's words** (2026-12-14 23:23, in the CTO's window): "addition for the version tag i sincerly demand is also the following",
with a note written from a working session in another of his projects (its project details stay out of this
repository, which is public). Its ask, in short:
- **A brief-building duty for the CTO:** every owner request that opens work becomes a brief before any lane opens; a
  thin relay of the owner's words is the failure mode.
- **A brief template,** sized to the work: a short form for a small fix, a full form for a multi-lane build. Its parts
  include status and authority, grounding with every claim marked (exists, designed, new, inferred, unverified), a
  short version, an inventory of what is reused, findings to fix first, definitions, method, hard lines, how success
  is judged, architecture, contracts between lanes with one owner per shared file, operations and privacy, testing,
  the brief's own weak spots, cost, phases with sizes and an alarm, and a few owner decisions, each with a default.
- **A quality check** the CTO runs before sending a brief; one that fails it is not sent.
- **An intake flow:** the request, the CTO's draft, the owner's decisions asked at once in one dialog with recommended
  defaults, his answer recorded verbatim, then the lanes. Defaults never weaken a standing ruling.
- **Lessons from execution:** verify inferred and unverified claims at source first; list the project's CI gates and
  pins and the files not to touch; one fresh adversarial reviewer per lane; the whole brief handed over as a file.
- He asked for a proposal: where it lands in the standard, the template, the checklist, the intake flow, and which
  projects pick it up first.

**Where it stands.** The first tag stays held (`2026-12-14-hold-tag-for-work-mechanism.md`) until this is in too. The
CTO's proposal follows in his window; the Architect is consulted on the standard's text and the fit (§4 step 1).

**Forward line, 2026-12-14 23:36, the CEO:** "yes to all. also consider designing a protocol for any first intack between entities - we just did a double-click on the brief of the cto towards the tl, but how does a consultation with an architect looks like ? how does hes answer look like ? how does a review final report should look like ? at each stage? the core protocols and routines becomes the actual organization - exactly how a real organization is measured and eventually performs"
On the CTO's four questions, so decided:
1. **A full brief in two halves:** the CTO writes what the work is, what it rests on, what it may not do and how it is
   judged; the TL answers in the lane file with how it is built; both from templates; no lane opens before both exist.
2. **The full form for high-assurance and multi-lane work;** the short form, plus the parts the work needs, otherwise.
3. **The three habits of consult -9 join v2.6:** the CTO records the CEO's words before any role acts on them; a state
   file is brought up to date whenever a piece of work ends and a wait begins; the TL names the docs a merge made
   untrue, in the lane file.
4. **Brief `atrio-20261214-8` is granted:** 55M central, 81M ceiling.
**And a new ask:** a protocol for every handoff between the organisation's entities (an intake, a consult and its
answer, a report, a review's final report, at each stage), since "the core protocols and routines" are the organisation
and how it is measured. Consult `atrio-20261214-12` designs the set; brief-building becomes one protocol in it.
