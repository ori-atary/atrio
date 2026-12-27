# Adopting ATRIO in a project that already runs a trio

For the CEO of a project that already works with its own roles: a CTO or orchestrator skill, an architect, a team
lead, perhaps under other names, with its own board and its own hooks. This page says what `/atrio` will do there,
in what order, what it keeps, what you decide, and how your roles keep working through it.

Every step below is read from the skill's own text, `skills/atrio/SKILL.md` as it stands on `main` on 2026-12-15;
the section is named in brackets. Where the skill says nothing, this page says so. A project with no role skill
and no board of its own is the other case, a new trio (the skill's §3), and `docs/adopting.md` covers it. A
project with a board of its own (a front page, a queue, briefs or reviews) and no role skill yet takes this road
too: the skill then writes the roles where it would otherwise rewrite them [§1; since 2026-12-15].

**Today, from the checkout, not at all:** the skill's text on `main` still names templates that are gone (the charter,
the brief, the lane file and others), until it is written anew. A release is not affected.

**How far this has been tried.** `/atrio`'s audit has run once, in this repository. Its copy-and-arm step has run in
a scratch project. Its board step has run in its tests and in a reviewer's scratch projects, one of them with a
board of its own, where every existing file was kept. The part a model drives (the mapping table, the question
about the levels) has had no live run yet; the first will be the CEO's own next `/atrio` window. No project with an older trio has been through the whole road yet; the first such adoption is
ATRIO's own next milestone. Read this as what the skill is written to do, not as a road many have walked.

## Before you start

1. **Install ATRIO on the machine** (`docs/adopting.md`, "Install"). The installer tells you which release it
   installed (the first, `v2.6`, is tagged since 2026-12-15).
2. **Fill in the installation profile,** `atrio/LOCAL.md` in your Claude Code config folder. The installer creates
   it from the template `skills/atrio/LOCAL.example.md` when you have none. It is private and per machine: who you
   are and how you want to be told things, the machine's rules, the Python interpreter the tools use, each seat's
   model and compaction point, and your launch lines. On a second machine you fill it in again; nothing in it
   travels with the project. `/atrio` reads it before anything else [the skill's opening].
3. **Not during a release of your own project.** If a release is in progress, wait until it is out. The skill asks,
   and waits [§2 step 4, point 4].
4. **Pick a quiet point for your roles.** The skill does not ask for this; it is this repository's own practice.
   Let each role reach a safe step (no merge half-done, no brief unanswered) and tell them a governing change is
   coming. They can stay open.
5. **Know the limit of what you are granting.** You grant `/atrio` its authority by opening a window in the project
   and typing the command yourself, for what you ask in that window. Nothing checks who typed it, and the
   authority ends when you close the window [§0].

## What happens, in order

You open a new window in the project and type `/atrio`. It is set so that no agent can start it for you.

### 1. It looks, and changes nothing [§1]

It lists what the project has: every skill that acts as a CTO, orchestrator, architect or team lead, whatever its
name; the sub-agent definitions with their models and tools; every hook, wherever it sits (the two settings files,
and the top of any skill or agent file); the board and state files; your project's own board, if it has one (its
queue or backlog, roadmap, lane files, decision log, progress notes, and the words it uses for priority); and
whether a copy of the guard is already there. Finding role skills is what makes this an audit of an existing trio
and not a new set-up.

From v2.8, one machine setting comes before the audit: the variable that names the Python interpreter for the guard's
hooks. Where it is missing, `/atrio` asks for your yes, writes it to the machine-local settings, and asks you to close the
window and type `/atrio` again in a new one. It comes first because no work is lost by a restart there.

### 2. It audits, and writes one file [§2 steps 1 to 5]

It checks the project against every section of the standard and writes the differences to
`.claude/atrio_audit_<date>.md`: numbered, in plain English, each with what differs and where, what the standard
says, the fix, its size and the risk of skipping it. They are grouped: names and seats; authority and guards;
roles and flow; models; hand-over; review and integration; hygiene and size.

From v2.7, where your project has no charter (its one page of intent), a sub-agent also
studies the project for the charter's fields, so that the questions skip what your files already say.

Five things in the audit are specific to a project with history:
- **Your ids stay.** Task ids, brief ids and their schemes are kept and mapped onto the standard's board, never
  renumbered. A long-running lane becomes a standing brief with its own lane file; a list kept per lane is that
  lane's findings, not a second backlog [§2 step 4, points 1 and 2].
- **Your board is mapped, not replaced.** A table on the audit's page says, row by row, what your project has and
  what it maps onto [§2 step 4, "The mapping table"; since 2026-12-15]:
  - a queue, backlog or issue list becomes the one backlog, with its own ids;
  - your priority words become the levels P0 to P3: the skill proposes which is which, and you confirm it;
  - a roadmap feeds your page (the board's front door) and the milestones, and the roadmap file stays where it is;
  - a front page already named `BOARD.md` is kept as it is, with its gaps listed;
  - a decision log stays, or moves only on your word; progress notes stay, beside each role's state file;
  - architecture notes go to `docs/architecture.md`, and your Architect carries the text over, not this window.

  A row with nothing to map says so, and the template fills it.
- **Renames are planned as a sweep.** A role skill under an older name is renamed to `/<project>-<role>`, and the
  plan covers every place the old name appears: `CLAUDE.md`, the board, the docs, scripts, the gauge's config, the
  project's memory folder, hand-over notes [§2 step 3].
- **A name that sits inside a hook is held back.** If an old name appears in any hook you already have, that rename
  is listed for you and not applied anywhere: the skill keeps its old name everywhere, so that nothing points at a
  name that no longer exists. `/atrio` never rewrites a hook, so it cannot follow the rename through [§2 step 3].
- **Instruction files that pull in other files** (an `@` import in `CLAUDE.md`, `AGENTS.md` and the like) are listed
  with your options. The merge tool refuses a merge while one is there [§2 step 5].

A governing file that is over the standard's size is reported with options, never failed outright [§2 step 4,
point 7]. Who may merge, push and deploy beyond the standard's floor is taken from your project, not imposed
[point 8].

### 3. It shows you one page, and waits [§2 step 6]

The counts per group, the five most important items, the mapping table, the imports, and the path to the full
list. From v2.7, where your project has no charter, the page also holds the charter as drafted from the questions
on its gaps (six at most, eight in a team's repository), so one confirmation covers both; where it has one, you
are asked only what changed. The page also shows the start load's total and any proposal to move rule bodies
(only from files git tracks, above 10,000 estimated tokens), and for each file of yours that the window will
change, each line as it is and as it will be. From v2.8, where your project has a remote, the page also names the push of
this window's commits, says whether the window's record goes with them, and lists every other commit on the branch that
the remote does not have, because the push would publish those too. After its writes the window compares what changed with the page and
reports any other changed line or file as a fault.
**This is your decision point.** You say go, and you may leave items out by number, the push among them. Nothing
governing has changed before this but the variable above, on its own yes.

### 4. On your go, it applies, in a fixed order [§2 step 7]

1. the renames and their sweep, without the held-back names;
2. the sub-agents' model and tool lines, from v2.8 their effort (medium for a worker and a helper, high for a
   reviewer), and from v2.7 their compaction setting, `autoCompactWindow`: 65 % of the
   model's window plus 34,000 tokens, which is 684,000 for a 1,000,000-token model;
3. the project's profile, `.claude/atrio/PROFILE.md`, from the audit's findings. One already there is kept, and
   only its missing sections are added. What P0 to P3 mean in your project, and the line that names the page of
   standing rules, are written on your word; then, from v2.7, the charter, where your project has none;
4. the guard's config, `.claude/atrio.json`: who may write where, which paths are code, docs, yours alone, or
   governing, and the merge tool's three settings where your project differs from the defaults (its test command,
   its integration branch, where review records live), and from v2.7 the list of agents each role may start
   and each helper's tool list;
5. each role skill, written where there is none or rewritten small, pointing to the standard for its rules; and
   the worker, reviewer and, from v2.7, helper definitions where there are none (one already there is never
   replaced). Every hook
   line any of them already holds is kept as it is, and none is added here;
6. the hand-over skills;
7. the board's missing files, and the rule that keeps seat files out of git. One step writes the board from
   templates (`skills/atrio/atrio_adopt.py board`): the project file, your page, the list of finds, the order of
   the tasks, a state file per role with the five parts of its hand-over, the folders for reviews and decisions,
   the review record's form in the board's `templates/` folder, and in `docs/` the architecture's standing rules,
   the trust page, the glossary and the gauge's page. It writes only what is absent and never replaces a file. It runs
   only after you approved the mapping table. Then the new backlog is filled from your queue with its own ids,
   and the old queue file stays, with one line saying where its items went.

   Your own briefs, plans, consults and review notes are kept where they are, under their own names. The audit
   lists what each kind would have to gain to hold its form; nothing is rewritten for you. Where your project
   runs the merge tool, a verdict file needs the header the tool reads, and those lines are added only on your
   word [§2 step 4, "The mapping table"].

   A front page of your own at the project's root, `BOARD.md`, stays where it is, and no second one is written in
   the board's folder (since 2026-12-15; before, the step stopped there). The step adds the line that keeps seat
   files out of git when your `.gitignore` lacks it. It stops and writes nothing where your board is kept on another
   branch (its files are written there by hand, from the templates), where `.claude/atrio/roles.json` is missing or
   names another board folder, and where your gauge still has the words from before 2.10.

Files git ignores are copied to `.claude/atrio_backup_<date>/` before they are edited. Tracked files go by your
project's own road for such changes.

Then a fresh reviewer, never the writer, reads the result against the standard, and its findings are folded
[§2 step 8].

### 5. The guard and the merge tool, on a second go [§4]

This step has its own go from you. It first runs `/compaction-roleopt` for the three roles, which sets up the
context gauge. Then:

1. **A check that the hooks can start at all.** Every guard hook runs through one variable that names the Python
   interpreter. From v2.8 it is written before the audit (step 1 above), and this only checks it. If the window still does
   not have it, `/atrio` adds it and asks for a new window as there. Arming waits for that.
2. **The copy.** The guard, its path rules, the merge tool and the setup check are copied into
   `.claude/atrio/tools/`, with a record beside them of where they came from: the release, the commit, the date
   and a fingerprint of each file. The copy is tracked in your repository, so your guard changes only when you
   change it.
3. **The gate.** The setup check runs. Only a pass allows a hook to be written; a fail stops here, with each
   failing line reported and nothing armed.
4. **Arming.** The guard's hooks are written exactly as the check prints them, keeping every byte already in those
   files, and the check runs once more. A pass means "installed", no more than that.
5. **The commit** of the copy, its record and the armed files.

**Your own hooks are never touched** [§4, "Existing hooks stay"]. `/atrio` never removes, rewrites or weakens a
hook you already have, and never replaces a settings file. Hooks on other events stay and do not stop the gate.

**The one limit to know before you start:** if your project already has a PreToolUse hook in its settings file, or
any hook at the top of a skill or agent file, the gate fails and the guard is not armed. The report names the hook.
How your own hook and the guard's should sit side by side is your decision, and it is not designed yet
(`docs/atrio-check.md`, "A known cost"). You still get the roles, the board and the gauge; the limits on your roles
are then rules they follow, not a mechanism.

### 6. The report and the record [§6]

It tells you, in four parts: what is installed and seen working (only beside a live observation it names); what is
installed and not yet seen working, with the event that will show it; what is unavailable and why; and what is
policy only. It writes its own record, `.claude/atrio_record_<date>.md`: your words, each file it changed with its
commit, each change outside the repository with where the backup is, the report, what it left undone, and what
each role must do next. From v2.8 it then pushes the window's commits to your project's remote, where it has one, if the page
named the push and you did not leave it out; it never forces one. The merge tool reads its settings from the remote's integration branch, so if they are not there when
the window ends, `/atrio` says so, and that every merge is refused until they are. Then it asks you to close the window.

## How your roles keep working through it

The skill has no step called "hand-over". What it does and leaves:
- **It writes the role skills and the hand-over skills; it does not restart your windows.** A role window that is
  already open keeps the text it loaded. The record's last part says what each role must do next, for example type
  its role command again [§6]. A renamed role types the new name.
- **Each role's first prompt after that claims its seat,** and its first boot tests the guard with one write that
  must be refused. Those two events are what move a line of the report from "installed" to "seen working" [§6].
- **Work in flight is not touched.** Branches, briefs and ids stay as they are [§2 step 4].
- **Where a CTO window is running, it gets one line** with the record's path, so no role has to rebuild what the
  window did [§6].

## What to check afterwards

- The report's second part, line by line, as each event happens: a role's boot write refused with a reason that
  begins `atrio guard:`; a seat file written at a role's first prompt; the first merge through the merge tool; the
  first review in which a reviewer's write inside the repository is refused.
- `.claude/atrio_audit_<date>.md`: the items you left out are still there, numbered, for another day.
- The sizes of the board's records: the setup check's `--caps` mode prints one line per state file and one for your
  page, and warns when one is over its size (`docs/atrio-check.md`, "The caps mode"). It never blocks.
- What your project ships: the copy under `.claude/` can end up in a package or an image you build. The report
  says so in one line; whether it matters is yours to judge [§4].

## How to go back

The skill has no "undo" step. What it leaves makes going back an ordinary act:
- **Every tracked change is a commit, and the record lists each one.** Reverting those commits, in a window with no
  role, takes the project back. Where they were pushed, push the reverts too.
- **Every ignored file it edited has a copy** in `.claude/atrio_backup_<date>/`.
- **If an armed guard ever refuses every call,** the repair is yours and is written down: `docs/atrio-guard.md`,
  "Locked out".
- **The machine is separate.** Uninstalling ATRIO from the machine (`docs/adopting.md`, "Install") does not change
  a project, and a project's copy of the guard does not depend on the machine's install.

## Later: a new release [§5]

A machine that installs a newer release changes no project. When you choose to upgrade a project, type `/atrio` in
it again: it reads the release the project recorded, shows you every release note between that one and the
installed one, audits again, and changes a governing file only on your word, item by item. The new copy of the
guard is one such item.

## What this page does not cover

- A project with no trio (the skill's §3).
- Linux and macOS: the skill says "Windows first", and only tests have run elsewhere (`docs/facts.md`, "Platforms").
- Your project's own release road, CI and branch protection: `/atrio` reads them for the audit and changes none.
