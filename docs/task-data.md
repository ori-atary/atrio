# What is recorded about a task, as data

`tools/atrio_tasks.py data` hands out, as JSON, all that the records hold about the project's tasks and about who works
on what, so that every view shows the same. This page is its form, **number 1**. Why it is so:
[`consults/T-72.md`](consults/T-72.md).

```
<python> -I <tools>/atrio_tasks.py data            the project
<python> -I <tools>/atrio_tasks.py data T-3        one task or epic
```

One line of UTF-8 on the standard output and exit code 0. Any other exit code: no data, and the reason on the error
output, as where `integration_branch` in `atrio.json` is no branch's name or begins with `issue/`; an older ATRIO
answers 2. All times are UTC. It writes nothing, takes none of the tickets' locks, and works in the main checkout only.

**The number:** a new key may come under the same number, and a reader passes over what it does not know. A key that goes,
or means something else, makes it 2.

## A sorted fact has one of three shapes

```json
{"recorded": true, "value": "...", "source": "board/tasks/TE-1/T-60.md:12"}
{"recorded": false}
{"recorded": false, "private": true}
```

`source` is a file, most often with its line, `commit <sha>`, or a program's name for what is true only now: `merge lock`,
`reader`, `session`, `queue`. No path of this computer, no session's id and no text of a transcript is handed out. What a
ticket or a review says comes as it stands.

## The project

```json
{"form": 1, "at": "2027-01-01T12:00:00Z", "project": "atrio",
 "queue": {"paused": {"recorded": false}, "next": ["T-68", "T-71"]},
 "merge": {"branch": "issue/T-60", "task": "T-60", "seat": "tl-third", "since": "2027-01-01T11:46:44Z"},
 "seats": [{"seat": "tl-third", "last_sign": {"recorded": true, "value": "2027-01-01T11:58:02Z", "source": "session"},
            "tasks": ["T-60", "T-70"]}],
 "tasks": [{"tid": "T-60", "epic": "TE-1", "title": "...", "state": "in work", "private": false,
            "seat": {}, "step": {}, "waiting": {}}],
 "readers_not_placed": 0, "faults": []}
```

- `queue.next`: every planned task in the queue's order, one that something blocks too.
- `merge` is `null` when none runs.
- `seats`: each Team Lead's seat that has a file, and each that a task in work names, without a fixed number. `last_sign`
  is when that window last wrote its transcript. `tasks`: all it has in work, those that wait too.
- `tasks`: every ticket in the queue's order, each epic before its tasks, then what no list names. For an epic, `epic` is
  `null`, and `seat`, `step` and `waiting` are not recorded.
- `step.value`: `{"step": "being read", "since": <time or null>}`, for a task in work only; `being read` also has
  `"readers": [{"reader": "a88700ff", "began": "...", "last_sign": "..."}]`.
- `waiting.value`: `{"for": "<one sentence>", "on": "cto", "since": <time or null>}`. `on` is `ceo`, `cto`, `architect`, a
  seat, a task, `thing` (the computer, a login, a service), or `null` when nobody recorded it. For a planned task it names
  the tasks it needs. `"over": "T-68 is built"` stands there only where a task that was put down, and not stopped, waits
  `on` one that is built, achieved, missed or dropped by its ticket. Between that one's merge and its `built` it is not
  there yet.
- `readers_not_placed`: readers since the oldest task in work was begun whose first message names no branch or two, and
  who have no record. 0 also when it is not recorded since when to look.
- `faults`: what `check` finds, in its words, what could not be looked at, and each review that does not count because of
  its header. Of a private ticket only what is wrong with its header, its title and its place.

## One ticket

`form`, `at`, `project` and `faults`, the entry above, and:

- `header`: every key as it stands, one the program does not know too.
- `parts`: `[{"heading": "Objective", "line": 21, "text": "..."}]`, every part whole, in its order. What stands before the
  first one has the heading `null`; the title is handed out by itself.
- `place`: `{"number": 5, "of": 12, "blocked_by": ["..."]}`, as a sorted fact, for a planned task.
- `needs`: `[{"tid": "T-68", "title": "...", "state": "planned"}]`; without a ticket, title and state are `null`.
- `timeline`: `[{"at": "...", "what": "begun", "by": "tl", "exact": true, "source": "..."}]`, oldest first. `what` is
  `made`, `begun`, `waits` (with `for` and `on`), `goes on`, `reading began` and `reading ended` (with `reader`, `head`,
  and at the end `verdict`; of a reader at work only `reader`), `in`, `built` (with `went`), `achieved`, `missed` or
  `dropped`. `"exact": false`: the time is that of the commit that recorded it. Where steps and git both know an event,
  the steps count.
- `readings`: each review on record, with `reader`, `head`, `stage`, `verdict`, `must_fix`, `began`, `ended`, `file` and
  the whole `text`.
- `commits`: of its branches and its merge, `sha`, `at`, `subject`. `merge`: `{"commit": "...", "at": "..."}`, a sorted
  fact.
- `designs`: each page under `docs/` that the part `Design` names and that exists, `file` and `text`.
- `result`, `acceptance`: sorted facts with the part's text. `ceo_answer`: the entries of `Acceptance` that begin with the
  CEO, whole.
- An epic also has `tasks`, in their order and in the shape of `needs`.

**A private ticket** (`private: yes`) gives `tid`, `title`, `header`, `epic` and `state`. Every other fact is
`{"recorded": false, "private": true}`, its lists are empty, and its readers and its branch are named nowhere; `merge`
names its number only. So does a ticket whose header leaves open whether it is private, such as one that cannot be read.

## Which step a task is in

It is worked out at the moment of asking and written nowhere. **The first row that is true counts:**

| # | `step` | True when | Since |
|---|---|---|---|
| 1 | `going in` | the merge lock is held and names its branch | the lock's `start` |
| 2 | `waiting` | `waits:` in the header begins with the word `stopped`, as `take` reads it | its `waits` line |
| 3 | `being read` | a reader of its branch has had a message that no record of its answers yet, and its last sign is newer than the last commit that needs a reading on the branch it was told, than the task's last merge and, where that has a time, than its `waits` line | as `began` above |
| 4 | `waiting` | `waits:` in the header | its `waits` line |
| 5 | `in` | the main line holds a commit `Merge issue/<TID>...` and no branch of the task has a newer commit | that commit |
| 6 | `being fixed` | the newest record of any of its readers is a FAIL that is not yet answered | the last `ended` among the newest records |
| 7 | `changed after reading` | there is a record, and after the head that was read last came a commit that needs a reading | the first such commit |
| 8 | `read once` | the ticket says `risky: yes`, and only one reader has passed it | its `ended` |
| 9 | `waiting for its turn` | the merge lock is held for another branch | the later of: the last `ended`, the lock's `start` |
| 10 | `read` | there is a record | the last `ended` |
| 11 | `being built` | else: nobody has read it yet | the last `begun` or `goes on` |

**What a program sees happening now comes before what somebody wrote down.** So a task that was put down with `wait`
while its readers work is `being read`. What it waits for stands in `waiting` beside every step, with its own time.

**A commit needs a reading** by the merge tool's rule: it touches a path that is not docs, or one on the list `risky`. So
a commit of docs alone after a pass leaves the task at `read`. A pass of stage 1 is a reading that was only begun, and
counts as none.

**A FAIL is answered** when its own reader passes the task, or when as many readers as the task needs (two if it says
`risky: yes`, else one) have passed it later: each at a head that holds the one that failed and, after it, a change that
needs a reading. Those heads may differ. Of each reader only the newest record counts. So a reader may be gone and others
take over, and at the same code no other reader's pass outvotes a FAIL. Where the branch was made anew and no longer holds the commit that
failed, as after a rebase, every pass at a commit it does hold is a later one.

**Has a task more than one branch,** one for a trial for example, rows 6 to 10 look only at the branch that was read last,
and its records. Is that branch gone, they look at the commits of all that are there. Which was read last is told by
`ended`, and for a record without it by the time of the commit that was read.

**A reader at work** is found by its transcript on this computer. It belongs to the task when its first message names
exactly one task's branch. The note that wakes a reader when a command of its own has ended is no message. Who has a
record at a head that holds every commit of the branch it was told is not at work, whatever is written to it afterwards:
of a head a reader gives one answer. A pass of stage 1 is no such record.

## Where the times come from

- **`board/tasks/<epic>/<number>.steps`,** beside the ticket: one line of JSON for each `take`, `wait` and `built`, only
  ever added to, by `atrio_tasks.py` alone. A private task has none. A line that cannot be read, or holds anything but
  text, is passed over and counted in `faults`.
- **`began:` and `ended:` in a review's record,** written by `record_review.py` from the reader's transcript. For a record
  from before these lines, `ended` comes from that transcript where it is on this computer, and the timeline names `reader` as its
  source; else the timeline gives the time of the commit, marked `"exact": false`.
- **git** for commits, merges, and the changes of `state:` from before the steps.

## How a view asks

- **Where the program is:** `.claude/atrio/tools/atrio_tasks.py` in the project; where that is not there,
  `tools/atrio_tasks.py` (only in ATRIO's own repository). Nowhere else, and no search.
- **Which Python:** the value `python` in the one `json` block under "Values the tools read" in `atrio/LOCAL.md` of
  Claude Code's config folder (`CLAUDE_CONFIG_DIR`, else `~/.claude`). Without it: no data, and the view says so.
- **How:** with `-I`, the arguments as a list and no shell, the project's top folder as the working folder, no input. Only
  in a workspace that the person trusts.
- **What it reads:** the tickets' folder, the reviews, the decisions (for `faults`), `.claude/atrio.json`,
  `.claude/atrio/seats/`, the merge lock, the branches and the main line (`.git/refs`, `.git/packed-refs`), the
  transcripts of this project's windows and agents; `data <number>` also `docs/`.
- **When to ask:** when one of these changes, never two calls at once, and at least 5 seconds after the last one ended.
  The transcripts grow all the time, so there only an agent's file counts that is new, or that grows again after a minute
  of silence. Besides that once a minute, for `last_sign`. Only while a view that needs it is visible.

## Known limits

- Claude Code's transcripts are not in its docs. When they change, no reader at work is seen, and the step falls back to
  what is recorded.
- A must-fix that was waived on record is not seen: the task is `being fixed` until its merge.
- After `wait` a task that is being read is `waiting` until its reader's next sign, which can take minutes while one of
  the reader's commands runs.
- After a pass, a commit of docs alone and a message to its reader still show `being read`. So does a message after the
  record while a remote holds an old head of a branch that was made anew here: until the push both count, for a FAIL too.
- Where a reader got a message after its record and reads again after a mend, `since` is the time of that first message.
- To look at a lock whose run died, it is held for a moment. A merge that starts in that moment is told that one runs.
- A branch taken back after its merge still counts as `in` until it has a newer commit.
