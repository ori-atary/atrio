# Adopting ATRIO: install, status and layout

How to install ATRIO, what works today and what does not, and where things live in this repository.

**New to ATRIO?** Start with [`docs/manual.md`](manual.md), "Working with a trio": one page, read from start to end.
This page is the detail behind it. Why ATRIO exists is in [`docs/vision.md`](vision.md).

**What to know before you start.** ATRIO is experimental. Nobody outside its author's own work has adopted it, and
its real use is on Windows 11. `/atrio` has set up practice projects so far, and no real project yet. Its text on `main`,
written anew for v2.10, has been seen live in made-up projects only, since 2026-12-30.

**If a project of yours runs on `v2.8`,** read [the warning](#upgrade-go-back-remove) before you take the release after it.

**As of 2027-01-02,** for release `v2.8`. `main` is ahead of that release: where a line below speaks of `main`, no release
holds it yet. How each part was built and tried is in [`docs/status-record.md`](status-record.md).

## Install

**What you need:**
- **Claude Code** 2.1.340 or later, and a model whose context window lies above the auto-compact setting. That
  setting is at least 293,000 tokens; the reference is 400,000 on a model with a 1,000,000-token window
  ([`docs/facts.md`](facts.md#prerequisites), "Prerequisites").
- **Git.** On Windows, Git for Windows: the hooks run in its Git Bash. The merge tool on `main` needs git 2.29 or later.
- **Python 3.13 or later.** The tools use the standard library only and are tested on Python 3.14.
- **A Git repository** to run ATRIO in.

**Steps:**
1. **Clone this repository.** Any branch will do: the installer installs a numbered release, not the clone's own files.

   ```text
   git clone https://github.com/ori-atary/atrio.git
   cd atrio
   ```

2. **Run the installer** with the Python you want the tools to use: `<python> install.py`. On Windows,
   `.\install.ps1 -Python <python>` does the same. It installs the newest release and says which one: the newest, `v2.8`,
   is out since 2026-12-22. `--dry-run` shows the plan and changes nothing; `--release <tag>` installs another release.
   If it says "No release is tagged yet", your clone holds no tags: run `git pull --tags` and start it again.
3. **Fill in your installation profile,** `atrio/LOCAL.md` in your Claude Code config folder (`~/.claude`). The
   installer creates it from [`skills/atrio/LOCAL.example.md`](../skills/atrio/LOCAL.example.md) and never edits one that exists. It is private and stays
   out of every repository. Replace the `<...>` placeholders:
   - who you are and how you want to be told things;
   - your machine's rules, for example which Python to use;
   - the launch line of each role: its model, its effort and its auto-compact setting;
   - the block under "Values the tools read". Keep it valid JSON.
4. **In your project,** open Claude Code at its root and type `/atrio` yourself. This is `main`'s `/atrio`; release
   `v2.8`'s writes a charter and briefs instead. It first says, in plain sentences, whether ATRIO is there and as
   new as the one on this machine, or what is there in its place, and offers the one next step. An older one it brings up
   to date, a project with a team of its own it brings over, each on your yes. An old ATRIO from before 2.10, alone or
   beside roles of the project's own, it does not move yet, and says so; there it still makes a change that you name to
   the rules' own files. All that it can answer stands in
   [`docs/adopting-existing-roles.md`](adopting-existing-roles.md). A project with no team it sets up, but where it finds
   a team under other names or a gauge there, it stops. In a project that it sets up, it:
   - asks whether your branch takes a push, and says first where the guard cannot be armed because the project has a
     `PreToolUse` hook of its own;
   - may write one machine setting, on your yes, and ask you to open a new window and type `/atrio` again;
   - studies the project, then asks only what the repository cannot say, each question with a recommended answer, four
     of them for the trust page. One question it always asks: what the organisation around the project forbids, demands
     or wants reused, what it offers, and where that is written. In a public project only the place goes into the files,
     in words that give nothing away;
   - measures what a session loads before its first word, and proposes a cut where that is large;
   - shows you one page with every file it will write or change ([below](#what-a-project-gets)), and waits for your yes;
   - lets programs copy the tools and the standard into the project, write the role pages and the board, hooks the
     gauge in and arms the guard after a check, commits, and pushes if the page said so;
   - ends with a report: installed and verified, installed but unverified, unavailable, policy only.

   **Look for the guard in that report.** In a trial on 2026-12-22, with the older text, one setup ended with the guard
   not armed. If yours says so, ask for it in the same window.
5. **Launch the three role windows** with the commands the report gives you, all three in the same permission mode:

   ```text
   claude --model <model id> --effort <effort> --autocompact <autocompact>
   ```

   Then type the role's command: `/<project>-cto`, `/<project>-architect` or `/<project>-tl`. That gives the window its
   seat. Where the guard is armed, the role then tests it with one write that must be refused.
6. **Talk to your CTO.** Start with something small and well understood. [`docs/vision.md`](vision.md#getting-started), "Getting started", has an
   example of a first request.

### What a project gets

On `main`: every file of the project that the setup writes or changes, with `<name>` for what the role commands begin
with and `<board>` for the board's folder:

```text
.claude/atrio/tools/{atrio_guard,atrio_paths,merge,premerge,atrio_check}.py
.claude/atrio/tools/{atrio_asks,atrio_log,atrio_tasks,record_review,atrio_spend,atrio_meeting}.py
.claude/atrio/tools/upstream.json
.claude/atrio/STANDARD.md
.claude/atrio/roles.json
.claude/atrio/PROFILE.md
.claude/atrio.json
.claude/roleopt.json
.claude/skills/<name>-{cto,architect,tl}/SKILL.md
.claude/skills/<name>-{cto,architect,tl}-oldtonew/SKILL.md
.claude/agents/<name>-{worker,reviewer,cto-helper,architect-helper,tl-helper}.md
<board>/{PROJECT,BOARD,BACKLOG}.md
<board>/tasks/BACKLOG.md
<board>/state/{cto,architect,tl}.md
<board>/templates/review.md
<board>/{reviews,decisions}/.gitkeep
docs/{architecture,trust,glossary,gauge}.md
docs/{notes,consults}/.gitkeep
.gitignore
.claude/settings.local.json
.claude/settings.json
.claude/atrio_record_<date>.md
```

`settings.local.json` holds this machine's own settings and is not committed. `settings.json` comes with arming only.
A file that is there already is kept, never replaced; `.gitignore` and the two settings files of Claude Code get lines
added. A `BOARD.md` at the project's root stays the CEO's page, and no second one is written.

### In the VS Code panel

The three role windows can run in the VS Code extension's panel; this repository's do. A panel window has no launch
line, so its settings come another way:
1. **Once per machine:** set the auto-compact value in the user settings (typing `/autocompact <tokens>` in a window saves
   it for that window's model), and in the VS Code settings the permission mode the panel starts in.
2. **In each new window:** type `/model <the seat's model>`, set the seat's effort, and type the role's command. The
   model you choose also becomes the default for the next new window, so type it every time.

What has been seen in the panel, and what has not, is in [`docs/harness-facts.md`](harness-facts.md) (the panel rows).

### One rule for the windows

Launch the three role windows in the same permission mode. A window in another mode holds the others' messages for
your approval ([`docs/harness-facts.md`](harness-facts.md)).

### What the installer does

It checks first (Python, `git`, `claude`, and on Windows Git Bash), prints its plan, then acts. A failed check changes
nothing. Then it:
- puts the release's `skills/` folder into `atrio-releases/<tag>/` in the config folder, where it is never changed again;
- links each skill there into `skills/` of the config folder: `atrio`, `compaction-roleopt` and `roadmap-page`;
- creates the profile, if you have none.

It changes nothing else: no settings, no hooks, no skill that is not ours. Running it again is safe.

**If something is in the way** at `skills/<name>` of the config folder:

| Found | Install | `--uninstall` |
|---|---|---|
| nothing | links it | nothing to do |
| a link to the release being installed | no change | removes it |
| a link this installer made into another release of ours, or into the clone | remakes the link; nothing else changes | removes it |
| your own link that reaches one of our skills | leaves it and says so; if it leads elsewhere than the new link would, refuses as below | leaves it, says so |
| our link to a skill that what is being installed does not have | removes the link | removes it |
| a real folder, or a link elsewhere | refuses, changes nothing, exits non-zero | leaves it, says so |

A real folder, or a link not known to be ours, under the name of a skill that what is being installed does not have, is no
obstacle: the install goes on, leaves it and names it.

A link counts as made by the installer only if its stored target is the one the installer writes for that name. A second
name for a skill, a link through a link of yours or a relative target is yours: it is never remade or removed, unless you
ask with `--replace`. A link you made with exactly the installer's name and target cannot be told apart. The same holds
for a link the installer made while the clone or the config folder was reached under another path: it is left and named.

`--replace` moves what is in the way to `atrio/backup-<date-time>/` in the config folder, then links.

### Upgrade, go back, remove

**A project on `v2.8` stays on `v2.8` for now.** Nothing moves it to the next release, 2.10, yet. Its role pages read the
standard that is installed on the machine, and the one of 2.10 does not fit them or its board. So while a project of
yours is on `v2.8`, do not install 2.10 on that machine.
- **If it has happened:** `<python> install.py --release v2.8` in the clone. Then close that project's role windows and
  open them again.
- **Going back changes the machine for every project.** One that is on 2.10 by then would run with the older gauge, which
  does not fit its state files. So of two such projects one has to wait.

- **Upgrade the machine:** `git pull --tags` in the clone, then the installer again. The new release goes beside the old
  one and the links move. A `git pull` alone changes nothing on the machine.
- **Or without the clone,** once the machine has a release newer than `v2.8`. `/atrio` then looks by itself and asks
  you before it fetches one; in a project on 2.8 it does not ask. By hand it goes with the program
  [`atrio_fetch.py`](../skills/atrio/atrio_fetch.py), which comes with that release:

  ```text
  <python> -I "$HOME/.claude/skills/atrio/atrio_fetch.py" look
  <python> -I "$HOME/.claude/skills/atrio/atrio_fetch.py" get <tag> <commit>
  ```

  1. `look` names the newest release, shows what is new in it since yours and says what a yes does to your other
     projects. It fetches only the list of releases and the text of that note, and changes nothing on the machine.
  2. You read it and choose. To stay, do nothing.
  3. To take it, run the second line as `look` printed it. It fetches exactly the release whose note you read, runs that
     release's own installer and says how to go back. If the release was changed in between, it stops.
  4. Close your windows, open a new one and type `/atrio` there.

  It works with git and never asks for a sign-in. Without a network it says so, and your release stays. If it was broken
  off while it installed, both commands say that the machine stands between two releases, and print two lines: one
  finishes the change, the other goes back. If a single command of ATRIO is missing, they print the line that brings it
  back. All these lines need the network. Is a folder `<tag>.partial` left in `atrio-releases`, the installer names it and
  stops: remove that folder first. If `/atrio` itself is missing, use the line that was printed, or do the steps of
  [Install](#install) once more. Where ATRIO runs from a checkout or as a plugin it changes nothing, and says what renews
  it there. It trusts what a first install trusts: whoever can push a release to this repository on GitHub.
  No release carries it yet. Its tests use a made-up repository. On Windows it was also tried with GitHub and a scratch
  config folder, where the program had been put into `v2.7.2` by hand: it fetched `v2.8` over it and went back, each time
  by the line it had printed.
- **Go back:** `<python> install.py --release <older tag>` in the clone, or the line that `get` printed at its end. A
  release up to `v2.8` has no `atrio_fetch.py`. Forward again from there goes by the line that `get` printed then, which
  starts the program in the newer release's own folder, or by the clone.
- **Upgrade a project:** a separate choice. Run `/atrio` in it (`main`'s text does it for a project that it set up
  itself, and not for one on `v2.8`: above); a project never moves because the machine did
  ([`docs/releases.md`](releases.md#how-an-upgrade-goes), "How an upgrade goes").
- **Remove:** `<python> install.py --uninstall`. It removes our links only, and lists what stays: the release folders, the
  profile and its backups, the gauge's state folder, and in each project the hook entries in
  `.claude/settings.local.json`, [`.claude/roleopt.json`](../.claude/roleopt.json), the role skills and the board. Until a project's hook entries
  are removed, its prompts show a failed-hook notice. The installer keeps no list of projects, so it cannot remove
  them for you.
- **Another config folder:** set `CLAUDE_CONFIG_DIR`, or pass `--config-dir`. Two limits: the skills still read the
  profile from `~/.claude/atrio/LOCAL.md`, and whether Claude Code loads skills from that folder is not yet shown
  ([`docs/harness-facts.md`](harness-facts.md)).
- **For work on ATRIO itself:** `--from-checkout` links the clone's own skills instead of a release. A pull or a branch
  switch there then changes every project on the machine at once.

### Supported today

- **Windows 11 with Git for Windows:** used every day, in this repository.
- **Linux in WSL 2:** trials only. The installer ran there, one session ran a whole hand-over cycle, and `/atrio` set up a
  practice project in a container. No role window has been open there.
- **Linux and macOS:** the test suite passes on both, and nothing has run live.

The table, part by part, is in [`docs/facts.md`](facts.md#platforms), "Platforms".

### If your branch takes pull requests only

ATRIO's merge tool pushes, so it needs a branch that takes a push. Where yours takes pull requests only, the roles work
on a branch of their own beside it, and a person brings that one over with a pull request, merged as a merge commit.
The steps, and the limit where several people change the protected branch, are in
[`docs/merge-tool.md`](merge-tool.md#a-branch-that-takes-pull-requests-only), "A branch that takes pull requests only".
On `main`, tried on made-up projects; `/atrio` asks about it before it writes anything. No release delivers it.

### As a Claude Code plugin

**Built, not released.** [`tools/build_plugin.py`](../tools/build_plugin.py) builds a plugin from `skills/` and [`plugins/claude-code/`](../plugins/claude-code); no release
carries it yet ([`docs/releases.md`](releases.md#how-a-release-is-cut), "How a release is cut", step 6). What will differ from the installer:
- **The commands** are `/atrio:atrio`, `/atrio:compaction-roleopt` and `/atrio:roadmap-page`. Whether the short `/atrio`
  works too has not been seen.
- **No installer runs.** `/atrio` itself creates the profile when there is none.
- **One stable copy, the gauge's.** A plugin's folder moves at every update, so the gauge is copied to
  `atrio/gauge/roleopt_gauge.py` in the config folder when `/compaction-roleopt` runs. After a plugin update the hooks
  run the old gauge until that skill runs again. The standard needs no such copy: each project has its own, below.
- **The plugin ships no hooks.** The guard's and the gauge's are written into the project, as with the installer.
- **Use one or the other.** With both, two sets of commands stand side by side and may be different releases.

The public check installs it, sets up a scratch project with it and updates it, on three systems, with no model
([`tools/plugin_check.py`](../tools/plugin_check.py)). No session with a model has run from it.

### If you installed it under its old name

Only for a machine that had ATRIO before its rename on 2026-12-12. The whole road is in [`docs/migrating-to-atrio.md`](migrating-to-atrio.md).

**Two generations of names.** The installer knows the old names (`skills/trio`, profile folder `ceo-trio/`) and
the new ones (`skills/atrio`, profile folder `atrio/`), and makes the machine match the checkout it is run from.
Run in a checkout of the other generation, it works in this order:
1. it renames the other generation's profile folder to this one's name, in one rename. If both folders exist it
   changes nothing and says so;
2. it removes the other generation's skill link, when that is a link to this checkout's own folder. The rename
   comes first, so a rename that fails leaves the old install whole, and running the installer again finishes;
3. it makes its links.

So "pull, run it" migrates, and "put the checkout back, run it" undoes. `--old-checkout <path>` names a checkout
folder that has since been renamed: links that point into it count as ours and are remade.

**One case stops the whole run,** `--replace` or not: something that is not ours sits at the other generation's
skill path, and the other generation's profile folder is still there. Moving that folder would break the other
install, so nothing is changed. If the thing is another checkout's link, the way past is `--uninstall` from that
checkout, or `--old-checkout` if that checkout was only renamed, or removing the link by hand. If it is a real folder, move it away by hand.
See [`docs/migrating-to-atrio.md`](migrating-to-atrio.md).

## Status

One line for each part. Nothing here is called built before it is merged and its tests pass. How each was built and
tried, with dates and evidence, is in [`docs/status-record.md`](status-record.md).

Two words this page uses:
- **armed:** the guard's hooks are in place, and they refuse what a role may not do;
- **signed:** one live run of the whole hand-over cycle passed every check ([`docs/releases.md`](releases.md#how-a-release-is-cut), "How a release is cut").

| Part | Where it stands today |
|---|---|
| The standard, v2.10 ([`skills/atrio/STANDARD.md`](../skills/atrio/STANDARD.md)) | In force in this repository and not released. `main`'s `/atrio` copies it into a new project. The newest release holds v2.8, in force since 2026-12-22. |
| `/atrio`: set up a project's trio | On `main` written anew for v2.10: it sets up a project with no roles, and makes the CEO's change to the rules' own files in one that has them. Seen live in made-up projects, on Windows: on 2026-12-30 one setup with an earlier state of this text, from the first question to the new team's first merge; since then its first answer and its questions. Not seen live: a newer release brought into a project, a further Team Lead, a change to the rules' own files. Release `v2.8`'s text worked in trials, and no real project has been set up yet. |
| Role pages from templates (`atrio_adopt.py roles`) | On `main`: writes the six role pages, the five agents, the two settings files and the project's profile from `.claude/atrio/roles.json`, after `copy`. Built and tested with no model; no release delivers it. |
| The board `/atrio` writes, and the cap check | Built. On `main` the board step writes the pages of 2.10 from the values of `roles`. No release delivers that yet. |
| `/compaction-roleopt` and the context gauge | In daily use in this repository's three role windows, which run `main`'s version. The version of `v2.8` is signed on Linux only; on Windows 11 two runs did not pass every check. `main`'s newer version has passed one such run, on Linux with the words of 2.10 switched on ([the record](../board/reviews/signing-words-2.10-linux-20261226-run2.md)); no release stands on it yet. |
| Seat files, written by the gauge | In daily use here. A second, named Team Lead seat has run one cycle alone, in a scratch project; since 2027-01-01 two named seats work here beside the plain one. |
| The path-class module ([`tools/atrio_paths.py`](../tools/atrio_paths.py)) | In use here: it tells the guards and the merge tool what kind of file a path is. |
| The role guard and the sub-agent guard ([`tools/atrio_guard.py`](../tools/atrio_guard.py)) | Armed in this repository since 2026-12-12. They stop drift and accidents; they are not a security boundary. |
| The guards and the merge tool in another project | Built; `/atrio` copies and arms them in scratch and practice projects. A project that has a PreToolUse hook of its own cannot be armed yet, and `/atrio` says so before it writes. |
| `/roadmap-page`: a CTO's roadmap page for its CEO | Built and tested. It makes one page that opens with no network. |
| The installer ([`install.py`](../install.py), [`install.ps1`](../install.ps1)) | Works on Windows 11. On Linux and macOS its tests pass. |
| Fetching the newest release ([`skills/atrio/atrio_fetch.py`](../skills/atrio/atrio_fetch.py)) | On `main` since 2027-01-02, and no release carries it yet. Tried on Windows with GitHub and a scratch config folder: it fetched `v2.8` over an older release and went back. The question in `/atrio` that uses it has not been seen live. |
| Releases ([`docs/releases.md`](releases.md), [`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md)) | Six are out, from `v2.6` on 2026-12-15 to `v2.8` on 2026-12-22. |
| The merge tool ([`tools/merge.py`](../tools/merge.py)) | The only road into `main` for code here since 2026-12-12. |
| Task tickets ([`tools/atrio_tasks.py`](../tools/atrio_tasks.py)) | On `main`, in use here since 2026-12-25 ([`docs/tasks.md`](tasks.md)). `main`'s `/atrio` copies it into a project; no release delivers it. |
| The status page ([`tools/atrio_status.py`](../tools/atrio_status.py)) | Built and tested, for this repository only ([`docs/status.md`](status.md)). The CEO opens it with `/atrio-status`. |
| The meeting window ([`tools/atrio_meeting.py`](../tools/atrio_meeting.py)) | On `main`; proven live on Windows, in runs without a person ([`docs/meeting.md`](meeting.md)). `main`'s `/atrio` copies it into a project; no release delivers it. |
| The CEO's asks and the log of decisions ([`tools/atrio_asks.py`](../tools/atrio_asks.py), [`tools/atrio_log.py`](../tools/atrio_log.py)) | On `main` since 2026-12-25; `main`'s `/atrio` copies both into a project. |
| Measurement and the spend gate | A token report exists, made for this repository ([`tools/atrio_spend.py`](../tools/atrio_spend.py)). `main`'s `/atrio` copies it too, because the program that records a review needs it. Nothing caps spend. |
| The signing run's harness ([`tools/signing/`](../tools/signing)) | In use here: it runs and judges the live test that signs a release. No release delivers it. |
| The plugins ([`plugins/`](../plugins)) | Built, not released. The one for Codex is packaging only: no ATRIO skill has run under Codex. |
| The public check ([`.github/workflows/check.yml`](../.github/workflows/check.yml)) | Runs the test suite, in parts side by side, at each push to `main` or an `issue/` branch that changes anything outside [`board/`](../board), and on each pull request. Since 2027-01-02 it runs on Ubuntu, Windows and macOS for what goes onto `main`, for a pull request and where a push asks for it, and on Ubuntu alone for any other push. It is evidence, not a gate, except for a merge run with `--on-github`, which waits for it. |
| A guide for a project with an older trio ([`docs/adopting-existing-roles.md`](adopting-existing-roles.md)) | Written: how `main`'s `/atrio` brings such a project over, and back (`atrio_bring.py`). Tried in made-up projects. Seen live there, on 2027-01-01: `/atrio`'s first answer in such a project, and the CTO's first start in one that had been moved. A move from start to end has not been seen live, and no release delivers it. |
| The record of the CEO's final word ([`tools/final_word.py`](../tools/final_word.py)) | On `main`, for this repository only. Since 2026-12-31 the program for the tasks asks for it here ([`docs/tasks.md`](tasks.md)). |
| The plain session beside a risky task ([`tools/atrio_plain.py`](../tools/atrio_plain.py)) | On `main`, for this repository only. It gives a session without ATRIO its own copy of the code, and says afterwards whether that session really was plain. |

### Tests

Run `<python> -m pytest skills tools`. At `cbc69bd`, the commit tagged `v2.8`, 6250 tests passed and 5 were skipped, on
Windows 11 on 2026-12-22. One after the other, the tests of `main` took over an hour there on 2027-01-01; in twelve parts side
by side, as the merge tool runs them, 14 to 32 minutes in trials. A merge waits for this run on the reference machine, with the
public check beside it, or, run with `--on-github`, for the public check of the merge commit. `main` has grown since: it
held 9,333 tests on 2026-12-26, at `24c08254`. The Architect records the count here with each release.

### Enforcement, said plainly

The standard says in plain words what is held, and how well (section 7). The guard's own page numbers these rules I1 to I9, and a
refusal names its number ([`docs/atrio-guard.md`](atrio-guard.md#the-hard-rules), "The hard rules"). In this repository
the guards are armed since 2026-12-12. "Armed" means the hooks are in place and the script answers; how
far each invariant has been seen to hold differs:
- **Seen live in this repository's own windows:** a role's Write to a governing path refused, in each of the three
  role windows at boot.
- **Seen live in a clone or a fixture, headless:** a worker's Write and shell redirect into [`.claude/`](../.claude) refused, and
  its `git merge` and its push to `main`; a reviewer's write inside the repository and its commit refused; a role's write to code and to another role's state
  file refused; a replaced holder's write and Agent spawn refused ([`docs/atrio-guard.md`](atrio-guard.md#live-test-record), "Live test record" and
  "At the cut-over"). Those fixture runs were on the names of before the rename. On 2026-12-12, on the ATRIO
  names: a role's NotebookEdit off its allowlist refused, and a replaced holder's write and message refused
  seconds after a second session typed the same role command (the same page, "At the live sitting").
- **Seen live in a practice project, headless, in a Linux container:** each role's test write refused
  (2026-12-22; [`docs/status-record.md`](status-record.md#added-since), "Added since").
- **Resting on unit tests only:** the role guard for `MultiEdit`, which the installed Claude Code does not offer
  as a tool; every rule that reads a shell command's text beyond those above.
- **Seen to fail, in a fixture:** after a compaction followed by a resume of the session, a role session's write
  to a governing path was allowed: its role guard was no longer active (backlog item 33;
  [`docs/atrio-guard.md`](atrio-guard.md#named-limits), "Named limits"). A later run laid the loss to the resume, not to
  the compaction. Closed in this repository since 2026-12-13: the settings file's `session` entry holds a resumed
  window. It stands for a project whose settings do not run that entry, and there the cover is policy: after a resume
  the window's first act is its role command and the boot's test write.
- **Not judged by any guard:** a main window in which no role hook is active. That is where governing changes are
  made, and the guards cannot tell the CEO's `/atrio` window from another such window
  ([`docs/atrio-guard.md`](atrio-guard.md#named-limits), "Named limits").

**The Team Lead writes code here,** in a worktree only, since 2026-12-25: this repository's config names its role in
`worktree_code` ([`docs/atrio-guard.md`](atrio-guard.md)). On `main` the role step sets the same key for a new project.

Shell commands get a drift guard that reads the command's text, never more. That code comes in only after its reading and
its tests (I5) rests on the merge tool, the only merge road here since 2026-12-12 ([`docs/merge-tool.md`](merge-tool.md)
counts its merges); the guard's page calls that a drift guard. In another project all of this is in place only once `/atrio`
has copied and armed it there, and no real project has been through that yet. And armed guards stop drift and accidents; they are not a security boundary
(STANDARD section 7).

**The harness behaviours all of this rests on** are in [`docs/harness-facts.md`](harness-facts.md), each with its source, and with a list
of the questions still open.

## Layout

```
README.md                    the short README, written by the CEO
skills/                      what a release delivers: install.py links every skill folder into ~/.claude/skills
  atrio/
    STANDARD.md              the standard: the organisation, its authority and its process
    RELEASE.md               the release's version, and a plain-words note per release for an adopter
    LOCAL.example.md         the public example of the installation profile
    SKILL.md                 /atrio: sets a project up to the standard; takes a newer release; opens a further TL;
                             makes the CEO's change to the rules' own files
    atrio_adopt.py           what /atrio runs in a project: copies the programs and the standard into it, records
                             them, writes the role pages, the settings files, the profile and the board from the
                             templates, and arms
    atrio_bring.py           brings a project with roles of its own to 2.10 through a checked working copy, and back
    templates/               the pages a project's roles read, which the board step fills: the project file, the
                             CEO's page, the finds, the order of the tasks (order.md), a state file, the standing
                             rules, the trust page, the glossary, the gauge's page and the review record's form;
                             the profile, which the step `roles` fills; and the intake and the decision record's
                             form, which the /atrio window reads and the board step never copies
      roles/                 this repository's role pages and agents with gaps, which the step `roles` fills
    atrio_fetch.py           names the newest release and what is new in it, and installs exactly that one on a yes
    test_atrio_fetch.py      its tests, with a made-up repository and no network
    atrio_startload.py       measures what a session loads before its first word; /atrio runs it
    standard_version.py      says which words the standard holds; for the tests, and for /atrio's first lines
    test_atrio_templates.py  ties each template to the standard's wording; tests the board step
    tools/                   the delivered copy of those programs, held byte-equal to tools/ by a test
  roadmap-page/              /roadmap-page: a CTO's one-page roadmap for its CEO, built from a plan file
    SKILL.md, assets/, references/, scripts/   the page template, the plan's format, fill and check scripts
  compaction-roleopt/
    SKILL.md                 /compaction-roleopt: installs the in-place hand-over cycle
    roleopt_gauge.py         the context gauge and the seat claim: one hook script for every project
    test_roleopt_*.py        its tests
plugins/                     the tracked sources of the plugins: a manifest, a README, the licence, no skills
  claude-code/, codex/       one folder per harness; tools/build_plugin.py adds the skills at build time
tools/                       the repository's own tools
  atrio_paths.py             path classes, for the guards and the merge tool; the one way the tools run git
  atrio_guard.py             the role guard and the sub-agent guard, called from hooks
  merge.py                   the merge tool: accepts a branch into main on the standard's conditions
  premerge.py                the search for private text, which the merge tool runs before the required check
  merge_github.py            what GitHub's public check says about one commit, for the merge tool's --on-github
  atrio_check.py             the setup check: what a project holds of the guards, the gate before arming, the caps
  atrio_asks.py              the CEO's asks as files: the reminder, his answers, the page's bullets
  atrio_log.py               the log of all decisions: find, write, check
  test_atrio_*.py            their tests
  test_merge.py              the merge tool's tests
  test_premerge.py           the tests of the search for private text
  test_merge_github.py       the tests of --on-github, with a stand-in for GitHub
  test_git_env.py            holds every git call of the tools, the skills and their tests to that one way
  atrio_spend.py             the spend report: tokens per seat and sub-agent, and the context measures, from transcripts
  test_atrio_spend.py        its tests, on made-up transcripts
  record_review.py           puts a reader's verdict on record, from the reader's own last answer
  test_record_review.py      its tests
  atrio_tasks.py             task tickets: makes and checks them, shows the queue and hands out the next task
  test_atrio_tasks.py        its tests
  atrio_status.py            the CEO's status page, from the tickets, git and the open decisions
  test_atrio_status.py       its tests
  final_word.py              records the CEO's final word from what the CEO typed
  test_final_word.py         its tests
  atrio_plain.py             the plain session that builds a risky task beside the team: its copy, and whether it was plain
  test_atrio_plain.py        its tests
  atrio_meeting.py           writes and checks the meeting window's folder, where nothing of the project can be changed
  test_atrio_meeting.py      its tests
  build_plugin.py            builds the plugins from plugins/ and skills/, or checks their sources
  test_build_plugin.py       its tests
  plugin_check.py            installs the built plugins in scratch folders and runs their setup steps (public check)
  check_parts.py             cuts the suite into parts, for the public check and for a merge on this computer, and holds
                             the tests that ran against all there are
  test_check_parts.py        its tests, and those that hold the workflow's jobs to it
  test_docs_release_true.py  holds facts.md and this page to the newest release's number
  signing/                   the signing run's harness: the fixture builder and capped runner, the workload and
                             its answer key, the marks checker, a made-up run for the suite, their tests
  rename/                    the one-time rename to ATRIO: the name map, the script, the name check, their tests
  rehearsal.py               rehearses the cut-over's mechanical steps in a fixture, and undoes them
  test_rehearsal.py          its tests
  test_install.py            the installer's tests
  fixtures/, git_template/   for the tests only: a guard's config, and what each made-up repository starts from
install.py                   the installer: installs a release, links its skills, creates the profile, --uninstall
install.ps1                  Windows wrapper: takes the interpreter, calls install.py
docs/                        the architecture docs, kept by the Architect
  README.md                  where a visitor starts
  INDEX.md                   the map of every page, record and consult
  architecture.md            the architecture's standing rules, each with where it was decided
  facts.md                   the public facts, with the platform table: other sites quote it
  manual.md                  "Working with a trio": the one page for a project's CEO
  adopting.md                this page
  status-record.md           how each part was built and tried: the history behind this page's status
  adopting-existing-roles.md for a project that already runs its own roles: what /atrio tells it, and what would stop a move
  what-atrio-needs-to-know.md  each thing ATRIO must know about a project, and where it stands there
  harness-facts.md           the Claude Code behaviours the standard rests on, with sources
  seat-files.md              the seat file: format, claim, lock, limits
  gauge-failures.md          the gauge: where its capacity comes from, and how a failure shows
  path-classes.md            how a path gets its class, and the named limits
  atrio-guard.md             the guards: each rule, its strength, the limits, the live-test record
  gauge.md                   how a role outlives its window: what each role does and when
  trust.md                   what makes code testable, mergeable and trustworthy here
  glossary.md                the words of the flow
  status.md                  the CEO's status page
  notes/                     what the next builder must know and cannot see in the code, one page for each area
  tasks.md                   task tickets: the form, the queue, how a task is taken and ended
  task-data.md               what the task program hands out for other views: the form, and where the times come from
  meeting.md                 the meeting window: how to open it, what it holds and what it cannot hold
  merge-tool.md              the merge tool: its conditions, every refusal, the record formats
  atrio-check.md             the setup check: what each line shows, and what no line claims
  releases.md                releases: how one is numbered, cut, installed and upgraded to
  standard-vs-readme.md      where the standard and the long README (vision.md) disagree, for the CEO to decide
  architect-findings.md      the Architect's findings, for the CTO to rank
  migrating-to-atrio.md      the rename to ATRIO: what changed, how to move over and how to go back
  vision.md                  the long README, moved here when the short one replaced it: why ATRIO exists, the principles, the full walkthrough
  atrio-cutover-runbook.md   the runbook this repository's cut-over followed, kept as a record
  consults/                  the Architect's recorded advice, one file per consult
  proposals/                 plans for a coming release, written outside the role windows
board/                       the working record of this repository's own trio
  PROJECT.md                 the project file: what the project is, what is decided, what is open
  BOARD.md                   the CEO's page
  tasks/                     the task tickets, a folder for each epic, and their order (BACKLOG.md there)
  BACKLOG.md                 the CTO's list of finds, one line each until it becomes a ticket
  briefs/                    the briefs from before 2.10; no new one is written
  decisions/                 the CEO's recorded decisions
  reviews/                   the reviewers' verdicts, one per branch head
  state/                     each role's state file, rewritten at every hand-over
.claude/                     this repository's own trio
  skills/                    the three role skills and their hand-over skills
  agents/                    the worker, reviewer and helper definitions
  atrio.json                 path classes and write allowlists, for the guards and the merge tool
  settings.json              the hook that runs the sub-agent guard on every tool call
  roleopt.json               the roles the gauge watches
  atrio/PROFILE.md           the project profile: stack, commands, merge road, hard rules
CLAUDE.md                    what every session in this repository reads first
.github/workflows/check.yml  the public check: the suite and the plugins on three systems
pytest.ini                   two test markers: tests that read this checkout, and tests that need Claude Code (docs/merge-tool.md)
NOTICE, LICENSE              Apache-2.0, and the notice for the ideas adapted from Ponytail
```

A project that adopts the standard gets its own [`.claude/`](../.claude) and board from `/atrio`, shaped like the ones above
([What a project gets](#what-a-project-gets)).
It does not copy `skills/`: those stay here and reach it through the link.
