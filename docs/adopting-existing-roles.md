# ATRIO in a project that already has its own roles

For the CEO of a project that works with its own roles: a CTO or orchestrator, an architect, a team lead, perhaps under
other names, with its own board and its own hooks.

**Today `/atrio` cannot bring such a project over to 2.10.** It tells you where the project stands, shows what in it is
your own and what would stop a move, and writes nothing. The move is not built yet.

This page is about `/atrio` as it stands on `main`, which no release holds yet. Release `v2.8` has another `/atrio`:
read [this page as it stood at that release](https://github.com/ori-atary/atrio/blob/v2.8/docs/adopting-existing-roles.md).

## What to do

Open a window in the project and type `/atrio`. Its first sentence says the kind of your project
(`skills/atrio/SKILL.md`, section 1).

| Kind | What it means | What you are told |
|---|---|---|
| on 2.10 | this command set the project up | nothing to move |
| on old ATRIO words | every role page names ATRIO's standard | stay on the release you have |
| with roles of its own | no role page names it | it can be brought over once that is built: not yet |
| a mix | something is missing, damaged or half of each | it is not moved; what is wrong is named |
| without a trio | no role page and no `.claude/atrio.json` | `/atrio` sets it up |

A role page is a skill or a command whose name is `cto`, `architect`, `tl`, `team-lead` or `orchestrator`, or ends in
one of them after a hyphen or an underscore. A role under another name is not found by the program, so "without a trio" asks you whether you have one.

## What it shows

Three lists, from `atrio_adopt.py own`. It judges nothing.
- **Pages:** each role page, agent and command, with its length, whether git holds it, and the lines on which the word
  `hooks:` stands. On 2.10 also the numbers of the lines that are not ATRIO's text, those under "This project" apart,
  and how many of ATRIO's lines are missing. It shows no line of a page, since a secret may stand there: the window
  opens the page at those lines and shows them to you. No program can say which sentence of an old page is yours, so
  read those with the window.
- **Settings:** what `.claude/atrio.json` and `.claude/roleopt.json` hold beyond ATRIO's, all your other settings, and
  each hook with a number. It shows names and places only, never a value and no word of a hook's command, since a
  secret may stand there. A hook in a settings file has its place in it, and whether it is the guard's, the gauge's or
  not ATRIO's. Read it there.
- **What stands in the way of a move:**
  1. A role page that git ignores. There is no way back by git.
  2. A file that the merge tool refuses at each merge, so every merge would stop:
     - a file under `.claude/`, or an instruction file such as `CLAUDE.md`, with a sign that it does not allow, such as
       a long dash;
     - an instruction file with an `@` that may be an import;
     - an instruction file for which git has a `filter` or `working-tree-encoding` attribute set;
     - a submodule under `.claude/`, or under another path that your config holds for the CEO or for this window;
     - a `.claude/atrio.json` that the merge tool will not work with.
  3. A `PreToolUse` hook of your own, a hook in a skill or an agent, or `disableAllHooks`. The guard cannot be armed.
  4. A context gauge of your own, with its hooks in a settings file. Two must never run side by side. If its hooks
     stand in a page, it is not named here: look at the lines with `hooks:` in the first list, and at the pages named
     under point 3.
  5. Records on another branch. The tickets' program refuses them.
  6. Other working copies. They keep the old pages.

## What you can still do

- **A change to your rules' own files:** name it in an `/atrio` window. It shows each line before it writes
  (section 8).
- **The way back:** the looking writes nothing, so there is nothing to undo.
