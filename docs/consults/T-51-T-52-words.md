# The new words for risky work, and one line for T-59

A draft for the CEO's one window, by the Architect, 2026-12-31. The words marked **T-51** can still change after the trial on T-42; those marked **T-52** and **T-59** stand. Nothing of it is in force. The reasons: `docs/consults/T-51.md`, `docs/consults/T-52.md` and the ticket of T-59.

## What changes for you
1. **A risky task is held against what a single session would have built.** You see in the ticket what that session did better, and what became of it.
2. **You hear that a task is finished before the papers are written.** For a few minutes the project file is behind what you were told.
3. **A window that you open is ready, and waits for you.** It begins no work that it found by itself. The Team Lead still takes the next task from your queue.
4. Two readers work at the same time, and the Team Lead prepares while a design is written. You notice only that it takes less time.
5. **The reader holds each change against what the organisation around a project demands,** too. Your answers at the set-up stand in the project's profile, under "Hard rules" (T-59).

**The last addition is a decision of its own.** The worker, the fresh agent that builds a large task, would hear of those rules only from the reader, after it has built. So we add two sentences to its page. They were not in what you said yes to for T-59; they stand last below, under "Worker", and can be left out by themselves.

**What stays:** no code before the design, two readers for risky work, both check the mends, your yes to these rules and to each release.

**The price:** each risky task uses more of your week, and the comparison takes time that the readers save. Whether a risky task gets faster as a whole, T-55 measures.

## What must be there before the window
- The trial on T-42 is over, and its result is in the ticket of T-51.
- The program `tools/atrio_plain.py` is on `main`: the Team Lead's page names it, and a test asks that it be there.
- The Architect has brought this page up to date after the trial.

*Tried on 2026-12-31 in a copy:* each old sentence stands once in our page and once in its template, and with the new words all tests of the pages are green, but for the two that look for that program.

## The words
Our own pages and their templates for other projects get the same words. What is quoted with "..." is only the end or the beginning of the sentence.

### The standard, its opening

- **T-52**, after "... and from git; where they differ, git is right." comes:

  > **A role that starts gets ready and no more:** what it finds on the way is one line on a list, and it begins no work of its own from it.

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

  > A third one compares the change with what the plain session made, and is not told which is whose. Where the plain session did better, it is mended before the merge, or left out with a reason that stands in the ticket.

- **T-52**, after "... directive, against what was promised. Nobody waits for that." comes:

  > The CEO hears of it first; the paperwork follows.

### Team Lead

- **T-52**, after "... state file yet: write it first, then read it." comes:

  > Read all of these with the Read tool: `booted` counts nothing else. What you find on the way is one line to the CTO, and no work of yours.

- **T-52**, after "None is full: the same line, and wait." comes:

  > **Is it only the design that is missing,** prepare: read the ticket and the code, hold its facts against it, run the tests of the place once, and tell the Architect what you found. No worktree and no code. The Architect sends you the design's path too: write it under `## Design` if the CTO has not, commit, and take the task.

- **T-51**, before "- **To find something out,** send your helper, `atrio-tl-helper`." comes:

  > - **Risky:** in the same minute as `take`, start the plain session: `<PY> tools/atrio_plain.py` says how. It gets the text that the Architect wrote for it, and nothing else from you. Nobody waits for it. Do not read what it made before a reader has compared the two.

- **T-52**, in place of

  > The same reader checks the mends. Risky: then a second reader, on the model that `LOCAL.md` names for it (none named: a fresh agent on the same model), who is told that it is the second and nothing of what the first one found.

  comes:

  > The same reader checks the mends. **Risky: two readers, started together on the same head,** the second on the model that `LOCAL.md` names for it (none named: the same model). Tell each only whether it is the first or the second; the second runs the tests of the place, not all. If one stops at "should it be there", stop the other. When both have answered, mend everything in one round. Then each gets the new head and its own findings, nothing of the other's, and checks what changed.

- **T-51**, after "... findings, nothing of the other's, and checks what changed." comes:

  > **The comparison** begins with them if the plain session has ended, else as soon as it has: a third fresh `atrio-reviewer` gets the pair that `atrio_plain.py` makes, and the words "compare A and B". Under `## Beside a plain session` in the ticket goes one line for each point where the plain version was better: the commit that mends it, or why it stays out. A serious fault counts as a must-fix. Is the plain version better as a whole, ask the CTO before you mend.

- **T-52**, in place of

  > Then `built <TID> --went <complexity>x<extensiveness>`, as it really was, your state file, and one line to the CTO with the path.

  comes:

  > Then `built <TID> --went <complexity>x<extensiveness>`, as it really was, and at once one line to the CTO with the path. Your state file comes after it.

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

### Worker

- **T-59, added by us, not in the CEO's yes**, after "... must not run on this machine, stand in `.claude/atrio/PROFILE.md`." comes:

  > Its "Hard rules" hold for your change too: what the project and the organisation around it forbid, demand or want reused. Where only the place of a rule is named, read it there; if you can't, say so at the end.
