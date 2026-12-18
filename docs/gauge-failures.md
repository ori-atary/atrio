# The gauge: capacity and failures

`skills/compaction-roleopt/roleopt_gauge.py` watches the context of a role window. The design record is
`docs/consults/ceo-trio-20261211-2-2.md` §1 to §3. This page says what the code does.

## The lines, by the rule

Since `7fe93ef` (brief `atrio-20261216-2`, the gauge lane; the rule is consult `atrio-20261217-6`, accepted by the CEO
in `board/decisions/2026-12-17-compaction-rule-accepted.md`), the gauge places three lines in tokens:
- **The compaction, C:** the setting less a fixed gap of 34,000 (`GAP_DEFAULT`).
  - The setting is `CLAUDE_CODE_AUTO_COMPACT_WINDOW` when set, clamped to between 100,000 and the window. Else it is
    the profile's `autocompact`, and else `compacts_at` percent of the window.
  - With only a percent known, the setting is that percent, so the lines sit earlier than the rule's, which is safe.
  - The settings files are not read.
- **The hand-over:** the earlier of 60 % of the window and C - M, with M at 14,600.
- **The warning:** the earlier of 55 % of the window and the hand-over - S, with S at 50,000.
- A percent rounds down.

**The gap is fixed, and is not learned** in v2.7 (the CTO's ruling `atrio-20261216-2/cto/16`). Learning the real gap
from each compaction is backlog item 101, because the harness writes a compaction's record after the SessionStart
hook (`docs/harness-facts.md`). 34,000 is the largest measured for a window launched with a setting. Where C - M
binds, M covers a real gap up to about 37.4k, and the largest measured with a setting is 37k (consult `-17-6`, its
forward lines).

**The floor** is the smallest window that leaves the boot (112,000) and one step S before the warning, two before
the hand-over, and the boot, M and two steps before the compaction: 353,334 tokens. Under it the gauge says once,
"this window ... is below the floor", and work goes on. `status` shows "BELOW THE FLOOR".

**The drain:** in the TL's window, the warning carries the drain line. So does the hand-over line, when one reading
jumps past the warning. The line asks the TL to start no new sub-agent, to ask each running one by its id to finish
its phase, push and end its turn, never to stop one, and to hand over when all have ended, at the hand-over line, or
after 40 minutes. The 40 minutes stay under the shortest idle compaction measured, 55.2 minutes.

**Sub-agents:** a hook call that carries an `agent_id` gets no line.

**This repository's live lines** at the merge: warning 529,950, hand-over 579,950 and compaction 594,550. They are
from the legacy numbers, 967,000 at 65 %.

## Capacity: the denominator

The gauge's percentage is `used tokens * 100 / context window`.

- **Used tokens:** input, cache-read and cache-creation tokens of the newest main-thread reply, the three counts the
  harness sums as `total_input_tokens`.
- **Context window:** the `context_window` of the window's seat in the installation profile. It is the model's own
  window, `context_window_size` in the harness. A setting of 650,000 is 65 % of a 1,000,000 window; from v2.7 the setting that
  `/compaction-roleopt` gives is that plus the 34,000 gap, 684,000 for such a window.
- **It is not the status line's `used_percentage`.** Since Claude Code 2.1.336 that number is a percentage of the
  auto-compact window, so it reads higher than the gauge at the same moment. Neither is wrong.
- A hook's input carries no context size, so the gauge cannot read the window itself. The profile is the only source.

### The profile block

The profile is `atrio/LOCAL.md` under the Claude Code config folder: `CLAUDE_CONFIG_DIR` when set, else
`~/.claude`. One function in the gauge resolves it. The gauge takes the first fenced `json` block under the heading
`Values the tools read` (any heading level; the next heading of that level or above ends the section):

```json
{"seats": {"tl": {"context_window": 1000000, "autocompact": 650000}}}
```

The seat is the part of the role key after its last `-` (`cto`, `architect`, `tl`; `docs/seat-files.md`). A named
TL seat such as `tl-backend` reads the `tl` entry: the block is keyed by the kind of seat, not by the seat's name.

- `context_window`: a positive integer. A missing key, or a placeholder string such as
  `<tokens, set after a live run>` (starts with `<`, ends with `>`), means not set: the project's own numbers apply,
  silently, and `status` shows "profile value not set". Any other value is a fault.
- `autocompact` (optional): a positive integer not above the window. The compaction point is
  `autocompact * 100 / context_window` percent. Without it the project's `compacts_at` (default 65) applies.
- The 55 and 60 % defaults are not in the profile; they are the standard's. Since `7fe93ef` every line is a token
  count placed by the rule (below, "The lines, by the rule").
- **A second reader:** since `e212cc8` the guard reads the same block, for its `forbidden_commands` entry
  (`docs/atrio-guard.md`, "The installation profile the guard reads"). The gauge ignores keys it does not know. A
  block that does not parse is a fault here when the gauge expects it, and for the guard it refuses every shell
  call in every armed project on the machine until the CEO mends the file.

### The legacy road

When the profile gives no value for the window, the gauge uses the project's `roleopt.json` as before:
`usable_tokens` (default 967000) and `compacts_at` (default 65). This holds when the profile file is missing, has no
values block, or the role key names no seat. Status calls this source `legacy`. The reference numbers are unchanged. The lines are
placed by the rule since `7fe93ef` (below).

A missing profile, a missing block or a broken block is a fault (below) when one is expected:

- the heading is present but the block is unreadable, or the block has no valid values for the seat: always a fault;
- the profile or its block is absent: a fault only when the project has no `usable_tokens` of its own, because such a
  project relies on the profile.

In every fault the gauge goes on with the legacy numbers and says so.

## The cycle's states and the event log

Since `357814f` (brief `atrio-20261216-2`, backlog item 114; the design is `docs/consults/atrio-20261218-1.md`, part 1)
the gauge keeps the hand-over cycle as one explicit state and writes down every step of it. In this version the
states record and block nothing: the gates come in a later lane.

- **Six states,** one field in the session's state: working, warned, at the line, handed off, compacting, booting.
- **The event log** is `<session id>.events.jsonl` in the gauge's state folder, beside the session's state file.
  Each change of state, each reading that crosses a line and each compaction is one JSON line. Lines are appended
  and never rewritten. Each line carries the session's id and its transcript's path, and a field for the state
  file's write time, which stays empty until the gates give the gauge that file's path.
- **A resume** goes to booting from any state. It compacts nothing, so the state it left is kept and the boot ends
  there: a warning, the line or a hand-over survives a resume. A boot after a compaction ends in working.
- **A compaction that did not happen:** a tool call seen while the state is compacting means it did not, and the
  state goes back to the one it left.
- **`booted`,** run in the role's shell at the end of its boot, ends the boot. It is refused in a window that holds
  no role. No role skill runs it yet: until the boot gate exists, the first reading over the warning while booting
  ends the boot by itself, logged as "boot implied".
- **A compaction's kind,** idle or at the line, is decided by the pre-compact hook: idle when the newest prompt or
  post-tool hook is 30 minutes old or more (the idle compactions measured came 54 minutes after the last request,
  `docs/harness-facts.md`).
- **`check`** reads one session's event log and its transcript, and prints the marks of its last cycle. It reads
  one cycle, from a boot to the next, of either kind. A log that starts in the middle of a cycle is "incomplete",
  never a failure. While the boot gate is off, a boot with no `booted` is a note, "boot not confirmed". It takes
  the kind from the transcript's own compaction record where there is one, and says so when the hook's differs. It
  changes nothing and always exits 0.
- **`status`** shows the state.

**Named limits.** The log is outside every repository, so a role's shell can change it: it stops drift, not an
attack. It records what the hooks saw; a window whose hooks did not run has no log.

## The board note

Since `0fe9553` the gauge also runs the project's board check (`atrio_check.py --board`, `docs/atrio-check.md`) and puts
its lines into the role's context, so that a stale record is seen without anyone remembering to look.

- **When:** at a role's boot (its role command, and after a compaction or a resume), and at a prompt when the last
  look is more than 30 minutes old.
- **What it shows:** up to five `STALE` lines, each with its owner, then a count of the rest, then one line that
  counts the warnings. The warning count is read from the check's closing line. A line longer than 220 characters
  is cut.
- **It never fails a hook.** With no check in the project, a check that fails, or one that takes more than five
  seconds, the gauge says nothing about the board and goes on.

## Failure channels

The gauge only watches. It fails open and says so. An authority guard fails closed; the gauge is not one, and every
line it writes says that.

1. **A fault the gauge catches: one line in the window.** The line says context monitoring failed, why, that work
   continues, and that this is the gauge and not an authority guard. It comes once per fault per session (the state
   remembers it; a fault that clears and returns is said again). When the state itself cannot be written (its
   folder cannot be made, or its lock is busy), nothing can remember the fault, so the line comes at each hook run.
   It never comes in `pre-compact` mode, whose stdout becomes the summary's instructions: there the fault goes to
   the state only. A window that is not a role hears nothing. Input that is not JSON stays silent.
   - **A failed seat claim is not on this channel.** Its line comes each time the role command is typed, it is not
     kept in the state, and `status` does not show it. The seat files are an authority matter: `docs/seat-files.md`.
2. **A gauge that cannot run: the harness's notice.** The hook command ends in `|| exit 1`, and a missing interpreter
   exits 1 with a line on stderr. A hook that fails with a code other than 2 does not block; the harness shows the
   user its hook-failed notice (Claude Code docs, hooks reference, "Exit code output"; `docs/harness-facts.md`). The
   gauge never exits 2: an exit 2 from `UserPromptSubmit` rejects the prompt, and Python itself exits 2 when the
   script file is missing, hence the `|| exit 1`. The model does not see this notice.
3. **`status`: the health line.** Run from the role's own shell:

   ```
   <python> roleopt_gauge.py status [<first 8 of the session id>]
   ```

   It reads `CLAUDE_CODE_SESSION_ID`; where that variable is not set, it finds the session by the 8 characters
   given. It prints one line and exits 1 when unhealthy: the session and its role, the hook modes that have run and
   when, the last reading and its age, the capacity and its source (`profile` or `legacy`), the last fault. It is
   unhealthy when it finds no session, when no hook has run for the session, when no prompt hook has run (the hooks
   are not installed), or when a fault is unresolved. It reads the per-session state in `roleopt-state` under the config folder
   (`ROLEOPT_STATE_DIR` when set, else `CLAUDE_CONFIG_DIR`, else `~/.claude`), not a file in the repository.

Projects keep their old hook command (`2>/dev/null || true`) until `/compaction-roleopt` runs there again; it still
works, but channel 2 is silent under it.
