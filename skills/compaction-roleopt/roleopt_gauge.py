"""Compaction role optimisation: the in-place hand-over cycle for a project's role windows.

One Claude Code hook script for UserPromptSubmit, PostToolUse, PreCompact and SessionStart, shared
by every project on the machine. A project opts in with .claude/roleopt.json:

    {"usable_tokens": 967000, "compacts_at": 65,
     "roles": {"<project>-tl": {"hand_off_at": 60, "oldtonew": "<project>-tl-oldtonew"}, ...}}

A window whose first typed word is /<role> is that role. At the warning line it is told to start
no long step, and the TL to drain its sub-agents. At the hand-over line it is told to run /<oldtonew> in place, which ends with this script's
`handed-off` command. The window was launched as `claude --autocompact 650000`, so Claude Code
compacts it soon after (measured about 32k-34k tokens below a 650000 setting; docs/harness-facts.md). PreCompact then asks
for a pointer-only summary, and SessionStart(compact) tells it to boot again as /<role> from its
newest hand-over. SessionStart(resume) gives a resumed window the same order, since a resume drops the
role skill's hooks; the line names the seat the window holds. Windows that are not a role hear nothing.

    <python> roleopt_gauge.py prompt | post-tool | pre-compact | session-start   (hook; stdin JSON)
A typed seat role command (key ending in -cto, -architect or -tl) also claims the seat file; see
docs/seat-files.md.

    <python> roleopt_gauge.py handed-off <first 8 of the session id> [--retire]  (the role's shell)

    <python> roleopt_gauge.py status [<first 8 of the session id>]   (the role's shell; exit 1 = unhealthy)

    <python> roleopt_gauge.py seats [<first 8 of the session id>]   (the role's shell: this window's seat and every seat file)

    <python> roleopt_gauge.py booted <first 8 of the session id>   (the role's shell, at the end of its boot)
In this version `booted` only ends the boot: booting goes to the state a resume left, else to working. The boot's
checks (gate 6) come with the gates. It is refused in a window that holds no role.

    <python> roleopt_gauge.py check [<first 8 of the session id> | <seat>]   (read-only; always exits 0)
It prints the marks of the session's last cycle from its event log (below).

The cycle's states and its event log (brief atrio-20261216-2, Lane Log; consult atrio-20261218-1, part 1): the
session's state holds one field, `cycle`, changed only by set_cycle(): working, warned, at the line, handed off,
compacting, booting. Each change, each reading that crosses a line and each compaction is one JSON line, appended to
<state folder>/<session id>.events.jsonl and never rewritten. The states record; they block nothing.
Any state goes to booting on a resume, which compacts nothing: the state it left is kept (`resume_from`) and the boot
ends in it, so a warning, the line or a hand-over survive a resume. A boot after a compaction ends in working. While
gate 6 is off, the first reading over the warning in booting ends the boot by itself (`boot implied`). A post-tool
hook in compacting means that compaction did not happen (`no compaction`): the state goes back to the one it left
(`compact_from`).

Capacity: the denominator of the percentage is the context window of the window's seat, read from the
installation profile (docs/gauge-failures.md). When the profile gives no value, the project's own
`usable_tokens` and `compacts_at` apply, as before.

The board's records (brief atrio-20261216-2, Lane Records): with a role's boot line (the typed `/<role>`, and the
re-boot after a compaction or a resume) and again at most every 30 minutes on a prompt, the gauge runs the project's
`atrio_check.py --board` and prints each stale record it reports, with its owner, one line each, at most five. It
adds a line and nothing else: a check that is absent, slow or broken adds nothing and never fails the hook.

A hook run never gets in the way (monitoring fails open) and never goes quiet about it: a fault the
gauge catches adds one line of context to the window and is kept in the session's state, and a gauge
that cannot run exits 1 so that the harness shows its own notice. It never exits 2, which would reject
the prompt. Monitoring only: an authority guard fails closed, this does not.

The lines are token counts placed by one rule (see M_TOKENS below): the hand-over is the earlier of hand_off_at %
of the window and (the compaction point - M); the warning is the earlier of (hand_off_at - 5) % and (hand-over - S).
The compaction point is the setting (the profile's autocompact, else compacts_at; CLAUDE_CODE_AUTO_COMPACT_WINDOW
beats both) less a fixed gap, GAP_DEFAULT. A choice: with only a percent known the setting is that percent of the
window, and the rule's C is not, so the lines sit earlier than the rule's (safe). The settings files are not read.
Learning the real gap from each compaction is backlog item 101, not in v2.7.

PostToolUse must run synchronously (no "async"): an async line reaches the session a turn late, so a
line read just before a compaction would land just after it and start a needless hand-over
(seen in the 2026-12-10 end-to-end run).
"""
from __future__ import annotations

import contextlib
import datetime
import json
import os
import re
import subprocess
import sys
import time
from typing import Any, cast

Json = dict[str, Any]
SELF = os.path.abspath(__file__).replace(os.sep, '/')
EXE = sys.executable.replace(os.sep, '/')
USAGE_KEYS = ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens')
EVENT = {'prompt': 'UserPromptSubmit', 'post-tool': 'PostToolUse', 'session-start': 'SessionStart'}
TAILS = (256 * 1024, 4 * 1024 * 1024)  # most readings sit near the end: keep the sync hook fast
STALE_LOCK_S = 30.0
SEAT_NAME = re.compile(r'(cto|architect|tl|tl-[a-z][a-z0-9]{0,15})')
REPLACED_MAX = 16
CLAIM_WAIT_S = 2.0  # bounded wait for a seat lock; the hook's own timeout is far longer
REPLACE_TRIES = 20
PROFILE_HEADING = 'Values the tools read'
LEGACY_USABLE = 967_000
LEGACY_COMPACTS_AT = 65
WHY_MAX = 200

# The lines, by one rule (consult atrio-20261217-6, part 1; accepted in board/decisions/2026-12-17-compaction-rule-accepted.md):
#   compaction C = where the harness really fires = the setting less the gap;
#   hand-over    = the earlier of 60 % of the window and C - M;
#   warning      = the earlier of 55 % of the window and hand-over - S.
# M and S are tokens, measured once and the same in every project: board/briefs/atrio-20261216-2/lanes.md,
# "M and S under the Architect's definitions" (2026-12-17).
M_TOKENS = 14_600   # hand-over to compaction: 1.3 x the largest hand-over measured (11.2k), over six hand-overs
S_TOKENS = 50_000   # the longest step a role may start after the warning: p99 of 1117 steps (46.0k), rounded up to 5k
# Where the harness fires below its setting: always this gap. The Architect's ruling for this brief (consult
# atrio-20261217-6, the forward line after the gauge lane's second review): 34,000, the largest setting-less-count
# measured (docs/harness-facts.md), rounded up. Learning the real gap is not in v2.7.
GAP_DEFAULT = 34_000
# The environment value is clamped: at least this many tokens, at most the window.
ENV_FLOOR = 100_000
# The boot's end, the largest measured re-boot (consult atrio-20261213-2, 3.1: 83k to 112k), and the compaction's
# nominal share of the window, for the floor.
BOOT_TOKENS = 112_000
NOMINAL_COMPACTION_PCT = 65
# The floor (the Architect's ruling for this brief): the largest window of three bounds, one for each line. By the
# rule's own lines the window must leave the boot and one step S before the warning at 55 %, the boot and two steps
# before the hand-over at 60 %, and the boot, M and two steps before the compaction at 65 %.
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
# The cycle's states, and the changes the consult's table lists (atrio-20261218-1, part 1). Any state may go to
# compacting. A change the table does not list is logged as `unexpected`, and the state still follows.
CYCLE = ('working', 'warned', 'at the line', 'handed off', 'compacting', 'booting')
ALLOWED = {('working', 'warned'), ('warned', 'at the line'), ('warned', 'handed off'), ('at the line', 'handed off'),
           ('compacting', 'booting'), ('booting', 'working')}
# Besides the table, three returns are legal by rule: a resume (any state to booting), the end of a boot to the state
# a resume left, and a compaction that did not happen back to the state it left. They are passed as `listed`.
# Gate 6, the boot's checks, is off until Lane Gates turns it on per role. While it is off a boot may end with no
# `booted`, at the first reading over the warning (`boot implied`), and `check` says "boot not confirmed" as a note.
GATE6 = False
EVENTS_SUFFIX = '.events.jsonl'
# The kind of a compaction, from the age of the newest prompt or post-tool hook (consult atrio-20261218-1, direction
# (c)): an idle compaction's hook runs about 54 minutes after the last request, one during a turn under two minutes
# after its last hook. 30 minutes separates them with room on both sides.
IDLE_AFTER_S = 1800
# Measured compactions came this far below their setting (docs/harness-facts.md): the checker's band.
BAND_BELOW = (15_000, 39_000)
GATES = 'not available until gates'


def read_json(path: str) -> Json:
    try:
        with open(path, 'rb') as f:
            o: Any = json.loads(f.read().decode('utf-8'))
    except (OSError, ValueError, RecursionError):  # RecursionError: a file of deeply nested brackets
        return {}
    return cast(Json, o) if isinstance(o, dict) else {}


def write_json(path: str, obj: Json) -> None:
    tmp = f'{path}.{os.getpid()}.tmp'
    with open(tmp, 'wb') as f:
        f.write(json.dumps(obj, indent=1, sort_keys=True).encode('utf-8'))
    for _ in range(10):  # on Windows a reader holding the file makes os.replace fail briefly
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.05)
    with contextlib.suppress(OSError):
        os.remove(tmp)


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


def capacity(cfg: Json, role: str) -> tuple[int, int, str, str | None, str | None, int]:
    """(window tokens, compaction point in %, source, fault, note, setting) for a role's window.

    The setting is the compaction value the harness was given, in tokens: the seat's `autocompact` when the
    profile gives it, else the compaction point in % of the window.

    The profile wins when it gives the seat's values; otherwise the project's own numbers apply
    (source 'legacy'). A fault is set when the profile was expected and could not be used: the
    numbers returned are then the legacy ones, and the caller says so.
    """
    window = int(cfg.get('usable_tokens') or LEGACY_USABLE)
    at = int(cfg.get('compacts_at') or LEGACY_COMPACTS_AT)
    legacy = (window, at, 'legacy')
    lset = window * at // 100
    seat = seat_of(role)
    if seat is None:
        return (*legacy, None, None, lset)
    path = profile_path()
    try:
        with open(path, 'rb') as f:
            text = f.read().decode('utf-8')
    except FileNotFoundError:
        text = None
    except (OSError, ValueError) as e:
        return (*legacy, f'the installation profile cannot be read ({type(e).__name__})', None, lset)
    expected = not cfg.get('usable_tokens')  # a project with no number of its own relies on the profile
    if text is None:
        why = 'the installation profile is missing'
        return (*legacy, why if expected else None, None, lset)
    values, why = profile_block(text)
    if values is None:
        if why == 'no block':
            return (*legacy, 'the installation profile has no values block' if expected else None, None, lset)
        return (*legacy, why, None, lset)
    seats: Any = values.get('seats')
    entry: Any = cast(Json, seats).get(seat) if isinstance(seats, dict) else None
    if not isinstance(entry, dict):
        return (*legacy, f'the installation profile has no values for the {seat} seat', None, lset)
    entry = cast(Json, entry)
    win: Any = entry.get('context_window')
    if _unset(win):
        return (*legacy, None, 'profile value not set', lset)
    if not _posint(win):
        return (*legacy, f'the {seat} seat has no valid context_window in the installation profile', None, lset)
    ac: Any = entry.get('autocompact')
    if _unset(ac):
        return win, at, 'profile', None, None, win * at // 100
    if not _posint(ac) or ac > win:
        return (*legacy, f'the {seat} seat has an invalid autocompact in the installation profile', None, lset)
    return win, ac * 100 // win, 'profile', None, None, ac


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


def tokens_at(window: int, pct: int) -> int:
    """A percent of the window in tokens, rounded down."""
    return window * pct // 100


def place_lines(window: int, setting: int, gap: int, hand_pct: int, warn_pct: int) -> tuple[int, int, int]:
    """(warning, hand-over, compaction) in tokens. The compaction is where the harness really fires; a line moves
    earlier than its percent when the minimum M, or S, does not fit before the next one."""
    compaction = max(1, setting - gap)
    hand = max(1, min(tokens_at(window, hand_pct), compaction - M_TOKENS))
    warn = max(1, min(tokens_at(window, warn_pct), hand - S_TOKENS))
    return warn, hand, compaction


def floor_need() -> int:
    return BOOT_TOKENS + M_TOKENS + 2 * S_TOKENS


def floor_window() -> int:
    """The smallest window that holds the floor: the largest of the three bounds (353,334 today)."""
    needs = ((55, BOOT_TOKENS + S_TOKENS), (60, BOOT_TOKENS + 2 * S_TOKENS), (NOMINAL_COMPACTION_PCT, floor_need()))
    return max(-(-n * 100 // pct) for pct, n in needs)


def below_floor(window: int) -> bool:
    return window < floor_window()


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
                f'Type /{key} again.'), None, False


def fault_line(role: str, why: str, going_on: str) -> str:
    return (f'[roleopt {role}] context monitoring failed: {why}. {going_on} Work continues. '
            'This is the gauge, which only watches; it is not an authority guard. Tell the owner.')


def note_fault(st: Json, role: str, sig: str, why: str, going_on: str, say: bool = True) -> str | None:
    """Keep a fault in the state; return its context line once per fault per session."""
    st['last_fault'] = {'at': time.time(), 'why': why[:WHY_MAX]}
    if st.get('fault_sig') == sig or not say:
        return None
    st['fault_sig'] = sig
    return fault_line(role, why[:WHY_MAX], going_on)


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
            role = str(read_json(path).get('role') or from_prompt)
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
                st = read_json(path)
                st['role'] = st.get('role') or role
                st.setdefault('seen', {})[mode] = time.time()  # so `status` shows the fault, not "no hook ran"
                if not st.get('role'):
                    return None
                say = mode != 'pre-compact' and st.get('fault_sig') != f'exc:{type(exc).__name__}'
                st['last_fault'] = {'at': time.time(), 'why': why[:WHY_MAX]}
                if say:
                    st['fault_sig'] = f'exc:{type(exc).__name__}'
                write_json(path, st)
        except Exception:
            say = mode != 'pre-compact'  # the state is unusable: say it, since it cannot be remembered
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


def set_cycle(st: Json, sid: str, role: str, to: str, event: str, reading: int | None = None,
              detail: Json | None = None, say: bool = True, listed: bool = False) -> str | None:
    """The one place the cycle's state changes. It appends the event, and an `unexpected` line when the earlier
    state was known and the change is neither in the table nor `listed` (a return the rules make legal); the state
    follows either way. Returns a fault line once per session when the log cannot be written (never with say=False,
    the pre-compact hook's case), and never raises."""
    known = st.get('cycle') in CYCLE  # not known: a session whose log began in the middle, so nothing to judge
    frm = cycle_of(st)
    st['cycle'] = to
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
                      'state_file_written': None}  # reserved: the seat's state file's write time, from the gates
        recs = [{**base, 'event': event, 'from': frm if known else None, 'to': to, 'detail': detail or {}}]
        if known and not listed and frm != to and to != 'compacting' and (frm, to) not in ALLOWED:
            recs.append({**base, 'event': 'unexpected', 'from': frm, 'to': to, 'detail': {'by': event}})
        with open(events_path(sid), 'ab') as f:  # append only: the log is never rewritten
            f.write(''.join(json.dumps(r, sort_keys=True) + '\n' for r in recs).encode('utf-8'))
        return None
    except Exception as e:  # noqa: BLE001 - the log never stops work
        why = f'the event log cannot be written ({type(e).__name__}: {e})'[:WHY_MAX]
        st['last_fault'] = {'at': time.time(), 'why': why}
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


def handed_off_cmd(sid: str) -> str:
    cmd = f'{EXE} {SELF}' if ' ' not in EXE + SELF else f'(in Bash) "{EXE}" "{SELF}"'
    return f'{cmd} handed-off {sid[:8]}'


def run(mode: str, hook: Json) -> str | None:
    sid = str(hook.get('session_id') or '')
    if not sid or hook.get('agent_id'):
        return None
    note, seat, refused = claim(hook) if mode == 'prompt' else (None, None, False)  # before, and apart from, the state lock
    with Lock(state_path(sid) + '.lock') as held:
        text = _run(mode, hook, sid, seat, refused) if held else None  # held elsewhere: skip one reading
    return '\n'.join(t for t in (text, note) if t) or None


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


def _run(mode: str, hook: Json, sid: str, seat: str | None = None, refused: bool = False) -> str | None:
    text = _run_core(mode, hook, sid, seat, refused)
    if mode not in ('prompt', 'session-start') or (mode == 'session-start' and hook.get('source') not in ('compact', 'resume')):
        return text
    try:
        path = state_path(sid)
        st = read_json(path)
        role = str(st.get('role') or '')
        roles: Any = project_config(hook).get('roles')
        if not role or not isinstance(roles, dict) or not isinstance(roles.get(role), dict):
            return text
        words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
        boot = mode == 'session-start' or bool(words and words[0] == '/' + role)
        now = time.time()
        if not boot and now - float(st.get('board_at') or 0) < BOARD_EVERY_S:
            return text
        root = os.environ.get('CLAUDE_PROJECT_DIR') or str(hook.get('cwd') or '')
        if not root or not board_script(root):
            return text  # no board check here: the state is left exactly as it was
        note = board_note(root, f'[roleopt {role}]')
        st = read_json(path)  # the core's own write is in it; ours adds one key
        st['board_at'] = now
        write_json(path, st)
        return '\n'.join(t for t in (text, note) if t) or None
    except Exception:  # noqa: BLE001 - never fail the hook for the board's sake
        return text


def _run_core(mode: str, hook: Json, sid: str, seat: str | None = None, refused: bool = False) -> str | None:
    cfg = project_config(hook)
    roles: Any = cfg.get('roles')
    if not isinstance(roles, dict):
        return None
    roles = cast(Json, roles)
    path = state_path(sid)
    st = read_json(path)
    if seat:
        st['seat'] = seat
    logs: list[str] = []  # an event log fault, said once
    words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
    if words and words[0].startswith('/') and isinstance(roles.get(words[0][1:]), dict):
        typed = words[0][1:]
        other = bool(seat) and seat_kind(str(seat)) != seat_of(typed)  # the window holds another kind of seat
        if not (refused or other):  # a refused command takes no role
            st['role'] = typed
            if 'cycle' not in st:  # the role's first boot in this session
                st['transcript'] = str(hook.get('transcript_path') or '') or None
                if (said := set_cycle(st, sid, typed, 'booting', 'boot', detail={'by': 'the typed command'})):
                    logs.append(said)
        write_json(path, st)
    role = str(st.get('role') or '')
    spec: Any = roles.get(role)
    if not role or not isinstance(spec, dict):
        return None
    spec = cast(Json, spec)
    if hook.get('transcript_path'):
        st['transcript'] = str(hook.get('transcript_path'))
    if mode == 'pre-compact':  # the kind is told from the hooks seen before this one
        _compaction(st, sid, role, hook)
    st.setdefault('seen', {})[mode] = time.time()
    line = int(spec.get('hand_off_at') or 60)
    oldtonew = str(spec.get('oldtonew') or f'{role}-oldtonew')
    head = f'[roleopt {role}]'

    if mode == 'pre-compact':  # plain stdout: the summary's brief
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
        root = os.environ.get('CLAUDE_PROJECT_DIR') or str(hook.get('cwd') or '')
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
            logs.append(set_cycle(st, sid, role, 'booting', 'session-start', listed=True,
                                  detail={'source': source, 'chars': len(text), 'left': left}) or '')
            write_json(path, st)
            return '\n'.join(t for t in (text, *logs) if t)
        text = (f'{head} this window was just compacted: boot again in place now.{seat_s} Invoke the '
                f'{role} skill and follow its boot as an in-place re-boot; this window and its '
                'running agents are its own.')
        text += (' The newest hand-over is the record, the summary only a pointer.'
                 if st.get('handed_off') else
                 ' No hand-over was written before this compaction: reconcile with reality first.')
        logs.append(set_cycle(st, sid, role, 'booting', 'session-start',
                              detail={'source': source, 'chars': len(text),
                                      'handed_off': bool(st.get('handed_off'))}) or '')
        st.update(handed_off=False, fired=[], alarm=False, pct=None)
        st.pop('floor_said', None)  # the re-boot is a new boot: the floor is checked again
        st.pop('resume_from', None)  # a compaction ends the cycle: its boot ends in working
        st.pop('compact_from', None)
        write_json(path, st)
        return '\n'.join(t for t in (text, *logs) if t)

    if mode == 'post-tool' and st.get('cycle') == 'compacting':
        # A compaction's session-start comes before the window's next tool call: in a turn it compacts between two
        # requests, and an idle one swaps when the waking message comes, before the turn's tools. So a post-tool
        # hook still in compacting means the compaction did not happen (cancelled, failed, or held). A prompt hook
        # is no such sign: an idle compaction's waking prompt hook runs before its session-start.
        logs.append(set_cycle(st, sid, role, left_state(st, 'compact_from'), 'no compaction', listed=True,
                              detail={'by': 'post-tool'}) or '')
    transcript = str(hook.get('transcript_path') or '')
    used = used_tokens(transcript) if transcript and os.path.isfile(transcript) else None
    if used is None:
        write_json(path, st)  # keeps the note that this hook ran
        return '\n'.join(logs) or None
    window, compacts_at, source, why, note, setting = capacity(cfg, role)
    if env_setting():
        setting = effective_setting(window, setting)
        compacts_at = setting * 100 // max(1, window)
    warn_at, hand_at, compaction = place_lines(window, setting, GAP_DEFAULT, line, line - 5)
    pct = min(100, used * 100 // max(1, window))
    st['pct'] = pct
    st['reading'] = {'used': used, 'at': time.time()}
    st['capacity'] = {'window': window, 'compacts_at': compacts_at, 'source': source}
    if note:
        st['capacity']['note'] = note  # not a fault: `status` shows it
    st['lines'] = {'warning': warn_at, 'hand_over': hand_at, 'compaction': compaction, 'setting': setting,
                   'gap': GAP_DEFAULT, 'below_floor': below_floor(window)}
    if used >= warn_at and st.get('cycle') == 'booting' and not GATE6:  # the boot ended with no `booted`
        logs.append(set_cycle(st, sid, role, end_boot(st), 'boot implied', used, {'by': 'warning'}, listed=True)
                    or '')
    cyc = cycle_of(st)
    if used >= warn_at and cyc in ('working', 'booting'):
        logs.append(set_cycle(st, sid, role, 'warned', 'warning', used) or '')
    if used >= hand_at and cycle_of(st) == 'warned':
        logs.append(set_cycle(st, sid, role, 'at the line', 'hand-over line', used) or '')
    text = None
    ftext = None
    if why:
        ftext = note_fault(st, role, f'cap:{why}', why,
                          f'It is using the legacy numbers (window {window} tokens) meanwhile.')
    else:
        st.pop('fault_sig', None)
    fired = [str(x) for x in cast(list[Any], st.get('fired') or [])]
    if st.get('handed_off'):
        if pct >= compacts_at + 3 and not st.get('alarm'):
            st['alarm'] = True
            text = (f'{head} handed over in place, but no compaction came by {pct}%: this window '
                    'was likely launched without `claude --autocompact 650000`. Tell the owner.')
    elif used >= hand_at and ('line' not in fired or pct >= int(st.get('nag') or 0) + 2
                              or mode == 'prompt'):
        jumped = 'soon' not in fired  # one reading went from below the warning to past the hand-over
        st['fired'], st['nag'] = ['soon', 'line'], pct
        text = (f'{head} context {pct}% used, the hand-over line: at the next safe step run '
                f'/{oldtonew} in place. It ends by running: {handed_off_cmd(sid)}. The compaction '
                f'follows, and this window boots again as /{role}.')
        if jumped and seat_of(role) == 'tl':
            text += ' ' + DRAIN
    elif used >= warn_at and 'soon' not in fired:
        st['fired'] = ['soon']
        text = (f'{head} context {pct}% used: the hand-over is at {hand_at} tokens ({hand_at * 100 // window}%). '
                f'Start no long step: after this warning start no step that adds more than {S_TOKENS} tokens '
                'of context before its next record (a commit, a push or a sent message), and no big '
                'parallel reads, which can jump past the line before it is read.')
        if seat_of(role) == 'tl':
            text += ' ' + DRAIN
    ftext2 = None
    if below_floor(window) and not st.get('floor_said'):
        st['floor_said'] = True
        ftext2 = (f'{head} this window ({window} tokens) is below the floor. A role needs its boot '
                  f'({BOOT_TOKENS}) and one step of S ({S_TOKENS}) before the warning at 55%, a second step before '
                  f'the hand-over at 60%, and M ({M_TOKENS}) before the compaction at {NOMINAL_COMPACTION_PCT}%. '
                  f'It cannot finish one step between its boot and its warning. Use a window of at least '
                  f'{floor_window()} tokens. Work continues.')
    write_json(path, st)
    return '\n'.join(t for t in (ftext, ftext2, text, *logs) if t) or None


def _compaction(st: Json, sid: str, role: str, hook: Json) -> None:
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
        set_cycle(st, sid, role, 'compacting', 'compaction', used, {**facts, 'trigger': hook.get('trigger')},
                  say=False)
    except Exception as e:  # noqa: BLE001
        st['cycle'] = 'compacting'
        st['last_fault'] = {'at': time.time(),
                            'why': f'the compaction event failed ({type(e).__name__}: {e})'[:WHY_MAX]}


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
        st = read_json(path)
        st.update(handed_off=True, handed_off_at=time.time())
        said = set_cycle(st, sid, str(st.get('role') or ''), 'handed off', 'handed-off',
                         detail={'retire': '--retire' in args})
        if '--retire' in args:  # handed to a new window: this one never boots the role again
            st['role'] = None
        write_json(path, st)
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
    st = read_json(state_path(sid))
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
               if isinstance(rd, dict) else 'no reading yet')
    capacity_s = (f'capacity {cast(Json, cap).get("window")} tokens from {cast(Json, cap).get("source")}'
                  + (f' ({cast(Json, cap).get("note")})' if isinstance(cap, dict) and cast(Json, cap).get('note') else '')
                  if isinstance(cap, dict) else 'capacity not yet known')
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
        lines_s = (f' | lines warning {ln.get("warning")} hand-over {ln.get("hand_over")} compaction '
                   f'{ln.get("compaction")} (gap {ln.get("gap")})'
                   + (' | BELOW THE FLOOR' if ln.get('below_floor') else ''))
    print(f'roleopt status: {"UNHEALTHY " + "; ".join(bad) if bad else "OK"} | session {sid[:8]} '
          f'role {st.get("role")} | state {st.get("cycle") or "not yet logged"} | hooks {modes} | {reading} | '
          f'{capacity_s} | {fault_s}{lines_s}')
    return 1 if bad else 0


def booted(args: list[str]) -> int:
    """The end of a role's boot: booting -> the state a resume left, else working. Outside a boot the state is kept
    (an implied boot already ended it). In this version the transition only; the boot's checks (gate 6) come with
    the gates. Refused, writing nothing, in a window that holds no role."""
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
        st = read_json(path)
        role = str(st.get('role') or '')
        if not role:
            print('roleopt: this window holds no role: booted is the end of a role\'s boot', file=sys.stderr)
            return 2
        booting = st.get('cycle') == 'booting'
        to = end_boot(st) if booting else cycle_of(st)
        said = set_cycle(st, sid, role, to, 'booted', listed=True, detail={} if booting else {'booting': False})
        write_json(path, st)
    if said:
        print(said, file=sys.stderr)
    print(f'roleopt: session {sid[:8]} marked booted (the state only; the boot\'s checks come with the gates)')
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
             + (f'at {booted_e.get("at")}' if booted_e else 'not run' if GATE6 else
                (f'not run, boot implied at {implied.get("at")}; ' if implied else 'not run; ') + unconfirmed))
    show('', "the boot's checks", GATES)
    for n, label, name in (('2', 'the warning', 'warning'), ('3', 'the hand-over line', 'hand-over line'),
                           ('4', 'the hand-over', 'handed-off')):
        e = first(name, span)
        if e is None and idle:
            show(n, label, 'not expected in an idle cycle')
        elif e is None and b is None:
            show(n, label, 'not in the log, which began mid-cycle')
        else:
            show(n, label, _mark(e))
        if n == '2':
            show('', 'the step rule', GATES)
    show('', 'gate refusals', GATES)
    if c is None:
        for n, label in (('5', 'the compaction'), ('6', 'the session-start line'), ('7', 'the boot again')):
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
        show('5', 'the compaction', text)
        if rec_kind and rec_kind != hook_kind:
            print(f"  note: the transcript's record says {rec_kind}, the pre-compact hook said {hook_kind}: "
                  "the record's kind is used")
        show('6', 'the session-start line', 'missing' if s is None else
             f'present {evs[s].get("at")} (source {cast(Json, evs[s].get("detail") or {}).get("source")}, '
             f'{cast(Json, evs[s].get("detail") or {}).get("chars")} characters)')
        nxt = next((i for i in comps if i > c and (s is None or i > s)), len(evs))
        again = first('booted', evs[s + 1:nxt]) if s is not None else None
        implied = first('boot implied', evs[s + 1:nxt]) if s is not None else None
        show('7', 'the boot again', f'booted at {again.get("at")}' if again else 'missing' if GATE6 else
             (f'boot implied at {implied.get("at")}; ' if implied else '') + unconfirmed)
    odd = [e for e in evs[(b if b is not None else 0):stop + 1] if e.get('event') == 'unexpected']
    for e in odd:
        print(f'  unexpected: {e.get("from")} -> {e.get("to")} by {cast(Json, e.get("detail") or {}).get("by")} '
              f'at {e.get("at")}')
    print(f'roleopt check: {missing} mark{"s" if missing != 1 else ""} missing'
          + ('' if b is not None else ' (the cycle is incomplete in the log)'))


def main(argv: list[str]) -> int:
    mode = argv[1] if len(argv) > 1 else ''
    try:
        return _main(mode, argv)
    except Exception as e:  # cannot even report: exit 1 (never 2, which would reject the prompt)
        print(f'roleopt gauge failed: {type(e).__name__}: {e}', file=sys.stderr)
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
    if mode not in EVENT and mode != 'pre-compact':
        return 0
    try:
        hook: Any = json.loads(sys.stdin.buffer.read().decode('utf-8') or '{}')
    except ValueError:
        return 0  # input that is not JSON is not the gauge's fault
    try:
        text = run(mode, cast(Json, hook)) if isinstance(hook, dict) else None
    except Exception as e:  # never fail a prompt, a tool call or a compaction: say so once, go on
        text = report_fault(mode, cast(Json, hook), e) if isinstance(hook, dict) else None
        if mode == 'pre-compact':
            text = None  # its stdout would become the summary's instructions
    if text and mode == 'pre-compact':
        sys.stdout.write(text)
    elif text:
        out = {'hookSpecificOutput': {'hookEventName': EVENT[mode], 'additionalContext': text}}
        sys.stdout.write(json.dumps(out))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
