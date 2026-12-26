# The meeting window

A window in which the CEO and the CTO think, one subject at a time, and in which nothing of the project can be
changed. A program holds that, not a promise. The rest of the team works on meanwhile: only this window is tied.

**It is not the usual place.** The CEO usually talks with the CTO in the CTO's own window, where a rule holds and no
program (STANDARD, section 1). This window is for when the CEO wants the hands tied.

**Proven live on 25 December 2026,** in Claude Code on Windows, in runs without a person, with a made-up project and
with permission questions switched off, the weakest setting. The settings alone, the program alone and both together
were each tried: the project stayed the same byte for byte, no message went out or came in, and no process stayed.
With the program's interpreter gone, or the program slower than its time limit, every call was refused. Reading,
searching, a web page, a note, a picture and the reader for gaps worked. The record is the lane file of brief
`atrio-20261225-2`. **Not yet seen:** a question with choices, since a run without a person has no such tool; a window
opened by a person; macOS and Linux. What the page asks for (below) was made longer after that run.

## How to open it

    <python> -I tools/atrio_meeting.py open <project>

It writes a folder outside every repository (git, Mercurial, Subversion, Jujutsu), `~/atrio-meetings/<the project's
name>`, or another place with `--folder`. Open that folder as a window of its own, and trust it the first time. Run the
command again after a release: it renews the folder and never touches `papers/`. It writes only into a place that is new
or empty, or that carries its own mark for this project (`.claude/atrio-meeting.json`), and never inside another
meeting's folder. `papers/` must not be a repository either: then the command stops, the check at the start says that
the hands are not tied, and nothing can be written there. A file of the folder that another hand changed is not
replaced: the command names it and stops. When a write fails, nothing half-written stays: take the cause away and run
the command again. A half-written file of an earlier version is taken away then, when its name and its text show that
the command wrote it.

The first line in the window must be `Hands tied: checked`. If another line stands there, or none, it is no meeting.
The check runs at every start, after a compaction too. It says `checked` only in the folder it checks. It compares the
folder with what the command would write now, names mods that could approve a refused call, and names each key of an
organisation's settings that leaves out or overrules what the folder sets. It lists every bullet under "Decisions
waiting" in `board/BOARD.md`; other text there it does not understand, and it says that such text is there. The meeting
may talk about the decisions and can close none.

`board` is the project's board folder. Where `records.path` in its `.claude/atrio.json` names another one, the page, the
reader for gaps and the check name that one. After a change of it run the command again: until then the check says that
the hands are not tied. A config that cannot be read, or records on another branch (`records.branch`), is no meeting:
the command writes nothing, and the check says why. The folder's hooks hold the place of the program that wrote them, so
after that program has moved, as into a project's `.claude/atrio/tools/`, the command runs again too.

**What the page asks for.** The folder's `CLAUDE.md` tells the CTO how such a talk goes. When the summary is of more
than one task, it is to name under "What" the objective, two to four key results that can be answered by yes or no, and
the definition of done; for a single task none of this is needed. **"Stop"** counts at once, but the window can send
nothing: the CTO asks the CEO to type it in one of the three role windows. These are words to the CTO; no program
checks a summary for them.

## What it holds

Two layers, each meant to hold the project unchanged alone:

1. **The folder's settings** take the tools away before the model sees them: shells, editing, messages, schedules,
   worktrees, skills, connectors. Writing outside the folder is blocked, and messages from other sessions are refused.
2. **The program,** asked at each call. It is a list of what is allowed; all else is refused, also a tool it does not
   know, a field it does not know and a call it cannot read. Every call of a session that is not in the meeting's
   folder is refused too. If the program cannot run, the call is refused.

| Allowed | Only |
|---|---|
| `Read`, `Grep`, `Glob` | no file of keys or logins, not the machine's page, no copy of the user's settings; see "Paths and searches" |
| `WebSearch`, `AskUserQuestion`, `ToolSearch` | a search's `mode` is `standard` or `extended`; a question brings no answer of its own |
| `WebFetch` | a public name; see "Web addresses" |
| `Write` | in `papers/`, by the real path after links, and not into a repository there: `.md`, `.txt`, `.csv`, `.svg`, `.html`, `.mmd` |
| `Agent` | the reader for gaps. It reads the project and the papers named `Executive summary ...`, plain files directly in `papers/`, and nothing else |
| `SubagentHandback` | by the reader only, with its one field `message`: in auto mode Claude Code has a helper hand back its report this way |

**One place, several names.** A place is judged as it was asked, after each link on its way, and where it really lies.
Closed under one of these names is closed; the reader's borders and `papers/` must hold under all of them. For a
`Grep` this goes for the folder and for each file below it. Claude Code's own folder and the machine's page are also
known by the folder's identity, whatever its name. A copy of a closed file is closed too: an ending such as `.bak`,
`.old` or `~`, a word after a hyphen, an underscore or a bracket, or a last word `copy` with or without a number changes
nothing (`.env-old`, `.env copy 2`).

**Paths and searches.** A path or a file pattern is refused whole when it holds a sign that cannot be seen (a control or
format sign, or any blank but one plain blank between two signs that can be seen), and a path also when it holds `..` or
a name that ends in a dot or a blank. A folder to search must be there. A `Grep` is refused when it can reach a closed
file in its folder; the refusal names the file, and a file pattern that passes when the program finds one. Without a
file pattern a `Grep` leaves `.git` out, so an ordinary repository can be searched; with one such as `*` it goes in, and
is refused. A file pattern is read as the names of files only when the whole of it has one strict form: one or more
parts, with one comma or one blank between two of them; a part is made of letters, digits, `_` `.` `*` `/` `-` and plain
groups such as `{ts,tsx}`, with no group inside another, and does not begin with `-`. Any other file pattern counts as
every file, whatever it holds (`!`, `#`, `?`, `[`, `\`, a lone brace, a comma at an end), because the search tool may
read it in another way. So a pattern with `!`, which is meant to take files away, is refused beside a closed file. A
`type` that the program does not know counts as every file too. Files that `.gitignore` names count as reached. A folder
below that this user may not open is passed over, and so is one that is gone; when a folder cannot be listed for any
other reason, the search is refused. `Glob` shows names only, never what is in a file: it is refused when its pattern
itself names a closed file. The words that a `Grep` looks for are free.

**Web addresses.** `WebFetch` takes `http` or `https` to a host of plain ASCII letters, digits, hyphens and dots. The
host has at least one dot, and its last part is letters only, or begins with `xn--`. No part begins or ends with a
hyphen. Refused are every number for a host, a login in the address, a port other than 80 for `http` and 443 for
`https`, a blank or a sign that cannot be seen anywhere in the address, and a host whose last part is `localhost`,
`localdomain`, `local`, `internal`, `intranet`, `lan`, `home`, `corp`, `private`, `arpa`, `test` or `invalid`.

What could change the folder, the rules, the mode, the tools or the session, and what closes it:

| Way | Closed by |
|---|---|
| `/cd` | the settings switch the command off (`Cd`); after a move that happens all the same, the program refuses every call for as long as it is asked |
| A worktree, plan mode, a schedule, a message, a skill, a workflow, a connector, a plugin offered by the model | the tool is taken away, and the program refuses it |
| The folder's settings, page, reader and mark | no tool that edits; `Write` reaches `papers/` only |
| The permission mode | both layers are meant to hold in every mode, also with all permissions given |
| An agent with more rights | only the reader for gaps starts, with no field for a folder, a mode or a model |
| Variables that load plugins or leave the rules out (`CLAUDE_CODE_PLUGIN_DIRS`, `CLAUDE_CODE_PLUGIN_SEED_DIR`, `CLAUDE_CODE_SIMPLE`, `CLAUDE_CODE_SAFE_MODE`) | the check at the start: no meeting |
| `/add-dir`, `/permissions`, `/config`, `/plugin`, `/hooks`, `/resume`, `/branch`, `/fork`, `/background`, `/teleport`, `/desktop`, `!` and other commands | nothing: only a person types them |

What the CEO types is the CEO's own and is not held; so no tool call and no word of the talk unties the window, but a
command the CEO types can. What follows from a meeting is done in another window.

**The word from a meeting.** Where the project asks for the CEO's final word (`docs/tasks.md`), the CTO records it
from this window's transcript, from their own window: `<python> -I tools/final_word.py directive <the summary's
file> --meeting` (`--folder` for another meeting folder, `--session` when more than one session showed the summary). The
summary is shown whole in this window's chat, between lines `---`, with a title `Executive summary: <name>` or a part
`Now what`. The CTO has not seen the talk, so the program prints what the CEO typed after the word. For a message that Claude
Code does not mark as `typed`, this folder's own `.claude/settings.json` must switch suggestions off
(`"promptSuggestionEnabled": false`). `open` does not write that line yet, and a line added by hand unties the window;
so until then a word typed in the VS Code panel's meeting window is refused, and so is one that waited in the terminal
while the role worked. One typed in the terminal while the window is idle is marked, and counts.

**The papers** lie in `papers/` on this computer only. No program copies them into a repository, and nobody backs
them up.

## What it cannot hold

- **The CEO's own hands.** A command the CEO types runs, and may load or change what the start has checked.
- **Reading.** The session can read what this user can read, and a web address it fetches is seen outside. Files of
  keys are closed by their names: a hurdle, no wall. A key in a file with another name can be read, and so can a key
  file that a link leads to, when it is asked for by a free name of its own. The folder's settings close most of these
  names once more, but not the copies, and only the program closes the meeting's notes to the reader. A public web
  name that leads to a local address, or a page that passes the call on to one, is not seen.
- **A mod** can approve some calls that a rule or the program refused. The check reads the installed plugins, those in
  the user's skills folder, those synced from an account, the variables above, and an organisation's settings in their
  files and in Windows' registry. **It does not see** what is given on the command line (`--plugin-dir`,
  `--plugin-url`, `--settings`, `--setting-sources`, `--agents`) or by a program that starts Claude Code, an
  organisation's profile on macOS, and what is loaded after the start.
- **Another hook** in the user's or an organisation's settings may change a call after the program has judged it. The
  check does not look for one.
- **The folder's settings,** when someone changes them from another window. The next start shows it.
- **The session's own record,** which Claude Code keeps on this computer as for each session.
- **The CTO's own window** is not tied. There it is a rule that a passing thought changes nothing.
- **History.** Without a shell the meeting cannot ask git.
