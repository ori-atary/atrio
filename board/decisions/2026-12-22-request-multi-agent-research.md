---
date: 2026-12-22
kind: request
---
# The CEO's directive: research awareness and empirical validation

**The CEO, 2026-12-22 (written down 2026-12-22 01:07 local), in the CTO's window,** pointing to an article on single-agent and multi-agent systems (https://www.bizportal.co.il/BizTech/news/article/20053626). In his words:

- "Please independently locate and examine the original research, its methodology, findings, limitations and applicability to ATRIO."
- "This is a research and critical-thinking assignment, not an architectural change directive."
- "Our roadmap remains unchanged. Our immediate priorities are v2.8, particularly items #142 and #143, followed by empirical validation, Anthropic plugin integration and adoption."
- "Our benchmarking objective is to determine whether ATRIO, as a complete operating model, delivers measurable advantages over a highly capable standalone agent."
- "Ensure that our experimental methodology is fair, reproducible and scientifically defensible. We must be willing to accept unfavorable results and investigate their causes."
- "Do not initiate alternative architectures, expand the roadmap, create implementation tasks or delegate additional work to the Architect or Team Leaders as a consequence of this research."
- "Keep this investigation at the CTO level and provide me with your independent assessment, including any actionable insights relevant to our existing roadmap."

He asks in particular about: the cost of communication between agents; when independent contexts give measurable value; isolated task execution against a persistent engineering organisation; findings that support or challenge ATRIO's decisions; and what it means for the benchmark's method.

**The answer** goes to the CEO from the CTO. No task, brief or backlog item is opened from it.

## The CTO's answer (2026-12-22 01:10 local)

**The research:** Luyten, Duggal, Pfister, van der Schaar and Yoon, "What Do Additional Agents Buy? A Controlled Comparison of Single- & Multi-Agent Systems", arXiv 2612.28759v1, 17 December 2026. Main text read whole; its appendix by search. Read in part or by abstract only: arXiv 2512.08296v2, 2603.12123, 2610.01471, 2609.04217, 2609.04218; two Anthropic engineering posts, through a helper.

**The verdict.** Sound, and against the common belief that more agents work better. It does not test what ATRIO is: every task is one self-contained problem with no later work built on it. It moves the burden of proof onto ATRIO. No architectural decision changes.

**What it challenges**
- Roles in separate contexts gave no accuracy gain on the newest models: the same workflow in one context matched or beat them, once given the same compute.
- Specialised coding roles: a four-role published system lost to one agent by 6.2 points at about 1.5 times the cost, on an older model.
- Persistence is not ours alone: one agent with a notebook and compaction did long tasks well, compacting in 79 to 93% of runs.

**What it supports**
- Explicit planning, verification and written state help; that is where most of the gain came from. Whether separate agents must hold them is the open question.
- Fewer hand-offs are better, the aim of items 142 and 143.
- Independent review is neither proved nor refuted. In a small study with planted errors, a second review helped only in a fresh session, but one fresh review was not significantly better than one self-review.

**For the pre-registration, before it is frozen** (it is a draft; nothing is opened now, and these go to the CEO with the benchmark's grant):
1. "Its best attempt counts" would let the single arms choose with the hidden tests. The paper's agents could not pick their best patch by the visible tests. The main reading needs a choice made without the hidden tests, or one longer run; the hidden-test choice is only an upper bound.
2. The third arm must be a strong rival: ATRIO's own workflow in one window, self-review and written state included, tuned with the same effort on the same practice tasks.
3. Tokens are reported by kind (fresh, cached, written), since cached reading is most of a single agent's input.
4. Results are also shown by place in the chain. ATRIO's claim is about later steps; the first step is where the paper predicts it loses.
