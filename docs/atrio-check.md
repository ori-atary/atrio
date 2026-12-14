# The setup check: `atrio_check.py`

The check lives beside the guard, as one unit with it: the guard (`atrio_guard.py`), its paths module
(`atrio_paths.py`), the merge tool (`merge.py`) and the check. In this repository they are in `tools/`. In an
adopting project `/atrio` copies the four into `.claude/atrio/tools/` (`skills/atrio/atrio_adopt.py`, since
2026-12-14); so far that has run in a scratch project and in the tests' fixtures, and in no real project. Run it
from the copy:

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py [--before-arming | --print-hooks | --caps]

It prints one line per check, then one "Not checked" line, and exits 1 when any check fails (2 on a usage error). It
reads the project and writes nothing into it; its probe seat lives in a scratch folder. It never starts Claude Code
and never uses the network. `--caps` is a mode of another kind, with its own section below.

A line can hold a name that comes from the project. Where the output's encoding cannot write a character of it,
the line shows that character as its backslash escape, so the run goes on and two different names stay different
(since 2026-12-15; before it the run ended in a traceback, finding A14).

## Three modes, one canon

The hooks are checked by equality, not read for meaning: option B of `docs/consults/ceo-trio-20261211-2-29.md`,
ruled in `board/decisions/2026-12-12-guard-delivery-road.md`. The check holds the canonical hook text in one place,
and `/atrio` writes what the check prints.

| Mode | Passes (exit 0) when |
|---|---|
| `--print-hooks` | the config can be read (exit 2 when it cannot): it prints, as JSON, the guard path the canon names, the value of the settings file's `hooks` key, and each role skill's frontmatter `hooks` block |
| `--before-arming` | no PreToolUse hook is in `.claude/settings.json` and no role skill has one yet, and every other line is ok. This exit code is the gate: no hook is written without it |
| none (after arming) | the hooks equal the canon, and every other line is ok |

**The canon** names the guard in the check's own folder, when the check sits inside the project, and
`.claude/atrio/tools/atrio_guard.py` otherwise. So the same rule gives `.claude/atrio/tools/` in an adopting
project and `tools/` here, where it equals the hooks armed today:

- `.claude/settings.json`: `hooks.PreToolUse` is exactly one entry, matcher `*`, one command hook
  `"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/<copy>/atrio_guard.py" session || exit 2`, with `"shell": "bash"` and
  `"onFailure": "block"`. Compared as parsed JSON, so whitespace, key order and the file's other keys are free; a
  repeated key fails.
- each role skill (a key of `write_allowlist`) at `.claude/skills/<role>/SKILL.md`: its whole frontmatter is
  `name: <role>`, a folded `description: >`, and the canonical `hooks` block naming `role <role>` with the nine-name
  matcher. Compared as text after line endings, so any other key or line fails.
- no other skill under `.claude/skills/` and no agent under `.claude/agents/` has `hooks:` in its frontmatter: a
  role window runs those too.
- `disableAllHooks` is not true in `.claude/settings.json` or `.claude/settings.local.json`.

A hook that differs is reported as "a hook this check did not write: read it yourself", never as broken. The merge
tool reads hooks for its own job (finding the guard in a branch's settings); a test holds that its reader finds the
guard and its entry in the canonical commands.

## What a line shows

Each line ends in one of these words. The merge tool's probe (`merge.guard_probe_calls`, `merge.run_guard_call`)
makes the calls, and the check adds the refusals the standard counts on.

| Word | It means |
|---|---|
| present, absent | the file, the hook entry, the config entry or the ignore rule is there, or is not |
| starts | the guard script, run in a scratch folder as a hook runs it, answered a harmless call |
| answers as configured | the guard let through the calls the config allows, at its `session`, `subagent` and `role` entries |
| refused the probe | the guard refused a call the config forbids: a worker's governing write, a reviewer's write inside the repository, an unnamed type's CEO-gated write (each through the `session` entry, as the canonical hook runs it), a role's governing write, a call from a session that does not hold the seat |

The failing forms are "does not start", "did not answer as configured" and "did not refuse the probe".

The config lines also show that the merge tool's three keys parse (`integration_branch`, `required_check`,
`records`, `docs/merge-tool.md`), and, where the records live on another branch, that the worker's `no_push_to`
names that branch.

## What no line claims

- That a hook fires. The check reads the settings file and runs the script itself; the harness is not in the loop.
- That any window is guarded, or that a role skill's hook fires. That takes a typed role command and belongs to the
  role's first boot.
- That `ATRIO_PY` reaches a hook. The line shows the variable in the check's own environment, and whether it names
  the interpreter running the check.
- Hooks from outside the project's tracked files: the user's and managed settings, personal skills, plugins, a
  `--settings` flag.
- Anything about branch protection, or about a platform it did not run on.

It never prints "verified", "enforced", "active", "protected" or "secure". A pass means "installed". `/atrio` adds
"verified" only beside a live observation it names.

## The caps mode

`--caps` stands beside the hook checks and shares the file with them, nothing else (merged 2026-12-15, brief
`atrio-20261214-8`). STANDARD §13 rule 7 asks for a check that holds a cap at each role's boot. The mode holds the
two sizes the standard fixes, and no other: a role's state file, about 150 lines (§8), and the CEO's page, about
60 lines (§13 rule 6).

    "$ATRIO_PY" -I .claude/atrio/tools/atrio_check.py --caps

- **What it reads.** The board's folder: the path the config's `records` key names, else `board`. In it,
  `state/<name>.md` for each role of the config's `write_allowlist` (the last word of the role's name, so
  `<p>-cto` gives `cto`) and for any other `.md` file found in `state/`; and the page, `BOARD.md`.
- **What it prints.** One line per file: `ok` with the count and the cap; `WARN` when the file is over its cap;
  `--` when the file is not there, or the project has no board folder. Lines are counted by their newline bytes.
- **It warns and never blocks.** It exits 0 whatever it finds: a file over its cap, a config that cannot be read
  (the default folder is used, and no line says so), a failure inside the mode (one line, no traceback). Only a wrong command line
  exits 2. A role over its cap must still be able to boot and rewrite its file.
- **It needs no merge tool beside it,** runs no guard and writes nothing.

What it does not show:
- **That a role runs it.** A role skill that `/atrio` drafts calls it in its boot (the skill's mode B step 2, merged
  at `205d6db`), and says what a role does with a WARN: rewrite its own file, tell the owner of another. This
  repository's own role skills do not call it yet; they are governing files and wait for the CEO's next `/atrio`
  window. Either way, running the check is policy.
- **Anything about a file's content** or its headings.
- **A board kept on another branch.** The folder is looked for in the working tree only; where it is not there, the
  one line says so.
- **Any other size.** A role skill's length is not a cap the standard fixes, so it is not counted.

In this repository on 2026-12-15 it counts the three state files and says of the page "not found": the CEO's page
is not yet a file of this board.

The modes that print their own lines sit in one table in the check (`SIDE_MODES`), so a later mode, one that takes
an argument included, is one function and one entry.

## A known cost

A project with a PreToolUse hook of its own in its settings file (a secrets scanner, say) fails the settings line:
the canon allows exactly one entry. How a project's own hooks sit beside the guard's is not decided here.

Tests: `tools/test_atrio_check.py`.
