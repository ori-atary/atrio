# The new words for the CEO's one window: T-51, T-52, T-59, T-60 and CEO-76

A draft by the Architect, 2026-12-31, with your answer to CEO-76 and what you added to it. The words marked **T-51** can still change after the trial on T-42; the others stand. Nothing of it is in force. The reasons: `docs/consults/T-51.md`, `docs/consults/T-52.md`, `docs/consults/T-60.md`, the ticket of T-59 and `board/decisions/asks/CEO-76.md`.

## What changes for you
1. **A job stays one task if one session can build it whole** (T-60). It is cut only for one of three reasons, and the reason stands in the ticket. So you get fewer and larger tasks, and wait less for each job.
2. **What a reader has passed is not touched any more** (T-60). Small flaws wait on the CTO's list for the next task at that place. An untrue sentence is still put right before the merge.
3. **All questions come before the building starts** (T-60). A wish that comes later, yours too, becomes a task of its own, and the CTO tells you. Your "stop", safety, lost data and what you were promised count at once.
4. **A risky task is held against what a single session would have built** (T-51). You see in the ticket what that session did better, and what became of it.
5. **You hear that a task is finished before the papers are written** (T-52). For a few minutes the project file is behind what you were told.
6. **A window that you open is ready, and waits for you** (T-52). It begins no work that it found by itself. The Team Lead still takes the next task from your queue.
7. **The reader holds each change against what the organisation around a project demands,** too (T-59). Your answers at the set-up stand in the project's profile, under "Hard rules".
8. **The same thing gets no third try** (CEO-76, with what you added). A fault of the same kind that is found again after it was mended sends the task back to the CTO at once, whoever found it. And it is clear when a round of mends has failed: when something found before is not gone, or a mend broke something new. An old fault that is seen only now is mended too, but is no failed round. After two failed rounds a task goes back to the CTO as before.

Two readers work at the same time, and the Team Lead prepares while a design is written (T-52). You notice only that it takes less time.

**What stays:** no code before the design, two readers for risky work, the same readers check the mends, your yes to these rules and to each release.

**The price:** a fault in one part of a large task is found at the end and not in between. Small flaws stay a little longer. A task goes back to the CTO more often: one mend that did not hold is enough, where it took two until now. Old faults of different kinds, found one after another, do not send it back by themselves; the CTO can step in at any time. Each risky task uses more of your week for the comparison. Whether tasks get faster as a whole, T-55 and T-61 measure.

## What was added, and you decide on by itself
**For the worker (T-59).** The worker, the fresh agent that builds a large task, would hear of the "Hard rules" only from the reader, after it has built. So we add two sentences to its page. They were not in what you said yes to; they stand last below, under "Worker", and can be left out by themselves.

**How the Architect filled in your directive "One job stays whole" (T-60).** Three things it left open:
- *A large task is tried as a whole before its merge,* together with the reading. An epic is tried afterwards. So what is found still comes into the one round of mends.
- *The Team Lead tries each key result before the reading.* Today that comes after it, when nothing should change any more.
- *The plain session starts when the questions are answered,* so that both build the same thing.

**A way out for the CTO (CEO-76).** Your words are that the same thing gets no third try. The CTO adds one exception: when the mend was right and only missed a place, such as a second copy of the same sentence, the CTO may let it be finished once, with the reason in the ticket. After two failed rounds this way is closed. These sentences have a label of their own below and can be left out by themselves.

## What must be there before the window
- The trial on T-42 is over, and its result is in the ticket of T-51.
- The program `tools/atrio_plain.py` is on `main`: the Team Lead's page names it, and a test asks that it be there.
- The branch of T-60 is ready: the templates with these words, and `tools/atrio_tasks.py`, which no longer refuses a task of size 6 or 9.
- The Architect has brought this page up to date after the trial.

*Tried on 2026-12-31 in a copy:* each old sentence stands once in our page and once in its template, and with the new words all tests of the pages are green, but for the two that look for `tools/atrio_plain.py`.

## The words
Our own pages and their templates for other projects get the same words. How the two parts that change most read then, whole, stands at the end of this page. What is quoted with "..." is only the end or the beginning of the sentence. The words of **T-60** build on those of T-51 and T-52, so some of them change a sentence that is itself new here. Those of **CEO-76** stand by themselves and can go in with or without the others.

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

- **T-51**, after "no code is written before it is there." comes:

  > **Risky:** a plain single session, which knows nothing of the design, builds the same ticket beside the team, in a copy that is thrown away.

- **T-52**, in place of

  > **Risky:** then a second reader, a new one, who does not know what the first one found, on another model of at least equal strength where there is one.

  comes:

  > **Risky:** two readers at the same time, on two models of equal strength where there are two. Neither knows what the other found, and both check the mends.

- **T-51**, after "Neither knows what the other found, and both check the mends." comes:

  > At the same time a third one compares the change with what the plain session made, and is not told which is whose. Where the plain session did better, that comes into the same round of mends, or stays out with a reason in the ticket.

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

  > The Team Lead mends all that was found in one round; the same readers check the mends. **Once a change has passed, nothing more is changed in it:** what is small goes onto the CTO's list, and into the next task at the same place. An untrue sentence is never small.
  >    - **Small** (1 or 2):

- **T-60**, in place of

  > **Normal** (3 or 4): the full one. **Risky:**

  comes:

  > **Normal** (3 or 4): the full one. **Large** (6 or 9): the full one, and at the same time one more fresh reader tries the whole, as after an epic.
  >    - **Risky:**

- **T-60**, in place of

  > with a reason in the ticket. Tick off the definition of done and try each key result for real. Then the merge:

  comes:

  > with a reason in the ticket.
  >    - **Then the merge:**

- **CEO-76**, in place of

  > **A round has failed** when a reader says FAIL again on the mends of its own findings. The first FAIL of each reader is no failed round: finding things is its work.

  comes:

  > **A round has failed** when a reader says FAIL after the mends because something found before, by whichever reader, is not gone, or because a mend broke something new. An old fault that is seen only now is no failed round, and neither is the first FAIL of each reader: finding things is their work.

- **CEO-76**, in place of

  > **After the second failed round nothing is merged:** the CTO makes the task smaller,

  comes:

  > **The same thing gets no third try:** when a fault of the same kind is found again after it was mended, by whichever reader, then the way is wrong and not the case, also where no round has failed. Of the same kind means that one mend at the root would have removed both. **Then, and after the second failed round, nothing is merged:** the CTO makes the task smaller,

- **CEO-76, added by the CTO, not in the CEO's words**, after "Leaving the must-fix open is no way out then." comes:

  > Was the mend right and only missed a place, the CTO may let it be finished once, with the reason in the ticket, but not after the second failed round.

### Team Lead

- **T-52**, after "... state file yet: write it first, then read it." comes:

  > Read all of these with the Read tool: `booted` counts nothing else. What you find on the way is one line to the CTO, and no work of yours.

- **T-52**, after "None is full: the same line, and wait." comes:

  > **Is it only the design that is missing,** prepare: read the ticket and the code, hold its facts against it, run the tests of the place once, and tell the Architect what you found. No worktree and no code. The Architect sends you the design's path too: write it under `## Design` if the CTO has not, commit, and take the task.

- **T-51**, before "- **To find something out,** send your helper, `atrio-tl-helper`." comes:

  > - **Risky:** in the same minute as `take`, start the plain session: `<PY> tools/atrio_plain.py` says how. It gets the text that the Architect wrote for it, and nothing else from you. Nobody waits for it while there is something else to do. Do not read what it made before a reader has compared the two.

- **T-52**, in place of

  > The same reader checks the mends. Risky: then a second reader, on the model that `LOCAL.md` names for it (none named: a fresh agent on the same model), who is told that it is the second and nothing of what the first one found.

  comes:

  > The same reader checks the mends.
  > - *Risky: two readers,* started together on the same head, the second on the model that `LOCAL.md` names for it (none named: the same model). Tell each only whether it is the first or the second; the second runs the tests of the place, not all. If one stops at "should it be there", stop the other. When both have answered, mend everything in one round. Then each gets the new head and its own findings, nothing of the other's, and checks what changed.

- **T-51**, after "... findings, nothing of the other's, and checks what changed." comes:

  > - *The comparison* begins with them, or as soon as the plain session has ended: a third fresh `atrio-reviewer` gets the pair that `atrio_plain.py` makes, and the words "compare A and B". Mend only when it has answered too: what it found comes into the same round. Under `## Beside a plain session` in the ticket goes one line for each point where the plain version was better: the commit that mends it, or why it stays out. A serious fault counts as a must-fix, a small one like a should-fix. Is the plain version better as a whole, ask the CTO before you mend.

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

- **T-60**, in place of

  > **Risky:** in the same minute as `take`, start the plain session:

  comes:

  > **Risky:** as soon as your questions are answered, start the plain session:

- **T-60**, in place of

  > It gets the text that the Architect wrote for it, and nothing else from you.

  comes:

  > It gets the text that the Architect wrote for it, with the CTO's answers where they say what is wanted, and nothing else from you.

- **T-60**, this goes:

  > ~~- *Tick off* the definition of done, and try each key result for real, the way a user would.~~

- **T-60**, before "- *Read by a fresh pair of eyes.*" comes:

  > - *Tick off* the definition of done as far as it can be true before the merge, and try each key result for real, the way a user would. It comes before the reading, because after it nothing is changed any more.

- **T-60**, in place of

  > A small should-fix is mended, another goes into the result.

  comes:

  > **Have all of them passed it, change nothing more:** each should-fix goes into the result, and from there onto the CTO's list. Is a round of mends due anyway, mend the small ones in it. An untrue sentence is a must-fix, however short.

- **T-60**, in place of

  > ask the CTO before you mend. Does a reader say FAIL again on the mends, the round has failed:

  comes:

  > ask the CTO before you mend.
  > - *Large (6 or 9):* start one more fresh `atrio-reviewer` together with the readers, on the same head, with the words "try the whole". What it finds comes into the same round, and it checks those mends. Its answer goes beside the ticket as `whole-<TID>.md`, unchanged and with its id.
  > - *A failed round.* Does a reader say FAIL again on the mends, the round has failed:

- **CEO-76**, in place of

  > Does a reader say FAIL again on the mends, the round has failed:

  comes:

  > Does a reader say FAIL after the mends, the answer says of each must-fix which it is. Is one not gone, or broken by a mend, the round has failed, whoever found it. One that was there before and is seen only now is mended and does not count. After a failed round:

- **CEO-76**, in place of

  > After the second failed round the CTO decides: smaller, another way, or dropped.

  comes:

  > **Mend nothing more** after the second failed round, or when a fault of the same kind is found again after it was mended: the CTO decides: smaller, another way, or dropped. A reader says it of what they found themselves; only you see what all of them found, so hold that side by side.

- **CEO-76, added by the CTO, not in the CEO's words**, after "the CTO decides: smaller, another way, or dropped." comes:

  > For the same thing found again the CTO may also let the mend be finished once. Nobody mends before the answer.

### CTO

- **T-52**, in place of

  > the CEO's page `board/BOARD.md` and `board/state/cto.md`.

  comes:

  > the CEO's page `board/BOARD.md` and `board/state/cto.md`, all with the Read tool: `booted` counts nothing else. What you find on the way is one line on your list, `board/BACKLOG.md`. Begin no work of your own from it before the CEO has had their turn.

- **T-52**, in place of

  > When it is there, write its path into the ticket under `## Design`: without it the task cannot be taken.

  comes:

  > Have the rest of the ticket full by then. The Architect sends the design's path to you and to the Team Lead, and whoever is first writes it into the ticket under `## Design`: without it the task cannot be taken. Read it at once: what you have against it must reach the Team Lead before much is built.

- **T-51**, this goes:

  > ~~Now and then queue a research task too: a plain session does the same task beside ours, and we look which was better.~~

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

- **CEO-76, added by the CTO, not in the CEO's words**, after "It is not merged with the must-fix open." comes:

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

- **T-51**, before "A design that shows a gap in the guard ..." comes:

  > **For a risky task write the plain session's text too:** what the CEO and the CTO want of it, its limits, the rules of the project and the machine; nothing that you found out or decided. The CTO holds it against the ticket.

- **T-60**, in place of

  > Is one too large (6 or 9), or called normal against the list `risky`?

  comes:

  > Is a job cut without one of the three reasons in section 2 of the standard, or left whole though no fresh worker can hold it? Is one called normal against the list `risky`?

- **T-60**, in place of

  > - if it is too large for one task: the tasks in their order, each of which can be merged and stands alone;

  comes:

  > - if it must be cut: for which of the three reasons in section 2, and the tasks in their order, each of which can be merged and stands alone;

- **T-60**, before "**For a risky task write the plain session's text too:**" comes:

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

- **T-51**, before "**Your answer** to a change begins with these lines," comes:

  > **When you are told "compare A and B":** two builders got the same task, and you are not told who they are. You get the task and three folders: `start`, `A` and `B`. Look at nothing else, neither in the repository nor on the board, and do not guess whose is whose. Look for faults in both with the same care, those too that the task does not name. **Try each fault you find in one in the other as well.** It counts only if you saw it happen, or can name the line and the input. Serious is what loses or leaks data, does the wrong thing without a word, breaks what worked, or makes a key result untrue. Your answer, without a header: a table with the fault, how you saw it, serious or not, A, B; the count for each; what each does better, with its place; what you did not look at. Never which one to take.

- **T-60**, in place of

  > *Normal* (3 or 4): everything above, once.

  comes:

  > *Normal or large* (3 to 9): everything above, once.

- **T-60**, after "No taste of your own, no "might"." comes:

  > **Only a must-fix makes a FAIL.** With should-fixes alone it is PASS-WITH-MINORS, and then nothing more is changed in it: they wait for the next task at that place. So never call small what has to be right before the merge. An untrue sentence is a must-fix, however short.

- **T-60**, after "No header: nothing is merged on it." comes:

  > **With a large task** it is the same, before the merge: its ticket in place of the epic's, and a copy of the head you were given. Asked again after the mends, look only whether what you found is gone.

- **CEO-76**, after "Did the mend break something new?" comes:

  > Say of each must-fix which it is: not gone, broken by a mend, or there before and seen only now. Say too when it is of the same kind as one you found before, so that one mend at the root would have removed both.

### Worker

- **T-59, added by us, not in the CEO's yes**, after "... must not run on this machine, stand in `.claude/atrio/PROFILE.md`." comes:

  > Its "Hard rules" hold for your change too: what the project and the organisation around it forbid, demand or want reused. Where only the place of a rule is named, read it there; if you can't, say so at the end.

## The two parts that change most, as they read then

### The standard, section 5, points 3 to 5

3. **Read** the ticket, its epic and the part of the project it touches. **Then ask everything at once,** before the building starts. What anyone thinks of later and only adds a wish is a task of its own; the CTO decides which it is, and tells the CEO. A stop, safety, lost data and what was already promised count at once.
4. **Build,** in a worktree, on a branch. If it is risky or its complexity is 3, the Architect's design comes first, one page. While it is written, the Team Lead reads and prepares; no code is written before it is there. **Risky:** a plain single session, which knows nothing of the design, builds the same ticket beside the team, in a copy that is thrown away.
5. **Finish.** The Team Lead ticks off the definition of done and tries each key result for real. Then a fresh reader reads it **in two stages: first what holds for any code** (should it be there at all, is it safe, does it hold under load, is it true), **then whether it is good code of this project** (`docs/trust.md`). What should not be there is not read further. The Team Lead mends all that was found in one round; the same readers check the mends. **Once a change has passed, nothing more is changed in it:** what is small goes onto the CTO's list, and into the next task at the same place. An untrue sentence is never small.
   - **Small** (1 or 2): one short reading. **Normal** (3 or 4): the full one. **Large** (6 or 9): the full one, and at the same time one more fresh reader tries the whole, as after an epic.
   - **Risky:** two readers at the same time, on two models of equal strength where there are two. Neither knows what the other found, and both check the mends. At the same time a third one compares the change with what the plain session made, and is not told which is whose. Where the plain session did better, that comes into the same round of mends, or stays out with a reason in the ticket.
   - **Then the merge:** one pull request holds the wish, the tests and the review (until there is a login for it: the ticket). Nobody waits there: the merge tool lets it in as soon as everything is in place.

### Team Lead, point 5

**5. Finish.**
- *Tick off* the definition of done as far as it can be true before the merge, and try each key result for real, the way a user would. It comes before the reading, because after it nothing is changed any more.
- *Read by a fresh pair of eyes.* Before each push run `<PY> tools/premerge.py private`: a pushed branch is public. Start one fresh `atrio-reviewer` with the ticket, the branch, the head, the size, whether it is risky, and the machine's rules; nothing of what you think. After each of its verdicts, the first, the one on the mends and the second reader's: `<PY> tools/record_review.py <agent id>` before you say anything more to it, then commit and push the record. The merge tool reads it from `main`. Only a stop at "should it be there" is not recorded before the CTO has answered.
- *Mend.* A must-fix is mended or goes to the CTO; you never overrule one. So does a reader's stop at "should it be there": the CTO agrees, or overrules it with a dated line in the ticket. Then the same reader reads on to the end, and that answer is the one you record: the program takes one record from a reader for each head. **Have all of them passed it, change nothing more:** each should-fix goes into the result, and from there onto the CTO's list. Is a round of mends due anyway, mend the small ones in it. An untrue sentence is a must-fix, however short. The same reader checks the mends.
- *Risky: two readers,* started together on the same head, the second on the model that `LOCAL.md` names for it (none named: the same model). Tell each only whether it is the first or the second; the second runs the tests of the place, not all. If one stops at "should it be there", stop the other. When both have answered, mend everything in one round. Then each gets the new head and its own findings, nothing of the other's, and checks what changed.
- *The comparison* begins with them, or as soon as the plain session has ended: a third fresh `atrio-reviewer` gets the pair that `atrio_plain.py` makes, and the words "compare A and B". Mend only when it has answered too: what it found comes into the same round. Under `## Beside a plain session` in the ticket goes one line for each point where the plain version was better: the commit that mends it, or why it stays out. A serious fault counts as a must-fix, a small one like a should-fix. Is the plain version better as a whole, ask the CTO before you mend.
- *Large (6 or 9):* start one more fresh `atrio-reviewer` together with the readers, on the same head, with the words "try the whole". What it finds comes into the same round, and it checks those mends. Its answer goes beside the ticket as `whole-<TID>.md`, unchanged and with its id.
- *A failed round.* Does a reader say FAIL after the mends, the answer says of each must-fix which it is. Is one not gone, or broken by a mend, the round has failed, whoever found it. One that was there before and is seen only now is mended and does not count. After a failed round: look for the rule that is wrong, not for the next case. **Set `risky: yes` in the ticket** then, and whenever the reader calls it risky: then the second reader is due, and the design comes before you build on. The merge tool asks for two readers only where a file is on the list `risky`; for every other risky task it is on you. **Mend nothing more** after the second failed round, or when a fault of the same kind is found again after it was mended: the CTO decides: smaller, another way, or dropped. For the same thing found again the CTO may also let the mend be finished once. Nobody mends before the answer. A reader says it of what they found themselves; only you see what all of them found, so hold that side by side.
