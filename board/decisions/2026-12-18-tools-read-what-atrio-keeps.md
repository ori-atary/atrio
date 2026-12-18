---
date: 2026-12-18
kind: direction
---
# Tools around ATRIO read what ATRIO keeps; roles never feed a view

**The CEO's words** (2026-12-18, about 04:17 local, in the CTO's window, after the read-only check of why his VS Code
panel showed one card and a one-row timeline):
> Principle: tools around ATRIO (the VS Code panel, dashboards) read the files ATRIO already keeps for its own work.
> Roles never spend extra effort or tokens just to feed a view. If a view needs something ATRIO doesn't record, the view
> adapts, unless the record also helps ATRIO itself.
>
> Under that:
> - Go: items: in every brief, the brief tag on each carried backlog row, and plan.json kept in the repo at
>   board/roadmap/plan.json. These serve ATRIO's own tracking, and the roadmap must not live where a cleanup can lose it.
> - No: adding dates to the plan for the panel. The panel will draw the plan in hours.

**What it decides:**
- **The principle** binds every role. A view adapts to ATRIO's records; a role adds a record only when it serves
  ATRIO's own work.
- **Go:**
  - an `items:` line in every brief's frontmatter;
  - `(brief <id>)` on each backlog row a brief carries;
  - the roadmap plan kept at `board/roadmap/plan.json`, with no personal data or other projects' names, since the
    repository is public.
- **No:** dates added to the plan for the panel. The extension draws the plan in hours, and that is its own change.
- **The CTO's reading of the TL's proposals under it:**
  - **(d), catching the lane file up, and (a), fixed lane names:** these are ATRIO's own record (STANDARD §13 rule 1),
    which the TL and the CTO read to reconcile. Done as the standard already asks.
  - **(c):** already the procedure. No skill change.
  - **(b), a check that fails a stale lane file:** it helps ATRIO itself, but it is not needed for v2.7. It goes to
    the backlog.
