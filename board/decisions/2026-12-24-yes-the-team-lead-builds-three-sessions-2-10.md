---
date: 2026-12-24
kind: decision
brief: none
---
# CEO-34: yes. Three sessions, the Team Lead builds; the engine is not adopted; this is version 2.10

**The CEO's words** (2026-12-24, about 23:47 local, in the CTO's window):

> Hey, let's go with this architecture. I got a feeling that that's the right thing for version 2.10. 3 sessions, CTO, architect, and team leader. Team leader has within the skill everything it needs to just do anything, to develop anything, test anything, to source control anything on the project. And the architect, as we know, dependencies, modules, core architecture stuff, decisions, architectural decisions. And the CTO, you know. And the team leader they never die. They are persistent. All the time they are persistent. And the team leader, he's also the executor. Just like that. Minimum conversation. I would even say divide it to 2. If it's normal or small, 1 round, which means he does it on the first try. He gets such a good prompt from the CTO. Hell, I'd expect from a tier 1 model, if he's getting a very good prompt and he's familiar with the project, he will do it eventually. Okay? And only if that's risky with how the blast radius of what it's working on, then it might have a second review and another round. Okay? Let's go with this. All the principles of minimum conversation, minimum bureaucracy. We are just making an organization where the CEO can talk free, pass his mind as it is, but the language will be passed as the best prompt ever for a beast agent which know the projects well and can be monitored and regulated and be criticized by the organization when needed. Everything is monitored and managed. Yep, it's close to version 1, it's close to the gist of a trio, but it took a lot of time to reach that. On how it differs from version 1, I guess from briefs, the amount of briefs and conversations, and perhaps the sub-agents by default that we said. We just need to keep the principles of how do we review, how do we test, etc. I can learn from the engine, as we are not adopting it eventually, that there is a smart use for running scripts of tests. Building test scripts and running them is efficient, but I think already Claude Code does that by design in their developer sessions. I think that's where we need to go with 2.10. Give me your thoughts about that.

**What it decides:**
1. Three persistent sessions: CTO, Architect, Team Lead. The Team Lead is the executor: he develops, tests and brings the work in. Sub-agents are his choice, no longer the default.
2. The CTO turns the CEO's free words into the best possible prompt. Minimum conversation, minimum bureaucracy.
3. Two sizes. Small or normal: one round. Risky, by how far a fault would reach: a second review and another round.
4. The principles of how we review and test stay.
5. The team engine is not adopted.
6. This is version 2.10.

**The CTO's reading, told to him; he can correct it:**
- 2.9 is what is finished today, without the engine. This changes CEO-32 (`2026-12-24-yes-2-9-with-the-engine-when-it-is-ready.md`).
- One round for normal work still holds one look by a fresh reader. The Team Lead mends what it finds; there is no second look.
- The engine is parked, not deleted.
- What the changed files touch decides whether work is risky, not a feeling.

**What it does not decide:** the new words of the standard and the role texts, which he sees before an `/atrio` window; the release of 2.9 and of 2.10, which each still need his yes.
