# The new words for the CEO's one window: T-52, T-59, T-60 and CEO-76

A draft by the Architect, 2026-12-31, brought up to date on 2027-01-01: the words on the comparison with a plain session (T-51) are out and come later, so nothing here waits for a program or a trial. **In force since 2027-01-01, all four parts, T-52, T-59, T-60 and CEO-76:** in the standard and on our own pages since `6d0e6e81`, in the templates for other projects since `05ff0755`. Where two items below change the same sentence, the later one counts. The words of T-51 are not here and not in force. What follows is the page as the CEO read it before. The reasons: `docs/consults/T-52.md`, `docs/consults/T-60.md`, the ticket of T-59 and `board/decisions/asks/CEO-76.md`.

## Why it takes so long today, and what you said yes to
**What happened in T-42:** it was built in 73 minutes. Then it was read and mended for seven hours. The first two readings found 15 must-fixes, among them a secret that could be committed and files that were lost for good, so reading paid off. But after them it failed four more times, and in three of those a mend had brought the fault in. All that came after both readers had passed it, at 07:57, took almost two hours more.

**Four answers of yours of 2027-01-01 are in the words below** (`board/decisions/2027-01-01-yes-four-of-five-against-waiting.md`), points 3 to 6 of the next part. A fifth, that the Team Lead waits only for answers that would change the whole job, is not in: not now.

**Two more, without words yet,** since they change more than these pages. 25 of our 35 finished tasks counted as risky, seven of them of the smallest size, and each then needs a design and two readers: a shorter list, or no design for the smallest, would save the most. And a reader whose memory was emptied between two readings is refused by the program, so a new one starts from the beginning; in T-42 that happened once.

## What changes for you
1. **A job stays one task if one session can build it whole** (T-60). It is cut only for one of three reasons, and the reason stands in the ticket. So you get fewer and larger tasks, and wait less for each job.
2. **What a reader has passed is not touched any more** (T-60). Small flaws wait on the CTO's list for the next task at that place.
3. **An untrue sentence stops a merge only if it does harm** (T-60, your answer 2): if someone who believes it would do the wrong thing, or if it claims a try that nobody made. Any other goes onto the list. This replaces what your directive of 31 December said on it.
4. **Of two readers, the one who has passed a change is not asked again** (T-60, your answer 1). The other one checks the mends that are left.
5. **A large task is tried as a whole before its merge, without an extra reader** (T-60, your answer 3). The one who reads it does that too; of two, the second.
6. **After the mends nobody searches the whole anew** (T-60, your answer 4). What was there before and is seen only then stops the merge only if it loses data, opens a gap in safety or makes a key result untrue.
7. **All questions come before the building starts** (T-60). A wish that comes later, yours too, becomes a task of its own, and the CTO tells you. Your "stop", safety, lost data and what you were promised count at once.
8. **You hear that a task is finished before the papers are written** (T-52). For a few minutes the project file is behind what you were told.
9. **A window that you open is ready, and waits for you** (T-52). It begins no work that it found by itself. The Team Lead still takes the next task from your queue.
10. **The reader holds each change against what the organisation around a project demands,** and the worker builds by it (T-59). Your answers at the set-up stand in the project's profile, under "Hard rules".
11. **The same thing gets no third try** (CEO-76, with what you added). A fault of the same kind that is found again after it was mended sends the task back to the CTO at once, whoever found it. Was the mend right and only missed a place, the CTO may let it be finished once, with the reason in the ticket. And it is clear when a round of mends has failed: when something found before is not gone, or a mend broke something new. An old fault that is seen only now is no failed round. After two failed rounds a task goes back to the CTO as before, without that way out.

Two readers work at the same time, and the Team Lead prepares while a design is written (T-52). The Team Lead also tries each key result before the reading and not after it (T-60). You notice only that it takes less time.

**What stays:** no code before the design, two readers for risky work, each must-fix checked by the one who found it, your yes to these rules and to each release.

**The price:** a fault in one part of a large task is found at the end and not in between. Small flaws stay a little longer, harmless untrue sentences too, and so does an old fault that is seen late and is not serious. A task goes back to the CTO more often: one mend that did not hold is enough, where it took two until now. Old faults of different kinds, found one after another, do not send it back by themselves; the CTO can step in at any time. Whether tasks get faster as a whole, T-61 measures.

## What must be there before the window
The branch of T-60 is ready: the templates with these words, and `tools/atrio_tasks.py`, which no longer refuses a task of size 6 or 9. Nothing else.

*Tried on 2027-01-01 in a copy of `main`:* each old sentence stands once in our page and once in its template, no page names `tools/atrio_plain.py`, and the tests of the pages are green, 173 of 173. *Not tried:* the whole suite with these words, and a task that goes by them.

## The words
Our own pages and their templates for other projects get the same words. How the two parts that change most read then, whole, stands at the end of this page. What is quoted with "..." is only the end or the beginning of the sentence. The words of **T-60** build on those of T-52, so some of them change a sentence that is itself new here. Those of **CEO-76** stand by themselves and can go in with or without the others.

### The standard, its opening

- **T-52**, after "... and from git; where they differ, git is right." comes:

  > **A role that starts gets ready and no more:** what it finds on the way is one line on a list, and it begins no work of its own from it.

### The standard, section 2

- **T-60**, before "- **Size is complexity times extensiveness,**" comes:

  > - **A job stays one task if one session can build it whole,** even if that takes more than a few hours. It is cut only for a reason that stands in the ticket: a part is useful by itself and can go in alone, the job is too large for one fresh worker, or one part is risky and the rest is not.

- **T-60**, in place of

  > 6 and 9 are split.

  comes:

  > 6 and 9 are large.

### The standard, section 5

- **T-52**, after "... is 3, the Architect's design comes first, one page." comes:

  > While it is written, the Team Lead reads and prepares; no code is written before it is there.

- **T-52**, in place of

  > **Risky:** then a second reader, a new one, who does not know what the first one found, on another model of at least equal strength where there is one.

  comes:

  > **Risky:** two readers at the same time, on two models of equal strength where there are two. Neither knows what the other found, and each checks the mends until it has passed the change once; what comes after that, the other one checks alone.

- **T-52**, after "... directive, against what was promised. Nobody waits for that." comes:

  > The CEO hears of it first; the paperwork follows.

- **T-60**, after "... epic and the part of the project it touches." comes:

  > **Then ask everything at once,** before the building starts. What anyone thinks of later and only adds a wish is a task of its own; the CTO decides which it is, and tells the CEO. A stop, safety, lost data and what was already promised count at once.

- **T-60**, in place of

  > 5. **Finish.** A fresh reader reads it

  comes:

  > 5. **Finish.** The Team Lead ticks off the definition of done and tries each key result for real. Then a fresh reader reads it

- **T-60**, in place of

  > The Team Lead mends; the same reader checks the mends. **Small** (1 or 2):

  comes:

  > The Team Lead mends all that was found in one round; the same readers check the mends. **Once a change has passed, nothing more is changed in it:** what is small goes onto the CTO's list, and into the next task at the same place. An untrue sentence is small only if nobody who believes it would do the wrong thing, and never if it says that something was done or tried which was not.
  >    - **Small** (1 or 2):

- **T-60**, in place of

  > **Normal** (3 or 4): the full one. **Risky:**

  comes:

  > **Normal** (3 or 4): the full one. **Large** (6 or 9): the full one, and the same reader also tries the whole, as after an epic; if it is risky, the second one does.
  >    - **Risky:**

- **T-60**, in place of

  > and each checks the mends until it has passed the change once; what comes after that, the other one checks alone. Tick off the definition of done and try each key result for real. Then the merge:

  comes:

  > and each checks the mends until it has passed the change once; what comes after that, the other one checks alone.
  >    - **Then the merge:**

- **CEO-76**, in place of

  > **A round has failed** when a reader says FAIL again on the mends of its own findings. The first FAIL of each reader is no failed round: finding things is its work.

  comes:

  > **A round has failed** when a reader says FAIL after the mends because something found before, by whichever reader, is not gone, or because a mend broke something new. An old fault that is seen only now is no failed round, and neither is the first FAIL of each reader: finding things is their work.

- **CEO-76**, in place of

  > **After the second failed round nothing is merged:** the CTO makes the task smaller,

  comes:

  > **The same thing gets no third try:** when a fault of the same kind is found again after it was mended, by whichever reader, then the way is wrong and not the case, also where no round has failed. Of the same kind means that one mend at the root would have removed both. **Then, and after the second failed round, nothing is merged:** the CTO makes the task smaller,

- **CEO-76**, after "Leaving the must-fix open is no way out then." comes:

  > Was the mend right and only missed a place, the CTO may let it be finished once, with the reason in the ticket, but not after the second failed round.

### Team Lead

- **T-52**, after "... state file yet: write it first, then read it." comes:

  > Read all of these with the Read tool: `booted` counts nothing else. What you find on the way is one line to the CTO, and no work of yours.

- **T-52**, after "None is full: the same line, and wait." comes:

  > **Is it only the design that is missing,** prepare: read the ticket and the code, hold its facts against it, run the tests of the place once, and tell the Architect what you found. No worktree and no code. The Architect sends you the design's path too: write it under `## Design` if the CTO has not, commit, and take the task.

- **T-52**, in place of

  > The same reader checks the mends. Risky: then a second reader, on the model that `LOCAL.md` names for it (none named: a fresh agent on the same model), who is told that it is the second and nothing of what the first one found.

  comes:

  > The same reader checks the mends.
  > - *Risky: two readers,* started together on the same head, the second on the model that `LOCAL.md` names for it (none named: the same model). Tell each only whether it is the first or the second; the second runs the tests of the place, not all. If one stops at "should it be there", stop the other. When both have answered, mend everything in one round. Then each gets the new head and its own findings, nothing of the other's, and checks what changed. **Who has passed is not asked again:** later mends are checked by the one whose must-fix they mend, who must have read the head that the other one passed (`docs/merge-tool.md`, "A risky change").

- **T-52**, in place of

  > Then `built <TID> --went <complexity>x<extensiveness>`, as it really was, your state file, and one line to the CTO with the path.

  comes:

  > Then `built <TID> --went <complexity>x<extensiveness>`, as it really was, and at once one line to the CTO with the path. Your state file comes after it.

- **T-60**, in place of

  > and tell the Architect what you found.

  comes:

  > tell the Architect what you found, and ask the CTO everything at once, as step 3 below says.

- **T-60**, after "... never from what you remember of the last one." comes:

  > **Then ask everything at once:** one line to the CTO with the path of your questions, each with what you propose, and `wait` for the answers before you build. Have you none, go on.

- **T-60**, this goes:

  > ~~- *Tick off* the definition of done, and try each key result for real, the way a user would.~~

- **T-60**, before "- *Read by a fresh pair of eyes.*" comes:

  > - *Tick off* the definition of done as far as it can be true before the merge, and try each key result for real, the way a user would. It comes before the reading, because after it nothing is changed any more.

- **T-60**, in place of

  > A small should-fix is mended, another goes into the result.

  comes:

  > **Have all of them passed it, change nothing more:** each should-fix goes into the result, and from there onto the CTO's list. Is a round of mends due anyway, mend the small ones in it. An untrue sentence is a must-fix, however short.

- **T-60**, in place of

  > (`docs/merge-tool.md`, "A risky change"). Does a reader say FAIL again on the mends, the round has failed:

  comes:

  > (`docs/merge-tool.md`, "A risky change").
  > - *Large (6 or 9):* tell the reader, or of two the second one, to try the whole as well. That stands in the same answer.
  > - *A failed round.* Does a reader say FAIL again on the mends, the round has failed:

- **CEO-76**, in place of

  > Does a reader say FAIL again on the mends, the round has failed:

  comes:

  > Does a reader say FAIL after the mends, the answer says of each must-fix which it is. Is one not gone, or broken by a mend, the round has failed, whoever found it. One that was there before and is seen only now is mended and does not count. After a failed round:

- **CEO-76**, in place of

  > After the second failed round the CTO decides: smaller, another way, or dropped.

  comes:

  > **Mend nothing more** after the second failed round, or when a fault of the same kind is found again after it was mended: the CTO decides: smaller, another way, or dropped. A reader says it of what they found themselves; only you see what all of them found, so hold that side by side.

- **CEO-76**, after "the CTO decides: smaller, another way, or dropped." comes:

  > For the same thing found again the CTO may also let the mend be finished once. Nobody mends before the answer.

- **T-60**, in place of

  > An untrue sentence is a must-fix, however short. The same reader

  comes:

  > An untrue sentence is a must-fix only if someone who believes it would do the wrong thing, or if it says that something was done or tried which was not; any other goes onto the list. The same reader

### CTO

- **T-52**, in place of

  > the CEO's page `board/BOARD.md` and `board/state/cto.md`.

  comes:

  > the CEO's page `board/BOARD.md` and `board/state/cto.md`, all with the Read tool: `booted` counts nothing else. What you find on the way is one line on your list, `board/BACKLOG.md`. Begin no work of your own from it before the CEO has had their turn.

- **T-52**, in place of

  > When it is there, write its path into the ticket under `## Design`: without it the task cannot be taken.

  comes:

  > Have the rest of the ticket full by then. The Architect sends the design's path to you and to the Team Lead, and whoever is first writes it into the ticket under `## Design`: without it the task cannot be taken. Read it at once: what you have against it must reach the Team Lead before much is built.

- **T-52**, in place of

  > Bring `board/PROJECT.md` up to date, in the same structure, and tell the CEO what was built and why, so that they could tell it to someone else: the result first, what it means for them, what is not done.

  comes:

  > **Then tell the CEO at once,** before any other paper: what was built and why, so that they could tell it to someone else; the result first, what it means for them, what is not done. After that, in one commit, `board/PROJECT.md` in the same structure, the CEO's page, your list and your state file.

- **T-60**, in place of

  > A task can be merged alone and takes hours, not days; there are no sub-tasks, how a Team Lead cuts one up is theirs.

  comes:

  > **One job is one task,** as long as one session can build it whole. Cut one only for one of the three reasons in section 2 of the standard, and write under `Today` which it is. There are no sub-tasks; how a Team Lead goes about it is theirs.

- **T-60**, in place of

  > It adds what is there today, with its history and the decisions;

  comes:

  > It adds what is there today, with its history and the decisions, and what your list holds about the same place, so that it is mended along with it;

- **T-60**, after "... into the ticket, and one line to their window." comes:

  > They ask everything at once before they build, so answer all of it at once. **What comes after that,** from you too, or from the Architect, and only adds a wish, is a task of its own: you decide which it is, and tell the CEO. A stop, safety, lost data and what was already promised count at once.

- **CEO-76**, in place of

  > **After two failed rounds** a task comes back to you:

  comes:

  > **After two failed rounds, or when a fault of the same kind is found again after it was mended,** a task comes back to you:

- **CEO-76**, after "It is not merged with the must-fix open." comes:

  > Was the mend right and only missed a place, you may let it be finished once, with the reason in the ticket; after two failed rounds you may not.

### Architect

- **T-52**, in place of

  > `docs/architecture.md` and `board/state/architect.md`.

  comes:

  > `docs/architecture.md` and `board/state/architect.md`, all with the Read tool: `booted` counts nothing else. What you find on the way is one line to the CTO, and no work of yours.

- **T-52**, in place of

  > is one page, `docs/consults/<TID>.md`, whose path you send the CTO, who writes it into the ticket:

  comes:

  > is one page, `docs/consults/<TID>.md`. Its path goes to the CTO and to the Team Lead at the same time, and whoever is first writes it into the ticket. While you write, the Team Lead reads the code and tells you what it found. The page says:

- **T-60**, in place of

  > Is one too large (6 or 9), or called normal against the list `risky`?

  comes:

  > Is a job cut without one of the three reasons in section 2 of the standard, or left whole though no fresh worker can hold it? Is one called normal against the list `risky`?

- **T-60**, in place of

  > - if it is too large for one task: the tasks in their order, each of which can be merged and stands alone;

  comes:

  > - if it must be cut: for which of the three reasons in section 2, and the tasks in their order, each of which can be merged and stands alone;

- **T-60**, before "A design that shows a gap in the guard ..." comes:

  > **Once the building has begun,** a later thought of yours that only adds a wish goes to the CTO, and not into the design.

### Reader

- **T-59**, in place of

  > Does it go against a decision (`board/decisions/`) or a border (`docs/architecture.md`)?

  comes:

  > Does it go against a decision (`board/decisions/`), a border (`docs/architecture.md`) or a rule that the project or the organisation around it sets (`.claude/atrio/PROFILE.md`, "Hard rules")? Where a rule stands elsewhere and only its place is named, read it there; if you can't, say so under what you did not check.

- **T-52**, in place of

  > **As the second reader** you are told only that you are the second. Do not look for what the first reader found, in `board/reviews/` or in the commit messages, before you have written your own findings.

  comes:

  > **A risky change has two readers at the same time.** You are told only which one you are. Do not look for what the other found, in `board/reviews/`, in the ticket or in the commit messages, before you have written your own findings; after the mends you get your own again, and nothing of the other's.

- **T-60**, in place of

  > *Normal* (3 or 4): everything above, once.

  comes:

  > *Normal or large* (3 to 9): everything above, once.

- **T-60**, in place of

  > *Must fix:* wrong, unsafe, untrue, a place not reached

  comes:

  > *Must fix:* wrong, unsafe, a place not reached

- **T-60**, after "No taste of your own, no "might"." comes:

  > **Only a must-fix makes a FAIL.** With should-fixes alone it is PASS-WITH-MINORS, and then nothing more is changed in it: they wait for the next task at that place. So never call small what has to be right before the merge. An untrue sentence is a must-fix if someone who believes it would do the wrong thing, or if it says that something was done or tried which was not. Any other is a should-fix.

- **T-60**, after "No header: nothing is merged on it." comes:

  > **With a large task** you do the same before the merge, as a part of your reading and in the same answer: its ticket in place of the epic's, and a copy of the head you were given.

- **CEO-76**, after "Did the mend break something new?" comes:

  > Say of each must-fix which it is: not gone, broken by a mend, or there before and seen only now. Say too when it is of the same kind as one you found before, so that one mend at the root would have removed both.

- **T-60**, after "Is each finding gone at its root?" comes:

  > **Do not search the whole anew.** An old fault that you see only now is a must-fix only if it loses data, opens a gap in safety or makes a key result untrue; any other is a should-fix.

### Worker

- **T-59**, after "... must not run on this machine, stand in `.claude/atrio/PROFILE.md`." comes:

  > Its "Hard rules" hold for your change too: what the project and the organisation around it forbid, demand or want reused. Where only the place of a rule is named, read it there; if you can't, say so at the end.

## The two parts that change most, as they read then

### The standard, section 5, points 3 to 5

3. **Read** the ticket, its epic and the part of the project it touches. **Then ask everything at once,** before the building starts. What anyone thinks of later and only adds a wish is a task of its own; the CTO decides which it is, and tells the CEO. A stop, safety, lost data and what was already promised count at once.
4. **Build,** in a worktree, on a branch. If it is risky or its complexity is 3, the Architect's design comes first, one page. While it is written, the Team Lead reads and prepares; no code is written before it is there.
5. **Finish.** The Team Lead ticks off the definition of done and tries each key result for real. Then a fresh reader reads it **in two stages: first what holds for any code** (should it be there at all, is it safe, does it hold under load, is it true), **then whether it is good code of this project** (`docs/trust.md`). What should not be there is not read further. The Team Lead mends all that was found in one round; the same readers check the mends. **Once a change has passed, nothing more is changed in it:** what is small goes onto the CTO's list, and into the next task at the same place. An untrue sentence is small only if nobody who believes it would do the wrong thing, and never if it says that something was done or tried which was not.
   - **Small** (1 or 2): one short reading. **Normal** (3 or 4): the full one. **Large** (6 or 9): the full one, and the same reader also tries the whole, as after an epic; if it is risky, the second one does.
   - **Risky:** two readers at the same time, on two models of equal strength where there are two. Neither knows what the other found, and each checks the mends until it has passed the change once; what comes after that, the other one checks alone.
   - **Then the merge:** one pull request holds the wish, the tests and the review (until there is a login for it: the ticket). Nobody waits there: the merge tool lets it in as soon as everything is in place.

### Team Lead, point 5

**5. Finish.**
- *Tick off* the definition of done as far as it can be true before the merge, and try each key result for real, the way a user would. It comes before the reading, because after it nothing is changed any more.
- *Read by a fresh pair of eyes.* Before each push run `<PY> tools/premerge.py private`: a pushed branch is public. Start one fresh `atrio-reviewer` with the ticket, the branch, the head, the size, whether it is risky, and the machine's rules; nothing of what you think. After each of its verdicts, the first, the one on the mends and the second reader's: `<PY> tools/record_review.py <agent id>` before you say anything more to it, then commit and push the record. The merge tool reads it from `main`. Only a stop at "should it be there" is not recorded before the CTO has answered.
- *Mend.* A must-fix is mended or goes to the CTO; you never overrule one. So does a reader's stop at "should it be there": the CTO agrees, or overrules it with a dated line in the ticket. Then the same reader reads on to the end, and that answer is the one you record: the program takes one record from a reader for each head. **Have all of them passed it, change nothing more:** each should-fix goes into the result, and from there onto the CTO's list. Is a round of mends due anyway, mend the small ones in it. An untrue sentence is a must-fix only if someone who believes it would do the wrong thing, or if it says that something was done or tried which was not; any other goes onto the list. The same reader checks the mends.
- *Risky: two readers,* started together on the same head, the second on the model that `LOCAL.md` names for it (none named: the same model). Tell each only whether it is the first or the second; the second runs the tests of the place, not all. If one stops at "should it be there", stop the other. When both have answered, mend everything in one round. Then each gets the new head and its own findings, nothing of the other's, and checks what changed. **Who has passed is not asked again:** later mends are checked by the one whose must-fix they mend, who must have read the head that the other one passed (`docs/merge-tool.md`, "A risky change").
- *Large (6 or 9):* tell the reader, or of two the second one, to try the whole as well. That stands in the same answer.
- *A failed round.* Does a reader say FAIL after the mends, the answer says of each must-fix which it is. Is one not gone, or broken by a mend, the round has failed, whoever found it. One that was there before and is seen only now is mended and does not count. After a failed round: look for the rule that is wrong, not for the next case. **Set `risky: yes` in the ticket** then, and whenever the reader calls it risky: then the second reader is due, and the design comes before you build on. The merge tool asks for two readers only where a file is on the list `risky`; for every other risky task it is on you. **Mend nothing more** after the second failed round, or when a fault of the same kind is found again after it was mended: the CTO decides: smaller, another way, or dropped. For the same thing found again the CTO may also let the mend be finished once. Nobody mends before the answer. A reader says it of what they found themselves; only you see what all of them found, so hold that side by side.
