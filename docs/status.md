# The status page

One page that tells the CEO where the project stands, what happened today and which decisions wait. A program reads it
from the records that the work leaves anyway; nobody writes anything for it. `tools/atrio_status.py`, in this
repository only: `/atrio` does not copy it into a project.

    "$PY" -I tools/atrio_status.py page --out FILE            make the page, outside the project
    "$PY" -I tools/atrio_status.py shown FILE [--link LINK]   the CEO has got it

- **`page`** writes the one file and changes nothing else. It has no network. It prints where the page was published last
  time, how many tasks are built and how many decisions wait. If the page would break its own rules, none is written.
- **`shown`** comes after the CEO has got the page. It keeps the time at which that page was read, and its link, in
  `atrio/status/<project>.json` in the machine's config folder. The next page begins there and goes to the same link. A
  page that nobody saw does not count. Without `--link` the link from before stays.

In the CTO's window the CEO types `/atrio-status`: the CTO runs both and answers with two lines and the link. Its text is
`.claude/skills/atrio-status/SKILL.md`, and the design is [`consults/T-17.md`](consults/T-17.md).

## What stands on it, and what it rests on

| Part | From |
|---|---|
| **The big picture:** what the work is for | the first epic in work, in the backlog's order: its `## Objective`, word for word, and the day of the file in which the CEO approved it |
| how many tasks are done | the epic's `tasks:` and the state of each ticket. A dropped task counts on neither side |
| what is still missing | the tasks that are not built, folded; the open boxes under the epic's `## Definition of done`; the date |
| **Today:** finished | the tickets' states now against those in the last commit before the period that changed a ticket |
| in work | the tickets in work, whose they are, and the newest commit on a branch `issue/<number>...` or of the ticket |
| stuck, and why | `waits:` in a ticket, and where it waits for another task that is done, the last `waits` in its `.steps` and the state of that other ticket; a paused queue; when nothing is in work, why the next task cannot be taken; each decision with `blocks: yes`; and "Blocked" in `BOARD.md` |
| **What needs you** | the open decisions, one file each, those that block work first |

- **The period** is the last 24 hours, or since the last status if that is longer ago. For a time before the first
  ticket the page lists nothing as finished and says so.
- **The date of a release** is named only when the epic's header holds it with the decision that gave it:
  `release: 2027-01-15, <decision file>`. Otherwise the page says that no date has been given. The program looks
  whether that file is there, not whether it names the day. `atrio_tasks.py check` still calls the line an unknown
  field.
- **Each part says how old it is.** Only "Blocked" is written by hand; it carries the day of `Refreshed:` in `BOARD.md`.
- **What cannot be read is named in its place,** as "Not known": a ticket, a decision, a bullet without a file, git.
- **A private task** shows its number, its neutral title and where it stands; **a private decision** only its number.

## The answers

The CEO picks an option, writes a note, and one button copies all answers for the CTO's window. There
`tools/atrio_asks.py take` reads them. An answer to a decision that has changed or closed since is refused, with what
changed. The page keeps nothing: a reload forgets what was typed.

## What it cannot do

- It is a picture of one moment. It does not renew itself.
- It is as true as the records. If a line is wrong, mend the record it came from, never the page.
- It gives no forecast and no judgement.

The page itself is drawn by the skill [`/roadmap-page`](../skills/roadmap-page), "The short form" in its
[`references/data.md`](../skills/roadmap-page/references/data.md).
