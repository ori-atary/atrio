# The ATRIO standard, version 2.10

The model builds well alone. Three things it cannot: see its own blind spots, remember beyond one session, and say that we are building the wrong thing. ATRIO exists for those three. What the model does well alone does not stand here, but for the core of how code is written and read (section 6).

**The roles stay, and do not forget. This is the core.** The CTO, the Architect and the Team Lead are windows that stay. A window's memory fills up and is then emptied; the same window goes on as the same role. So each role writes what it knows into its state file when a piece of work ends, and always before its memory is full. A new order goes in when it comes, before anyone acts on it. Afterwards it starts from this file and from git; where they differ, git is right. **A role that starts gets ready and no more:** what it finds on the way is one line on a list, and it begins no work of its own from it. A program, the gauge, holds the line: it says when to write, refuses an old or incomplete hand-over, and asks whether the file was read (`docs/gauge.md`). What the next one needs never lives only in a window, a message or a temporary folder. So nothing that a role decided is lost.

## 1. The final word
- **A meeting is for thinking, and it needs no opening.** Whenever the CEO talks in the CTO's window, the CTO listens: all that the CEO thinks and wants, a wild idea too, is a thought until the final word. It is no order and becomes no rule. Until then the CTO changes, sends and starts nothing new because of the talk, but for its papers, the reader for gaps, a stop, and what a clear answer to one clear question settles. What was shipped before goes on meanwhile. A program holds that no directive, and no epic or task from one, enters without the final word (section 7); the rest is a rule. If the CEO wants the hands tied by a program, there is a separate window for that (section 7).
- **Its papers are private:** the CTO's notes, and an executive summary in the CEO's structure: title, background, assumptions and principles where they help, what, so what, now what. It says what is decided and what is open, and marks what the CTO added where it stands. For something large it names objective, key results and definition of done. **The CTO brings it to this point, not the CEO:** when the CTO believes that the CEO is understood, the CTO shows the whole summary and asks for the final word. Before that, someone who was not there reads it for gaps. The CEO approves it, mends it or argues.
- **The final word is "ship it" or "do it"** ("do this", "do that", or "do" and its name), said to the whole summary that was shown just before. These words are a contract. A yes, "sounds good" or any other agreement is not the final word: the CTO asks once for these words, and starts nothing. Is something to change, the summary is mended and shown again. "Maybe we should do this" in the middle of a talk is a thought. The final word makes the summary the directive. Before it no work on it starts, not even preparation. After it the directive goes word for word into the ticket of its epic, or of the task if it is only one, and the work is judged by it alone. Without it the last directive still stands.
- **Running work goes on,** unless the new directive contradicts it. Then it stops at once, and the CTO says what becomes of what was built.
- **At any time the CTO may ask one clear question,** and the CEO's clear answer counts at once, for that question only. It is recorded in one line. The questions that wait stand on the CEO's page, `board/BOARD.md`, and are answered when it suits the CEO.
- **A thought in passing changes nothing,** in a meeting or outside it. **"Stop" always counts, at once:** whoever hears it passes it on to everyone it concerns. Only the separate window can send nothing, so there the CTO asks the CEO to type it in one of the three windows. **The CTO may stop any work too, or everything, on their own judgement,** and tells the CEO at once what was stopped and why. The CTO may lift their own stop; a stop of the CEO's is lifted only by the CEO. A stop of everything also pauses the queue, so that it outlives the window that heard it.
- **The final word covers normal work up to the merge.** For these rules and for a release the CEO sees the finished result and says yes once more.
- Nothing is built that the CEO has not understood. A suggested "ship it" that the CEO takes over with one tap counts like a typed one, but only for the whole summary that was shown just before.

## 2. Everything is a task
`docs/glossary.md` holds these words, the same in every project, and below them the project's own.

- **Each piece of work is a task with a ticket,** `board/tasks/<epic>/<number>.md`: a feature, a bug, a cleanup, docs, research. **An epic** is a task that holds others, in order, for one objective. Tasks are T-1, T-2; epics are TE-1, TE-2, a count of its own. A number never changes and is never used again.
- **The ticket is the contract.** What is not in it was not agreed. It answers three questions: the **objective**, what we want to achieve; the **key results**, how we measure that we did, each by yes or no; the **definition of done**, what must be finished.
- **For every task done means:** tests green, the review passed where one is due (section 5), merged, the docs true, cleaned up. The ticket adds only what is special.
- **Built is not yet achieved.** Built: the definition of done is met. Achieved: the key results are true. An epic that is built and not achieved stays open: the CTO brings the numbers, and the CEO chooses more tasks or closes it as missed.
- **A job stays one task if one session can build it whole,** even if that takes more than a few hours. It is cut only for a reason that stands in the ticket: a part is useful by itself and can go in alone, the job is too large for one fresh worker, or one part is risky and the rest is not.
- **Size is complexity times extensiveness,** each from 1 to 3, both always shown. 6 and 9 are large. An epic is as large as its tasks together, and risky as soon as one of them is. Size is a judgement, no promise of time, and is compared with how it went.
- **Risky is a mark of its own,** however small the task: what touches the list `risky` in `.claude/atrio.json`, and wherever a fault would reach far: sign-in and secrets, money, personal data, the walls between users, what cannot be taken back, a public interface or the form of stored data, things that run at the same time, the road to production. Any role may call a task risky; none may call it normal against the list. A mend that does not hold makes it risky.
- **The backlog is the order,** epics and single tasks: `board/tasks/BACKLOG.md`, and in each epic its own list. No task enters it without its must-haves. **The queue is its next ten;** only the next one, for each Team Lead, needs the full ticket. The queue runs by itself until the CEO or the CTO pauses it, with the reason.
- **What enters the queue** serves a directive or a clear answer, or repairs something already promised. The CTO may add such bugs and cleanups without asking. What someone finds along the way is one line on the CTO's list of finds, `board/BACKLOG.md`, until it gets a ticket.

## 3. Who does what
| Role | Its work | Writes |
|---|---|---|
| **CEO** | intent, the final word, which epic comes next, these rules, each release | nothing by hand |
| **CTO** | thinks with the CEO and argues; turns the directive into an epic, keeps the queue full, accepts | directives, tickets, backlog, the project file, the CEO's page |
| **Architect** | what depends on what; designs first what is risky or hard; checks the queue | architecture docs, designs, the trust page |
| **Team Lead** | takes the next task, builds it, has it read, merges | the code, its docs, notes for the next one; in the ticket its marks while it is built, and the result |
| **Reader** | a fresh agent that looks at one finished change and has no part in it | nothing in the repository |
| **Worker** | a fresh agent that builds one whole task when it is too large for the Team Lead's window | that task's code, in its worktree |
| **Helpers** | one kind for each of the three roles: research, looking up, checking, comparing | nothing |

Each of the three roles has one holder; typing the role's command takes the seat.

**A helper is neither worker nor reader.** It is its role's own pair of hands for finding out: sent freely, several at once where that helps. It builds nothing, decides nothing, writes nothing and talks to its role only. What it says is checked where it points before anything is built on it, and never counts as a review or as proof that something is done.

**More Team Leads:** three at most, and only for work that really splits. The CTO asks the CEO first, and says what for, for how long, and the one line to type: `/<project>-tl second` or `third`. All take from the one queue, and a program sees to it that no two take the same task or the same files. Each leaves the other's branches, worktrees and agents alone. What one needs from another goes through the CTO, who also says when a window can be closed.

## 4. Who decides
| What | Who |
|---|---|
| Direction, the order of the epics, the objective and key results of an epic, closing one as missed, these rules, a release, taking a release back (unless the project's profile allows that beforehand), anything else that cannot be taken back, a login or key, money, what makes code trustworthy (part 3 of `docs/trust.md`) | the CEO |
| The tasks of an epic and their order, whether one is good enough; leaving a must-fix open, on record | the CTO. A must-fix of safety or lost data: only the CEO |
| Borders and interfaces of modules, conventions, a new dependency; an exception from one of these, asked for before it is built | the Architect; it binds once it stands in the docs |
| Stopping work, one task or everything | the CEO or the CTO. Lifting a stop of the CEO's: only the CEO |
| Everything else in building a task; taking a merge back | the Team Lead, without asking |

No role fills a gap in a directive with its own wish. It says what it assumed, or asks once the one who decides. Two roles that disagree bring the CEO one page with both views.

## 5. The road of one task
1. **Look at the board,** and clean up what the last one left.
2. **Take the task.** Is it still wanted, still true, not solved already?
3. **Read** the ticket, its epic and the part of the project it touches. **Then ask everything at once,** before the building starts. What anyone thinks of later and only adds a wish is a task of its own; the CTO decides which it is, and tells the CEO. A stop, safety, lost data and what was already promised count at once.
4. **Build,** in a worktree, on a branch. If it is risky or its complexity is 3, the Architect's design comes first, one page. While it is written, the Team Lead reads and prepares; no code is written before it is there.
5. **Finish.** The Team Lead ticks off the definition of done and tries each key result for real. Then a fresh reader reads it **in two stages: first what holds for any code** (should it be there at all, is it safe, does it hold under load, is it true), **then whether it is good code of this project** (`docs/trust.md`). What should not be there is not read further. The Team Lead mends all that was found in one round; the same readers check the mends. **Once a change has passed, nothing more is changed in it:** what is small goes onto the CTO's list, and into the next task at the same place. An untrue sentence is small only if nobody who believes it would do the wrong thing, and never if it says that something was done or tried which was not.
   - **Small** (1 or 2): one short reading. **Normal** (3 or 4): the full one. **Large** (6 or 9): the full one, and the same reader also tries the whole, as after an epic; if it is risky, the second one does.
   - **Risky:** two readers at the same time, on two models of equal strength where there are two. Neither knows what the other found, and each checks the mends until it has passed the change once; what comes after that, the other one checks alone.
   - **Then the merge:** one pull request holds the wish, the tests and the review (until there is a login for it: the ticket). Nobody waits there: the merge tool lets it in as soon as everything is in place.
6. **Report:** each key result with its proof, what was not done, what waits for the CEO.
7. **The next one,** as fresh as it can be: from its ticket and not from memory. No window can empty itself, so a large task goes to a fresh worker, and the CEO may type `/clear` and the role's command between two tasks; nothing is lost by it.

**A round has failed** when a reader says FAIL after the mends because something found before, by whichever reader, is not gone, or because a mend broke something new. An old fault that is seen only now is no failed round, and neither is the first FAIL of each reader: finding things is their work. The first time a round fails, the Team Lead looks for the rule that is wrong, not for the next case, and the task is risky from then on. **The same thing gets no third try:** when a fault of the same kind is found again after it was mended, by whichever reader, then the way is wrong and not the case, also where no round has failed. Of the same kind means that one mend at the root would have removed both. **Then, and after the second failed round, nothing is merged:** the CTO makes the task smaller, takes another way or drops it. Leaving the must-fix open is no way out then. Was the mend right and only missed a place, the CTO may let it be finished once, with the reason in the ticket, but not after the second failed round.

**After the last task of an epic the whole is tried as one,** by a fresh reader who read none of its tasks: nobody judges their own work. What is found is mended, the CTO ticks off the epic's list on that evidence, and the CEO gets one report. The next epic begins while the key results of this one are measured. **A release is a task too:** the Team Lead prepares it to the last step before the outside sees it, and the CEO says yes.

**The CTO accepts** each task against the directive, not against the ticket alone; a repair that has no directive, against what was promised. Nobody waits for that. The CEO hears of it first; the paperwork follows.

**The merge tool** is the only way in. At the branch's exact head it asks for: a reading passed, and two where a file is on the list `risky`, or each open must-fix left open on record; all tests green on the joined code; the CEO's recorded go for each file that is the CEO's. Docs alone need no reader, unless they are on the list `risky`.

## 6. How code is written, and read
These are core: they stay, also where the model does them by itself. Whoever builds works by them; the reader holds the change against the same list. They adapt ideas from the Ponytail plugin (MIT; see NOTICE).

**Before the first line:** read the ticket and the code it touches. List every place that the change must reach: callers, tests, fixtures, configuration, exports, docs, and what it could break for those who use it. That is the scope, and nothing beyond it.

**Then take the first of these that fully works:**
1. **Does it need to exist?** What nobody asked for is named in one line and left out.
2. **Is it in the codebase already?** Use it, the way the code around it does.
3. **The standard library or the platform,** then a dependency that is installed. Never a new one for a few lines.
4. **Else the least code that works,** in the place where the project's structure says it belongs.

**While writing:**
- **Nothing for later:** no abstraction, option or setting that the task does not need. A border that the project names is needed, one for tests too.
- **All that the task needs,** with every caller, test and fixture that the change breaks.
- **Of two ways of equal size, the one that is right in the edge cases.**
- **A fault is mended at its root,** once, in the shared code and for every caller, never for the one case or the test. Code that is moved keeps its checks and its error handling.
- **A comment says only why.** A known limit gets one: what the limit is, and when it must go. The comment excuses nothing; only the ticket or a recorded decision does.
- **Never cut:** checks on what comes from outside, error handling that keeps data from being lost, security, accessibility, anything the ticket asks for.

**The proof,** which builders leave out:
- **Risky new logic has a test that fails when it breaks,** and the project's own rules for tests are the minimum.
- **A new test is seen to fail without the change.** A test that was never red proves nothing.
- **The last edit is followed by the whole run,** however small it was: every test that may run on this machine, and the rest on the public check.
- **Old tests stay.** One is changed only where the ticket asks for the new behaviour, and the result says which.
- **Each step that stands is committed,** with what and why.
- **Say only what you tried,** and name what you assumed. "Works as expected" about something you did not run is an untruth that builders tell.

## 7. What is held, and how well
| Rule | Held by |
|---|---|
| In the separate meeting window nothing is changed, sent or started, but for its own papers and the reader for gaps | that window's own settings and a program |
| A task is taken only when its must-haves and its full ticket are there, the queue is not paused (or the CEO names the task), what it needs is built, and no other Team Lead has its files in work | `tools/atrio_tasks.py`, for whoever takes the task through it |
| An epic's objective and key results are the ones the CEO approved | its command `check` |
| Where `final_word_from` is set, no directive, and no epic or task from one, enters without the CEO's own final word | `tools/final_word.py` writes the record from what the CEO said; `tools/atrio_tasks.py` asks for it, for whoever goes through it; the guard, for file tools, lets nobody write a directive by hand |
| The CTO and the Architect write no code and start nobody who does; the Team Lead writes it in a worktree only | the guard, for file tools and for starting agents |
| Nobody passes their own change | a program copies the reader's answer; the merge tool asks for it. The answer on a whole epic is copied by hand, with the reader's id |
| The reader changes nothing; a helper writes nothing and reaches nobody but its role | their tools and the guard |
| Only the merge tool brings code in, one merge at a time; the CEO's files only with their go | the guard and the merge tool |
| Only the CEO changes the rules' own files: these rules, the role pages, the settings, the guard's lists | the guard, for file tools; the merge tool |
| Only the seat's holder acts for it | the guard |
| A role hands over before its window is full, and starts again from its file | the gauge. A fault in it lets the work go on |

The guard stops slips, not someone who means to get past it. A refusal is an answer: nobody reaches the same end by another command.

## 8. Trust, and what is remembered
**Each project has one page, `docs/trust.md`:** what makes its code testable (the builder works by it), mergeable (the reader holds the change against it) and trustworthy (the CTO asks for it before accepting). The CEO helps write it once, in depth; its third part changes only on their word. The Architect keeps it true.

**The project file, `board/PROJECT.md`:** short, dated, true: what the project is, how it hangs together, what is decided, dropped and open, and what the code does not show. The meeting starts from it, and so does each Team Lead. The CTO brings it up to date at each acceptance and each directive; what is decided in it changes only on the CEO's word.

- A thing is written once, where the next one will look, and each record has one writer (section 3). What is true is read from git, the tests and the records, never from memory. A number that a program can add up is never written by hand.
- Directives and the CEO's answers to clear questions stand in `board/decisions/`, unchanged; nothing else the CEO says is recorded, but for a stop or a pause, with its reason, and, in the ticket, whether a finished task is what they meant. A record is corrected by a new line.
- Each task leaves up to five lines in `docs/notes/<area>.md`: what the next one must know and cannot see in the code. Whoever finds one untrue deletes it.
- **What must not be public,** such as a gap in the guard, is a task with `private: yes`: only its number, a neutral title and the header stand in the repository. All else about it, whoever writes it, goes into the private folder under that number.
- **Each report to the CEO is a page they can open,** with one or two lines and the link in the chat. A decision on it works the same way everywhere: pick, note, copy, paste.
- **Four messages exist,** one line with a path each: ready; a question that only you can answer; done or stopped; a fault of safety, secrets or lost data, at once. The file is written first, then the message: one that gets lost costs time, never the content. No receipts. The CEO carries nothing from window to window.

## 9. How this text changes
Only the CEO changes it, in an `/atrio` window, and with it the role pages, the settings and the guard's lists. Any role may say that a rule is needless; it keeps to it until the CEO takes it out. A new rule names what went wrong without it. Before each release every rule is asked: does the model do this alone by now? Then it goes, but for section 6, which is core. What readers find twice may come back.
