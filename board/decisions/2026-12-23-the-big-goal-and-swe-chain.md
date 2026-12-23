---
date: 2026-12-23
kind: decision
brief: atrio-20261222-14
---
# The big goal: the trio wins the long test; in the end the public proof is SWE-Chain

**The CEO's words** (2026-12-23, shortly before 10:19 local, in the CTO's window; typed): "Okay, I say that the BHAG is to be better at the long run test with a trio, but I think that SWE chain is the more viable benchmark, I'd say, as it, if I get it right, it shows how a model performs when there's a chain of tasks and perhaps different requests in the way, and that's where the persistence roles should give their kick and boost. So eventually we will converge to that. And I just wonder if it's such a known benchmark, why do I need to do it with the plain Opus 5.6? Why can't I just use some run that they did themselves, the company of the SWE?"

**What it decides:** the direction. First the long test; then a public chain, SWE-Chain (arXiv 2605.14415), as the proof that others can check. No run and no amount is granted by it.

**What the CTO found on his question** (the project's study `research/benchmarks.md`, section 4, in atrio-bench, and a web search that day): the authors' runs with Claude Code are of an older model, Opus 4.7, on Claude Code 2.1.113 to 2.1.126, one run each; no published run with Opus 5.6 was found. A comparison with them would mix the newer model with the trio. So one plain run of our own is needed for each chain used, once (`2026-12-23-plain-sides-run-once.md`), unless a run with the same model and version is published by then. The authors' runner signs in with Claude Code's own token, so both sides might run on the subscription: to be checked. ChainSWE, where the three bugs come from, is another benchmark; its runner drives the authors' own agent.

**Next:** backlog item 181.
