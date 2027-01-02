# ATRIO for Claude Code

Agents write the code. You keep the decisions. ATRIO gives Claude Code a persistent CTO, Architect and Team Lead, so
you lead an engineering org instead of babysitting sessions.

ATRIO is an operating standard and the tools that run it on Claude Code. This plugin brings its three skills: the
entry command, which sets up the three roles in your project from a short intake and one page that names every file; the
hand-over setup, which keeps each role working across compactions in the same window; and the roadmap page your CTO
shows you. It is experimental. The full project, its standard and its limits are at
[github.com/ori-atary/atrio](https://github.com/ori-atary/atrio) and [atriostandard.com](https://atriostandard.com).

## Before you install

- **Claude Code** 2.1.340 or later, with a model whose context window lies above an auto-compact setting of at least
  293,000 tokens for each role window. See [the facts page](https://github.com/ori-atary/atrio/blob/main/docs/facts.md).
- **Git,** and on Windows, Git for Windows: the hooks ATRIO writes run in its Git Bash.
- **Python 3.13 or later.** Many systems ship an older Python. The entry command stops with a plain message if it
  finds none new enough.
- **A Git repository** you want to run ATRIO in.

**Platforms.** Windows 11 is the only platform with full tests, real use and a signed role cycle. On Linux and macOS,
ATRIO's test suite runs in the public check, and so does a check that installs this plugin and runs its setup steps in
a scratch project, with no model; no role has run on either yet.

## The commands

| Command | What it does |
|---|---|
| `/atrio:atrio` | The CEO's own command: sets up the trio in a project that has no roles; in a project it set up, takes a newer release or opens a further Team Lead; in any project with roles, makes your change to the rules' own files. The model never starts it by itself. |
| `/atrio:compaction-roleopt` | Sets up, or checks, the hand-over cycle that lets each role survive a compaction. `/atrio:atrio` runs it for you. |
| `/atrio:roadmap-page` | Builds the one-page roadmap from the project's own records. |

The ATRIO documentation calls the entry command `/atrio`: that is its name when it is installed with `install.py`.
As a plugin skill it is `/atrio:atrio`.

## What ATRIO runs, writes and sends

Nothing here is hidden. ATRIO acts only when you run one of its commands. The writes in your project wait for your
yes at the setup.

**It runs** Python scripts from this plugin (`atrio_adopt.py`, `atrio_bring.py`, `atrio_startload.py`, the guard's check, the context
gauge `roleopt_gauge.py`, and the roadmap scripts) with the interpreter your profile names, and `git`. It uses
a sub-agent of your own Claude Code session to study your project, which counts against your own usage.

**It writes in your Claude Code folder** (`~/.claude`, or the folder `CLAUDE_CONFIG_DIR` names):
- `atrio/LOCAL.md`, your private installation profile, created from `LOCAL.example.md` the first time when none
  exists, and never edited after that;
- `atrio/gauge/roleopt_gauge.py`, a copy of the context gauge, so that the hooks below keep a path that does not move
  when the plugin is updated;
- `roleopt-state/`, the gauge's record of which window holds which role;
- `atrio/moves/`, only when a project with roles of its own is brought over: the files of that project that git does not
  hold, saved before the move, and the record of the move. It may hold secrets, and only you delete it.

**It writes in your project,** on your yes at the setup:
- the board (the project file, the CEO's page, the list of finds, the order of the tasks, one state file per role, the
  form of a review record and the folders for reviews and decisions), under `docs/` the architecture, trust, glossary
  and gauge pages and the folders for notes and consults, and a record of the setup window
  (`.claude/atrio_record_<date>.md`);
- the three role skills and their hand-over skills under `.claude/skills/`, and five agents under `.claude/agents/`;
- `.claude/atrio.json` (each role's write rules and the merge road), `.claude/roleopt.json` (the gauge's roles),
  `.claude/atrio/roles.json` (the values that fill the pages) and `.claude/atrio/PROFILE.md` (the project's profile);
- a copy of ATRIO's programs in `.claude/atrio/tools/`: the guard, its paths helper and its check, the merge tool and
  its search for private text, and those the roles call for tickets, questions to you, the log of decisions, review
  records, the meeting window and the token report; and a copy of the standard, `.claude/atrio/STANDARD.md`. A record
  beside the programs says where all of it came from. A plugin update changes none of these until you say so;
- **hooks in your project's settings:** a `PreToolUse` guard in `.claude/settings.json`, hooks in each role skill's
  front matter, and eight gauge entries (and the interpreter's path in the `env` block) in
  `.claude/settings.local.json`. These run on every matching tool call in that project, not only in role windows.
  The plugin itself ships no hooks;
- up to two ignore rules in `.gitignore`: one for the roles' seat files, and one for `.claude/settings.local.json`
  where git does not ignore it yet;
- in a folder that is not yet a Git repository, `git init` and an empty first commit.

**It sends:** the merge tool runs `git fetch` and `git push` against your project's own remote when a role lands
reviewed work, and `/atrio:atrio` pushes the commits of its own window, at the setup and at any later run, and any
earlier unpushed commits the page lists, to your project's own remote, where it has one, on your yes. Where your
session has a tool to publish pages, `/atrio:roadmap-page` also publishes the roadmap there
as a private page and gives you the link. No ATRIO script imports a network library or contacts any other address,
but for one: `atrio_fetch.py` asks GitHub for a newer ATRIO release. That is for an ATRIO that `install.py` installed; in
this plugin it stops before it asks, because the plugin's own update renews it.

**What the guards are not.** They stop drift and accidents. They are not a security boundary: roles share one OS user
and one Git credential.

## If you also installed ATRIO with install.py

Use one or the other. With both, you have `/atrio` and `/atrio:atrio` side by side, from two copies that may be
different releases. To keep the plugin, remove the installer's copy with `<python> install.py --uninstall` from your
ATRIO checkout. It removes the installer's links only; your profile and your projects stay.

## License

Apache License 2.0 (`LICENSE`). Third-party attribution is in `NOTICE`.
