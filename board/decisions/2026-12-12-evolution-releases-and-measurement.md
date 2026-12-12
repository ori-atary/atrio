---
date: 2026-12-12
kind: direction
---
# How ATRIO evolves into other projects: releases, the README-only adoption test, and measurement

**The CEO's words** (2026-12-12, about 23:35, in the CTO's window), the question: "how does this project evolves, as
we aim to use it in other projects ? [...] the moment you tell me were ready, ill be implementing there "/atrio" once
it is ready with all the instructions of how to do it (exactly as i expect newcommers will reach the open source page
and use it) it should be easy to implement, even a cli, or basic instructions, such that value comes fast. and i
should some how feel progress and improvement. kpi's are also essential, for before and after using the "atrio" [...]
and also finding a benchmark for agentic environments [...] how much the human felt invlove and holding the wheel,
rather then just saying do that, and saying "wow nice" in the end. [...] also make sure that throughout the
evolvemnt, we always go back to the readme, which do express the entire vision and core values, princples and goal of
the open source project atrio."

On the CTO's three recommendations, about 23:42: "yes to all."

**What is decided.**
1. **Releases.** Adopting projects run a numbered ATRIO release, never this repository's live `main`. Each release
   carries a plain-words note of what changes for an adopter, with its numbers; an upgrade is a deliberate `/atrio`
   audit in that project. This machine's link from the user skills folder to the main checkout is replaced by a link
   to a release before the first adoption.
2. **The adoption test (milestone M2's acceptance).** The CEO adopts ATRIO in the first project from the public README
   alone. Every point where the CEO needs a role's help is a defect, fixed here before the second project. The first
   number is the time from clone to the first accepted piece of work. The first project is chosen when the CTO says
   ready. The front door stays `/atrio` inside Claude Code, delivered as a plugin (backlog item 20); no separate CLI
   for now.
3. **Measurement.**
   - A baseline in the projects to adopt, read before adoption from records only (git history and session
     transcripts): lead time, tokens per accepted deliverable and estimate accuracy, rework after merge, review
     rounds, the CEO's operational interventions. Results stay in the private installation folder, never in this
     repository.
   - Three signals of "holding the wheel": intent coverage (the share of merged work that traces to a CEO request or
     decision), real decisions (consequential decisions put to the CEO with alternatives, and how often the CEO
     changed, questioned or challenged one), and the CEO's own word (three questions, 1 to 5, at each milestone:
     do I understand what was built and why; could I have challenged it; does it reflect what I meant). Records and
     the CEO's word are shown side by side, with the gap between them.
   - An ATRIO bench: the same generic tasks run with plain Claude Code and with ATRIO (a clear feature, an ambiguous
     request, a request the right answer to which is to push back, a security-sensitive change, an interruption),
     scored on correctness, tokens, escaped defects and decisions surfaced to the human. The Architect designs it as a
     consult after the guard work, with its token estimate first, and first checks what benchmarks exist now.
4. **The README is the yardstick.** Each brief names the README principle it serves; each milestone review reads the
   work against the README's "What success looks like". The README is the CEO's text: a change to it is proposed to
   the CEO, never made by a role.

**Backlog:** items 39 (releases), 40 (the baseline), 41 (the wheel's signals), 42 (the ATRIO bench); M2's acceptance
reads as above.
