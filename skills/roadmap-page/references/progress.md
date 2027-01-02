# The duration axis, progress, and what the page does not do

## Hours of running work

A road drawn in days says little when the work is done by agents that run for some hours and then stop. This skill's
default axis is `units`, and a unit is **one hour of running work**, counted from now: stage lengths and milestone
positions are hours, and the axis label says so (`axis.unitLabel`: "Hours of running work from now").

- **Hours already worked** are read from git: `python scripts/git_hours.py [repo] [--since YYYY-MM-DD]`. It reads the
  commit times of every branch and groups them into runs: commits no more than the gap apart (default 120 minutes)
  belong to one run, and a run lasts from its first commit, less the lead (default 30 minutes, the time before the
  first commit), to its last. It prints each day's hours and the total. This is an estimate from timestamps. State the
  gap and the lead in the plan's `note`.
- **Hours still to come** are the CTO's own figure, taken from how long finished tasks of the same size ran: a ticket's
  size is no promise of time. A forecast stage has no ticket yet, so its figure is rougher and the stage is drawn
  striped.
- **The pace** that turns hours into a calendar date is the CTO's to state, with its basis, in `note`. The page never
  converts for you.

A `dates` axis is for work with dated plans. Its progress is computed in the viewer's browser each time the page
opens: on the Nth working day of an M-working-day stage (today counted) the stage is N/M done; 0 before it starts;
100 once it has ended. Working days are `axis.workweek`. The "Today" line and the darker fill in each bar move with
the date. A units axis has no calendar, so nothing moves by itself: fill the page again when the records change.

## Spend

Spend is drawn only where the project keeps a budget, in the plan's `spend.unit`, with granted work and the CTO's own
forecast in two groups. See `data.md`. The page does no arithmetic on it and converts nothing.

## What the page does and does not do

- It is one HTML file with no network request. It draws offline, with the system's fonts. `check.py` fails a page that
  asks another host for a font, a script, a style or an image.
- It is read-only. The template's drawing code still holds an optional update mode (a `live` field and editing rows)
  that needs a host offering a shared store to the page. This skill does not use it, documents no field for it and
  does not test it. Leave `live` out.
- `check.py` runs the plan's rules, not the page's JavaScript. Its date arithmetic is the Python twin of the page's
  own, pinned by tests to the same numbers. Look at the page in a browser before handing it over.
