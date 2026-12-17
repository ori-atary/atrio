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

Capacity: the denominator of the percentage is the context window of the window's seat, read from the
installation profile (docs/gauge-failures.md). When the profile gives no value, the project's own
`usable_tokens` and `compacts_at` apply, as before.

A hook run never gets in the way (monitoring fails open) and never goes quiet about it: a fault the
gauge catches adds one line of context to the window and is kept in the session's state, and a gauge
that cannot run exits 1 so that the harness shows its own notice. It never exits 2, which would reject
the prompt. Monitoring only: an authority guard fails closed, this does not.

The lines are token counts placed by one rule (see M_TOKENS below): the hand-over is the earlier of hand_off_at %
of the window and (the compaction point - M); the warning is the earlier of (hand_off_at - 5) % and (hand-over - S).
The compaction point is the setting (the profile's autocompact, else compacts_at; CLAUDE_CODE_AUTO_COMPACT_WINDOW
beats both) less the gap: a default until a first compaction under that setting is seen, then the real one. A choice:
with only a percent known the setting is that percent of the window, and the rule's C is not, so the lines sit
earlier than the rule's (safe); a learned record keeps the setting's source, and its `pre_tokens` is the measure.
The settings files are not read.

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
# Where the harness fires below its setting. The Architect's ruling for this brief: the largest gap measured on the
# 650000 windows (33,148), rounded up. Used until the gauge has seen a compaction of that setting.
GAP_DEFAULT = 34_000
# A gap the gauge accepts as learned: an automatic compaction within this many tokens of the setting. Idle
# compactions come at 210k to 500k (docs/harness-facts.md) and are far outside it. A choice, not a measure.
GAP_LEARN_MAX = 64_000
# A compaction counts as the harness firing only when the window's last reading was less than this many seconds
# before it. Idle compactions were measured 54.8 minutes or more after the last reply, full ones within 1.9 minutes
# (review of brief atrio-20261216-2); the 30 minutes is a choice between them.
IDLE_S = 30 * 60
# The environment value is clamped: at least this many tokens, at most the window.
ENV_FLOOR = 100_000
# The boot's end, the largest measured re-boot (consult atrio-20261213-2, 3.1: 83k to 112k), and the compaction's
# nominal share of the window, for the floor: 0.65 W must be at least BOOT + M + 2 S.
BOOT_TOKENS = 112_000
NOMINAL_COMPACTION_PCT = 65
# The floor (the Architect's ruling for this brief): the largest window of three bounds, one for each line. By the
# rule's own lines the window must leave the boot and one step S before the warning at 55 %, the boot and two steps
# before the hand-over at 60 %, and the boot, M and two steps before the compaction at 65 %.
# The TL's drain must end before an idle compaction can come: the shortest one measured came 55.2 minutes after the
# last request (lanes.md, same section). The value is a choice with a margin, not a measure.
DRAIN_MINUTES = 40
AUTO_COMPACT_ENV = 'CLAUDE_CODE_AUTO_COMPACT_WINDOW'
# The TL's drain (consult atrio-20261217-6, part 6, the middle road): said with the warning, or with the hand-over
# line when one reading jumps past the warning.
DRAIN = ('Drain your sub-agents now: start no new sub-agent; send each running one, by its id, '
         'one line: finish your current phase, push, put your report in your last commit message, '
         'and end your turn. Never stop one from your side, since a stopped sub-agent cannot be '
         'resumed. Hand over when all have ended, or at the hand-over line, or '
         f'{DRAIN_MINUTES} minutes after this warning, whichever comes first. Write each '
         "sub-agent's id, branch and phase in your state file: ids, not names.")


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


def capacity(cfg: Json, role: str) -> tuple[int, int, str, str | None, str | None, int, str]:
    """(window tokens, compaction point in %, source, fault, note, setting, setting source) for a role's window.

    The setting is the compaction value the harness was given, in tokens: the seat's `autocompact` when the
    profile gives it ('profile'), else the compaction point in % of the window ('percent').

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
        return (*legacy, None, None, lset, 'percent')
    path = profile_path()
    try:
        with open(path, 'rb') as f:
            text = f.read().decode('utf-8')
    except FileNotFoundError:
        text = None
    except (OSError, ValueError) as e:
        return (*legacy, f'the installation profile cannot be read ({type(e).__name__})', None, lset, 'percent')
    expected = not cfg.get('usable_tokens')  # a project with no number of its own relies on the profile
    if text is None:
        why = 'the installation profile is missing'
        return (*legacy, why if expected else None, None, lset, 'percent')
    values, why = profile_block(text)
    if values is None:
        if why == 'no block':
            return (*legacy, 'the installation profile has no values block' if expected else None, None, lset, 'percent')
        return (*legacy, why, None, lset, 'percent')
    seats: Any = values.get('seats')
    entry: Any = cast(Json, seats).get(seat) if isinstance(seats, dict) else None
    if not isinstance(entry, dict):
        return (*legacy, f'the installation profile has no values for the {seat} seat', None, lset, 'percent')
    entry = cast(Json, entry)
    win: Any = entry.get('context_window')
    if _unset(win):
        return (*legacy, None, 'profile value not set', lset, 'percent')
    if not _posint(win):
        return (*legacy, f'the {seat} seat has no valid context_window in the installation profile', None, lset, 'percent')
    ac: Any = entry.get('autocompact')
    if _unset(ac):
        return win, at, 'profile', None, None, win * at // 100, 'percent'
    if not _posint(ac) or ac > win:
        return (*legacy, f'the {seat} seat has an invalid autocompact in the installation profile', None, lset, 'percent')
    return win, ac * 100 // win, 'profile', None, None, ac, 'profile'


def env_setting() -> int | None:
    """The compaction value in the hook's own environment: the harness obeys it above every file."""
    v = os.environ.get(AUTO_COMPACT_ENV, '').strip()
    return int(v) if v.isascii() and v.isdigit() and int(v) > 0 else None


def effective_setting(window: int, setting: int, source: str) -> tuple[int, str]:
    """The setting in force: the environment value (clamped to ENV_FLOOR .. the window) beats every file."""
    pinned = env_setting()
    if pinned:
        return min(window, max(ENV_FLOOR, pinned)), 'env'
    return setting, source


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


def gaps_path() -> str:
    return os.path.join(state_dir(), 'learned', 'compaction-gaps.json')


def learned_gap(setting: int) -> int | None:
    """The gap seen at the last real compaction under this setting, if any."""
    rec: Any = read_json(gaps_path()).get(str(setting))
    g: Any = cast(Json, rec).get('gap') if isinstance(rec, dict) else None
    return g if isinstance(g, int) and not isinstance(g, bool) and abs(g) <= GAP_LEARN_MAX else None


def _boundary(lines: list[bytes]) -> tuple[bool, int | None]:
    """(found, count): the newest compaction record among these lines, and the harness's count before it when it
    was automatic and carries one."""
    for raw in reversed(lines):
        if b'compact_boundary' not in raw:
            continue
        try:
            o: Any = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(o, dict) or cast(Json, o).get('subtype') != 'compact_boundary':
            continue
        meta: Any = cast(Json, o).get('compactMetadata')
        pre: Any = cast(Json, meta).get('preTokens') if isinstance(meta, dict) else None
        if isinstance(meta, dict) and cast(Json, meta).get('trigger') == 'auto' and _posint(pre):
            return True, cast(int, pre)
        return True, None  # the newest record is a manual one, or has no count
    return False, None


def last_compaction(transcript: str) -> int | None:
    """The harness's own count before the newest automatic compaction in the transcript, read from the end as
    used_tokens does: 256 KB, then 4 MB (the record sits 205 KB to 316 KB before the hook's own, measured)."""
    try:
        size = os.path.getsize(transcript)
        for tail in TAILS:
            with open(transcript, 'rb') as f:
                f.seek(max(0, size - tail))
                found, pre = _boundary(f.read().split(b'\n'))
            if found or tail >= size:
                return pre
    except OSError:
        return None
    return None


def learn_gap(transcript: str, setting: int, source: str = 'profile') -> tuple[str, int, int] | None:
    """After a compaction: ('learned' | 'far', count before it, gap) for the newest automatic one, else None.

    A gap within GAP_LEARN_MAX of the setting is kept for that setting, with its source. The record's `pre_tokens`
    is the measure, not `gap`: with only a percent known (source 'percent') the setting is the gauge's own, not
    the harness's. A far one is not kept."""
    pre = last_compaction(transcript) if transcript and os.path.isfile(transcript) else None
    if pre is None:
        return None
    gap = setting - pre
    if abs(gap) > GAP_LEARN_MAX:
        return 'far', pre, gap
    path = gaps_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with Lock(path + '.lock') as held:
        if held:
            rec = read_json(path)
            rec[str(setting)] = {'gap': gap, 'pre_tokens': pre, 'setting_source': source, 'at': time.time()}
            write_json(path, rec)
    return 'learned', pre, gap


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


def _run(mode: str, hook: Json, sid: str, seat: str | None = None, refused: bool = False) -> str | None:
    cfg = project_config(hook)
    roles: Any = cfg.get('roles')
    if not isinstance(roles, dict):
        return None
    roles = cast(Json, roles)
    path = state_path(sid)
    st = read_json(path)
    if seat:
        st['seat'] = seat
    words = str(hook.get('prompt') or '').split() if mode == 'prompt' else []
    if words and words[0].startswith('/') and isinstance(roles.get(words[0][1:]), dict):
        typed = words[0][1:]
        other = bool(seat) and seat_kind(str(seat)) != seat_of(typed)  # the window holds another kind of seat
        if not (refused or other):  # a refused command takes no role
            st['role'] = typed
        write_json(path, st)
    role = str(st.get('role') or '')
    spec: Any = roles.get(role)
    if not role or not isinstance(spec, dict):
        return None
    spec = cast(Json, spec)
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
            write_json(path, st)
            return (f'{head} this window was just resumed: boot again in place now, since a resume drops '
                    f'the skill\'s hooks.{seat_s} Invoke the {role} skill and follow its boot as an '
                    'in-place re-boot; this window and its running agents are its own.')
        text = (f'{head} this window was just compacted: boot again in place now.{seat_s} Invoke the '
                f'{role} skill and follow its boot as an in-place re-boot; this window and its '
                'running agents are its own.')
        text += (' The newest hand-over is the record, the summary only a pointer.'
                 if st.get('handed_off') else
                 ' No hand-over was written before this compaction: reconcile with reality first.')
        st.update(handed_off=False, fired=[], alarm=False, pct=None)
        st.pop('floor_said', None)  # the re-boot is a new boot: the floor is checked again
        try:  # learning never costs the re-boot its line
            w0, _, _, _, _, set0, src0 = capacity(cfg, role)
            set0, src0 = effective_setting(w0, set0, src0)
            rd0: Any = st.get('reading')
            at0: Any = cast(Json, rd0).get('at') if isinstance(rd0, dict) else None
            # a compaction that came long after the last reading was not the window filling: not learned
            if isinstance(at0, (int, float)) and time.time() - at0 < IDLE_S:
                got = learn_gap(str(hook.get('transcript_path') or ''), set0, src0)
                if got and got[0] == 'far' and not st.get('far_compaction'):
                    g0 = learned_gap(set0)
                    expected = set0 - (GAP_DEFAULT if g0 is None else g0)
                    st['far_compaction'] = {'pre_tokens': got[1], 'expected': expected, 'setting': set0,
                                            'at': time.time()}
                    text += (f' This compaction came at {got[1]} tokens, far from where the gauge expected it '
                             f'({expected} tokens: the setting {set0} less a gap of '
                             f'{GAP_DEFAULT if g0 is None else g0}). The compaction setting of this window may be '
                             'wrong, or it was launched without one. The lines are not moved by it. Tell the owner.')
        except Exception as e:
            note_fault(st, role, 'learn', f'learning the compaction gap failed: {type(e).__name__}',
                       'The lines use the default gap.', say=False)
        write_json(path, st)
        return text

    transcript = str(hook.get('transcript_path') or '')
    used = used_tokens(transcript) if transcript and os.path.isfile(transcript) else None
    if used is None:
        write_json(path, st)  # keeps the note that this hook ran
        return None
    window, compacts_at, source, why, note, setting, setting_src = capacity(cfg, role)
    setting, setting_src = effective_setting(window, setting, setting_src)
    if setting_src == 'env':
        compacts_at = setting * 100 // max(1, window)
    gap = learned_gap(setting)
    warn_at, hand_at, compaction = place_lines(window, setting, GAP_DEFAULT if gap is None else gap,
                                               line, line - 5)
    pct = min(100, used * 100 // max(1, window))
    st['pct'] = pct
    st['reading'] = {'used': used, 'at': time.time()}
    st['capacity'] = {'window': window, 'compacts_at': compacts_at, 'source': source}
    if note:
        st['capacity']['note'] = note  # not a fault: `status` shows it
    st['lines'] = {'warning': warn_at, 'hand_over': hand_at, 'compaction': compaction, 'setting': setting,
                   'setting_source': setting_src, 'gap': GAP_DEFAULT if gap is None else gap,
                   'gap_source': 'default' if gap is None else 'learned', 'below_floor': below_floor(window)}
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
    return '\n'.join(t for t in (ftext, ftext2, text) if t) or None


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
        if '--retire' in args:  # handed to a new window: this one never boots the role again
            st['role'] = None
        write_json(path, st)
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
                   f'{ln.get("compaction")} (gap {ln.get("gap")}, {ln.get("gap_source")})'
                   + (' | BELOW THE FLOOR' if ln.get('below_floor') else ''))
    print(f'roleopt status: {"UNHEALTHY " + "; ".join(bad) if bad else "OK"} | session {sid[:8]} '
          f'role {st.get("role")} | hooks {modes} | {reading} | {capacity_s} | {fault_s}{lines_s}')
    return 1 if bad else 0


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
