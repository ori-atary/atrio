# The meeting window

A window in which the CEO and the CTO think, one subject at a time, and in which nothing of the project can be
changed. A program holds that, not a promise. The rest of the team works on meanwhile: only this window is tied.

**Not yet proven live.** The program and its folder have tests, which feed the program by hand. What Claude Code
itself does with the folder is read from its docs (25 December 2026) and stands here as designed until a live run has
shown it.

## How to open it

    <python> -I tools/atrio_meeting.py open <project>

It writes a folder outside every repository, `~/atrio-meetings/<the project's name>`, or another place with
`--folder`. Open that folder as a window of its own, and trust it the first time. Run the command again after a
release: it renews the folder and never touches `papers/`.

The first line in the window must be `Hands tied: checked`. If another line stands there, or none, it is no meeting.
The check runs at every start, after a compaction too. It compares the folder with what the command would write now,
names installed mods that could approve a refused call, and lists the decisions that wait under "Decisions waiting" in
`board/BOARD.md`. The meeting may talk about them and can close none.

## What it holds

Two layers, each meant to hold the project unchanged alone:

1. **The folder's settings** take the tools away before the model sees them: shells, editing, messages, schedules,
   worktrees, skills, connectors. Writing outside the folder is blocked, and messages from other sessions are refused.
2. **The program,** asked at each call. It is a list of what is allowed; all else is refused, also a tool it does not
   know, a field it does not know and a call it cannot read. If it cannot run, the call is refused.

| Allowed | Only |
|---|---|
| `Read`, `Grep`, `Glob` | no file of keys or logins, and not the machine's page. A `Grep` over a folder that holds such a file is refused, unless its file pattern leaves the file out (`*.py`) |
| `WebSearch`, `WebFetch`, `AskUserQuestion`, `ToolSearch` | web addresses |
| `Write` | in `papers/`, by the real path after links: `.md`, `.txt`, `.csv`, `.svg`, `.html`, `.mmd` |
| `Agent` | the reader for gaps. It reads the project and the papers named `Executive summary ...`, and nothing else |

No key, setting or word unties the window. What follows from a meeting is done in another window.

**The papers** lie in `papers/` on this computer only. No program copies them into a repository, and nobody backs
them up.

## What it cannot hold

- **The CEO's own hands.** A command the CEO types runs.
- **Reading.** The session can read what this user can read, and a web address it fetches is seen outside. Files of
  keys are closed by their names: a hurdle, no wall. A key in a file with another name can be read.
- **An installed mod** can approve some calls that a rule or the program refused. The check names it, and then it is
  no meeting; it does not see a mod given on the command line or by an organisation's settings.
- **The folder's settings,** when someone changes them from another window. The next start shows it.
- **The session's own record,** which Claude Code keeps on this computer as for each session.
- **The CTO's own window** is not tied. There it is a rule that a passing thought changes nothing.
- **History.** Without a shell the meeting cannot ask git.
