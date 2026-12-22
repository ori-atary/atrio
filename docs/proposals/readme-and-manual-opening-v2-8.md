# Proposal: a lighter README, and an honest opening for the manual

**Kind:** exact text for the CEO's go. Nothing here is applied: `README.md` and `docs/manual.md` change only on that go.
**Asked by:** the CTO, brief `atrio-20261222-17`, part B, on the CEO's question of 2026-12-22 whether the public pages fit a public reader.
**Written:** 2026-12-22 by the Architect, against `README.md` as it stands at `v2.8`.

## What changes, in short

1. **Trying it comes early.** Quick start stands right after what ATRIO is, before any diagram.
2. **Plain words.** "Signed" becomes "passed a live test of the whole hand-over". "Gauge" is said as what it does.
3. **The front matter is in line:** the check badge stands with the other badges, in the middle.
4. **No line sends a visitor away.** "v3.0, the public one" becomes "v3.0 follows the benchmarks".
5. **Two things are named that were missing:** the VS Code panel, and a second Team Lead.
6. **One limit is added:** `/atrio` has set up practice projects so far, and no real project yet.

## Where each part of today's README goes

| Today | In the new text |
|---|---|
| The problem; the five principles; built with ATRIO; learn more; contributing; licence | kept, word for word but for the order and one more link under "Learn more" |
| What ATRIO does: the table of roles | kept; the organisation picture moves down to "How it works" |
| Why ATRIO: the three kinds, and "day to day" | kept, below "How it works"; "babysit pull requests" and the rest are unchanged |
| Persistence: the three lines, their numbers, the two pictures | kept, under "How it works", with the gauge explained in one sentence |
| Beyond Claude Code (roadmap) | kept |
| Quick start | moved up; the paragraph on `/compaction-roleopt` is shorter, since "How it works" says the rest |
| Known limitations | each one kept; the platform one is broken into short sentences; one added |

## The new README, exact text

````markdown
<p align="center">
  <img width="200" alt="ATRIO logo" src="docs/assets/atrio-logo.png" />
</p>

<h1 align="center">ATRIO</h1>

<p align="center">
  <strong>Agents write the code. You keep the decisions.</strong><br>
  ATRIO gives Claude Code a persistent CTO, Architect and Team Lead,<br>
  so you lead an engineering org instead of babysitting sessions.
</p>

<p align="center">
  <a href="https://github.com/ori-atary/atrio/actions/workflows/check.yml"><img src="https://github.com/ori-atary/atrio/actions/workflows/check.yml/badge.svg" alt="Check"></a>
  <a href="https://github.com/ori-atary/atrio/blob/main/skills/atrio/STANDARD.md"><img src="https://img.shields.io/badge/Standard-v2.8-blue" alt="Standard"></a>
  <a href="https://github.com/ori-atary/atrio/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-Apache%202.0-green" alt="License"></a>
  <img src="https://img.shields.io/badge/Reference-Claude%20Code-orange" alt="Claude Code">
  <img src="https://img.shields.io/badge/Status-Experimental-yellow" alt="Experimental">
</p>

<p align="center">
  <a href="https://atriostandard.com">Website</a> ·
  <a href="https://github.com/ori-atary/atrio/tree/main/docs">Docs</a> ·
  <a href="https://github.com/ori-atary/atrio/blob/main/skills/atrio/STANDARD.md">The Standard</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#known-limitations">Limitations</a>
</p>

<p align="center">
  <strong>New here? Start with <a href="https://github.com/ori-atary/atrio/blob/main/docs/manual.md">Working with a trio</a></strong>,
  the one-page manual, from install to upgrade.<br>
  The current version is v2.8 (<a href="https://github.com/ori-atary/atrio/blob/main/skills/atrio/RELEASE.md">what it brings</a>).
  v3.0 follows the benchmarks.
</p>

---

## The problem

> *I feel that, in many cases, we as humans are gradually losing our grip on the steering wheel of our own software
> projects. We delegate not only implementation, but also reasoning, problem-solving and technical decisions,
> sometimes without even noticing it.*

Coding agents are fast. But hand them enough of the work, session after session, and you slowly lose the thread: why a
module looks the way it does, who decided what, what changed while you were away. Each new session starts from zero,
and you become the one who carries the context, briefs every agent and checks every result.

ATRIO is built to keep you at the wheel: you make the decisions that matter and understand them, and the agents do the
rest.

## What ATRIO does

ATRIO sets up a small, persistent engineering organisation inside your existing repository, with you as its CEO:

| Role | What it does |
|---|---|
| **You (CEO)** | Vision, direction and the decisions that matter. |
| **CTO** | Your one point of contact: roadmap, priorities, briefs and product acceptance. Writes no code. |
| **Architect** | Keeps the architecture true: module map, conventions, architectural decisions and docs. |
| **Team Lead** | Runs the work: plans lanes, spawns workers, gets every code change reviewed, merges. |
| **Workers and reviewers** | Started per task. Workers each get their own git worktree. Author, reviewer and merger of a code change are always different. |
| **Helpers** | Each leadership role's own assistant for lookups and checks. It writes nothing and talks only to its role. |

The three leadership roles are **persistent**. They keep their responsibilities and what they've learned about your
project across tasks and context compactions, through hand-over files and hooks. Each is a Claude Code window that stays
open, in a terminal or in the VS Code panel.

## Quick start

**You need:** Claude Code 2.1.340 or later, Git, Python 3.13 or later, and on Windows, Git Bash. See
[the facts page](https://github.com/ori-atary/atrio/blob/main/docs/facts.md#prerequisites) for the model and
context-window requirements.

**1. Install it,** once per machine:

```text
git clone https://github.com/ori-atary/atrio.git
cd atrio
<python> install.py
```

The installer creates your private installation profile (`~/.claude/atrio/LOCAL.md`) from an example. It still has
placeholders, such as your model choices and launch commands, that you fill in by hand before you launch your first
role.

**2. Set up your project.** In the repository you want to work on, start Claude Code and type `/atrio`:

```text
cd <your-project>
claude
/atrio
```

`/atrio` studies your project, then asks you only what the repository cannot answer: a short intake, each question
with a recommended answer. Your answers become a one-page charter that every role is built from. It then sets up
the three roles fitted to the project, checks the result, and gives you the three commands to launch your CTO,
Architect and Team Lead.

**3. Talk to your CTO.** Launch the three windows, and from then on you talk to your CTO.

The full walkthrough is one page, [Working with a trio](https://github.com/ori-atary/atrio/blob/main/docs/manual.md).
The installation detail and the status of each part are in
[Adopting ATRIO](https://github.com/ori-atary/atrio/blob/main/docs/adopting.md).

## How it works

### The organisation

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/organisation-dark.svg">
  <img alt="ATRIO organisation chart: the human CEO works with the CTO; the CTO works with the Team Lead and consults the Architect; the Architect and the Team Lead consult each other; the Team Lead directs on-demand workers and an independent reviewer." src="docs/diagrams/organisation-light.svg">
</picture>

When two pieces of work share no code, you can ask for a second Team Lead
([how](https://github.com/ori-atary/atrio/blob/main/docs/manual.md#5-the-three-windows)). This is new in v2.8: one has
been tried on its own, two at once have not.

### From your request to a merged change

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/work-flow-dark.svg">
  <img alt="ATRIO work flow: the CEO's request goes to the CTO, who may consult the Architect when needed and writes a brief; the Team Lead challenges it, workers build, a reviewer checks, the Team Lead merges, and the CTO accepts the result." src="docs/diagrams/work-flow-light.svg">
</picture>

### How a role keeps its knowledge

Every long agent session eventually fills its context window. Usually that means a new session, and starting over.

ATRIO turns Claude Code's own auto-compaction into a controlled hand-over. A small program, the context gauge, runs in
Claude Code's hooks, reads how full each role window is, and tells the role when it reaches a line:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/context-lifecycle-dark.svg">
  <img alt="The context lifecycle: a role is active while context accumulates; at the short-step line it starts no long step; at the hand-over line it stops, writes its state file and hands over; at the compaction point Claude Code compacts the window; the same role boots again in the same window, reads its state, reconciles it with project reality and resumes." src="docs/diagrams/context-lifecycle-light.svg">
</picture>

- **At the short-step line** the role starts no new long step.
- **At the hand-over line** it reaches a safe point, tells the other roles, and rewrites its state file: decisions,
  work in flight, open messages, lessons. Then it works on in short steps.
- **At the compaction point** Claude Code compacts the window, and a hook tells the same role to boot again in the
  same window. It reloads its state, checks it against git, and pull requests and CI where it has them, and
  carries on.

No window is closed and you rebuild nothing. The context resets; the role's knowledge persists. This has held in
tested cases; uninterrupted operation is not guaranteed (see [limitations](#known-limitations)).

`/atrio` sets this up for you by running `/compaction-roleopt`. To check or repair it later, run `/compaction-roleopt`
yourself in the project.

<details>
<summary><strong>The lines in tokens</strong></summary>

The lines are token amounts, set down from the window's auto-compact setting. With the reference setting of
400,000 they lie at 280,000, 330,000 and about 366,000. A smaller setting moves them earlier.
Under a setting of 293,000 a role's start and two steps of work no longer fit before the hand-over line: the gauge
says so once, keeps the lines as far as the setting allows, and work goes on
([the manual, part 8](https://github.com/ori-atary/atrio/blob/main/docs/manual.md#8-hand-over-and-compaction-seen-from-outside)).

The same plan as one column, read from the bottom up. The role's own lines and Claude Code's are in two colours:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/context-plan-dark.svg">
  <img alt="The context plan as one column, read from the bottom up: the boot load, then the working room with the short-step line inside it, then the hand-over line; the effective range runs from zero to the hand-over line. Above it are the hand-over room, the reserve, the compaction point, the harness gap and the auto-compact setting. With the reference setting of 400,000 the short-step line lies at 280,000, the hand-over line at 330,000 and the compaction point at about 366,000." src="docs/diagrams/context-plan-light.svg">
</picture>

</details>

**Beyond Claude Code (roadmap).** The method needs a few capabilities from the program the agents run in: persistent
sessions that compact, hooks around a compaction, and sub-agents. Support for Codex, OpenCode and other open agent
platforms is planned, not built.

## Why ATRIO, and not another agent setup

New agent frameworks, prompt packs and "AI team" templates appear every week. Most fall into one of three kinds, and
ATRIO is none of them:

| What you'll find | What it gives you | What ATRIO does instead |
|---|---|---|
| **Prompt and rules packs** | A better single session, with no standing roles between sessions | A standing organisation whose roles keep their knowledge across sessions and compactions |
| **Agent frameworks** | Building blocks to write your own agent app | Nothing to build: it organises your engineering on the repo you already have |
| **"AI software company" generators** | A whole project from a one-line requirement, with you watching from outside | You stay the CEO: direction and consequential decisions are yours, and the CTO brings them to you |

What that means day to day:

- **One conversation, not ten.** You talk to your CTO in plain words. It briefs the Team Lead, who runs workers and
  reviewers. You don't open a session for each task, copy context or babysit pull requests.
- **Separation of duties.** The author, the reviewer and the merger of a code change are always different. Every code change gets
  a two-stage independent review: is it needed and in the right place, then is it built well.
- **Rules held by mechanisms, not only prompts.** Role guards on tool calls and a merge tool with acceptance
  conditions, where `/atrio` can arm them. (They stop drift and accidents; they are not a security boundary. See [limitations](#known-limitations).)
- **Process that scales with risk.** Small changes take a fast path; security, data and public interfaces get the
  high-assurance one.
- **A written standard.** One [canonical document](https://github.com/ori-atary/atrio/blob/main/skills/atrio/STANDARD.md)
  defines who decides what, so the behaviour can be read, audited and argued with.

## The five principles

1. **Autonomous in execution, never in intent.** The organisation acts on its own within delegated authority.
   Direction and governing rules stay with you.
2. **The organisation is persistent; the process is proportional.** A small request gets a short brief.
   Consequential work gets planning, consultation and verification.
3. **A rule in a skill is a policy; only a mechanism is a guarantee.** Important restrictions are enforced where the
   environment allows, and named honestly where it doesn't.
4. **Reality wins.** When memory disagrees with the code, git history or CI, the evidence decides.
5. **Human involvement should become more meaningful, not merely smaller.** You should understand enough to challenge
   what you approve.

Each is explained in [the principles](https://github.com/ori-atary/atrio/blob/main/docs/vision.md#the-five-principles).

## ATRIO is built with ATRIO

This repository is developed by its own ATRIO organisation. The
[`board/`](https://github.com/ori-atary/atrio/tree/main/board/) folder is its real working record: the ranked backlog,
briefs, decisions and every review verdict.

## Known limitations

ATRIO is experimental. Before adopting it:

- **Setting up a project:** `/atrio` has set up practice projects so far, and no real project yet.
- **Platforms:** Windows 11 is the only platform with real use. On Linux and macOS the test suite passes in the public
  check, but no interactive role window has run on either.
- **The hand-over on Windows 11:** a release that changes the hand-over is put through one live test of the whole cycle.
  v2.7 passed it on Windows 11. v2.7.2 changed the hand-over and passed on Linux only, with one role session and no
  window, in Ubuntu under WSL ([the record](https://github.com/ori-atary/atrio/blob/main/board/reviews/signing-v2.7.2-linux-20261222.md)).
  Both of its runs on Windows 11 failed. In one, the test's own task filled the context twice where the check expects
  once. In the other, a turn ended with the role's state file one decision behind, a known limit that the next release to
  go through this test is planned to fix. v2.8 has the same hand-over as v2.7.2.
- **Guards are not a sandbox.** They prevent drift and mistakes, not a determined agent. Roles share one OS user and
  Git credential.
- **Persistence** survives compaction in tested cases, but uninterrupted operation is not guaranteed.
- **Spending:** budgets are policy, not a hard ceiling.
- **Evidence:** no outside adopters and no benchmark yet. I make no claim that it is faster or cheaper than other
  approaches.

Details: [Known limitations](https://github.com/ori-atary/atrio/blob/main/docs/vision.md#known-limitations) ·
[Limitations in the facts](https://github.com/ori-atary/atrio/blob/main/docs/facts.md#limitations) ·
[Harness facts](https://github.com/ori-atary/atrio/blob/main/docs/harness-facts.md)

## Learn more

- [Working with a trio](https://github.com/ori-atary/atrio/blob/main/docs/manual.md): the manual, one page.
- [The docs](https://github.com/ori-atary/atrio/tree/main/docs): which page to read for what.
- [The ATRIO standard](https://github.com/ori-atary/atrio/blob/main/skills/atrio/STANDARD.md): the full operating
  model.
- [Why I built this, and the principles in full](https://github.com/ori-atary/atrio/blob/main/docs/vision.md).
- [Documentation](https://atriostandard.com/docs) on the website.

## Contributing

Criticism is welcome. I would rather find a fundamental flaw in the model than keep building on it. If you try ATRIO,
tell me what worked, what failed and what you'd do differently in an [issue](https://github.com/ori-atary/atrio/issues).

## License

[Apache License 2.0](https://github.com/ori-atary/atrio/blob/main/LICENSE). See
[NOTICE](https://github.com/ori-atary/atrio/blob/main/NOTICE) for third-party attribution.

Created by [Ori Atary](https://github.com/ori-atary).
````

**One link to decide.** "Docs" at the top leads to the docs in this repository, not to the website, because the website's
docs still name v2.7. Once the website is corrected (part D of the brief), either is right.

## The manual's opening, exact text

In `docs/manual.md`, after the first paragraph and before "## 1. What you get", add:

> **How far this has been tried.** ATRIO is experimental. Nobody outside its author's own work has adopted it, its real
> use is on Windows 11, and `/atrio` has set up practice projects so far, no real project yet. This page describes each
> step as it is built, and `docs/facts.md` says on which system each part has been seen to work.

**With the same go:** the file names in the manual become links, as in the other pages since 2026-12-22. No word
changes. Today every "More:" line there names a page that a reader cannot click.
