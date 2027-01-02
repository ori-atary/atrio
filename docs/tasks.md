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
board/tasks/TE-1/T-3.steps      when it was taken, put down and built; written by the program alone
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
| `size` | complexity x extensiveness, each 1 to 3; 6 or 9 is a large task | worked out |
| `risky` | yes or no | worked out |
| `needs` | `[]` or `[T-1, T-2]`: tasks only, never an epic | |
| `tasks`, `approved` | | the tasks in order; the decision file or files |
| `from` | only outside an epic, where the CEO's final word is asked: below | |

`private: yes` is for a ticket whose text is held privately: a neutral title, and the parts may be left out.

**Must-haves:** those fields, and the parts `Objective`, `Key results` (numbered: 1 to 3, an epic 2 to 4) and
`Definition of done`. A part that holds only list marks or empty boxes is missing. A line in angle brackets is a gap,
unless it holds only a web address. A **full** ticket, ready to build, also has the parts `Today`, `Proof` and
`Out of scope` and the fields `area` (the files it owns, at least one) and `not` (the files it must not touch), both
as lists `[tools/a.py, docs/]`. A path in `area` starts at the project's root, with `/` between its parts, and has no
space, quotation mark or other sign that could be read two ways. A folder covers all that lies in it, and a wildcard
counts as the whole folder before it.

## The CEO's final word

A project asks for it with one key in `.claude/atrio.json`, `"final_word_from": "YYYY-MM-DD"`, a day. Without the key
all is as above. A value that is no day is refused, never read as absent. What was made before that day, by its
`made:`, stays as it was; a ticket without a readable `made:` is asked. From that day on:

- an epic's `approved:` names a directive that `tools/final_word.py` wrote into `<board>/decisions/`, with a right
  hash. Its objective and key results stand word for word in a record of that program: the directive, or an answer
  listed beside it. An answer alone brings in no epic, because its question is the role's own text;
- a task without an epic says what it comes from, in `from:`: such a record (its file name), or
  `repair: <what was promised>`. `queue` shows a repair in brackets after the title, so that the CEO sees what came in
  without their word. No program can judge whether it is one;
- `check` names what is missing, `take`, `next` and `queue` pass the ticket or the epic's tasks over, and
  `new epic --approved` takes no other file. Work already in work goes on: `wait`, `pause`, `go` and `built` for a
  task do not look at it. `built` for an epic that has no such record is refused, and a task of such an epic that was
  put down with `wait` is not taken up again before the record is there.

```
<python> -I tools/final_word.py directive <summary file>
<python> -I tools/final_word.py directive <summary file> --meeting [--folder DIR] [--session ID]
<python> -I tools/final_word.py directive <summary file> --private "<neutral title>"
<python> -I tools/final_word.py answer "<the question>"
```

The CTO runs it in their own window, right after the word. It reads what the CEO typed from that window's own
transcript, or with `--meeting` from the meeting window's (`docs/meeting.md`), and writes nothing when in doubt.

**A summary** is a text with a title `Executive summary` or a part `Now what`: a line whose first words these are, as a
heading or a bold line, or as a plain line that ends there or goes on with a colon. Numbers, marks and closing signs
around them do not matter; "Now what? We wait." in the middle of talk is none. The file's text must stand whole in one
answer in the chat, equal but for blanks, with a line `---` before and after it where the answer says anything else, so
that a version with only a line added is another summary. It holds no such line itself, and no other summary may have
been shown after it. `directive` writes `<date>-directive-<name>.md`: a header (the word as typed, when, the prompt's
id, a hash) and the summary unchanged. A mended summary with the same name on the same day gets a number behind it; the
same one again is refused.

**The word** is the whole message: `ship it`, `do it`, `do this`, `do that`, or `ship` or `do` and the summary's name,
which only a title `Executive summary: <name>` gives. Capitals, a full stop, a comma, an exclamation mark, "ok", "yes"
and "please" do not matter; with a question mark it is talk. It is typed after the summary's answer was finished.
`ship it` and the word with the name count after questions in between; `do it`, `do this` and `do that` only as the
CEO's next message, and only when the CTO said nothing else between the summary and the word: after "shall I?" a "do it"
answers that question. Another answer with text, or with a question to be clicked, counts as said as soon as it may
have begun, which is after the last thing that went into it: a tool's result or a message. How the word came into the
field does not matter: a suggestion of Claude's that the CEO only took over counts like a typed word (the CEO,
2026-12-26), and so does one with a mark that it was not typed (`textNotTyped`, `mayNotBeTyped`, `hostSaysNotTyped`).
Where the transcript says so, the record does too, in a line `marked: not typed (...)`. What did not come from the CEO
is refused: a message that is not marked as a person's, one that may come from a link (`mayBeFromLink`), and one of
whose own words the transcript gives a part to another author (`textAuthors`).

**A private directive.** The CEO sees and approves the real summary, and only the record is neutral. With
`--private "<neutral title>"`, and with `--meeting` too, all of the above is asked of the full summary. Its file lies
outside the project (the CTO keeps it in the private folder, under the epic's number); one inside is refused. The record
holds `private: yes`, the time, the prompt's id, `summary_sha256` of the full summary, the word (`ship it`, or
`ship and its name` / `do and its name`), and as its text the neutral title and the line "The directive is held
privately."; its file is named after the neutral title, which may not hold the summary's name, and `sha256` is the hash
of the neutral text. The summary is copied nowhere. What the CEO typed after the word is still printed, as they typed
it. Such a record brings in an epic with `private: yes`, whose objective is not compared, and no other epic. A single
private task takes `from: repair: <in neutral words>` or such a record. A private answer is not recorded with `answer`:
it goes into the private ticket.

**An answer** is the CEO's next message after a question that stands word for word, as a whole sentence, in the last
answer before it, and no other answer may have begun before that message. It is recorded unchanged as
`<date>-answer-<question>.md`, with no contract word; a message marked as not typed counts, and the record says so.

Named limits. **One tap can start work:** what stands in the way of a slip is that the summary must have been shown
whole just before. Whether a tap in the VS Code panel leaves a mark was not tried, and none was found; so a record
without the line `marked:` does not say that the word was typed. A program that sends text in the CEO's name, such as a
button of an extension, may look like the CEO. After `/clear` the summary is shown again. The hash shows a changed
record, not one that was made up whole, and a shell can write any file: this stops slips. A `made:` written by hand
into the past is believed. A later version of a summary is known only by its title or its `Now what`. A word stays good
although a later message takes it back: the program prints what the CEO typed after the word, and the CTO reads it
before going on. The marks of a transcript are not in Claude Code's docs (`docs/harness-facts.md`): when they change,
every word is refused, and the way back is to take the key out. `final_word.py` is not among the files that `/atrio`
copies into another project.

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
(`T-<n>.md`, `TE-<n>.md`): it is not read. `T-<n>.steps` beside its ticket is known; without one it is a note. A
warning names two tasks in work at two seats with the same file while neither waits. Notes and warnings are no faults.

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
python tools/atrio_tasks.py wait T-3 "<what for>" --on <whom>
python tools/atrio_tasks.py built T-3 --went 2x2
python tools/atrio_tasks.py built TE-1
```

These commands and the switch work in the main checkout only, on its own tickets; in a worktree they refuse. Anyone may
run `queue` and `next`. `take`, `wait` and `built T-3` need a window that holds a Team Lead's seat (`tl` or
`tl-<name>`), `built TE-1` the CTO's. Where no seat file names the window, they refuse.

1. **Find.** `queue` says whether the queue is paused, what is in work, what waits, for what, on whom and since when,
   what is built and not yet accepted, and the next ten tasks in order with what blocks each. The order is that of `BACKLOG.md`, and in an
   epic that of its `tasks:`; what no list names comes last. `next` names the first task that can be taken, for this
   window's seat, and why each one before it was passed over.
2. **Take.** `take` writes `state: in work` and `seat:` into the ticket. It refuses, and names every reason, when:
   - the queue is paused;
   - `check` names a fault of the ticket, or the ticket is not full;
   - a task in `needs` is not built, achieved or missed;
   - the task is risky or its complexity is 3, and there are no words under `## Design` (what they say, it cannot
     judge);
   - its epic is over, or the epic's tasks cannot be read;
   - the seat has a task in work that does not wait;
   - a path in its `area` is, holds or lies in one of a task in work at another seat. This is not asked of a task that
     waits, whose files stay its own;
   - it is not in work and has a line `seat:` or `waits:`, which only the program writes;
   - any task is in doubt: two tickets with one number, a header that leaves open whether the task is in work, or a
     task in work with a fault in its header or without a readable `seat:` or `area:`. Then nothing can be taken
     until that ticket is mended. A fault in another ticket's header stops that ticket alone.
3. **Wait.** When only somebody else can move the task on, `wait` writes `waits: "<what for>"`. `--on` says whose turn
   it is: `ceo`, `cto`, `architect`, a Team Lead's seat, another task `T-<n>`, or `thing` (the computer, a login, a
   service). Without it `wait` refuses and prints the whole command. The task stays in work
   and keeps its files, and the seat may take another. Two waiting tasks for one seat are the most. `take` by the same
   seat takes it up again, by the rules above, and removes the line; until then it cannot be set to built. If the
   text begins with the word `stopped`, `take` also wants `--go`, and writes those words into the ticket as `go:`.
   `wait` on a task that waits already puts the new text in place of the old one, with its own time; a stop it does not
   replace. Where the task waits `--on` another one that is built, achieved, missed or dropped by its ticket, `queue`
   says that the wait is over; the task is still put down until `take`. Not so for a private task, whose `--on` is
   written down nowhere.
4. **End.** `built T-3` sets the state and writes how large the work really was as `went:`. It does not look at the
   definition of done; that is the Team Lead's to tick off. `built TE-1` refuses while the epic has a fault, or while a
   task in its list or folder is not done.

These three change only those header lines of the one ticket, and add a line with the time to its `.steps`, but for a
private task. If that line cannot be written, the command has still worked, and says so. Nothing is committed, so another
checkout sees them only once somebody has committed and pushed both files, which each of the three names.

## All of it as data

```
python tools/atrio_tasks.py data [T-3 | TE-1]
```

It prints, as JSON, all that is recorded about the project's tasks or about one of them, the step each is in, and who works
on what. [`task-data.md`](task-data.md) is its form. Like `queue` it works in the main checkout only, and anyone may run it.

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
