# Task tickets

One piece of work, one ticket: a small text file with the work's number, what it is for and when it is finished.
`tools/atrio_tasks.py` makes tickets, checks them, shows where an epic stands and hands out the next task. It commits
nothing and sends nothing. `main`'s `/atrio` copies it into a project, as `.claude/atrio/tools/atrio_tasks.py`; no
release does so yet.

## The folder

```
board/tasks/BACKLOG.md          the order: one line for each epic, and for each task without one
board/tasks/PAUSED.md           only while the queue is paused: when, who and why
board/tasks/TE-1/TE-1.md        an epic
board/tasks/TE-1/T-3.md         a task of that epic
board/tasks/single/T-9.md       a task without an epic
```

`board` is the project's board folder: where `records.path` in `.claude/atrio.json` names another one, such as
`journal`, the tickets lie in `journal/tasks/`, and nothing is written into a `board/tasks/` beside it. A project
that keeps its records on another branch (`records.branch`) is refused, with the reason, because tickets are read and
written in the checkout only.

In `BACKLOG.md` a line counts when it starts with a number (`- TE-1 ...`); other lines are free text. Without the
file, `check` says so and does not check the order between epics. Every command takes `--folder DIR` for another
folder and `--project DIR` for another project.

## Make

```
python tools/atrio_tasks.py new epic "<title>" [--approved <decision file>]
python tools/atrio_tasks.py new task "<title>" [--in TE-1]
```

Tickets are the CTO's to make, in the main checkout. Plain `new` refuses another role's window and a linked worktree,
which stops a slip. It is no lock: the check reads the seat files at the top folder of the repository it runs for, and
in one that holds none, such as a fresh clone, no role is refused. The folder must be there, in that same checkout. A
number counts as used from its first commit. The new one is higher than every number in the folder's files and in the
git history, on any branch, of the folder and of every `T-<n>.md`, `TE-<n>.md` and `BACKLOG.md`, wherever it lay, so
moving the folder frees no number. So `new` refuses without that history or in a shallow clone. A ticket deleted
before any commit, and listed nowhere, is forgotten. One `new`, `take`, `wait` or `built` runs at a time: it holds
`atrio-tasks.lock` in the repository's git folder. A second one is refused, and a run that was cut off may leave that
file for you to delete. A title holds no control characters. The new file holds gaps, `<like this>`, for you to fill
in. With `--in` the task goes to the end of the epic's `tasks:`; if that line cannot be written, or the run is
interrupted there, the new ticket is taken back, and if that fails too, `new` says what stands where. A line in
`BACKLOG.md` you add yourself. With `--approved` the objective and key results are copied from the decision file if
they stand there once, as `**Objective:**` and `**Key results:**` lines or under headings of those names; if not, the
gaps stay. The decision file's name is noted either way.

## The form

A header between two `---` lines, its field names in small letters, a title `# T-3: <title>`, then parts headed `## `.

| Field | A task | An epic |
|---|---|---|
| `kind: task`, `tid`, `state` | yes; states: planned, in work, built, achieved, missed, dropped | the same |
| `type` | feature, bug, cleanup, docs, research | epic |
| `helps` | `TE-1.2` (epic and key result), or `none` outside an epic | |
| `size` | complexity x extensiveness, each 1 to 3; 6 or 9 means split it | worked out |
| `risky` | yes or no | worked out |
| `needs` | `[]` or `[T-1, T-2]`: tasks only, never an epic | |
| `tasks`, `approved` | | the tasks in order; the decision file or files |

`private: yes` is for a ticket whose text is held privately: a neutral title, and the parts may be left out.

**Must-haves:** those fields, and the parts `Objective`, `Key results` (numbered: 1 to 3, an epic 2 to 4) and
`Definition of done`. A part that holds only list marks or empty boxes is missing. A line in angle brackets is a gap,
unless it holds only a web address. A **full** ticket, ready to build, also has the parts `Today`, `Proof` and
`Out of scope` and the fields `area` (the files it owns, at least one) and `not` (the files it must not touch), both
as lists `[tools/a.py, docs/]`. A path in `area` starts at the project's root, with `/` between its parts, and has no
space, quotation mark or other sign that could be read two ways. A folder covers all that lies in it, and a wildcard
counts as the whole folder before it.

## Check and show

```
python tools/atrio_tasks.py check
python tools/atrio_tasks.py show [T-3 | TE-1]
```

`check` names each fault on a line of its own (ticket, field, what is wrong) and exits 1 if there is one: a missing
must-have; a wrong value; a key result without its number; `helps` naming no key result, or another epic than the
folder; a task in no list or in two; a task that needs an epic or one that comes after it; tasks that wait for each
other; states that the table below does not allow together; an epic whose objective or key result does not stand word
for word, as a whole sentence or line, in a file `approved:` names. Of a list that cannot be read it names that fault,
and not what the list may hold. An unknown field is a note, and so is a file that is no ticket by its name
(`T-<n>.md`, `TE-<n>.md`): it is not read.

| A ticket's state | An epic in it: its tasks may be | A task in it: what it needs may be |
|---|---|---|
| planned | anything | anything but dropped |
| in work | anything | built, achieved, missed |
| built | built, achieved, missed, dropped | built, achieved, missed |
| achieved | built, achieved, missed, dropped | built, achieved, missed |
| missed | built, achieved, missed, dropped | anything |
| dropped | built, achieved, missed, dropped | anything |

"Anything" includes a listed number without a ticket.

"Done" means built, achieved, missed or dropped. `show` writes control characters out (`\x1b`), also those that turn
the text's direction or break a line (`\u202e`), and a bar in a title as `\x7c`. `show T-3` names the parts of the
ticket that it does not print.

`show` alone prints every epic in order. `show TE-1` prints what is done, in work and next, how large (the sum of the
tasks' two numbers multiplied), how risky, and what waits for what. A task listed without a ticket is named as such.

## Find, take and end a task

```
python tools/atrio_tasks.py queue
python tools/atrio_tasks.py next [TE-1]
python tools/atrio_tasks.py take T-3 [--named] [--go "<who said go on, and their words>"]
python tools/atrio_tasks.py wait T-3 "<what for>"
python tools/atrio_tasks.py built T-3 --went 2x2
python tools/atrio_tasks.py built TE-1
```

These commands and the switch work in the main checkout only, on its own tickets; in a worktree they refuse. Anyone may
run `queue` and `next`. `take`, `wait` and `built T-3` need a window that holds a Team Lead's seat (`tl` or
`tl-<name>`), `built TE-1` the CTO's. Where no seat file names the window, they refuse.

1. **Find.** `queue` says whether the queue is paused, what is in work, what waits and for what, what is built and not
   yet accepted, and the next ten tasks in order with what blocks each. The order is that of `BACKLOG.md`, and in an
   epic that of its `tasks:`; what no list names comes last. `next` names the first task that can be taken, for this
   window's seat, and why each one before it was passed over.
2. **Take.** `take` writes `state: in work` and `seat:` into the ticket. It refuses, and names every reason, when:
   - the queue is paused;
   - `check` names a fault of the ticket, or the ticket is not full;
   - a task in `needs` is not built, achieved or missed;
   - the task is risky or its complexity is 3, and there are no words under `## Design` (what they say, it cannot
     judge);
   - its size is 6 or 9;
   - its epic is over, or the epic's tasks cannot be read;
   - the seat has a task in work that does not wait;
   - a path in its `area` is, holds or lies in one of a task in work at another seat;
   - it is not in work and has a line `seat:` or `waits:`, which only the program writes;
   - any task is in doubt: two tickets with one number, a header that leaves open whether the task is in work, or a
     task in work with a fault in its header or without a readable `seat:` or `area:`. Then nothing can be taken
     until that ticket is mended. A fault in another ticket's header stops that ticket alone.
3. **Wait.** When only somebody else can move the task on, `wait` writes `waits: "<what for>"`. The task stays in work
   and keeps its files, and the seat may take another. Two waiting tasks for one seat are the most. `take` by the same
   seat takes it up again, by the rules above, and removes the line; until then it cannot be set to built. If the
   text begins with the word `stopped`, `take` also wants `--go`, and writes those words into the ticket as `go:`.
4. **End.** `built T-3` sets the state and writes how large the work really was as `went:`. It does not look at the
   definition of done; that is the Team Lead's to tick off. `built TE-1` refuses while the epic has a fault, or while a
   task in its list or folder is not done.

These three change only those header lines of the one ticket. Nothing is committed, so another checkout sees them only
once somebody has committed and pushed them.

## The switch

```
python tools/atrio_tasks.py pause "<reason>" [--ceo "<the CEO's words>"]
python tools/atrio_tasks.py go
```

While `PAUSED.md` is in the tickets' folder, whatever it holds, `next` and `take` refuse, in every window that works on
this checkout. `wait` and `built` go on, so a task in work comes to its end; one that waits is taken up after the pause.
`pause` is the CTO's; any other window needs `--ceo`, and the words are written into the file. `go` is the CTO's alone.
`take --named` takes a task in a pause because the CEO named it. The program cannot see who named it or who spoke: it
believes `--named`, `--ceo` and `--go`.
