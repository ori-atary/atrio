---
date: 2026-12-25
kind: decision
brief: atrio-20261225-1
---
# Directive: everything is a task

**The CEO's final word,** 2026-12-25, about 08:45 local, on version 5 of the CTO's page "Everything is a task", picked there and pasted into the CTO's window: CEO-46, "Ship it", with this note, which is built into the text below: "Task which is an epic will be recognised with TE-#, not just T-# and different number ordering so i can understand which epic are we in epics numbering".

CEO-42 to CEO-45 belong to it (`2026-12-25-answers-queue-and-next-task.md`, `2026-12-25-answers-risk-mark-and-one-paper.md`). "(added by the CTO)" marks what the CTO put in; the CEO approved the text whole.

## Background
One piece of work has five names today, and the Team Lead waits for the CTO each time. The CEO wants one language, one flow and a queue that never runs dry, on the known logic of software work: epics and tasks.

## Assumptions and principles
- Everything is a task, an epic too. The flow is the same in every project.
- The ticket is the contract. What is not in it was not agreed.
- Tasks are small: hours, not days.
- What must hold is held by a program, not by a sentence.

## What

### 1. The epic
- It has the same form as every task: a number, a ticket, the same must-haves. Its type is "epic".
- **Its number is TE-1, TE-2 and so on, a count of its own.** All other tasks are T-1, T-2 and so on. So the number says which epic we are in.
- One thing more than a task: the list of its tasks, in the right order, with what depends on what.
- In the backlog the CEO says "do this epic", and that points to its queue of tasks. `/<project>-tl TE-1` takes the next open task of that epic.
- Each epic has a folder with its own ticket and those of its tasks. One page lists all epics in order.
- A bug or a cleanup may stand without an epic. (added by the CTO)
- The list of tasks may change while we learn; the CTO keeps it. The objective and the key results change only with the CEO's word. (added by the CTO)
- There are no sub-tasks: how a Team Lead cuts up one task is their own matter. (added by the CTO)

### 2. Three questions, three answers, on every ticket
- **Objective:** what do we want to achieve? One sentence.
- **Key results:** how do we measure that we achieved it?
- **Definition of done:** what must be finished technically? A list to tick off.

They come true at different times. An epic is first **built** (its definition of done is met) and later **achieved** (its key results are true). Built but not achieved: it stays open, the CTO brings the numbers, and the CEO chooses more tasks, or closes it and says that it missed. (added by the CTO)

One common list holds for all tasks: tests green, review passed, merged, docs true, cleaned up. A ticket adds only what is special to it. (added by the CTO)

### 3. The ticket
**The must-haves.** No task enters the backlog without them: number and title; type; epic, and the key result it helps; objective; one to three key results that can be checked with yes or no; definition of done; task size; risky or not; what it depends on; state. An epic has two to four key results and the ordered list of its tasks. Its size is the sum of its tasks, and it is risky as soon as one of them is. (the last sentence: added by the CTO)

**The full ticket,** only for the next task, adds: what is there today, with its history and decisions; which files the task owns and which it must not touch; how each key result is proven; what is out of scope; the design, if it needs one. It takes the place of the brief. The approved summary goes word for word into the epic's ticket, and its tasks point to it.

What somebody finds along the way is one line on the CTO's list. It gets a ticket when it enters the backlog. For a small bug one line for each must-have is enough. (added by the CTO)

### 4. Task size
Complexity (how hard it is to know what to do) times extensiveness (how much there is to do), each 1, 2 or 3. (the scale: added by the CTO)

| | 1, one place | 2, several places | 3, everywhere |
|---|---|---|---|
| **1, the way is clear** | 1, small | 2, small | 3, normal |
| **2, some choices** | 2, small | 4, normal | 6, split it |
| **3, nobody knows yet** | 3, normal | 6, split it | 9, split it |

- Both numbers are always shown. At 1 x 3 a program does as much as possible, and it is counted that nothing was missed. At 3 x 1 the Architect designs first.
- "Risky" is a mark of its own: design first and two readers, however small the task is.
- What is too big for one task becomes several tasks, or an epic.
- Size is a judgement, not a promise of time. After each task it is compared with how it really went.

### 5. The queue
- At least the next ten tasks, taken from the backlog in its order: epics in order, and tasks without one between them. The CTO keeps it, the Architect checks it.
- Only the next ticket is full. While that task is being built, the CTO fills in the one after it, so nobody waits.
- The CTO may add bugs and cleanups that repair something already promised. A regular cleanup task is always in it.
- A switch pauses the queue, with the reason. The CEO or the CTO can use it.

### 6. One flow for every task
1. Look at the board, clean up if needed.
2. Take the task. Is it still wanted, still true, and not solved already?
3. Read the ticket, its epic and the part of the project it touches.
4. Build. If it is risky or its complexity is 3, the design comes first.
5. Finish: tick off the definition of done, and try each key result for real.
6. Report: each key result with its proof, what was not done, what waits for the CEO.
7. Next task, in a fresh context.

After the last task of an epic the whole is tried as one, its definition of done is ticked off, and the CEO gets one report. Then the next epic begins, while the key results of this one are being measured. (added by the CTO)

Small tasks get one short review, normal ones the full review, risky ones two readers. After two failed rounds the task is made smaller, done another way, or dropped.

### 7. Starting a Team Lead
`/<project>-tl` alone takes the next task. With a number, a name or a sentence it takes that one, and it asks if nothing fits. It first reads one page of what the code does not show. There are three Team Leads at most, only for work that really splits; the queue hands out the tasks, and no two work on the same files.

### 8. The glossary
One lasting file in each project. The words of the flow come with ATRIO and are the same everywhere; each project adds its own below them.

| Word | Meaning |
|---|---|
| Task | Any piece of work: epic, feature, bug, cleanup, docs, research. |
| Epic | A task that holds other tasks, in order, for one objective. |
| TID | Only the number: T-1 for a task, TE-1 for an epic. It never changes and is never used again, even when a task moves to another epic. |
| Task ticket | The card with everything about the task. It is the contract. |
| Must-haves | What each ticket needs to enter the backlog. |
| Full ticket | The ticket of the next task, ready to build. It replaces the brief. |
| Objective | What we want to achieve. |
| Key results | How we measure that we achieved it. |
| Definition of done (DoD) | The technical list. |
| Built, achieved | Built: the DoD is met. Achieved: the key results are true. |
| Task size | Complexity x extensiveness. |
| Backlog | All epics in order, and the tasks without one, until they are done. |
| Queue | The next ten tasks of the backlog. |

### 9. Reports to the CEO
- Every report is an HTML page, with one or two lines and the link in the chat.
- Decisions on it work the same way everywhere: pick, note, copy, paste. This becomes part of ATRIO, for every project.
- Later the plugin and VS Code show epics, queue and tickets, and take the CEO's answer directly.

## So what
The CEO steers on two levels: which epic comes next and, when they want to, which task. For each it can be seen why it is done, whether it is built, and whether it achieved what it promised.

**What speaks against it.** The CTO found no study that tested a design like this as a whole, so now and then a plain session does the same task beside ours. Many must-haves can turn into paperwork. Some key results need a short word from the CEO after a task. Several Team Leads save time but cost more.

## Now what
- The Architect designs the tickets, the folders, the queue, the switch and the start of a Team Lead.
- ATRIO 2.10 becomes the first epic, TE-1, as the trial. VS Code follows as TE-2.
- The new words of 2.10 come later than planned, since they take this in. The meeting window and the short `/atrio` window do not wait, and what is in work goes on.
- In `2026-12-25-directive-atrio-2-10.md` the word "brief" now means the ticket. Until the tickets work, briefs go on as they are.
- ATRIO's own rules and a release still need the CEO's second yes on the finished text.

**Not now:** GitHub issues or Jira as the home of the tickets.

## TE-1 as approved
**Objective:** Ori thinks freely, decides with understanding, and gets what he meant.

**Key results:** (1) For 9 of 10 finished tasks he says: this is what I meant. (2) He can say of each of them what was built and why. (3) In a week of real use he did not open ChatGPT for this, without having decided to.

**Definition of done:** every task is done, or dropped with a reason; the whole was tried once as one, from meeting to merge; all tests are green on Windows, Linux and macOS; the docs say what is true; released, with his yes.

**Tasks, in order:** the meeting window; the Team Lead may build himself; a program records the review; the CTO can keep the CEO's page up to date; a turn ends without needless paper; the merge tool knows normal and risky; the hand-over says what to write; the hand-over tried live; the new words for all roles; the three bugs. The design of this directive adds its own tasks to the list.
