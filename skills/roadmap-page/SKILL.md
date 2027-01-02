---
name: roadmap-page
description: Build the one-page roadmap an ATRIO CTO shows its CEO, from the project's own records. The road is a timeline of stages (duration in hours of running work read from git, or in dates), a separate lane of the steps only the CEO can take, milestones, and what each stop means for the CEO, with work that has its ticket drawn apart from the CTO's own forecast, and spend only where the project keeps a budget. A project already in use gets a release train instead. The page is one plain HTML file that opens with no network, and may also be published where the project has an artifact host. Use it when the CTO presents status, or when someone asks to "show the road", "visualize the roadmap", "where are we and what is left", or for a release train, in a project that runs ATRIO (it has a CTO role and a board). In any other project, use a general pathway skill instead.
---

# Roadmap page

One page that answers "where are we, what is left, and what do you need from me?" for a CEO, drawn from the
project's real records. You write the plan as JSON, a script puts it into a template, a second script checks it, and
the page draws itself. You never hand-write the page's HTML.

## The files

| File | What it is |
|---|---|
| `assets/roadmap.html` | The template: the styles and the drawing code. Never fill it by hand. |
| `scripts/fill.py` | `python fill.py plan.json page.html` puts a plan into a copy of the template. |
| `scripts/check.py` | `python check.py page.html [--today YYYY-MM-DD]` checks the plan and prints each stage's progress by the dates. |
| `scripts/git_hours.py` | `python git_hours.py [repo] [--since YYYY-MM-DD]` reads hours of running work from git. |
| `references/data.md` | Every field of the plan. |
| `references/progress.md` | The duration axis, how progress is drawn, and what the page does and does not do. |
| `references/examples/` | Three plans for an invented project: `timeline-hours.json` (hours of running work, spend), `timeline-dates.json` (dates), `train.json` (releases). Start from the closest one. |

Run the scripts with the interpreter the machine's installation profile names (`<PY>`), never another. They use the
Python standard library only. The tests are `scripts/test_roadmap_page.py`.

## 1. Pick the shape

| The project is... | Shape | Axis |
|---|---|---|
| heading for a goal, worked by agents in runs | `timeline` | `units`, one unit = one hour of running work from now |
| heading for a goal that has dated plans | `timeline` | `dates`: progress moves with the date |
| already in use and shipping increments | `train` | stations: shipped, now, lined up, later |

If one project has both a product in use and a launch ahead, make two pages and link them in each one's notes.

## 2. Gather the ground truth first

Read before you write; every claim on the page must trace to a record or a live check.
- **The board.** `<board>` is the folder that the project's profile names.

  | Record | What the page takes from it |
  |---|---|
  | `<board>/PROJECT.md` | what the project is, what is decided, in work, next and open |
  | `<board>/tasks/BACKLOG.md` | the order of the epics, and of the tasks without one |
  | `<board>/tasks/<epic>/` | the tickets: what each is to achieve, its size and its state; the epic's ticket holds the order of its tasks. A task without an epic lies in `single/` |
  | `<board>/decisions/` | the CEO's directives and recorded answers |
  | `<board>/decisions/asks/` | the questions that wait for the CEO, once there was one |
  | `<board>/state/` | what each role has in hand |

  `atrio_tasks.py queue`, among the project's ATRIO programs, lists what is in work, what waits and what comes next.
- **Git and the docs:** `git log` and tags (what shipped, when), open branches and worktrees (what is in flight), the
  project's docs. Fetch first, so the heads are current.
- **Decisions:** quote the CEO's recorded choices by their ids where they bind the plan. An open question is a CEO
  step, not a guess.
- **Live state, read-only:** where "today" depends on the world, check it with read-only commands and say what you
  saw. Never change anything to find out.
- **What only the CEO can do:** accounts, money, credentials, approvals, releases, and what else the standard
  leaves to them. These become the "Only you can do" lane, the stops' "needs" column and the checklist.

## 3. Be honest about what is known

- **Work that has its ticket and the CTO's forecast are drawn apart.** `kind: "scoped"` is an epic or a task that has
  its ticket on the board; `estimate` (striped) is what the CTO expects after that, with no ticket yet, and its `sub`
  says so. Set the `legend` words to "Has its ticket" and "The CTO's own forecast, no ticket yet" so the page says what
  it means here.
- **Hours come from git, and are an estimate.** Read them with `scripts/git_hours.py` and put the run gap and the
  lead beside the number, in `note`. A ticket's size is no promise of time, so the hours of all work not yet done are
  the CTO's own figure, with a ticket or without. Take them from how long finished tasks of that size ran (the
  times stand beside a ticket, in `<number>.steps`), and say so in `note`.
- **Spend is drawn only where the project keeps a budget:** its profile or a decision of the CEO says so. Where none is
  kept, leave `spend` out, also when the example you copied has it, and ask nobody for an amount. Where one is kept,
  the amount and the ceiling of a `granted` row come from the CEO's recorded decision, and the spend so far from the
  records that measure it, in the project's own unit. Never convert it to another unit.
- **No invented dates.** Use `dates` only when the records have dates.
- **`asOf`** is the day you read the records. The page shows it.
- The one or two moments the CEO cares about most are `key: true` milestones. The `lead` names them with numbers.

## 4. Write the plan

Copy the closest example to a scratch folder as `plan.json`, replace everything, and follow `references/data.md`.
- **Write for the CEO.** The bottom line comes first, in plain words. No hashes, test counts or file paths: they
  belong in the project's docs.
- **Name things by what the reader sees.**
- **Every stop gets** "what you will see" and "what it needs from you" ("Nothing." is an answer).
- **Short sentences.** Avoid dashes as asides, "not X but Y", colon reveals and stock phrases.
- **The title** is a name, two to four words.

## 5. Look like the project

The template carries a neutral palette and the system's own fonts. To match the project, replace the `:root` block and
both dark blocks of the FILLED page with the project's values, keeping the token names (`--accent`, `--done`,
`--owner`, `--now`...). Keep all three blocks: light, dark under `prefers-color-scheme`, and `[data-theme="dark"]`.

## 6. Fill and check

```bash
<PY> <skill>/scripts/fill.py plan.json page.html
<PY> <skill>/scripts/check.py page.html          # must end with ROADMAP CHECK: OK; read every WARN
```

`check.py` refuses the template's own title and example text, so a half-filled page cannot go out. It refuses a page
that would load anything from another host, and it prints what every dated stage shows by the dates today
(`--today` to look at another day). It cannot run the page's JavaScript: open `page.html` in a browser and look at
it before you hand it over. After changing the TEMPLATE itself, fill all three examples and look at each in a browser.

## 7. Show it

- **As a local file (always works).** `page.html` is one file with no network request: it draws offline, with the
  system's fonts. The template loads no web font on purpose, because a page that calls another host when opened breaks
  offline and tells that host who reads it. To use a project font, install it on the reader's machine and put its name
  first in `--font` of the filled page; never link a font host. Keep the file where the project keeps its status
  output, outside tracked files unless the project wants the page in its history, and tell the CEO its path.
- **Where there is an artifact host,** publish the same `page.html` as a private page too, and give the link. Read the
  host's own guide first.
- **To update,** fill again from the changed plan and replace the file.

## 8. Hand it over

Give the path or the link, then the bottom line in three to six plain lines. Say which numbers are forecasts. Name the
steps only the CEO can take, and how to start them early. If you did not look at the rendered page, say so.

## Don't

- Don't publish a guess as a plan, or a date the records do not hold.
- Don't put secrets, tokens, personal data or credentials on the page. A page can be shared.
- Don't hand-edit the drawing code for one page's needs. Change the template, check all three examples in a browser,
  and keep this skill's docs in step.
- Don't link a font, a script or an image from another host.
