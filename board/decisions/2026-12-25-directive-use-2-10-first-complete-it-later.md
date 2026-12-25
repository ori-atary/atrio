---
date: 2026-12-25
kind: decision
brief: atrio-20261225-1
---
# Directive: 2.10, use it first, complete it later

**The CEO's final word,** 2026-12-25, about 16:00 local, in the CTO's window, at the end of a meeting held there: "ship it". It covers the summary below with its additions. "(added by the CTO)" marks what the CTO put in and the CEO approved with the whole.

It changes the order of `2026-12-25-directive-atrio-2-10.md` ("Order") and the task list of `2026-12-25-directive-everything-is-a-task.md` ("TE-1 as approved"). All else in the two stays in force, TE-1's objective, key results and definition of done among it.

## Background
The CEO approved ten tasks for 2.10. The list grew to 22, most of them from the design of "everything is a task". Nine are finished or nearly so.

## Assumptions and principles
**Principle (the CEO's):** information is written once, where the work happens, by the program that does the work. Everyone reads from there: the CEO, the panel, the roles. Nobody investigates to answer "where are we?".

In the CEO's words: "basically just like sampling the already exist files without any investigating what's going on"; "That's also the principle of the mechanism I want for the VS Code. Just tap on the information that already flows to the right places, which are mechanically strong and can be source of truth for many of the agents along the way".

## What
The CEO works the new way as soon as possible. What is missed in real use decides what else gets built.

**Decided by the CEO**
- Using it soon comes before having it complete: "using it myself as soon as possible".
- The first real use is the status command in ATRIO itself, from a meeting to finished work: "the status command in ATRIO itself first".

**Added by the CTO: the order**
1. The three tasks that are nearly done are finished: T-5, T-6, T-12.
2. Then only five tasks come before the CEO starts: T-7 and T-8 (the hand-over, and its live test), T-20 (the meeting's page), T-25 and T-9 (the new words).
3. Then the status command, before the three benchmark bugs. The earlier directive had the bugs first.
4. Then the three bugs, the week of real use, T-18 (other projects get it), and the release with the CEO's yes.
5. T-13, T-14, T-15, T-16 and T-19 leave 2.10. They stay on the list, and one comes back only if it was missed in use.

**Added by the CTO: the status command**
1. One small program does the reading. The status command and the panel both use it, so that they never tell two stories.
2. Merges, tests, reviews and the states of tasks come from programs. Only what needs judgment is written by hand, such as what waits for the CEO and why.
3. Each part shows how old it is. What cannot be read is "not known", never a guess.
4. It reads the tickets from the start. The larger written reports out of tickets wait until after the week of real use.
5. The panel is connected right after the command has proved itself in ATRIO, not at the same time.

## So what
The CEO starts after five more tasks instead of up to thirteen. The price: some checks are done by hand for longer (whether a ticket is complete, whether "risky" is marked rightly), and a Team Lead is pointed at a task through the CTO.

## Now what
- **Open:** some tickets need one of the tasks that leave. The Architect confirms that the five can stand without them. If not, the CTO comes back to the CEO before anything grows again.
- **Open:** no date yet. The CEO gets one after the Architect's answer.
- What is being built now goes on.
- The status command first gets a short meeting of its own, on what the CEO wants to see when asking "where are we?".
