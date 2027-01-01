---
kind: task
tid: TE-4
type: epic
state: planned
approved: 2027-01-01-directive-the-task-window.md
tasks: [T-72, T-73, T-77, T-74]
private: no
made: 2027-01-01
---
# TE-4: The task window in VS Code

## Objective
in VS Code you see who works on what, as the records say it, and one click on a task tells you all that is known of it.

## Key results
1. With five Team Leads at work, the tree shows each one with the task, the step and, if it waits, what for, as the records hold them, at most ten seconds after they changed. Yes or no.
2. From each of the four places a click opens the same window, for a planned, a running and a finished task. Yes or no.
3. A reader checks ten tasks: nothing in the window is missing from the records, and nothing recorded is missing in the window. Yes or no.
4. You open a running task and can say where it stands without asking me. Yes or no, by you.

## Definition of done
both tasks are finished, read, and tested in a real VS Code; you said yes to the pictures before the window was built; the new version is on your PC. It is published only after your yes.

## The order
The directive speaks of two tasks; the CTO cut the second, because the tree is useful by itself. T-73, the tree, begins at once. Beside it the Architect writes the form of the data, and the VS Code Team Lead makes the pictures of T-74. T-72, the command, is built after T-68. *Changed on 2027-01-01, 14:01 (the CTO, on the Architect's design):* it does not touch the merge tool, so it waits only until T-60 is in, and the next Team Lead who is free beside T-68 takes it by its number. T-74, the window, is built after T-72 and only after the CEO's yes to the pictures.

## The final word
# Executive summary: The task window

## Background
You want to lead ATRIO from VS Code soon. Today its tree shows one Team Lead, though three work, and its "current work" is old: it still reads our work papers from December and none of today's tasks. Version 0.9.0, which comes with the restart, fixes neither.

## Principles
- Nothing is invented. What is not recorded is shown as "not recorded". (your words, and the rule we have)
- VS Code only reads. ATRIO itself hands out the facts, so that a page on your phone can show the same later. (added by the CTO)

## What
**Objective:** in VS Code you see who works on what, as the records say it, and one click on a task tells you all that is known of it.

**What gets built**
1. **The tree shows everyone.** Each Team Lead on duty stands in it, with their task and its step below: being built, being read, being fixed, waiting, going in. A Team Lead without a task shows "no task". The tree has no fixed number of Team Leads: it grows with as many as there are. (your addition) Every other place that shows current work takes it from today's tasks too.
2. **One task window, the same everywhere.** A click on a task opens it: below a Team Lead in the tree (the "Activity map"), on the Board, on the CEO page in VS Code, and in ATRIO's list on the left.
   - *In work:* the goal, who builds it, the step, what it waits for, and a timeline with times: begun, read, fixed, in, accepted.
   - *Waiting:* does a task stand still, the tree and the window say so at once, and why, in one plain sentence: for a decision and whose it is, for another task, for its turn to go in, for the PC or another thing that is taken, and since when. (your addition)
   - *Planned:* the goal, its place in the queue, and what must be there first. *Done:* what was built and why, what the readers found, and your answer. Both are quieter, without a live status.
   - On top stands what matters to you, in plain words. Everything else that is recorded about the task is in the window too, folded, and nothing is left out.
3. **ATRIO hands out the facts.** One command gives all that is recorded about a task. The steps and their times are written down by our programs when something happens. What a task waits for comes from our programs where they know it, such as another task or a merge that runs. The rest the Team Lead writes, in one place, and the CTO and the Team Leads work from that same place. (your addition; how it is written down is added by the CTO)

**Key results**
1. With five Team Leads at work, the tree shows each one with the task, the step and, if it waits, what for, as the records hold them, at most ten seconds after they changed. Yes or no.
2. From each of the four places a click opens the same window, for a planned, a running and a finished task. Yes or no.
3. A reader checks ten tasks: nothing in the window is missing from the records, and nothing recorded is missing in the window. Yes or no.
4. You open a running task and can say where it stands without asking me. Yes or no, by you.

**Definition of done:** both tasks are finished, read, and tested in a real VS Code; you said yes to the pictures before the window was built; the new version is on your PC. It is published only after your yes.

## So what
You see for yourself who does what and how far it is, and you ask me only when you want to talk about it.

**What it costs:** on 31 December you decided that VS Code is finished after the release of 2.10. This brings a part of it forward. VS Code has its own Team Lead, who is free now. But the release waits for one more task of ours, the command in point 3. (the CTO's judgement)

**What it can't promise:** older tasks have gaps in their timeline, because nobody wrote the times down then. In a project that is not on 2.10 yet, VS Code shows what it shows today, and no task window.

## Now what
- After your "ship it" it becomes two tasks: the command in ATRIO, and the new version for VS Code.
- The Architect first writes down which facts are handed out. Meanwhile the VS Code Team Lead makes you pictures of the tree and the window. Only when you say yes to them is the window built.
- The tree is put right first, because it is wrong today. The command waits for one task ahead of it in the merge tool's queue, T-68.
- **Not now:** answering decisions in VS Code without copy and paste, giving orders from the window, and using it from the phone or the Claude app. Whether that can work is not checked yet.
- **Open:** what you most want to do from your phone. It changes nothing here.
