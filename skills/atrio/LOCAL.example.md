# ATRIO installation profile (example)

This is the public example of the installation profile. `install.py` copies it to `atrio/LOCAL.md` in your Claude
Code config folder (`~/.claude`, or the folder `CLAUDE_CONFIG_DIR` names) when you have none, and fills in the
interpreter you ran it with. It never edits a profile that exists. The real profile is private: keep it out of every
repository.

Everything marked `<...>` is a placeholder for you to replace. The skills (`/atrio`, `/compaction-roleopt`) read the
prose of this file before they act. The `json` block under "Values the tools read" is read today by two tools: the context
gauge (the `seats` values) and the trio's guard (the `forbidden_commands` list). The installer checks it too.

## Owner

Who you are and how you want to be told things: your name, your language, how short or plain the reports should be.
The roles read this to write for you.

## Machine rules

Rules every command and every sub-agent on this machine must obey. Examples of what belongs here:
- which Python interpreter to use, and which never to use (for example a launcher that hangs on this machine);
- an environment variable every test run needs;
- resources that parallel work must not share.

The roles copy these rules into every sub-agent brief.

## Values the tools read

The tools that use values (the context gauge, which reads `seats`, and the trio's guard, which reads
`forbidden_commands`) read the one `json`
block under this heading, and nothing else in this file. Keep the heading as it is.
Keep the block valid JSON: no comments, no trailing commas.

- `python`: the full path of the interpreter every hook command uses. The installer fills it in with the interpreter
  that ran it, as a native path: on Windows a drive path with its backslashes escaped in the JSON, as the installer writes
  it. Commands that run it quote the path, so spaces in it are fine.
- `seats`: one entry per seat of the trio.
  - `model` is the model id for that seat. Its context window must lie above the seat's auto-compact setting, and
    the setting is at least 293,000 tokens (a project's `docs/gauge.md`); the reference runs use a 1,000,000-token
    window on Claude Code 2.1.340 or later, the lowest version the harness facts were verified on. Nothing else is
    claimed.
  - `context_window` is that model's context window in tokens, and `autocompact` is the auto-compact setting: the
    effective range plus the hand-over room, the reserve and the harness gap (`docs/gauge.md`), so Claude Code compacts
    the window one harness gap under it. It goes into the launch line as `--autocompact`. **The example gives working
    defaults:** `context_window` 1,000,000, the reference window, and `autocompact` 400,000, the setting the reference
    runs use, for every seat. Both are numbers, so the gauge and the launch lines read them as they stand. Change
    them to your own model's window and your own confirmed setting when they differ: the window must lie above the
    setting, and the setting is at least 293,000 tokens.
- `forbidden_commands` (optional): the command forms this machine forbids. The trio's guard refuses a Bash or
  PowerShell call that runs one, for every role and every sub-agent. It is a list of forms, each an object with:
  - `program`: a list of program words. A word is a bare name (`python`: it matches only when the command types the
    bare name, in any case, with or without `.exe`, never as the last part of a path), a full path (either slash, or
    the Git Bash `/c/...` form; with or without `.exe`), or a variable the command may start the program through
    (`$PY`, `${PY}`, `$env:PY`).
  - `script` (optional): a word that must be the program's script argument for the form to match, read with Python's
    option grammar (the first word after the options; `-c` and `-m` leave none). `"-"` is the program read from
    stdin, and it also matches the program given no program at all (no script, no `-c` or `-m`, and no `-V`, `-h`
    or their long forms), which reads stdin too. Without `script`, every run of the program matches.

  Leave the key out, or give `[]`, and nothing is refused.
  The two forms in the block below are placeholders: they are well-formed and match no program you would run, so
  they refuse nothing until you replace them with your own. A malformed entry, or a block that does not parse, makes
  the guard refuse every shell call until you mend this file, in any editor.

```json
{
  "python": "<full path of the interpreter>",
  "seats": {
    "cto":       {"model": "<model id>", "context_window": 1000000, "autocompact": 400000},
    "architect": {"model": "<model id>", "context_window": 1000000, "autocompact": 400000},
    "tl":        {"model": "<model id>", "context_window": 1000000, "autocompact": 400000}
  },
  "forbidden_commands": [
    {"program": ["<a launcher this machine must never run>"]},
    {"program": ["<the interpreter's full path, as in python above>", "<a variable that may hold it, such as $PY>"], "script": "-"}
  ]
}
```

## Models of the agents

The models of the agents that the roles start. `/atrio` reads them when it writes a project's `roles.json`, and the
Team Lead reads the second reader's here before a risky task is read.

- worker: `<model id>`
- reviewer: `<model id>`
- second reader, another model of at least equal strength where you have one: `<model id>`
- helper, an economical one: `<model id>`

## Launch lines

Each seat's window is launched with its model and compaction value from the block above, then the role's command:

```text
claude --model <model id> --effort <effort> --autocompact <autocompact>
```

then `/<project>-cto`, `/<project>-architect` or `/<project>-tl`. Launch the three windows in the same permission
mode. Each line also names its seat's effort, `--effort <effort>`: `high` for the Architect; the reference runs use
`medium` for the CTO and the TL.

### The model and the effort of an `/atrio` window

Open an `/atrio` window on the most capable model tier you can keep for the whole sitting, at high effort. The
window can change governing files and the skills of a machine, and a sitting that ends halfway is the main risk: a
tier whose usage limit could end the sitting early is the wrong pick, even when it is stronger. Name the tier here and
take its model id from your own seat entries above. This file never names a model. For Codex, ATRIO does not run
there yet: until it does, no setting is given.

## The cost record

The session transcripts are the organisation's only cost record, and the harness deletes them after 30 days unless
`cleanupPeriodDays` is raised in your Claude Code settings.

## Measured prices and verified behaviour

Notes from your own runs: what a run cost, which harness behaviours you have checked on this machine and when. Leave
this empty until you have measured something.
