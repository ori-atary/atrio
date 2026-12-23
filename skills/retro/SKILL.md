---
name: retro
description: A critical look back over how work went in an ATRIO project, a week by default, from the project's own records. Each finding says what happened (with its record), why, and what now as a principle or a system solution. Use it when the CEO or a role asks for a retro, a look back or lessons learned over a period or a release.
---

# Retro

One page that says where the work went wrong or cost more than it had to, and what to change so that it does not
happen again. Look critically: what went well gets no finding. Change nothing in the project but the page.

## 1. Collect

The period is the last 7 days unless the asker names another one, or a release (then from the tag before it to it).

```bash
<PY> <skill>/scripts/collect.py <project> [--days N | --since YYYY-MM-DD] [--until YYYY-MM-DD] --out <scratch file>
```

`<PY>` is the interpreter of the machine's installation profile. The listing gives the tags, the telling commits,
branches reviewed more than once, the dated lane lines, and the records the period touched, with their paths.
It gives counts and size first and caps long lists; `--limit 0` lists all. The words that mark a telling commit are
English only: where the project writes its commits in another language, add `--all-commits`.

## 2. Read

The listing only points. Read the records behind it: retro inputs and state files (their lessons and misses), lane
lines that tell of a stop, a second round or a passed estimate, failed reviews, the CEO's decisions that correct or
repeat something, the backlog's new items. Measured spend where the project has a tool for it (in the ATRIO
repository, `tools/atrio_spend.py spend --since <date>`). Where the period is too large to read, read the largest
signals first and say what was left.

## 3. Judge

A finding is a gap between what was meant and what happened: rework, a miss told late, a wait, a cost past its
figure, a rule that did not hold, the CEO having to ask twice. Join instances with one cause into one finding.
Order by what it cost, largest first. At most 10. A claim with no record is left out; a cause you infer and no
record states is marked "inferred".

## 4. Write the page

Where the asker says; else `docs/retro/<last day>.md`. The page is as public as the project: no personal data,
machine path, secret or other project's internals.

```markdown
# Retro: <project>, <first day> to <last day>

<Two or three lines: the largest lesson first.>

## 1. <the finding in one line>
**What happened.** <The gap and the facts, each with its record: a path, a commit, a message id.>
**Why.** <The reason, then the conclusion.>
**Now what.** <The lesson, then the action as a principle or a system solution: a rule, a check, a tool, a coded
gate. Not a fix to the one instance. Say who decides it, and "already done" with its record where it is.>

## Not read
<From the listing's last section and from your own reading: what was not opened or only in part.>
```

Hand over the page's path and its three largest findings. Actions are proposals: they change nothing until the role
or the CEO who owns them takes them.
