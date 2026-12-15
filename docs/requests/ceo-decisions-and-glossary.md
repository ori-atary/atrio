# Request: decisions the CEO can take in a glance, a project glossary, and dates the board can read

**Asked by:** the CEO, 2026-12-15. **Kind:** a request for a change to the standard and its templates, for the CTO
to rank and the Architect to shape. **Status:** proposed. Nothing in the ATRIO repository changes until the CTO
decides and the CEO gives his go. The backlog lines it asks for are at the end of this page.

## What the CEO asked for, in his words

- On the decisions waiting for him: "the waiting on you part, which is SUPER IMPORTANTTT, is not ready, too verbose,
  many words and text and information, no CEO executive summmary - name of the feature, and final effect impact for
  the project. and every decision will come as the form of "what? (what is this), so what ?(why this thing is
  important, why is this somthing even elevated to you as ceo), and "now what?" usually the options of "ask"
  mechanism".
- On a glossary: ""glossary" for sure. as for each project." And: "glossary is somthing i consider adding to the
  standard. as i want the agents to be aware to it, and enrich him as times go by".
- Optional, his choice per project: being questioned hard on a decision before he answers ("combining "grill-me"
  skill here some how (or just allow it to be added if user want)").

## What ATRIO 2.6 records today (read at the v2.6 tag)

- **The CEO's page** (STANDARD §13 rule 6, `templates/BOARD.md`): "the decisions waiting for the CEO with
  recommendations", as free bullets. No fixed shape.
- **A brief's "Decisions for the CEO"** (`templates/brief.md`): "at most three ... Each: the question, the options,
  "Default:", why." The closest to what he asks, but one paragraph, with no feature line and no "why it is his".
- **Intake** (§4 step 1): the CTO asks for a brief's decisions "together, in one message, each with its options and a
  recommended default".
- **The CTO's state file:** decisions that wait on him are often only a phrase in prose ("Open for the CEO: ...").
- **The feature and its effect** exist per brief: its title ("the outcome in one line") and "The short version"
  ("What the CEO gets and why now"). A decision on the CEO's page does not cite its brief by a fixed rule.
- **Words in a fixed sense** exist only per brief, in the full form's "Definitions". There is no project glossary,
  and no role reads or keeps one.

ATRIO for VS Code already shows each decision as an executive summary built from these records: the brief's title
and short version on top, then What, So what and Now what, with the options as buttons. Where a record has no
labelled field for a part, the panel cuts it from the record's words and marks it. This request asks the standard to
write those parts on purpose, so nothing has to be cut or guessed.

## The ask, part 1: every decision for the CEO in one shape

One shape, used on the CEO's page, in a brief's "Decisions for the CEO", and in the intake message:

```markdown
- **<feature>: <the question, ending in "?">** (<brief id>)
  - **Effect:** <what the project gets or loses, in one line>.
  - **What:** <what is being decided, in one or two sentences, in the glossary's words>.
  - **So what:** <why it matters now>. <Why it is the CEO's: the §2 line it crosses, or the call of taste it is>.
  - **Now what:** Options: <A>; <B>; <C>. Default: <A>, because <the reason>.
```

Rules the Architect is asked to weigh:
1. The feature is the brief's one-line outcome, and the effect is from its short version, so the CEO sees the same
   words on the board, in the brief and in the panel.
2. "Why it is the CEO's" is required. A decision with no reason to reach him is one the CTO takes and records
   (§4 step 1 already says so); this line makes that check visible.
3. Options are two to four, each short enough for a button. The default names one of them by its words.
4. The full reasoning, alternatives and uncertainties (§3 CTO, "preserve informed human ownership") stay in the
   brief or the decision file, cited by id, not on the CEO's page.
5. The check (§15, `atrio_check.py`) could test the shape: the four labels present, the question ending in "?",
   the default naming one option.

## The ask, part 2: a project glossary in the standard

A proposal, for the CTO and the Architect to decide its path, owner and format:

- **One file per project at a fixed path.** Suggested: `board/GLOSSARY.md`, beside the CEO's page and the backlog.
  (Alternative: `docs/glossary.md`, if it belongs with the Architect's knowledge rather than the board.)
- **Every role reads it** when it starts or boots again after a hand-over, with its state file.
- **Any role adds or refines a term** when a new one comes up in its work (a brief's Definitions, a ruling, a
  review), in the same change that first uses it.
- **One role keeps it tidy.** Suggested: the Architect (one meaning per term, no duplicates, terms retired when
  the code loses them), with the CTO keeping its words plain for the CEO.
- **Decisions use its terms**, and a brief's Definitions either cite the glossary or add to it.
- **Entry format** (suggested, one line each, so a diff shows exactly what changed):

```markdown
- **<Term>**: <its meaning in plain words>. (<date>, <role>, from <id>)
```

ATRIO for VS Code reads `board/GLOSSARY.md` (or `docs/glossary.md`) as it is, with the in-flight briefs'
Definitions, and never writes it: it underlines each term in a decision, with its meaning on hover, and lists the
glossary on the CEO page. Until the file exists, that list is empty with a note on how it gets filled.

## The ask, part 3 (optional): being questioned before answering

No change to the standard is needed. ATRIO for VS Code has an optional "Grill me first" button (setting
`atrio.grillMe`, off by default). It sends the role that asked, through the same confirmation as any message, a
request to question the CEO on the decision one hard question at a time before he answers. The CTO may want a line in
its skill on how to run that questioning: reasons, options, trade-offs and what the project would regret, then the
answer recorded as usual (§13 rule 3).

## The ask, part 4: dates and cost the board can read

The CEO asked for a board of the work: what is in the backlog, what is in progress and at which stage, what was
done, sorted by date, each row with its id, "how much time we gave it" and "how much time it took". ATRIO for VS Code
now draws that board from the 2.6 records, read-only. What 2.6 records, and what it does not:

- **Given and took.** The backlog keeps "Estimate central", "Estimate buffered" and "Measured" per item, in tokens or
  the installation's unit. The panel shows these as Given and Took. ATRIO budgets in tokens, not hours, so the panel
  shows no hours.
- **Dates.** No backlog line carries the day it was added, no lane records the day it went in flight, and an
  acceptance is recorded in free text. The panel falls back to the day git recorded each line or brief, and marks it
  as such. That is the day of the commit, not the day of the event.

Proposed, all optional for old records:

1. **Added.** A column `Added` (YYYY-MM-DD) in each backlog table, written by the CTO when the line is ranked.
2. **Started.** In a lane file's "Lane states", the first `in flight` line starts with its date, in the form the
   state lines already use (`2026-12-15: **C1:** in flight`).
3. **Accepted.** The acceptance is one line in a fixed form, in the brief or its lane file:
   `**Accepted:** YYYY-MM-DD, by the CTO`.
4. **Measured, always.** "Measured" is filled at every acceptance, in the same unit as the estimate, so Given and
   Took compare.
5. **A calendar time box (the CTO decides).** If the CEO's "how much time we gave it" means calendar time, an
   optional `Due` date on the brief would answer it. The panel shows it only where it exists.

The panel reads each of these when present and keeps the git fallback for older records.

## Non-goals

- No new authority for any role: the CEO still answers in the role's window, and the CTO still records his words.
- The panel never edits the glossary or a decision record.
- No change to the caps of §3 CTO (at most three decisions in the routine summary).

## Acceptance

- The templates (`BOARD.md`, `brief.md`) show the decision shape, and the check accepts and rejects it as designed.
- The glossary's path, owner and entry format are written in the standard (§12 files, §13 the board, §8 boot reads).
- A brief's Definitions and the glossary agree, by rule.
- Every role's boot reads the glossary, tested where boots are tested.

## The backlog lines asked for

Proposed for the CTO, who issues the numbers and the ranks (STANDARD §13 rule 2, §14 rule 2):

| # | P | Item | Size |
|---|---|---|---|
| (next) | (CTO) | **Decisions for the CEO in one shape** (the CEO, 2026-12-15; this request, part 1): feature, effect, What, So what with why it is his, Now what with options and a default; on the CEO's page, in briefs and at intake; checked by `atrio_check.py`. | S |
| (next) | (CTO) | **A project glossary in the standard** (the CEO, 2026-12-15; this request, part 2): one file per project at a fixed path, read at every boot, grown by any role, kept by one; decisions use its terms. | S |
| (next) | (CTO) | **Dates the board can read** (the CEO, 2026-12-15; this request, part 4): an Added column on the backlog, a dated first in-flight line, a fixed acceptance line, Measured filled at every acceptance; optional Due date on a brief if the CEO wants a calendar time box. | S |
