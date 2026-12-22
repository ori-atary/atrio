# Adopting ATRIO: install, status and layout

The README says what ATRIO is and how to start it; `docs/vision.md`, the long README it replaced, says why ATRIO exists and has the full walkthrough ("Getting started"). This page holds the detail an adopter
needs around that: how to install it, what is built today and what is not, and where things live. It is kept by the
Architect and changes with every merge.

**New to ATRIO?** Start with `docs/manual.md`, "Working with a trio": one page, read from start to end.

**As of 2026-12-22.** The whole page was read again that day.

## Install

**What you need:**
- Claude Code. The reference runs were on versions 2.1.340 to 2.1.346.
- Git, and on Windows Git Bash: the hooks are registered to run in `bash`.
- Python 3.13 or later, for the context gauge, the tools and the installer. They use the standard library only
  and are tested on Python 3.14.
- Windows 11 is the only platform with real use. On Linux and macOS the test suite passes in the public check. One
  headless hand-over cycle ran live and is signed on Linux, in WSL 2; no interactive role window has run on either
  (below, and `docs/facts.md`, "Platforms").

**Steps:**
1. **Clone this repository.** The clone can sit on any branch: the installer installs a numbered release, not the
   clone's own files (`docs/releases.md`).
2. **Run the installer** from the clone, with the Python you want the tools to use:
   `<python> install.py` (on Windows also `.\install.ps1 -Python <python>`, which calls it). It installs the newest
   release tag, or the one `--release <tag>` names, and says which. It checks first, prints its plan, then acts; a
   failed check changes nothing. Add `--dry-run` to see the plan only.
   **The first release, `v2.6`, is tagged since 2026-12-15; the newest, `v2.8`, since 2026-12-22.** In a clone that holds no release tag
   (one made before it, and not fetched since) the same command says "No release is tagged yet, so this installs from this
   checkout" and links the clone's own skills: run `git pull --tags` there first.
3. **Edit the installation profile,** `atrio/LOCAL.md` in your Claude Code config folder (`~/.claude`, or the
   folder `CLAUDE_CONFIG_DIR` names). The installer creates it from `skills/atrio/LOCAL.example.md` when you have
   none, with your interpreter filled in, and never edits one that exists. It is private and stays out of every
   repository. The skills read it from `~/.claude/atrio/LOCAL.md` (their text names that path, not yet the
   config-folder variable), so with another config folder they still read the home one. Replace the `<...>`
   placeholders. It holds:
   - who the owner is and how they want to be told things;
   - the machine's rules, for example which Python interpreter to use;
   - one `json` block under the heading "Values the tools read": the interpreter, and for each seat its model id,
     context window and `--autocompact` value (the example leaves those two as placeholders until a live run has
     confirmed them; Claude Code must be 2.1.340 or later). The auto-compact setting must be at least 293,000 tokens,
     and the model's window above it (`docs/facts.md`, "Prerequisites"). The example profile's text still says 1,000,000, the size of the
     reference runs. From v2.7 the `--autocompact` value is the auto-compact setting of the standard's context
     plan (STANDARD §8; in the gauge since `6d5dff9`): the effective range plus the hand-over room, the reserve
     and the harness gap, at least 293,000 tokens, with 400,000 as the starting point on a model with a
     1,000,000-token window. The launch line is `claude --model <id> --autocompact <tokens>`, then the role's command.
     From v2.8 the example profile's launch lines also name the seat's effort (`--effort`);
   - measured prices, and the harness behaviours verified on that machine.
4. **In the project you want to run,** open Claude Code at its root and type `/atrio` yourself. If the project
   already runs its own roles, read `docs/adopting-existing-roles.md` first. In a project with none, the skill:
   - from v2.8, first writes the variable that names the interpreter for the guard's hooks, where it is missing, on your
     yes, and then asks you to open a new window and type `/atrio` again;
   - studies the project (its stack, conventions, tests, CI, docs, release road and hard rules) and writes the
     project's profile;
   - from v2.7, confirms with you which case it is (an empty folder, an early project or a mature one, with or without a team) and
     asks only what the repository cannot say, within a set number of questions. Each question shows a
     recommended answer, and "yes" accepts it. It then writes the charter, the project's one page of intent
     (STANDARD §13 rule 8), after you confirm it on one page with everything else it will write. For each file
     of yours that it will change, the page shows each line as it is and as it will be. After its writes it
     compares what changed with the page and reports any other changed line or file as a fault;
   - from v2.7, measures the project's start load: what a session loads before its first word (your instruction
     files and their imports, rules with no `paths`, the memory index, the output of start hooks), as an estimate
     in tokens. Above 10,000 it proposes moving rule bodies to a doc read on demand, behind a short index. It
     proposes only from files that git tracks, never from `CLAUDE.local.md`, and nothing moves without your word,
     item by item (`docs/consults/atrio-20261217-10.md`);
   - drafts the three role skills with their hand-over skills, the worker and reviewer definitions, and from v2.7
     each role's helper, a read-only sub-agent on the economical tier;
   - writes the board from templates, with a first backlog of 3 to 5 items, and asks you what the levels P0 to P3
     mean in your project;
   - has a fresh reviewer read the result against the standard;
   - on your go, copies the guards and the merge tool into the project and arms them only after their check
     passes;
   - from v2.8, commits what it wrote and, where your project has a remote, pushes those commits, if the page you said yes
     to named the push;
   - ends with a report in four parts (installed and verified, installed but unverified, unavailable, policy
     only), the three launch commands and, from v2.7, the first request for your CTO, and asks you to close the
     window.
5. **Launch the three role windows** with those commands: the launch line of your profile, then the role's
   command (`/<project>-cto`, `/<project>-architect`, `/<project>-tl`), all three in the same permission mode
   ("One rule for the windows", below). A role's first prompt claims its seat, and its boot tests the guard with
   one write that must be refused.
6. **Talk to your CTO.** Start with something small and well understood. `docs/vision.md`, "Getting started",
   walks the same road in the CEO's words, with an example of a first request.

**Role windows in the VS Code panel.** The three role windows can run in the VS Code extension's panel instead of
terminals; this repository's have since 2026-12-12. A panel window has no launch line, so the two things the
launch line carries are set another way:
1. **Once per machine,** in the user settings: the compaction point, `autoCompactWindow`, as a general value or per
   model (typing `/autocompact <tokens>` in a window saves it for that window's model); and, in the VS Code
   settings, the permission mode the panel starts in, so that all three windows run in the same mode
   ("One rule for the windows").
2. **In each new window:** `/model <the seat's model>`. The choice also becomes the default for the next new
   window, so it is typed in every window, not assumed.
3. **Then the role command,** as in a terminal.

Seen in the panel, each once or more (`docs/harness-facts.md`, the panel rows): a role skill's guard hook
refusing a write, the local settings' hooks and the seat claim, compaction at the point that was set and the boot
in place after it, and messages and idle notices between panel windows. Not yet seen: whether the committed
settings hook guards a sub-agent spawned from a panel window (backlog item 12).

**What the installer does, exactly.** It extracts the release's `skills/` folder into `atrio-releases/<tag>/` in
the config folder, a folder of plain files that is never changed afterwards, and links every folder there that
holds a `SKILL.md` into `skills/` of the config folder: a directory junction on Windows (no privilege needed), a
symbolic link elsewhere. Today that is `atrio`, `compaction-roleopt` and `roadmap-page`; a new skill ships with the
next release with no change to the installer. It creates the profile if none exists. It changes nothing else: no settings, no
hooks, no skill that is not ours. It prints what it changed and ends with `Installed: release <tag> (commit ...)`.
With `--from-checkout` it makes no release folder and links the clone's own skills; its last line then says "This
is not a release."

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
checkout, or `--old-checkout` if that checkout was only renamed. If it is a real folder, move it away by hand.
See `docs/migrating-to-atrio.md`.

**Checks, before any change:** Python 3.13 or later (the tests run on 3.14 only), `git`, `claude` (a version older
than 2.1.340, the lowest verified, is a warning), and on Windows Git for Windows' own `bash`.

**What is in the way.** At `skills/<name>` of the config folder:

| Found | Install | `--uninstall` |
|---|---|---|
| nothing | links it | nothing to do |
| a link to the release being installed | no change | removes it |
| a link into another release of ours, or into the clone | remakes the link; nothing else changes | removes it |
| a real folder, or a link elsewhere | refuses, changes nothing, exits non-zero | leaves it, says so |

`--replace` moves what is in the way to `atrio/backup-<date-time>/` in the config folder, then links. It is also
the way to upgrade a copied install made by the old script. Running the installer again is safe.

**What the link means.** The skills on the machine are one release's files, extracted once. A `git pull` in the
clone changes nothing on the machine, and neither does the branch the clone is on.
- **Upgrade the machine:** `git pull --tags` in the clone, then the installer again. The new release is extracted
  beside the old one and the links move; `<python> install.py --release <older tag>` goes back.
- **Upgrade a project:** a separate choice. Run `/atrio` in it; a project never moves because the machine did
  (`docs/releases.md`, "How an upgrade goes").
- **With `--from-checkout`** the old meaning holds: the skills are the clone's own files, a pull or a branch
  switch there changes every project on the machine at once, and work on a branch happens in a git worktree. This
  repository's own machine ran that way until 2026-12-16, when its link moved to release `v2.6`
  (`docs/releases.md`, "This machine").
- **Remove:** `<python> install.py --uninstall`. It removes only links that point into the clone or into a release
  folder of ours (never a folder's contents) and lists what stays: the release folders, the profile and backups,
  the gauge's state folder, and in each project
  the hook entries in `.claude/settings.local.json`, `.claude/roleopt.json`, the role skills and the board. Until a
  project's hook entries are removed, its prompts show a failed-hook notice. The installer keeps no list of
  projects, so it cannot remove them for you.
- **Another config folder:** set `CLAUDE_CONFIG_DIR`, or pass `--config-dir`. Whether Claude Code then loads skills
  from that folder is not yet shown (`docs/harness-facts.md`).

**Supported today.**
- **Windows 11 with Git for Windows:** built and tested.
- **Linux in WSL:** the installer and its tests ran there once, on 2026-12-11 (below). That was the installer
  before releases. On 2026-12-22 one headless role session ran a whole hand-over cycle there, with the gauge's hooks, in a
  scratch project (`docs/facts.md`, "Platforms"). What is *not* shown: that Claude Code loads a skill through a symbolic
  link on Linux, an interactive role window, messages between roles, and the guards in a session. Treat Linux as
  "installs, tests pass, and one cycle has run", not "supported end to end".
- **Linux and macOS in the public check:** the suite, the installer's tests among it, passes on a clean Ubuntu runner
  since 2026-12-20 and on a clean macOS runner since 2026-12-21. An outside review also installed a release on Linux
  once, in December 2026. No role has run on macOS, nor on Linux outside WSL.

**What ran in WSL.** A fresh Ubuntu 26.04.1 LTS distribution (WSL 2), created for the purpose; Python 3.14.4 and git
2.53.0 from the distribution's packages (`python3-pytest` for the tests); the `claude` CLI from Anthropic's native
installer, version 2.1.345, never signed in. As an ordinary user, in a clone of the branch, with a temporary config
folder and a clean `PATH` (WSL otherwise appends the Windows `PATH`, where a Windows `git` could be found):

```
python3 install.py --config-dir <tmp>              # prerequisites ok; two symlinks and a profile created; exit 0
python3 install.py --config-dir <tmp>              # "Nothing changed: everything was already in place."
python3 install.py --uninstall --config-dir <tmp>  # both links removed; profile and folders stay
python3 -m pytest skills tools -q -p no:cacheprovider
51 passed in 21.20s
```

The head of that first run was not recorded. The commit that recorded it (`1e3ed8c`) changed only this page, and the
commit before it (`e27e1aa`) is the installer's first. Lane I's reviewer re-ran the tests at `e3cbe05f` in the same
distribution: 55 passed.

Each link pointed at its skill folder in the checkout (`ls -l`), and the profile held `/usr/bin/python3`. Nothing
in the installer needed a change for Linux.

**As a Claude Code plugin: built, not released.** Since 2026-12-21 (`882976c`) `tools/build_plugin.py` builds a plugin
from `skills/` and the sources in `plugins/claude-code/`. No release carries it yet; `docs/releases.md` ("How a
release is cut", step 6) says how one will. What differs from the installer:
- **The commands** are `/atrio:atrio`, `/atrio:compaction-roleopt` and `/atrio:roadmap-page`. Whether the short
  `/atrio` works too has not been seen (`docs/harness-facts.md`).
- **No installer runs.** `/atrio` itself creates the profile when there is none, through `atrio_adopt.py profile`,
  and never edits one that exists.
- **Two stable copies.** A plugin's folder moves at every update, so nothing written in a project may name it. The
  standard is copied to `atrio/STANDARD.md` in the config folder at every run of `/atrio`, and the gauge to
  `atrio/gauge/roleopt_gauge.py` when `/compaction-roleopt` runs. After a plugin update the hooks go on running the
  old gauge until that skill runs again.
- **The plugin ships no hooks.** The guard's and the gauge's are written into the project, as with the installer.
- **Use one or the other.** With both, the two sets of commands stand side by side and may be different releases.

What was seen: the public check installs the plugin in a scratch config folder on three systems, takes the setup's
mechanical steps in a scratch project, arms the guard, updates the plugin, removes the old version's folder and finds
the hooks still working (`tools/plugin_check.py`). What was not: any session with a model in it.

**One rule for the windows.** Launch the three role windows in the same permission mode. A window in another mode
holds messages from the others for its user's approval (`docs/harness-facts.md`).

## Status

Nothing here is called built before it is merged and its tests pass.

| Part | State |
|---|---|
| The standard, v2.8 (`skills/atrio/STANDARD.md`) | Published. v2.2 added the board contract, §13, on 2026-12-11. v2.3, in force since 2026-12-12, is the rename to ATRIO; no rule changed. Two versions followed on 2026-12-14. The first lets the CTO consult the Architect before a brief is written (§4 step 1). v2.5 (`3ceb297`) says who has the last word on the architecture, by scope (§2, §3: the Architect on its standing rules, the TL inside its brief, the CTO on spend and order), and adds the work cycle (§14). **v2.6, in force from 2026-12-15 to 2026-12-19** (brief `atrio-20261214-11`; `docs/consults/atrio-20261214-10.md` and `atrio-20261214-12.md`): the CTO builds every brief, in a short form or a full one in two halves (§4 step 1); a section on the handoffs between seats, each a request and an answer with fixed parts (§15); and three habits as rules: the CTO records the CEO's words before any role acts on them (§13 rule 3), a state file is kept current between hand-overs (§8), and the TL names the docs each merge made untrue (§4 step 5). **v2.7 was in force from its release tag of 2026-12-19 (`f8d0edd`) until v2.8's; its text was on `main` from 2026-12-18** (brief `atrio-20261216-2`, merged at `3f2df79`): a helper for each role (§1, and I9 in §2), the charter (§13 rule 8), the compaction lines by a rule with the TL's drain (§8), a sub-agent's work counted from what it hands over (§5), and a standing envelope for grants (§10). Since 2026-12-18 (`63beb2d`, on the CEO's go, `board/decisions/2026-12-18-go-v2-7-cycle-text.md`) its §8 gives the context plan in tokens under the names the CEO picked, the cycle's states and its six gates, and a starting range for a new project; the gauge places its lines by that plan since `6d5dff9`. **v2.8 is in force since its release tag of 2026-12-22 (`cbc69bd`)** (briefs `atrio-20261222-6` and `atrio-20261222-12`; the CEO's goes, `board/decisions/2026-12-22-go-v2-8-wording.md` and `2026-12-22-go-v2-8-several-team-leads-wording.md`): the Team Lead decides inside its brief and its grant without asking, and reports at milestones (§3, §7); each lane has a contract, which the worker checks before it writes and the reviewer checks after stage 1 (§4, §5); the Architect's reference model is Opus at high effort, and every sub-agent definition names its effort (§1, §12); a further Team Lead is a named seat (§1, §7, §13, §14). §8 is as in v2.7. |
| The board `/atrio` writes, and the cap check (STANDARD §13, §14) | **Built on 2026-12-15 (brief `atrio-20261214-8`, merged at `a289abd` and `205d6db`); shown at the level of the tool, in scratch projects; no live run of `/atrio` with it yet, and no real project.** `skills/atrio/atrio_adopt.py board` writes a project's board from the templates in `skills/atrio/templates/`: the backlog with the four levels and an item's fields, the CEO's page `BOARD.md`, one state file per role born with §8's eleven headings, the folders for briefs, reviews and decisions, and `docs/architecture.md` with five headings for the architecture's standing rules. A file already there is kept, never replaced. Since brief `atrio-20261214-11` (2026-12-15) the same step writes the four forms of the handoffs into the board's `templates/` folder (`brief.md`, `lanes.md`, `consult.md`, `review.md`), keeps a front page that sits at the project's root and writes no second one, and adds the seat files' ignore rule to `.gitignore` where it is missing; the setup check's `--record` mode checks a record against its form (`docs/atrio-check.md`, "The record mode"). A test ties each template to the standard's wording. The project's profile gains a section on what P0 to P3 mean there, which the CEO confirms. For a project with its own queue and roadmap, `/atrio` puts a mapping table on the audit's page and keeps the project's ids. The setup check's `--caps` mode warns when a state file, the CEO's page or the charter is over its size (`docs/atrio-check.md`, "The caps mode"); a role skill that `/atrio` drafts runs it at boot, and this repository's own role skills do not yet. **What was seen:** the reviewer's own drills of the board step in scratch projects (`board/reviews/issue-atrio-20261214-8-board-4b181d31.md`, "Evidence"): a new project got the full board and the rules page, and a second run wrote nothing; a project with its records in another folder and its own front page, queue, roadmap, architecture page and a decision kept every one of those files unchanged, and only the missing ones were written. **What was not:** a live run of `/atrio` itself, the part a model drives: the question about the levels, the mapping table on the audit's page, the cap check called from a role's boot. No drill will stand in for it: the first live run is the CEO's own next `/atrio` window, and this row follows that window's record. **This repository's own board** predates the templates: it has a `BOARD.md` since, and no charter. Since the guards are armed, only the CTO's window can write the backlog here (`write_allowlist` in `.claude/atrio.json`). **Since lane T of brief `atrio-20261216-2`, merged at `26002e1` (2026-12-17):** the templates hold the charter and the intake (`charter.md`, `intake.md`), which `board` lists and never copies. The `/atrio` window writes `<board>/CHARTER.md` from them after the CEO confirms its one page; those steps merged with lane K (`75c393c`, 2026-12-18). The setup check knows the charter's form (`--record`) and its cap (`--caps`). The state template lists each running sub-agent's id, branch and phase. |
| `/atrio`: set up or audit a project's trio | Published. Since 2026-12-12 (`e9bb4ee`) it is the CEO's own command: it is set so that the model does not start it (tested live on 2026-12-12: the model's attempt to start it and a sub-agent's were both refused, `docs/harness-facts.md`), its sub-agents read and draft while the window writes, it never changes a hook a project already has, it writes the guard's own hooks only after a check passes (since 2026-12-14; the row "The guards and the merge tool in another project"), it writes the project's board from templates (since 2026-12-15; the row above), and it ends with a report in four parts: installed and verified, installed but unverified, unavailable, policy only. Its audit ran once, in this repository, on 2026-12-12 (`.claude/atrio_audit_2026-12-12.md`); it has not been run in an adopting project yet. Since `90c4042` (2026-12-12) the skill also tells the window to write its own record before it closes, `.claude/atrio_record_<date>.md`: what the CEO asked for, each file it changed and each change outside the repository, the report's four parts, what it left undone, and what each role does next, with a one-line pointer to the CTO. No window has run under the merged rule yet; the M1 audit's window wrote such a record at the CEO's word before the rule was in force, and the CTO's and the Architect's new windows reconciled from it at their boots that evening. **In v2.7, released on 2026-12-19 (on `main` since 2026-12-18, `75c393c`):** it confirms the project's case, asks within a question budget with a recommended answer on each, writes the charter and a first backlog after one confirming page, drafts a helper for each role, and ends with the first request for the CTO. It also measures the project's start load and proposes above 10,000 estimated tokens, only from files git tracks (`0c57a1b`), and the page that asks for the go shows each line it will change in an existing file. No project has been set up by that text yet; one drill ran it in a scratch project before these last changes (the lane file of brief `atrio-20261216-2`, drill 4). **In v2.8:** it writes the interpreter variable before any study or audit, commits what the setup wrote and, where a remote exists and the page named it, pushes it on the CEO's yes, and has a section of its own that opens a second Team Lead (`skills/atrio/SKILL.md`, section 7). No project has been set up by that text in a CEO's window yet. |
| `/compaction-roleopt` and the context gauge | Built and tested. The hand-over cycle ran end to end on 2026-12-10. Since 2026-12-11 the gauge reads each seat's capacity from the installation profile, says once in the window when it fails, and has a `status` command. See `docs/gauge-failures.md`. The cycle is signed for v2.7 by a live run on Claude Code 2.1.346 (the signing harness's row below). In v2.7, released on 2026-12-19 (on `main` since 2026-12-17, `7fe93ef`, and 2026-12-18, `75c393c`): the lines are token amounts set down from the auto-compact setting, under the names the CEO picked, with no percent (`6d5dff9`; `docs/gauge-failures.md`, "The lines, by the rule"). Also in v2.7, released on 2026-12-19: the cycle as six recorded states with an event log (`357814f`), and six gates that can hold a role to its own hand-over cycle (`2bf5064`): at a turn's end, a compaction, a hand-over, a spawn, a large read and a boot. **The gates are built and tested in the suite, and switched on in this repository's own role windows since 2026-12-19 (`c08b12a`), in no other project:** each needs a key in the project's gauge config, and four need new hook entries. Since `4544098` (2026-12-19) gate 1 also counts a commit of the seat's made in a shell, in a project whose settings hold an eighth hook entry; this repository's hold it since 2026-12-19, after the tag, written in an `/atrio` window of the CEO's (`docs/gauge-failures.md`, "The gates"). Gates 1, 2, 4 and 5 were each seen to act in two print-mode runs in a scratch fixture on 2026-12-18; the boot gate in further print-mode runs that night. The two faults their last review left open in the boot gate were mended on 2026-12-19 (`cca0ce9`), and a boot with that gate on was then seen in print mode (`docs/gauge-failures.md`, "The gates"). **Changed since v2.7's signature:** in v2.7.2 (`7f109de`, 2026-12-22) the gauge no longer judges a large read on a number one request old, gates 2 and 5 also act past the lines while a boot is still open (gate 4 already did), a state file that cannot be written or read is said and not dropped in silence, and `{seat}` in a role's `state_file` gives each named TL seat its own file (switched off everywhere). **Signed on Linux (Ubuntu in WSL 2) the same day,** by one headless run with every mark passed (`board/reviews/signing-v2.7.2-linux-20261222.md`, which tells the run's history). **Not signed on Windows 11:** two runs that day did not pass every check (`docs/releases.md`, step 1; `docs/gauge-failures.md`, "A late reading"). |
| Seat files, written by the gauge | Built and tested; merged on 2026-12-11. In use in this repository since 2026-12-12: each role window's command wrote its seat file at generation 1, and the armed role guard checks each write, shell command, spawn and message against it. The seats first changed hands between real windows that evening: the three old windows were closed, and each new window's command raised its seat to generation 2. Since 2026-12-13 (`ddb624b`) a seat file also keeps the sessions it replaced, one window holds one seat, and the code for named TL seats is in, off until a project's config switches it on. Since v2.8 `/atrio` can do that, when the CEO asks for a second Team Lead; this repository's config does not have it, and no signing run has seen a named seat. See `docs/seat-files.md`. |
| The path-class module (`tools/atrio_paths.py`) | Built and tested; merged on 2026-12-11. It decides whether a path is governing, CEO-gated, code or docs, for the guards and the merge tool. See `docs/path-classes.md`. |
| The role guard and the sub-agent guard (`tools/atrio_guard.py`) | Built and tested; merged on 2026-12-11, with a live-test record from a fixture project. **Armed in this repository since 2026-12-12** (`393f487`), by the governing patch applied in the CEO's `/atrio` window at the cut-over to ATRIO. The evidence is `board/briefs/ceo-trio-20261211-4/cutover-record.md`: a worker's governing write refused, a broken guard blocking every call and repaired from one folder up, and a headless boot of each role refused its test write. Each of the three role windows then tested its own refusal at its boot. What has been seen live and what rests on tests alone is under "Enforcement, said plainly" below. **Since 2026-12-13 the settings file runs a third entry, `session`** (the code `6a95529`, armed at `11704aa`): it finds a window's seat by its session id, so that a resume cannot drop a role's guard. The governing patch was applied in a window the CEO opened, after four reviews of its apply procedure (`.claude/atrio_record_2026-12-13.md`). Minutes later, with no window restarted, each of the three role windows had its guard test refused by that entry. **Since `78395cb` it judges every tool a sub-agent calls and holds a helper entry** (the guard lane of brief `atrio-20261216-2`): tested by its suite and its reviews, and live on 2026-12-17 in a scratch fixture (L1 to L4 passed, L3b inconclusive); since `48914db` (2026-12-18) this repository's config names a helper for each role and a spawn list per role: each role's helper has started in its window, a spawn off the list was refused in two, and a helper's `git stash list` was refused in one (the second live pass, 2026-12-18). See `docs/atrio-guard.md`. |
| `/roadmap-page`: a CTO's roadmap page for its CEO (`skills/roadmap-page/`) | Built and tested; merged on 2026-12-14 (brief `atrio-20261214-3`). The CTO writes a plan file, one script fills a page template and another checks it; the page is one HTML file that opens with no network. It uses the standard library only; its tests are beside it. The reviewer drew a page in a browser with the network blocked as its evidence; no test draws one. |
| The guards and the merge tool in another project | **Built on 2026-12-14 (brief `atrio-20261214-1`); shown in a scratch project, in no real one yet.** The four scripts (the guard, its path module, the merge tool, the setup check) travel inside the `/atrio` skill, in `skills/atrio/tools/`, a copy that a test holds byte-equal to `tools/`. In a project, `/atrio` runs `skills/atrio/atrio_adopt.py`: `copy` puts them in the project's `.claude/atrio/tools/` with `upstream.json` beside them (the release, the commit, and a hash per file that does not depend on line endings); `drift` compares a project's copy with that record; `arm` writes the guard's hooks only after the setup check's gate passes (`docs/atrio-check.md`) and never rewrites a hook that is already there. The merge tool takes the project's integration branch, required check and records' place from its config (`docs/merge-tool.md`, "The three keys for an adopting project"). **What was seen:** in a scratch project, one refused write per role with the copy run as the hook runs it; the copied merge tool refusing a branch with no verdict; and one live session in which typing the role command claimed the seat and the project's own tracked hook ran the copied guard, which refused a governing write (`board/briefs/atrio-20261214-1/lanes.md`). **What stands in the way of arming:** a project with a PreToolUse hook of its own (backlog item 69). The first real adoption is milestone M2. |
| The installer (`install.py`, with `install.ps1` as a Windows wrapper) | Built and tested; merged on 2026-12-11. Since 2026-12-14 (`8d247d8`) it installs a numbered release and links every skill folder of it. The first release, `v2.6`, is tagged since 2026-12-15, and the CTO installed it from a fresh clone into a scratch config folder ("Installed: release v2.6"). `v2.6.1` followed on 2026-12-17, and the CTO installed it the same way. `v2.7` followed on 2026-12-19, and the TL installed it from a fresh clone into a scratch config folder ("Installed: release v2.7"). `v2.7.1` followed on 2026-12-20, and the TL installed it the same way ("Installed: release v2.7.1"). `v2.7.2` followed on 2026-12-22; its own install check (`docs/releases.md`, step 5) is not recorded here yet. `v2.8` was cut on 2026-12-22; its own install check comes after its tag and is not recorded here. See "Install" above and `docs/releases.md`. |
| Releases (`docs/releases.md`, `skills/atrio/RELEASE.md`) | The road is written and the installer follows it. **The first release, `v2.6`, exists since 2026-12-15** (the tag is on `a5a127c`). An install of it from a fresh clone into a scratch config folder was made by the CTO that day. **This machine's own skills link moved to it on 2026-12-16** (`docs/releases.md`, "This machine"), so the skills every project here loads are the release's; no adopting project runs on it yet. A new window running `/atrio` from the release is the check still to come. **The second, `v2.6.1`, exists since 2026-12-17** (the tag is on `20219d8`). Its one change is the guard's refusal of the command forms that the machine's private profile forbids (`docs/atrio-guard.md`; its note is in `skills/atrio/RELEASE.md`). On 2026-12-17 this machine's link still points at `v2.6`; it moves as `docs/releases.md`, "This machine", says. **The third, `v2.7`, exists since 2026-12-19** (the tag is on `f8d0edd`; its note is in `skills/atrio/RELEASE.md`). It was installed from a fresh clone of the public repository into a scratch config folder the same day, and this machine's own install was not moved to it then (the lane file of brief `atrio-20261216-2`, the line of 14:14 UTC). **The fourth, `v2.7.1`, exists since 2026-12-20** (the tag is on `6d1969f`): a correction release that changes no part of the hand-over mechanism, so it stands on v2.7's signature. The TL's install check passed that night, from a scratch clone of the public repository. **The fifth, `v2.7.2`, exists since 2026-12-22** (the tag is on `5d3e75f`): a correction release that changes the gauge, so it needed a signature of its own, and it is signed on Linux only (`docs/releases.md`, step 1). **The sixth, `v2.8`, exists since 2026-12-22** (the tag is on `cbc69bd`): it brings standard v2.8 and changes no part of the hand-over mechanism, so it stands on v2.7.2's signature, on Linux only. This machine's link still points at `v2.6` (read on 2026-12-22). |
| The merge tool (`tools/merge.py`) | Built and tested; merged on 2026-12-11. It refuses to run until the project's config lists seven path patterns. This repository's config has them since 2026-12-12 (`393f487`, the governing change that armed the guards), so the tool is the merge road. **In use since 2026-12-12:** its first merge (`4fd5198`) carried the cut-over runbook and the rehearsal tool, under a review verdict, with the suite green on the merge result; its second (`e9bb4ee`) carried a CEO-gated file under the CEO's recorded go; its third and fourth (`ca41d9c`, `90c4042`) ran back to back that night under an announced hold. The rename before them was the last merge made by hand. A run takes about a quarter of an hour, nearly all of it the suite. Since 2026-12-14 (`92dc1ad`) one run at a time holds a lock, and a board commit pushed during a run no longer costs it: the tool merges again on the new base without the suite. A push of docs or code during a run still costs the whole run. Waivers, a busy lock and a re-merge have run only in its tests. See `docs/merge-tool.md`. |
| Measurement and the spend gate | **Measurement: built on 2026-12-18 (`290fe6d`), for this repository only.** `tools/atrio_spend.py` reads a project's Claude Code transcripts and reports tokens, never money, in three views: `spend` (the four usage fields since a date, each message counted once, split by seat, their sub-agents and other sessions), `agents` (one row per sub-agent) and `measures` (the role windows' boot load, hand-over cost, step sizes and growth per request, with a cost model whose three weights are a named assumption). It is a reporting tool: nothing runs it by itself and nothing stops on its numbers. It lives in `tools/`, so no release delivers it to another project. **What was seen:** on this repository's own transcripts since 2026-12-16, a count written apart from the tool gave the tool's total exactly (`board/reviews/issue-atrio-20261216-2-spend-0e828ac3.md`). **Fixed since (backlog item 127):** a record with a field of the wrong type reads as absent instead of stopping a run, and the tool finds the gauge's state folder as the gauge does (`ROLEOPT_STATE_DIR` first). **The spend gate: not built.** |
| The signing run's harness (`tools/signing/`) | **Built on 2026-12-18 (`0a3f746`). v2.7 is signed since 2026-12-19, by the third of three runs made that day** (`board/reviews/signing-v2.7-run3-20261219.md`: the mechanism at `5015adc`, every mark passed, one leg not exercised and named as unproven live; `docs/releases.md`, "How a release is cut"). The first run, that morning, was not a signature: the marks tool as merged since (`9627ab9`) scores that run 11 marks passed, 2 failed and 2 not exercised. The two failures, mark 12 and the stale-state check, are gate 1's: the run recorded two decisions with a commit made in a shell, which gate 1 did not see then. The lane that lets gate 1 see one merged later that day (`4544098`); A second run, at that commit, ended at 11:21 UTC the same day and did not sign either: 9 marks passed, 4 failed and 2 were not exercised. Gate 1 saw the shell commits in it. Its diagnosis found no fault of the mechanism: two failures come from the role handing over before the hand-over line, which the standard permits and the marks did not expect, and two come from a line of the run's own prompt that told the role not to update its state file, which beat gate 1's block (the lane file, the lines of 11:21 and 11:26 UTC; `docs/harness-facts.md`). A third run, tuned so that every mark can be exercised, was the one that could sign (`atrio-20261216-2/cto/87`, `/cto/89`), and it did (`/cto/90`). As first scored, by the tool as it then was, the run had 9 passed and 4 failed (the lane file of brief `atrio-20261216-2`, the lines of 08:55 and 09:02 UTC on 2026-12-19). It is the release step that consult `atrio-20261218-1` asks for (the revision, part 2): one paid session in a scratch project that fills a role window past its lines, and a checker that judges the hand-over cycle's twelve marks from that session's event log, its transcript and its git history. `sign_fixture.py` builds the scratch project outside this repository and prints the one capped command, which only the TL launches; `sign_workload.py` writes the queue of items and its answer key; `sign_marks.py` judges a run, can read a real role window's last cycle at no token cost, and writes the signature record. The suite tests all of it on made-up runs and starts no session. The names of the events that gates 1, 2, 4 and 5 log were assumed when it was built; the gates merged after it (`2bf5064`), and a follow-up lane merged before the run (`b5ce880`). Read on 2026-12-19: the checker and the gauge both use the one event name `gate`; the rest of that lane was not read again for this row. It lives in `tools/`, so no release delivers it. |
| The plugins (`plugins/`, `tools/build_plugin.py`, `tools/plugin_check.py`) | **Built on 2026-12-21 (`882976c`, brief `atrio-20261219-1`); no release publishes them yet, `v2.7.2` and `v2.8` included.** One for Claude Code, and one for Codex that is packaging only: no ATRIO skill has run under Codex. Only each plugin's manifest, README, licence, notice and icon are tracked; the skills are copied in at build time from `skills/`. A test holds the tracked sources to the release's number and to the plugin directory's file limits. What was seen and what was not is under "Install" above ("As a Claude Code plugin"). |
| The public check (`.github/workflows/check.yml`) | **Running since 2026-12-20 (`ed349fd`), at each push to `main` or to a lane's branch that changes anything outside `board/`.** The suite runs on clean Ubuntu, Windows and, since 2026-12-21 (`882976c`), macOS runners; a second job installs and checks the plugins on the same three. It holds no secret and signs in nowhere, so a test that needs a signed-in Claude Code is skipped. At `882976c` all six jobs passed (read on GitHub on 2026-12-22), and at `cbc69bd`, v2.8's commit, it was green on all three systems (`board/decisions/2026-12-22-go-v2-8-release-note-and-tag.md`). It is evidence, not a gate: the merge tool does not read it. |
| A guide for a project with an older trio | Written on 2026-12-14: `docs/adopting-existing-roles.md`, each step read from the `/atrio` skill's text. No such project has been through the road yet, and the page says so. |

**Tests:** run `<python> -m pytest skills tools`; `tools/` holds the tools' and the installer's tests. Since
2026-12-20 a public check runs the suite at each push that changes anything outside `board/` (the row above);
a merge still waits for the merge tool's own required check on the reference machine. The count on `main` changes
with every merge; the Architect records it after each: 6250 at
`cbc69bd`, on the reference machine, on 2026-12-22 (the merge tool's own required check, in that commit's message;
five more are skipped there:
three are file names Windows refuses, one is a start-load test that needs a case-sensitive disk, and one is a guard
test of a lone backslash off Windows). Such a run takes
half an hour or more there; at `a5a127c` on 2026-12-15 it
was 3102 tests in twenty. One test that failed now and then
by itself cost four merge runs that night and was fixed at its cause (`docs/merge-tool.md`, "The first refusal
outside the tests"). The merge tool's tests alone take about seven minutes: each builds its own
small repository.

**`main` was red from `75d3934` to `2d41b55` (2026-12-12, 16:44 to 21:27 local).** The name check failed on two
lines of the M1 audit's record under `.claude/`, which quoted the old names: the name map exempts such records only
under their old file names. While it lasted the merge tool refused the next merge and nothing landed. The `/atrio`
window reworded the two lines in its closing commits, and the name check passes at `2d41b55`: `tools/rename`'s
tests, 332 passed, in the Architect's run on `main` that evening. The correction to the name map (brief
`atrio-20261212-3`) merged at `ca41d9c` the same night: the map now lists the `/atrio` window's audit and record
files, by their names directly under `.claude/`, as history, so a later record may quote an old name without
turning `main` red. What it taught: a window that commits a
governing record runs the name check after its last commit, because such a record can quote the old names.

**Platforms:** the table of what is verified on which system is in `docs/facts.md`, "Platforms", its one home;
this paragraph keeps the detail behind it. ATRIO is used on Windows 11 only today. On Linux and macOS
the suite passes in the public check, so the seat lock's branch for those systems has run in its tests on both
(`docs/seat-files.md`, "Limits"). In WSL
one headless session claimed the TL's seat and ran a signed hand-over cycle on 2026-12-22, beside a first run that failed and
three small probes; no role window has been open there. Nothing live has run on macOS, nor on Linux outside WSL.

**Enforcement, said plainly.** The standard's invariants I1 to I8 are meant to be held by the guards. In this
repository the guards are armed since 2026-12-12. "Armed" means the hooks are in place and the script answers; how
far each invariant has been seen to hold differs:
- **Seen live in this repository's own windows:** a role's Write to a governing path refused, in each of the three
  role windows at boot.
- **Seen live in a clone or a fixture, headless:** a worker's Write and shell redirect into `.claude/` refused, and
  its `git merge` and its push to `main`; a reviewer's write inside the repository and its commit refused; a role's write to code and to another role's state
  file refused; a replaced holder's write and Agent spawn refused (`docs/atrio-guard.md`, "Live test record" and
  "At the cut-over"). Those fixture runs were on the names of before the rename. On 2026-12-12, on the ATRIO
  names: a role's NotebookEdit off its allowlist refused, and a replaced holder's write and message refused
  seconds after a second session typed the same role command (the same page, "At the live sitting").
- **Resting on unit tests only:** the role guard for `MultiEdit`, which the installed Claude Code does not offer
  as a tool; every rule that reads a shell command's text beyond those above.
- **Seen to fail, in a fixture:** after a compaction followed by a resume of the session, a role session's write
  to a governing path was allowed: its role guard was no longer active (backlog item 33;
  `docs/atrio-guard.md`, "Named limits"). A later run laid the loss to the resume, not to
  the compaction. Closed in this repository since 2026-12-13: the settings file's `session` entry holds a resumed
  window. It stands for a project whose settings do not run that entry, and there the cover is policy: after a resume
  the window's first act is its role command and the boot's test write.
- **Not judged by any guard:** a main window in which no role hook is active. That is where governing changes are
  made, and the guards cannot tell the CEO's `/atrio` window from another such window
  (`docs/atrio-guard.md`, "Named limits").

Shell commands get a drift guard that reads the command's text, never more. I5 rests on the merge tool, the only merge road here since 2026-12-12 (`docs/merge-tool.md` counts its merges); the
standard calls that a drift guard. I7 is policy only. In another project all of this is in place only once `/atrio`
has copied and armed it there, and no real project has been through that yet (the row above). And armed guards stop drift and accidents; they are not a security boundary
(STANDARD §2).

**The harness behaviours all of this rests on** are in `docs/harness-facts.md`, each with its source, and with a list
of the questions still open.

## Layout

```
README.md                    the short README, written by the CEO
skills/                      what a release delivers: install.py links every skill folder into ~/.claude/skills
  atrio/
    STANDARD.md              the standard: the organisation, its authority and its process
    RELEASE.md               the release's version, and a plain-words note per release for an adopter
    LOCAL.example.md         the public example of the installation profile
    SKILL.md                 /atrio: sets a project up to the standard, or audits it
    atrio_adopt.py           what /atrio runs in a project: copies the guard's four scripts, records them, arms,
                             and writes the board from the templates
    templates/               the board's files as /atrio writes them: backlog, the CEO's page, a state file,
                             the standing-rules page, the profile's section on the levels, the four forms
                             of the handoffs (brief, lane file, consult's answer, review record), and the
                             charter, the intake, the helper's definition and its note, which the /atrio
                             window reads and the board step never copies
    test_atrio_templates.py  ties each template to the standard's wording; tests the board step
    tools/                   the delivered copy of those four scripts, held byte-equal to tools/ by a test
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
  atrio_check.py             the setup check: what a project holds of the guards, the gate before arming, the caps
  test_atrio_*.py            their tests
  test_merge.py              the merge tool's tests
  test_git_env.py            holds every git call of the tools, the skills and their tests to that one way
  atrio_spend.py             the spend report: tokens per seat and sub-agent, and the context measures, from transcripts
  test_atrio_spend.py        its tests, on made-up transcripts
  build_plugin.py            builds the plugins from plugins/ and skills/, or checks their sources
  test_build_plugin.py       its tests
  plugin_check.py            installs the built plugins in scratch folders and runs their setup steps (public check)
  test_docs_release_true.py  holds facts.md and this page to the newest release's number
  signing/                   the signing run's harness: the fixture builder and capped runner, the workload and
                             its answer key, the marks checker, a made-up run for the suite, their tests
  rename/                    the one-time rename to ATRIO: the name map, the script, the name check, their tests
  rehearsal.py               rehearses the cut-over's mechanical steps in a fixture, and undoes them
  test_rehearsal.py          its tests
  test_install.py            the installer's tests
install.py                   the installer: installs a release, links its skills, creates the profile, --uninstall
install.ps1                  Windows wrapper: takes the interpreter, calls install.py
docs/                        the architecture docs, kept by the Architect
  INDEX.md                   where each kind of knowledge lives: start here
  architecture.md            the architecture's standing rules, each with where it was decided
  facts.md                   the public facts, with the platform table: other sites quote it
  manual.md                  "Working with a trio": the one page for a project's CEO
  adopting.md                this page
  adopting-existing-roles.md for a project that already runs its own roles: what /atrio does there, step by step
  harness-facts.md           the Claude Code behaviours the standard rests on, with sources
  seat-files.md              the seat file: format, claim, lock, limits
  gauge-failures.md          the gauge: where its capacity comes from, and how a failure shows
  path-classes.md            how a path gets its class, and the named limits
  atrio-guard.md             the guards: each rule, its strength, the limits, the live-test record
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
  BACKLOG.md                 the one backlog, ranked by the CTO
  BOARD.md                   the CEO's page
  briefs/                    one file per brief, from the CTO to the Team lead
  decisions/                 the CEO's recorded decisions
  reviews/                   the reviewers' verdicts, one per branch head
  state/                     each role's state file, rewritten at every hand-over
.claude/                     this repository's own trio, in the shape of STANDARD §12
  skills/                    the three role skills and their hand-over skills
  agents/                    the worker, reviewer and helper definitions
  atrio.json                 path classes and write allowlists, for the guards and the merge tool
  settings.json              the hook that runs the sub-agent guard on every tool call
  roleopt.json               the roles the gauge watches
  atrio/PROFILE.md           the project profile: stack, commands, merge road, hard rules
CLAUDE.md                    what every session in this repository reads first
.github/workflows/check.yml  the public check: the suite and the plugins on three systems
pytest.ini                   one test marker, for the tests that read this checkout (docs/merge-tool.md)
NOTICE, LICENSE              Apache-2.0, and the notice for the ideas adapted from Ponytail
```

A project that adopts the standard gets its own `.claude/` and board from `/atrio`, shaped like the ones above
(STANDARD §12). It does not copy `skills/`: those stay here and reach it through the link.
