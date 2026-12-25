# Task tickets

One piece of work, one ticket: a small text file with the work's number, what it is for and when it is finished.
`tools/atrio_tasks.py` makes tickets, checks them and shows where an epic stands. It commits nothing and sends nothing.

## The folder

```
board/tasks/BACKLOG.md          the order: one line for each epic, and for each task without one
board/tasks/TE-1/TE-1.md        an epic
board/tasks/TE-1/T-3.md         a task of that epic
board/tasks/single/T-9.md       a task without an epic
```

In `BACKLOG.md` a line counts when it starts with a number (`- TE-1 ...`); other lines are free text. Without the
file, `check` says so and does not check the order between epics. Every command takes `--folder DIR` for another
folder and `--project DIR` for another project.

## Make

```
python tools/atrio_tasks.py new epic "<title>" [--approved <decision file>]
python tools/atrio_tasks.py new task "<title>" [--in TE-1]
```

Tickets are the CTO's to make, in the main checkout. Plain `new` refuses another role's window and a linked worktree,
which stops a slip. It is no lock: the check reads the seat files of the project it runs for, so in a clone, or with
`--project` naming a checkout that holds none, no role is refused. The folder must be there. A number counts as used from
its first commit. The
new one is higher than every number in the folder's files and in the git history, on any branch, of the folder and of
every `T-<n>.md`, `TE-<n>.md` and `BACKLOG.md`, wherever it lay, so moving the folder frees no number. So `new`
refuses without that history or in a shallow clone. A ticket deleted before any commit, and listed nowhere, is
forgotten. One `new` runs at a time: it holds `atrio-tasks.lock` in the repository's git folder, and a run that was
cut off may leave that file for you to delete. A title holds no control characters. The new file holds gaps,
`<like this>`, for you to fill in. With `--in` the task goes to the end of the epic's `tasks:`; if that line cannot be written,
or the run is interrupted there, the new ticket is taken back, and if that fails too, `new` says what stands where. A line in `BACKLOG.md` you add
yourself. With `--approved` the objective and key results are copied from the decision file if
they stand there once, as `**Objective:**` and `**Key results:**` lines or under headings of those names; if not, the
gaps stay. The decision file's name is noted either way.

## The form

A header between two `---` lines, a title `# T-3: <title>`, then parts headed `## `.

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
`Definition of done`. A part that holds only list marks or empty boxes is missing. A line in angle brackets is a
gap, unless it holds only a web address. A **full** ticket, ready to build, also has the parts `Today`, `Proof` and `Out of scope` and
the fields `area` (the files it owns) and `not` (the files it must not touch).

## Check and show

```
python tools/atrio_tasks.py check
python tools/atrio_tasks.py show [T-3 | TE-1]
```

`check` names each fault on a line of its own (ticket, field, what is wrong) and exits 1 if there is one: a missing
must-have; a wrong value; `helps` naming no key result, or another epic than the folder; a task in no list or in
two; a task that needs an epic or one that comes after it; tasks that wait for each other; states that the table below
does not allow together; an epic whose objective or key result does not stand word for word, as a whole sentence or
line, in a file `approved:` names. An unknown field is a note, and so is a file that is no ticket by its name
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
