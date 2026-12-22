---
date: 2026-12-23
kind: decision
brief: atrio-20261223-1
---
# Every task opens with its card: id, requires, ensures, done, depends on; and a fast check goes before the full one

**The CEO's words** (2026-12-23, about 00:38 local, in the CTO's window; typed or spoken, as they came):
- "requires and ensures are two things I take from Anthropic Rattle, just as something that an AI can see and think of it on every function and on every task. What does the task requires? What it should ensure? What's the definition of done? Dependencies, like an ID that is important for me for every agent that gets the task. The metadata before it even reads everything. That's important by design."
- "And regarding the merge, heck, maybe we can have a dev branch and we can have a very easy, fast CI procedures there, which take roughly 5-7 minutes, not longer than that, to check just sanity stuff, while doing the merge asynchronically for the main"
- "what we can do is run all the tests in parallel, and after that, running only the things that are important, do in parallel what we must, and having not hermetic tests for just checking the bench. And in the meantime, doing the full tests hermetically"

**What it decides:**
1. **The card.** Each task an agent gets opens with its card, before any other text: its id, what it requires, what it ensures, its definition of done, and what it depends on. It holds for the engine's request, for both agents' pages, and for a lane's contract. For functions it is a direction: a function whose use is not plain says what it requires and ensures where it stands.
2. **Tonight's order.** For the test version, the fast and important checks come first; the full test suite and what does not decide the start run beside the work, not before it. No check is dropped.

**What it opens, not yet decided:** a `dev` branch with a check of 5 to 7 minutes, and the full check before `main` in the background. "Maybe" is his word. The Architect answers how it works and what `main` then promises; the change to the standard's merge rules is asked of him with that answer.

**What it does not decide:** his yes on the engine, which waits for the diagram he asked for; the credit for the full test.
