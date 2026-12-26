# Project profile: ATRIO

**What it is:** the ATRIO standard and the Claude Code harness that runs it. The product is text (the standard,
the skills) plus small Python tools (the context gauge, the guards and the merge tool). It is public under
Apache-2.0.

**Stack:** Markdown; Python 3.14, standard library only; pytest for tests; PowerShell for `install.ps1`. No other
dependencies. A new dependency needs the CEO's go.

**Tests:** `<PY> -m pytest skills tools -q -p no:cacheprovider` (`<PY>` from `~/.claude/atrio/LOCAL.md`). Tests run on
the machine. The public check runs on GitHub at each push to `main` or `issue/**` that changes more than
`board/`, unless its last commit says `[skip ci]`. Every tool change has tests, and one that touches hooks also has a
live test. Live
tests are the TL's alone: workers and reviewers never start `claude`. The TL starts it only in the capped form,
`claude -p` with `--max-budget-usd` set, the working folder inside a scratch fixture outside the project and its
parent, and each run announced to the CTO (`board/decisions/2026-12-11-guard-claude-starts.md`). A live test costs
real money: keep it under $1 unless the ticket allows more.
**What must not run on this machine:** a test that starts a program and leaves it running, or that ends programs it did
not start itself. It runs in a container or on the public check. **The one exception:** a private task may not go to
GitHub, so its whole suite runs here, only while no merge and no live test is on, and after one line to the other roles.

**Branches and merges:**
- `main` is the integration branch, and the main checkout stays on it, because `install.ps1` links `skills/` into
  `~/.claude/skills` and a branch checked out there would change every project on the machine.
- Work happens in worktrees: `git worktree add .worktrees/<slug> -b issue/<slug> main`.
- There is no `gh` CLI. The TL merges through `tools/merge.py` (`docs/merge-tool.md`), at the branch's exact head, on
  the conditions of STANDARD section 5. It is the only merge road, and nothing merges in the live main checkout. The
  tool refuses to run unless the config on `origin/main` lists its seven required patterns (they are in
  `.claude/atrio.json`, since `393f487`).

**The gauge:** this repository's seven gauge hooks in `.claude/settings.local.json` (`/compaction-roleopt` §2) run
`skills/compaction-roleopt/roleopt_gauge.py` from the main checkout, never through the skills link (backlog item 66,
`.claude/atrio_record_2026-12-14.md`), and the role skills run its `handed-off` and `booted` commands from the same
path. A run of `/compaction-roleopt` here keeps those seven commands pointing there and writes no second gauge hook.
Written through the link, they would run a release's gauge while the hand-over command runs `main`'s: two versions of
one program on the same state files.

**Paths.** The lists are in `.claude/atrio.json` (`paths` and `main_only`), their one home; `docs/path-classes.md`
says how a path gets its class. What each class means here:
- code: the tools, the gauge and the installer. A path in no list counts as code.
- docs: the notice, `docs/` (but for `docs/vision.md`) and `board/`.
- CEO-gated: the standard, each skill's `SKILL.md`, the README and `docs/vision.md` (the CEO's own text), the
  instruction files at any depth, `.github/` and the licence. Workers may
  edit them on a branch under a ticket; the merge needs the CEO's go recorded in `board/decisions/`, because once
  merged they govern every project on the machine.
- governing: any `.claude/` folder, the `.git` and `.worktrees` folders, and the files that configure a session or a
  checkout. Changed only in an
  `/atrio` window the CEO opens.
- main only: the board. The roles write it directly on `main`, never through a branch; the merge tool refuses a
  branch that touches it.

**Board:**
- `board/tasks/`: the tickets, a folder for each epic; `board/tasks/BACKLOG.md` is their order (`docs/tasks.md`).
- `board/BACKLOG.md`: the CTO's list of finds, one line each until it becomes a ticket. Its older items stand there too.
- `board/briefs/`: the briefs from before 2.10. One still in work ends as it began; no new one is written.
- `board/decisions/`: directives and the CEO's recorded answers, one dated file each.
- Each role's state file: `board/state/<seat>.md`, written only by its role. The seat files are
  `.claude/atrio/seats/<seat>.json`, written only by the gauge hook and ignored by git.

**Sub-projects:** ATRIO has two sub-projects, each in its own repository with its own TL under this repository's
CTO: the benchmark (`atrio-bench`, its TL `bench-tl`) and the VS Code extension (`atrio-vscode`, its TL
`atrio-vscode-tl`).
- Their tasks live on this board (until 2.10: briefs, `board/briefs/`). The CTO sends them messages, and they
  report to the CTO.
- They are not seats here. They may consult this repository's Architect directly; its TL they reach through the CTO.
- They are named only in this project's own records, never in `skills/**`, the templates, the installer or the docs
  written for adopters. The gate for that is backlog item 112: a test on what ATRIO ships.
- Source: `board/decisions/2026-12-18-sub-project-tls-under-the-cto.md`,
  `board/decisions/2026-12-22-sub-project-tls-consult-the-architect.md`.

**Hard rules:**
- Public repository: no personal data, machine paths, secrets or other projects' internals in tracked files or
  commits.
- Third-party ideas come with their notices.
- Commits are written for an outside reader.
- Never assert a harness behaviour without a test or a doc citation; record verified facts in `docs/harness-facts.md`.

**Expected load:** one machine, one CEO, a handful of projects, each with three role windows and up to about 4
sub-agents at once.

**Not read:** this profile was last checked on 2026-12-12, in the milestone M1 audit, against the tree's paths,
commands and board. The code of the tools and the gauge was not re-read for it. Added since, and not checked against
the tree: the gauge note, the README's class and the P0 to P3 meanings (2026-12-16, the CEO's `/atrio` window); the
"Token envelope" paragraph (2026-12-17); the "Sub-projects" paragraph (2026-12-18); the gauge note's seven hooks and
the "Token envelope" paragraph's last sentence (2026-12-19, the CEO's `/atrio` window); that sentence taken out
again, `.github/` added under "Paths" and the public check named under "Tests" (2026-12-22, the CEO's `/atrio` window).
With the words of 2.10 the "Token envelope" paragraph went, and "Board", "Tests" and the levels below were brought up
to date (the CEO's `/atrio` window).

## What P0 to P3 mean

The older items in `board/BACKLOG.md` carry these levels. A ticket has none: its place in `board/tasks/BACKLOG.md` is
its rank. The words are those of the backlog's header on 2026-12-16.

- P0: nothing else starts before it. In this project, an item is P0 when it is about authority, safety or integrity.
- P1: next. In this project, an item is P1 when it is about scrutiny, recovery or adoption.
- P2: when no P0 or P1 can move. In this project, an item is P2 when it is about measurement or economy.
- P3: kept, not planned. In this project, an item is P3 when it is polish.
