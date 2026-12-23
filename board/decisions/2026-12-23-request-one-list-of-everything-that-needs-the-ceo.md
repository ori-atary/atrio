---
date: 2026-12-23
kind: request
---
# One list of everything that needs the CEO: asks with IDs, one answers message, and requests that can be read

**The CEO's words** (2026-12-23, about 08:53 local, in the CTO's window; drafted with the vscode Team Lead):

> From the CEO: a request for ATRIO's core, with VS Code panel 0.8.0. It extends backlog item 94. The vscode TL drafted it with me.
>
> WHY
> I lose track of the project because I have to scroll through chat and ask you what is waiting for me. The CEO page should show me that, and you should keep working meanwhile. Today asks have no ID, some exist only in chat, and each answer I give wakes you separately.
>
> WHAT I WANT
> 1. One list of everything that needs me: decisions, input I must give, and actions only I can do. An ask made in chat is on the list too, before or as you ask it.
> 2. Every ask has a short permanent ID. It never changes when the text or its line moves, and is never reused.
> 3. Each ask says: its kind; the question; why it matters; the options and your recommendation; which request it belongs to; what waits for it; what goes on without it.
> 4. You do not stop for an open ask. Go on with all work that does not depend on it. A recommendation is not my answer: what depends on it waits.
> 5. End each message to me with one line: the open asks, by ID and a few words, those that block work first. Read it from the record, so that it survives a reset or a compaction.
> 6. I can answer some asks and leave the others. The panel saves my answers without waking you, then sends them as ONE message. Treat it as one turn: record each answer under its ID, close those asks, leave the others open, then continue. If an ID is unknown, already closed, or its question has changed since I answered, say so and do not guess.
> 7. Every request has an ID and a description I can read like an issue: what I asked, why, its state, its lanes and workers, its open asks and its result. Every lane and worker names the request it works on, in a record, so that the panel does not have to infer it.
>
> PROPOSED BY THE VSCODE TL (yours and the Architect's to change)
> - Message form: a first line "CEO answers: 3 of 5 open", then one entry per answer: ID, my choice, my words.
> - Reuse the backlog and brief IDs for requests; only asks need a new kind of ID.
> - The team engine's questions for me appear in the same list.
> - ATRIO's check fails an open ask that has no ID or lacks a required part.
>
> WHO DOES WHAT
> - ATRIO core: the record's form, the IDs, the role texts, the templates and the check.
> - The panel: the list, Commit, Submit and the request page. It only reads ATRIO's records. Saved answers stay in the panel until I submit, and I press Enter myself.
>
> DONE WHEN
> - With five open asks, I answer three on the CEO page and submit once. You take one turn, the three are recorded and closed, and the other two are still in your reminder line.
> - After a reset of your window, the reminder line is still right.
> - From a running worker I reach its request, and from the request its workers.
>
> WHAT I NEED BACK
> 1. Challenge this first: what is wrong, missing or too heavy for ATRIO.
> 2. The rank, the size, and what it moves.
> 3. The exact form of an ask and of the answers message, sent to the vscode TL before either side builds.
> 4. Until then, starting now: give every open ask an ID on the board and end your messages with the reminder line.

**What holds from now on:** point 4 of the last list. The IDs are `CEO-<n>`, in `board/BOARD.md`, "Decisions waiting"; each of the CTO's messages to him ends with the reminder line, read from there.
