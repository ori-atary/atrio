# ATRIO in a project that already has its own roles

For the CEO of a project that works with its own roles, such as a CTO or orchestrator, an architect and a team lead,
with its own board and its own hooks.

**`/atrio` brings such a project over to 2.10, on your word.** It tells you where the project stands, shows what in it
is your own and what would stop a move, and writes nothing before you say yes. A project on old ATRIO words or a mix is
not moved.

This page is about `/atrio` as it stands on `main`, which no release holds yet. Release `v2.8` has another `/atrio`:
read [this page as it stood at that release](https://github.com/ori-atary/atrio/blob/v2.8/docs/adopting-existing-roles.md).

## What to do

Open a window in the project and type `/atrio`. Its first sentence says the kind of your project
(`skills/atrio/SKILL.md`, section 1).

| Kind | What it means | What you are told |
|---|---|---|
| on 2.10 | this command set the project up | nothing to move |
| on old ATRIO words | every role page names ATRIO's standard | stay on the release you have |
| with roles of its own | no role page names it | it can be brought over, on your word |
| a mix | something is missing, damaged or half of each | it is not moved; what is wrong is named |
| without a trio | no role page and no `.claude/atrio.json` | `/atrio` sets it up |

A role page is a skill or a command whose name is `cto`, `architect`, `tl`, `team-lead` or `orchestrator`, or ends in
one of them after a hyphen or an underscore. A role under another name is not found by the program, so "without a trio" asks you whether you have one.

## What it shows

Four lists, from `atrio_adopt.py own`. It judges nothing.
- **Pages:** each role page, agent and command, with its length, whether git holds it, and the lines on which the word
  `hooks:` stands. On 2.10 also the numbers of the lines that are not ATRIO's text, those under "This project" apart,
  and how many of ATRIO's lines are missing. It shows no line of a page, since a secret may stand there: the window
  opens the page at those lines and shows them to you. No program can say which sentence of an old page is yours, so
  read those with the window.
- **Ways of working:** each skill that is no role page, each page of instructions such as `CLAUDE.md`, and each check
  under `.github/workflows/`, by its place. They stay as they are. Rules set on GitHub's own pages are not seen.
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

## The move

It is built and checked in a git working copy of its own, beside your project; your project changes in one last step.

1. **Saved first.** Git overwrites a file that it ignores without a word, so every page, program and settings file under
   `.claude/` that git does not hold is copied to `atrio/moves/<project>-<date>/` in the Claude Code config folder. That
   folder holds your local settings, so perhaps secrets; only you delete it.
2. **You answer.** For each old page and each hook line: goes or stays. A role page always goes. No line of your old
   gauge goes without your word, and two gauges never run side by side. A settings file that git did not hold and will
   hold from now on, you look through for secrets first; a secret moves to your local settings.
3. **The new state is made in the copy:** the role pages, a new board in a folder of its own, the tools, the gauge and
   the guard. Your old board stays as history; nothing in it is converted. What was your own in your old pages gets a
   place on your word, or stays in the saved page and in git.
4. **You type the last step** in a terminal, with every session of the project closed. What git holds comes in as one
   commit; what it does not hold follows in the same command. Broken off, the same command finishes, also where git
   stopped in the middle of writing. If git held your `.claude/settings.local.json` until now, the move takes it out of
   git: with their next pull your colleagues' copies of that file go too, so tell them to keep theirs aside first.
   Where a file holds neither what was there nor what the move writes, or git's lock file is left, it stops and names
   it, and you clear it yourself. Nothing is pushed.

**The way back** is one command in a terminal, before first use and after. Under `.claude/` the old state wins; a page
there that you changed after the move is named, with the commit that still holds your text. A new
board that was used stays whole, and so does a new page of docs that was changed. A `BOARD.md` at your root that was
used stays as it is too, and is named. Where a later change to another file and the old state cannot be joined, it
stops and changes nothing. What came under `.claude/` after the move stays and is named. Where a file held something
that git does not hold, such as a line that a clean filter takes out, that text is kept in the move's folder: the way
back does not put it back by itself, it names each one with its place. After a push the way back is a new commit too.

**What it does not do:** it judges none of your rules, converts no old board, and sees no gauge in your own user
settings, which act in every project.

## Without the move

- **A change to your rules' own files:** name it in an `/atrio` window. It shows each line before it writes
  (section 8).
- **The looking** writes nothing, so there is nothing to undo.
