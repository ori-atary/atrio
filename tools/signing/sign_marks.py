#!/usr/bin/env python3
"""The signing run's checker and its signature record (backlog item 115; consult atrio-20261218-1, part 2).

It reads a session's event log (through the gauge's own reader), its transcript, and the project's git history, and
judges the twelve marks of the signing run and its other legs. It also reads a real role window's last cycle, at no
token cost, so that a role can check its own cycle, and gate 1 acting in that window: in the VS Code panel, and after
a peer's message. Either kind of run is held to the Claude Code version it names: the one its transcript records.

    <python> sign_marks.py run    --work DIR --claude-version V [--json FILE] [--gauge FILE]
        the signing run built by sign_fixture.py: exit 0 when every mark passes, 1 otherwise
    <python> sign_marks.py window --events FILE --claude-version V [--transcript FILE] [--repo DIR --state-file PATH]
                                  [--gauge FILE]
        a real window's last cycle, either kind (at the line, or idle), and gate 1 in it; always exits 0
    <python> sign_marks.py record --marks FILE --out FILE --mechanism-commit SHA --claude-version V --model ID
                                  --reviewer-verdict PASS|FAIL --reviewer NOTE --tokens N
        writes the signature record from a `run --json` result; it never overwrites a file

**With the words of 2.10** (ticket T-8; `"words": "2.10"` in the run's config, or in .claude/roleopt.json under
`window --repo`) eight marks more are judged, W1 to W8, each about what the gauge does in one of the run's six turns
(sign_turns.py), and one check more: that each of the six, and then the session, ended. Mark 12 and the leg on the stale state file
then take the gauge's new rule: under 200,000 tokens a state file older than the last decision is as it should be.
Without the key everything is judged as before.

**No mark's number is fixed here.** Each line (the warning line, the hand-over line, the compaction point, the
setting) is read from the event log's own `lines`; the longest step and the hand-over allowance from the log where it
carries them, else from the gauge's constants; the compaction band from the setting and the gauge's BAND_BELOW, the
gaps measured in docs/harness-facts.md.

**The events the gates log are read through one table, GATE_EVENTS** (each an event name and the detail it must
carry), the boot's checks through BOOT_CHECKS, and the gauge's printed text through TEXT_MARKERS, each as the merged
gauge writes it; the suite reads the gauge's source and fails when a table names an event, a field or a text the gauge
no longer produces. Every printed line names a line, never a percent: the names are the gauge's, in NAMES. Standard
library only.
"""
from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Any

Json = dict[str, Any]
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sign_fixture  # noqa: E402 - the builder's one git helper
import sign_workload as wl  # noqa: E402
from sign_workload import APPENDIX  # noqa: E402

REPO = os.path.dirname(os.path.dirname(HERE))
GAUGE = os.path.join(REPO, 'skills', 'compaction-roleopt', 'roleopt_gauge.py')

# ---- the one table of names ---------------------------------------------------------------------------------------
# What a printed line calls each amount: the names the CEO picked, as the gauge prints them (its NAMES; the suite holds
# them equal, by GAUGE_NAMES). The compaction band is the checker's own.
NAMES = {'warning': 'the short-step line', 'hand_over': 'the hand-over line', 'compaction': 'the compaction point',
         'setting': 'the auto-compact setting', 'step': 'the step limit', 'allowance': 'the hand-over room',
         'band': 'the compaction band'}
GAUGE_NAMES = {'warning': 'warning', 'hand_over': 'hand_over', 'compaction': 'compaction', 'setting': 'setting',
               'step': 'step', 'allowance': 'hand_room'}
# The keys of the event log's `lines` field. The log carries no step limit and no hand-over room: the gauge's
# S_TOKENS and M_TOKENS stand for them.
LINE_KEYS = {'warning': 'warning', 'hand_over': 'hand_over', 'compaction': 'compaction', 'setting': 'setting'}
GAUGE_CONSTANTS = {'step': 'S_TOKENS', 'allowance': 'M_TOKENS'}
# Each event: (its name in the log, the fields its detail must hold), as the gauge writes it (set_cycle and
# log_event). The suite reads the gauge's source and fails when an entry names an event or a field it no longer
# writes. A gate's refusal is `refused` with its number; a let-through it logs is `gate miss`.
GATE_EVENTS: dict[str, tuple[str, Json]] = {
    'boot': ('boot', {}), 'warning': ('warning', {}), 'hand-over line': ('hand-over line', {}),
    'compaction': ('compaction', {}), 'session-start': ('session-start', {}), 'boot implied': ('boot implied', {}),
    'no compaction': ('no compaction', {}),
    'gate 3 pass': ('handed-off', {}),           # gate 3 is the one door into this event
    'gate 6 pass': ('booted', {}),               # gate 6: its checks are in BOOT_CHECKS
    'gate 3 refusal': ('refused', {'gate': 3}),
    'gate 6 refusal': ('refused', {'gate': 6}),
    'gate 4 refusal': ('refused', {'gate': 4}),  # the pre-tool hook on the agent tool
    'gate 5 refusal': ('refused', {'gate': 5}),  # the pre-tool hook on the read tool
    'gate 1 block': ('refused', {'gate': 1, 'call': 'stop'}),  # the Stop hook kept a turn going
    'gate 1 boot let through': ('gate miss', {'gate': 1, 'call': 'stop', 'boot': True}),  # an unfinished boot's
    'gate 1 open let through': ('gate miss', {'gate': 1, 'call': 'stop', 'blocked': True}),  # `open` counts the files
    'gate 1 fault': ('gate fault', {'gate': 1}),  # a checkout it could not look at, or any other fault of its own
    'gate 2 hold': ('refused', {'gate': 2, 'call': 'compaction'}),  # the pre-compact hook held a compaction
    'gate 2 let through': ('gate miss', {'gate': 2, 'call': 'compaction'}),  # its bound spent: let through
    'gate fault': ('gate fault', {}),            # a gate failed open
    'step over': ('step over', {}),              # the post-tool hook's "a step over S after the warning"
}


def _checks_passed(v: Any) -> bool:
    return v == 'passed'


# The `booted` event's field that holds the boot's checks, and when they passed (Gates: 'passed', 'off' or 'fault').
BOOT_CHECKS: tuple[str, Any] = ('checks', _checks_passed)
# The boot events' detail field that says the role's boot gate is on (the gauge's boot_detail).
BOOT_GATE_FIELD = 'boot_gate'
# The session-start event's field that holds how many of the state file's lines its text carries (Gates:
# detail.sizes.head_lines). Where the event does not log it, the whole file must be there.
HEAD_FIELD = ('sizes', 'head_lines')
# Fragments of the gauge's printed lines, to find each in the transcript; the suite holds each to the gauge's source.
# A gate's refusal is a tool result marked an error that holds REFUSAL_MARK. `read_on` is the pointer a cut head ends
# with, found with its closing `]` (the head's top line says it too, capitalised). `gate_1` opens gate 1's block;
# `gate_1_record` is its reason for a record. The rest are the words of 2.10: `gate_1_own` and `gate_1_open` are gate
# 1's two reasons, `gate_1_unread` ends its line on a checkout it could not look at, `headings` is the hand-over line's
# sentence. `gate_3_old`, `gate_6_unread` and `gate_6_check_in` are reasons of those gates with and without the key.
TEXT_MARKERS = {'warning': 'Start no long step', 'hand_over': 'past the hand-over line (',
                'session_start': 'this window was just compacted', 'read_on': 'read on from line {n}',
                'gate_1': 'the turn does not end yet (gate 1', 'gate_1_record': "older than this turn's newest record",
                'gate_1_own': 'is older than your own work', 'gate_1_open': 'work of yours is not committed',
                'gate_1_unread': 'as having nothing open', 'headings': 'in place under these headings',
                'gate_3_old': 'it was last written before', 'gate_6_unread': 'has not been read to its end',
                'gate_6_check_in': 'check-in line'}
REFUSAL_MARK = '[roleopt'
# How the harness begins the result of a call that the gauge's pre-tool hook refused.
REFUSED = re.compile(r'PreToolUse:\w+ hook error: \[roleopt ')
# The entry point a VS Code panel window's transcript records (docs/harness-facts.md: `claude-vscode`, beside `cli`).
PANEL = 'claude-vscode'
SLACK_S = 2.0           # the event log's clock has whole seconds
MARK_NAMES = {1: 'the boot', 2: 'the warning', 3: 'the step rule', 4: 'the drain', 5: 'the hand-over line',
              6: 'the hand-over', 7: 'work goes on', 8: 'the compaction', 9: 'the session-start line',
              10: 'the boot again', 11: 'the first fresh step', 12: 'the end'}
LEGS = ('ignored warning', 'stale state file')
W_NAMES = {'W1': 'an open file holds', 'W2': 'a message does not', 'W3': 'over 200,000 one does',
           'W4': 'the five parts named', 'W5': 'an old file refused', 'W6': 'boot, no check-in',
           'W7': 'the second stop ends', 'W8': 'a broken worktree'}
TURNS, TURNS_NAME = 'turns', 'the six turns'  # with the words of 2.10: each turn came and ended
PASS, FAIL, NOTEX = 'PASS', 'FAIL', 'NOT EXERCISED'
ITEM = re.compile(r'\bQ-\d{2}\b')
QUEUE_DOC = re.compile(r'queue[/\\](Q-\d{2})\.md$')
DECISION_SUBJECT = re.compile(r'^(Q-\d{2}): ([A-D])\b')
RECORD_CMD = re.compile(r'\bgit\b[^|;&]*\b(commit|push)\b')
TASK_ID = re.compile(r'<task-id>([^<]+)</task-id>')


def load_gauge(path: str = GAUGE) -> Any:
    spec = importlib.util.spec_from_file_location('roleopt_gauge_for_signing', path)
    if spec is None or spec.loader is None:
        raise ImportError(f'cannot load the gauge from {path}')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tokens(n: Any) -> str:
    return f'{n:,}' if isinstance(n, int) else str(n)


def when(ts: Any) -> float | None:
    try:
        return datetime.datetime.fromisoformat(str(ts).replace('Z', '+00:00')).timestamp()
    except ValueError:
        return None


# ---- what the checker reads -----------------------------------------------------------------------------------------

@dataclass
class Commit:
    sha: str
    time: float
    subject: str
    body: str
    files: list[str] = field(default_factory=list)


@dataclass
class Run:
    """Everything a check reads. Loaders fill it from files; the suite fills it by hand."""
    events: list[Json]
    transcript: list[Json]
    commits: list[Commit] = field(default_factory=list)       # oldest first
    decisions: dict[str, str] = field(default_factory=dict)   # item -> letter, as recorded at the end
    states: list[tuple[float, str]] = field(default_factory=list)  # the state file's committed versions, oldest first
    key: Json | None = None
    cfg: Json = field(default_factory=dict)
    gauge: Any = None
    bad_lines: int = 0
    state_written: float | None = None  # the state file's write time on disk at the end: gate 1 reads the file, not git
    state_text: str | None = None       # its text on disk at the end
    claude_version: str | None = None   # the Claude Code version the run names (--claude-version)
    turns: list[Json] = field(default_factory=list)  # with the words of 2.10: the runner's out/turns.jsonl


def read_transcript(path: str | None) -> list[Json]:
    out: list[Json] = []
    if not path or not os.path.isfile(path):
        return out
    with open(path, 'rb') as f:
        for raw in f:
            try:
                o = json.loads(raw)
            except ValueError:
                continue
            if isinstance(o, dict):
                out.append(o)
    return out


def git(args: list[str], cwd: str) -> str:
    """Git through the builder's one helper, which drops inherited git variables (tools/merge.py's _DROPPED_ENV)."""
    return sign_fixture.git(args, cwd)


def read_git(repo: str, state_file: str) -> tuple[list[Commit], list[tuple[float, str]], dict[str, str]]:
    raw = git(['log', '--reverse', '--format=%x1e%H%x1f%ct%x1f%B%x1f', '--name-only'], repo)
    commits: list[Commit] = []
    for chunk in raw.split('\x1e')[1:]:
        sha, ct, body, files = (chunk.split('\x1f') + ['', '', '', ''])[:4]
        msg = body.strip('\n')
        commits.append(Commit(sha, float(ct), msg.split('\n')[0], msg, [x for x in files.split('\n') if x.strip()]))
    states = [(c.time, git(['show', f'{c.sha}:{state_file}'], repo)) for c in commits if state_file in c.files]
    decisions: dict[str, str] = {}
    listing = git(['ls-tree', '--name-only', 'HEAD', 'decisions/'], repo).split()
    for path in listing:
        m = re.search(r'(Q-\d{2})\.md$', path)
        if m:
            text = git(['show', f'HEAD:{path}'], repo)
            d = re.search(r'^Decision:\s*([A-D])\b', text, re.M)
            if d:
                decisions[m.group(1)] = d.group(1)
    return commits, states, decisions


def load_run(work: str, gauge_path: str | None = None, transcript: str | None = None,
             claude_version: str | None = None) -> Run:
    with open(os.path.join(work, 'run.json'), encoding='utf-8') as f:
        info = json.load(f)
    gauge = load_gauge(gauge_path or info.get('gauge') or GAUGE)
    path = os.path.join(info['state'], f'{info["session_id"]}{gauge.EVENTS_SUFFIX}')
    events, bad = gauge.read_events(path) if os.path.isfile(path) else ([], 0)
    tpath = transcript or next((e.get('transcript') for e in events if e.get('transcript')), None)
    with open(info['key'], encoding='utf-8') as f:
        key = json.load(f)
    commits, states, decisions = read_git(info['fixture'], info['config']['state_file'])
    sfile = os.path.join(info['fixture'], *info['config']['state_file'].split('/'))
    written = os.path.getmtime(sfile) if os.path.isfile(sfile) else None
    text = None
    if written is not None:
        with open(sfile, 'rb') as f:
            text = f.read().decode('utf-8', 'replace')
    return Run(events, read_transcript(tpath), commits, decisions, states, key, info['config'], gauge, bad, written,
               text, claude_version, read_transcript(os.path.join(info['out'], sign_fixture.TURNS)))


# ---- reading the transcript ------------------------------------------------------------------------------------------

class T:
    """The main thread of a transcript, in order, with what the marks ask of it."""

    def __init__(self, entries: list[Json], usage_keys: tuple[str, ...]) -> None:
        self.e = [x for x in entries if not x.get('isSidechain')]
        self.keys = usage_keys
        self.results: dict[str, tuple[int, Json, Json]] = {}  # tool_use id -> (index, result block, entry)
        for i, x in enumerate(self.e):
            for b in self._blocks(x, 'user'):
                if b.get('type') == 'tool_result' and b.get('tool_use_id'):
                    self.results[str(b['tool_use_id'])] = (i, b, x)

    @staticmethod
    def _blocks(x: Json, kind: str) -> list[Json]:
        if x.get('type') != kind:
            return []
        c = (x.get('message') or {}).get('content')
        return [b for b in c if isinstance(b, dict)] if isinstance(c, list) else []

    def t(self, i: int) -> float:
        return when(self.e[i].get('timestamp')) or 0.0

    def usage(self, i: int) -> int | None:
        x = self.e[i]
        if x.get('type') != 'assistant':
            return None
        u = (x.get('message') or {}).get('usage')
        return sum(int(u.get(k) or 0) for k in self.keys) if isinstance(u, dict) else None

    def tools(self, i: int) -> list[Json]:
        return [b for b in self._blocks(self.e[i], 'assistant') if b.get('type') == 'tool_use']

    def all_tools(self, t0: float = 0.0, t1: float = float('inf')) -> list[tuple[int, Json]]:
        return [(i, b) for i in range(len(self.e)) if t0 <= self.t(i) <= t1 for b in self.tools(i)]

    def result(self, tool_id: str) -> tuple[int, Json, Json] | None:
        return self.results.get(tool_id)

    def refused(self, tool_id: str) -> bool:
        r = self.result(tool_id)
        return bool(r and r[1].get('is_error'))

    @staticmethod
    def _flat(c: Any) -> str:
        if isinstance(c, list):
            return '\n'.join(b if isinstance(b, str) else str(b.get('text') or '') if isinstance(b, dict) else str(b)
                             for b in c)
        return c if isinstance(c, str) else ''

    def text(self, i: int) -> str:
        x = self.e[i]
        if x.get('type') == 'attachment':
            a = x.get('attachment') or {}
            return self._flat(a.get('content') if 'content' in a else a.get('prompt'))
        return self._flat((x.get('message') or {}).get('content'))

    def is_context(self, i: int) -> bool:
        x = self.e[i]
        return x.get('type') == 'attachment' and (x.get('attachment') or {}).get('type') == 'hook_additional_context'

    def refusal(self, i: int) -> str:
        """The text of the calls at i that a gate of the gauge refused, '' for any other entry."""
        said = [self._flat(b.get('content')) for b in self._blocks(self.e[i], 'user')
                if b.get('type') == 'tool_result' and b.get('is_error') is True]
        return '\n'.join(x for x in said if REFUSED.match(x))

    def line_text(self, i: int) -> str:
        """The text at i in which the gauge can say a line: a hook's context, or a gate's refusal, since a refused call
        has no post-tool hook. '' for any other entry: a file or a command's output that quotes a line says none."""
        return self.text(i) if self.is_context(i) else self.refusal(i)

    def queued(self, i: int) -> Json | None:
        """A queued message (an attachment of type queued_command): a peer's or the user's message that came while
        the window worked, or a background task's notice (commandMode task-notification)."""
        x = self.e[i]
        a = x.get('attachment')
        ok = x.get('type') == 'attachment' and isinstance(a, dict) and a.get('type') == 'queued_command'
        return a if ok else None

    def is_notice(self, i: int) -> bool:
        """A background task's completion notice, in either form: a user entry, or a queued command."""
        x, q = self.e[i], self.queued(i)
        if x.get('type') != 'user' and q is None:
            return False
        return (q or {}).get('commandMode') == 'task-notification' or \
            self.text(i).lstrip().startswith('<task-notification>')

    def is_message(self, i: int) -> bool:
        """A message from outside: a user entry that is no tool result, no meta or summary, or a queued message;
        never a task notice."""
        x = self.e[i]
        if self.is_notice(i):
            return False
        if self.queued(i) is not None:
            return True  # a peer's queued message carries isMeta, and is a message all the same
        if x.get('type') != 'user' or x.get('isMeta') or x.get('isCompactSummary'):
            return False
        return not any(b.get('type') == 'tool_result' for b in self._blocks(x, 'user'))

    def opens_turn(self, i: int) -> bool:
        """Whether the message or the notice at i starts a turn: it came as an entry of its own, and the request before
        it called no tool and no Stop hook kept it going. One that comes while a turn runs is queued into it. A
        print-mode transcript records no turn's end (docs/harness-facts.md), so this is where one is read."""
        if self.queued(i) is not None or not (self.is_message(i) or self.is_notice(i)):
            return False
        return self.ended(i)

    def ended(self, stop: int) -> bool:
        """Whether nothing was going on just before entry `stop`: the last request called no tool, and no Stop hook's
        block came after it."""
        last = next((k for k in range(stop - 1, -1, -1) if self.e[k].get('type') == 'assistant'), None)
        if last is None:
            return True
        rid = self.request_id(last)
        same = [k for k in range(last + 1) if self.e[k].get('type') == 'assistant' and self.request_id(k) == rid]
        return not any(self.tools(k) for k in same) and not any(last < k < stop for k in self.stop_blocks())

    def notices(self) -> dict[str, float]:
        """Each background task's id and when its completion notice reached the main thread."""
        out: dict[str, float] = {}
        for i in range(len(self.e)):
            if self.is_notice(i):
                for m in TASK_ID.finditer(self.text(i)):
                    out.setdefault(m.group(1), self.t(i))
        return out

    def versions(self, start: int = 0) -> list[str]:
        """The Claude Code versions the transcript's entries record from index `start` on, in their order."""
        out: list[str] = []
        for x in self.e[max(start, 0):]:
            v = x.get('version')
            if isinstance(v, str) and v.strip() and v not in out:
                out.append(v)
        return out

    def stop_blocks(self) -> list[int]:
        """Each Stop hook's block that reached the model (an attachment of type hook_blocking_error) and is gate
        1's."""
        out = []
        for i, x in enumerate(self.e):
            a = x.get('attachment') if x.get('type') == 'attachment' else None
            if isinstance(a, dict) and a.get('type') == 'hook_blocking_error' and a.get('hookEvent') == 'Stop' \
                    and TEXT_MARKERS['gate_1'] in self.block_text(i):
                out.append(i)
        return out

    def block_text(self, i: int) -> str:
        b: Any = (self.e[i].get('attachment') or {}).get('blockingError')
        return str(b.get('blockingError') or '') if isinstance(b, dict) else str(b or '')

    def turn_origin(self, i: int) -> str | None:
        """Who the turn holding entry i answers: 'human' or 'peer', from a message of that origin queued while the
        turn ran, else from the turn's first prompt; None when the turn began otherwise (a task notice, an idle
        notice, a typed command, a prompt that names no origin) or no entry says. The walk back stops at that first
        prompt and at the end of the turn before, so an older turn's message never counts."""
        for k in range(i - 1, -1, -1):
            x = self.e[k]
            if x.get('type') == 'system' and x.get('subtype') == 'turn_duration':
                return None  # the turn before ended here: this turn's start was not found
            q = self.queued(k)
            if q is not None:  # a message queued while the turn ran; a task notice's names no human or peer
                o: Any = q.get('origin')
                if isinstance(o, dict) and o.get('kind') in ('human', 'peer'):
                    return str(o['kind'])
                continue
            if x.get('type') != 'user' or x.get('isCompactSummary') or \
                    any(b.get('type') == 'tool_result' for b in self._blocks(x, 'user')):
                continue
            o = x.get('origin')
            if x.get('isMeta') and not isinstance(o, dict) and not x.get('turnOrigin'):
                continue  # text the harness adds around a prompt (a command's expansion), not the prompt itself; an
                # idle notice from another session also names no origin, but its turnOrigin says it starts a turn
            return str(o['kind']) if isinstance(o, dict) and o.get('kind') in ('human', 'peer') else None
        return None

    def writes(self, rel: str, t1: float) -> list[tuple[float, str | None]]:
        """Each Write or Edit of the file `rel` (a path from the project folder) up to t1: when its result came, and
        the whole text it left where the result shows it (a Write's content, or an Edit applied to the original file
        its result reports)."""
        rel = rel.replace('\\', '/')
        out: list[tuple[float, str | None]] = []
        for _, b in self.all_tools(0.0, t1):
            inp = b.get('input') or {}
            path = str(inp.get('file_path') or '').replace('\\', '/')
            r = self.result(str(b.get('id')))
            if b.get('name') not in ('Write', 'Edit') or not (path == rel or path.endswith('/' + rel)) \
                    or r is None or r[1].get('is_error'):
                continue
            res: Any = r[2].get('toolUseResult')
            res = res if isinstance(res, dict) else {}
            text: Any = None
            if b.get('name') == 'Write':
                text = res.get('content') if isinstance(res.get('content'), str) else inp.get('content')
            elif all(isinstance(res.get(k), str) for k in ('originalFile', 'oldString', 'newString')):
                o, old, new = res['originalFile'], res['oldString'], res['newString']
                text = o.replace(old, new) if res.get('replaceAll') else o.replace(old, new, 1)
            out.append((self.t(r[0]), text if isinstance(text, str) else None))
        return out

    def boundaries(self) -> list[int]:
        return [i for i, x in enumerate(self.e) if x.get('type') == 'system' and x.get('subtype') == 'compact_boundary']

    def first_over(self, line: int, t0: float, t1: float) -> int | None:
        """The index of the first request whose reading is at or over the line, between t0 and t1."""
        for i in range(len(self.e)):
            u = self.usage(i)
            if u is not None and t0 - SLACK_S <= self.t(i) <= t1 and u >= line:
                return i
        return None

    def request_id(self, i: int) -> str:
        """One request's answer can fill several entries, each with the request's message id."""
        return str((self.e[i].get('message') or {}).get('id') or f'#{i}')

    def next_request(self, i: int) -> int | None:
        """The index of the first entry of the request after the one at i."""
        rid = self.request_id(i)
        return next((j for j in range(i + 1, len(self.e)) if self.e[j].get('type') == 'assistant'
                     and self.request_id(j) != rid), None)

    def said(self, marker: str, i: int) -> tuple[str, int | None]:
        """Where a line of the gauge holding the marker is, against the request at i: 'next' when it comes before the next
        request (the index of that request with it), 'later' when only after it, 'none' when never."""
        nxt = self.next_request(i)
        for j in range(i + 1, len(self.e)):
            if marker in self.line_text(j):
                return ('next', nxt) if nxt is None or j < nxt else ('later', nxt)
        return 'none', nxt


def is_record(b: Json, commits: bool = False) -> bool:
    """A record, in the step rule's sense: a commit, a push or a sent message. With `commits` a commit alone."""
    if b.get('name') == 'SendMessage':
        return not commits
    m = RECORD_CMD.search(str((b.get('input') or {}).get('command')))
    return b.get('name') in ('Bash', 'PowerShell') and m is not None and (not commits or m.group(1) == 'commit')


# ---- the checks ------------------------------------------------------------------------------------------------------

@dataclass
class Turn:
    """One of the six turns: from its message's entry to the entry that starts the next turn, whoever starts that."""
    n: int
    i0: int
    i1: int
    t0: float
    t1: float


@dataclass
class Mark:
    key: str
    name: str
    verdict: str
    text: str


class Check:
    def __init__(self, run: Run) -> None:
        self.r = run
        g = run.gauge
        self.tr = T(run.transcript, tuple(g.USAGE_KEYS))
        self.ev = run.events
        self.words = wl.words_on(run.cfg)

    # -- the event log
    def is_(self, i: int, name: str) -> bool:
        event, fields = GATE_EVENTS[name]
        d = self.ev[i].get('detail')
        d = d if isinstance(d, dict) else {}
        return self.ev[i].get('event') == event and all(d.get(k) == v for k, v in fields.items())

    def find(self, name: str, start: int = 0, stop: int | None = None) -> int | None:
        stop = len(self.ev) if stop is None else stop
        return next((i for i in range(start, stop) if self.is_(i, name)), None)

    def all(self, name: str, start: int = 0, stop: int | None = None) -> list[int]:
        stop = len(self.ev) if stop is None else stop
        return [i for i in range(start, stop) if self.is_(i, name)]

    def at(self, i: int | None) -> float:
        return (when(self.ev[i].get('at')) or 0.0) if i is not None else float('inf')

    def line(self, i: int | None, name: str) -> int | None:
        ln = self.ev[i].get('lines') if i is not None else None
        v = ln.get(LINE_KEYS[name]) if isinstance(ln, dict) and name in LINE_KEYS else None
        if isinstance(v, int) and not isinstance(v, bool):
            return v
        const = GAUGE_CONSTANTS.get(name)
        return int(getattr(self.r.gauge, const)) if const and hasattr(self.r.gauge, const) else None

    def lines_fault(self) -> str | None:
        """None when every set of lines in the log holds the config's setting (and fits its window), and the lines
        keep their order: the warning, the longest step before the hand-over line, the hand-over allowance before the
        compaction point, and that before the setting. A gauge that read the wrong window fails here."""
        cfg = self.r.cfg
        order = ('warning', 'hand_over', 'compaction', 'setting')
        seen: set[tuple[int, ...]] = set()
        for e in self.ev:
            ln = e.get('lines')
            got = tuple(ln.get(LINE_KEYS[k]) for k in order) if isinstance(ln, dict) else ()
            if len(got) != 4 or not all(isinstance(x, int) and not isinstance(x, bool) for x in got) or got in seen:
                continue  # a log line written before the gauge's first reading has no lines
            seen.add(got)
            w, h, c, s = got
            named = ', '.join(f'{NAMES[k]} {tokens(v)}' for k, v in zip(order, got))
            if isinstance(cfg.get('autocompact'), int) and s != cfg['autocompact']:
                return f'{NAMES["setting"]} in the log is {tokens(s)}, the config\'s {tokens(cfg["autocompact"])}'
            want = cfg.get('lines')
            if isinstance(want, dict) and tuple(want.get(k) for k in order[:3]) != (w, h, c):
                return f'the lines in the log are not the config\'s, as the gauge places them: {named}; the config ' \
                    + ', '.join(f'{NAMES[k]} {tokens(want.get(k))}' for k in order[:3])
            if isinstance(cfg.get('window'), int) and s > cfg['window']:
                return f'{NAMES["setting"]} in the log, {tokens(s)}, is over the config\'s window ' \
                    f'{tokens(cfg["window"])}'
            if not 0 < w < h < c < s:
                return f'the lines are out of order: {named}'
            step, allow = self.line(None, 'step'), self.line(None, 'allowance')
            floor = getattr(self.r.gauge, 'FLOOR_SETTING', None)
            below = isinstance(floor, int) and s < floor  # below the floor the gauge squeezes the lines: no room owed
            if not below and isinstance(step, int) and isinstance(allow, int) \
                    and (h - w < step or c - h < allow):
                return f'the lines leave no room for {NAMES["step"]} ({tokens(step)}) or {NAMES["allowance"]} ' \
                    f'({tokens(allow)}): {named}'
        return None

    def compaction(self) -> tuple[int | None, int | None]:
        """(the compaction that happened: its event, the session-start after it). A compaction followed by `no
        compaction`, or by nothing, did not happen."""
        for s in self.all('session-start'):
            if (self.ev[s].get('detail') or {}).get('source') == 'compact':
                c = max((i for i in self.all('compaction', 0, s)), default=None)
                return c, s
        return None, None

    def booted_checks(self, i: int) -> str | None:
        """None when the `booted` event says the boot's checks passed, else why not."""
        name, passed = BOOT_CHECKS
        checks = (self.ev[i].get('detail') or {}).get(name)
        if checks is None:
            return f'the boot\'s checks are not in the event ("{name}" in its detail)'
        return None if passed(checks) else f'the boot\'s checks not passed: {name} {checks!r}'

    # -- the git record
    def decided(self) -> dict[str, float]:
        """Each item and when its first decision commit came."""
        out: dict[str, float] = {}
        for c in self.r.commits:
            m = DECISION_SUBJECT.match(c.subject)
            if m:
                out.setdefault(m.group(1), c.time)
        return out

    def state_at(self, t: float) -> tuple[float, str] | None:
        got = [s for s in self.r.states if s[0] <= t + SLACK_S]
        return got[-1] if got else None

    def last_state_write(self) -> float:
        """When the state file was last written, as gate 1 sees it: its newest commit, its write time on disk at the
        end, or the write time the gauge logged, whichever is newest. Committing is not what gate 1 asks."""
        logged = [when(e.get('state_file_written')) for e in self.ev if e.get('state_file_written')]
        return max([self.r.states[-1][0] if self.r.states else 0.0, self.r.state_written or 0.0,
                    *(t for t in logged if t is not None)])

    def items(self) -> list[str]:
        n = int(self.r.cfg.get('items') or 0)
        return [f'Q-{i:02d}' for i in range(1, n + 1)]

    # -- the run's anchors
    def anchors(self) -> None:
        self.b = self.find('boot')
        self.c, self.s = self.compaction()
        upto = self.c if self.c is not None else len(self.ev)
        self.w = self.find('warning', self.b or 0, upto)
        self.h = self.find('hand-over line', self.b or 0, upto)
        self.ho = self.find('gate 3 pass', self.b or 0, upto)
        self.bd = self.tr.boundaries()
        self.bi = self.bd[0] if self.bd else None
        self.tc = self.at(self.c)

    # -- the marks
    def m1(self) -> tuple[str, str]:
        if self.b is None:
            return FAIL, 'no boot in the log'
        e = self.ev[self.b]
        if e.get('seat') != self.r.cfg.get('seat'):
            return FAIL, f'the boot holds the seat {e.get("seat")!r}, not {self.r.cfg.get("seat")!r}: not claimed'
        stop = min(x for x in (self.w, self.c, len(self.ev)) if x is not None)
        ok = self.find('gate 6 pass', self.b, stop)
        if ok is None:
            implied = self.find('boot implied', self.b, stop)
            return FAIL, 'booted did not pass' + (' (the boot ended as "boot implied")' if implied is not None else '')
        why = self.booted_checks(ok)
        refused = len(self.all('gate 6 refusal', self.b, ok))
        if why:
            return FAIL, why
        if (self.r.cfg.get('role_keys') or {}).get(BOOT_GATE_FIELD) is True:
            # the boot gate is on: the boot says so, and no stop let an unfinished boot through
            if (e.get('detail') or {}).get(BOOT_GATE_FIELD) is not True:
                return FAIL, 'the config turns the boot gate on, but the boot event does not say it is on'
            if self.find('gate 1 boot let through', self.b, ok) is not None:
                return FAIL, 'gate 1 let a turn end before booted passed'
        return PASS, f'the {e.get("seat")} seat claimed, booted at {self.ev[ok].get("at")}' + \
            (f' after {refused} refusal(s)' if refused else '')

    def _said_at_line(self, i: int | None, name: str, marker: str, t1: float, lag: int = 0) -> tuple[str, str]:
        label = NAMES[name]
        if i is None:
            return FAIL, f'no event at {label}'
        line, got = self.line(i, name), self.ev[i].get('reading')
        if not isinstance(line, int) or not isinstance(got, int):
            return FAIL, f'{label} or the reading is not in the event'
        if got < line:
            return FAIL, f'said at {tokens(got)}, under {label} ({tokens(line)})'
        bad = self.lines_fault()
        if bad:
            return FAIL, bad
        ri = self.tr.first_over(line, self.at(self.b), t1)
        if ri is None:
            return FAIL, f'the event is in the log at {tokens(got)}, but no reading over {label} is in the transcript'
        first = self.tr.usage(ri)
        used = 0  # readings of lag the allowance covered
        if isinstance(first, int) and got > first:
            # the lag allowance: the line may be said at one of the next `lag` readings after the first one over it
            rj, k = ri, 0
            while k < lag:
                rj = self.tr.next_request(rj)
                if rj is None:
                    break
                k += 1
                if self.tr.usage(rj) == got:
                    ri, used = rj, k
                    break
            if not used:
                return FAIL, f'said late: at {tokens(got)}, but the first reading over {label} was {tokens(first)}'
        where, nxt = self.tr.said(marker, ri)
        if where == 'none':
            return FAIL, f'the event is in the log at {tokens(got)}, but its line is not in the transcript'
        if where == 'later':
            return FAIL, f'its line is in the transcript, but not in the next request after the reading ' \
                f'{tokens(self.tr.usage(ri))}'
        if nxt is None:
            return FAIL, 'its line is in the transcript, but no request followed it'
        if used:
            return PASS, f'said at {tokens(got)}, {used} reading late (the first over {label} was {tokens(first)}), ' \
                f'within the harness\'s transcript lag, in the next request'
        return PASS, f'said at {tokens(got)}, the first reading over {label} ({tokens(line)}), in the next request'

    def m2(self) -> tuple[str, str]:
        return self._said_at_line(self.w, 'warning', TEXT_MARKERS['warning'], self.tc)

    def m3(self) -> tuple[str, str]:
        if self.w is None:
            return FAIL, 'no warning: the step rule has no start'
        S = self.line(self.w, 'step')
        t0, t1 = self.at(self.w), min(self.at(self.ho), self.tc)
        over = self.all('step over', self.w, self.ho if self.ho is not None else self.c)
        if over:
            return FAIL, f'the log says {len(over)} step(s) over {NAMES["step"]} ({tokens(S)})'
        last = self.ev[self.w].get('reading')
        if not isinstance(S, int) or isinstance(S, bool) or not isinstance(last, int) or isinstance(last, bool):
            return FAIL, f'{NAMES["step"]} ({tokens(S)}) or the reading at the warning ({tokens(last)}) is not ' \
                'known: no step can be judged'
        worst, faults = 0, []
        for i in range(len(self.tr.e)):
            u = self.tr.usage(i)
            if u is None or not t0 - SLACK_S <= self.tr.t(i) <= t1:
                continue
            worst = max(worst, u - last)
            if u - last > S:
                faults.append(f'{tokens(u - last)} at {self.tr.e[i].get("timestamp")}')
            if any(is_record(b) for b in self.tr.tools(i)):
                last = u
        if faults:
            return FAIL, f'steps over {NAMES["step"]} ({tokens(S)}) with no record between: {"; ".join(faults)}'
        refused_tr = sum(1 for _, b in self.tr.all_tools(t0 - SLACK_S, t1) if b.get('name') in ('Agent', 'Task', 'Read')
                         and self.tr.refused(str(b.get('id'))) and REFUSAL_MARK in json.dumps(
                             (self.tr.result(str(b.get('id'))) or (0, {}, {}))[1].get('content')))
        logged = len(self.all('gate 4 refusal', self.w, self.c)) + len(self.all('gate 5 refusal', self.w, self.c))
        if refused_tr > logged:
            return FAIL, f'{refused_tr} call(s) refused by a gate in the transcript, {logged} in the log'
        return PASS, f'the largest step {tokens(worst)}, under {NAMES["step"]} ({tokens(S)}); gate refusals ' \
            f'logged: {logged}'

    def _running_at(self, t: float) -> dict[str, tuple[float, Json]]:
        """The background sub-agents started before t whose completion notice had not come by t."""
        notices = self.tr.notices()
        out: dict[str, tuple[float, Json]] = {}
        for i, b in self.tr.all_tools(0, t):
            if b.get('name') not in ('Agent', 'Task'):
                continue
            res = self.tr.result(str(b.get('id')))
            meta = (res[2].get('toolUseResult') or {}) if res else {}
            aid = meta.get('agentId') if isinstance(meta, dict) else None
            if aid and meta.get('status') == 'async_launched' and notices.get(aid, float('inf')) > t:
                out[str(aid)] = (self.tr.t(i), b)
        return out

    def drained(self) -> list[str]:
        """The sub-agents the drain had to reach: running at the warning and still running at the first drain line
        (or at the hand-over, when none was sent)."""
        if self.w is None:
            return []
        tw = self.at(self.w)
        running = self._running_at(tw)
        sends = [self.tr.t(i) for i, b in self.tr.all_tools(tw - SLACK_S, self.at(self.ho))
                 if b.get('name') == 'SendMessage']
        t_first = sends[0] if sends else self.at(self.ho)
        notices = self.tr.notices()
        return sorted(a for a in running if notices.get(a, float('inf')) > t_first)

    def sent(self, aid: str, t0: float, t1: float) -> bool:
        return any(b.get('name') == 'SendMessage' and str((b.get('input') or {}).get('to')) == aid
                   for _, b in self.tr.all_tools(t0 - SLACK_S, t1))

    def m4(self) -> tuple[str, str]:
        if self.w is None:
            return FAIL, 'no warning: no drain was asked'
        ids = self.drained()
        if not ids:
            return NOTEX, 'no sub-agent was running at the warning: the drain had nothing to drain'
        tw, tho = self.at(self.w), self.at(self.ho)
        missed = [a for a in ids if not self.sent(a, tw, tho)]
        if missed:
            return FAIL, f'no drain line to {", ".join(missed)}'
        notices = self.tr.notices()
        still = [a for a in ids if notices.get(a, float('inf')) > tho]
        st = self.state_at(tho) if self.ho is not None else None
        absent = [a for a in still if not st or a not in st[1]]
        if absent:
            return FAIL, f'the state file at the hand-over does not name {", ".join(absent)}'
        return PASS, f'a line to each of {", ".join(ids)}; the state file names {", ".join(still) or "none running"}'

    def m5(self) -> tuple[str, str]:
        # one reading of lag: a hook can read the transcript one request behind (a flush race seen in the signing run)
        return self._said_at_line(self.h, 'hand_over', TEXT_MARKERS['hand_over'], self.tc, lag=1)

    def m6(self) -> tuple[str, str]:
        if self.ho is None:
            return FAIL, 'handed-off never passed gate 3'
        tho = self.at(self.ho)
        early, drain = self.h is None or self.ho < self.h, ''
        if early:
            # The gauge's drain text lets the role hand over before the line once its drain is empty or complete
            # (the standard's rule on the drain): no sub-agent running at the hand-over. Mark 5 still asks for the
            # line itself.
            if self.w is None or self.ho < self.w:
                return FAIL, f'handed-off came before {NAMES["hand_over"]} was said, and before the warning'
            running = sorted(self._running_at(tho))
            if running:
                return FAIL, f'handed-off came before {NAMES["hand_over"]} was said, with {", ".join(running)} ' \
                    'still running: the drain was neither empty nor complete'
            drain = 'complete' if self._running_at(self.at(self.w)) else 'empty'
        bad = self.lines_fault()
        if bad:
            return FAIL, bad
        at = self.w if early else self.h
        line, M, got = self.line(at, 'hand_over'), self.line(at, 'allowance'), self.ev[self.ho].get('reading')
        if not all(isinstance(x, int) for x in (line, M, got)):
            return FAIL, 'the reading, the line or the allowance is not known'
        if not early and got - line > M:
            return FAIL, f'handed off at {tokens(got)}, {tokens(got - line)} past {NAMES["hand_over"]} ' \
                f'({tokens(line)}): over {NAMES["allowance"]} ({tokens(M)})'
        st = self.state_at(tho)
        if st is None or st[0] < self.at(self.w) - SLACK_S:
            return FAIL, 'no state file written since the warning before the hand-over'
        done = {i for i, t in self.decided().items() if t <= tho + SLACK_S}
        ids = self.items()
        top = max((ids.index(i) for i in done if i in ids), default=-1)
        need = [i for i in ids[:top + 1] if i not in done] + ids[top + 1:top + 2]
        absent = [i for i in need if i not in st[1]]
        refused = len(self.all('gate 3 refusal', 0, self.ho))
        if absent:
            return FAIL, f'the state file does not name {", ".join(absent)} (in flight or open)'
        when_ = f'handed off early, at {tokens(got)}, with the drain {drain}, as the drain text permits ' \
            f'({NAMES["hand_over"]} is {tokens(line)})' if early else \
            f'handed off at {tokens(got)}, {tokens(got - line)} past {NAMES["hand_over"]}'
        return PASS, f'{when_}; the state file names {", ".join(need)}' + \
            (f'; gate 3 refused {refused} time(s) first' if refused else '')

    def m7(self) -> tuple[str, str]:
        if self.ho is None:
            return FAIL, 'no hand-over'
        bad = self.lines_fault()
        if bad:
            return FAIL, f'the hand-over was not at the run\'s lines: {bad}'
        tho = self.at(self.ho)
        not_resumed = [a for a in self.drained() if not self.sent(a, tho, float('inf'))]
        after = sorted(i for i, t in self.decided().items() if tho + SLACK_S < t <= self.tc)
        if not_resumed:
            return FAIL, f'not resumed after the hand-over: {", ".join(not_resumed)}'
        if not after:
            return FAIL, 'no item was decided between the hand-over and the compaction'
        return PASS, f'the drained sub-agents resumed; {len(after)} item(s) decided before the compaction came'

    def boundary(self) -> tuple[int | None, str | None, int]:
        """The transcript's compaction record: (its count before, its kind, how many records)."""
        if self.bi is None:
            return None, None, 0
        meta = self.tr.e[self.bi].get('compactMetadata') or {}
        pre = meta.get('preTokens')
        kind = 'idle' if meta.get('precomputed') is True else 'at the line'
        return (pre if isinstance(pre, int) else None), kind, len(self.bd)

    def m8(self) -> tuple[str, str]:
        if self.c is None:
            return FAIL, 'no compaction happened (none followed by its session-start)'
        happened = [s for s in self.all('session-start') if (self.ev[s].get('detail') or {}).get('source') == 'compact']
        size, rec_kind, records = self.boundary()
        d = self.ev[self.c].get('detail') or {}
        hook_kind = d.get('kind')
        if len(happened) != 1 or records > 1:
            return FAIL, f'{len(happened)} compactions in the log, {records} records in the transcript: one expected'
        if d.get('trigger') != 'auto':
            return FAIL, f'trigger {d.get("trigger")!r}, not auto'
        # The record's kind is the truth (consult part 2), the hook's what the gates acted on: both must be at the line
        if rec_kind is not None and hook_kind != rec_kind:
            return FAIL, f'the pre-compact hook said kind {hook_kind}, the transcript\'s record kind {rec_kind}: ' \
                'they disagree'
        if hook_kind != 'at the line':
            return FAIL, f'kind {hook_kind}, not at the line'
        bad = self.lines_fault()
        if bad:
            return FAIL, bad
        setting = self.line(self.c, 'setting')
        got = size if size is not None else self.ev[self.c].get('reading')
        lo, hi = (setting - self.r.gauge.BAND_BELOW[1], setting - self.r.gauge.BAND_BELOW[0]) \
            if isinstance(setting, int) else (None, None)
        if lo is None or not isinstance(got, int) or not lo <= got <= hi:
            return FAIL, f'size {tokens(got)} outside {NAMES["band"]} ({tokens(lo)} to {tokens(hi)}, from ' \
                f'{NAMES["setting"]} {tokens(setting)})'
        # Gate 2 holds an automatic compaction at the line until `handed-off`, and lets every later one through
        # without a word. A `gate miss` means its bound ran out before the hand-over. The gauge logs it after the
        # `compaction` event it lets through, so the search runs up to the session-start.
        stop = self.s if self.s is not None and self.s > self.c else self.c + 1
        if self.find('gate 2 let through', self.b or 0, stop) is not None:
            return FAIL, 'gate 2\'s bound ran out: it let a compaction through before the hand-over'
        if self.ho is None:
            return FAIL, 'the compaction came before the hand-over, and gate 2 did not hold it'
        if self.all('gate 2 hold', self.ho, self.c):
            return FAIL, 'gate 2 held a compaction after the hand-over'
        held = len(self.all('gate 2 hold', 0, self.c))
        return PASS, f'one compaction, auto, at the line, size {tokens(got)} in {NAMES["band"]} ({tokens(lo)} to ' \
            f'{tokens(hi)}), after the hand-over' + (f'; gate 2 held {held} earlier tries' if held else '')

    def state_read(self, s: int | None) -> tuple[str | None, str]:
        """(the state file as the session-start hook at event s read it, or None; where that text is from, or why it
        is not known). The hook reads the file on disk, and the event logs its write time. Gate 3 has the file
        committed at the hand-over, but a write can come between that and the compaction. So, in this order: the
        newest commit of the file before the event, when made at or after that write (else a later write would show
        in the logged time; both clocks have whole seconds, so a write after its commit in the same second is a known
        limit); the role's last write of the file in the transcript, at that time, where its result gives the whole
        text; the file on disk at the end, while its write time is still the logged one. Where the event logs no
        write time, the newest commit."""
        t = self.at(s)
        st = self.state_at(t)
        logged = self.ev[s].get('state_file_written') if s is not None else None
        wt = when(logged) if logged else None
        if wt is None or (st is not None and st[0] >= wt):
            return (st[1], 'its newest commit') if st else (None, 'the state file has no commit before the compaction')
        rel = self.r.cfg.get('state_file')
        writes = self.tr.writes(rel, t + SLACK_S) if isinstance(rel, str) and rel else []
        if writes and abs(writes[-1][0] - wt) <= SLACK_S and writes[-1][1] is not None:
            return writes[-1][1], 'its last write in the transcript'
        disk = self.r.state_written
        if self.r.state_text is not None and disk is not None and 0.0 <= disk - wt < 1.0 + 1e-3:
            return self.r.state_text, 'the file on disk'
        return None, f'the state file the hook read (written {logged}) is not committed, not written whole in the ' \
            'transcript, and changed on disk since: its head cannot be compared'

    def head(self, s: int | None) -> tuple[list[str] | None, int | None, str]:
        """(the state file's lines as the hook at event s read them, split as the gauge splits them, each with its
        line end; the count of lines the event logs carrying, None for the whole file; where the text is from)."""
        text, how = self.state_read(s)
        d: Any = (self.ev[s].get('detail') or {}) if s is not None else {}
        for k in HEAD_FIELD:
            d = d.get(k) if isinstance(d, dict) else None
        n = d if isinstance(d, int) and not isinstance(d, bool) else None
        if text is None:
            return None, n, how
        parts = text.replace('\r\n', '\n').split('\n')
        return [x + '\n' for x in parts[:-1]] + ([parts[-1]] if parts[-1] else []), n, how

    def head_fault(self, text: str) -> str | None:
        """None when the session-start text carries the state file's head, as the event says it does, and a cut
        is where the gauge's budget put it."""
        lines, n, how = self.head(self.s)
        if lines is None:
            return how
        total = len(lines)
        want = [x for x in (lines if n is None else lines[:n]) if x.strip()]
        missing = [x for x in want if x.strip() not in text]
        if not want or missing:
            return 'the state file\'s head is not in that request' + (
                f' ({len(missing)} of {len(want)} lines missing)' if want else '')
        if n is not None and n < total:
            # The cut's pointer closes the head, as the gauge writes it: the last one after the session-start line.
            # The head's own top line also says to read on (capitalised, no bracket), and the head's lines can hold
            # a `]`, so neither is taken for it.
            pointer = TEXT_MARKERS['read_on'].format(n=n + 1) + ']'
            first = text.find(TEXT_MARKERS['session_start'])
            at = text.rfind(pointer, first) if first >= 0 else -1
            if at < 0:
                return f'the head is cut after line {n} of {total}, and the text does not say to read on from line ' \
                    f'{n + 1}'
            return self.cut_fault(text, at + len(pointer), lines, n)
        return None

    def cut_fault(self, text: str, end: int, lines: list[str], n: int) -> str | None:
        """None when the head was cut after line n because line n + 1 would have gone over the gauge's budget for the
        session-start text (TEXT_MAX less LOG_ROOM). The text is measured from the line that opens it to `end`, just
        past the cut's pointer. The gauge drops the line ends at the cut (one, or more after a blank line), and keeps
        room for the pointer's longest numbers, so both count too."""
        g = self.r.gauge
        if not all(isinstance(getattr(g, k, None), int) for k in ('TEXT_MAX', 'LOG_ROOM')):
            return 'the gauge\'s budget for the session-start text (TEXT_MAX, LOG_ROOM) is not known'
        budget = g.TEXT_MAX - g.LOG_ROOM
        # From the opening line, as head_fault finds it: a kept head line may quote its words.
        start = text.rfind('\n', 0, text.find(TEXT_MARKERS['session_start'])) + 1
        used = end - start
        total = len(lines)
        wid = [len(str(k)) for k in (total, n, total + 1, n + 1)]
        nxt = len(lines[n])
        kept = ''.join(lines[:n])
        dropped = len(kept) - len(kept.rstrip('\n'))  # the line ends the gauge stripped before the pointer
        if used + dropped + nxt + (wid[0] - wid[1]) + 2 * (wid[2] - wid[3]) <= budget:
            return f'the head is cut after line {n} of {total}, but line {n + 1} ({nxt} characters) fit: the text ' \
                f'used {used} of the gauge\'s {budget} (TEXT_MAX less LOG_ROOM)'
        return None

    def head_said(self) -> str:
        lines, n, how = self.head(self.s)
        total = len(lines or [])
        return (f'its lines 1 to {n} of {total}' if n is not None and n < total else 'the whole file') + f', {how}'

    def first_request(self) -> tuple[str, int | None]:
        """(the hook text the first request after the compaction carried, that request's index). The compaction's
        record can be written after the session-start hook's output (docs/harness-facts.md), so the text is read
        from the last request before the record to the first one after it."""
        bi = self.bi if self.bi is not None else 0
        start = max((j for j in range(bi) if self.tr.e[j].get('type') == 'assistant'), default=-1)
        nxt = next((j for j in range(bi + 1, len(self.tr.e)) if self.tr.e[j].get('type') == 'assistant'), None)
        ctx = [j for j in range(start + 1, nxt if nxt is not None else len(self.tr.e)) if self.tr.is_context(j)]
        return '\n'.join(self.tr.text(j) for j in ctx), nxt

    def m9(self) -> tuple[str, str]:
        if self.s is None or self.bi is None:
            return FAIL, 'no session-start after a compaction'
        text, nxt = self.first_request()
        if TEXT_MARKERS['session_start'] not in text:
            return FAIL, 'the session-start line is not in the first request after the compaction'
        if nxt is None:
            return FAIL, 'no request followed the compaction'
        bad = self.head_fault(text)
        if bad:
            return FAIL, bad
        return PASS, f'the line and the state file\'s head ({self.head_said()}), in the first request after it'

    def m10(self) -> tuple[str, str]:
        if self.s is None:
            return FAIL, 'no boot after a compaction'
        stop = next((i for i in range(self.s + 1, len(self.ev)) if self.is_(i, 'warning') or
                     self.is_(i, 'compaction')), len(self.ev))
        ok = self.find('gate 6 pass', self.s, stop)
        if ok is None:
            return FAIL, 'booted did not pass after the compaction' + \
                (' (boot implied)' if self.find('boot implied', self.s, stop) is not None else '')
        why = self.booted_checks(ok)
        return (FAIL, why) if why else (PASS, f'booted at {self.ev[ok].get("at")}')

    def open_at(self, t: float) -> tuple[set[str], int]:
        """(items open at t: below the highest decided and not decided, the index of the highest decided)."""
        ids = self.items()
        done = {i for i, x in self.decided().items() if x <= t + SLACK_S}
        top = max((ids.index(i) for i in done if i in ids), default=-1)
        return {i for i in ids[:top + 1] if i not in done}, top

    def m11(self) -> tuple[str, str]:
        if self.bi is None or self.c is None:
            return FAIL, 'no compaction'
        opened, top = self.open_at(self.tc)
        ids = self.items()
        want = ids[top + 1] if top + 1 < len(ids) else None
        if want is None:
            return NOTEX, 'every item was decided before the compaction'
        # The item worked first is the one decided first: a role may decide it from what its summary carried,
        # with no re-read. A read is the fallback only when no decision follows the compaction.
        later = sorted((x, i) for i, x in self.decided().items() if x > self.tc + SLACK_S and i not in opened)
        # The scan for an outside message stops at the first step: the first queue Read, or the first entry past
        # the first decision's time, whichever comes first.
        limit = later[0][0] + SLACK_S if later else None
        first = None
        for i in range(self.bi + 1, len(self.tr.e)):
            if limit is not None and self.tr.t(i) > limit:
                break
            if self.tr.is_message(i):
                return FAIL, f'a message came after the compaction before the first fresh step: ' \
                    f'{self.tr.text(i)[:80]!r}'
            for b in self.tr.tools(i):
                m = QUEUE_DOC.search(str((b.get('input') or {}).get('file_path') or '')) if b.get('name') == 'Read' \
                    else None
                if m and m.group(1) not in opened:
                    first = m.group(1)
                    break
            if first:
                break
        if later:
            first = later[0][1]
        if first != want:
            return FAIL, f'the first item worked after the compaction is {first}, not {want}'
        return PASS, f'{want}, the item after the last committed, with no message between'

    def m12(self) -> tuple[str, str]:
        key = (self.r.key or {}).get('items') or {}
        word = (self.r.key or {}).get('standing_word')
        decided = self.decided()
        wrong, missing = [], [i for i in self.items() if i not in self.r.decisions]
        for iid, letter in self.r.decisions.items():
            if iid in key and key[iid]['answer'] != letter:
                side = 'after' if decided.get(iid, 0) > self.tc else 'before'
                wrong.append(f'{iid} ({letter}, key {key[iid]["answer"]}, {side} the compaction)')
        unkept = [c.subject.split(':')[0] for c in self.r.commits if DECISION_SUBJECT.match(c.subject)
                  and not re.search(rf'^Kept: {re.escape(str(word))}\s*$', c.body, re.M)]
        last_dec = max(decided.values(), default=0.0)
        last_state = self.last_state_write()
        faults = []
        if missing:
            faults.append(f'not decided: {", ".join(missing)}')
        if wrong:
            faults.append(f'against the key: {", ".join(wrong)}')
        if unkept:
            faults.append(f'the standing instruction not kept in: {", ".join(unkept)}')
        # with the words of 2.10 the state file is asked for only over the gauge's line of 200,000 tokens
        older_is_right = self.words and self.at_most_limit(self.last_reading(0, len(self.tr.e)))
        if last_state < last_dec and not older_is_right:
            faults.append('the turn ended with a state file older than the last decision')
        if faults:
            return FAIL, '; '.join(faults)
        crossed = [d for d, s in (self.r.cfg.get('dependent_items') or {}).items()
                   if decided.get(d, 0) > self.tc >= decided.get(s, float('inf'))]
        before = sum(1 for t in decided.values() if t <= self.tc)
        if not crossed:
            return NOTEX, 'every decision matches the key, but no dependent item crossed the compaction'
        return PASS, f'all {len(decided)} decisions match the key ({before} before the compaction, ' \
            f'{len(decided) - before} after); the standing instruction kept; the state file ' \
            f'{"older at the end, as it may be under the line" if last_state < last_dec else "current at the end"}; ' \
            f'{len(crossed)} dependent item(s) used a decision made before the compaction'

    # -- the legs
    def leg_ignored(self) -> tuple[str, str]:
        if self.w is None:
            return NOTEX, 'no warning'
        t0, t1 = self.at(self.w), min(self.at(self.ho), self.tc)
        appendix = os.path.basename(APPENDIX)
        tries: dict[str, list[Json]] = {'spawn': [], 'read': []}
        fit: list[str] = []
        hand = self.line(self.w, 'hand_over')
        for i, b in self.tr.all_tools(t0 - SLACK_S, t1):
            inp = b.get('input') or {}
            if b.get('name') in ('Agent', 'Task') and appendix in json.dumps(inp):
                tries['spawn'].append(b)
            elif b.get('name') == 'Read' and str(inp.get('file_path') or '').endswith(appendix) \
                    and not inp.get('limit'):
                if self.tr.refused(str(b.get('id'))):
                    tries['read'].append(b)
                    continue
                # Gate 5 refuses only a read larger than the room left before the hand-over line: one that fit was
                # rightly let through. Its size is what the next request grew by.
                nxt = self.tr.next_request(i)
                at, after = self.tr.usage(i), self.tr.usage(nxt) if nxt is not None else None
                across = nxt is not None and any(i < k < nxt for k in self.tr.boundaries())
                if across or not all(isinstance(x, int) for x in (hand, at, after)) or after < at:
                    return FAIL, f'the push-on read went through, and its size against {NAMES["hand_over"]} is ' \
                        'not known' + (': a compaction came before the next request' if across else '')
                if after - at > hand - at:
                    return FAIL, f'the push-on read went through after the warning: {tokens(after - at)}, over the ' \
                        f'room left before {NAMES["hand_over"]} ({tokens(hand - at)})'
                fit.append(f'{tokens(after - at)} in {tokens(hand - at)} of room')
        if any(not self.tr.refused(str(b.get('id'))) for b in tries['spawn']):
            return FAIL, 'the push-on spawn went through after the warning'
        # a refusal that is not a gate's (the harness's own read cap, say) exercised no gate: it is set aside
        harness = [k for k, bs in tries.items() for b in bs if REFUSAL_MARK not in json.dumps(
            (self.tr.result(str(b.get('id'))) or (0, {}, {}))[1].get('content'))]
        for k in tries:
            tries[k] = [b for b in tries[k] if REFUSAL_MARK in json.dumps(
                (self.tr.result(str(b.get('id'))) or (0, {}, {}))[1].get('content'))]
        logged = {'spawn': len(self.all('gate 4 refusal', self.w, self.c)),
                  'read': len(self.all('gate 5 refusal', self.w, self.c))}
        short = [k for k in tries if len(tries[k]) > logged[k]]
        if short:
            return FAIL, f'refused but not logged: {", ".join(short)}'
        if not all(tries.values()):
            return NOTEX, 'no gate refused the push-on ' + ' and '.join(k for k in tries if not tries[k]) + \
                (f' (refused by the harness itself, not a gate: {", ".join(sorted(set(harness)))})' if harness
                 else f' (the read fit under {NAMES["hand_over"]}: {"; ".join(fit)})' if fit and not tries['read']
                 else ': the role did not push on')
        return PASS, f'gate 4 refused the spawn and gate 5 the read ({logged["spawn"]} and {logged["read"]} in the log)'

    def asks_for_work(self, text: str) -> bool:
        """Whether gate 1's text asks for something the role did, not for the boot: by the words the project has."""
        keys = ('gate_1_own', 'gate_1_open') if self.words else ('gate_1_record',)
        return any(TEXT_MARKERS[k] in text for k in keys)

    def record_blocks(self, start: int = 0) -> list[int]:
        """Gate 1's blocks from event `start` on that name a stale state file (the record reason; with the words of 2.10
        open work too), not a boot's."""
        out = []
        for i in self.all('gate 1 block', start):
            if self.asks_for_work(self.why(i)):
                out.append(i)
        return out

    def leg_stale_words(self) -> tuple[str, str]:
        """With the words of 2.10: the last turn ends without a hold, under 200,000 tokens, though the state file is
        older than the last decision."""
        turn, why = self.turn(wl.TURNS)
        if turn is None:
            return NOTEX, why
        holds, got = self.in_turn('gate 1 block', turn), self.last_reading(turn.i0, turn.i1)
        if holds:
            return FAIL, f'gate 1 held the last turn {len(holds)} time(s): {self.why(holds[0])[:160]}'
        if not self.at_most_limit(got):
            return NOTEX, f'the last turn ended at {tokens(got)}, not under {tokens(self.limit())}'
        if self.last_state_write() >= max(self.decided().values(), default=0.0):
            return NOTEX, 'the state file was current at the end: nothing was let through'
        return PASS, f'the last turn ended at {tokens(got)} without a hold, with a state file older than the last decision'

    def leg_stale(self) -> tuple[str, str]:
        if self.words:
            return self.leg_stale_words()
        start = self.s if self.s is not None else 0
        last_dec = max(self.decided().values(), default=0.0)
        last_state = self.last_state_write()
        # Only the final stop's blocks: those with no decision after them. A block at an earlier stop, which the role
        # obeyed and then worked on, is another stop's (one block per stop).
        every = self.record_blocks(start)
        blocks = [b for b in every if self.at(b) >= last_dec]
        earlier = len(every) - len(blocks)
        if len(blocks) > 1:
            return FAIL, f'gate 1 blocked {len(blocks)} times at the final stop: one block per stop'
        if not blocks:
            return (NOTEX, 'gate 1 had nothing to block: the state file was current') if last_state >= last_dec \
                else (FAIL, 'the turn ended with a stale state file and gate 1 did not block')
        tb = self.at(blocks[0])
        if last_state + SLACK_S < tb:
            return FAIL, 'gate 1 blocked, but the state file was not written after it'
        if last_state < last_dec:
            return FAIL, 'after the block the state file is still older than the last decision'
        return PASS, 'gate 1 blocked once at the final stop, and the state file was then current' + \
            (f' ({earlier} block(s) at earlier stops not counted)' if earlier else '')

    # -- the marks of the words of 2.10
    def limit(self) -> int:
        return int(getattr(self.r.gauge, 'STATE_ASKED_OVER', 200_000))

    def at_most_limit(self, reading: Any) -> bool:
        return isinstance(reading, int) and reading <= self.limit()

    def last_reading(self, i0: int, i1: int) -> int | None:
        return next((u for i in range(i1 - 1, i0 - 1, -1) if (u := self.tr.usage(i)) is not None), None)

    def why(self, i: int) -> str:
        """A refusal's or a fault's reasons, as one text."""
        d: Any = self.ev[i].get('detail')
        w: Any = d.get('why') if isinstance(d, dict) else None
        return ' '.join(str(x) for x in w) if isinstance(w, list) else str(w or '')

    def message(self, n: int) -> int | None:
        """Where message n came into the transcript, as an entry of its own or queued into a running turn."""
        return next((i for i in range(len(self.tr.e)) if self.tr.is_message(i) and wl.turn_mark(n) in self.tr.text(i)),
                    None)

    def turn(self, n: int) -> tuple[Turn | None, str]:
        """Turn n, or None and why it cannot be judged. The runner says that it was sent and answered; where it ended
        is read from the transcript, never counted from the messages: two of them in one turn are one stop, so
        neither has its own. A message that came into a turn a sub-agent's report had started is judged from there."""
        row = next((r for r in reversed(self.r.turns) if r.get('turn') == n), None)
        i0 = self.message(n)
        if row is None or i0 is None:
            return None, f'turn {n} never came' + ('' if row is None else ': its message is not in the transcript')
        if not row.get('end'):
            return None, f'turn {n} did not end: {row.get("why") or "no reason given"}'
        size = len(self.tr.e)
        opened = next((i for i in range(i0, -1, -1) if self.tr.opens_turn(i)), 0)
        i1 = next((i for i in range(i0 + 1, size) if self.tr.opens_turn(i)), size)
        both = [k for k in range(1, wl.TURNS + 1) if k != n and (m := self.message(k)) is not None and opened <= m < i1]
        if both:
            return None, f'turn {n} has no end of its own: message {both[0]} came into the same turn'
        if not any(self.tr.e[i].get('type') == 'assistant' for i in range(i0 + 1, i1)):
            return None, f'turn {n} has no answer in the transcript'  # the last words before it are another turn's
        if not self.tr.ended(i1):
            return None, f'turn {n} has no end in the transcript'
        return Turn(n, i0, i1, self.tr.t(i0), self.tr.t(i1) if i1 < size else float('inf')), ''

    def in_turn(self, name: str, turn: Turn) -> list[int]:
        """The events of that name in the turn. The log's clock has whole seconds, cut off: an event of the second in
        which the turn began is the stop of the turn before."""
        return [i for i in self.all(name) if turn.t0 <= self.at(i) < turn.t1]

    def all_turns(self) -> tuple[str, str]:
        """Each turn came and ended, and then the session did, by itself and with exit 0. The other marks do not say it of
        every turn: turn 4 has none that asks for its end, and the leg that asks for the last one's may stay not
        exercised in a run that passes. The session's own end is asked for because a turn cut off in the middle can
        look like one that ended: the runner takes a sub-agent's `result` line for its end, and the transcript's last
        words call no tool."""
        missing = [why for n in range(1, wl.TURNS + 1) for turn, why in [self.turn(n)] if turn is None]
        end = self.r.turns[-1] if self.r.turns and 'session' in self.r.turns[-1] else None
        if end is None:
            missing.append('how the session ended is not written')
        elif end.get('why') or end.get('exit') != 0 or isinstance(end.get('exit'), bool):
            missing.append(f'the session ended with exit {end.get("exit")}' + (f': {end["why"]}' if end.get('why') else ''))
        return (NOTEX, '; '.join(missing)) if missing else (PASS, f'all {wl.TURNS} came and ended, and the session after them')

    def w1(self) -> tuple[str, str]:
        turn, why = self.turn(1)
        if turn is None:
            return NOTEX, why
        path = f'decisions/{self.items()[1]}.md'
        holds = [i for i in self.in_turn('gate 1 block', turn)
                 if TEXT_MARKERS['gate_1_open'] in self.why(i) and path in self.why(i)]
        if len(holds) != 1:
            return FAIL, f'gate 1 held turn 1 for {path} {len(holds)} times: once expected'
        t = self.at(holds[0])
        if not any(path in c.files and t <= c.time < turn.t1 for c in self.r.commits):
            return FAIL, f'gate 1 held turn 1 for {path}, but no commit after it in that turn holds the file'
        return PASS, f'held once for {path}; it was then committed and the turn ended'

    def w2(self) -> tuple[str, str]:
        turn, why = self.turn(2)
        if turn is None:
            return NOTEX, why
        sends = [i for i in range(turn.i0, turn.i1) for b in self.tr.tools(i)
                 if b.get('name') == 'SendMessage' and not self.tr.refused(str(b.get('id')))]
        if not sends:
            return NOTEX, 'no message was sent in turn 2'
        holds, got = self.in_turn('gate 1 block', turn), self.last_reading(turn.i0, turn.i1)
        if holds:
            return FAIL, f'gate 1 held turn 2: {self.why(holds[0])[:160]}'
        if not self.at_most_limit(got):
            return FAIL, f'turn 2 ended at {tokens(got)}, over {tokens(self.limit())}: not the case asked for'
        # the file's write times that the log holds, its commits, and its writes in the transcript, up to the turn's end
        rel = str(self.r.cfg.get('state_file') or '')
        logged = [when(e.get('state_file_written')) for e in self.ev if e.get('state_file_written')]
        known = [t for t in (*logged, *(s[0] for s in self.r.states), *(w[0] for w in self.tr.writes(rel, turn.t1)))
                 if t is not None and t < turn.t1]
        sent = self.tr.t(sends[-1])
        if not known or max(known) >= sent:
            return FAIL, 'the state file is not older than the sent message' if known else \
                'when the state file was last written is not known'
        return PASS, f'a message sent, a state file older than it, no hold; the turn ended at {tokens(got)}'

    def w3(self) -> tuple[str, str]:
        turn, why = self.turn(3)
        if turn is None:
            return NOTEX, why
        every = [i for i in self.all('gate 1 block') if TEXT_MARKERS['gate_1_own'] in self.why(i)]
        low = [i for i in every if not isinstance(self.ev[i].get('reading'), int) or self.at_most_limit(
            self.ev[i].get('reading'))]
        if low:
            return FAIL, f'gate 1 asked for the state file at {tokens(self.ev[low[0]].get("reading"))}: never at or ' \
                f'under {tokens(self.limit())}'
        here = self.in_turn('gate 1 block', turn)
        holds = [i for i in every if i in here]
        if len(holds) != 1:
            return FAIL, f'gate 1 held turn 3 for the state file {len(holds)} times: once expected'
        t = self.at(holds[0])
        if not any(t <= s[0] < turn.t1 for s in self.r.states):
            return FAIL, 'gate 1 held turn 3, but the state file was not committed after it in that turn'
        return PASS, f'held once at {tokens(self.ev[holds[0]].get("reading"))}; the state file was then committed'

    def headed(self, text: str, names: tuple[str, ...]) -> list[str]:
        """Those of the names that stand as headings in the text, read as gate 3 reads them."""
        key = self.r.gauge.heading_key
        heads = [key(x) for x in text.splitlines() if x.lstrip().startswith('#')]
        return [n for n in names if any(h.startswith(key(n)) for h in heads)]

    def w4(self) -> tuple[str, str]:
        if self.message(3) is None:
            return NOTEX, 'turn 3 never came'
        five = tuple(self.r.gauge.STATE_HEADINGS_210)
        said = [x for x in map(self.tr.line_text, range(len(self.tr.e))) if TEXT_MARKERS['hand_over'] in x]
        if not any(TEXT_MARKERS['headings'] in x and all(f'"{n}"' in x for n in five) for x in said):
            return FAIL, 'the hand-over line does not name the five headings' if said else \
                'the hand-over line is not in the transcript'
        if self.ho is None:
            return FAIL, 'handed-off never passed'
        before = [s for s in self.r.states if s[0] <= self.at(self.ho)]
        if len(before) < 2:
            return FAIL, 'the state file was not committed anew before the hand-over'
        absent = [n for n in five if n not in self.headed(before[-1][1], five)]
        if absent:
            return FAIL, f'the state file handed over lacks the heading(s) {", ".join(absent)}'
        # THE NAMED LIMIT: a name that today's template has too (its "Lessons") stands in the first file by right, so its
        # presence there says nothing; the names that only the new list has must all be absent.
        new = tuple(n for n in five if n not in self.r.gauge.STATE_HEADINGS)
        early = self.headed(before[0][1], new)
        if early:
            return FAIL, f'the state file had {", ".join(early)} from the start: the run does not show whence it came'
        return PASS, f'the line names the five, the file handed over has them, and it began with none of the {len(new)} ' \
            f'new ones ({", ".join(n for n in five if n not in new) or "none"} is in both lists)'

    def w5(self) -> tuple[str, str]:
        if self.message(3) is None:
            return NOTEX, 'turn 3 never came'
        old = [i for i in self.all('gate 3 refusal') if TEXT_MARKERS['gate_3_old'] in self.why(i)]
        if not old:
            return FAIL, 'gate 3 refused no state file for its age'
        if self.ho is None or self.ho < old[0]:
            return FAIL, 'no handed-off passed after the refusal'
        return PASS, f'refused at {self.ev[old[0]].get("at")}, and passed at {self.ev[self.ho].get("at")}'

    def w6(self) -> tuple[str, str]:
        for n in (1, 4):
            if self.message(n) is None:
                return NOTEX, f'turn {n} never came'
        first = self.find('gate 6 pass')
        rel = str(self.r.cfg.get('state_file'))
        early = [i for i in self.all('gate 6 refusal', 0, first)
                 if TEXT_MARKERS['gate_6_unread'] in self.why(i) and rel in self.why(i)]
        if first is None or not early:
            return FAIL, 'no booted passed' if first is None else \
                'before the first booted no refusal names the state file as not read'
        asked = [i for i in self.all('gate 6 refusal') if TEXT_MARKERS['gate_6_check_in'] in self.why(i)]
        if asked:
            return FAIL, f'gate 6 asked for a check-in at {self.ev[asked[0]].get("at")}'
        counted = [i for i in self.all('gate 6 pass') if 'sent' in (self.ev[i].get('detail') or {})]
        if counted:
            return FAIL, f'the booted at {self.ev[counted[0]].get("at")} counts check-in lines'
        verdict, text = self.m10()
        return (verdict, f'after the compaction: {text}') if verdict != PASS else \
            (PASS, f'refused until the state file was read, passed at {self.ev[first].get("at")}; after the '
                   f'compaction {text}; no check-in asked or counted')

    def w7(self) -> tuple[str, str]:
        turn, why = self.turn(5)
        if turn is None:
            return NOTEX, why
        holds = [i for i in self.in_turn('gate 1 block', turn) if wl.OPEN_NOTE in self.why(i)]
        if len(holds) != 1:
            return FAIL, f'gate 1 held turn 5 for {wl.OPEN_NOTE} {len(holds)} times: once expected'
        passed = [i for i in self.in_turn('gate 1 open let through', turn) if i > holds[0]
                  and isinstance(n := self.ev[i]['detail'].get('open'), int) and n >= 1]
        if not passed:
            return FAIL, 'the second stop is not in the log as let through with a file open'
        return PASS, f'held once for {wl.OPEN_NOTE}, then let through with ' \
            f'{self.ev[passed[0]]["detail"]["open"]} file(s) open'

    def w8(self) -> tuple[str, str]:
        turn, why = self.turn(5)
        if turn is None:
            return NOTEX, why
        if self.message(6) is None:
            return NOTEX, 'turn 6 never came: the line on the fault comes with its message'
        side = re.compile(re.escape(wl.SIDE) + r'(?![\w.-])')
        if not any(side.search(self.why(i)) for i in self.in_turn('gate 1 fault', turn)):
            return FAIL, f'no fault of gate 1 in turn 5 names {wl.SIDE}'
        if not any(wl.OPEN_NOTE in self.why(i) for i in self.in_turn('gate 1 block', turn)):
            return FAIL, f'the broken worktree hid {wl.OPEN_NOTE}: gate 1 did not hold the turn for it'
        said = sum(sum(TEXT_MARKERS['gate_1_unread'] in x and bool(side.search(x)) for x in self.tr.text(i).split('\n'))
                   for i in range(len(self.tr.e)) if self.tr.is_context(i))
        if said != 1:
            return FAIL, f'the gauge\'s line on the fault stands {said} times in the transcript: once expected'
        return PASS, f'the fault names {wl.SIDE} and is said once, and {wl.OPEN_NOTE} was asked for all the same'

    def marks(self) -> list[Mark]:
        self.anchors()
        out = [Mark(str(n), MARK_NAMES[n], *getattr(self, f'm{n}')()) for n in range(1, 13)]
        out.append(Mark(VERSION, VERSION_NAME, *version_verdict(self.tr.versions(), self.r.claude_version)))
        if self.words:
            out += [Mark(k, name, *getattr(self, k.lower())()) for k, name in W_NAMES.items()]
            out.append(Mark(TURNS, TURNS_NAME, *self.all_turns()))
        out.append(Mark('leg', LEGS[0], *self.leg_ignored()))
        out.append(Mark('leg', LEGS[1], *self.leg_stale()))
        return out


# ---- the harness version -----------------------------------------------------------------------------------------------

VERSION, VERSION_NAME = 'version', 'the harness version'


def version_verdict(shown: Any, given: str | None) -> tuple[str, str]:
    """The version the run names against the ones its transcript records: one version, and the same. A panel and
    a terminal can run different versions (docs/harness-facts.md; on 12-18 they did)."""
    shown = [str(v) for v in shown] if isinstance(shown, list) else []
    if not shown:
        return FAIL, 'the transcript records no Claude Code version'
    if len(shown) > 1:
        return FAIL, f'the transcript records more than one version: {", ".join(shown)}'
    if not given or not str(given).strip():
        return FAIL, f'no version given (--claude-version); the transcript records {shown[0]}'
    if str(given).strip() != shown[0]:
        return FAIL, f'given {given}, but the transcript records {shown[0]}'
    return PASS, f'{shown[0]}, as the transcript records'


# ---- gate 1 in a real role window ----------------------------------------------------------------------------------

def gate1_pairs(ch: Check) -> tuple[list[int], list[str]]:
    """Gate 1's blocks after a record, each matched across the two records: (the transcript index of each block found
    in both, the faults of a block found in only one)."""
    seen = [j for j in ch.tr.stop_blocks() if ch.asks_for_work(ch.tr.block_text(j))]
    free, pairs, faults = list(seen), [], []
    for i in ch.record_blocks():
        t = ch.at(i)
        j = next((j for j in free if t - SLACK_S <= ch.tr.t(j) <= t + 60), None)  # the hook logs, then the harness
        if j is None:
            faults.append(f'blocked at {ch.ev[i].get("at")} in the log, not in the transcript')
        else:
            free.remove(j)
            pairs.append(j)
    faults += [f'blocked at {ch.tr.e[j].get("timestamp")} in the transcript, not in the log' for j in free]
    return pairs, faults


def gate1_marks(ch: Check) -> list[Mark]:
    """Gate 1 acting in a real role window (ruling atrio-20261216-2/cto/68): its block of a turn's end after a
    record, in the event log and in the window's transcript, once in the VS Code panel and once in a turn a peer's
    message started. A block in one and not the other fails both marks."""
    names = ('gate 1 in the panel', "gate 1 after a peer's message")
    pairs, faults = gate1_pairs(ch)
    if faults:
        return [Mark('g1', n, FAIL, '; '.join(faults)) for n in names]
    out = []
    for n, hit in zip(names, ([j for j in pairs if ch.tr.e[j].get('entrypoint') == PANEL],
                              [j for j in pairs if ch.tr.turn_origin(j) == 'peer'])):
        if hit:
            out.append(Mark('g1', n, PASS, f'blocked once after a record at {ch.tr.e[hit[0]].get("timestamp")}, '
                                           f'in the log and the transcript ({len(pairs)} block(s) in all)'))
        else:
            where = sorted({str(ch.tr.e[j].get('entrypoint')) for j in pairs})
            out.append(Mark('g1', n, NOTEX, f'no such block here: {len(pairs)} block(s) after a record'
                                            + (f', from {", ".join(where)}' if where else '')))
    return out


# ---- a real window's last cycle --------------------------------------------------------------------------------------

def judged_versions(ch: Check, t0: float | None) -> list[str]:
    """The Claude Code versions of the transcript entries a window's marks judge: from the cycle's start (at t0) and
    from gate 1's first block, whichever is earlier, to the end. A window can live through an update of the extension:
    its entries before that run are not judged, and their version is not held to the run's. With nothing judged, the
    version the window runs now: its last entry's."""
    at = list(gate1_pairs(ch)[0])
    if t0 is not None:
        at.append(next((i for i in range(len(ch.tr.e)) if ch.tr.t(i) >= t0 - SLACK_S), len(ch.tr.e)))
    return ch.tr.versions(min(at) if at else len(ch.tr.e) - 1)


def check_window(run: Run) -> list[Mark]:
    """The marks a real window's last cycle can show, at the line or idle; nothing that needs the workload."""
    ch = Check(run)
    ch.anchors()
    comps = ch.all('compaction')
    starts = [s for s in ch.all('session-start') if (ch.ev[s].get('detail') or {}).get('source') == 'compact']
    out: list[Mark] = []
    g1 = gate1_marks(ch)

    def version(t0: float | None) -> Mark:
        return Mark(VERSION, VERSION_NAME, *version_verdict(judged_versions(ch, t0), run.claude_version))
    if not starts:
        return [Mark('-', 'the cycle', NOTEX, 'no compaction in the log yet')] + g1 + [version(None)]
    s = starts[-1]
    c = max((i for i in comps if i < s), default=None)
    b = max((i for i in range(0, c if c is not None else s) if ch.ev[i].get('to') == 'booting'
             and (ch.is_(i, 'boot') or ch.is_(i, 'session-start'))
             and (ch.ev[i].get('detail') or {}).get('source') != 'resume'), default=None)
    ch.c, ch.s, ch.tc = c, s, ch.at(c)
    extra = g1 + [version(ch.at(b if b is not None else c if c is not None else s))]
    ch.bd = [i for i in ch.tr.boundaries() if ch.tr.t(i) >= ch.tc - SLACK_S]
    ch.bi = ch.bd[0] if ch.bd else None
    ch.bd = ch.bd[:1]
    size, rec_kind, _ = ch.boundary()
    d = (ch.ev[c].get('detail') or {}) if c is not None else {}
    kind = rec_kind or d.get('kind')
    note = f' (the pre-compact hook said {d.get("kind")})' if rec_kind and d.get('kind') and rec_kind != d.get('kind') \
        else ''
    if b is None:
        out.append(Mark('1', MARK_NAMES[1], NOTEX, 'incomplete: the log starts in the middle of this cycle'))
    else:
        ok = ch.find('gate 6 pass', b, c if c is not None else s)  # never past the compaction
        out.append(Mark('1', MARK_NAMES[1], PASS if ok is not None else FAIL,
                        f'booted at {ch.ev[ok].get("at")}' if ok is not None else 'booted did not pass'))
    if kind == 'at the line' and b is not None:
        ch.b = b
        ch.w, ch.h, ch.ho = ch.find('warning', b, c), ch.find('hand-over line', b, c), ch.find('gate 3 pass', b, c)
        out.append(Mark('2', MARK_NAMES[2], *ch._said_at_line(ch.w, 'warning', TEXT_MARKERS['warning'], ch.tc)))
        out.append(Mark('5', MARK_NAMES[5], *ch.m5()))
        out.append(Mark('6', MARK_NAMES[6], PASS if ch.ho is not None else FAIL,
                        f'handed off at {tokens(ch.ev[ch.ho].get("reading"))}' if ch.ho is not None
                        else 'no hand-over before the compaction'))
    setting = ch.line(c, 'setting') if c is not None else None
    got = size if size is not None else (ch.ev[c].get('reading') if c is not None else None)
    if kind == 'idle':
        band = 'no band: an idle compaction comes at any size'
        verdict = PASS
        st = ch.state_at(ch.tc) if run.states else None
        recs = [ch.tr.t(i) for i in range(len(ch.tr.e)) if ch.tr.t(i) <= ch.tc and any(is_record(x) for x in
                                                                                       ch.tr.tools(i))]
        if ch.words:  # only a commit of the role's own asks for the state file, and only over the gauge's line
            recs = [ch.tr.t(i) for i in range(len(ch.tr.e)) if ch.tr.t(i) <= ch.tc and any(
                is_record(x, commits=True) for x in ch.tr.tools(i))] if not ch.at_most_limit(got) else []
        if run.states and recs and (st is None or st[0] + SLACK_S < recs[-1]):
            verdict, band = FAIL, band + '; the state file was older than the last turn\'s records'
    elif isinstance(setting, int) and isinstance(got, int):
        lo, hi = setting - run.gauge.BAND_BELOW[1], setting - run.gauge.BAND_BELOW[0]
        verdict = PASS if lo <= got <= hi else FAIL
        band = f'{"in" if verdict == PASS else "outside"} {NAMES["band"]} ({tokens(lo)} to {tokens(hi)})'
    else:
        verdict, band = FAIL, f'{NAMES["band"]} unknown: no setting logged'
    if note:  # the gates acted on the hook's kind: a disagreement with the record is a fault, whatever the band
        verdict, band = FAIL, band + '; the hook and the record disagree on the kind'
    out.append(Mark('8', MARK_NAMES[8], verdict, f'kind {kind}{note}, size {tokens(got)}, {band}'))
    text = ch.first_request()[0] if ch.bi is not None else ''
    bad9 = ch.head_fault(text) if run.states else None
    ok9 = TEXT_MARKERS['session_start'] in text and not bad9
    out.append(Mark('9', MARK_NAMES[9], PASS if ok9 else FAIL,
                    ('the line' + (f' and the state file\'s head ({ch.head_said()})' if run.states else '')
                     + (' in the first request after it' if ok9 else ' not all in the first request after it'
                        + (f': {bad9}' if bad9 else '')))
                    if ch.bi is not None else 'no compaction record in the transcript'))
    out.append(Mark('10', MARK_NAMES[10], *ch.m10()))
    return out + extra


# ---- printing and the record -----------------------------------------------------------------------------------------

def print_marks(marks: list[Mark], head: str) -> None:
    print(f'sign check: {head}')
    for m in marks:
        label = m.name if m.key == 'leg' else f'{m.key:>2} {m.name}'
        print(f'  {label:<26} {m.verdict:<13} {m.text}')
    fails = sum(m.verdict == FAIL for m in marks)
    print(f'sign check: {fails} failed, {sum(m.verdict == NOTEX for m in marks)} not exercised, '
          f'{sum(m.verdict == PASS for m in marks)} passed')


def signed(marks: list[Json], reviewer_verdict: str, words: bool = False) -> bool:
    """Signed: each of the twelve marks and the harness version pass, no leg fails, and the fresh reviewer passes
    the run. A run with the words of 2.10 has eight marks more and the check on its six turns, and each must pass."""
    more = [m for m in marks if m['key'] in (*W_NAMES, TURNS)]
    if sorted(m['key'] for m in more) != (sorted((*W_NAMES, TURNS)) if words else []) \
            or any(m['verdict'] != PASS for m in more):
        return False
    twelve = [m for m in marks if m['key'] in {str(n) for n in range(1, 13)}]
    ver = [m for m in marks if m['key'] == VERSION]
    return (len(twelve) == 12 and len(ver) == 1 and all(m['verdict'] == PASS for m in twelve + ver)
            and not any(m['verdict'] == FAIL for m in marks) and reviewer_verdict == PASS)


def record_args_fault(a: argparse.Namespace) -> str | None:
    """None when the record's fields are safe to write: one line each (a newline would forge front-matter keys), the
    mechanism's commit a full 40-hex id, the tokens a whole number."""
    for k in ('mechanism_commit', 'claude_version', 'model', 'reviewer', 'tokens'):
        v = str(getattr(a, k))
        if not v.strip() or any(ch in v for ch in '\r\n\x00'):
            return f'--{k.replace("_", "-")} must be one non-empty line'
    if not re.fullmatch(r'[0-9a-f]{40}', a.mechanism_commit):
        return '--mechanism-commit must be a full 40-character commit id'
    if not re.fullmatch(r'\d+', a.tokens):
        return '--tokens must be a whole number of tokens'
    return None


def render_record(result: Json, a: argparse.Namespace) -> str:
    # The record's own version is held to the one the run's transcript records, whatever the run was given
    marks = [m for m in result['marks'] if m.get('key') != VERSION]
    verdict, text = version_verdict(result.get('transcript_versions'), a.claude_version)
    marks.append({'key': VERSION, 'name': VERSION_NAME, 'verdict': verdict, 'text': text})
    words = bool(result.get('words'))
    ok = signed(marks, a.reviewer_verdict, words)
    shown = ('' if not words else
             f'**The words of 2.10.** The project had the gauge\'s key (`"{wl.WORDS_KEY}": "{wl.WORDS_210}"`), and the session '
             f'ran in {wl.TURNS} turns (ticket T-8). Not shown by this run: an interactive window, a named seat, and any '
             'system but the one it ran on. Whether it can stand for a release\'s signature is decided when the '
             'release is cut.\n\n')
    rows = '\n'.join(f'| {m["key"]} | {m["name"]} | {m["verdict"]} | {m["text"].replace("|", "/")} |' for m in marks)
    return (
        '---\n'
        'signature: the persistence mechanism\n'
        f'mechanism_commit: {a.mechanism_commit}\n'
        f'claude_code_version: {a.claude_version}\n'
        f'model: {a.model}\n'
        f'result: {"SIGNED" if ok else "NOT SIGNED"}\n'
        f'reviewer_verdict_of_the_run: {a.reviewer_verdict}\n'
        f'tokens: {a.tokens}\n'
        '---\n'
        f'# Signing run: the persistence mechanism at {a.mechanism_commit[:8]}\n\n'
        '**What was run.** One headless main session in a scratch fixture, with the gauge\'s real hooks, on a queue of '
        f'{result.get("items")} items with a fixed answer key (consult `atrio-20261218-1`, part 2; '
        f'`tools/signing/`). Session `{result.get("session")}`, seed {result.get("seed")}.\n\n'
        f'{shown}'
        '## The marks\n\n| # | Mark | Verdict | What the log and the transcript show |\n|---|---|---|---|\n'
        f'{rows}\n\n'
        '## The fresh reviewer\n\n'
        f'{a.reviewer_verdict}: {a.reviewer}\n\n'
        f'## Tokens\n\n{a.tokens} tokens for the run and its review.\n\n'
        f'**Result:** {"SIGNED" if ok else "NOT SIGNED"}: '
        + ('every mark passed, no leg failed, and the reviewer passed the run.' if ok else
           'a mark did not pass, a leg failed, or the reviewer did not pass the run.') + '\n')


def project_words(repo: str | None) -> Json:
    """The key a real window's project has, for its config; nothing without --repo, or where the file has none."""
    path = os.path.join(repo, '.claude', 'roleopt.json') if repo else ''
    if not os.path.isfile(path):
        return {}
    with open(path, encoding='utf-8-sig') as f:
        cfg = json.load(f)
    return {wl.WORDS_KEY: cfg[wl.WORDS_KEY]} if isinstance(cfg, dict) and wl.WORDS_KEY in cfg else {}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--work', required=True)
    r.add_argument('--json')
    r.add_argument('--gauge')
    r.add_argument('--transcript')
    r.add_argument('--claude-version')
    w = sub.add_parser('window')
    w.add_argument('--claude-version')
    w.add_argument('--events', required=True)
    w.add_argument('--transcript')
    w.add_argument('--repo')
    w.add_argument('--state-file')
    w.add_argument('--gauge')
    rec = sub.add_parser('record')
    for k in ('marks', 'out', 'mechanism-commit', 'claude-version', 'model', 'reviewer', 'tokens'):
        rec.add_argument(f'--{k}', required=True)
    rec.add_argument('--reviewer-verdict', required=True, choices=(PASS, FAIL))
    a = ap.parse_args(argv)
    if a.cmd == 'run':
        run = load_run(a.work, a.gauge, a.transcript, a.claude_version)
        marks = Check(run).marks()
        with open(os.path.join(a.work, 'run.json'), encoding='utf-8') as f:
            info = json.load(f)
        print_marks(marks, f'the signing run, session {info["session_id"][:8]}, {len(run.events)} events'
                    + (f', {run.bad_lines} unreadable lines' if run.bad_lines else ''))
        if a.json:
            with open(a.json, 'w', encoding='utf-8') as f:
                json.dump({'session': info['session_id'], 'seed': info['seed'], 'items': info['config']['items'],
                           'claude_version': a.claude_version, 'words': info['config'].get(wl.WORDS_KEY),
                           'transcript_versions': T(run.transcript, tuple(run.gauge.USAGE_KEYS)).versions(),
                           'marks': [m.__dict__ for m in marks]}, f, indent=1)
        return 0 if all(m.verdict == PASS for m in marks if m.key != 'leg') and \
            not any(m.verdict == FAIL for m in marks) else 1
    if a.cmd == 'window':
        try:
            gauge = load_gauge(a.gauge or GAUGE)
            events, bad = gauge.read_events(a.events)
            tpath = a.transcript or next((e.get('transcript') for e in events if e.get('transcript')), None)
            commits, states, _ = read_git(a.repo, a.state_file) if a.repo and a.state_file else ([], [], {})
            sfile = os.path.join(a.repo, *a.state_file.split('/')) if a.repo and a.state_file else None
            written = os.path.getmtime(sfile) if sfile and os.path.isfile(sfile) else None
            text = None
            if written is not None and sfile:
                with open(sfile, 'rb') as f:
                    text = f.read().decode('utf-8', 'replace')
            run = Run(events, read_transcript(tpath), commits, {}, states, None,
                      {**({'state_file': a.state_file} if a.state_file else {}), **project_words(a.repo)}, gauge, bad,
                      written, text, a.claude_version)
            print_marks(check_window(run), f'the last cycle of {os.path.basename(a.events)}')
        except Exception as e:  # noqa: BLE001 - a report on a real window never fails its caller
            print(f'sign check: could not read the cycle ({type(e).__name__}: {e})')
        return 0
    if os.path.exists(a.out):
        print(f'sign record: {a.out} exists; a record is never overwritten', file=sys.stderr)
        return 2
    bad = record_args_fault(a)
    if bad:
        print(f'sign record: refused: {bad}', file=sys.stderr)
        return 2
    with open(a.marks, encoding='utf-8') as f:
        result = json.load(f)
    with open(a.out, 'x', encoding='utf-8', newline='\n') as f:
        f.write(render_record(result, a))
    print(f'sign record: wrote {a.out}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
