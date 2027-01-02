# What ATRIO needs to know

This page describes v2.10, which is not released yet: a project that `v2.8` sets up has other pages.

ATRIO works by what stands in your project. This page shows each thing it needs, and where that stands. You fill in nothing here: `/atrio` asks, and writes each answer in its place.

**What nobody knows is written down too,** as an Unknown. An Unknown is no permission, and it stops no other work. Before a decision that depends on it, the role finds it out or asks you.

| What | Why | Where it stands | Who keeps it true | Who reads it, and when |
|---|---|---|---|---|
| What the project is for, and for whom | or the right thing is built for the wrong people | `<board>/PROJECT.md`, Background | the CTO | the three roles, at each start |
| What "working" means | so that "done" can be seen | the same page, So what | the CTO | the same |
| What must never break or leave | a builder can't guess it | the same page, Assumptions and principles | the CTO | the same |
| What the organisation demands | such a rule may stand in no code, and is then broken without anyone knowing | `.claude/atrio/PROFILE.md`, Hard rules | you, in an `/atrio` window | the three roles, at each start; the reader, at each change |
| What the organisation offers | or it is built a second time | `<board>/PROJECT.md`, What the code does not show | the CTO | the three roles, at each start |
| How it is built and tested, and what must not run on this machine | so that a test does no harm | `.claude/atrio/PROFILE.md` | you, in an `/atrio` window | the three roles, at each start |
| What makes the code trustworthy | so that builder and reader measure by the same | `docs/trust.md` | the Architect; its third part only on your word | the builder, before the first line; the reader, at each change; the CTO, before accepting |
| The borders between the parts, and the conventions | or each change draws them anew | `docs/architecture.md` | the Architect | the Architect, at each start; the reader, at each change |
| Where a fault would reach far | there two readers look, and a design comes first | the list `risky` in `.claude/atrio.json` | you, in an `/atrio` window | the merge tool and the program for the tasks |
| What was decided, in your words | so that nobody asks or guesses a second time | `<board>/decisions/` | nobody changes it; a new line corrects it | the CTO; the reader, at each change |
| What the last one learned at a place in the code | the next one starts without it | `docs/notes/` | whoever finds a line untrue takes it out | the Team Lead, before building there |
| Your machine, and how you want to be told things | it belongs to you and not to the project | `atrio/LOCAL.md` in your Claude Code folder, never in the repository | you | the three roles, at each start |

## One example, filled in
Made up: a rowing club lets its members book boats with a small web app. Two people build it, in a private repository.

| What | What stands there |
|---|---|
| For what, for whom | Members book a boat from their phone. Not for guests. |
| What "working" means | A member books in under a minute. No boat is ever booked twice for the same hour. |
| What must never break or leave | Phone numbers never leave the club's server. |
| What the organisation demands | The sign-in of the club's association must be used; its handbook says so, and the treasurer has it. A new paid service needs the treasurer's yes. |
| What it offers | The association has a mail service. On offer, not demanded. |
| An Unknown | "Unknown: how long bookings may be kept. It stops no other work. Before a decision that depends on it, look in `board/decisions/` whether it is answered; if not, find it out or ask the CEO." |
| How it is built and tested | `npm test`. Never against the real booking list. |
| What makes the code trustworthy | The clock is never faked when two bookings meet. Before a task is accepted, somebody has booked a boat on a phone. |
| Borders | Only the booking part writes bookings; the pages ask it. |
| Where a fault would reach far | Sign-in; the table of bookings. |
| What was decided | 3 May: no payments in the app. |
| What the last one learned | "The association's sign-in gives no e-mail address: ask for it once." |

**If your project is public,** the rules of your organisation don't go into it: only the place where a rule stands, in words that give nothing away.

More: the questions, word for word, in [`skills/atrio/templates/intake.md`](../skills/atrio/templates/intake.md); every file that the setup writes, in [`docs/adopting.md`](adopting.md#what-a-project-gets), "What a project gets".
