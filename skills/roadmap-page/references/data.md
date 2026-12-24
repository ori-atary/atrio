# The plan: every field of the `roadmap-data` block

The page draws itself from one JSON object. Write it as a `.json` file, then
`python scripts/fill.py plan.json page.html`. Texts are plain text; the only markup is `**bold**`.
Nothing is read as HTML, so a quote, `<` or `&` in a text is safe.

## The page

| Field | Required | What it is |
|---|---|---|
| `title` | yes | The page's name, two to four words, also its `<title>` (`fill.py` sets it). A name, never "Name: explanation". |
| `asOf` | yes | `YYYY-MM-DD`: the day the plan was written from the project's records. |
| `dateFormat` | no | `dmy` (default, 30/10/2026), `mdy` or `iso`. |
| `lead` | yes | The bottom line: one or two sentences that answer the reader's question. Put the key numbers in `**bold**`. |
| `note` | no | The basis of the numbers (the pace an estimate assumes, the run gap of the hours, what can stretch it). |
| `today` | no | A list of facts about where things stand: `{title, chip, state, text}`. `state` colours the chip: `off` (red: not there), `mid` (amber: partly), `ok` (green: done), `now` (orange: happening now), `next` (accent: lined up), `later` (grey). |
| `todayTitle` | no | Default "Where it stands today". |
| `built` | no | One green line: what is already done. |
| `shape` | yes | `timeline` (a road to a goal) or `train` (releases of a product in use). |
| `spend` | no | Spend against the grant: see below. |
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
| `scoped` | solid accent | work sized in a written plan and covered by a recorded grant |
| `estimate` | striped | the CTO's own forecast, with no detailed plan or grant behind it |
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

## `spend` (spend against the grant)

`{title, unit, note, grantedTitle, forecastTitle, rows}`. `unit` is required: the installation's own unit (tokens
where its profile says so), named in the words the CEO reads. Amounts are plain numbers; the page writes them as
`21M`, `350k`. `rows`:

| Field | What it is |
|---|---|
| `label` | What the money is for. |
| `kind` | `granted` (default) or `forecast`. Granted rows are drawn solid, then the forecast rows in their own group, striped. |
| `amount` | Granted: the amount the CEO granted (the central figure). Forecast: the CTO's own figure. |
| `spent` | Granted only: spent so far, drawn as the darker part of the bar. Above `amount` is a warning. |
| `ceiling` | Granted only: the most that may be spent without asking again, drawn as a grey line beyond the bar, ending in an upright stop. Not below `amount`. |

`grantedTitle` and `forecastTitle` rename the two groups (defaults "Granted work" and "The CTO's own forecast, not
granted"). A forecast row has no `spent` and no `ceiling`: it is not granted.
