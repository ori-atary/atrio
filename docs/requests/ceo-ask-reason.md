# Request: a role asks itself "so what?" before it asks the CEO

**Asked by:** the CEO, 2026-12-16. **Kind:** a request for a change to the standard, its templates, the role skills
and the check, for the CTO to rank and the Architect to shape. **Status:** proposed. Nothing in the ATRIO repository
changes until the CTO decides and the CEO gives his go. The backlog line it asks for is at the end of this page.

## What the CEO asked for, in his words

- On decisions that reached him with a What and a Now what but no So what: "almost everything being reported should
  have a so what".
- On the two fixes put to him (this request, and a separate change to ATRIO for VS Code): "Write both".
- On what the So what is for: "the so what should be also relevant and valuable to the mechanism, so we dont create
  an "extenstion dashboard overhead" for the real active live cto session. i would expect my self to answer the so
  what question as it reveals why things matter, or even expose if they are eventually not that matter."

## The short version

Before a role escalates a matter, it answers "so what?" for itself: why this is the CEO's (or, for a TL or the
Architect, the CTO's), and what it changes. The answer does the work. It shows why the matter is worth the CEO's
attention, or it shows that it is not, and then the role decides it or drops it instead of asking.

When the answer holds, it travels with the ask as one sentence labelled `So what:`, in the ask the role was writing
anyway. Nothing extra is written for a dashboard or a report, and the live CTO session gains no new file, section or
pass: one sentence it already had to think through.

This widens part 1 of the request `ceo-decisions-and-glossary` (which already proposes a So what line in the
decision shape) from a field in the shape to a step in the mechanism.

## What ATRIO 2.6 does today (read on main)

- **Who decides** is set by §2. §4 step 1 already says that what the CTO may decide itself, it decides and does not
  ask. Nothing asks a role to test an escalation against that before sending it.
- **A brief's "Decisions for the CEO"** (`templates/brief.md`): "Each: the question, the options, "Default:", why."
  The "why" is the reason for the default, not the reason the question reaches the CEO. The check
  (`tools/atrio_check.py`, `_decisions`) fails a decision with no `Default:`; it reads nothing else.
- **The CEO's page** (§13 rule 6, `templates/BOARD.md`): "the decisions waiting for the CEO with recommendations".
- **Intake** (§4 step 1): the CTO asks for a brief's decisions "each with its options and a recommended default".
- **A raise beyond the CTO's own** (§10): "goes to the CEO in one line". The line's content is not set.
- **A disagreement between the Architect and the CTO** (§3): "one page with both views side by side". It does not say
  what the CEO's choice changes.
- **A TL's or the Architect's question to the CTO** (§3, §15 rule 1): a request names "what is asked, what the answer
  must hold", but not why it should go up rather than be settled where it is.
- **The CTO with the CEO** (§3): "explain the underlying reasoning, meaningful alternatives, trade-offs and
  uncertainties" for a consequential decision. The duty exists for the big ones; nothing asks the small ones to show
  why they are his at all.

So a question can reach the CEO without anyone having asked whether it should. He then does that test himself, and
sometimes finds the answer is that it did not matter.

## The ask

### 1. The "so what?" step comes before the escalation

A role that is about to send a matter up (a TL or the Architect to the CTO, the CTO to the CEO) first writes, for
itself, two short answers:

1. **Why it is theirs.** For the CEO: the §2 row it falls under (direction, a major commitment, a new design, policy,
   the governing rules, the go list), a raise past the CTO's limit (§10), a disagreement between roles (§3), or a
   call of taste the CTO chose to bring him (§3 CTO). For the CTO: the §2 or §3 limit the TL or Architect would
   cross by deciding it.
2. **What it changes.** What the project gets or loses, what waits on the answer, or what waiting costs.

Then the role acts on what it found:

- **Both answers hold:** it sends the ask, with the answers as its `So what:` line.
- **No answer to "why theirs":** the matter is the role's own. It decides it and records it as it records any
  decision of its own (§13 rule 3), or it passes it to the role whose matter it is.
- **No answer to "what it changes":** either the matter does not matter and the role drops it, or the role does not
  know enough yet and finds out first. Either way it does not ask yet.
- **Unsure whether it is the CEO's:** it asks, and says so, instead of guessing: `So what: unsure it is yours: <why it
  might be>; <what it changes>.` The answer is recorded, so the next ask of that kind is settled.

The step is a test the role runs before it writes, not a paragraph it adds after. Most of the time it takes a
sentence; when it ends in "decide it" or "drop it", it saves a whole ask.

### 2. How the CTO uses it

- **On a TL's or the Architect's ask:** the CTO reads its `So what:` first. If the "why the CTO's" does not hold, the
  CTO hands it back to be decided where it is. If it holds for the CTO but not for the CEO, the CTO decides it. Only
  when it holds for the CEO too does the CTO pass it up, with the So what restated for the CEO in one sentence.
- **On its own asks:** the CTO runs the same step before it writes a decision into a brief, onto the CEO's page, into
  the intake message or into a raise. An ask that fails the step never reaches the CEO's page.
- **At the routine summary** (§3 CTO): open items whose So what has gone stale (what waited on them no longer waits)
  are dropped or decided rather than carried forward.

### 3. One sentence, in the ask already being written

The line is a by-product of the step, so it adds no record of its own:

```markdown
So what: <why it is theirs>; <what it changes, or what waits on it>.
```

- In a written-out decision (a brief, the CEO's page, the intake message), it sits in the shape that
  `ceo-decisions-and-glossary` part 1 proposes, unchanged: Effect, What, So what, Now what.
- In a one-line ask (a raise, a go request, an open item, a question in a window):
  `Open for the CEO: <question?> So what: <why his>; <what it changes>. Default: <A>.`
- No new file, section or field anywhere else. A matter that is decided or dropped at the step leaves no So what
  behind, only the decision a role records anyway.

So what is separate from the default's "because": the default's reason says why the role recommends an option; So
what says why the question went up at all.

### 4. Where the rule lives

Suggested places, for the Architect to choose:

- **§15 Handoffs, rule 1**: a request that goes up (to the CTO or the CEO) first answers "so what?"; if it cannot, it
  is decided or dropped where it is; if it can, the answer goes with it, labelled `So what:`.
- **§3 CTO, "With the CEO"**, and **§3 TL and Architect**: one line each pointing to §15, at the place each already
  speaks of escalating.
- **§4 step 1, Intake**: "each with its options, a recommended default and its So what".
- **§13 rule 6, the CEO's page**: "the decisions waiting for the CEO, each with its So what and a recommendation".
- **`templates/brief.md`**: "Each: the question, the options, "So what:", "Default:", why."
- **`templates/BOARD.md`**: the section heading's comment shows the shape.
- **The role skills** (`atrio-cto`, `atrio-architect`, `atrio-tl`): one line each, where each one already escalates.

### 5. What the check holds

- **A brief:** `_decisions` fails a decision with no `So what:`, as it fails one with no `Default:` today.
- **The CEO's page:** a warning for a decision with no `So what:`, so a refresh is not blocked.
- **State files and windows:** not checked. They are prose, and a check there would hold the form and never the
  truth.

The check shows form and never truth (its own rule): it cannot tell a real reason from filler, or tell that an ask
should have been dropped. The step itself, and the CTO's reading of a TL's or Architect's So what, are what hold that.

### 6. Old records

Records are corrected forward (§13 rule 5). An ask written before this change keeps its form. An ask still open when
this change lands goes through the step at the CTO's next refresh of the CEO's page: it is kept with its So what, or
decided, or dropped.

## Overlap with other requests

- **`ceo-decisions-and-glossary`, part 1** (branch `design/ceo-decisions-and-glossary`): it proposes the decision
  shape with a So what line and "Why it is the CEO's is required". This request does not repeat the shape. It adds
  the step before the ask (and what happens when it fails), the same step for a TL's or the Architect's ask to the
  CTO, the CTO's use of it, the one-line form, and the check on the CEO's page. If the CTO ranks both, they are best
  built as one item.
- **`autonomy-levels`** (branch `design/autonomy-levels`): at the Delegate and Autonomous levels, a decision taken
  without the CEO goes to the "Decided without you" log. The same step decides what lands there: a matter whose So
  what holds for the CEO but was decided under the level's grant is logged with that So what; a matter that failed
  the step is not logged at all.

## Non-goals

- No new authority for any role, and no change to what reaches the CEO: §2 still decides that. The step only makes
  each role check §2 before it asks.
- No new record, file or section for a reader of the board. The line exists because the step was taken.
- No cap on length beyond the existing ones (§3 CTO: at most 2 pages and 3 decisions in the routine summary). The full
  reasoning of a consequential decision stays where §3 CTO puts it.

## Acceptance

- The standard names the "so what?" step before any escalation (to the CTO or the CEO), its two answers, and what a
  role does when either fails or when it is unsure.
- §3 says how the CTO reads a TL's or the Architect's So what before passing an ask up.
- The templates (`brief.md`, `BOARD.md`) show the `So what:` line.
- The check fails a brief's decision without `So what:` and warns on the CEO's page, tested both ways.
- Each role skill says it in one line where it escalates.

## Open questions for the CTO

Each with a recommendation.

1. **One item or two?** Build this with `ceo-decisions-and-glossary` part 1, or on its own? *Recommended:* one
   backlog item; this request turns that part's field into a step.
2. **TL and Architect asks to the CTO:** should they always carry a So what, or only when the role thinks the matter
   should reach the CEO? *Recommended:* always, as one clause ("why the CTO's"), since the CTO's first act on any ask
   is to decide whether it is its own; it is the same step one level down.
3. **A dropped matter:** does the role record that it dropped something at the step? *Recommended:* only when the
   matter was already on record (an open item, a finding); then one line closes it with the reason. A matter that
   was never written down leaves nothing.
4. **How strict is the check?** Fail on a brief, warn on the CEO's page, nothing on state files? *Recommended:* yes,
   as in section 5.
5. **Does a go request need a So what** when the §2 go list is itself the reason? *Recommended:* yes, short: the row
   (for example "the go list: a release") and what waits on it.
6. **Reports, not asks:** should a status line the CEO reads but does not answer (a risk, a slip, a milestone) also
   pass the step? The CEO said "almost everything being reported". *Recommended:* yes for risks and slips, in their
   own words without the label: if the CTO cannot say what a risk changes, it is not reported to the CEO.
7. **The "unsure it is yours" form:** keep it, or require the role to decide? *Recommended:* keep it; a recorded
   answer settles that kind of question for next time, which is cheaper than a wrong guess either way.
8. **Who writes the standard's lines?** *Recommended:* the Architect drafts, in an `/atrio` window the CEO opens, as
   for any governing change (I6).

## The backlog line asked for

Proposed for the CTO, who issues the number and the rank (STANDARD §13 rule 2, §14 rule 2):

| # | P | Item | Size |
|---|---|---|---|
| (next) | (CTO) | **Ask "so what?" before asking up** (the CEO, 2026-12-16; this request): before a role escalates, it answers why the matter is the next role's and what it changes; if it cannot, it decides or drops it; if it can, the answer goes with the ask as one `So what:` sentence. The CTO reads a TL's or Architect's So what before passing an ask up. Checked in briefs, warned on the CEO's page. With `ceo-decisions-and-glossary` part 1 if ranked together. | S |
