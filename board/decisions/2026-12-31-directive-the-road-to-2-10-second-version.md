---
date: 2026-12-31
by: final_word.py
kind: directive
word: "ship it"
typed: 2026-12-31T07:14:07.905000Z
prompt: a7022e76-52f1-49d5-b749-b804076fec7d
marked: not typed (textNotTyped, mayNotBeTyped, hostSaysNotTyped)
sha256: cec74034d4aae9daccae90630274ddfeea982576596567b5020715781cdffd77
---
# Executive summary: The road to 2.10, second version

## Background
The release of 2.10 is on hold on your word, until it is good enough. You have seen a first version of this road and asked for new dates and for one step that makes ATRIO more correct, not only faster. This version replaces the first one.

It adds to the epic "ATRIO 2.10" and changes nothing in it. The epic's aim stays: you think freely, decide with understanding, and get what you meant. So do its three key results: for 9 of 10 finished tasks you say "this is what I meant"; you can say of each what was built and why; and in a week of real use you did not open ChatGPT for this without having decided to.

## Principles
- The bar stays as you set it: as correct as a single session, clearly faster than the old ATRIO, and 9 of 10 finished tasks are what you meant.
- What we change must help any task, not only a test. (added by the CTO)
- No safeguard goes to win time. (added by the CTO)

## What
**What this road adds:** 2.10 is released only when it has passed your bar and both of your other projects work with it. Only you can change that bar.

**The steps; what can run side by side does**
1. **The tasks you have already approved are built to the end,** in your order: a new project takes up 2.10 (T-18), a project is told where it stands (T-41), a project with roles of its own moves over (T-42), `/atrio` fetches the newest release (T-38). One small repair comes right after T-18 (T-49): two of ATRIO's programs leave files behind that contain your Windows user name. The new VS Code extension (T-46) is already published as a trial version; it goes onto your PC after T-18.
2. **Risky work becomes more correct.** (new; the way is proposed by the CTO) For each risky task a plain single session, which knows nothing of our design, builds the same ticket in a throw-away copy, beside the team. When both are finished, a reader compares them: errors, edge cases, and what the code around them already does. Whatever the plain session did better is mended before the merge, or left out with a reason that stands in the ticket. The price: more time and more of your plan's weekly use on each risky task, and it shows only what a plain session does differently, not what both miss. The Architect designs it while T-41 is built. We try it first on T-42.
3. **Risky work gets faster.** (added by the CTO) One new task, designed by the Architect first, with four changes:
   - The two readers of a risky task work at the same time. Neither knows what the other found, and both check the repairs. The price: both may find the same fault.
   - While the Architect writes the design, the Team Lead already reads and prepares. No code is written before the design is there.
   - You hear first that a task is finished; the paperwork follows.
   - A role that starts gets ready and no more. What it finds on the way is one line on a list, and it starts no work of its own before your task. (new)

   Steps 2 and 3 change ATRIO's own rules. So you see the finished words and say yes to them in one `/atrio` window, after the trial on T-42.
4. **The week of real use,** in ATRIO itself. The check of your final word is switched on since 30 December. The week starts the day after the first real talk that ends in your "ship it"; this road can be that talk. It lasts at least seven days, and until ten tasks are finished. You work as you do now. After each finished task I ask you two things: is it what you meant, and could you tell someone else what was built and why? At the end I ask once whether you opened ChatGPT for this. Tasks in your other projects count too. If a rule changes during the week, the week goes on, and I say which tasks were done before the change. (rules added by the CTO)
5. **Your two other projects come to 2.10** after T-42, the larger one first, each at a moment you choose. They get today's state of 2.10 as their own copy, before the release: no version number, nothing announced, and a way back. The VS Code extension comes with it. This changes three things you had said: that a project gets only finished releases, that they follow when the week was good, and that the extension there was "not now". (all three added by the CTO)
6. **The bar is measured on real work.** (new, added by the CTO) This changes your wish of 26 December to compare 2.10 with older builds and a single session in benchmarks and tests: the comparison stays, but on our own tasks and not in one more test.
   - *As correct as a single session:* three risky tasks, T-42, T-38 and one small repair from the list. A fresh reader gets both versions and isn't told which is whose. The team's version is the one its own readers have passed, repairs included, but without what step 2 then mends. So it shows what the team can do alone; what you get in the release is better by step 2. The reader writes down the faults in each, also those the ticket doesn't name. Passed, if over the three tasks the team has no more faults than the single session, and no serious one that the single session avoided.
   - *Clearly faster than the old ATRIO:* the time from the go to the merge, read from git, for the normal and risky tasks of the week, against tasks of the same size from before 2.10. I name the old tasks before the week starts. Passed, if the middle value of the new times is at most half that of the old ones. "Half" is my number; you asked me for one.
   - *What you meant:* your yes on at least 9 of 10 tasks of the week.
7. **The docs and the website** are brought up to date after the tasks of step 1, during the week.
8. **The release.** Before it, someone who built none of it tries the whole once, from a talk to the merge. You see the finished result and give your second yes.

**Key results of this road,** beside the three of the epic
1. Each of the three parts of the bar was measured as step 6 says, and passed. Yes or no.
2. In each of your two other projects one real task has gone from your words to the merge by 2.10. Yes or no.
3. A fresh reader has gone through every page of the docs and the website and found none that still tells the old way. Yes or no.

**Definition of done:** all eight steps are finished, and that of the epic: every task done or dropped with a reason, the whole tried once as one, all tests green on Windows, Linux and macOS, the docs true, and released with your yes.

## So what
You get a release that has shown what it can do in your own work and in your own projects. And from then on each risky task is held against what a single session would have done.

**What it can't promise:** that the bar is passed. If it isn't, nothing is released by itself. I bring you the result, and you choose: go on working, or change the bar and release, saying openly what 2.10 can't do yet.

## Now what
- **When:** between 11 and 16 January. That is a guess. The tasks of step 1 need until about 3 January, the new words of steps 2 and 3 until about 6 January, your other projects about 4 to 7 January. The week can start on the day after your "ship it". Three things can move the date: a task that fails its reading, fewer than ten finished tasks in the week, and your plan's weekly limit. No paid extra use is touched; at the limit the work waits for the reset.
- **You are needed for:** one `/atrio` window for steps 2 and 3, a moment for each project (you close its windows and paste one line into a terminal), two short answers on each finished task, and the yes to the release.
- **One Team Lead is enough for this.** Should I want a second one, I ask you first.
- **After the bar is passed, as you listed it:** finishing the VS Code extension, the plugins, friends and colleagues, and the public steps. The new repository and the archive come when you say that it is ready for the public.
- **Not now:** the long test, and a separate test of the install guide by a new user. Your two projects are that test. (this is how the CTO understood you)
- **Open:** a few questions about your other projects. I ask them just before T-42, in private.
