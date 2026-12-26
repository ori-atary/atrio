"""Compaction role optimisation: the in-place hand-over cycle for a project's role windows.

One Claude Code hook script for UserPromptSubmit, PostToolUse, PreCompact, SessionStart, Stop and PreToolUse (the
agent and read tools only), shared by every project on the machine. A project opts in with .claude/roleopt.json:

    {"autocompact": 400000,
     "roles": {"<project>-tl": {"oldtonew": "<project>-tl-oldtonew"}, ...}}

A window whose first typed word is /<role> is that role. At the short-step line it is told to start
no long step, and the TL to drain its sub-agents. At the hand-over line it is told to run /<oldtonew> in place, which ends with this script's
`handed-off` command. The window was launched with its auto-compact setting (`claude --autocompact <tokens>`), so
Claude Code compacts it soon after, at the compaction point a harness gap under the setting (measured about 32k-34k
tokens; docs/harness-facts.md). PreCompact then asks
for a pointer-only summary, and SessionStart(compact) tells it to boot again as /<role> from its
newest hand-over. SessionStart(resume) gives a resumed window the same order, since a resume drops the
role skill's hooks; the line names the seat the window holds. Windows that are not a role hear nothing.

    <python> roleopt_gauge.py prompt | post-tool | pre-compact [--may-hold] | session-start | stop | pre-tool
                                                                                   (hook; stdin JSON)
A typed seat role command (key ending in -cto, -architect or -tl) also claims the seat file; see
docs/seat-files.md.

    <python> roleopt_gauge.py handed-off <first 8 of the session id> [--retire]  (the role's shell)

    <python> roleopt_gauge.py status [<first 8 of the session id>]   (the role's shell; exit 1 = unhealthy)

    <python> roleopt_gauge.py seats [<first 8 of the session id>]   (the role's shell: this window's seat and every seat file)

    <python> roleopt_gauge.py stable-copy   (/compaction-roleopt, on a plugin install: copies this file to
                                             <config>/atrio/gauge/roleopt_gauge.py and prints that path, which the
                                             hooks then name, since a plugin's own folder moves on every update)

    <python> roleopt_gauge.py booted <first 8 of the session id>   (the role's shell, at the end of its boot)
`booted` ends the boot: booting goes to the state a resume left, else to working. It is refused in a window that holds
no role.

The gates of this version (brief atrio-20261216-2, Lane Gates; consult atrio-20261218-1, part 1), each switched on by
a key of the role in .claude/roleopt.json; with no key a role behaves as before:
- `state_file` (a path from the project folder; default none): gate 3, `handed-off`, the one door into the handed-off
  state, refuses a state file that is missing, written before the warning, without the template's headings
  (`state_headings`, default STATE_HEADINGS), far over its cap (`state_cap_lines`, default 150) or not committed. Each
  refusal is logged and says what to do. The session-start hook also gives the file's head (below).
  `{seat}` in the path is the window's own seat (seat_spec), so that named TL seats each have their own file.
  The same key switches on gates 1, 2, 4 and 5 and the step limit's measure (Lane Gates, phase 2):
  - gate 1, the Stop hook: a turn does not end while the state file is older than the turn's newest record (a sent
    message, a spawn, a write of a project file, or a commit of this seat's made in a shell, each noted by the
    post-tool hook); one block for each record, and
    none while `stop_hook_active`. A later stop with that record still newer than the state file lets the turn end
    and is logged as `gate miss`, which `check` shows. A stop that ends the turn closes its records.
    With `"words": "2.10"` at the top of .claude/roleopt.json (any other value counts as absent) gate 1 asks for
    something else (ticket T-5; gate1_words): a turn does not end while a file this role wrote with a file tool is
    not committed, and the state file is asked for only above STATE_ASKED_OVER tokens, after a commit of the role's own.
    The same key changes the hand-over and the boot (ticket T-7): the hand-over line names the state file and its
    headings, which are then the five of STATE_HEADINGS_210 (gate 3 still takes a file with all of STATE_HEADINGS);
    the drain asks a sub-agent for a commit, not for a push; and gate 6 asks for no check-in.
  - gate 2, the pre-compact hook run with --may-hold: an automatic compaction during a turn, past the short-step line
    and before `handed-off`, is held (exit HOLD_EXIT, which the entry maps to the harness's exit 2) at most
    GATE2_HOLDS times; then each try of that cycle is let through and logged as `gate miss`, until the count clears
    where the cycle moves on (the compaction's session-start, or `handed-off`). An idle compaction is never held: its
    event says whether the state file was older than the newest record, and the re-boot line says so.
  - gate 4, the pre-tool hook on the agent tool: from the short-step line to `handed-off`, no spawn for a TL (the
    drain), and none for another seat while the state file is older than the short-step line.
  - gate 5, the pre-tool hook on the read tool: between the short-step line and the hand-over line, a Read larger
    than the room left before the hand-over line is refused, except of the state file. It reads the transcript itself
    and acts on the size, not on the cycle's state (gate_size).
    While booting with the boot gate on, gates 2 and 4 take the line the reading has crossed (gate_cycle), so a
    role that never runs `booted` is still held at them and at gate 5; its state stays `booting`.
  - the step limit, after the fact: past the short-step line, the context added since the last record (a sent
    message, or a commit or push in the git logs after a shell call) over S_TOKENS is logged as `step over` and said
    once a step. `check` shows it.
- `boot_gate` (true or false; default false): gate 6, `booted` refuses to end a boot until the records show it: the
  seat file names this session, and the log, since the boot began, holds a Read of the state file to its end from the
  line the session-start hook named, and a Read of the installation profile where that file exists. The check-in
  (messages to as many recipients as the project has other roles) is asked for once: the first `booted` of a boot
  with fewer is refused, naming the count; a later one passes and its line carries the count, which `check` shows
  as a note (consult atrio-20261218-1, forward line atrio-20261218-1/architect/7). An event log that cannot answer
  for the boot (missing, unwritable, failed during the boot, or with no start of it) is the gate's fault: said once,
  and `booted` passes with `checks: fault`. The post-tool hook logs those calls while booting. No boot is implied
  while it is on. While booting with it on, gate 1 holds the turn's end once for each boot, and gate 4 every spawn
  until `booted` passes.
- `front_page` (a path; default none): the CTO's seat is given that page's "Next for the CEO" at its re-boot.
The session-start hook's text after a compaction or a resume stays within TEXT_MAX characters, in this order: the boot
line, "Next for the CEO", the head of the state file cut at a line's end, the board note (dropped first). Its sizes go
into the log. Every gate fails open: a fault inside one is logged, said once, and lets the call through. A refusal of
the Stop and pre-tool hooks is their JSON decision; a fault line they cannot carry is said by the next prompt or
post-tool hook.

How each hook entry blocks, and why a fault never does (the rule /compaction-roleopt's setup writes; HOOK_ENTRIES):
- UserPromptSubmit, PostToolUse, SessionStart, Stop and the three PreToolUse entries: the command ends `|| exit 1`. The
  gauge exits 0 always; Stop blocks by its JSON `{"decision": "block", "reason": ...}` and PreToolUse refuses by its
  JSON `permissionDecision: "deny"`, both on stdout with exit 0, so `|| exit 1` passes them through. A gauge that
  cannot run exits 1 (never 2), a non-blocking error: the harness says so and the work goes on.
- PreCompact: the command runs `pre-compact --may-hold` and ends `c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1`.
  Only the gauge's own hold (exit HOLD_EXIT, 75) becomes the harness's block (exit 2); Python's own exit 2 (a script
  it cannot open), an aborted interpreter's 3 and every other failure become 1, so a fault never holds a compaction.

    <python> roleopt_gauge.py hooks [<project folder>]   (/compaction-roleopt's verify; exit 1 = an entry to fix)
It lists the hook entries the gauge needs (HOOK_ENTRIES) in the project's settings files, and what is wrong with each.

    <python> roleopt_gauge.py check [<first 8 of the session id> | <seat>]   (read-only; always exits 0)
It prints the marks of the session's last cycle from its event log (below).

The cycle's states and its event log (brief atrio-20261216-2, Lane Log; consult atrio-20261218-1, part 1): the
session's state holds one field, `cycle`, changed only by set_cycle(): working, warned, at the line, handed off,
compacting, booting. Each change, each reading that crosses a line and each compaction is one JSON line, appended to
<state folder>/<session id>.events.jsonl and never rewritten, as is each gate's refusal or fault and each boot step
gate 6 sees. The states record; gates 3 and 6 hold their two doors (handed off, and the end of a boot).
Any state goes to booting on a resume, which compacts nothing: the state it left is kept (`resume_from`) and the boot
ends in it, so a warning, the line or a hand-over survive a resume. A boot after a compaction ends in working. While
gate 6 is off, the first reading over the warning in booting ends the boot by itself (`boot implied`). A post-tool
hook in compacting means that compaction did not happen (`no compaction`): the state goes back to the one it left
(`compact_from`).

The setting: the auto-compact setting of the window's seat, in tokens, read from the installation profile
(docs/gauge-failures.md). Where the profile gives the seat none, the project's own `autocompact` applies. The old
keys `usable_tokens` and `compacts_at` are read for one release where neither gives one: the setting they imply is
`compacts_at` % of the window, the profile's window when it gives one, else `usable_tokens`. `status` then says to
write `autocompact`. A role's old `hand_off_at` places no line: for one release it is still checked, and noted.

The board's records (brief atrio-20261216-2, Lane Records): with a role's boot line (the typed `/<role>`, and the
re-boot after a compaction or a resume) and again at most every 30 minutes on a prompt, the gauge runs the project's
`atrio_check.py --board` and prints each stale record it reports, with its owner, one line each, at most five. It
adds a line and nothing else: a check that is absent, slow or broken adds nothing and never fails the hook.

A tool hook can start before its own call's entry is in the transcript, so the newest reading there is then one
request old. Both tool hooks tell this by the call's id (look). Gate 5 then judges on an estimate and never waits.
The post-tool hook waits, at most ENTRY_WAIT_S and before the state lock, only when the estimate has crossed a line
not yet said and the old reading has not (await_entry); when the time runs out it keeps the old reading, logs
`reading late` and says no line from the estimate. A refused call has no post-tool hook, so once gate 4 or 5 has
refused, the pre-tool hook waits the same way, from ESTIMATE_LOW under a line on, and the refusal carries a line that
a real reading crosses (refused_line). The estimate rests only on a tail that reaches back past the
newest reply; where even the largest tail does not, every byte left unread is counted, so it errs high (_look). A fault
in this reading falls back to the earlier one and logs one `reading fault` for the call.

A hook run never gets in the way (monitoring fails open) and never goes quiet about it: a fault the
gauge catches adds one line of context to the window and is kept in the session's state, and a gauge
that cannot run exits 1 so that the harness shows its own notice. It never exits 2, which would reject
the prompt. Monitoring only: an authority guard fails closed, this does not.

The lines are token counts placed down from the setting by the context plan (see M_TOKENS below),
with no percent: the compaction point is the setting less the harness gap; the hand-over line is the compaction point
less the reserve and the hand-over room; the short-step line is the hand-over line less the step limit.
CLAUDE_CODE_AUTO_COMPACT_WINDOW beats every file's setting. The settings files are not read. Learning the real gap
from each compaction is backlog item 101, not in v2.7.

PostToolUse must run synchronously (no "async"): an async line reaches the session a turn late, so a
line read just before a compaction would land just after it and start a needless hand-over
(seen in the 2026-12-10 end-to-end run).
"""
from __future__ import annotations

import contextlib
import datetime
import fnmatch
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
from collections.abc import Iterable
from typing import Any, cast

Json = dict[str, Any]
SELF = os.path.abspath(__file__).replace(os.sep, '/')
EXE = sys.executable.replace(os.sep, '/')
USAGE_KEYS = ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')
EVENT = {'prompt': 'UserPromptSubmit', 'post-tool': 'PostToolUse', 'session-start': 'SessionStart', 'stop': 'Stop',
         'pre-tool': 'PreToolUse'}
TAILS = (256 * 1024, 4 * 1024 * 1024)  # most readings sit near the end: keep the sync hook fast
# The harness writes a reply to the transcript only when the whole reply is complete, so a hook can start before its
# own call's entry is there (consult atrio-20261219-1). The post-tool hook then waits for it, only near a line: at
# most ENTRY_WAIT_S in all, looking again every ENTRY_LOOK_S.
ENTRY_WAIT_S = 1.0
ENTRY_LOOK_S = 0.05
# After a refusal the pre-tool hook waits the same way, and from this many tokens under a line too: an estimate can be
# too low, by 5,100 tokens at the worst of 12,604 measured pairs (docs/gauge-failures.md, "How good it is"), rounded
# up. Further under a line it does not wait, so that an ordinary refusal costs no wait.
ESTIMATE_LOW = 6_000
CLOCK, PAUSE = time.monotonic, time.sleep  # the wait's own, so that a test never really waits
NO_CALL_ID = 'a call with no id'  # what gate 5 looks for then: no entry holds it, so its size is an estimate
READING_FAULTS_KEPT = 32  # the calls whose reading fault is logged: a call's two hooks log it once
# An image is billed by its pixels, so the length of its base64 says nothing. The largest one image costs is 4,784
# tokens (the vendor's vision documentation, its high-resolution limit): rounded up.
IMAGE_TOKENS = 5_000
# Attachment entries that record something and add nothing to the context. A hook_success adds its `content` only.
UNSENT = ('prompt_snapshot', 'thinking_drop', 'credential_org', 'command_permissions', 'deferred_tools_record')
STALE_LOCK_S = 30.0
SEAT_NAME = re.compile(r'(cto|architect|tl|tl-[a-z][a-z0-9]{0,15})')
REPLACED_MAX = 16
CLAIM_WAIT_S = 2.0  # bounded wait for a seat lock; the hook's own timeout is far longer
REPLACE_TRIES = 20
PROFILE_HEADING = 'Values the tools read'
# The old keys' defaults (`usable_tokens`, `compacts_at`), read for one release where no `autocompact` is given.
LEGACY_USABLE = 967_000
LEGACY_COMPACTS_AT = 65
OLD_KEYS_NOTE = ('the setting comes from the old keys usable_tokens and compacts_at (or their built-in defaults), '
                 'read for this release only: write it as "autocompact" in .claude/roleopt.json')
HAND_OFF_AT_NOTE = 'hand_off_at places no line now: the lines come from the auto-compact setting; delete it'
SETTING_SOURCE = {'profile': 'profile', 'project': 'the project autocompact', 'legacy': 'the old keys',
                  'env': 'the environment variable CLAUDE_CODE_AUTO_COMPACT_WINDOW'}  # in `status`
WHY_MAX = 200

# The context plan (consult atrio-20261218-3, part 2, in the names the CEO picked from consult
# atrio-20261218-4, part 4). Every line is placed down from the auto-compact setting, in tokens:
#   the compaction point = the setting - the harness gap (GAP_DEFAULT);
#   the hand-over line   = the compaction point - the reserve (RESERVE_TOKENS) - the hand-over room (M_TOKENS);
#   the short-step line  = the hand-over line - the step limit (S_TOKENS).
# The values are the same in every project and every model until values per model are measured.
M_TOKENS = 16_000   # the hand-over room, an allowance: 1.3 x the average of 10 hand-overs (9.6k), never below the
#                     largest measured (15.7k)
S_TOKENS = 50_000   # the step limit, a limit: p99 of 1117 steps of the three roles (46.0k), rounded up to the next 5k
#                     (board/briefs/atrio-20261216-2/lanes.md, "M and S under the Architect's definitions")
RESERVE_TOKENS = 20_000  # the reserve, chosen: never planned for; a hand-over that uses it is a finding
# The harness gap: where Claude Code compacts below its setting, always this gap. The Architect's ruling (consult
# atrio-20261217-6, the forward line after the gauge lane's second review): 34,000, the largest setting-less-count
# measured in role windows (docs/harness-facts.md), rounded up. Learning the real gap is not in v2.7.
GAP_DEFAULT = 34_000
# The environment value is clamped: at least this many tokens, at most the window.
ENV_FLOOR = 100_000
BOOT_TOKENS = 123_000  # the boot load, a load: 1.3 x the average of 29 boots after a compaction (94.5k)
# The floor: the working room holds two step limits, one before the short-step line and one past it. So the effective
# range (zero to the hand-over line) is at least the boot load plus two step limits, and the auto-compact setting at
# least that plus the hand-over room, the reserve and the harness gap.
FLOOR_RANGE = BOOT_TOKENS + 2 * S_TOKENS                            # 223,000
FLOOR_SETTING = FLOOR_RANGE + M_TOKENS + RESERVE_TOKENS + GAP_DEFAULT  # 293,000
# Past the hand-over line the order is said at every prompt, and on a tool call again after this much growth.
AGAIN_TOKENS = 10_000
# The TL's drain must end before an idle compaction can come: the shortest one measured came 55.2 minutes after the
# last request (lanes.md, same section). The Architect's ruling: 40 in the standard and here, 15 minutes under it.
DRAIN_MINUTES = 40
BOARD_CHECKS = ('.claude/atrio/tools/atrio_check.py', 'tools/atrio_check.py')  # an adopting project's copy, then this repository's
BOARD_EVERY_S = 1800   # on a prompt that is not the boot: the board is looked at again after this long
# The check's own git calls may each take 30 s, but the hook that runs the gauge is killed by the harness at 15 s, and
# then the gauge's core line is lost with it. The check's normal run is about half a second, so 5 s is generous, and
# a slow one is dropped (no note) long before the hook is at risk.
BOARD_TIMEOUT_S = 5
BOARD_LINES = 5        # stale records printed; the rest are counted
BOARD_LINE_MAX = 220   # characters of one record's line
AUTO_COMPACT_ENV = 'CLAUDE_CODE_AUTO_COMPACT_WINDOW'
# The TL's drain (consult atrio-20261217-6, part 6, the middle road): said with the warning, or with the hand-over
# line when one reading jumps past the warning.
DRAIN = ('Drain your sub-agents now: start no new sub-agent; send each running one, by its id, '
         'one line: finish your current phase, push, put your report in your last commit message, '
         'and end your turn. Never stop one from your side, since a stopped sub-agent cannot be '
         'resumed. Hand over when all have ended, or at the hand-over line, or '
         f'{DRAIN_MINUTES} minutes after this warning, whichever comes first. Write each '
         "sub-agent's id, branch and phase in your state file: ids, not names.")
DRAIN_210 = DRAIN.replace('phase, push, put', 'phase, commit, put')  # with the words of 2.10 (WORDS_KEY)
# The cycle's states, and the changes the consult's table lists (atrio-20261218-1, part 1). Any state may go to
# compacting. A change the table does not list is logged as `unexpected`, and the state still follows.
CYCLE = ('working', 'warned', 'at the line', 'handed off', 'compacting', 'booting')
ALLOWED = {('working', 'warned'), ('warned', 'at the line'), ('warned', 'handed off'), ('at the line', 'handed off'),
           ('compacting', 'booting'), ('booting', 'working')}
# Besides the table, three returns are legal by rule: a resume (any state to booting), the end of a boot to the state
# a resume left, and a compaction that did not happen back to the state it left. They are passed as `listed`.
# Gate 6, the boot's checks, is switched on per role by the role's `boot_gate` key (default off). While it is off a
# boot may end with no `booted`, at the first reading over the warning (`boot implied`), and `check` says "boot not
# confirmed" as a note. The boot events of a role whose gate is on carry `boot_gate: true`, which `check` reads.
EVENTS_SUFFIX = '.events.jsonl'
# The kind of a compaction, from the age of the newest prompt or post-tool hook (consult atrio-20261218-1, direction
# (c)): an idle compaction's hook runs about 54 minutes after the last request, one during a turn under two minutes
# after its last hook. 30 minutes separates them with room on both sides.
IDLE_AFTER_S = 1800
# Measured compactions came this far below their setting (docs/harness-facts.md): the checker's band.
BAND_BELOW = (15_000, 39_000)
CHECKS = {'passed': 'passed', 'off': 'off: the boot gate is off for this role',
          'fault': 'failed open: a fault in gate 6'}  # how `check` shows the boot's checks a `booted` logged
# The printed names of the lines and amounts, in one place: no printed line names a percent. The CEO picked them
# (consult atrio-20261218-4, part 4; board/decisions/2026-12-18-named-context-lines.md). The identifiers stay: the
# state `warned` and the event `warning` are the short-step line's; M_TOKENS is the hand-over room, S_TOKENS the step
# limit, RESERVE_TOKENS the reserve, GAP_DEFAULT the harness gap, the compaction line the compaction point.
NAMES = {'warning': 'the short-step line', 'hand_over': 'the hand-over line', 'compaction': 'the compaction point',
         'step': 'the step limit', 'hand_room': 'the hand-over room', 'boot': 'the boot load',
         'reserve': 'the reserve', 'gap': 'the harness gap', 'setting': 'the auto-compact setting',
         'range': 'the effective range'}
# The role's state file (gates 3 and 6, the session-start text): the role's `state_file` key, a path from the project
# folder. Where it is absent the gates say nothing about the file and the session-start line is today's.
STATE_CAP_LINES = 150  # the template's "about 150 lines at most" (the hand-over); a role may set `state_cap_lines`
# Gate 3 refuses a file "far over its cap": more than half as long again.
FAR_OVER = (3, 2)
# The template's headings (skills/atrio/templates/state.md), as the starts a heading must have: the repository's own
# state files word some of them differently ("Messages received, not yet handled"). A role may set `state_headings`.
STATE_HEADINGS = ('Decisions', 'Work in flight', 'Messages received', 'Messages sent', 'Message ids handled',
                  'Messages drafted', 'Files outside the repo', 'Honest misses', 'Lessons', 'Local procedures',
                  'Checklist')
# The five parts with the words of 2.10 (ticket T-7). A file that still has all of today's headings passes too, so that
# no role is held at its first hand-over after the change.
STATE_HEADINGS_210 = ('In work', 'Waiting for', 'Decided, and where', 'Known and written nowhere', 'Lessons')
# The session-start hook's whole output stays within this (probe P4: 9,000 characters arrived whole; the harness
# replaces an output over 10,000 with a preview, docs/harness-facts.md). LOG_ROOM is kept for a fault line.
TEXT_MAX = 9000
LOG_ROOM = 700
NEXT_HEADING = 'Next for the CEO'  # the front page's section the CTO's seat is given at its re-boot
READ_DEFAULT_LINES = 2000  # the Read tool's default line limit: the lines one Read returns when no limit is given
# Inherited GIT_ variables would point git at another repository than the state file's. The rule's home is
# tools/atrio_paths.py ("running git": GIT_DROPPED_ENV, git_env, run_git); the gauge is installed as a skill on its
# own and imports nothing from tools/, so it holds a copy, which tools/test_git_env.py keeps equal to the home.
GIT_DROPPED_ENV = ("GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                   "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_GRAFT_FILE",
                   "GIT_NO_REPLACE_OBJECTS", "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_PREFIX",
                   "GIT_CONFIG", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_NAMESPACE")
GIT_TIMEOUT_S = 10
# Gates 1, 2, 4 and 5 (phase 2 of Lane Gates; consult atrio-20261218-1, part 1 and its forward lines) are on for a role
# with a `state_file` key, as gate 3 is: a role with no state file behaves as before.
# Gate 2 holds a compaction at the line this many times (each try comes at the next request, probe P1), then lets it
# through and logs a miss: each held try lets the context grow by one more request.
GATE2_HOLDS = 10
# A pre-compact hook entry that can hold passes HOLD_FLAG; the gauge then exits HOLD_EXIT to hold, which the entry's
# command maps to exit 2, the harness's block. Any other failure of the command stays exit 1, so an interpreter or a
# gauge that cannot start (Python's own exit 2 for a missing script) never holds a compaction. An entry without the
# flag (written before this gate) never holds. HOLD_EXIT is a number nothing exits with on its own: not 0 to 2
# (Python), 3 (an aborted interpreter on Windows), 120 (Python's failed flush at exit), 126 or 127 (a shell that cannot
# run or find the program) or 128 and above (a signal). 75 is sysexits' EX_TEMPFAIL, "try again later".
HOLD_FLAG = '--may-hold'
HOLD_EXIT = 75
# Gate 1: the calls whose post-tool hook marks a record that the state file must be newer than. A call is told by its
# tool, never by reading a shell command or its response: a sent message, a spawn, a file tool's write, and a commit
# made in a shell. The commit is seen by what git holds, not by what the shell ran or printed: the pre-tool hook of a
# shell call keeps HEAD, its post-tool hook reads HEAD again, and a new commit in between counts when it is this
# seat's (shell_record). A shell write that is not committed is not seen, nor a push that adds no commit.
SPAWN_TOOLS = ('Agent', 'Task')  # the sub-agent tool, and its name before 2.1.63
WRITE_TOOLS = ('Write', 'Edit', 'NotebookEdit', 'MultiEdit')
SHELL_TOOLS = ('Bash', 'PowerShell')
SHELL_GIT_TIMEOUT_S = 3  # each git call around a shell call; one takes a few tens of milliseconds
SHELL_KEEP_S = 6 * 3600  # a pre-tool snapshot whose post-tool hook never came (a refused call) is dropped after this
SHELL_KEEP_N = 32  # and only the newest this many snapshots are kept
SHELL_LOG_MAX = 50  # the most commits one shell call's range is read for
# The words of 2.10 (tickets T-5 and T-7): the project's switch, a key at the top of .claude/roleopt.json. Without it
# or with another value, gate 1 is the one above, and the hand-over and the boot are as they were.
WORDS_KEY, WORDS = 'words', '2.10'
# Over this reading the state file is asked for at a turn's end: from 200,000 tokens an idle window is compacted by
# itself (the harness's default threshold, docs/harness-facts.md), and the state file is what it boots from.
STATE_ASKED_OVER = 200_000
CHECKOUTS_MAX = 3  # the checkouts asked at one turn's end, one git call each: 9 s at most, inside the hook's 15
OPEN_NAMED = 5  # the files a refusal names; the rest are counted
UNREAD_CHARS = 120  # the checkouts a fault line names, before its reasons: the whole line is cut at WHY_MAX
PATHSPEC_CHARS = 20_000  # over this git is asked for the whole checkout: a Windows command line ends at 32,767
# Gate 5 sizes a read before it runs from the bytes of the lines it asks for, and LINE_BYTES for each line, the number
# the Read tool puts before it. Two bytes a token is on the safe side for most text, not all: of 362 large requests
# measured the median was 2.44 and about nine in ten were at 2.03 or more, so three was under the real cost (consult
# atrio-20261219-1, part 4). The same two size what an estimate adds to an old reading. Files of these kinds are not
# text and are not sized; nor is a file whose lines would mean scanning more than READ_SCAN_MAX bytes.
BYTES_PER_TOKEN = 2
LINE_BYTES = 6
NOT_TEXT = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.pdf', '.ipynb')
READ_SCAN_MAX = 16 * 1024 * 1024


def read_json(path: str) -> Json:
    try:
        with open(path, 'rb') as f:
            o: Any = json.loads(f.read().decode('utf-8'))
    except (OSError, ValueError, RecursionError):  # RecursionError: a file of deeply nested brackets
        return {}
    return cast(Json, o) if isinstance(o, dict) else {}


class StateUnreadable(Exception):
    """A session's state file that is there and cannot be read. `content` is true when its bytes are no state, so no
    later read will mend it."""

    def __init__(self, path: str, why: str, content: bool) -> None:
        super().__init__(f'the state file {path} cannot be read ({why})')
        self.path, self.why, self.content = path, why, content


def read_state(path: str) -> Json:
    """A session's state: {} when there is no file. A file that cannot be read raises, so that no hook takes it for a
    missing one and writes over it. The config files are read by read_json, which takes both for empty."""
    for i in range(4):
        try:
            with open(path, 'rb') as f:
                raw = f.read()
            break
        except FileNotFoundError:
            return {}
        except OSError as e:
            if i == 3:
                raise StateUnreadable(path, type(e).__name__, False) from e
            time.sleep(0.05)
    try:
        o: Any = json.loads(raw.decode('utf-8'))
    except (ValueError, RecursionError) as e:
        raise StateUnreadable(path, type(e).__name__, True) from e
    if not isinstance(o, dict):
        raise StateUnreadable(path, 'not a JSON object', True)
    return cast(Json, o)


def write_json(path: str, obj: Json) -> None:
    """Replace the file with `obj`. Raises when it cannot: a write dropped in silence would let a hook or a command act
    as if the state had taken it."""
    tmp = f'{path}.{os.getpid()}.tmp'
    try:
        with open(tmp, 'wb') as f:
            f.write(json.dumps(obj, indent=1, sort_keys=True).encode('utf-8'))
        for i in range(10):  # on Windows a reader holding the file makes os.replace fail briefly
            try:
                os.replace(tmp, path)
                return
            except PermissionError:
                if i == 9:
                    raise
                time.sleep(0.05)
    except BaseException:
        with contextlib.suppress(OSError):
            os.remove(tmp)
        raise


def unsaved(role: str, e: OSError,
            lost: str = 'What this hook would have recorded is not kept, and no gate refused on it.') -> str:
    """The fault line of a hook whose state write failed and that still has its own text to give; `lost` says what the
    failure costs."""
    return fault_line(role or 'gauge', f'the state file could not be written ({type(e).__name__})', lost)


def unwatched(sid: str) -> str:
    """What a failed write at session-start costs, and the role's act: the state on the disk is still the last
    cycle's, so a hand-over in it keeps the lines unsaid. `status` prints the reading and the line all the same."""
    return ("This cycle may go unwatched: its lines may not come, and its gates may act on the last cycle's state. "
            f'Between steps run {shell_cmd("status", sid)} and hand over when its last reading is past '
            f'{NAMES["hand_over"]} it prints.')


def save_rest(path: str, st: Json, role: str) -> str | None:
    """The write after the one that counted: a refusal, a mark or a boot is saved, and this adds only what the log
    left in the state. A failure undoes nothing, so it is returned as a fault line and never raised."""
    try:
        write_json(path, st)
        return None
    except OSError as e:
        return unsaved(role, e, 'What this run decided is saved and stands; only a note beside it is not kept.')


def say_aside(path: str, line: str) -> None:
    """A fault line that neither the hook's output nor its state can carry: kept in a file of its own beside the
    state, for the next prompt or post-tool hook. Never raises."""
    with contextlib.suppress(OSError):
        with open(path + '.say', 'wb') as f:
            f.write(line.encode('utf-8'))


def take_aside(path: str) -> list[str]:
    try:
        with open(path + '.say', 'rb') as f:
            line = f.read().decode('utf-8', 'replace')
        os.remove(path + '.say')
    except OSError:
        return []
    return [line] if line else []


def state_dir() -> str:
    """ROLEOPT_STATE_DIR if set, else roleopt-state under the config folder (CLAUDE_CONFIG_DIR or ~/.claude)."""
    return os.environ.get('ROLEOPT_STATE_DIR') or os.path.join(config_dir(), 'roleopt-state')


def state_path(sid: str) -> str:
    d = state_dir()
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, f'{sid}.json')


def config_dir() -> str:
    """The Claude Code config folder: the one place that honours CLAUDE_CONFIG_DIR."""
    return os.environ.get('CLAUDE_CONFIG_DIR') or os.path.expanduser('~/.claude')


def profile_path() -> str:
    return os.path.join(config_dir(), 'atrio', 'LOCAL.md')


def profile_block(text: str) -> tuple[Json | None, str]:
    """The values block of LOCAL.md: the first json fence under the fixed heading.

    Returns (values, '') or (None, why); why is 'no block' when the heading is absent.
    """
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines)
                  if ln.lstrip().startswith('#') and ln.strip().lstrip('#').strip() == PROFILE_HEADING), None)
    if start is None:
        return None, 'no block'
    level = len(lines[start].strip()) - len(lines[start].strip().lstrip('#'))
    body: list[str] = []
    state = 'seek'  # seek -> in -> done
    for ln in lines[start + 1:]:
        t = ln.strip()
        if state == 'seek' and t.startswith('#') and len(t) - len(t.lstrip('#')) <= level:
            break  # the next heading of this level or above ends the section
        if state == 'seek' and t.lower() == '```json':
            state = 'in'
        elif state == 'in' and t == '```':
            state = 'done'
            break
        elif state == 'in':
            body.append(ln)
    if state != 'done' or not any(x.strip() for x in body):
        return None, f'the "{PROFILE_HEADING}" section has no complete json block'
    try:
        o: Any = json.loads('\n'.join(body))
    except ValueError as e:
        return None, f'the json block of the installation profile does not parse ({e})'
    if not isinstance(o, dict):
        return None, 'the json block of the installation profile is not an object'
    return cast(Json, o), ''


def _posint(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def _unset(v: Any) -> bool:
    """A missing key, or a placeholder such as "<tokens, set after a live run>": not set, not wrong."""
    return v is None or (isinstance(v, str) and v.startswith('<') and v.endswith('>'))


def joined(*notes: str | None) -> str | None:
    return '; '.join(n for n in notes if n) or None


def capacity(cfg: Json, role: str) -> tuple[int, int, str, str | None, str | None]:
    """(window tokens, the auto-compact setting in tokens, source, fault, note) for a role's window.

    The profile wins when it gives the seat's setting. Where it gives the seat none, the project's own `autocompact`
    applies; where that is absent too, the setting the old keys imply (`compacts_at` % of the window, read for one
    release; the note says to write `autocompact`). The window is the profile's when it gives one, else the project's
    `usable_tokens`. A fault is set when the profile was expected and could not be used: the numbers returned are then
    the project's own, and the caller says so. A project `autocompact` that is not a number of tokens raises.
    """
    window = int(cfg.get('usable_tokens') or LEGACY_USABLE)
    at = int(cfg.get('compacts_at') or LEGACY_COMPACTS_AT)
    own: Any = cfg.get('autocompact')
    if _unset(own):
        own = None
    elif not _posint(own):
        raise ValueError(f'the autocompact of .claude/roleopt.json is not a number of tokens: {own!r}'[:WHY_MAX])

    def project(win: int, fault: str | None = None, note: str | None = None) \
            -> tuple[int, int, str, str | None, str | None]:
        """The project's own setting on a window: its `autocompact`, else the one the old keys imply."""
        if own is not None:
            return max(win, own), own, 'project', fault, note
        return win, win * at // 100, 'legacy', fault, joined(note, OLD_KEYS_NOTE)

    seat = seat_of(role)
    if seat is None:
        return project(window)
    path = profile_path()
    try:
        with open(path, 'rb') as f:
            text = f.read().decode('utf-8')
    except FileNotFoundError:
        text = None
    except (OSError, ValueError) as e:
        return project(window, f'the installation profile cannot be read ({type(e).__name__})')
    expected = not (cfg.get('usable_tokens') or own)  # a project with no number of its own relies on the profile
    if text is None:
        return project(window, 'the installation profile is missing' if expected else None)
    values, why = profile_block(text)
    if values is None:
        if why == 'no block':
            return project(window, 'the installation profile has no values block' if expected else None)
        return project(window, why)
    seats: Any = values.get('seats')
    entry: Any = cast(Json, seats).get(seat) if isinstance(seats, dict) else None
    if not isinstance(entry, dict):
        return project(window, f'the installation profile has no values for the {seat} seat')
    entry = cast(Json, entry)
    win: Any = entry.get('context_window')
    if _unset(win):
        return project(window, None, 'profile value not set')
    if not _posint(win):
        return project(window, f'the {seat} seat has no valid context_window in the installation profile')
    ac: Any = entry.get('autocompact')
    if _unset(ac):
        return project(win)
    if not _posint(ac) or ac > win:
        return project(window, f'the {seat} seat has an invalid autocompact in the installation profile')
    return win, ac, 'profile', None, None


def env_setting() -> int | None:
    """The compaction value in the hook's own environment: the harness obeys it above every file."""
    v = os.environ.get(AUTO_COMPACT_ENV, '').strip()
    # at most 12 digits: a longer digit string is no setting, and int() of a huge one raises
    return int(v) if len(v) <= 12 and v.isascii() and v.isdigit() and int(v) > 0 else None


def effective_setting(window: int, setting: int) -> int:
    """The setting in force: the environment value (clamped to ENV_FLOOR .. the window) beats every file."""
    pinned = env_setting()
    if pinned:
        return min(window, max(ENV_FLOOR, pinned))
    return setting


def place_lines(setting: int, gap: int = GAP_DEFAULT) -> tuple[int, int, int]:
    """(the short-step line, the hand-over line, the compaction point) in tokens, placed down from the auto-compact
    setting by the context plan, with no percent. Below the floor no line goes under one token: the lines stay in
    their order as far as the setting allows, the safest that can be kept."""
    compaction = max(1, setting - gap)
    hand = max(1, compaction - RESERVE_TOKENS - M_TOKENS)
    warn = max(1, hand - S_TOKENS)
    return warn, hand, compaction


def below_floor(setting: int) -> bool:
    """Whether the auto-compact setting leaves the effective range less than the boot load and two step limits."""
    return setting < FLOOR_SETTING


def project_config(hook: Json) -> Json:
    root = os.environ.get('CLAUDE_PROJECT_DIR') or str(hook.get('cwd') or '')
    return read_json(os.path.join(root, '.claude', 'roleopt.json')) if root else {}


def used_tokens(transcript: str) -> int | None:
    """Tokens at the last main-thread reply; None when a compaction came after it (stale)."""
    size = os.path.getsize(transcript)
    for tail in TAILS:
        got = _reading(transcript, size, tail)
        if got != 'none' or tail >= size:
            return got if isinstance(got, int) else None
    return None


def _reading(transcript: str, size: int, tail: int) -> int | str:
    with open(transcript, 'rb') as f:
        f.seek(max(0, size - tail))
        lines = f.read().split(b'\n')
    for raw in reversed(lines):
        if b'compact_boundary' not in raw and b'"usage"' not in raw:
            continue
        try:
            o: Any = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(o, dict):
            continue
        e = cast(Json, o)
        if e.get('type') == 'system' and e.get('subtype') == 'compact_boundary':
            return 'compacted'
        if e.get('type') != 'assistant' or e.get('isSidechain'):
            continue
        usage: Any = cast(Json, e.get('message') or {}).get('usage')
        n = sum(int(cast(Json, usage).get(k) or 0) for k in USAGE_KEYS) if isinstance(usage, dict) else 0
        if n:
            return n
    return 'none'


def look(transcript: str, call_id: str, faults: list[str] | None = None) -> tuple[str, int, int] | None:
    """The size as a tool hook can know it: (kind, used, estimate). 'own': the call's own entry is in the tail, and
    its usage is the current size (with no call id, the newest usage is taken as current, as before). 'old': it is not
    there yet, so `used` is an earlier request's (0 when none is within the largest tail) and `estimate` adds what came
    since. 'compacted': no size since the compaction. None when there is no reading, or on any fault, which is added to
    `faults`: the caller then goes on as before."""
    try:
        size = os.path.getsize(transcript)
        for tail in TAILS:
            got = _look(transcript, size, tail, call_id, tail == TAILS[-1])
            if got is not None or tail >= size:
                return got
    except FileNotFoundError:  # no transcript yet: no reading, and no fault
        return None
    except Exception as e:  # noqa: BLE001 - a fault here falls back to the earlier reading
        if faults is not None:
            faults.append(f'{type(e).__name__}: {e}')
        return None
    return None


def _look(transcript: str, size: int, tail: int, call_id: str, last: bool) -> tuple[str, int, int] | None:
    """look() in one tail. An old reading counts only when the scan reached an earlier reply, a compaction's boundary or
    the start of the file: results also stand between a reply's own entries, so a tail that starts inside the newest
    reply has not seen them all. None then, for the next tail. In the `last` one there is no next: every byte not read
    is counted as if the reply had brought it, which is too high and never too low for text. Gate 5 may then refuse a
    read that would have fitted, until two later replies are in the tail, and the post-tool hook waits its bounded
    time."""
    with open(transcript, 'rb') as f:
        f.seek(max(0, size - tail))
        lines = f.read().split(b'\n')
    unread = size - tail + len(lines[0]) if size > tail else 0  # the tail's first line is cut, so it is not read either
    cid = call_id.encode()
    old = out = added = pending = 0
    reply: Any = None
    closed = False  # the newest reply's first entry is passed: only the call's own entry is still looked for
    for raw in reversed(lines):
        if closed and cid not in raw and b'compact_boundary' not in raw:
            continue
        try:
            o: Any = json.loads(raw)
        except ValueError:  # the tail's first line, or a last line still being written
            continue
        if not isinstance(o, dict):
            continue
        e = cast(Json, o)
        kind = e.get('type')
        if kind == 'system' and e.get('subtype') == 'compact_boundary':
            if not old:
                return 'compacted', 0, 0
            unread = 0
            break  # never past a boundary
        if e.get('isSidechain'):
            continue
        if kind in ('user', 'attachment') and not closed:
            n = entry_bytes(e)
            if old:
                pending += n  # before the usage entry: it counts only if the same reply began earlier still
            else:
                added += n
            continue
        if kind != 'assistant':
            continue
        msg = cast(Json, e.get('message') or {})
        usage: Any = msg.get('usage')
        n = sum(int(cast(Json, usage).get(k) or 0) for k in USAGE_KEYS) if isinstance(usage, dict) else 0
        if not n:
            continue
        content: Any = msg.get('content')
        if call_id and isinstance(content, list) and any(
                isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('id') == call_id for b in content):
            return 'own', n, n
        if closed:
            continue
        mid = msg.get('id')
        if not old:
            old, reply = n, mid
        elif mid is None or mid != reply:  # one reply is several entries that share the message id
            closed, unread = True, 0
            continue
        else:
            added, pending = added + pending, 0
        out = max(out, int(cast(Json, usage).get('output_tokens') or 0))
    if unread and not last:
        return None
    if not call_id:
        return ('own', old, old) if old else None
    if unread:
        added += pending + unread
    elif not old:
        return None
    return 'old', old, old + out + -(-added // BYTES_PER_TOKEN)


def saved_reading(st: Json) -> int | None:
    rd: Any = st.get('reading')
    used: Any = cast(Json, rd).get('used') if isinstance(rd, dict) else None
    return used if isinstance(used, int) else None


def on_saved(got: tuple[str, int, int] | None, st: Json) -> tuple[str, int, int] | None:
    """A look() that found no usage within the largest tail holds only what came since: put on the saved reading."""
    if got is None or got[0] != 'old' or got[1]:
        return got
    used = saved_reading(st) or 0
    return 'old', used, used + got[2]


def entry_bytes(e: Json) -> int:
    """The bytes a user or attachment entry adds to the next request."""
    if e.get('type') == 'user':
        return content_bytes(cast(Json, e.get('message') or {}).get('content'))
    a = cast(Json, e.get('attachment') or {})
    if a.get('type') in UNSENT:
        return 0
    return content_bytes(a.get('content') if a.get('type') == 'hook_success' else a)


def content_bytes(v: Any) -> int:
    if isinstance(v, str):
        return len(v.encode('utf-8', 'replace'))
    if isinstance(v, list):
        return sum(content_bytes(x) for x in v)
    if not isinstance(v, dict):
        return 0
    d = cast(Json, v)
    source: Any = d.get('source')
    if d.get('type') == 'image' or (isinstance(source, dict) and source.get('type') == 'base64'):
        return IMAGE_TOKENS * BYTES_PER_TOKEN
    return sum(content_bytes(x) for x in d.values())


def unsaid_lines(st: Json) -> list[int]:
    """The lines this cycle has not said yet, by the last reading's; none for no role and none after `handed-off`."""
    ln: Any = st.get('lines')
    if not st.get('role') or st.get('handed_off') or not isinstance(ln, dict):
        return []
    fired = cast(list[Any], st.get('fired') or [])
    lines = [cast(Json, ln).get(k) for k, tag in (('warning', 'soon'), ('hand_over', 'line')) if tag not in fired]
    return [x for x in lines if _posint(x)]


def await_entry(hook: Json, sid: str, refused: bool = False) -> Json | None:
    """The short wait of the post-tool hook, and of the pre-tool hook after a refusal (`refused`), for the call's own
    entry, taken before the state lock and never inside it: only where the old reading is under a line not yet said and
    the estimate is at or over it, after a refusal also at most ESTIMATE_LOW under it. Returns what the event log says
    when the time ran out, {'fault': why} on a fault, else None. Never raises."""
    try:
        call_id = str(hook.get('tool_use_id') or '')
        transcript = str(hook.get('transcript_path') or '')
        if not call_id or not transcript:
            return None
        st = read_state(state_path(sid))
        unsaid = unsaid_lines(st)
        faults: list[str] = []
        got = on_saved(look(transcript, call_id, faults), st) if unsaid else None
        if faults:
            return {'fault': faults[0]}
        low = ESTIMATE_LOW if refused else 0
        if got is None or got[0] != 'old' or not any(got[1] < x <= got[2] + low for x in unsaid):
            return None
        start, estimate = CLOCK(), got[2]
        for _ in range(round(ENTRY_WAIT_S / ENTRY_LOOK_S)):  # a count too, should the clock not move
            if CLOCK() - start >= ENTRY_WAIT_S:
                break
            PAUSE(ENTRY_LOOK_S)
            got = look(transcript, call_id, faults)
            if faults:
                return {'fault': faults[0]}
            if got is None or got[0] != 'old':
                return None
        return {'waited_ms': int((CLOCK() - start) * 1000), 'estimate': estimate}
    except StateUnreadable:  # the hook itself says it
        return None
    except Exception as e:  # noqa: BLE001 - the wait never fails a hook
        return {'fault': f'{type(e).__name__}: {e}'}


def reading_fault(st: Json, sid: str, role: str, hook: Json, why: str, reading: int | None = None) -> str | None:
    """The log's one line for a fault in the new reading (look, await_entry). A call's pre-tool and post-tool hooks can
    both meet it: its id is saved before the line is logged, so it is logged once; where the state cannot take the id
    no line is logged. A call with no id cannot be told from another, so each of its hooks logs. Never raises."""
    call_id = str(hook.get('tool_use_id') or '')
    if call_id:
        kept: Any = st.get('reading_faults')
        told = [str(x) for x in cast(list[Any], kept)] if isinstance(kept, list) else []
        if call_id in told:
            return None
        st['reading_faults'] = [*told, call_id][-READING_FAULTS_KEPT:]
        try:
            write_json(state_path(sid), st)
        except OSError:
            return None
    return log_event(st, sid, role, 'reading fault', {'why': why[:WHY_MAX]}, reading)


class Lock:
    """One writer per session's state: parallel tool calls run their hooks at once."""

    def __init__(self, path: str) -> None:
        self.path = path
        self.held = False

    def __enter__(self) -> bool:
        for _ in range(50):
            try:
                os.close(os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
                self.held = True
                return True
            except FileExistsError:
                with contextlib.suppress(OSError):
                    if time.time() - os.path.getmtime(self.path) > STALE_LOCK_S:
                        os.remove(self.path)  # left by a run that died
                        continue
                time.sleep(0.05)
        return False

    def __exit__(self, *_: object) -> None:
        if self.held:  # never remove another run's lock
            with contextlib.suppress(OSError):
                os.remove(self.path)


def seat_name_ok(name: Any) -> bool:
    """The one test of a seat's name: cto, architect, tl, or tl-<name> (a lower-case letter, then up to
    15 lower-case letters or digits). Every other check of a seat name goes through here."""
    return isinstance(name, str) and SEAT_NAME.fullmatch(name) is not None


def seat_kind(name: Any) -> str | None:
    """The kind of a seat (cto, architect or tl): the part before the first '-'. None for a bad name."""
    return name.split('-', 1)[0] if seat_name_ok(name) else None


def seat_of(key: str) -> str | None:
    """The kind of seat a role key holds: the part after its last '-', when that is a seat's name."""
    kind = key.rsplit('-', 1)[-1] if '-' in key else ''
    return kind if seat_name_ok(kind) else None


def seats_dir(root: str) -> str:
    return os.path.join(root, '.claude', 'atrio', 'seats')


def seat_files(d: str) -> list[str]:
    """The seat names that have a file in the folder: <seat>.json for a good seat name, nothing else."""
    try:
        names = os.listdir(d)
    except OSError:
        return []
    return sorted(n[:-5] for n in names if n.endswith('.json') and seat_name_ok(n[:-5]))


def seat_holder(path: str) -> str | None:
    """The session that holds a seat file, read without its lock; None when the file cannot be read."""
    sid = read_json(path).get('session_id')
    return sid if isinstance(sid, str) and sid else None


def seats_held(root: str, sid: str) -> list[str]:
    """The seats whose file names `sid` as holder. A file that cannot be read is skipped."""
    d = seats_dir(root)
    return [s for s in seat_files(d) if seat_holder(os.path.join(d, f'{s}.json')) == sid]


def next_replaced(old: Any, prev: Any, sid: str) -> list[str]:
    """The list after `sid` replaces `old`: old first (when it is a non-empty string other than `sid`),
    newest first, no duplicates, never `sid`, cut."""
    out: list[str] = [old] if isinstance(old, str) and old and old != sid else []
    for x in prev if isinstance(prev, list) else []:
        if isinstance(x, str) and x and x != sid and x not in out:
            out.append(x)
    return out[:REPLACED_MAX]


class SeatLock:
    """An OS-held lock on a persistent file, released by the OS when the holder dies.

    The file is never deleted: deleting it would bring back the two-step race of a create/remove lock.
    """

    def __init__(self, path: str) -> None:
        self.path = path
        self.fd = -1

    def _try(self) -> None:
        if sys.platform == 'win32':
            import msvcrt
            os.lseek(self.fd, 0, os.SEEK_SET)
            msvcrt.locking(self.fd, msvcrt.LK_NBLCK, 1)
        else:  # untested on the reference machine (Windows)
            import fcntl
            fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def __enter__(self) -> SeatLock:
        self.fd = os.open(self.path, os.O_CREAT | os.O_RDWR)
        deadline = time.monotonic() + CLAIM_WAIT_S
        while True:
            try:
                self._try()
                return self
            except OSError:
                if time.monotonic() >= deadline:
                    os.close(self.fd)
                    raise TimeoutError('the seat lock is busy') from None
                time.sleep(0.03)

    def __exit__(self, *_: object) -> None:
        with contextlib.suppress(OSError):
            if sys.platform == 'win32':
                import msvcrt
                os.lseek(self.fd, 0, os.SEEK_SET)
                msvcrt.locking(self.fd, msvcrt.LK_UNLCK, 1)
        os.close(self.fd)


def _replace_seat(tmp: str, path: str) -> None:
    for i in range(REPLACE_TRIES):  # a reader holding the file makes os.replace fail on Windows
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            if i == REPLACE_TRIES - 1:
                raise
            time.sleep(0.05)


def claim_seat(root: str, key: str, seat: str, sid: str) -> None:
    """Make `sid` the holder of `seat`: same session writes nothing, a new one raises the generation."""
    assert seat_name_ok(seat), seat
    d = seats_dir(root)
    os.makedirs(d, exist_ok=True)
    with contextlib.suppress(FileExistsError):
        with open(os.path.join(d, '.gitignore'), 'x', encoding='utf-8') as f:
            f.write('*\n')
    path = os.path.join(d, f'{seat}.json')
    with SeatLock(os.path.join(d, f'{seat}.lock')):
        cur = read_json(path)
        gen = cur.get('generation')
        valid = isinstance(cur.get('session_id'), str) and isinstance(gen, int) \
            and not isinstance(gen, bool) and gen >= 1
        rep: Any = cur.get('replaced', [])
        sound = isinstance(rep, list) and all(isinstance(x, str) for x in cast(list[Any], rep))
        if valid and cur['session_id'] == sid and sound:
            return
        mended = valid and cur['session_id'] == sid  # the holder's own file, with a malformed `replaced`
        rec = {'role': seat, 'skill': key, 'session_id': sid,
               'generation': (gen if mended else gen + 1) if valid else 1,
               # an invalid file still names its holder and its old list: only the generation restarts
               'replaced': next_replaced(cur.get('session_id'), rep, sid),
               'claimed_at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}
        tmp = f'{path}.{os.getpid()}.tmp'
        try:
            with open(tmp, 'wb') as f:
                f.write(json.dumps(rec, indent=1, sort_keys=True).encode('utf-8'))
            _replace_seat(tmp, path)
        except BaseException:
            with contextlib.suppress(OSError):
                os.remove(tmp)
            raise


def claim(hook: Json) -> tuple[str | None, str | None, bool]:
    """On a typed seat role command, claim the seat.

    Returns (a context line only when it fails or refuses, the seat this window holds when it knows, whether the
    command was refused). A refusal returns the seat the window already holds, if any; a failure is not a refusal.
    """
    words = str(hook.get('prompt') or '').split()
    if not words or not words[0].startswith('/'):
        return None, None, False
    key = words[0][1:]
    seat: str | None = None
    try:
        roles: Any = project_config(hook).get('roles')
        spec: Any = cast(Json, roles).get(key) if isinstance(roles, dict) else None
        kind = seat_of(key) if isinstance(spec, dict) else None
        if kind is None:
            return None, None, False
        root = os.environ.get('CLAUDE_PROJECT_DIR') or str(hook.get('cwd') or '')
        sid = str(hook.get('session_id'))
        held = seats_held(root, sid)
        seat = kind
        if kind == 'tl' and cast(Json, spec).get('named') is True:
            if len(words) > 2:
                return (f'[roleopt {key}] /{key} takes one name, not {len(words) - 1} words: no seat was '
                        f'claimed. Type /{key} <name> again.'), (held[0] if held else None), True
            if len(words) == 2:
                seat = f'tl-{words[1]}'
                if not seat_name_ok(seat):
                    return (f'[roleopt {key}] "{words[1][:40]}" is not a seat name (a lower-case letter, then '
                            f'up to 15 lower-case letters or digits): no seat was claimed. '
                            f'Type /{key} <name> again.'), (held[0] if held else None), True
            else:
                named = [h for h in held if h.startswith('tl-')]
                if named:
                    return None, named[0], False  # a bare command in a named window is that seat: no new claim
        if held and seat not in held:
            return (f'[roleopt {key}] this window already holds the {held[0]} seat: no seat was claimed. '
                    'One window holds one seat; type the command in a new window.'), held[0], True
        claim_seat(root, key, seat, sid)
        return None, seat, False
    except Exception as e:
        return (f'[roleopt {key}] the {seat_of(key)} seat claim failed ({type(e).__name__}: {e}). '
                f'Type {typed_cmd(key, seat)} again.'), None, False


def fault_line(role: str, why: str, going_on: str) -> str:
    return (f'[roleopt {role}] context monitoring failed: {why}. {going_on} Work continues. '
            'This is the gauge: its gates fail open, and it is not an authority guard. Tell the owner.')


def note_fault(st: Json, role: str, sig: str, why: str, going_on: str, say: bool = True) -> str | None:
    """Keep a fault in the state; return its context line once per fault per session."""
    st['last_fault'] = {'at': time.time(), 'why': why[:WHY_MAX]}
    if st.get('fault_sig') == sig or not say:
        return None
    st['fault_sig'] = sig
    return fault_line(role, why[:WHY_MAX], going_on)


QUIET = ('stop', 'pre-tool')  # hooks whose every output is a refusal: a fault there is said by a later hook


def report_fault(mode: str, hook: Json, exc: Exception) -> str | None:
    """A fault the gauge caught: record it, and say it once, in a window that is a role. Never raises."""
    try:
        sid = str(hook.get('session_id') or '')
        if not sid or hook.get('agent_id') or not isinstance(project_config(hook).get('roles'), dict):
            return None
        why = f'{type(exc).__name__}: {exc}'
        words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
        from_prompt = words[0][1:] if words and words[0].startswith('/') else ''
        try:
            path = state_path(sid)
            role = str(read_state(path).get('role') or from_prompt)
        except Exception:  # the state folder cannot be made: the role can still be known from the prompt
            path, role = '', from_prompt
        if not role or not isinstance(cast(Json, project_config(hook).get('roles')).get(role), dict):
            return None
        line = fault_line(role, why[:WHY_MAX], 'Context is not being watched in this window.')
        try:
            if not path:
                raise OSError('no state folder')
            with Lock(path + '.lock') as held:
                if not held:
                    raise OSError('state busy')  # never write through a lock that was not taken: say it only
                st = read_state(path)
                st['role'] = st.get('role') or role
                st.setdefault('seen', {})[mode] = time.time()  # so `status` shows the fault, not "no hook ran"
                if not st.get('role'):
                    return None
                say = mode != 'pre-compact' and st.get('fault_sig') != f'exc:{type(exc).__name__}'
                st['last_fault'] = {'at': time.time(), 'why': why[:WHY_MAX]}
                if say:
                    st['fault_sig'] = f'exc:{type(exc).__name__}'
                if say and mode in QUIET:  # its output would be a refusal: the next prompt or post-tool says it
                    say_later(st, line)
                    say = False
                write_json(path, st)
        except Exception:
            say = mode not in ('pre-compact', *QUIET)  # the state is unusable: say it where it can be said
            if not say and path:
                say_aside(path, line)
        return line if say else None
    except Exception:
        return None


def events_path(sid: str) -> str:
    """The session's event log, beside its state file. One file per session, not per seat: a session is the one
    writer, under its state lock, and the hook always knows its session but not always a seat."""
    return os.path.join(state_dir(), f'{sid}{EVENTS_SUFFIX}')


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def cycle_of(st: Json) -> str:
    """The cycle's state; a session the log began in the middle of counts as working, or handed off."""
    c = st.get('cycle')
    return c if c in CYCLE else ('handed off' if st.get('handed_off') else 'working')


def file_time(path: Any) -> str | None:
    """A file's write time in UTC, or None when there is no such file. Never raises."""
    try:
        t = os.path.getmtime(str(path)) if path else None
    except (OSError, ValueError):
        return None
    return datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if t else None


def set_cycle(st: Json, sid: str, role: str, to: str, event: str, reading: int | None = None,
              detail: Json | None = None, say: bool = True, listed: bool = False) -> str | None:
    """The one place the cycle's state changes. It saves the state, then appends the event, and an `unexpected` line
    when the earlier state was known and the change is neither in the table nor `listed` (a return the rules make
    legal). Returns a fault line once per session when the log cannot be written (never with say=False, the
    pre-compact hook's case). Raises OSError when the state cannot be written, and then logs nothing: no line claims
    a change the state did not take."""
    known = st.get('cycle') in CYCLE  # not known: a session whose log began in the middle, so nothing to judge
    frm = cycle_of(st)
    st['cycle'] = to
    write_json(state_path(sid), st)

    def recs(base: Json) -> list[Json]:
        out = [{**base, 'event': event, 'from': frm if known else None, 'to': to, 'detail': detail or {}}]
        if known and not listed and frm != to and to != 'compacting' and (frm, to) not in ALLOWED:
            out.append({**base, 'event': 'unexpected', 'from': frm, 'to': to, 'detail': {'by': event}})
        return out
    return _append(st, sid, role, reading, recs, say)


def log_event(st: Json, sid: str, role: str, event: str, detail: Json, reading: int | None = None,
              say: bool = True) -> str | None:
    """A line in the log that changes no state: a gate's refusal or fault, a step of the boot. Never raises."""
    cur = cycle_of(st) if st.get('cycle') in CYCLE else None
    return _append(st, sid, role, reading, lambda base: [{**base, 'event': event, 'from': cur, 'to': cur,
                                                          'detail': detail}], say)


def _append(st: Json, sid: str, role: str, reading: int | None, recs: Any, say: bool) -> str | None:
    """The one writer of the event log: the common fields, then the records `recs` builds from them, appended."""
    try:
        if reading is None:
            rd: Any = st.get('reading')
            reading = cast(Json, rd).get('used') if isinstance(rd, dict) else None
        ln: Any = st.get('lines')
        lines = {k: cast(Json, ln).get(k) for k in ('warning', 'hand_over', 'compaction', 'setting')} \
            if isinstance(ln, dict) else None
        base: Json = {'at': utc_now(), 'session': sid[:8], 'session_id': sid, 'seat': st.get('seat') or None,
                      'role': role or None, 'transcript': st.get('transcript') or None, 'reading': reading,
                      'lines': lines,
                      'state_file_written': file_time(st.get('state_file'))}  # the role's state file, when it has one
        with open(events_path(sid), 'ab') as f:  # append only: the log is never rewritten
            f.write(''.join(json.dumps(r, sort_keys=True) + '\n' for r in recs(base)).encode('utf-8'))
        return None
    except Exception as e:  # noqa: BLE001 - the log never stops work
        why = f'the event log cannot be written ({type(e).__name__}: {e})'[:WHY_MAX]
        st['last_fault'] = {'at': time.time(), 'why': why}
        st['log_fault_at'] = time.time()  # gate 6: the log cannot answer for a boot it failed during (boot_log)
        sig = f'log:{type(e).__name__}'
        if not say or st.get('log_fault_said') == sig:
            return None
        st['log_fault_said'] = sig
        return fault_line(role or 'gauge', why, 'The cycle is not being logged in this window.')


def left_state(st: Json, key: str) -> str:
    """The state kept under `key` (the one a resume or a compaction left), taken out of the state; working, or
    handed off, when none is kept."""
    v = st.pop(key, None)
    ok = CYCLE[:4] + (('booting',) if key == 'compact_from' else ())  # a compaction may come during a boot
    return v if v in ok else ('handed off' if st.get('handed_off') else 'working')


def end_boot(st: Json) -> str:
    """The state a boot ends in: the one a resume left, else working (a first boot, or a boot after a compaction)."""
    return left_state(st, 'resume_from') if 'resume_from' in st else 'working'


def compaction_kind(st: Json, used: int | None, now: float) -> tuple[str, Json]:
    """The kind of a compaction (idle, or at the line) and the facts it was told from. The age of the newest prompt
    or post-tool hook decides; without one, the reading against the hand-over line, or a hand-over, does."""
    seen: Any = st.get('seen')
    times = [float(t) for m, t in cast(Json, seen).items() if m in ('prompt', 'post-tool')
             and isinstance(t, (int, float))] if isinstance(seen, dict) else []
    age = int(now - max(times)) if times else None
    ln: Any = st.get('lines')
    hand: Any = cast(Json, ln).get('hand_over') if isinstance(ln, dict) else None
    over = isinstance(used, int) and _posint(hand) and used >= hand
    handed = cycle_of(st) == 'handed off' or bool(st.get('handed_off'))
    if age is not None:
        kind = 'idle' if age >= IDLE_AFTER_S else 'at the line'
    else:
        kind = 'at the line' if over or handed else 'idle'
    return kind, {'kind': kind, 'hook_age_s': age, 'over_line': over, 'handed_off': handed}


def hook_root(hook: Json) -> str:
    return os.environ.get('CLAUDE_PROJECT_DIR') or str(hook.get('cwd') or '')


def shell_root(st: Json) -> str:
    """The project folder for a command in the role's shell: the one its hooks last ran in, kept in the state."""
    return str(st.get('project') or '') or os.environ.get('CLAUDE_PROJECT_DIR') or find_seats_root()


def role_spec(root: str, role: str) -> Json:
    roles: Any = read_json(os.path.join(root, '.claude', 'roleopt.json')).get('roles') if root else None
    spec: Any = cast(Json, roles).get(role) if isinstance(roles, dict) else None
    return cast(Json, spec) if isinstance(spec, dict) else {}


def state_file_of(root: str, spec: Json) -> str | None:
    """The role's state file (its `state_file` key, from the project folder); None when the key is absent."""
    rel: Any = spec.get('state_file')
    if not root or not isinstance(rel, str) or not rel.strip():
        return None
    return os.path.normpath(os.path.join(root, rel))


def seat_spec(spec: Json, st: Json, role: str) -> Json:
    """The role's entry with `{seat}` in its `state_file` filled with the window's own seat. Every reader of
    `state_file` takes the entry from here. Only a name seat_name_ok takes, of the role's own kind, is filled, so it
    cannot leave the board; a window with none is its kind's plain seat. Where the role is `named` and the window
    holds no seat (a claim that failed), the path stays unfilled: it names no file, never another seat's."""
    rel: Any = spec.get('state_file')
    if not isinstance(rel, str) or '{seat}' not in rel:
        return spec
    kind = seat_of(role)
    seat: Any = st.get('seat')
    if seat_kind(seat) != kind or kind is None:
        seat = None if spec.get('named') is True else kind
    return {**spec, 'state_file': rel.replace('{seat}', seat)} if seat else spec


def typed_cmd(key: str, seat: str | None) -> str:
    """The command that claims `seat` for the role `key`: a named seat's takes its name."""
    return f'/{key} {seat[3:]}' if seat and seat_name_ok(seat) and seat.startswith('tl-') else f'/{key}'


def same_file(a: str, b: str) -> bool:
    def norm(x: str) -> str:
        return os.path.normcase(os.path.normpath(os.path.expanduser(x)))
    return norm(a) == norm(b)


def text_lines(path: str) -> list[str]:
    """A text file's lines, each with its line end as one newline; raises when it cannot be read. Split on a newline
    only, as the Read tool numbers lines: str.splitlines also splits on a lone CR, a form feed, U+0085 and U+2028,
    and the line numbers would then differ from the ones a Read is given."""
    with open(path, 'rb') as f:
        text = f.read().decode('utf-8', 'replace').replace('\r\n', '\n')
    parts = text.split('\n')
    return [x + '\n' for x in parts[:-1]] + ([parts[-1]] if parts[-1] else [])


# git_env and run_git: a copy of tools/atrio_paths.py's, line for line (tools/test_git_env.py holds them equal)
def git_env(env=None):  # type: ignore[no-untyped-def]
    """A copy of `env` (default os.environ) without the variables of GIT_DROPPED_ENV, in any letter case."""
    return {k: v for k, v in (os.environ if env is None else env).items() if k.upper() not in GIT_DROPPED_ENV}


def run_git(args, cwd=None, env=None, **kwargs):  # type: ignore[no-untyped-def]
    """Run `git *args` in `cwd` (or with `-C` in args) with git_env(env); other keywords go to subprocess.run."""
    import subprocess  # here, not at the top: the guard imports this module on every tool call and runs no git
    return subprocess.run(["git"] + list(args), cwd=cwd, env=git_env(env), **kwargs)


def gauge_git(args: list[str], cwd: str, timeout: float = GIT_TIMEOUT_S) -> subprocess.CompletedProcess[bytes]:
    """The gauge's one git call: run_git, never prompting, its output captured, within `timeout` seconds."""
    return run_git(args, cwd=cwd, env=dict(os.environ, GIT_TERMINAL_PROMPT='0'), capture_output=True,
                   timeout=timeout, check=False)


def git_status(args: list[str], cwd: str, timeout: float) -> bytes:
    """What `git status --porcelain` prints with `args`. Raises when git cannot say."""
    # --no-optional-locks: a read-only status takes no index lock, so it cannot collide with the seat's own git call
    r = gauge_git(['--no-optional-locks', 'status', '--porcelain', *args], cwd, timeout)
    if r.returncode:
        err = r.stderr.decode('utf-8', 'replace').strip().splitlines()
        raise OSError(f'git status exited {r.returncode}' + (f': {err[0][:120]}' if err else ''))
    return r.stdout


def committed(path: str, timeout: float = GIT_TIMEOUT_S) -> bool:
    """Whether the file is committed as it stands: tracked, with no change staged or not. Raises when git cannot say."""
    # --ignored: an ignored file is not committed; --untracked-files=all: an untracked file is listed even where the
    # repository's status.showUntrackedFiles is no
    return not git_status(['--ignored', '--untracked-files=all', '--', os.path.basename(path)], os.path.dirname(path),
                          timeout).strip()


def heading_key(line: str) -> str:
    t = line.strip().lstrip('#').strip().lower()
    return t[2:] if t.startswith('a ') else t[4:] if t.startswith('the ') else t


def gate_fault(st: Json, sid: str, role: str, gate: int, e: BaseException, going_on: str = '',
               say: bool | None = None) -> str | None:
    """A fault inside a gate: logged, kept in the state, and its line returned once per fault per session, or as `say`
    decides for a caller that remembers itself what was said. The gate then lets the call through (every gate fails
    open), or goes on as `going_on` says."""
    why = f'gate {gate} failed ({type(e).__name__}: {e})'[:WHY_MAX]
    st['last_fault'] = {'at': time.time(), 'why': why}
    said = log_event(st, sid, role, 'gate fault', {'gate': gate, 'why': why})
    sig = f'gate{gate}:{type(e).__name__}'
    if say is None:
        say = st.get('gate_fault_said') != sig
        st['gate_fault_said'] = sig
    if not say:
        return said
    return '\n'.join(x for x in (fault_line(role or 'gauge', why, going_on or f'Gate {gate} let the call through.'),
                                 said) if x)


def wanted_headings(spec: Json, root: str) -> tuple[list[str], tuple[str, ...]]:
    """The headings a role's state file must have, and the older set that passes in their place when it is there whole.
    The role's own `state_headings` wins; else the five with the words of 2.10; else today's. Gate 3 and the hand-over
    line both take them from here, so the line never asks for something else than the gate checks."""
    own: Any = spec.get('state_headings')
    if isinstance(own, list) and own:
        return [h for h in cast(list[Any], own) if isinstance(h, str) and h.strip()], ()
    return (list(STATE_HEADINGS_210), STATE_HEADINGS) if words_on(root) else (list(STATE_HEADINGS), ())


def what_to_write(spec: Json, root: str) -> str:
    """The hand-over line's sentence with the words of 2.10: the state file and its headings. '' where the path still
    holds `{seat}` (the window holds no seat, seat_spec) and where no heading is asked for."""
    rel, want = str(spec['state_file']), wanted_headings(spec, root)[0]
    if '{seat}' in rel or not want:
        return ''
    return f' Write {rel} in place under these headings: ' + ', '.join(f'"{h}"' for h in want) + '.'


def gate3(st: Json, role: str) -> tuple[str, list[str]]:
    """Gate 3, the hand-over: (the state file as the role names it, what is wrong with it). Nothing is wrong when the
    role has no `state_file` key. Raises on a fault, which the caller logs and lets through."""
    root = shell_root(st)
    spec = seat_spec(role_spec(root, role), st, role)
    path = state_file_of(root, spec)
    if path is None:
        return '', []
    rel = str(spec['state_file'])
    if not os.path.isfile(path):
        return rel, ['it is missing: write it in place from the template']
    why: list[str] = []
    warned: Any = st.get('warned_at')
    if isinstance(warned, (int, float)) and os.path.getmtime(path) < warned:
        why.append(f'it was last written before {NAMES["warning"]}: bring it up to date in place')
    lines = text_lines(path)
    heads = [heading_key(x) for x in lines if x.lstrip().startswith('#')]
    want, older = wanted_headings(spec, root)

    def lacks(wanted: Iterable[str]) -> list[str]:
        return [h for h in wanted if not any(x.startswith(heading_key(h)) for x in heads)]
    lacking = lacks(want)
    if lacking and not (older and not lacks(older)):
        n = len(want) if older else 4  # the five are all named; of a longer list the first four
        why.append("it lacks the template's headings " + ', '.join(f'"{h}"' for h in lacking[:n])
                   + (f' and {len(lacking) - n} more' if len(lacking) > n else '') + ': add them')
    cap: Any = spec.get('state_cap_lines')
    cap = cap if _posint(cap) else STATE_CAP_LINES
    if len(lines) * FAR_OVER[1] > cap * FAR_OVER[0]:
        why.append(f'it has {len(lines)} lines, far over its cap of about {cap}: cut it in place, since history '
                   'goes to git')
    if not committed(path):
        why.append('it is not committed: commit it')
    return rel, why


def read_ranges(steps: list[Json]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for d in steps:
        lo, hi = d.get('from'), d.get('to')
        if d.get('file') == 'state' and _posint(lo) and _posint(hi):
            out.append((int(lo), int(hi)))
    return out


def covers(ranges: list[tuple[int, int]], first: int, last: int) -> bool:
    """Whether the line ranges cover every line from `first` to `last`."""
    pos = first
    for lo, hi in sorted(ranges):
        if lo > pos:
            break
        pos = max(pos, hi + 1)
    return pos > last


def boot_step(st: Json, sid: str, role: str, hook: Json, sfile: str | None) -> str | None:
    """Gate 6's record of a boot step a tool call shows: a Read of the state file (its lines) or of the installation
    profile, and a message sent. Only these tools: what a shell command reads is not seen. Never raises."""
    try:
        ti: Any = hook.get('tool_input')
        if not isinstance(ti, dict):
            return None
        ti = cast(Json, ti)
        if hook.get('tool_name') == 'SendMessage':
            return log_event(st, sid, role, 'boot message', {'to': str(ti.get('to'))[:80]})
        fp: Any = ti.get('file_path')
        if hook.get('tool_name') != 'Read' or not isinstance(fp, str) or not fp:
            return None
        if sfile and same_file(fp, sfile):
            off, lim = ti.get('offset'), ti.get('limit')
            lo = int(off) if _posint(off) else 1
            # a Read with no `limit` returns at most the Read tool's default of 2000 lines (READ_DEFAULT_LINES), so
            # it counts as lines `lo` to `lo` + 1999; a longer file must be read on from there
            hi = lo + (int(lim) if _posint(lim) else READ_DEFAULT_LINES) - 1
            return log_event(st, sid, role, 'boot read', {'file': 'state', 'from': lo, 'to': hi})
        if same_file(fp, profile_path()):
            return log_event(st, sid, role, 'boot read', {'file': 'profile'})
        return None
    except Exception as e:  # noqa: BLE001 - a gate fails open
        return gate_fault(st, sid, role, 6, e)


class LogUnanswered(Exception):
    """The event log cannot answer for this boot: gate 6 reads the boot's steps from it alone, so this is the gate's
    fault, which lets the call through (every gate fails open), never a refusal no act can clear."""


def boot_log(st: Json, sid: str) -> tuple[list[Json], int]:
    """The event log's events and the index of this boot's start in them. Raises LogUnanswered when the log cannot
    answer for this boot: no log file, a log that cannot be written (a step done now would not be seen), a log
    fault recorded since the boot began, or no boot event while the state says booting."""
    log = events_path(sid)
    if not os.path.isfile(log):
        raise LogUnanswered('the event log is missing')
    try:
        log_writable(sid)
    except OSError as e:
        raise LogUnanswered(f'the event log cannot be written ({type(e).__name__})') from e
    evs = read_events(log)[0]
    start = max((i for i, e in enumerate(evs) if e.get('to') == 'booting'
                 and e.get('event') in ('boot', 'session-start')), default=None)
    if start is None:
        raise LogUnanswered('the event log holds no start of this boot')
    began = _when(evs[start].get('at'))
    fault: Any = st.get('log_fault_at')
    # the log's times are to the second: a fault in the boot event's own second counts as during the boot
    if isinstance(fault, (int, float)) and (began is None or fault >= began - 1):
        raise LogUnanswered('the event log failed during this boot, so a step may not be in it')
    return evs, start


def boot_missing(st: Json, sid: str, role: str, counts: Json | None = None) -> list[str]:
    """Gate 6, the boot's checks, from the records alone (the seat file and the event log since the boot began); no
    flag from the role. What is still missing, each with what to do; empty when the boot is done. Raises on a fault,
    and LogUnanswered when the log cannot answer for this boot (boot_log). `counts`, when given, is filled with the
    check-in count: `sent`, of `others`.

    The check-in is asked for once (consult atrio-20261218-1, forward line atrio-20261218-1/architect/7): no record
    says which other role's window is open, so a short count is missing only until a `booted` of this boot has been
    refused by gate 6; that refusal is the record that it was asked. A later `booted` passes whatever the count.
    A named limit: the log sees a message's recipient, not its role, so the check-in is counted as one recipient for
    each other role in the project's config.
    With the words of 2.10 no check-in is asked for, and `counts` stays empty."""
    root = shell_root(st)
    spec = seat_spec(role_spec(root, role), st, role)
    miss: list[str] = []
    seat = str(st.get('seat') or '') or seat_of(role)
    if seat and root and seat_holder(os.path.join(seats_dir(root), f'{seat}.json')) != sid:
        miss.append(f'the {seat} seat file does not name this session: type {typed_cmd(role, seat)} again')
    evs, start = boot_log(st, sid)
    since = evs[start + 1:]
    steps = [cast(Json, e.get('detail') or {}) for e in since if e.get('event') == 'boot read']
    path = state_file_of(root, spec)
    if path is not None:
        rel = str(spec['state_file'])
        frm: Any = cast(Json, evs[start].get('detail') or {}).get('read_from')
        first = int(frm) if _posint(frm) else 1
        if not os.path.isfile(path):
            miss.append(f'the state file {rel} is missing: reconcile from git, then write it in place')
        else:
            last = len(text_lines(path))
            if first <= last and not covers(read_ranges(steps), first, last):
                miss.append(f'the state file {rel} has not been read to its end from line {first}: read it with '
                            'the Read tool')
    if os.path.isfile(profile_path()) and not any(d.get('file') == 'profile' for d in steps):  # only one that exists
        miss.append(f'the installation profile has not been read: read {profile_path()} with the Read tool')
    if words_on(root):
        return miss
    roles: Any = read_json(os.path.join(root, '.claude', 'roleopt.json')).get('roles') if root else None
    others = len([k for k in cast(Json, roles) if k != role]) if isinstance(roles, dict) else 0
    sent = {str(cast(Json, e.get('detail') or {}).get('to')) for e in since if e.get('event') == 'boot message'}
    if counts is not None:
        counts.update(sent=len(sent), others=others)
    asked = any(e.get('event') == 'refused' and cast(Json, e.get('detail') or {}).get('gate') == 6 for e in since)
    if len(sent) < others and not asked:
        miss.append(f'{len(sent)} of {others} check-in lines have been sent: send one line to each other role whose '
                    'window is open')
    return miss


def say_later(st: Json, line: str | None) -> None:
    """A line from a hook whose output cannot carry it (Stop, PreToolUse, PreCompact): the next prompt or post-tool
    hook of the window says it."""
    if line:
        st.setdefault('pending', []).append(line)


def inside(root: str, path: str) -> bool:
    try:
        r, p = (os.path.normcase(os.path.abspath(x)) for x in (root, path))
        return os.path.commonpath([r, p]) == r
    except ValueError:  # another drive
        return False


def words_on(root: str) -> bool:
    """Whether the project has switched to the words of 2.10."""
    return bool(root) and read_json(os.path.join(root, '.claude', 'roleopt.json')).get(WORDS_KEY) == WORDS


def project_path(root: str, path: str) -> str | None:
    """The file's real path when it lies in the project, else None. Both are resolved (a link, /private in front of
    /var, a short Windows name); where the file system takes another letter case and resolving keeps it, the folders
    above the file are compared with the project folder itself."""
    top, real = os.path.realpath(root), os.path.realpath(os.path.join(root, path))
    if inside(top, real):
        return real
    d = os.path.dirname(real)
    while d != os.path.dirname(d):
        with contextlib.suppress(OSError):
            if os.path.samefile(d, top):
                return real
        d = os.path.dirname(d)
    return None


def note_record(st: Json, hook: Json, root: str, sfile: str) -> None:
    """Gate 1's note, from a post-tool hook: the time of the newest call that makes a record or changes the work in
    flight, by its tool: a sent message, a spawn, a write of a file in the project other than the state file, or a
    commit of this seat's made in a shell (shell_record). With the words of 2.10 it keeps two things more: each file
    a file tool wrote in the project, the state file too, with its time (`wrote`), and the newest commit by itself
    (`own_commit`), which a later message does not replace. Raises on a fault."""
    name = str(hook.get('tool_name') or '')
    ti: Any = hook.get('tool_input')
    fp: Any = cast(Json, ti).get('file_path') or cast(Json, ti).get('notebook_path') if isinstance(ti, dict) else None
    what = None
    if name == 'SendMessage':
        what = 'a sent message'
    elif name in SPAWN_TOOLS:
        what = 'a spawn'
    elif name in WRITE_TOOLS and isinstance(fp, str) and fp and root and inside(root, fp) \
            and not same_file(fp, sfile):
        what = 'a write of ' + os.path.relpath(os.path.abspath(fp), os.path.abspath(root)).replace(os.sep, '/')
    elif name in SHELL_TOOLS:
        rec = shell_record(st, hook, root, sfile)
        old: Any = st.get('record')
        old_at: Any = cast(Json, old).get('at') if isinstance(old, dict) else None
        if rec and not (isinstance(old_at, (int, float)) and old_at > rec['at']):
            st['record'] = rec
        if rec and words_on(root) and rec['at'] >= times(own_commit(st)).get('at', 0.0):
            st['own_commit'] = rec
    if what:
        st['record'] = {'at': time.time(), 'what': what[:WHY_MAX]}
    if name in WRITE_TOOLS and isinstance(fp, str) and fp and words_on(root) and (real := project_path(root, fp)):
        st['wrote'] = {**times(st.get('wrote')), real: time.time()}


# A commit made in a shell (gate 1; consult atrio-20261218-1, its forward line of 2026-12-19, and ruling 83). The
# gauge never reads the command or the call's response: it reads HEAD before and after the call, and judges each new
# commit by what it is. One git call before, one after, and a third only when HEAD moved. Every git fault (no git,
# no repository, an unborn or detached HEAD, a timeout) means no record, never a raise into the hook.
# THE NAMED LIMIT (accepted, ruling 83): the gauge cannot tell which window made a commit. Two seats whose write lists
# share a path, with shell calls open at the same moment, can each count the other's commit. The cost is one needless
# update of a state file; it never hides a record. The exact cure, a git post-commit hook that logs the commit under
# the shell's session id, waits for the event logs to show this limit biting.
# Known misses besides (never another role's commit counted): a commit in a background shell call, in another
# worktree or via `git -C`, a commit followed by a branch switch back in the same call, a snapshot lost when the state
# lock is busy.

def checkout_of(folder: str) -> str | None:
    """The nearest folder, from this one upward, that holds a `.git` (a directory, or a file in a worktree)."""
    d = os.path.abspath(folder)
    while True:
        if os.path.exists(os.path.join(d, '.git')):
            return d
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up


def in_git_repo(root: str) -> bool:
    """A cheap check before any git call: a `.git` in the root or above it."""
    return checkout_of(root) is not None


def git_head(root: str) -> str | None:
    """HEAD's commit when HEAD is on a branch; None when it is unborn or detached, or git cannot say. Never raises."""
    try:
        r = gauge_git(['rev-parse', 'HEAD', '--symbolic-full-name', 'HEAD'], root, SHELL_GIT_TIMEOUT_S)
    except Exception:  # noqa: BLE001 - no git, a timeout: no record
        return None
    lines = r.stdout.decode('utf-8', 'replace').split()
    if r.returncode or len(lines) != 2 or not lines[1].startswith('refs/heads/') \
            or not re.fullmatch(r'[0-9a-f]{40,64}', lines[0]):
        return None
    return lines[0]


def shell_start(st: Json, hook: Json, root: str) -> None:
    """The pre-tool hook of a shell call: keep HEAD and the time under the call's id, for its post-tool hook. Snapshots
    whose post-tool hook never came are dropped after SHELL_KEEP_S, and only the newest SHELL_KEEP_N are kept. Outside a
    git repository no git runs."""
    now = time.time()
    kept: Any = st.get('shell_heads')
    snaps: Json = {k: v for k, v in cast(Json, kept).items()
                   if isinstance(v, dict) and isinstance(v.get('at'), (int, float)) and now - v['at'] < SHELL_KEEP_S} \
        if isinstance(kept, dict) else {}
    head = git_head(root) if root and in_git_repo(root) else None
    if head:
        snaps[str(hook.get('tool_use_id') or '')] = {'head': head, 'at': now}
    if len(snaps) > SHELL_KEEP_N:
        snaps = dict(sorted(snaps.items(), key=lambda kv: kv[1]['at'])[-SHELL_KEEP_N:])
    if snaps:
        st['shell_heads'] = snaps
    else:
        st.pop('shell_heads', None)


def path_matches(rel: str, pattern: str) -> bool:
    """A repo-relative name against a write-list pattern, with exact case: `*` within one part, `**` for any number of
    parts (as the guard's PurePosixPath.full_match)."""
    def m(ps: list[str], ss: list[str]) -> bool:
        if not ss:
            return not ps
        if ss[0] == '**':
            return any(m(ps[i:], ss[1:]) for i in range(len(ps) + 1))
        return bool(ps) and fnmatch.fnmatchcase(ps[0], ss[0]) and m(ps[1:], ss[1:])
    return m(rel.split('/'), pattern.split('/'))


def seat_write_list(root: str, role: str, seat: str | None) -> list[str] | None:
    """This seat's own write list in the guard's config (`.claude/atrio.json`, `write_allowlist`: the role's key, else
    the one key of its seat kind), `{seat}` filled in; None when there is no such config or list, and then every
    commit counts."""
    table: Any = read_json(os.path.join(root, '.claude', 'atrio.json')).get('write_allowlist')
    if not isinstance(table, dict):
        return None
    table = cast(Json, table)
    pats: Any = table.get(role)
    if pats is None:
        keys = [k for k in table if seat_of(k) and seat_of(k) == seat_of(role)]
        pats = table[keys[0]] if len(keys) == 1 else None
    if not isinstance(pats, list) or not all(isinstance(p, str) for p in cast(list[Any], pats)):
        return None
    name = seat or seat_of(role)
    return [p.replace('{seat}', name) if name else p for p in cast(list[str], pats)]


def shell_record(st: Json, hook: Json, root: str, sfile: str) -> Json | None:
    """The post-tool hook of a shell call: the record its commits make, or None. A new commit counts when it is in the
    range from HEAD before the call to HEAD after it, is not a merge, has its committer time inside the call's window,
    and touches a path of this seat's own write list other than the state file (any path but the state file when the
    project has no guard config). The commits are read newest first; the first that carries the state file ends the
    walk with no record, for that state file covers itself and every commit older in the range. Otherwise the record's
    time is the newest counting commit's, and never before the call began; but when the state file on disk is still
    the one committed (`committed`: last committed in or before this call, not rewritten since), its content is older
    than the counting commit and cannot cover it, so the record is timed at the call's end, past any write of the
    state file in the call. A commit time is cut to the second: without this, a state file committed and then a
    decision committed in the same second would look current. That extra git call runs only when a record is found;
    if it fails, the commit's time stands. Open case, not closed here: a state file written but not committed earlier
    in the same call, in the decision commit's second (also staged and not committed, or untracked), is not seen; the
    record is timed at that commit's second and the state write can pass as current."""
    snaps: Any = st.get('shell_heads')
    snap: Any = cast(Json, snaps).pop(str(hook.get('tool_use_id') or ''), None) if isinstance(snaps, dict) else None
    if isinstance(snaps, dict) and not snaps:
        st.pop('shell_heads', None)
    if not isinstance(snap, dict) or not root:
        return None
    before, start = cast(Json, snap).get('head'), cast(Json, snap).get('at')
    if not isinstance(before, str) or not isinstance(start, (int, float)):
        return None
    after = git_head(root)
    if not after or after == before:
        return None
    end = time.time()
    try:
        r = gauge_git(['-c', 'core.quotePath=false', 'log', '--no-merges', '--no-renames',
                       f'--max-count={SHELL_LOG_MAX}', '--format=%x01%h %ct', '--name-only', f'{before}..{after}',
                       '--'], root, SHELL_GIT_TIMEOUT_S)
    except Exception:  # noqa: BLE001 - no git, a timeout: no record
        return None
    if r.returncode:
        return None
    srel = os.path.relpath(os.path.abspath(sfile), os.path.abspath(root)).replace(os.sep, '/')
    allow = seat_write_list(root, str(st.get('role') or ''), cast(Any, st.get('seat')) or None)
    for chunk in r.stdout.decode('utf-8', 'replace').split('\x01'):  # newest first
        lines = [x.strip() for x in chunk.splitlines() if x.strip()]
        head = lines[0].split() if lines else []
        if len(head) != 2 or not head[1].isdigit():
            continue
        short, ct = head[0], int(head[1])
        if srel in lines[1:]:
            return None  # the state file committed with or after every older commit of the range
        if not int(start) <= ct <= end + 1:
            continue  # committed outside this call: an older commit brought in, or a clock that is not this one
        paths = [p for p in lines[1:] if p != srel]
        if any(allow is None or any(path_matches(p, x) for x in allow) for p in paths):
            at = max(float(ct), float(start))
            try:
                if committed(os.path.abspath(sfile), SHELL_GIT_TIMEOUT_S):
                    at = max(at, end)  # its content predates this commit, whatever its file time says
            except Exception:  # noqa: BLE001 - git cannot say: the commit's time stands
                pass
            return {'at': at, 'what': f'a commit in a shell ({short})'}
    return None


def record_after(st: Json, sfile: str, since: float = 0.0) -> Json | None:
    """The newest record (note_record) when it is newer than `since` and than the state file's last write; None when
    the state file is current. A missing state file is older than any record."""
    rec: Any = st.get('record')
    at: Any = cast(Json, rec).get('at') if isinstance(rec, dict) else None
    if not isinstance(at, (int, float)) or at <= since:
        return None
    return cast(Json, rec) if not os.path.isfile(sfile) or os.path.getmtime(sfile) < at else None


# Gate 1 with the words of 2.10 (ticket T-5). THE NAMED LIMITS: a file of the main checkout that only a shell command
# changed is not seen, nor a worktree touched by shell alone; a file never to be committed is asked about once after each
# change; a role that began a file and gave the worktree to an agent is asked once about the agent's open work.

def times(v: Any) -> dict[str, float]:
    """A table of names and times from the state; what is no such pair (no name, a name with a NUL, a number no clock
    gives) is left out."""
    return {k: float(t) for k, t in cast(Json, v).items() if k and '\0' not in k and isinstance(t, (int, float))
            and abs(t) <= sys.float_info.max} if isinstance(v, dict) else {}


def own_commit(st: Json) -> Json | None:
    """The newest commit of the role's own (note_record). One whose time no clock can show is a damaged entry and counts
    as none: it would make every later stop fault, and no newer commit would take its place."""
    rec: Any = st.get('own_commit')
    try:
        clock(cast(Json, rec)['at'])
    except (TypeError, KeyError, ValueError, OverflowError, OSError):
        return None
    return cast(Json, rec)


class UnreadCheckout(Exception):
    """Checkouts that could not be looked at: their folders, then the reasons."""


Work = tuple[list[tuple[str, float, list[str]]], dict[str, float], int, dict[str, str]]


def own_worktree(top: str, root: str) -> bool:
    """Whether the checkout is a worktree beside the one the project folder lies in. In that one the other roles write
    too, and a submodule or a nested repository is taken as shared as well: there only the role's own files count."""
    home = checkout_of(os.path.realpath(root))
    if home and os.path.samefile(top, home) or not os.path.isfile(os.path.join(top, '.git')):
        return False
    with open(os.path.join(top, '.git'), 'rb') as f:
        return b'/worktrees/' in f.read().replace(b'\\', b'/')


def open_files(top: str, own: dict[str, float], whole: bool) -> list[str]:
    """What is not committed in the checkout: the role's `own` files, the newest first, and with `whole` every other
    changed or new file after them. An ignored file does not count. Raises when git cannot say."""
    def key(name: str) -> str:
        return unicodedata.normalize('NFC', name).casefold()
    names = {p: os.path.relpath(p, top).replace(os.sep, '/') for p in sorted(own, key=lambda p: -own[p])}
    # icase: a file tool may have been given another letter case than git holds; `same` then tells two files apart
    specs = [] if whole else [f':(top,literal,icase){n}' for n in names.values()]
    out = git_status(['-z', '--untracked-files=all', '--no-renames', '--',
                      *(specs if sum(map(len, specs)) < PATHSPEC_CHARS else [])], top, SHELL_GIT_TIMEOUT_S)
    found = [os.fsdecode(x[3:]) for x in out.split(b'\0') if len(x) > 3]
    by_key: dict[str, list[str]] = {}
    for n in found:
        by_key.setdefault(key(n), []).append(n)

    def same(p: str, n: str) -> bool:
        try:
            return names[p] == n or os.path.samefile(p, os.path.join(top, n))
        except OSError:  # one of them is gone
            return False
    mine: dict[str, str] = {}
    for p in names:
        for n in by_key.get(key(names[p]), []):
            if same(p, n):
                mine.setdefault(n, p)  # two spellings of one file: the newer write counts
    others = [os.path.normpath(os.path.join(top, n)) for n in found if n not in mine] if whole else []
    return list(mine.values()) + others


def open_work(st: Json, root: str) -> Work:
    """What the role wrote and has not committed: for each checkout asked that is not clean, (its folder, the time of the
    newest write that counts, the open files); the list of written files as it stands after the look; how many checkouts
    were left for a later turn; and each checkout that could not be looked at, with the reason: its files stay on the
    list, and the others are judged. No git runs when the list is empty. Changes nothing."""
    groups: dict[str, dict[str, float]] = {}
    for p, at in times(st.get('wrote')).items():
        if (top := checkout_of(os.path.dirname(p))):  # a file in no repository has nowhere to be committed
            groups.setdefault(top, {})[p] = at
    asked, failed = times(st.get('open_asked')), times(st.get('open_failed'))

    def turn(t: str) -> tuple[int, float]:
        """First a write not yet asked about, the newest first; then what could not be read since its newest write, the
        longest ago first, so that a few such checkouts do not take every look; then what was asked about."""
        newest = max(groups[t].values())
        if newest <= asked.get(t, 0.0):
            return 2, -newest
        return (1, failed[t]) if failed.get(t, 0.0) >= newest else (0, -newest)
    order = sorted(groups, key=turn)
    left = {p: at for t in order[CHECKOUTS_MAX:] for p, at in groups[t].items()}
    found: list[tuple[str, float, list[str]]] = []
    unread: dict[str, str] = {}
    for top in order[:CHECKOUTS_MAX]:
        own = groups[top]
        try:
            whole = own_worktree(top, root)
            files = open_files(top, own, whole)
        except Exception as e:  # noqa: BLE001 - one checkout's fault does not hide the others
            unread[top] = f'{type(e).__name__}: {e}'
            left.update(own)
            continue
        if not files:
            continue
        kept = {p: own[p] for p in files if p in own}
        newest = max((own if whole else kept).values())
        # a worktree whose open files are all the shell's keeps one on the list, so that it is looked at until clean
        left.update(kept or {files[0]: newest})
        found.append((top, newest, files))
    return found, left, max(0, len(order) - CHECKOUTS_MAX), unread


def gate1_words(st: Json, sid: str, role: str, spec: Json, root: str, sfile: str, again: bool, why: list[str],
                work: Work) -> None:
    """Gate 1's reasons with the words of 2.10, added to `why`: the open work (open_work), and the state file when the
    last reading is over STATE_ASKED_OVER and a commit of the role's own is newer than it. Each is said once for each
    newest write, or commit; after that, or under `again`, it lets the turn end and is logged as a miss, once.
    A checkout that could not be read counts as having nothing open, and is said once (`open_unread_said`)."""
    found, st['wrote'], more, unread = work
    asked, missed = times(st.get('open_asked')), times(st.get('open_missed'))
    if more:
        say_later(st, log_event(st, sid, role, 'checkouts left', {'gate': 1, 'call': 'stop', 'left': more}, say=False))
    new = [x for x in found if not again and x[1] > asked.get(x[0], 0.0)]
    held = [x for x in found if x not in new]
    top = os.path.realpath(root)
    if unread:
        told = times(st.get('open_unread_said'))
        order = sorted(unread, key=lambda t: t in told)  # the ones not said yet first
        names: list[str] = []
        for t in order:  # the folders before the reasons, whole; one with no room here is said at a later stop
            name = os.path.relpath(t, top).replace(os.sep, '/')
            if names and len(', '.join([*names, name])) > UNREAD_CHARS:
                break
            names.append(name)
        more_s = f' and {len(order) - len(names)} more' if len(order) > len(names) else ''
        fault = UnreadCheckout(f'{", ".join(names)}{more_s}: ' + '; '.join(dict.fromkeys(unread[t] for t in order)))
        say_later(st, gate_fault(st, sid, role, 1, fault, 'Gate 1 took '
                                 + ('that checkout' if len(order) == 1 else 'those checkouts')
                                 + ' as having nothing open.', say=order[0] not in told))
        st['open_unread_said'] = {**told, **dict.fromkeys(order[:len(names)], time.time())}

    def named(some: list[tuple[str, float, list[str]]]) -> tuple[list[str], int]:
        files = [f for x in some for f in x[2]]
        return [os.path.relpath(f, top).replace(os.sep, '/') for f in files[:OPEN_NAMED]], len(files)
    if new:
        files, n = named(new)
        why.append('work of yours is not committed: ' + ', '.join(files)
                   + (f' and {n - len(files)} more' if n > len(files) else '')
                   + ': commit it on its branch, or take it back, but leave a file an agent is still working on')
    rec = record_after({'record': own_commit(st)}, sfile) if (saved_reading(st) or 0) > STATE_ASKED_OVER else None
    done = times({'at': st.get('blocked_for')}).get('at', 0.0)
    ask = rec is not None and not again and rec['at'] > done
    if rec and ask:
        st['blocked_for'] = rec['at']
        st.pop('missed_for', None)
        why.append(f'your state file {spec["state_file"]} is older than your own work ({rec.get("what")} at '
                   f'{clock(rec["at"])}) and this window is over {STATE_ASKED_OVER} tokens: bring it up to date in '
                   'place, commit and push it')
    for x in new:
        asked[x[0]] = x[1]
        missed.pop(x[0], None)  # an unblocked miss before the block does not hide the one after it
    if not why:  # a stop that is blocked has let nothing through
        for x in held:
            if x[1] > missed.get(x[0], 0.0):
                files, n = named([x])
                say_later(st, log_event(st, sid, role, 'gate miss', {
                    'gate': 1, 'call': 'stop', 'open': n, 'files': files, 'blocked': x[1] <= asked.get(x[0], 0.0)},
                    say=False))
                missed[x[0]] = x[1]
        if rec and rec['at'] > times({'at': st.get('missed_for')}).get('at', 0.0):
            say_later(st, log_event(st, sid, role, 'gate miss', {
                'gate': 1, 'call': 'stop', 'record': rec.get('what'), 'blocked': rec['at'] <= done}, say=False))
            st['missed_for'] = rec['at']
    # a checkout with nothing left on the list is forgotten
    tops = {checkout_of(os.path.dirname(p)) for p in st['wrote']}
    st['open_asked'] = {k: v for k, v in asked.items() if k in tops}
    st['open_missed'] = {k: v for k, v in missed.items() if k in tops}
    failed = {**times(st.get('open_failed')), **dict.fromkeys(unread, time.time())}
    st['open_failed'] = {k: v for k, v in failed.items() if k in tops}


def clock(t: Any) -> str:
    return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime('%H:%M:%S UTC')


def gate1(st: Json, sid: str, role: str, spec: Json, root: str, again: bool = False) -> list[str]:
    """Gate 1, the turn's end: why the turn may not end yet. While booting with the boot gate on, the boot's checks
    (gate 6); for a role with a state file, a state file older than this turn's newest record. `again` is the
    harness's `stop_hook_active`: no block at all then. Each reason blocks once. The boot's reason blocks once for each
    boot (`boot_blocked`, cleared when a boot starts); a later stop in that boot lets the turn end and logs a
    miss. A record blocks once (`blocked_for` keeps its time, so this holds with or without the flag): a stop that
    finds it still newer than the state file after its block, or under the flag, lets the turn end and logs a miss,
    when nothing else blocks that stop. With the words of 2.10 gate1_words() takes the place of the record's reason.
    Raises on a fault."""
    why: list[str] = []
    boot_let = 0
    sfile = state_file_of(root, spec)
    # looked at first: a fault in it must not use up the boot's one block
    work = open_work(st, root) if sfile and words_on(root) else None
    if spec.get('boot_gate') is True and st.get('cycle') == 'booting':
        miss = boot_missing(st, sid, role)  # a log that cannot answer raises: the gate's fault lets the turn end
        if miss and (again or st.get('boot_blocked')):
            boot_let = len(miss)  # logged below, once the record check has said nothing blocks this stop
        elif miss:
            st['boot_blocked'] = True
            why.append('the boot is not done: ' + '; '.join(miss) + '; then run booted')
    if sfile and work:
        gate1_words(st, sid, role, spec, root, sfile, again, why, work)
    rec = record_after(st, sfile, float(st.get('stop_at') or 0)) if sfile and not work else None
    if rec:
        done: Any = st.get('blocked_for')
        blocked = isinstance(done, (int, float)) and rec['at'] <= done
        if again or blocked:
            if not why:  # a stop that is blocked for another reason has not let the record through
                say_later(st, log_event(st, sid, role, 'gate miss',
                                        {'gate': 1, 'call': 'stop', 'record': rec.get('what'), 'blocked': blocked},
                                        say=False))
        else:
            st['blocked_for'] = rec['at']
            why.append(f'your state file {spec["state_file"]} is older than this turn\'s newest record '
                       f'({rec.get("what")} at {clock(rec["at"])}): bring it up to date in place, commit and push it')
    if boot_let and not why:  # a stop that is blocked for the record has let nothing through
        say_later(st, log_event(st, sid, role, 'gate miss', {'gate': 1, 'call': 'stop', 'boot': True,
                                                             'missing': boot_let}, say=False))
    return why


def stop_hook(hook: Json, sid: str) -> str | None:
    """The Stop hook: gate 1. Returns the reason that keeps the turn going, or None to let it end. One block for each
    record, kept by the gauge itself, and none while the turn already goes on because of a stop hook
    (`stop_hook_active`), so it never loops. The boot's reason blocks once for each boot. A let-through with a reason
    still open is logged as a miss (gate1()).
    A turn that ends closes its records: the next turn's gate 1 looks only at records made after it."""
    roles: Any = project_config(hook).get('roles')
    if not isinstance(roles, dict):
        return None
    path = state_path(sid)
    st = read_state(path)
    role = str(st.get('role') or '')
    spec: Any = cast(Json, roles).get(role)
    if not role or not isinstance(spec, dict):
        return None
    st.setdefault('seen', {})['stop'] = time.time()
    why: list[str] = []
    try:
        why = gate1(st, sid, role, seat_spec(cast(Json, spec), st, role), hook_root(hook),
                    bool(hook.get('stop_hook_active')))
    except Exception as e:  # noqa: BLE001 - a gate fails open
        say_later(st, gate_fault(st, sid, role, 1, e))
    if why:
        write_json(path, st)  # saved before the log says so; a failure lets the turn end
        say_later(st, log_event(st, sid, role, 'refused', {'gate': 1, 'call': 'stop', 'why': why}))
        if (line := save_rest(path, st, role)):  # the block is saved: a failure here does not cancel it
            say_aside(path, line)
    else:
        st['stop_at'] = time.time()
        write_json(path, st)
    return (f'[roleopt {role}] the turn does not end yet (gate 1, said once for each reason): ' + '; '.join(why)
            + '. Then end the turn.') if why else None


def gate_cycle(st: Json, spec: Json) -> str:
    """The cycle's state as gates 2 and 4 take it (gate 5 goes by the size, and asks this only about
    `handed-off`). With the boot gate on, only `booted` ends a boot, so a role that never runs it stays `booting` past
    the lines; while booting, the gates take the line its reading has crossed
    (`boot_line`), or the one a resume left (`resume_from`). The state itself stays `booting`, so gate 6 still holds."""
    cyc = cycle_of(st)
    if cyc != 'booting' or spec.get('boot_gate') is not True:
        return cyc
    if st.get('handed_off'):
        return 'handed off'
    for key in ('boot_line', 'resume_from'):
        if st.get(key) in ('warned', 'at the line'):
            return str(st[key])
    return cyc


def gate2(st: Json, sid: str, role: str, facts: Json, trigger: Any, oldtonew: str, spec: Json) -> str | None:
    """Gate 2, the compaction, at the line only: an automatic compaction during a turn, past the short-step line and
    before `handed-off`, is held (the hold's text returned) at most GATE2_HOLDS times; every later try is let through
    and logged as a miss. The count is not cleared here: only where the cycle moves on (the compaction's
    session-start, or `handed-off`), so a miss never starts the bound again. An idle compaction is never held (probe
    P5: it cannot be tested headless), nor a manual one. A held try did not happen: the state goes back at once, or,
    where that write fails, at the next tool call. Raises on a fault, and only before the hold is counted."""
    left = st.get('compact_from')
    past = gate_cycle({**st, 'cycle': left}, spec) if left == 'booting' else left
    if trigger != 'auto' or facts.get('kind') != 'at the line' or st.get('handed_off') \
            or past not in ('warned', 'at the line'):
        return None
    n = int(st.get('holds') or 0)
    if n >= GATE2_HOLDS:
        say_later(st, log_event(st, sid, role, 'gate miss', {'gate': 2, 'call': 'compaction', 'holds': n}, say=False))
        return None
    count = {'holds': n + 1, 'held': n + 1}
    write_json(state_path(sid), {**st, **count})  # a hold the state cannot count is no hold: its bound would never come
    st.update(count)
    log_event(st, sid, role, 'refused', {'gate': 2, 'call': 'compaction', 'hold': n + 1, 'of': GATE2_HOLDS}, say=False)
    try:
        set_cycle(st, sid, role, left_state(st, 'compact_from'), 'no compaction', listed=True, detail={'by': 'gate 2'},
                  say=False)
    except OSError as e:  # the hold is counted, so it is given; the next tool call finds the state to go back to
        st.update(cycle='compacting', compact_from=left)
        say_later(st, unsaved(role, e, 'The hold stands; the state goes back at the next tool call.'))
    return (f'roleopt {role}: the compaction is held for the hand-over (gate 2, hold {n + 1} of {GATE2_HOLDS}): '
            f'run /{oldtonew} in place now; it ends with handed-off.')


def log_writable(sid: str) -> None:
    """Raises when the session's event log cannot be written. The boot's checks are read from that log, and `booted`
    can only be passed through it: a gate that holds a booting window on them first asks this, so that a log that
    cannot answer is the gate's fault, which lets the call through, never a hold with no way out."""
    with open(events_path(sid), 'ab'):
        pass


def gate4(st: Json, sid: str, role: str, spec: Json, sfile: str | None) -> str | None:
    """Gate 4, the spawn: for a role with a state file, from the short-step line to `handed-off` none for a TL (the
    drain), and none for the others while the state file is older than the short-step line, booting or not; and no
    spawn while booting with the boot gate on. The line's rule comes first: it needs no event log. A state still
    `compacting` at a tool call is judged as the one it left: that compaction did not happen. Raises on a fault."""
    if st.get('cycle') == 'compacting' and st.get('compact_from') and not st.get('handed_off'):
        st = {**st, 'cycle': st['compact_from']}  # a copy: the post-tool hook is what puts the state back
    why = drain_refusal(st, role, spec, sfile) if sfile and gate_cycle(st, spec) in ('warned', 'at the line') else None
    if why:
        return why
    if spec.get('boot_gate') is True and st.get('cycle') == 'booting':
        boot_log(st, sid)  # a log that cannot answer for the boot raises: the gate's fault lets the spawn run
        return 'no spawn while booting (gate 4): end the boot first, with booted once its checks are in the records'
    return None


def drain_refusal(st: Json, role: str, spec: Json, sfile: str) -> str | None:
    """Gate 4's rule past the short-step line."""
    if seat_of(role) == 'tl':
        return (f'no spawn from {NAMES["warning"]} to the hand-over (gate 4): drain your sub-agents and hand over; '
                'the window that boots again spawns')
    warned: Any = st.get('warned_at')
    if not os.path.isfile(sfile) or (isinstance(warned, (int, float)) and os.path.getmtime(sfile) < warned):
        return (f'no spawn while your state file {spec["state_file"]} is older than {NAMES["warning"]} (gate 4): '
                'bring it up to date in place, then spawn')
    return None


def read_tokens(path: str, offset: Any, limit: Any, room: int) -> int | None:
    """About how many tokens a Read of these lines adds, counted until it passes `room`; None for a file this does not
    size (missing, not text, or more than READ_SCAN_MAX bytes to scan)."""
    if os.path.splitext(path)[1].lower() in NOT_TEXT or not os.path.isfile(path):
        return None
    lo = int(offset) if _posint(offset) else 1
    hi = lo + (int(limit) if _posint(limit) else READ_DEFAULT_LINES)
    size = scanned = 0
    with open(path, 'rb') as f:
        # read in pieces of at most 1 MiB, so one huge line is never held whole; a piece counts as a line
        for i, raw in enumerate(iter(lambda: f.readline(1 << 20), b''), 1):
            scanned += len(raw)
            if i >= hi or scanned > READ_SCAN_MAX:
                return size // BYTES_PER_TOKEN if i >= hi else None
            if i >= lo:
                size += len(raw) + LINE_BYTES
                if size // BYTES_PER_TOKEN > room:
                    break
    return size // BYTES_PER_TOKEN


def gate_size(st: Json, hook: Json, faults: list[str]) -> tuple[int, int, str] | None:
    """What gate 5 judges on: (the size, the newest usage it rests on, 'exact', 'estimate' or 'saved'). It reads the
    transcript itself and never waits. Only the call's own entry makes a size exact, so a call with no id gets the
    estimate. Without a reading there, the one the last hook saved; None after a compaction with no reply since, or
    with no reading at all. A fault in the reading is added to `faults`."""
    transcript = str(hook.get('transcript_path') or '')
    call_id = str(hook.get('tool_use_id') or '') or NO_CALL_ID
    got = on_saved(look(transcript, call_id, faults), st) if transcript else None
    if got is not None:
        if got[0] == 'compacted':
            return None
        return got[2], got[1], 'exact' if got[0] == 'own' else 'estimate'
    used = saved_reading(st)
    return (used, used, 'saved') if used is not None else None


def gate5(st: Json, sfile: str, hook: Json, spec: Json, detail: Json, faults: list[str]) -> str | None:
    """Gate 5, the big read: from the short-step line to the hand-over line, a Read larger than the room left before
    the hand-over line is refused. It acts on the size, not on the state `warned`, which can be set late. Where only
    the estimate is over the hand-over line, no room is left. The state file is never refused, nor any read past an
    exact reading over the hand-over line, where the hand-over itself reads, nor one after `handed-off`; nor, while
    booting, the installation profile, which gate 6 asks to have read. A refusal notes in `detail` what it judged on.
    Raises on a fault."""
    if st.get('handed_off') or cycle_of(st) == 'handed off' or gate_cycle(st, spec) == 'handed off':
        return None
    ti: Any = hook.get('tool_input')
    fp: Any = cast(Json, ti).get('file_path') if isinstance(ti, dict) else None
    if not isinstance(fp, str) or not fp or same_file(fp, sfile):
        return None
    if st.get('cycle') == 'booting' and same_file(fp, profile_path()):
        return None
    ln: Any = st.get('lines')
    warn: Any = cast(Json, ln).get('warning') if isinstance(ln, dict) else None
    hand: Any = cast(Json, ln).get('hand_over') if isinstance(ln, dict) else None
    got = gate_size(st, hook, faults) if _posint(warn) and _posint(hand) else None
    if got is None:
        return None
    size, used, source = got
    if used >= hand or size < warn:
        return None
    room = max(0, hand - size)
    est = read_tokens(fp, cast(Json, ti).get('offset'), cast(Json, ti).get('limit'), room)
    if est is None or est <= room:
        return None
    detail.update(size_from=source, size=size)
    exact = f'the {room} tokens of room left before {NAMES["hand_over"]}'
    left = (exact if source != 'estimate' else
            f'{exact} (an estimate: this call carries no id)' if not hook.get('tool_use_id') else
            f'the room left before {NAMES["hand_over"]}, about {room} tokens (an estimate: this call\'s own entry is '
            'not in the transcript yet)')
    advice = 'Read it in parts, with offset and limit' if room else \
        (f'By that estimate {NAMES["hand_over"]} is reached: '
         'a read after your next two replies is judged on its own size')
    return f'this read is refused (gate 5): it adds more than {left}. {advice}'


def shell_pre(hook: Json, sid: str) -> None:
    """The pre-tool hook of a shell call, for a role with a state file: HEAD kept for gate 1 (shell_start). Another
    window's state is not touched. Never raises: a fault means no record for this call."""
    try:
        roles: Any = project_config(hook).get('roles')
        if not isinstance(roles, dict):
            return
        path = state_path(sid)
        st = read_state(path)
        role = str(st.get('role') or '')
        spec: Any = cast(Json, roles).get(role)
        root = hook_root(hook)
        if not role or not isinstance(spec, dict) or not state_file_of(root, seat_spec(cast(Json, spec), st, role)):
            return
        shell_start(st, hook, root)
        st.setdefault('seen', {})['pre-tool'] = time.time()
        try:
            write_json(path, st)
        except OSError as e:
            say_aside(path, unsaved(role, e))
    except Exception:  # noqa: BLE001 - the gate fails open: this call's commit is not seen
        return


def pre_tool_hook(hook: Json, sid: str) -> str | None:
    """The PreToolUse hook on the agent and read tools: gates 4 and 5. Returns the refusal, or None to let the call
    run. A role with neither a state file nor the boot gate is never refused and its state is not touched. On a shell
    tool it refuses nothing: it keeps HEAD for gate 1 (shell_pre)."""
    name = str(hook.get('tool_name') or '')
    if name in SHELL_TOOLS:
        shell_pre(hook, sid)
        return None
    if name not in SPAWN_TOOLS and name != 'Read':
        return None
    roles: Any = project_config(hook).get('roles')
    if not isinstance(roles, dict):
        return None
    path = state_path(sid)
    st = read_state(path)
    role = str(st.get('role') or '')
    spec: Any = cast(Json, roles).get(role)
    if not role or not isinstance(spec, dict):
        return None
    spec = seat_spec(cast(Json, spec), st, role)
    sfile = state_file_of(hook_root(hook), spec)
    if not sfile and spec.get('boot_gate') is not True:
        return None
    gate, why = (4 if name in SPAWN_TOOLS else 5), None
    detail: Json = {}
    faults: list[str] = []
    try:
        why = gate4(st, sid, role, spec, sfile) if gate == 4 else \
            gate5(st, sfile, hook, spec, detail, faults) if sfile else None
    except Exception as e:  # noqa: BLE001 - a gate fails open
        say_later(st, gate_fault(st, sid, role, gate, e))
    st.setdefault('seen', {})['pre-tool'] = time.time()
    write_json(path, st)  # a refusal is saved before the log says so; a failure lets the call run
    if why:
        say_later(st, log_event(st, sid, role, 'refused', {'gate': gate, 'call': name, 'why': [why], **detail}))
        if (line := save_rest(path, st, role)):  # the refusal is saved: a failure here does not cancel it
            say_aside(path, line)
    if faults:
        reading_fault(st, sid, role, hook, faults[0])
    return f'[roleopt {role}] {why}.' if why else None


def git_mark(root: str) -> float:
    """The newest write time among the project's git logs: a commit, a merge or a push on a branch, in any of its
    worktrees, appends to one of them. 0.0 when there are none (the project folder is no repository's main folder).
    Reads file times only; runs no git."""
    newest = 0.0
    for d, _, files in os.walk(os.path.join(root, '.git', 'logs')):
        for f in files:
            with contextlib.suppress(OSError):
                newest = max(newest, os.path.getmtime(os.path.join(d, f)))
    return newest


def step_measure(st: Json, sid: str, role: str, hook: Json, root: str, used: int, warn_at: int) -> str | None:
    """The step limit, measured after the fact (a step's size is known only once it ran): the context added since the
    last record, a sent message or a commit or push seen in the git logs after a shell call, and at most since the
    short-step line (`warn_at`), where the rule starts. Past that line, over the step limit, it logs a `step over` and
    says so once for the step. Raises on a fault."""
    name = hook.get('tool_name')
    record = name == 'SendMessage'
    if 'git_mark' not in st or name in ('Bash', 'PowerShell'):
        mark = git_mark(root) if root else 0.0
        record = record or ('git_mark' in st and mark > float(st['git_mark']))
        st['git_mark'] = mark
    frm: Any = st.get('step_from')
    if record or not isinstance(frm, int):
        st['step_from'] = used
        st.pop('step_over', None)
        return None
    frm = max(frm, warn_at)  # a step begun before the line is measured from the line
    added = used - frm
    if added <= S_TOKENS or st.get('step_over') or cycle_of(st) not in ('warned', 'at the line', 'handed off'):
        return None
    st['step_over'] = True
    said = log_event(st, sid, role, 'step over', {'added': added, 'limit': S_TOKENS, 'from': frm}, used)
    return '\n'.join(x for x in (
        f'[roleopt {role}] this step has added {added} tokens of context since its last record, over {NAMES["step"]} '
        f'({S_TOKENS} tokens) past {NAMES["warning"]}: make a record now (a commit, a push or a sent message), and '
        'keep each next step short.', said) if x)


def section(lines: list[str], title: str) -> list[str] | None:
    """The body of the section headed `title`, to the next heading of its level or above; None when there is none."""
    start = next((i for i, x in enumerate(lines) if x.lstrip().startswith('#')
                  and x.strip().lstrip('#').strip() == title), None)
    if start is None:
        return None
    level = len(lines[start].strip()) - len(lines[start].strip().lstrip('#'))
    body: list[str] = []
    for x in lines[start + 1:]:
        t = x.strip()
        if t.startswith('#') and len(t) - len(t.lstrip('#')) <= level:
            break
        body.append(x)
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    return body


def fit(lines: list[str], room: int) -> int:
    """How many whole lines, from the first, fit in `room` characters: a cut is always at a line's end."""
    n = used = 0
    for x in lines:
        if used + len(x) > room:
            break
        used += len(x)
        n += 1
    return n


def start_detail(sizes: Json, detail: Json) -> Json:
    """The session-start event's detail with the sizes of its text, and the line the role reads its state file on
    from (gate 6 reads it)."""
    out = {**detail, 'sizes': sizes}
    if 'read_from' in sizes:
        out['read_from'] = sizes['read_from']
    return out


def boot_body(line: str, role: str, spec: Json, root: str, sfile: str | None, board: str | None,
              sid: str = '') -> tuple[str, Json]:
    """The session-start hook's text, within TEXT_MAX less LOG_ROOM, in this order: the boot line; for the CTO's seat
    the front page's "Next for the CEO"; the head of the role's state file, cut at a line's end, naming the line to
    read on from; the board note, the first part dropped when room runs out. Returns the text and its sizes. A part
    that cannot be read is replaced by a line that says so: it never stops the boot line. Where the role's boot
    gate is on, the head gives the `booted` command to run once the file is read; where it is off, booted is not
    named (roles do not run it then)."""
    head = f'[roleopt {role}]'
    then = f' Then run booted: {booted_cmd(sid)}' if spec.get('boot_gate') is True and sid else ''
    parts, room = [line], TEXT_MAX - LOG_ROOM - len(line)
    sizes: Json = {'boot': len(line), 'next': 0, 'head': 0, 'board': 0, 'board_dropped': False}
    front: Any = spec.get('front_page')
    if seat_of(role) == 'cto' and isinstance(front, str) and front.strip() and root:
        try:
            body = section(text_lines(os.path.join(root, front)), NEXT_HEADING)
            if body:
                top = f'{head} the front page\'s "{NEXT_HEADING}" ({front}), to tell the CEO after your boot:\n'
                cut = f'\n[cut here for room: read the rest in {front}]'
                n = fit(body, room - len(top) - len(cut) - 1)
                text = top + ''.join(body[:n]).rstrip('\n') + (cut if n < len(body) else '')
                if n:
                    parts.append(text)
                    room -= len(text) + 1
                    sizes['next'] = len(text)
        except Exception as e:  # noqa: BLE001
            sizes['next_fault'] = f'{type(e).__name__}: {e}'[:WHY_MAX]
    if sfile:
        rel = str(spec.get('state_file'))
        sizes['read_from'] = 1
        try:
            lines = text_lines(sfile)
            total = len(lines)
            sizes['lines'] = total

            def top(k: int) -> str:
                return (f'{head} the head of your state file, {rel}: lines 1 to {k} of {total}. It is the record, '
                        f'the summary only a pointer. Read on from line {k + 1} with the Read tool.{then}\n')

            def end(k: int) -> str:
                return f'\n[the head of {rel} ends here: read on from line {k + 1}]'
            n = fit(lines, room - len(top(total)) - len(end(total)) - 1) if total else 0  # room for the longest numbers
            if total and n == total:
                text = (f'{head} your state file, {rel}, whole ({total} lines). It is the record, the summary only a '
                        f'pointer.{then}\n' + ''.join(lines).rstrip('\n') + f'\n[the end of {rel}]')
                sizes['read_from'] = total + 1
            elif n:
                text = top(n) + ''.join(lines[:n]).rstrip('\n') + end(n)
                sizes['read_from'] = n + 1
            elif total:
                text = f'{head} your state file, {rel} ({total} lines), had no room here: read it whole.'
            else:
                text = f'{head} your state file, {rel}, is empty.'
            sizes['head_lines'] = sizes['read_from'] - 1
        except FileNotFoundError:
            text = f'{head} your state file, {rel}, is missing: reconcile from git first.'
        except Exception as e:  # noqa: BLE001
            text = f'{head} your state file, {rel}, could not be read here ({type(e).__name__}): read it whole.'
            sizes['head_fault'] = f'{type(e).__name__}: {e}'[:WHY_MAX]
        parts.append(text)
        room -= len(text) + 1
        sizes['head'] = len(text)
    if board:
        if len(board) + 1 <= room:
            parts.append(board)
            sizes['board'] = len(board)
        else:
            sizes['board_dropped'] = True
    return '\n'.join(parts), sizes


def shell_cmd(verb: str, sid: str) -> str:
    """The command a role runs in its own shell: the gauge's `verb` with the session's first 8 id characters."""
    cmd = f'{EXE} {SELF}' if ' ' not in EXE + SELF else f'(in Bash) "{EXE}" "{SELF}"'
    return f'{cmd} {verb} {sid[:8]}'


def handed_off_cmd(sid: str) -> str:
    return shell_cmd('handed-off', sid)


def booted_cmd(sid: str) -> str:
    return shell_cmd('booted', sid)


class Hold(str):
    """The pre-compact hook's text when gate 2 holds the compaction: said on stderr, with exit HOLD_EXIT."""


def run(mode: str, hook: Json, may_hold: bool = False) -> str | None:
    sid = str(hook.get('session_id') or '')
    if not sid or hook.get('agent_id'):
        return None
    if mode in ('stop', 'pre-tool'):  # the gates' own hooks: a refusal, or nothing
        with Lock(state_path(sid) + '.lock') as held:
            try:
                why = (stop_hook if mode == 'stop' else pre_tool_hook)(hook, sid) if held else None
            except StateUnreadable:
                return None  # the gate fails open; a hook that carries a line says it
        return refused_line(hook, sid, why) if why and mode == 'pre-tool' else why
    note, seat, refused = claim(hook) if mode == 'prompt' else (None, None, False)  # before, and apart from, the state lock
    late = await_entry(hook, sid) if mode == 'post-tool' else None  # before the state lock too
    with Lock(state_path(sid) + '.lock') as held:
        try:
            # held elsewhere: skip one reading
            text = _run(mode, hook, sid, seat, refused, may_hold, late) if held else None
        except StateUnreadable as e:
            text = unreadable(mode, hook, sid, seat, refused, e) if held else None
    return text if not note else '\n'.join(t for t in (text, note) if t)


def line_crossed(hook: Json, sid: str) -> bool:
    """Whether a reading in the transcript, the call's own or where that is missing the newest before it, is at or over
    a line not yet said. Never by an estimate. False for a call with no id: no entry is known to be its own."""
    call_id = str(hook.get('tool_use_id') or '')
    unsaid = unsaid_lines(read_state(state_path(sid))) if call_id else []
    got = look(str(hook.get('transcript_path') or ''), call_id) if unsaid else None
    return got is not None and any(got[1] >= x for x in unsaid)


def refused_line(hook: Json, sid: str, why: str) -> str:
    """A refused call has no post-tool hook, where a line is said, so its refusal carries the line. The refusal `why` is
    decided and saved before this. The call's own entry is waited for outside the state lock, and a line that a real
    reading crosses follows on a new line. With no line due, no wait that ran out and no fault in the reading, the
    state stays as the refusal saved it. Whatever fails here, `why` stands and a later hook says the line."""
    try:
        late = await_entry(hook, sid, refused=True)
        if not late and not line_crossed(hook, sid):
            return why
        with Lock(state_path(sid) + '.lock') as held:
            said = _run_core('pre-tool', hook, sid, late=late) if held else None
        return f'{why}\n{said}' if said else why
    except Exception:  # noqa: BLE001 - the refusal stands
        return why


def unreadable(mode: str, hook: Json, sid: str, seat: str | None, refused: bool, e: StateUnreadable) -> str | None:
    """A hook that found its session's state file unreadable (under the state lock). The file is left as it is, and the
    fault is said once for those bytes, and again at a session-start, whose context has not heard it. A typed role
    command always says it, moves a file whose bytes are no state aside, and starts a new one, so the window is watched
    again. The pre-compact hook says nothing: its stdout is the summary's brief."""
    roles: Any = project_config(hook).get('roles')
    if mode == 'pre-compact' or not isinstance(roles, dict):
        return None
    words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
    typed = words[0][1:] if words and words[0].startswith('/') else ''
    said_at = e.path + '.said'
    command = isinstance(roles.get(typed), dict)
    if e.content and not refused and command:
        kept = e.path + '.unreadable'
        try:
            os.replace(e.path, kept)
        except OSError:
            pass  # it cannot be moved: it stays, and the line below says so
        else:
            with contextlib.suppress(OSError):
                os.remove(said_at)
            line = fault_line(typed, f'{e}'[:WHY_MAX * 2],
                              f'It is kept as {kept}, and a new state starts with this command: what the old one held '
                              '(the cycle, a hand-over) is lost.')
            return '\n'.join(t for t in (line, _run(mode, hook, sid, seat, refused)) if t)
    try:
        s = os.stat(e.path)
        stamp = f'{s.st_mtime_ns}:{s.st_size}'.encode()
    except OSError:
        stamp = b'?'
    if mode != 'session-start' and not command:
        with contextlib.suppress(OSError):
            with open(said_at, 'rb') as f:
                if f.read() == stamp:
                    return None
    with contextlib.suppress(OSError):
        with open(said_at, 'wb') as f:
            f.write(stamp)
    return fault_line(typed or 'gauge', f'{e}'[:WHY_MAX * 2],
                      'The file is left as it is and context is not being watched in this window: type this window\'s '
                      'role command again (and boot again if it was just compacted or resumed).')


def board_script(root: str) -> str | None:
    """The project's board check: an adopting project's copy, else this repository's own; None when it has neither."""
    return next((os.path.join(root, *rel.split('/')) for rel in BOARD_CHECKS
                 if os.path.isfile(os.path.join(root, *rel.split('/')))), None)


def board_note(root: str, head: str) -> str | None:
    """The note on the project's `atrio_check.py --board`: one line per stale record with its owner (at most
    BOARD_LINES, the rest counted), then a line counting the warnings. The count is read from the check's closing
    line, which carries "(N warnings)" with or without faults. None when there is neither a stale record nor a
    warning, or when the check is absent, fails or is slow. It never raises."""
    try:
        script = board_script(root)
        if not script:
            return None
        done = subprocess.run([sys.executable, '-I', script, '--board', '--project', root], capture_output=True,
                              timeout=BOARD_TIMEOUT_S, check=False)
        out = done.stdout.decode('utf-8', 'replace').splitlines()
        found = [x.strip()[len('STALE'):].strip() for x in out if x.startswith('STALE')]
        closing = next((x for x in reversed(out) if x.startswith(('FAIL  board records', 'ok    board records'))), '')
        counted = re.search(r'\((\d+) warnings?\)', closing)
        warned = int(counted.group(1)) if counted else 0
        if not found and not warned:
            return None
        lines = [x if len(x) <= BOARD_LINE_MAX else x[:BOARD_LINE_MAX - 3] + '...' for x in found[:BOARD_LINES]]
        if len(found) > BOARD_LINES:
            lines.append(f'and {len(found) - BOARD_LINES} more: run atrio_check.py --board')
        if warned:  # a warning is counted after the faults, so it never crowds one out
            lines.append(f'{warned} board warning{"s" if warned != 1 else ""} (a brief with no items: line): '
                         'run atrio_check.py --board to see them')
        title = 'stale board records, each with its owner; fix the ones you own at your next step' if found \
            else 'board warnings, none of them a fault'
        return f'{head} {title}:\n' + '\n'.join(lines)
    except Exception:  # noqa: BLE001 - a note about the board never fails a hook
        return None


def _run(mode: str, hook: Json, sid: str, seat: str | None = None, refused: bool = False,
         may_hold: bool = False, late: Json | None = None) -> str | None:
    if mode == 'session-start' and hook.get('source') in ('compact', 'resume'):
        # the board is looked at first: the session-start text is budgeted as a whole, and its note is dropped first
        return _run_core(mode, hook, sid, seat, refused, board=board_for(mode, hook, sid))
    text = _run_core(mode, hook, sid, seat, refused, may_hold=may_hold, late=late)
    if mode != 'prompt':
        return text
    ran, note = board_for(mode, hook, sid)
    if not ran:
        return text  # no board check here: the state is left exactly as it was
    try:
        path = state_path(sid)
        st = read_state(path)  # the core's own write is in it; ours adds one key
        st['board_at'] = time.time()
        write_json(path, st)
    except Exception:  # noqa: BLE001 - never fail the hook for the board's sake
        return text
    return '\n'.join(t for t in (text, note) if t) or None


def board_for(mode: str, hook: Json, sid: str) -> tuple[bool, str | None]:
    """(whether the board check ran, its note) for a role's hook: at the boot (its role command, and the re-boot after
    a compaction or a resume), and on a prompt when the last look is BOARD_EVERY_S old. Never raises."""
    try:
        st = read_state(state_path(sid))
        role = str(st.get('role') or '')
        roles: Any = project_config(hook).get('roles')
        if not role or not isinstance(roles, dict) or not isinstance(roles.get(role), dict):
            return False, None
        words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
        boot = mode == 'session-start' or bool(words and words[0] == '/' + role)
        if not boot and time.time() - float(st.get('board_at') or 0) < BOARD_EVERY_S:
            return False, None
        root = hook_root(hook)
        if not root or not board_script(root):
            return False, None
        return True, board_note(root, f'[roleopt {role}]')
    except Exception:  # noqa: BLE001 - never fail the hook for the board's sake
        return False, None


def role_files(st: Json, root: str, spec: Json) -> str | None:
    """Keep in the state the project folder (for the commands in the role's shell) and the role's state file (for the
    log's `state_file_written`); return the state file, None when the role has none."""
    if root:
        st['project'] = root
    sfile = state_file_of(root, spec)
    if sfile:
        st['state_file'] = sfile
    else:
        st.pop('state_file', None)
    return sfile


def boot_detail(spec: Json, detail: Json) -> Json:
    """A boot event's detail; a role whose boot gate is on, or that has a state file (gates 1, 2, 4 and 5 and the
    step limit's measure), says so, for `check`."""
    out = {**detail, 'boot_gate': True} if spec.get('boot_gate') is True else detail
    sf: Any = spec.get('state_file')
    return {**out, 'state_file': True} if isinstance(sf, str) and sf.strip() else out


def _run_core(mode: str, hook: Json, sid: str, seat: str | None = None, refused: bool = False,
              board: tuple[bool, str | None] = (False, None), may_hold: bool = False,
              late: Json | None = None) -> str | None:
    """One reading and what it says. In 'pre-tool' (refused_line, after a refusal) it takes the exact size and gives the
    lines, nothing else: any other thing to say is left to the next hook that carries it."""
    cfg = project_config(hook)
    roles: Any = cfg.get('roles')
    if not isinstance(roles, dict):
        return None
    roles = cast(Json, roles)
    path = state_path(sid)
    st = read_state(path)
    if seat:
        st['seat'] = seat
    logs: list[str] = []  # an event log fault, said once
    lost: list[str] = []  # a typed command's failed write; apart from `unkept`, so it holds back no crossing
    words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
    if words and words[0].startswith('/') and isinstance(roles.get(words[0][1:]), dict):
        typed = words[0][1:]
        other = bool(seat) and seat_kind(str(seat)) != seat_of(typed)  # the window holds another kind of seat
        was_role = st.get('role')
        if not (refused or other):  # a refused command takes no role
            st['role'] = typed
            if 'cycle' not in st:  # the role's first boot in this session
                st['transcript'] = str(hook.get('transcript_path') or '') or None
                tspec = seat_spec(cast(Json, roles[typed]), st, typed)
                role_files(st, hook_root(hook), tspec)
                if (said := set_cycle(st, sid, typed, 'booting', 'boot',
                                      detail=boot_detail(tspec, {'by': 'the typed command'}))):
                    logs.append(said)
        try:
            write_json(path, st)
        except OSError as e:
            if not was_role or st.get('role') != was_role:  # a role new here has no text of its own to give
                raise
            lost.append(unsaved(was_role, e))
    role = str(st.get('role') or '')
    spec: Any = roles.get(role)
    if not role or not isinstance(spec, dict):
        return None
    spec = seat_spec(cast(Json, spec), st, role)
    root = hook_root(hook)
    sfile = role_files(st, root, spec)
    gate6 = spec.get('boot_gate') is True
    if hook.get('transcript_path'):
        st['transcript'] = str(hook.get('transcript_path'))
    facts = _compaction(st, sid, role, hook, sfile) if mode == 'pre-compact' else {}  # told from the hooks before
    st.setdefault('seen', {})[mode] = time.time()
    # An old key, read for one release: a value that is no number is still a fault, and `status` notes the key. It
    # places no line.
    old_line = None if spec.get('hand_off_at') is None else int(spec['hand_off_at'])
    oldtonew = str(spec.get('oldtonew') or f'{role}-oldtonew')
    head = f'[roleopt {role}]'
    unkept: list[str] = []  # a failed state write, said after the hook's own text and never instead of it

    def move(was: Json, to: str, event: str, reading: int | None = None, detail: Json | None = None,
             listed: bool = False) -> bool:
        """set_cycle for a hook that still has its text to give. A change the state cannot take is undone (`was` is the
        state before it), so that the next hook makes it and logs it."""
        try:
            logs.append(set_cycle(st, sid, role, to, event, reading, detail, listed=listed) or '')
            return True
        except OSError as e:
            st.clear()
            why = f'the state file could not be written ({type(e).__name__})'
            st.update(was, last_fault={'at': time.time(), 'why': why})
            unkept.append(unsaved(role, e))
            return False

    def close(*said: str | None) -> str | None:
        """The hook's last write, then its text: a write that fails adds its fault line, and hides nothing. After a
        refusal the text is the line alone, and only once it is saved as said: else the next hook would say it again."""
        if mode == 'pre-tool':
            for x in (*logs, *unkept[:1]):
                say_later(st, x)
            try:
                write_json(path, st)
            except OSError:
                return None  # nothing is marked as said, so nothing is lost
            return '\n'.join(t for t in said if t) or None
        try:
            write_json(path, st)
        except OSError as e:
            unkept.append(unsaved(role, e))
        return '\n'.join(t for t in (*said, *logs, *(lost + unkept)[:1]) if t) or None

    if mode in ('prompt', 'post-tool'):  # the lines the gates' own hooks could not say
        logs.extend(str(x) for x in cast(list[Any], st.pop('pending', None) or []))
        logs.extend(take_aside(path))
        if (held := st.pop('held', None)) is not None:
            logs.append(f'{head} a compaction came past {NAMES["warning"]} and was held for your hand-over '
                        f'(gate 2, hold {held} '
                        f'of {GATE2_HOLDS}): run /{oldtonew} in place now. It ends by running: '
                        f'{handed_off_cmd(sid)}. After {GATE2_HOLDS} holds the compaction is let through without '
                        'one.')

    if mode == 'pre-compact':  # plain stdout: the summary's brief
        hold = None
        if sfile and may_hold:
            try:
                hold = gate2(st, sid, role, facts, hook.get('trigger'), oldtonew, spec)
            except Exception as e:  # noqa: BLE001 - a gate fails open
                say_later(st, gate_fault(st, sid, role, 2, e))
        if hold:
            if (line := save_rest(path, st, role)):  # the hold is counted: a failure here does not cancel it
                say_aside(path, line)
            return Hold(hold)
        write_json(path, st)
        if not st.get('handed_off'):
            return None  # nothing else holds this work: the default, full summary
        return (f'This window is /{role}. It handed over at its hand-over line and boots again from '
                'its newest hand-over right after this compaction. Keep the summary under 25 lines: '
                'the role, where the hand-over is, the step in flight, the task ids of agents still '
                'running, and only what was done or decided after the hand-over.')

    if mode == 'session-start':
        source = hook.get('source')
        if source not in ('compact', 'resume'):
            return None
        held = seats_held(root, sid) if root else []
        mine = held[0] if held else ''
        last = str(st.get('seat') or '')
        lastfile = os.path.join(seats_dir(root), f'{last}.json')
        if not mine and last and os.path.isfile(lastfile) and seat_holder(lastfile) is None:
            mine = last  # its file cannot be read: the state's note is all there is
        seat_s = f' It holds the {mine} seat.' if mine else ''
        if source == 'resume':  # no compaction: the state of the hand-over is left as it is
            text = (f'{head} this window was just resumed: boot again in place now, since a resume drops '
                    f'the skill\'s hooks.{seat_s} Invoke the {role} skill and follow its boot as an '
                    'in-place re-boot; this window and its running agents are its own.')
            cur = cycle_of(st)  # a compaction cut off by the resume did not happen: the state it left stands
            left = left_state(st, 'compact_from') if cur == 'compacting' else cur
            if left != 'booting':  # a resume during a boot: that boot's own end stands
                st['resume_from'] = left
            st.pop('boot_blocked', None)  # a boot starts: gate 1 may block it once
            text, sizes = boot_body(text, role, spec, root, sfile, board[1], sid)
            if board[0]:
                st['board_at'] = time.time()
            try:  # the order to boot is given whether or not the state can be written
                logs.append(set_cycle(st, sid, role, 'booting', 'session-start', listed=True,
                                      detail=boot_detail(spec, start_detail(sizes, {
                                          'source': source, 'chars': len(text), 'left': left}))) or '')
                logs.append(save_rest(path, st, role) or '')
            except OSError as e:
                logs.append(unsaved(role, e, unwatched(sid)))
            return '\n'.join(t for t in (text, *logs) if t)
        text = (f'{head} this window was just compacted: boot again in place now.{seat_s} Invoke the '
                f'{role} skill and follow its boot as an in-place re-boot; this window and its '
                'running agents are its own.')
        text += (' The newest hand-over is the record, the summary only a pointer.'
                 if st.get('handed_off') else
                 ' No hand-over was written before this compaction: reconcile with reality first.')
        if st.pop('compact_stale', None):
            text += (' An idle compaction found your state file older than your last records: they are not in it, '
                     'so reconcile it from git and your messages first.')
        text, sizes = boot_body(text, role, spec, root, sfile, board[1], sid)
        detail = boot_detail(spec, start_detail(sizes, {'source': source, 'chars': len(text),
                                                        'handed_off': bool(st.get('handed_off'))}))
        if board[0]:
            st['board_at'] = time.time()
        st.update(handed_off=False, fired=[], alarm=False)
        st.pop('handed_off_used', None)
        st.pop('warned_at', None)  # a new cycle: gate 3 measures the state file against its own warning
        st.pop('warned_booting', None)
        st.pop('floor_said', None)  # the re-boot is a new boot: the floor is checked again
        st.pop('boot_blocked', None)  # and gate 1 may block its boot once more
        st.pop('hoa_said', None)  # and so is the note on a role's old hand_off_at
        st.pop('resume_from', None)  # a compaction ends the cycle: its boot ends in working
        st.pop('compact_from', None)
        st.pop('boot_line', None)  # the old context's reading arms no gate of this boot
        rd: Any = st.get('reading')  # nor does gate 5 judge on it; its time stays, for `status`
        was: Any = cast(Json, rd).pop('used', None) if isinstance(rd, dict) else None
        for k in ('holds', 'held', 'step_from', 'step_over'):  # a new context: gate 2 and the step limit start again
            st.pop(k, None)
        try:  # the order to boot is given whether or not the state can be written
            logs.append(set_cycle(st, sid, role, 'booting', 'session-start', was, detail) or '')
            logs.append(save_rest(path, st, role) or '')
        except OSError as e:
            logs.append(unsaved(role, e, unwatched(sid)))
        return '\n'.join(t for t in (text, *logs) if t)

    if mode == 'post-tool' and st.get('cycle') == 'compacting':
        # A compaction's session-start comes before the window's next tool call: in a turn it compacts between two
        # requests, and an idle one swaps when the waking message comes, before the turn's tools. So a post-tool
        # hook still in compacting means the compaction did not happen (cancelled, failed, or held). A prompt hook
        # is no such sign: an idle compaction's waking prompt hook runs before its session-start.
        move(dict(st), left_state(st, 'compact_from'), 'no compaction', detail={'by': 'post-tool'}, listed=True)
    if mode == 'post-tool' and gate6 and st.get('cycle') == 'booting':
        logs.append(boot_step(st, sid, role, hook, sfile) or '')
    if mode == 'post-tool' and sfile:
        try:
            note_record(st, hook, root, sfile)
        except Exception as e:  # noqa: BLE001 - a gate fails open
            logs.append(gate_fault(st, sid, role, 1, e) or '')
    transcript = str(hook.get('transcript_path') or '')
    used = None
    if transcript and os.path.isfile(transcript):
        faults: list[str] = []
        seen = look(transcript, str(hook.get('tool_use_id') or ''), faults) \
            if mode in ('post-tool', 'pre-tool') else None
        own = seen is not None and seen[0] == 'own'
        used = seen[1] if seen is not None and own else used_tokens(transcript)
        broken = faults[0] if faults else late.get('fault') if late else None
        if broken:
            logs.append(reading_fault(st, sid, role, hook, str(broken), used) or '')
        elif late and not own:  # the reading stays the old one: no line is said from an estimate
            logs.append(log_event(st, sid, role, 'reading late', late, used) or '')
    if used is None:
        return close()  # keeps the note that this hook ran
    window, setting, source, why, note = capacity(cfg, role)
    if old_line is not None:
        note = joined(note, HAND_OFF_AT_NOTE)
    if env_setting():
        source = 'env'  # the variable beats every file: `status` says so
        note = joined(*(n for n in (note or '').split('; ') if n != OLD_KEYS_NOTE))  # no old key is read
    setting = effective_setting(window, setting)
    warn_at, hand_at, compaction = place_lines(setting)
    st.pop('pct', None)  # a percent kept by an older gauge: no line reads one now
    st['reading'] = {'used': used, 'at': time.time()}
    st['capacity'] = {'window': window, 'source': source}
    if note:
        st['capacity']['note'] = note  # not a fault: `status` shows it
    st['lines'] = {'warning': warn_at, 'hand_over': hand_at, 'compaction': compaction, 'setting': setting,
                   'gap': GAP_DEFAULT, 'below_floor': below_floor(setting)}
    if used >= warn_at and st.get('cycle') == 'booting' and not gate6:  # the boot ended with no `booted`
        move(dict(st), end_boot(st), 'boot implied', used, {'by': 'warning'}, listed=True)
    cyc = cycle_of(st)
    # With the boot gate on, only `booted` ends a boot: a line crossed while booting is logged after it, at the next
    # reading. What the window is told does not wait.
    # gate 3: the state file must be written after the first reading over the line. While booting with the boot gate
    # on, that reading is stamped at once, and the transition after `booted` keeps the stamp.
    if used >= warn_at and gate6 and cyc == 'booting' and 'warned_at' not in st:
        st.update(warned_at=time.time(), warned_booting=True)
    if gate6 and cyc == 'booting' and used >= warn_at:  # what gates 2 and 4 act on until `booted` (gate_cycle)
        st['boot_line'] = 'at the line' if used >= hand_at else 'warned'
    else:
        st.pop('boot_line', None)
    if used >= warn_at and cyc in ('working', 'booting') and not (gate6 and cyc == 'booting') and not unkept:
        if not st.pop('warned_booting', None):
            st['warned_at'] = time.time()
        if not move(dict(st), 'warned', 'warning', used):
            st['warned_booting'] = True  # the next reading makes the change and keeps this stamp
    if used >= hand_at and cycle_of(st) == 'warned' and not unkept:
        move(dict(st), 'at the line', 'hand-over line', used)
    if mode == 'post-tool' and sfile:
        try:
            logs.append(step_measure(st, sid, role, hook, root, used, warn_at) or '')
        except Exception as e:  # noqa: BLE001 - the measure fails open
            logs.append(gate_fault(st, sid, role, 5, e) or '')
    text = None
    ftext = None
    words_210 = cfg.get(WORDS_KEY) == WORDS
    drain = DRAIN_210 if words_210 else DRAIN
    if mode == 'pre-tool':
        pass  # a fault of the capacity is for the next hook that carries a line, and stays unsaid until then
    elif why:
        ftext = note_fault(st, role, f'cap:{why}', why,
                           f'It is using the setting the project\'s own keys or the built-in defaults give '
                           f'({setting} tokens) meanwhile.')
    else:
        st.pop('fault_sig', None)
    fired = [str(x) for x in cast(list[Any], st.get('fired') or [])]
    if st.get('handed_off'):
        # Claude Code compacts a harness gap under its setting: a reading at the setting itself most likely means it
        # did not. Gate 2 can delay a hand-over until the context already stands at the setting, and `handed-off`
        # saves no reading of its own: the first reading after it is the baseline and never alarms; a later one
        # must grow past it.
        base: Any = st.get('handed_off_used')
        grown = isinstance(base, int) and used > base
        if not isinstance(base, int):
            st['handed_off_used'] = used
        if used >= setting and grown and not st.get('alarm'):
            st['alarm'] = True
            text = (f'{head} handed over in place, but no compaction came by {used} tokens, past '
                    f'{NAMES["compaction"]} ({compaction} tokens) and {NAMES["setting"]} itself ({setting} tokens): '
                    f'the setting is probably not in force for this window. It comes from the launch flag '
                    f'`--autocompact`, from `autoCompactWindow` in the settings files for a panel window, or '
                    f'from the variable {AUTO_COMPACT_ENV}, which beats both. '
                    f'Tell the owner.')
    elif used >= hand_at and ('line' not in fired or used >= int(st.get('nag') or 0) + AGAIN_TOKENS
                              or mode == 'prompt'):
        jumped = 'soon' not in fired  # one reading went from below the warning to past the hand-over
        st['fired'], st['nag'] = ['soon', 'line'], used
        text = (f'{head} context {used} tokens used, past {NAMES["hand_over"]} ({hand_at} tokens): at the next '
                f'safe step run /{oldtonew} in place. It ends by running: {handed_off_cmd(sid)}. The compaction '
                f'follows, and this window boots again as /{role}.')
        if sfile and words_210:
            try:
                text += what_to_write(spec, root)
            except Exception as e:  # noqa: BLE001 - the line itself is said whatever happens here
                logs.append(gate_fault(st, sid, role, 3, e, 'The line is said without the headings.') or '')
        if jumped and seat_of(role) == 'tl':
            text += ' ' + drain
    elif used >= warn_at and 'soon' not in fired:
        st['fired'] = ['soon']
        text = (f'{head} context {used} tokens used, past {NAMES["warning"]}: {NAMES["hand_over"]} is at '
                f'{hand_at} tokens. Start no long step: from here start no step that adds more than '
                f'{NAMES["step"]}, {S_TOKENS} tokens of context, before its next record (a commit, a push or a sent '
                'message), and no big parallel reads, which can jump past the line before it is read.')
        if seat_of(role) == 'tl':
            text += ' ' + drain
    if mode == 'pre-tool':
        return close(text)
    ftext2 = None
    if below_floor(setting) and not st.get('floor_said'):
        st['floor_said'] = True
        ftext2 = (f'{head} {NAMES["setting"]} of this window ({setting} tokens) is below the floor: it puts '
                  f'{NAMES["hand_over"]} at {hand_at} tokens. A role needs {NAMES["boot"]} ({BOOT_TOKENS} tokens) '
                  f'and two of {NAMES["step"]} ({S_TOKENS} each) below {NAMES["hand_over"]}, so {NAMES["range"]} '
                  f'is at least {FLOOR_RANGE} tokens; with {NAMES["hand_room"]} ({M_TOKENS}), {NAMES["reserve"]} '
                  f'({RESERVE_TOKENS}) and {NAMES["gap"]} ({GAP_DEFAULT}) above it, {NAMES["setting"]} is at least '
                  f'{FLOOR_SETTING} tokens. The lines are kept as far as the setting allows. Work continues.')
    if old_line is not None and not st.get('hoa_said'):  # said once per boot, as the floor is; `status` keeps it
        st['hoa_said'] = True
        ftext2 = '\n'.join(x for x in (ftext2, f'{head} {HAND_OFF_AT_NOTE}.') if x)
    return close(ftext, ftext2, text)


def _compaction(st: Json, sid: str, role: str, hook: Json, sfile: str | None = None) -> Json:
    """The pre-compact hook's event: the kind, the trigger as given, the reading. Silent: its stdout is the
    summary's brief, so a log fault is kept in the state, and the session-start hook's own event says it. It never
    raises: the summary's brief must not depend on it."""
    try:
        if st.get('cycle') != 'compacting':  # a second try keeps the first's: the state the compaction left
            st['compact_from'] = cycle_of(st)
        used: Any = None
        with contextlib.suppress(Exception):  # the last reading the state holds then stands
            transcript = str(hook.get('transcript_path') or '')
            used = used_tokens(transcript) if transcript and os.path.isfile(transcript) else None
        if used is None:
            rd: Any = st.get('reading')
            used = cast(Json, rd).get('used') if isinstance(rd, dict) else None
        facts = compaction_kind(st, used if isinstance(used, int) else None, time.time())[1]
        if sfile:  # gate 2's other half, the log only: an idle compaction is never held
            facts['state_file_stale'] = record_after(st, sfile) is not None
            if facts['kind'] == 'idle' and facts['state_file_stale']:
                st['compact_stale'] = True
        set_cycle(st, sid, role, 'compacting', 'compaction', used, {**facts, 'trigger': hook.get('trigger')},
                  say=False)
        return facts
    except Exception as e:  # noqa: BLE001
        st['cycle'] = 'compacting'
        st['last_fault'] = {'at': time.time(),
                            'why': f'the compaction event failed ({type(e).__name__}: {e})'[:WHY_MAX]}
        return {}


def handed_off(args: list[str]) -> int:
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or ''
    given = next((a for a in args if not a.startswith('--')), '')
    if not sid or given != sid[:8]:
        print("roleopt: run this from the session's own shell with its first 8 id characters",
              file=sys.stderr)
        return 2
    path = state_path(sid)
    with Lock(path + '.lock') as held:
        if not held:
            print('roleopt: the state is busy; run it again', file=sys.stderr)
            return 1
        st = read_state(path)
        role = str(st.get('role') or '')
        fault = None
        if role:  # gate 3: the one door into the handed-off state
            try:
                rel, why = gate3(st, role)
            except Exception as e:  # noqa: BLE001 - a gate fails open
                rel, why, fault = '', [], gate_fault(st, sid, role, 3, e)
            if why:
                said = log_event(st, sid, role, 'refused', {'gate': 3, 'call': 'handed-off', 'why': why})
                if said:
                    print(said, file=sys.stderr)
                print(f'roleopt: handed-off refused (gate 3), nothing was marked. The state file {rel}: '
                      + '; '.join(why) + '. Then run handed-off again.', file=sys.stderr)
                write_json(path, st)  # last: what is logged as refused has been said, whatever this write does
                return 1
        back = None
        if st.get('cycle') == 'compacting':  # a try with no post-tool hook since: it did not happen, logged first
            back = set_cycle(st, sid, role, left_state(st, 'compact_from'), 'no compaction', listed=True,
                             detail={'by': 'handed-off'})
        # the mark, after the write above and all in the one below: a run that fails leaves no part of it
        st.update(handed_off=True, handed_off_at=time.time())
        st.pop('handed_off_used', None)  # the first reading after it is the baseline of the no-compaction alarm
        st.pop('holds', None)  # gate 2 lets the next compaction through
        # past a line while booting, gates 2 and 4 send the role here: that change is no `unexpected` one
        sent = st.get('cycle') == 'booting' and any(st.get(k) in ('warned', 'at the line')
                                                    for k in ('boot_line', 'resume_from'))
        st.pop('boot_line', None)
        if '--retire' in args:  # handed to a new window: this one never boots the role again
            st['role'] = None
        said = set_cycle(st, sid, role, 'handed off', 'handed-off', detail={'retire': '--retire' in args}, listed=sent)
        said = '\n'.join(x for x in (fault, back, said, save_rest(path, st, role)) if x) or None
    if said:
        print(said, file=sys.stderr)
    print(f'roleopt: session {sid[:8]} marked handed off' + (' and retired' if st['role'] is None
                                                            else ''))
    return 0


def shell_session(args: list[str]) -> str:
    """The session id of the role's shell: its environment, else a state file found by its first 8."""
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or ''
    given = next((a for a in args if not a.startswith('--')), '')
    if not sid and given:
        d = state_dir()
        hits = sorted(n for n in (os.listdir(d) if os.path.isdir(d) else []) if n.startswith(given)
                      and n.endswith('.json') and len(n) > len(given) + 5)
        sid = hits[0][:-5] if hits else ''
    return sid


def find_seats_root() -> str:
    """The project folder whose seat folder this shell means: CLAUDE_PROJECT_DIR when it has one, else the
    first folder from here upward that has one (a role's shell sits in a worktree or a subfolder). Else here."""
    start = os.getcwd()
    env = os.environ.get('CLAUDE_PROJECT_DIR')
    for cand in ([env] if env else []) + [start]:
        cur = os.path.abspath(cand)
        while True:
            if os.path.isdir(seats_dir(cur)):
                return cur
            up = os.path.dirname(cur)
            if up == cur:
                break
            cur = up
    return os.path.abspath(env or start)


def seats_cmd(args: list[str]) -> int:
    """This session's seat, and each seat file's holder, generation and time. Exit 1 without a session id."""
    sid = shell_session(args)
    root = find_seats_root()
    d = seats_dir(root)
    names = seat_files(d)
    held = seats_held(root, sid) if sid else []
    print(f'roleopt seats: folder read {d}')
    if not sid:
        print("roleopt seats: no session id (run it from the role window's own shell)")
    else:
        print(f'roleopt seats: session {sid[:8]} ' + (f'holds the {", ".join(held)} seat' if held
                                                     else 'holds no seat'))
    for s in names:
        path = os.path.join(d, f'{s}.json')
        who = seat_holder(path)
        if who is None:
            print(f'  {s}: unreadable ({s}.json)')
            continue
        rec = read_json(path)
        print(f'  {s}: holder {who[:8]} generation {rec.get("generation", "?")} '
              f'claimed {rec.get("claimed_at", "?")}')
    if not names:
        print('  no seat files')
    return 0 if sid else 1


def status(args: list[str]) -> int:
    """One line about this session's gauge; exit 1 when it is unhealthy (or has nothing to show)."""
    sid = shell_session(args)
    if not sid:
        print('roleopt status: UNHEALTHY no session id (run it from the role window\'s own shell)')
        return 1
    try:
        st = read_state(state_path(sid))
    except StateUnreadable as e:
        print(f'roleopt status: UNHEALTHY session {sid[:8]}: {e}; context is not being watched: type the window\'s '
              'role command again')
        return 1
    seen: Any = st.get('seen')
    now = time.time()

    def ago(t: Any) -> str:
        return f'{max(0, int(now - float(t)))}s ago' if isinstance(t, (int, float)) else 'never'

    if not isinstance(seen, dict) or not seen:
        print(f'roleopt status: UNHEALTHY session {sid[:8]}: no hook has run for this session; '
              'the hooks are not installed or this window is no role')
        return 1
    seen = cast(Json, seen)
    modes = ', '.join(f'{m} {ago(t)}' for m, t in sorted(seen.items()))
    rd: Any = st.get('reading')
    cap: Any = st.get('capacity')
    ft: Any = st.get('last_fault')
    reading = (f'last reading {cast(Json, rd).get("used")} tokens {ago(cast(Json, rd).get("at"))}'
               if isinstance(rd, dict) and 'used' in rd else 'no reading yet')  # none since a compaction
    src = cast(Json, cap).get('source') if isinstance(cap, dict) else None
    capacity_s = (f'window {cast(Json, cap).get("window")} tokens, setting from {SETTING_SOURCE.get(str(src), src)}'
                  + (f' ({cast(Json, cap).get("note")})' if isinstance(cap, dict) and cast(Json, cap).get('note') else '')
                  if isinstance(cap, dict) else 'no reading yet, so no capacity')
    bad: list[str] = []
    if 'prompt' not in seen:
        bad.append('no prompt hook seen: the hooks are not installed')
    fault_s = 'no fault'
    if isinstance(ft, dict):
        f = cast(Json, ft)
        fault_s = f'last fault {ago(f.get("at"))}: {f.get("why")}'
        newer = isinstance(rd, dict) and float(cast(Json, rd).get('at') or 0) > float(f.get('at') or 0)
        if not newer or st.get('fault_sig'):
            bad.append('a fault is unresolved')
    ln: Any = st.get('lines')
    lines_s = ''
    if isinstance(ln, dict):
        ln = cast(Json, ln)
        lines_s = (f' | {NAMES["warning"]} {ln.get("warning")}, {NAMES["hand_over"]} {ln.get("hand_over")}, '
                   f'{NAMES["compaction"]} {ln.get("compaction")}, {NAMES["setting"]} {ln.get("setting")} '
                   f'({NAMES["gap"]} {ln.get("gap")})'
                   + (' | BELOW THE FLOOR' if ln.get('below_floor') else ''))
    cfg = read_json(os.path.join(shell_root(st), '.claude', 'roleopt.json'))
    if WORDS_KEY in cfg and cfg[WORDS_KEY] != WORDS:
        lines_s += (f' | "{WORDS_KEY}" in .claude/roleopt.json is {json.dumps(cfg[WORDS_KEY])[:40]}, not "{WORDS}": '
                    'it counts as absent')
    print(f'roleopt status: {"UNHEALTHY " + "; ".join(bad) if bad else "OK"} | session {sid[:8]} '
          f'role {st.get("role")} | state {st.get("cycle") or "not yet logged"} | hooks {modes} | {reading} | '
          f'{capacity_s} | {fault_s}{lines_s}')
    return 1 if bad else 0


def booted(args: list[str]) -> int:
    """The end of a role's boot: booting -> the state a resume left, else working. Outside a boot the state is kept
    (an implied boot already ended it). Where the role's boot gate is on, it ends the boot only when the boot's checks
    are in the records (gate 6, boot_missing); else it refuses, logs the refusal and the window stays booting. A
    short check-in count is refused once per boot; the `booted` line carries the count (`sent`, of `others`), but not
    with the words of 2.10, which ask for no check-in. Refused, writing nothing, in a window that holds no role."""
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or ''
    given = next((a for a in args if not a.startswith('--')), '')
    if not sid or given != sid[:8]:
        print("roleopt: run this from the session's own shell with its first 8 id characters", file=sys.stderr)
        return 2
    path = state_path(sid)
    with Lock(path + '.lock') as held:
        if not held:
            print('roleopt: the state is busy; run it again', file=sys.stderr)
            return 1
        st = read_state(path)
        role = str(st.get('role') or '')
        if not role:
            print('roleopt: this window holds no role: booted is the end of a role\'s boot', file=sys.stderr)
            return 2
        booting = st.get('cycle') == 'booting'
        detail: Json = {} if booting else {'booting': False}
        fault = None
        gate6 = False
        if booting:  # gate 6: until the boot's checks are in the records, the role is booting
            try:
                gate6 = role_spec(shell_root(st), role).get('boot_gate') is True
                counts: Json = {}
                miss = boot_missing(st, sid, role, counts) if gate6 else []
                detail['checks'] = 'passed' if gate6 else 'off'
                detail.update(counts)  # the check-in count, sent of others: a short one is a note, never a refusal
            except Exception as e:  # noqa: BLE001 - a gate fails open
                miss, detail['checks'], fault = [], 'fault', gate_fault(st, sid, role, 6, e)
            if miss:
                said = log_event(st, sid, role, 'refused', {'gate': 6, 'call': 'booted', 'why': miss})
                if said:
                    print(said, file=sys.stderr)
                print('roleopt: booted refused (gate 6): the boot is not done, and this window is booting until it '
                      'is. ' + '; '.join(miss) + '. Then run booted again.', file=sys.stderr)
                write_json(path, st)  # last, as in handed_off
                return 1
        to = end_boot(st) if booting else cycle_of(st)
        st.pop('boot_line', None)
        st.pop('boot_blocked', None)  # the boot is over: the next one may be blocked once
        said = set_cycle(st, sid, role, to, 'booted', listed=True, detail=detail)
        said = '\n'.join(x for x in (fault, said, save_rest(path, st, role)) if x) or None
    if said:
        print(said, file=sys.stderr)
    short = detail.get('sent', 0) < detail.get('others', 0)
    print(f'roleopt: session {sid[:8]} marked booted' + (
        " (not booting: the state is kept, and no boot's checks ran)" if not booting else
        ' (the boot gate failed open)' if fault else
        ' (the state only: the boot gate is off for this role)' if not gate6 else
        ": the boot's checks passed" + (f" ({detail['sent']} of {detail['others']} check-in lines sent: a note)"
                                         if short else '')))
    return 0


def read_events(path: str) -> tuple[list[Json], int]:
    """The log's events in order, and the count of lines that are not one (a write cut short, or an odd line: one
    nested too deep to read, or a detail that is not an object). One odd line is skipped, never the whole read."""
    out: list[Json] = []
    bad = 0
    with open(path, 'rb') as f:
        for raw in f:
            if not raw.strip():
                continue
            try:
                o: Any = json.loads(raw)
            except (ValueError, RecursionError):
                bad += 1
                continue
            if isinstance(o, dict) and isinstance(cast(Json, o).get('event'), str) \
                    and isinstance(cast(Json, o).get('detail') or {}, dict):
                out.append(cast(Json, o))
            else:
                bad += 1
    return out, bad


def _when(ts: Any) -> float | None:
    try:
        return datetime.datetime.fromisoformat(str(ts).replace('Z', '+00:00')).timestamp()
    except ValueError:
        return None


def boundary(transcript: Any, after: Any, before: Any = None) -> tuple[int | None, str | None]:
    """The transcript's record of a compaction: the first compact_boundary record at or after the compaction's
    event, and no later than `before` when it is given. Returns the harness's own count before it (`preTokens`) and
    the kind the record tells: `precomputed` true is idle, no `precomputed` is at the line (18 real records, consult
    atrio-20261218-1, the Architect's answer 6). (None, None) when there is no such record."""
    t0 = _when(after)
    t1 = _when(before) if before is not None else None
    if not transcript or t0 is None or not os.path.isfile(str(transcript)):
        return None, None
    with open(str(transcript), 'rb') as f:
        for raw in f:
            if b'compact_boundary' not in raw:
                continue
            try:
                o: Any = json.loads(raw)
            except ValueError:
                continue
            if not isinstance(o, dict) or cast(Json, o).get('subtype') != 'compact_boundary':
                continue
            ts = _when(cast(Json, o).get('timestamp'))
            meta: Any = cast(Json, o).get('compactMetadata')
            pre: Any = cast(Json, meta).get('preTokens') if isinstance(meta, dict) else None
            if ts is not None and ts >= t0 - 5 and (t1 is None or ts <= t1) and _posint(pre):
                return int(pre), 'idle' if cast(Json, meta).get('precomputed') is True else 'at the line'
    return None, None


def find_events(args: list[str]) -> tuple[str, str]:
    """(session id, why not) for `check`: a seat's holder, a session found by its first characters, or this shell's
    own session."""
    given = next((a for a in args if not a.startswith('--')), '')
    if given and seat_name_ok(given):
        sid = seat_holder(os.path.join(seats_dir(find_seats_root()), f'{given}.json'))
        return (sid, '') if sid else ('', f'no readable seat file for the {given} seat')
    if given:
        d = state_dir()
        hits = sorted(n for n in (os.listdir(d) if os.path.isdir(d) else [])
                      if n.startswith(given) and n.endswith(EVENTS_SUFFIX))
        return (hits[-1][:-len(EVENTS_SUFFIX)], '') if hits else ('', f'no event log for session {given}')
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or ''
    return (sid, '') if sid else ('', "no session id (name one, or run it from the role window's own shell)")


def _mark(e: Json | None) -> str:
    if e is None:
        return 'missing'
    r = e.get('reading')
    return f'present {e.get("at")} ' + (f'reading {r}' if r is not None else 'no reading yet')


def check_cmd(args: list[str]) -> int:
    """Print the marks of one session's last cycle, from its event log. It reports and judges nothing that blocks:
    it always exits 0. A resume starts no cycle. A compaction's kind is the one its transcript record tells, where
    there is one, with a note when the pre-compact hook told another. While gate 6 is off, a boot with no `booted`
    is a note ("boot not confirmed"), never a missing mark."""
    try:
        _check(args)
    except Exception as e:  # noqa: BLE001 - a report, never a failure
        print(f'roleopt check: could not read the log ({type(e).__name__}: {e})')
    return 0


def happened(evs: list[Json], i: int) -> bool:
    """Whether the compaction at evs[i] happened: the next of `no compaction` or a session-start after it is a
    compaction's session-start, or there is none yet. A `no compaction` or a resume first means it did not, unless the
    transcript holds a compaction record from before that sign (a compaction whose session-start hook was lost)."""
    j = next((k for k in range(i + 1, len(evs)) if evs[k].get('event') in ('no compaction', 'session-start')), None)
    if j is None or (evs[j].get('event') == 'session-start'
                     and cast(Json, evs[j].get('detail') or {}).get('source') == 'compact'):
        return True
    return boundary(evs[i].get('transcript'), evs[i].get('at'), evs[j].get('at'))[0] is not None


def step_mark(boot: Json | None, warning: Json | None, span: list[Json]) -> str:
    """`check`'s line for the step limit in one cycle: kept, or each `step over` the post-tool hook logged past the
    short-step line. A failed mark is reported, never counted as missing: the measure comes after the fact."""
    over = [cast(Json, e.get('detail') or {}).get('added') for e in span if e.get('event') == 'step over']
    if over:
        top = max((x for x in over if isinstance(x, int)), default=None)
        return (f'FAILED: {len(over)} step{"s" if len(over) != 1 else ""} over {NAMES["step"]} ({S_TOKENS} tokens)'
                + (f', the largest {top} tokens' if top is not None else ''))
    if boot is None:
        return 'not known: the log began mid-cycle'
    if cast(Json, boot.get('detail') or {}).get('state_file') is not True:
        return 'off: no state file for this role, so it is not measured'
    if warning is None:
        return f'not reached: it is measured past {NAMES["warning"]}'
    return f'kept: no step over {NAMES["step"]} past {NAMES["warning"]}'


def _check(args: list[str]) -> None:
    sid, why = find_events(args)
    if not sid:
        print(f'roleopt check: {why}')
        return
    path = events_path(sid)
    if not os.path.isfile(path):
        print(f'roleopt check: session {sid[:8]} has no event log yet')
        return
    evs, bad = read_events(path)
    seat = next((e.get('seat') for e in reversed(evs) if e.get('seat')), None)
    print(f'roleopt check: session {sid[:8]}' + (f' ({seat} seat)' if seat else '') + f', {len(evs)} events'
          + (f', {bad} unreadable lines skipped' if bad else ''))
    # a cycle starts at a typed role command or at a compaction's session-start; a resume compacts nothing, so it
    # starts no cycle
    boots = [i for i, e in enumerate(evs) if e.get('to') == 'booting' and e.get('event') in ('boot', 'session-start')
             and cast(Json, e.get('detail') or {}).get('source') != 'resume']
    comps = [i for i, e in enumerate(evs) if e.get('event') == 'compaction']
    missed = {i for i in comps if not happened(evs, i)}
    # the last cycle: from the last boot before the newest compaction that happened, through it, to the next boot.
    # A try that did not happen is no cycle's compaction: the marks after it still count.
    real = [i for i in comps if i not in missed]
    c = real[-1] if real else None
    b = max((i for i in boots if c is None or i < c), default=None)
    s = next((i for i in boots if c is not None and i > c), None)
    stop = s if s is not None else len(evs)
    span = evs[(b if b is not None else -1) + 1:(c if c is not None else len(evs))]
    hook_kind = str(cast(Json, evs[c].get('detail') or {}).get('kind')) if c is not None else None
    # the transcript's own record of the compaction tells its kind where there is one; the hook's age rule otherwise
    size, rec_kind = boundary(evs[c].get('transcript'), evs[c].get('at')) if c is not None else (None, None)
    kind = rec_kind or hook_kind
    idle = kind == 'idle'
    unconfirmed = 'boot not confirmed (a note: roles do not run booted while gate 6 is off)'

    def gated(i: int | None) -> bool:  # the role's boot gate was on for the boot that starts at evs[i]
        return i is not None and cast(Json, evs[i].get('detail') or {}).get('boot_gate') is True

    def first(name: str, seq: list[Json]) -> Json | None:
        return next((e for e in seq if e.get('event') == name), None)

    head = f'the last cycle, kind {kind}' if kind else 'the cycle in progress: no compaction yet'
    if b is None:
        head += '; incomplete: the log starts in the middle of this cycle (no failure: the window ran before its log)'
    print(f'roleopt check: {head}')
    missing = 0

    def show(n: str, name: str, text: str) -> None:
        nonlocal missing
        missing += text == 'missing'
        print(f'  {n:>2} {name:<24} {text}')

    if b is None:
        show('1', 'the boot', 'before the log')
    else:
        booted_e = first('booted', span)
        implied = first('boot implied', span)
        show('1', 'the boot', f'{_mark(evs[b])} ({evs[b].get("event")}); booted '
             + (f'at {booted_e.get("at")}' if booted_e else 'not run' if gated(b) else
                (f'not run, boot implied at {implied.get("at")}; ' if implied else 'not run; ') + unconfirmed))
    bd = cast(Json, booted_e.get('detail') or {}) if b is not None and booted_e else {}
    checks = bd.get('checks')
    sent, others = bd.get('sent'), bd.get('others')
    short = f'; a note: {sent} of {others} check-in lines sent' \
        if isinstance(sent, int) and isinstance(others, int) and sent < others else ''  # never a failure
    show('', "the boot's checks", 'before the log' if b is None else CHECKS.get(str(checks), str(checks)) + short
         if checks else 'not yet' if gated(b) else 'off: the boot gate is off for this role')
    for n, label, name in (('2', NAMES['warning'], 'warning'), ('3', NAMES['hand_over'], 'hand-over line'),
                           ('4', 'the hand-over', 'handed-off')):
        e = first(name, span)
        if e is None and idle:
            show(n, label, 'not expected in an idle cycle')
        elif e is None and b is None:
            show(n, label, 'not in the log, which began mid-cycle')
        else:
            show(n, label, _mark(e))
        if n == '2':
            show('', NAMES['step'], step_mark(evs[b] if b is not None else None, e, span))
    refused = [cast(Json, e.get('detail') or {}).get('gate') for e in evs[(b if b is not None else -1) + 1:stop]
               if e.get('event') == 'refused']
    misses = [e for e in evs[(b if b is not None else -1) + 1:stop] if e.get('event') == 'gate miss']

    def miss_text(m: Json) -> str:
        d = cast(Json, m.get('detail') or {})
        if d.get('gate') == 1 and d.get('boot'):
            n = d.get('missing')
            return (f'; a turn let end during an open boot ({n} check{"" if n == 1 else "s"} missing, gate 1) '
                    f'at {m.get("at")}')
        if d.get('gate') == 1 and d.get('open'):
            n = d.get('open')
            return (f'; a turn let end with {n} file{"" if n == 1 else "s"} not committed, '
                    f'{"after its block" if d.get("blocked") else "unblocked: a stop hook kept the turn going"} '
                    f'(gate 1) at {m.get("at")}')
        if d.get('gate') == 1:
            return (f'; a turn let end with its state file older than its record ({d.get("record")}), '
                    f'{"after its block" if d.get("blocked") else "unblocked: a stop hook kept the turn going"} '
                    f'(gate 1) at {m.get("at")}')
        return f'; a compaction let through after {d.get("holds")} holds (gate 2) at {m.get("at")}'

    show('', 'gate refusals', ('none' if not refused else f'{len(refused)} (' + ', '.join(
        f'gate {g}: {refused.count(g)}' for g in sorted(set(refused), key=str)) + ')')
         + ''.join(miss_text(m) for m in misses))
    if c is None:
        for n, label in (('5', NAMES['compaction']), ('6', 'the session-start line'), ('7', 'the boot again')):
            show(n, label, 'not yet')
    else:
        ce = evs[c]
        d = cast(Json, ce.get('detail') or {})
        tries = [i for i in comps if (b is None or i > b) and i < stop]
        size_s = f'size {size} (the harness\'s count)' if size else f'size {ce.get("reading")} (the last reading)'
        ln: Any = ce.get('lines')
        setting: Any = cast(Json, ln).get('setting') if isinstance(ln, dict) else None
        got = size or ce.get('reading')
        if idle:
            band = 'no band: an idle compaction comes at any size'
        elif _posint(setting) and isinstance(got, int):
            lo, hi = setting - BAND_BELOW[1], setting - BAND_BELOW[0]
            band = f'{"in" if lo <= got <= hi else "OUT OF"} the band {lo} to {hi}'
            # A compaction gate 2 held came after the holds' own turns. The first hold's reading is where the harness
            # first tried to compact: it must itself lie in the band, or the setting is wrong and the holds only
            # hide it. Gate 2 never holds after `handed-off`, so every hold in the span came before it.
            # The first-try anchor is the gauge's reading, while `got` may be the harness's count. Two cases fall to
            # OUT, on the safe side: a first hold with no reading, and a compaction with a count but no gauge reading.
            holds = [e for e in span if e.get('event') == 'refused'
                     and cast(Json, e.get('detail') or {}).get('gate') == 2]
            first_r = holds[0].get('reading') if holds else None
            last_r = ce.get('reading')
            if got > hi and isinstance(first_r, int) and lo <= first_r <= hi and isinstance(last_r, int):
                band = (f'past the band {lo} to {hi} by {got - hi}; the first try came at {first_r}, in the band; the '
                        f'gauge\'s readings grew {last_r - first_r} across {len(holds)} '
                        f'hold{"" if len(holds) == 1 else "s"} of gate 2: the holds\' doing, not a fault')
        else:
            band = 'band unknown (no setting logged)'
        text = (f'present {ce.get("at")}, kind {kind}, trigger {d.get("trigger")}, {size_s}, {band}; '
                f'newest hook {d.get("hook_age_s")}s before')
        if len(tries) > 1:
            k = sum(1 for i in tries if i in missed)
            text += f'; {len(tries)} tries' + (f', {k} did not happen' if k else '')
        if not idle and not d.get('over_line') and not d.get('handed_off'):
            text += ("; below the hand-over line during a turn, with no hand-over: a manual compaction, or the "
                     "harness's point sits below the gauge's lines")
        show('5', NAMES['compaction'], text)
        if rec_kind and rec_kind != hook_kind:
            print(f"  note: the transcript's record says {rec_kind}, the pre-compact hook said {hook_kind}: "
                  "the record's kind is used")
        show('6', 'the session-start line', 'missing' if s is None else
             f'present {evs[s].get("at")} (source {cast(Json, evs[s].get("detail") or {}).get("source")}, '
             f'{cast(Json, evs[s].get("detail") or {}).get("chars")} characters)')
        nxt = next((i for i in comps if i > c and (s is None or i > s)), len(evs))
        again = first('booted', evs[s + 1:nxt]) if s is not None else None
        implied = first('boot implied', evs[s + 1:nxt]) if s is not None else None
        show('7', 'the boot again', f'booted at {again.get("at")}' if again else 'missing' if gated(s) else
             (f'boot implied at {implied.get("at")}; ' if implied else '') + unconfirmed)
    odd = [e for e in evs[(b if b is not None else 0):stop + 1] if e.get('event') == 'unexpected']
    for e in odd:
        print(f'  unexpected: {e.get("from")} -> {e.get("to")} by {cast(Json, e.get("detail") or {}).get("by")} '
              f'at {e.get("at")}')
    print(f'roleopt check: {missing} mark{"s" if missing != 1 else ""} missing'
          + ('' if b is not None else ' (the cycle is incomplete in the log)'))


# The hook entries `/compaction-roleopt` writes, as (event, matcher, mode): `hooks` checks them. A matcher of '' takes
# any; a named one must name each of its tools ('|' between them).
HOOK_ENTRIES = (('UserPromptSubmit', '', 'prompt'), ('PostToolUse', '*', 'post-tool'),
                ('PreCompact', '', 'pre-compact'), ('SessionStart', 'compact|resume', 'session-start'), ('Stop', '', 'stop'),
                ('PreToolUse', 'Agent', 'pre-tool'), ('PreToolUse', 'Read', 'pre-tool'),
                ('PreToolUse', 'Bash|PowerShell', 'pre-tool'))
GAUGE_CMD = re.compile(r'roleopt_gauge\.py"?\s+([a-z-]+)((?:\s+--[a-z-]+)*)')


def hook_problem(event: str, want: str, mode: str, hits: list[tuple[str, list[str], Json]]) -> str | None:
    """What is wrong with the entries found for one expected entry; None when one of them is right."""
    if not hits:
        return 'missing'
    why = 'missing'
    for matcher, flags, h in hits:
        cmd = str(h.get('command') or '')
        if event == 'PreToolUse' and matcher in ('', '*'):
            why = f'runs on every tool: set its matcher to {want}'
        elif h.get('async'):
            why = 'async: it must run synchronously, or a line read before a compaction lands after it'
        elif mode == 'pre-compact' and (HOLD_FLAG not in flags or f'-eq {HOLD_EXIT} ] && exit 2' not in cmd):
            why = f'it cannot hold a compaction (gate 2 is off): write the entry with {HOLD_FLAG} and the exit map'
        else:
            return None
    return why


def hooks_cmd(args: list[str]) -> int:
    """`/compaction-roleopt`'s verify of the registration: each hook entry the gauge needs, in the project's settings
    files (the folder given, else CLAUDE_PROJECT_DIR, else here). Exit 1 when one is missing or wrong."""
    given = next((a for a in args if not a.startswith('--')), '')
    root = os.path.abspath(given or os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd())
    found: list[tuple[str, str, str, list[str], Json]] = []  # (event, matcher, mode, flags, hook)
    for name in ('settings.local.json', 'settings.json'):
        hooks: Any = read_json(os.path.join(root, '.claude', name)).get('hooks')
        for event, groups in cast(Json, hooks).items() if isinstance(hooks, dict) else []:
            for grp in cast(list[Any], groups) if isinstance(groups, list) else []:
                hs: Any = cast(Json, grp).get('hooks') if isinstance(grp, dict) else None
                for h in cast(list[Any], hs) if isinstance(hs, list) else []:
                    m = GAUGE_CMD.search(str(cast(Json, h).get('command') or '')) if isinstance(h, dict) else None
                    if m:
                        found.append((event, str(cast(Json, grp).get('matcher') or ''), m.group(1),
                                      m.group(2).split(), cast(Json, h)))
    print(f'roleopt hooks: the gauge\'s hook entries in {os.path.join(root, ".claude")}')
    bad = 0
    for event, want, mode in HOOK_ENTRIES:
        hits = [(mt, fl, h) for ev, mt, md, fl, h in found if ev == event and md == mode
                and (not want or mt in ('', '*') or set(want.split('|')) <= set(mt.split('|')))]
        problem = hook_problem(event, want, mode, hits)
        bad += problem is not None
        print(f'  {event:<17} {("matcher " + want) if want else "":<23} {mode:<14} {problem or "present"}')
    print(f'roleopt hooks: {bad} entr{"ies" if bad != 1 else "y"} to fix' if bad else 'roleopt hooks: all present')
    return 1 if bad else 0


def stable_copy_path() -> str:
    """Where a plugin install's hooks find the gauge: in the profile folder, which no plugin update moves."""
    return os.path.join(config_dir(), 'atrio', 'gauge', 'roleopt_gauge.py')


def stable_copy(args: list[str]) -> int:
    """Copy this file to stable_copy_path() when the copy there differs (or is absent), and print that path with
    forward slashes, the form the hook commands use. Exit 0, or 1 when the copy cannot be written."""
    del args
    dest = stable_copy_path()
    with open(os.path.abspath(__file__), 'rb') as handle:
        data = handle.read()
    try:
        with open(dest, 'rb') as handle:
            same = handle.read() == data
    except OSError:
        same = False
    if not same:
        try:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            tmp = dest + '.tmp'
            with open(tmp, 'wb') as handle:
                handle.write(data)
            os.replace(tmp, dest)
        except OSError as e:
            print(f'roleopt stable-copy: cannot write {dest}: {e}', file=sys.stderr)
            return 1
    print(dest.replace(os.sep, '/'))
    return 0


def main(argv: list[str]) -> int:
    mode = argv[1] if len(argv) > 1 else ''
    try:
        return _main(mode, argv)
    except Exception as e:  # cannot even report: exit 1 (never 2, which would reject the prompt)
        again = '; run it again, and tell the owner if it fails again' \
            if mode in ('booted', 'handed-off') and isinstance(e, OSError) else ''
        print(f'roleopt gauge failed: {type(e).__name__}: {e}{again}', file=sys.stderr)
        return 1


def _main(mode: str, argv: list[str]) -> int:
    if mode == 'handed-off':
        return handed_off(argv[2:])
    if mode == 'status':
        return status(argv[2:])
    if mode == 'seats':
        return seats_cmd(argv[2:])
    if mode == 'booted':
        return booted(argv[2:])
    if mode == 'check':
        return check_cmd(argv[2:])
    if mode == 'hooks':
        return hooks_cmd(argv[2:])
    if mode == 'stable-copy':
        return stable_copy(argv[2:])
    if mode not in EVENT and mode != 'pre-compact':
        return 0
    try:
        hook: Any = json.loads(sys.stdin.buffer.read().decode('utf-8') or '{}')
    except ValueError:
        return 0  # input that is not JSON is not the gauge's fault
    try:
        text = run(mode, cast(Json, hook), HOLD_FLAG in argv[2:]) if isinstance(hook, dict) else None
    except Exception as e:  # never fail a prompt, a tool call or a compaction: say so once, go on
        text = report_fault(mode, cast(Json, hook), e) if isinstance(hook, dict) else None
        if mode == 'pre-compact':
            text = None  # its stdout would become the summary's instructions (report_fault says none for QUIET)
    if isinstance(text, Hold):  # gate 2: the entry's command turns this exit into the harness's block
        sys.stderr.write(text)
        return HOLD_EXIT
    if text and mode == 'pre-compact':
        sys.stdout.write(text)
    elif text and mode == 'stop':
        sys.stdout.write(json.dumps({'decision': 'block', 'reason': text}))
    elif text and mode == 'pre-tool':
        sys.stdout.write(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny',
                                                            'permissionDecisionReason': text}}))
    elif text:
        out = {'hookSpecificOutput': {'hookEventName': EVENT[mode], 'additionalContext': text}}
        sys.stdout.write(json.dumps(out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
