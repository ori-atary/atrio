# The plan: every field of the `roadmap-data` block

The page draws itself from one JSON object. Write it as a `.json` file, then
`python scripts/fill.py plan.json page.html`. Texts are plain text; the only markup is `**bold**`.
Nothing is read as HTML, so a quote, `<` or `&` in a text is safe.

## The page

| Field | Required | What it is |
|---|---|---|
| `title` | yes | The page's name, two to four words, also its `<title>` (`fill.py` sets it). A name, never "Name: explanation". |
| `asOf` | yes | `YYYY-MM-DD`: the day the plan was written from the project's records. A status page counts its progress to this day, whenever it is opened. |
| `dateFormat` | no | `dmy` (default, 30/10/2026), `mdy` or `iso`. |
| `lead` | yes | The bottom line: one or two sentences that answer the reader's question. Put the key numbers in `**bold**`. |
| `note` | no | The basis of the numbers (the pace an estimate assumes, the run gap of the hours, what can stretch it). |
| `today` | no | A list of facts about where things stand: `{title, chip, state, text}`. `state` colours the chip: `off` (red: not there), `mid` (amber: partly), `ok` (green: done), `now` (orange: happening now), `next` (accent: lined up), `later` (grey). |
| `todayTitle` | no | Default "Where it stands today". |
| `built` | no | One green line: what is already done. |
| `shape` | yes | `timeline` (a road to a goal), `train` (releases of a product in use) or `status` (the page of a status meeting, below). |
| `spend` | no | Spend against the budget, only where the project keeps a budget: see below. |
| `stops` | no | `[{title, sub, see, needs, mark}]`: per stop, what the reader will SEE and what it NEEDS FROM THEM. `mark: true` highlights the stops that matter most. |
| `stopsTitle` | no | Default "What each stop means for you". |
| `checklist` | no | `{title, note, items: [..]}`: the steps only the reader can take. |
| `notes` | no | `[{bold, text}]`: short closing notes (an alternative order, what comes after). |
| `youWord` | no | The word before a station's `you` line. Default "You". |

## `timeline` (shape `timeline`)

| Field | What it is |
|---|---|
| `title` | The section heading. Default "The plan". |
| `axis.mode` | `units` (here: hours of running work from now; no calendar) or `dates` (real calendar dates; progress moves with the date). |
| `axis.max`, `axis.tickEvery`, `axis.now`, `axis.unitLabel`, `axis.nowLabel` | Units mode: the axis length, the tick step (default 2), where "now" sits (default 0), what a unit is (use "Hours of running work from now"), the now tick's word. |
| `axis.from`, `axis.to` | Dates mode: the first and last day drawn, `YYYY-MM-DD`. Every row must fall inside. |
| `axis.workweek` | Dates mode: the working weekdays, 0 = Sunday .. 6 = Saturday. Default `[1,2,3,4,5]`. Progress counts working days only. |
| `legend` | Optional words for the legend keys: `{scoped, estimate, owner, window, done, progress, milestone}`. Only the keys in use are drawn. |
| `lanes` | `[{name, rows: [..]}]`: groups of rows, such as "The team builds" and "Only you can do". |

A **stage** row: `{id, label, sub, kind, start, end}` in dates mode (both `YYYY-MM-DD`, inclusive), or
`{id, label, sub, kind, start, length}` in units mode (hours). `kind`:

| kind | Drawn as | Use for |
|---|---|---|
| `scoped` | solid accent | an epic or a task that has its ticket on the board |
| `estimate` | striped | the CTO's own forecast, with no ticket yet |
| `owner` | solid amber | the reader's own step, at that point |
| `window` | dashed amber | the reader's step, any time inside the window |
| `done` | green | finished |

A **milestone** row: `{id, label, milestone: true, key, at}` where `at` is a date (dates mode) or a number of hours
(units mode). `key: true` draws the larger, accent diamond: the one or two moments the reader asked about.

`id`: unique on the page, letters, digits and `_ - . ~ : @ +` only. Keep an id stable when you fill again.

## `train` (shape `train`)

`train.title` (default "The train") and `train.stations`, oldest first:
`{id, code, when, state, chip, title, lead, text, items, you}`.

| state | Drawn as |
|---|---|
| `shipped` | a filled green stop on a solid line |
| `current` | a larger orange stop, the row tinted (one at most) |
| `future` | an open accent stop on a dotted line (decided, lined up) |
| `later` | an open dashed stop (on the list, order not set) |

`code` is the short mark beside the stop (a release letter, "Next"); `when` is a date or a word under it;
`you` is the reader's own step for that station.

## `spend` (spend against the budget)

Only where the project keeps a budget. Where it keeps none, leave the field out.

`{title, unit, note, grantedTitle, forecastTitle, rows}`. `unit` is required: the unit in which the project keeps its
budget, named in the words the CEO reads. Amounts are plain numbers; the page writes them as
`21M`, `350k`. `rows`:

| Field | What it is |
|---|---|
| `label` | What the money is for. |
| `kind` | `granted` (default) or `forecast`. Granted rows are drawn solid, then the forecast rows in their own group, striped. |
| `amount` | Granted: the amount the CEO granted (the central figure). Forecast: the CTO's own figure. |
| `spent` | Granted only: spent so far, drawn as the darker part of the bar. Above `amount` is a warning. |
| `ceiling` | Granted only: the most that may be spent without asking again, drawn dashed beyond the bar. Not below `amount`. |

`grantedTitle` and `forecastTitle` rename the two groups (defaults "Granted work" and "The CTO's own forecast, not
granted"). A forecast row has no `spent` and no `ceiling`: it is not granted.

## `status` (shape `status`): the page of a status meeting

The CEO reads it, answers on it and pastes what it copies into the CTO's window. It draws eight sections in this order:
where we are, what has happened since the last status, what we assume (**what**); what matters now and why, risks and
challenges (**so what**); the timeline ahead, the decisions that wait, in short (**now what**). From "The page" above it
takes `title`, `asOf`, `dateFormat`, `lead` (optional here) and `note`; `today`, `built`, `stops`, `checklist`, `notes`,
`spend` and `live` are not drawn. The timeline is the top-level `timeline`, as above, drawn by the same code.
`examples/status.json` holds every field.

| Field of `status` | What it is |
|---|---|
| `project` | The name in the project's role commands (`atrio` from `/atrio-cto`): the first line of the copied message carries it. |
| `since` | `YYYY-MM-DD` of the last status. Left out, the page says it is not said. |
| `where` | `{text, remains: [..]}`: the milestone and what remains to it. |
| `happened` | `{facts: [{text, source}], all: [..]}`: at most seven facts, each with its source; `all` is the full list, folded. |
| `assumptions` | `{items: [{take, ifWrong, checked}]}`, at most five. `checked`: by whom and when, or "nobody yet". |
| `matters` | `{items: [{text, why}]}`. |
| `risks` | `{items: [{risk, ifComes, weDo}]}`, at most five. |
| `road` | Only for what is said about the timeline: `stale`, or `notRecorded` when there is no timeline. |
| `asks` | `{items: [..]}`, see below. With no open ask: `{items: [], none: true}`. |
| `short` | `{sentences: [..]}`: three to five sentences that would do if he read nothing else. |

**A section with no record says so:** `"notRecorded": true`. The page shows "Not recorded." and names it again under
"In short". An empty section without it is refused. **A section older than what it should know** holds
`"stale": {"asOf": "YYYY-MM-DD", "olderThan": "the last release, 30/10/2026"}`; the page shows it in amber. A missing
part of an entry (`source`, `ifWrong`, `checked`, `why`, `ifComes`, `weDo`) is shown as "not said" and `check.py` warns.

**Every value is of its kind:** a text is a text, a flag is `true` or `false`, `rev` is a whole number. `check.py`
refuses anything else, in `status`, in `timeline` and in the fields of "The page". It also refuses a text of only
blanks, and an empty text inside a list. `asOf` must be there; one after today is warned about.

### The short form: a status that a program fills

With `today` in `status` the page draws three parts and nothing else: the big picture, today, what needs you. A program
fills it from the project's records (`examples/status-today.json`), and everything in it says how old it is. Of the
fields above it takes `project` and `asks`; the others are refused beside it.

| Field of `status` | What it is |
|---|---|
| `readAt` | The time at which the records were read, with its zone: `2026-04-14T18:30:00+02:00`, on the day `asOf`. |
| `where` | `{lines: [..]}`, exactly three: `{label, text, age}`, and where they help `folded` (a folded list), `open` (what is open in the definition of done) and `after` (a closing sentence). |
| `today` | `{period, finished, inWork, stuck}`. `period` says since when. The other three are each `{items: [{text, age}], notKnown: [..], age}`: an item holds an `age` where its own is another than the part's, and `notKnown` names what could not be read. |
| `asks` | As above, in the order in which they are drawn: here a big one does not move up. Each that is not private also holds `age`, and `unread` names the asks that could not be read. |

### An ask

`{id, rev, type, blocks, question, why, options, recommended, waits, goesOn, reach, undo}`, as the ask's file holds them.
One differs in form: the file writes `blocks` as `yes` or `no`, the plan as `true` or `false`.

| Field | Values |
|---|---|
| `id`, `rev` | `CEO-<n>` and the revision, a whole number. |
| `type` | `decision` (he chooses), `input` (he tells us something), `action` (only he can do it). |
| `options` | `[{letter, text}]`; none for an input; `[{"letter": "A", "text": "Done."}]` for an action. |
| `recommended` | `{letter, why}`; for an input only `why`, what we would say in his place. |
| `blocks` | `true` when work stands still for it, else `false`. Every ask that is not private holds it. |
| `reach` | `piece` (one piece of work), `part` (one part of the project, and what is built on it), `project` (the whole project), `outside` (people or things outside it). Drawn as four steps. Left out: "not said". |
| `undo` | `easy` (within a day), `costly` (work is lost), `no` (cannot be taken back). Left out: "not said". |

**A big ask** has `reach` `project` or `outside`, or `undo` `no`. It stands first, and each of its options holds its
full account: `{letter, text, for, against, means, costs}`. A small one needs none, and stays short.

A missing `recommended` (its `letter`, its `why`), `why`, `waits` or `goesOn` is shown as "not said" and `check.py`
warns.

**A private ask** is `{"id": "CEO-9", "private": true}`, with its `letters` if wanted, and nothing else: the page is a
file that can be passed on. `fill.py` refuses to write any other key of it, or an `id` that is not `CEO-<n>`. It shows its number and "see the CTO's
window".

### What the page copies

The answers message `atrio_asks.py take` reads: `CEO answers (<project>): <entries> of <asks on the page> open`, then
for each answered ask `CEO-<n> r<rev>: <letter or words>` and his words, each line after `> `. Only a choice sends
anything: an option, or "My own words", which typing chooses for him on an ask where he has picked nothing. Once he
picks "Leave it open" himself, typing no longer changes the choice: his words stay in the box, are not sent, and the
page says so. Nothing answered, nothing copied. Where the browser refuses the clipboard (a page opened from the disk may), the text is shown,
selected, and the page says how it is copied by hand, on a phone too. The page
sends nothing and stores nothing: a reload forgets the answers.
