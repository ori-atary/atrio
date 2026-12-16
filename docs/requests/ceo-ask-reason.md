# Request: every ask to the CEO says why it reached him

**Asked by:** the CEO, 2026-12-16. **Kind:** a request for a change to the standard, its templates, the role skills
and the check, for the CTO to rank and the Architect to shape. **Status:** proposed. Nothing in the ATRIO repository
changes until the CTO decides and the CEO gives his go. The backlog line it asks for is at the end of this page.

## What the CEO asked for, in his words

- Looking at the CEO page of ATRIO for VS Code, where decisions showed What and Now what but no So what: "almost
  everything being reported should have a so what".
- On the two fixes put to him (this request for the roles, and a change to the panel so a missing reason shows):
  "Write both".

## The short version

Roles ask the CEO to decide without saying why the question is his or what it changes, so he has to work it out
himself. This request makes a **So what** line part of every ask and escalation to the CEO, in every place one is
written, and says what a role does when it has no reason to give. It widens part 1 of the request
`ceo-decisions-and-glossary` (which already asks for a So what in the decision shape) to every kind of ask, and adds
the rules that part leaves open.

## What ATRIO 2.6 records today (read on main)

- **A brief's "Decisions for the CEO"** (`templates/brief.md`): "Each: the question, the options, "Default:", why."
  The "why" is the reason for the default, not the reason the question is the CEO's. The check
  (`tools/atrio_check.py`, `_decisions`) fails a decision with no `Default:`; it reads nothing else.
- **The CEO's page** (§13 rule 6, `templates/BOARD.md`): "the decisions waiting for the CEO with recommendations", as
  free bullets. No reason is asked for.
- **Intake** (§4 step 1): the CTO asks for a brief's decisions "each with its options and a recommended default". No
  reason is asked for.
- **The CTO's state file:** asks that wait on the CEO are often a phrase in prose, for example a line that names an
  open item for him and nothing more.
- **A raise beyond the CTO's own** (§10): "goes to the CEO in one line". The line's content is not set.
- **A disagreement between the Architect and the CTO** (§3): "one page with both views side by side". It says nothing
  about what the CEO's choice changes.
- **A consult that changes the request** (§4 step 1): "the CTO takes it back to the CEO". No form.
- **A go** (§2 second row, recorded as `kind: go` in `board/decisions/`): the record quotes the CEO's words. The ask
  that came before it has no form.
- **The CTO with the CEO** (§3): "explain the underlying reasoning, meaningful alternatives, trade-offs and
  uncertainties" for a consequential decision. The duty exists for the big ones; nothing asks the small ones to say
  why they are his at all.

**What the panel does with this.** ATRIO for VS Code builds So what from the default's reason ("Default: A, because
...") or, failing that, from the record's other sentences. A record that holds only a question and options, or a
one-line state note, gives it nothing, and today the row is hidden. A change on the panel's branch
`design/so-what-not-given` (not merged) shows such a row as **So what: Not given** instead, so the gap is visible. It
keeps the row out only for a state-file sentence that asks no question and offers no options, which may be a status
note rather than an ask. It never writes a reason itself.

## The ask

### 1. Every ask to the CEO carries a So what

An ask to the CEO is any record or message in which a role asks the CEO to decide, approve, choose or give a go:
the decisions in a brief, the CEO's page, the intake message, an open item in a state file, a raise, a disagreement
page, a consult taken back to him, a go request, and a question in a role's window. Each carries one labelled line:

```markdown
So what: <why this is the CEO's>. <what it changes for the project, or what waits on it>.
```

The two halves answer the CEO's own two questions:

1. **Why it is his.** The §2 row it falls under (direction, a major commitment, a new design, policy, the governing
   rules, or the go list), a raise past the CTO's own limit (§10), a disagreement between roles (§3), or a call of
   taste the CTO chose to bring him (§3 CTO). One short clause, in plain words. Citing the row is enough; quoting
   it is not needed.
2. **What it changes.** What the project gets or loses, what waits on the answer, or what it costs to wait. One
   sentence, in the glossary's words where a glossary exists.

So what is separate from the default's "because": the default's reason says why the role recommends an option; So
what says why the question reached the CEO. A decision may have both.

### 2. Two forms, one label

**The full shape**, where a decision is written out (a brief, the CEO's page, the intake message). This is the shape
proposed in `ceo-decisions-and-glossary` part 1, unchanged except that its So what line follows the two halves above:

```markdown
- **<feature>: <the question, ending in "?">** (<brief id>)
  - **Effect:** <what the project gets or loses, in one line>.
  - **What:** <what is being decided, in one or two sentences>.
  - **So what:** <why it is the CEO's>. <what it changes, or what waits on it>.
  - **Now what:** Options: <A>; <B>. Default: <A>, because <the reason for A>.
```

**The one-line form**, where an ask is a line (a state file, a raise, a go request, a short question in a window):

```markdown
Open for the CEO: <the question, ending in "?"> So what: <why it is his>; <what it changes>. Default: <A>.
```

The same label in both forms means the CEO reads one word for one thing, and the panel reads one field for it.

### 3. A role with no reason does not send the ask

If a role cannot write the first half (why it is the CEO's), the question is not his:

- **The CTO** decides it and records it (§4 step 1 already says that what the CTO may decide itself, it decides and
  does not ask).
- **The TL or the Architect** takes it to the CTO, not the CEO (§3).

If the role is unsure whether the question is the CEO's, it says so instead of guessing:

```markdown
So what: unsure it is yours: <why it might be>. <what it changes>.
```

The CEO then answers the question, or says it is the CTO's. Either answer is recorded (§13 rule 3), so the next ask
of that kind is settled.

If a role cannot write the second half (what it changes), it does not know enough to ask yet, and it finds out first.

### 4. Where the rule lives

Suggested places, for the Architect to choose:

- **§15 Handoffs, rule 1** ("A request names its id and kind, who asks whom, what is asked, what the answer must
  hold"): add that a request to the CEO also names why it is his and what it changes, with the label `So what:`.
- **§3 CTO, "With the CEO"**: one line pointing to §15, so the role reads it where it talks to the CEO.
- **§4 step 1, Intake**: "each with its options, a recommended default and its So what".
- **§13 rule 6, the CEO's page**: "the decisions waiting for the CEO, each with its So what and a recommendation".
- **`templates/brief.md`**: "Each: the question, the options, "So what:", "Default:", why."
- **`templates/BOARD.md`**: the section heading's comment shows the full shape.
- **The role skills** (`atrio-cto`, `atrio-architect`, `atrio-tl`): one line each, at the place each one already
  speaks of the CEO.

### 5. What the check holds

- **A brief:** `_decisions` fails a decision with no `So what:`, as it fails one with no `Default:` today.
- **The CEO's page:** a warning for a decision with no `So what:` (the page is the CTO's prose; a warning, not a
  failure, keeps a refresh from being blocked).
- **State files:** not checked. They are prose, and a check on prose would hold the form and never the truth. The
  panel's "Not given" makes a missing reason visible there instead.

The check shows form and never truth (its own rule): it cannot tell a real reason from filler. The reviewer's eye and
the CEO's are what hold that.

### 6. Old records

Records are corrected forward (§13 rule 5). An ask written before this change keeps its form; the panel shows "Not
given" for it once its own change is merged. An ask that is still open when this change lands is rewritten with its
So what at the CTO's next refresh of the CEO's page.

## Overlap with other requests

- **`ceo-decisions-and-glossary`, part 1** (branch `design/ceo-decisions-and-glossary`): it already proposes the full
  shape, a So what line and "Why it is the CEO's is required" (its rule 2), on the CEO's page, in briefs and at
  intake. This request does not repeat that shape. It adds: every other place an ask is written (state files, raises,
  disagreements, consults, go requests, questions in a window); the one-line form; the split of So what into "why
  his" and "what it changes"; the rule for a role with no reason or an unsure one; and the check on the CEO's page. If
  the CTO ranks both, they are best built as one item.
- **`autonomy-levels`** (branch `design/autonomy-levels`): at the Delegate and Autonomous levels, a decision the
  organisation takes without the CEO goes to the "Decided without you" log. Each entry there would carry the same So
  what (why it would have reached him), so he can see what was decided in his absence and why it mattered.

## Non-goals

- No new authority for any role, and no change to what reaches the CEO: §2 still decides that.
- No cap on length beyond the existing ones (§3 CTO: at most 2 pages and 3 decisions in the routine summary). So what
  is one or two sentences; the full reasoning of a consequential decision stays where §3 CTO puts it.
- The panel never writes or fills in a reason.

## Acceptance

- The standard names So what as part of every ask to the CEO, with its two halves, the one-line form, and the rule
  for a role with no reason or an unsure one.
- The templates (`brief.md`, `BOARD.md`) show it.
- The check fails a brief's decision without `So what:` and warns on the CEO's page, tested both ways.
- Each role skill says it in one line where it speaks of the CEO.

## Follow-up in ATRIO for VS Code (not part of this request)

Once the label exists, the panel reads `So what:` first, before the default's "because" and before the record's
other sentences, and stops marking it as cut from the words. Until then it keeps today's fallback and the "Not given"
row.

## Open questions for the CTO

Each with a recommendation.

1. **One item or two?** Build this with `ceo-decisions-and-glossary` part 1, or on its own? *Recommended:* one
   backlog item; this request widens that part.
2. **One label or two?** `So what:` with two halves, or two labels (`Why yours:` and `Effect:`)? *Recommended:* one
   label, the CEO's own word, which the panel already shows. The full shape keeps its separate `Effect:` line for the
   feature's effect.
3. **How strict is the check?** Fail on a brief, warn on the CEO's page, nothing on state files? *Recommended:* yes,
   as in section 5.
4. **Does a go request need a So what** when the §2 go list is itself the reason? *Recommended:* yes, short: the row
   (for example "the go list: a release") and what waits on it.
5. **Reports, not asks:** should a status line the CEO reads but does not answer (a risk, a slip, a milestone) also
   carry a So what? The CEO said "almost everything being reported". *Recommended:* yes for risks and slips, in their
   own words without the label; the routine summary already opens with what the CEO gets (§3 CTO).
6. **The "unsure it is yours" form:** keep it, or require the role to decide? *Recommended:* keep it; a recorded
   answer settles that kind of question for next time, which is cheaper than a wrong guess either way.
7. **Who writes the standard's lines?** *Recommended:* the Architect drafts, in an `/atrio` window the CEO opens, as
   for any governing change (I6).

## The backlog line asked for

Proposed for the CTO, who issues the number and the rank (STANDARD §13 rule 2, §14 rule 2):

| # | P | Item | Size |
|---|---|---|---|
| (next) | (CTO) | **Every ask to the CEO says why it is his** (the CEO, 2026-12-16; this request): a `So what:` line (why it is his; what it changes) on every ask and escalation, full and one-line forms, the rule for a role with no reason, checked in briefs and warned on the CEO's page. With `ceo-decisions-and-glossary` part 1 if ranked together. | S |
