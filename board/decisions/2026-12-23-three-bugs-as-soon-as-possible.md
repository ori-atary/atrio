---
date: 2026-12-23
kind: decision
brief: atrio-20261222-24
---
# The three bugs run as soon as they can, before the clean practice has ended

**The CEO's words** (2026-12-23, about 21:51 local, in the CTO's window; typed, as a question):

> why not running 3 bugs as soon as possible ? its fast, cheap, much more than the 3 hours practice i guess. what is the goal of the practice ? why are we doing it? what are the OKR's?

**The CTO's reading, told to him:** he wants the three bugs first. The order "practice, then the three bugs" was made to protect the API credit (`2026-12-23-the-key-is-spent-only-behind-a-gate.md`). The runs now go on his subscription (`2026-12-23-benchmarks-on-the-subscription-first.md`), so that reason is gone for a run of under about an hour.

**What changes:**
1. The three bugs no longer wait for the end of the clean practice, nor for the first renewal of the sign-in. They start as soon as their own few checks are done and the PC is quiet; the practice rests meanwhile and goes on after them.
2. The clean practice still comes before the long test: it shows what three single bugs cannot (questions to the owner, several tasks on one growing product, large work with the Architect).
3. The rule for a repeat is fixed before the run: the three bugs run again only if the engine's version changes or the machinery fails, never because of the result. Every run is kept and told.
4. The stop after the three bugs stays, and so does the API key's gate.
