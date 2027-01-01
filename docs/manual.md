# Working with a trio

This is the manual for a person who runs one project with ATRIO and will be its CEO. Read it once from start to
end. Each part says what you do and what you will see, and ends with where to read more. It describes v2.10. The
rules themselves are in the standard ([`skills/atrio/STANDARD.md`](../skills/atrio/STANDARD.md)): where this page and the standard differ, the
standard is right.

> **How far this has been tried.** ATRIO is experimental. Nobody outside its author's own work has adopted it, its real
> use is on Windows 11, and `/atrio` has set up practice projects so far, no real project yet. This page describes each
> step as it is built, and [`docs/facts.md`](facts.md) says on which system each part has been seen to work.
> **2.10 is not released yet.** The parts on setting up a project (3, 4 and 11) still show v2.8.

## 1. What you get

Three Claude Code windows that stay open on your project. One of them is yours to talk to.

| Window | What it does for you | You talk to it |
|---|---|---|
| The CTO | thinks with you, turns what you decided into tasks, looks at what was built, tells you what matters | always |
| The Architect | keeps the architecture sound and the docs true; advises when asked | only when you ask for a deep view |
| The team lead (TL) | takes the next task, builds it, has it read, merges, reports | only to name a task or to say "stop" |

Each change of code is read by a fresh reader before it merges, a risky one by two. A task too large for the TL's window
goes whole to a worker. Each role also has a helper for lookups (part 9). You never talk to any of these: they belong to
the roles. To think something through, you talk with the CTO, in the CTO's window (part 6).

More: STANDARD section 3 (who does what).

## 2. Before you start

- **Claude Code** 2.1.340 or later.
- **A model with a large context window** for the three role windows. Each runs with an auto-compact setting of at
  least 293,000 tokens, and the model's window must lie above the setting. The reference setup is a
  1,000,000-token window with the setting at 400,000. A model with a 200,000-token window is below that floor (part
  8 says what then happens).
- **Git.** On Windows, Git for Windows: the hooks run in its Git Bash.
- **Python 3.13 or later,** for the installer, the gauge and the guard. They use the standard library only.
- **A Git repository** to run ATRIO in. In an empty folder, `/atrio` asks whether to start one.
- **The installation profile,** a private file on your machine that is never committed anywhere: `atrio/LOCAL.md`
  in your Claude Code config folder. The installer creates it from the example and never edits one that exists.
  You fill in who you are and how you want to be told things, the machine's rules, the model for each seat, the
  launch lines, the model tier of an `/atrio` window and, if you wish, the command forms the guard must refuse on
  this machine. The tools read one block of it, under the heading "Values the tools read": keep that block valid
  JSON. The example's forbidden forms are placeholders that match nothing, so nothing is refused until you write
  your own.

The versions and the context plan's numbers on this page come from [`docs/facts.md`](facts.md). Every other number comes from
the page or the section named under "More" in its own part.

More: [`docs/facts.md`](facts.md); [`docs/adopting.md`](adopting.md); the example profile, [`skills/atrio/LOCAL.example.md`](../skills/atrio/LOCAL.example.md).

## 3. Install

1. Clone the repository and go into it:

   ```text
   git clone https://github.com/ori-atary/atrio.git
   cd atrio
   ```

2. Run the installer with the Python the tools should use: `<python> install.py`. On Windows,
   `.\install.ps1 -Python <python>` does the same.
3. Complete the profile it created (part 2).

**What it installs.** The newest numbered release, a tag such as `v2.7`, and not the clone's own files. It puts the
release into your Claude Code config folder, links its skills there, and creates the profile if you have none.

**What it prints.** It checks first, prints its plan, then acts. You see "Prerequisites:" with one line for each
check (ok, warn or FAIL), the plan, what changed, the release it installed, and the next step: edit the profile,
then run `/atrio` in your project. `--dry-run` prints the plan and changes nothing.

**What it refuses.** Each refusal changes nothing and says so:
- a failed check: a Python that is too old, or git, Claude Code or, on Windows, Git Bash not found;
- something of yours in the way of a link, a real folder or a link to somewhere else. `--replace` moves it to a
  dated backup first;
- a config folder inside the clone.

If a run stops halfway, run it again: it finishes from wherever it stopped.

More: [`docs/adopting.md`](adopting.md); [`docs/releases.md`](releases.md).

## 4. The first sitting: `/atrio`

1. **Open a window of its own** on your project, not one of the three. Use the most capable model tier you can
   keep for the whole sitting, at high effort: a sitting that ends halfway is the main risk. Type `/atrio`. Only
   you can start it; a model cannot.
2. **It looks first,** reading only. It studies the project and marks each thing it concludes as stated, inferred
   or absent. A guess is never written as a fact.
3. **The intake.** It asks you only what the repository cannot answer, on six subjects:
   - what the project is for, and who uses it;
   - what "working" means;
   - what is off-limits;
   - what comes first;
   - what P0 to P3 mean in this project;
   - who decides a merge, a push and a release.

   A team repository or an empty folder adds a few. Every question shows a recommended answer, and "yes" accepts
   it. "Skip" and "I don't know" are always allowed: the field becomes an Unknown, and a line on the backlog. Each
   question says how many remain. The most it asks is 6 questions for a mature project, 8 for an early one and 15
   for an empty folder, with two more in a team repository, and you can say "enough" at any point. How long a
   sitting takes is not measured yet.
4. **One page before the project's files are written:** the charter as drafted, the first backlog, who decides what,
   the files to be written, the push to your remote, where there is one, and the three launch commands. You confirm
   it or edit it. Before your yes, only one machine-local setting may be written, on a yes of its own; `/atrio` may
   then ask you to open a new window and type `/atrio` again.
5. **What it writes:** the charter (`<board>/CHARTER.md`), the board with its first backlog, the project profile,
   the three role skills with their hand-over skills, the worker, reviewer and helper definitions, and the guard's
   config. The guard is armed on a go of its own.
6. **The report** has four parts: installed and verified, installed but unverified (with what will verify each),
   unavailable, and policy only. With it comes the first request, written for you to send to the CTO's window, and
   the launch commands.
7. **Close the window.** Its authority ends there.

Run `/atrio` again later and it audits the project against the installed release (part 11).

More: [`skills/atrio/SKILL.md`](../skills/atrio/SKILL.md); [`skills/atrio/templates/intake.md`](../skills/atrio/templates/intake.md) (the questions, word for word);
[`skills/atrio/templates/charter.md`](../skills/atrio/templates/charter.md).

## 5. The three windows

**Launch.** Each seat's window is launched with its model, its effort and its auto-compact setting, all from your profile:

```text
claude --model <model id> --effort <effort> --autocompact <autocompact>
```

Then type the role command: `/<p>-cto`, `/<p>-architect` or `/<p>-tl`, where `<p>` is the project folder's name in
lower case, with hyphens for spaces. The CTO and the TL run on a strong model, the Architect on a strong model at
high effort. Typing the role command is what gives the window its seat.

**Which numbers.** `/atrio` gives you the three launch commands at the end of its sitting: use those. The number
after `--autocompact` is the project's auto-compact setting, which the setup writes into `.claude/roleopt.json`;
the reference value is 400,000. The example profile leaves each seat's two numbers as placeholders on purpose:
write them in only when a run of your own has confirmed them.

**One rule for all three:** launch them in the same permission mode. A window in another mode holds the others'
messages for your approval.

**What is Claude Code's own.** Which model ids your account offers, how a window's effort is set, and how its
permission mode is chosen are Claude Code's settings, and its own documentation is their home. ATRIO asks only
that the profile names a model id and an effort for each seat and that the three windows share one permission mode.
With a config folder other than the default (`--config-dir`, or `CLAUDE_CONFIG_DIR`), read [`docs/adopting.md`](adopting.md) first:
its install steps say that the skills still read the profile under your home folder, and "Another config folder" says
what has not been shown yet.

**In the VS Code panel** there is no launch line. Once per machine, set the auto-compact value in the user
settings (typing `/autocompact <tokens>` in a window saves it for that window's model) and the permission mode the
panel starts in. Then, in each new window, type `/model <the seat's model>`, set the seat's effort,
and type the role command.

**What a role does when it starts.** Where `/atrio` armed the guard, the role tests it with one write that must be
refused. It reads the standard, the profile
and its state file, and compares them with git. Then it runs the gauge's `booted` command, which ends the boot only when the
records show those steps. It sends nobody a message about it.

**If a window says its guard did not refuse the test write,** it writes nothing more and says so: the Architect and
the TL tell the CTO, and the CTO tells you. Let nothing be built in that window. Open an `/atrio` window: it audits
the guard and says what is missing.

**A further team lead,** three at most. The CTO asks you when tasks share no files, and says what for and for how long.

- **Open:** a project must be set up for it once: in an `/atrio` window, ask for a second team lead. It shows you three
  settings and the changes to the TL's two skills, and waits for your yes. From then on open a new window with the TL's
  launch line and type `/<p>-tl second`, later `/<p>-tl third`, and nothing else behind the command. The first TL keeps
  working as before; all take from one queue.
- **Close:** when the CTO says so. Keep the first TL's window. The changes may stay.
- **Know:** no signing run has seen a second, named team lead. Merges still run one at a time, so one team lead may
  wait for the other's. If `/compaction-roleopt` or an `/atrio` audit has run since you opened it, ask `/atrio` to open
  it again at once, before anyone types the command.

More: [`docs/gauge.md`](gauge.md) (the start); STANDARD section 3; [`docs/adopting.md`](adopting.md) (the windows, the panel); [`docs/seat-files.md`](seat-files.md).

## 6. Your day as CEO

- **You talk to the CTO only.** You never carry a message from one window to another.
- **Tell the CTO all that you think and want,** in the CTO's window, a wild idea too. It needs no opening, and nothing you
  say is an order: until your final word the CTO changes and starts nothing new because of it, but may stop work. What
  you shipped before goes on meanwhile. That is a rule the CTO keeps; no program holds it. If you want a program to tie
  the CTO's hands, there is a separate window for that ([`docs/meeting.md`](meeting.md)).
- **The CTO brings it to a point, not you.** When the CTO believes that it has understood, it shows you a summary of what
  is decided and what is open, and asks for your final word. You answer `ship it` or `do it`, or you go
  on talking. A yes or "sounds good" is not enough: the CTO then asks once for these words, and starts nothing.
- **"Ship it" or "do it" is your final word.** You read the summary, mend it, or argue. Once you type one of the two in the
  CTO's window it is the directive: the CTO makes an epic with its tasks from it, and they are built one after the
  other. Before it nothing of it starts.
- **"Stop" always counts, at once.** Type it in any of the three windows; only the separate meeting window cannot pass it
  on. The CTO may stop work too, and tells you at once what and why. The CTO may lift their own stop; yours only you
  lift. What else you say in passing changes nothing.
- **The CTO may ask one clear question** at any time. The questions wait on your page (part 7) until it suits you, and
  your clear answer counts for that question only.
- **What the CTO brings you:** a page you open, with one or two lines in the chat. The result first, what it means for
  you, what is not done; and one question: is it what you meant? After the last task of an epic the whole is tried as one,
  and you get one report on it.
- **What it asks of you:** the direction and which epic comes next; a release; anything that cannot be
  undone; a login or a key; money; and a go on each change to a file that is yours (part 7).
- **What you never do:** run a test or check a result by hand. Into the Architect's and the TL's window you type their
  command, and "stop" if you want it; the TL also takes a task that you name there. The CTO may invite you to try the product or to make a call of taste. It never asks you to
  verify anything.
- **The CTO disagrees with you when it has reason to.** That is its job, not a fault.

More: STANDARD sections 1 (the final word), 2 (tasks) and 4 (who decides).

## 7. Decisions, gos and your page

- **Where a decision is recorded.** You write nothing by hand. The CTO puts each directive, and each of your answers to a
  clear question, unchanged into the board's `decisions/` folder before any role acts on it. What is not recorded
  there does not bind anyone.
- **A go** is your recorded yes to one change of a CEO-gated file. In every project that means `CLAUDE.md`,
  `CLAUDE.local.md` and `AGENTS.md`; your project's config may name more. A go names the task, the branch, the exact commit and the
  paths. The merge tool refuses the merge without it, and a later commit on such a file needs a new go. So you
  are asked again when the change changes: that is the design.
- **Governing files** (the standard, the role skills, the guard's config, the settings) never merge from a
  branch. They change only in an `/atrio` window that you open.
- **No estimates and no budgets.** A task has a size: how complex it is, times how far it reaches, each from 1 to 3. It is
  no promise of time. The CTO tells you about a delay when it knows of one, and warns you once, when your plan's weekly
  use reaches its last tenth, so that you can say what goes first. Money beyond your plan needs your yes.
- **What runs without you:** the queue. The CTO keeps the next ten tasks in it, and adds repairs of what was promised to
  you without asking. You may pause it with a word.
- **Your page** is `<board>/BOARD.md` (or `BOARD.md` at the project's root, where it was there first), about 60 lines,
  kept by the CTO: which epic you are in, what is in work, what is stuck and why, what is next, what is done, the
  greatest risk, and the decisions that wait for you, each with a number, its options and a recommendation.

More: STANDARD sections 1, 2 and 4; [`docs/path-classes.md`](path-classes.md); [`docs/merge-tool.md`](merge-tool.md).

## 8. Hand-over and compaction, seen from outside

A long session fills its context, and Claude Code then compacts it: the window keeps a summary and forgets the
rest. A role is never caught by that unprepared. It writes what it knows into its state file first, and after the
compaction the same window starts again as the same role and reads that file.

**The three lines.** A gauge reads each role window's context and places three lines, in tokens, down from the
window's auto-compact setting. With the reference setting of 400,000:

| Line | At | What the role does there |
|---|---|---|
| The short-step line | 280,000 | starts nothing longer than 50,000 tokens |
| The hand-over line | 330,000 | stops, writes its state file, and hands over |
| The compaction point | near 366,000 | nothing: Claude Code compacts the window |

**What you see.** The gauge's notice appears in the window at each line. At the hand-over line the role
rewrites its state file and works on in short steps. Then comes a
pause while Claude Code compacts. The window then boots again as in part 5: it tests its guard where one is armed, reads its state
file, and looks at git and the board. A message only points to a file, so one that got lost costs time and never the
content. No window is closed and you type nothing. The gauge's gates hold the steps. A turn's end is held
once while a file that the role wrote is not committed; above 200,000 tokens it is also asked for its state file, if
it committed since. A boot's end is refused until its steps are on record. A gate that hits a fault of its
own lets the call through and logs it: the gates stop drift, and they are not a lock.

**A smaller window moves the lines earlier.** The lines follow the setting. Under a setting of 293,000 tokens a role's
start and two steps of work no longer fit before the hand-over line. The gauge says so once, keeps the lines as far as
the setting allows, and work goes on.

**An idle window compacts by itself.** A window whose context has passed a threshold (200,000 tokens by default)
and is then left alone for about an hour is compacted by Claude Code; the shortest wait measured was 55 minutes. Nothing is lost, because a role brings its
state file up to date whenever it starts to wait. It runs no turn by itself, so it stays quiet until the next
message, and then boots again before it answers.

**When you act: almost never.** The exceptions: a window that was closed or has crashed, where you launch it
again and type its role command (part 5); and the cases of part 10.

More: [`docs/gauge.md`](gauge.md); [`docs/gauge-failures.md`](gauge-failures.md) (what the gauge does, line by line); [`docs/harness-facts.md`](harness-facts.md) (the idle
compaction: its threshold and the waits measured).

## 9. Helpers

Each role has a helper of its own: a cheaper agent it sends to look something up, check a claim or read a long
file, so that the role's own window stays small.

- A helper writes nothing and talks to no one but its role. You never see one and never talk to one.
- What a helper says is not yet a fact. The role checks each thing it builds a decision on, at the place the
  helper points to. A helper never reviews a change, and its answer is never the evidence for accepting one.
- It runs on the economical tier, so a lookup costs less than the role reading the same files itself.

More: STANDARD section 3; [`docs/atrio-guard.md`](atrio-guard.md) (rule I9).

## 10. When something goes wrong

| What you see | What it means | Who moves |
|---|---|---|
| A role says a write was refused, with a reason that begins `atrio guard:` | the guard did its job: the role tried something its seat may not do | the role: it says what was refused and takes the allowed road, or asks. Nobody works around a refusal |
| A refusal that says "no seat file" or "this window no longer holds the ... seat" | the window lost its seat, or a newer window took it | you: type the role command again in the window that should hold the seat, with `second` or `third` for a further team lead |
| A window has been quiet for hours | it was compacted while idle (part 8) and waits for a message | the CTO messages the other two; you message the CTO. It boots again, then answers |
| The TL reports a merge `REFUSED` or a red suite | the merge tool found a condition unmet, and names it | the TL. It reaches you only as a go you owe, or as a fault of safety or lost data that somebody wants to leave open |
| Every shell command is refused, and the reason names the installation profile | the profile's values block does not parse | you: mend the file in any editor. No guard stands in the way |
| No gauge notice ever appears, or a line says "context monitoring failed" | the gauge is not running or hit a fault. Work continues: the gauge fails open | the role runs the gauge's `status` and tells the CTO; [`docs/gauge-failures.md`](gauge-failures.md#failure-channels), "Failure channels" |
| Every tool call in every window of the project is refused, with a failed hook as the reason | the guard itself cannot start | you: [`docs/atrio-guard.md`](atrio-guard.md#locked-out), "Locked out". The repair is made from a window one folder up |

More: [`docs/atrio-guard.md`](atrio-guard.md); [`docs/seat-files.md`](seat-files.md); [`docs/merge-tool.md`](merge-tool.md); [`docs/gauge-failures.md`](gauge-failures.md).

## 11. Upgrading to a release

1. **Read the release note,** [`skills/atrio/RELEASE.md`](../skills/atrio/RELEASE.md), newest first. Each release's section ends with "How to
   upgrade".
2. **The machine:** in the clone, `git pull --tags`, then `<python> install.py --dry-run` to read the plan, then
   `<python> install.py`. The new release is put beside the old one and the links move.
3. **Each project:** run `/atrio` in it, in a window of its own. It shows you the release notes between the
   project's version and the installed one, audits the project, and changes a governing file only on your word,
   item by item. A project never moves because the machine did.
4. **Close and reopen** the windows that were open during the move.
5. **The way back:** `<python> install.py --release <the earlier tag>`. The earlier release is still on disk, so
   only links change: they are remade, and our link to a skill that release does not have is removed (a link not known to be ours stays).

More: [`docs/releases.md`](releases.md).

## 12. Words

- **Seat:** a role's place, held by one window at a time: the CTO's, the Architect's, the TL's, and one more for
  each further team lead.
- **Directive:** what you want, in the words you shipped.
- **Task:** any piece of work, a feature, a bug, a cleanup, docs or research. **Epic:** a task that holds others, in order,
  for one objective.
- **Ticket:** the card with everything about a task: its objective, its key results, its definition of done.
- **Queue:** the next ten tasks.
- **Design:** the Architect's page before a task that is risky or hard.
- **Go:** your recorded yes to one change, tied to the exact commit you saw.
- **CEO-gated:** a file that changes only with your go.
- **Governing:** the files that hold the rules themselves. They change only in an `/atrio` window that you open.
- **State file:** what a role knows, written by that role and read at every boot.
- **Charter:** the one page that says what the project is for, confirmed by you.
- **Helper:** a role's own assistant for lookups (part 9).
- **Harness:** the program the agents run in. Here it is Claude Code.
- **Gauge:** the small program that reads each role window's context and says when a line is crossed (part 8).
- **Model tier:** how capable, and how costly, a model is: economical, strong or deepest. Your profile names the
  model for each seat.
- **Effort:** Claude Code's setting for how much a model reasons before it answers.
- **Permission mode:** Claude Code's setting for which tool calls a window makes without asking you.
- **`<board>`:** the folder `/atrio` makes for the project's working record: the tickets, the decisions, the reviews and
  the state files.
- **Risky:** a mark on a task where a fault would reach far. It gets a design first and two readers.
- **Worktree:** a second working copy of the repository on a branch of its own. Each task is built in one.
- **Integration branch:** the branch that finished work merges into, usually `main`.
- **Drift guard:** a check that stops an agent sliding off its rules by accident. It does not claim to stop a
  determined one.
