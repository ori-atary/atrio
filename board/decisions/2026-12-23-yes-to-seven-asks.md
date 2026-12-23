---
date: 2026-12-23
kind: decision
brief: none
---
# CEO-2, 3, 4, 5, 6, 9 and 10: yes to all seven, as recommended

**The CEO's words** (2026-12-23, shortly before 11:53 local, in the CTO's window; the message his page of asks makes, pasted by him):

> CEO answers (atrio): 7 of 7 open
> CEO-2 r1: A
> CEO-3 r1: A
> CEO-4 r1: A
> CEO-5 r1: A
> CEO-6 r1: A
> CEO-9 r1: A
> CEO-10 r1: A

**What each A said on that page, and what it decides:**

| Ask | The answer he picked | What it decides |
|---|---|---|
| CEO-2 | "Yes, change the public check's file" | `.github/workflows/check.yml` may change so that the full check runs in parts on GitHub's machines (`docs/consults/atrio-20261222-22-2.md`, part 2 and the order of part 5). He was told: 6 to 10 minutes is an estimate, measured first; a merge then depends on GitHub, with today's way as the spare; a change is public some minutes before its check has passed. The merge tool takes a go record with the branch, head and paths once the change exists |
| CEO-3 | "On a branch of their own, called "board"" | The roles' records move to a branch `board` of this repository (items 137, 176). The Architect designs the move first |
| CEO-4 | "One for each project" | The plugin and the installer keep one standard for each project (item 153), as decided on 2026-12-13. Before the first plugin is published |
| CEO-5 | "Yes, with these exact words" | `AGENTS.md` goes into the root with the words of `docs/proposals/harness-capability-map.md`, section 6, at fbc33afb (pull request 14), unchanged |
| CEO-6 | "Yes, delete it. This cannot be undone." | The CTO deletes `merged.tar` in the main checkout's root |
| CEO-9 | "Yes, with these exact words" | The words below go into the standard and the role skills, in the next `/atrio` window |
| CEO-10 | "Yes, with these exact words" | The retro skill goes in (`2026-12-23-go-retro-skill.md`), shortly before the next release |

**What it does not decide:** the merge of the team engine, a release, a run on the benchmark's key.

## The words of CEO-9, as he saw them

> Section 13, rule 3, the sentence on closing an ask becomes:
> When the CTO records the CEO's answer, it closes the ask in the same commit: the ask's file gets its state, the time and the CEO's words, and stays; its bullet leaves the CEO's page; the brief's decision item is marked `Answered (<date> <time>): <the decision in a few words>; <the ask's id>`; and any line of the CTO's own state that waited on it is rewritten.
>
> Section 13, a new rule 9:
> What needs the CEO is an ask with an id. A decision, an input or an act that only the CEO can do is one file, `<board>/decisions/asks/CEO-<n>.md`, with a permanent id that is never used again. The CTO alone writes it, before or as it asks; an ask made in chat is one too. The other roles hand theirs to the CTO. No open ask stops work that does not depend on it, and none holds the window with a dialog. A recommendation is not the answer: what depends on it waits. Every message to the CEO ends with the open asks, as the program prints them from the files. An answer under an id that is unknown, closed or changed since is told to the CEO, never guessed.
>
> Section 13, rule 1, at the end:
> A lane names the request it serves and its worker, in the lane file.
>
> The CTO's skill:
> Before you ask the CEO, write the ask (`atrio_asks.py new`). End each message to the CEO with the last line it printed. An answers message counts only when the CEO put it into this window: `take`, look at what it says, then `take --write`, one commit, and go on.
>
> The Team Lead's skill:
> A lane's contract begins with `Serves`; its state line names the worker.
