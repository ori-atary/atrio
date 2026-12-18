"""Differential test: the gauge before the profile and failure work against the gauge now.

The base is the gauge as of commit BASE, read with `git show`. Both run the same hook inputs, in
their own state folders, with no profile value for the window: every output byte, every exit code
and every key the base gauge kept in its state must be the same. Only the new keys may differ.

    <full-path python> -m pytest test_roleopt_differential.py -q
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

HERE = Path(__file__).resolve().parent
HEAD = HERE / 'roleopt_gauge.py'
BASE = '7fae2b2'
BASE_PATH = 'skills/compaction-roleopt/roleopt_gauge.py'
USABLE = 967_000
NEW_KEYS = {'seen', 'reading', 'capacity', 'last_fault', 'fault_sig', 'seat', 'lines', 'floor_said', 'hoa_said', 'handed_off_used',
            'cycle', 'transcript', 'log_fault_said', 'resume_from', 'compact_from',  # Lane Log, brief atrio-20261216-2
            'project', 'state_file', 'warned_at', 'gate_fault_said'}  # Lane Gates, same brief
SEAT_NOTE = re.compile(r' It holds the [a-z-]+ seat\.')  # the re-boot line names the seat: new in lane B
# Lane Lines (same brief): the lines are tokens down from the setting, so the state keeps no percent (`pct`), and the
# mark for saying the hand-over line again (`nag`) is a reading in tokens.
VOLATILE = {'handed_off_at', 'pct', 'nag'}
# v2.7 (brief atrio-20261216-2, gauge lane): the warning line's text names the line in tokens, the step rule and, for
# the TL, the drain. Its place and its opening words stay the base's; only its body after "the hand-over is at" differs.
# Lane Gates, phase 2 (same brief): no printed line names a percent, and the lines carry the names the CEO picked
# (consult atrio-20261218-4): the warning, the hand-over line and the alarm of a missing compaction name tokens. Each
# keeps its place; the base's percent form and the head's token form are read as one.
WARNING = re.compile(r'(context )\d+(?:% used: the hand-over is at | tokens used, past the short-step line: )'
                     r'[^"]*?(?=\\n|"\}\})')
LINE = re.compile(r'context \d+(?:% used, the hand-over line| tokens used, past the hand-over line \(\d+ tokens\)):')
# Lane Lines (same brief): the alarm also names the auto-compact setting, and says where a setting comes from (the
# launch flag, or `autoCompactWindow` for a panel window) instead of a launch line of a fixed 650000.
ALARM = re.compile(r'no compaction came by \d+(?:%| tokens, past the compaction point \(\d+ tokens\) and the '
                   r'auto-compact setting itself \(\d+ tokens\)): (?:this window was likely launched without '
                   r'`claude --autocompact \d+`\.|the setting is probably not in force for this window\. It comes '
                   r'from the launch flag `--autocompact`, from `autoCompactWindow` in the settings files for a panel '
                   r'window, or from the variable CLAUDE_CODE_AUTO_COMPACT_WINDOW, which beats both\.)')
# The TL's drain, also said with the hand-over line when one reading jumps past the warning; the pre-compact brief no
# longer names a percent ("its 60% line" became "its hand-over line", true wherever the line sits).
# The new note on a role's old hand_off_at, said once per boot: the old gauge has none.
HOA_NOTE = re.compile(r'((?:\\n)?)\[roleopt [^\]]+\] hand_off_at places no line now[^"\\\n]*?delete it\.((?:\\n|\n)?)')


def strip_hoa(text: str) -> str:
    """Remove the note and the one newline that set it apart: the one before it, else the one after it."""
    return HOA_NOTE.sub(lambda m: m.group(2) if m.group(1) and m.group(2) else '', text)
EMPTY = re.compile(r'\{"hookSpecificOutput": \{"hookEventName": "\w+", "additionalContext": ""\}\}')
DRAIN = re.compile(r' Drain your sub-agents now:[^"]*?ids, not names\.')
BRIEF = re.compile(r'handed over at its (?:\d+% |hand-over )line')


def run_git(args: list[str], **kwargs: Any) -> subprocess.CompletedProcess[bytes]:
    """The gauge's own run_git (its copy of tools/atrio_paths.py's): no inherited GIT_ variable points it elsewhere."""
    spec = importlib.util.spec_from_file_location('roleopt_gauge_differential_git', HEAD)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.run_git(args, **kwargs)


def base_script(tmp: Path) -> Path:
    r = run_git(['-C', str(HERE), 'show', f'{BASE}:{BASE_PATH}'], capture_output=True, check=False)
    if r.returncode:
        pytest.skip(f'differential test skipped: base commit {BASE} is not in this clone (no git history); fetch it to run')
    p = tmp / 'base' / 'roleopt_gauge.py'
    p.parent.mkdir()
    p.write_bytes(r.stdout)
    return p


def tokens(pct: float) -> int:
    return int(pct * USABLE / 100) + 1


def asst(used: int, side: bool = False) -> str:
    usage = {'input_tokens': 3, 'cache_read_input_tokens': used - 3}
    return json.dumps({'type': 'assistant', 'isSidechain': side, 'message': {'usage': usage}})


BOUNDARY = json.dumps({'type': 'system', 'subtype': 'compact_boundary'})


class Side:
    def __init__(self, tmp: Path, name: str, script: Path, cfg: dict[str, Any], prose: bool,
                 flags: tuple[str, ...] = ()) -> None:
        self.root = tmp / name
        self.flags = flags  # the pre-compact entry's own arguments
        (self.root / 'proj' / '.claude').mkdir(parents=True)
        (self.root / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(cfg), 'utf-8')
        cfgdir = self.root / 'cfg'
        if prose:  # the machine today: prose notes with no values block
            (cfgdir / 'atrio').mkdir(parents=True)
            (cfgdir / 'atrio' / 'LOCAL.md').write_text('# Local\n\nPrivate notes. No block.\n', 'utf-8')
        self.script = script
        self.transcript = self.root / 't.jsonl'
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root / 'proj'),
                        ROLEOPT_STATE_DIR=str(self.root / 'state'), CLAUDE_CONFIG_DIR=str(cfgdir),
                        PYTHONIOENCODING='utf-8')
        self.env.pop('CLAUDE_CODE_SESSION_ID', None)
        self.env.pop('CLAUDE_CODE_AUTO_COMPACT_WINDOW', None)

    def run(self, step: dict[str, Any]) -> tuple[int, str]:
        if 'transcript' in step:
            self.transcript.write_text('\n'.join(step['transcript']) + '\n', 'utf-8')
        if step.get('no_transcript'):
            self.transcript.unlink(missing_ok=True)
        hook = {'session_id': step.get('sid', 'S'), 'transcript_path': str(self.transcript), **step.get('hook', {})}
        if step['mode'] == 'handed-off':
            r = subprocess.run([sys.executable, str(self.script), 'handed-off', *step['args']],
                               capture_output=True, env=dict(self.env, CLAUDE_CODE_SESSION_ID=step['sid']),
                               check=False)
        else:
            raw = step.get('stdin', json.dumps(hook).encode())
            more = self.flags if step['mode'] == 'pre-compact' else ()
            r = subprocess.run([sys.executable, str(self.script), step['mode'], *more], input=raw,
                               capture_output=True, env=self.env, check=False, timeout=60)
        shown = r.stdout.decode('utf-8') + '|' + r.stderr.decode('utf-8')
        shown = BRIEF.sub('handed over at its LINE', WARNING.sub(r'\1<WARNING>', DRAIN.sub('', SEAT_NOTE.sub('', strip_hoa(shown)))))
        shown = EMPTY.sub('', ALARM.sub('<ALARM>:', LINE.sub('<LINE>:', shown)))
        return r.returncode, shown.replace(str(self.script).replace(os.sep, '/'), '<GAUGE>')

    def seats(self) -> dict[str, Any]:
        # the base gauge (BASE) keeps its seats in the old folder, the gauge now in the one named for the project;
        # both are read, so the test holds on either side of the ATRIO rename
        out: dict[str, Any] = {}
        for d in (self.root / 'proj' / '.claude' / 'trio' / 'seats',
                  self.root / 'proj' / '.claude' / 'atrio' / 'seats'):
            for p in sorted(d.iterdir()) if d.exists() else []:
                out[p.name] = {k: v for k, v in json.loads(p.read_text('utf-8')).items() if k not in ('claimed_at', 'replaced')} \
                    if p.suffix == '.json' else p.read_text('utf-8')
        return out

    def states(self) -> dict[str, Any]:
        d = self.root / 'state'
        out: dict[str, Any] = {}
        for p in sorted(d.glob('*.json')) if d.exists() else []:
            out[p.name] = json.loads(p.read_text('utf-8'))
        return out


def s(mode: str, used: int | None = None, **kw: Any) -> dict[str, Any]:
    step: dict[str, Any] = {'mode': mode, **kw}
    if used is not None:
        step['transcript'] = [asst(used)]
    return step


ROLE = {'prompt': '/demo-tl'}
# Lane Lines (same brief) places every line in tokens down from the setting: the base's 55 % and 60 % of 967,000
# (531,850 and 580,200) are 508,550 and 558,550 now, and the alarm comes at the setting (628,550) instead of 68 %. A
# role's own hand_off_at places no line, so no role has one of its own here. The readings sit where both agree.
CFG = {'usable_tokens': USABLE, 'compacts_at': 65,
       'roles': {'demo-tl': {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew'},
                 'demo-cto': {'hand_off_at': 60}, 'other': {'hand_off_at': 60}}}

SCRIPTS: dict[str, list[dict[str, Any]]] = {
    'the full cycle': [
        s('prompt', tokens(5), hook=ROLE), s('post-tool', tokens(40)), s('post-tool', tokens(56)),
        s('post-tool', tokens(56)), s('post-tool', tokens(61)), s('prompt', tokens(61), hook=ROLE),
        s('post-tool', tokens(64)), s('post-tool', tokens(66)),
        s('pre-compact'), {'mode': 'handed-off', 'sid': 'S', 'args': ['S']},
        s('pre-compact'), s('post-tool', tokens(64)), s('post-tool', tokens(69)),
        s('session-start', hook={'source': 'compact'}), s('post-tool', tokens(10)),
        s('session-start', hook={'source': 'startup'})],
    'a jump past the line, then a compaction before any hand-over': [
        s('prompt', tokens(1), hook=ROLE), s('post-tool', tokens(75)), s('pre-compact'),
        s('session-start', hook={'source': 'compact'}),
        s('post-tool', None, transcript=[asst(tokens(70)), BOUNDARY])],
    'not a role window, a sub-agent, a sidechain and bad input': [
        s('prompt', tokens(90), hook={'prompt': 'hello /demo-tl'}), s('post-tool', tokens(90)),
        s('pre-compact'), s('session-start', hook={'source': 'compact'}),
        s('prompt', tokens(1), hook=ROLE),
        s('post-tool', tokens(90), hook={'agent_id': 'a1'}),
        s('post-tool', None, transcript=[asst(tokens(10)), asst(tokens(95), True)]),
        s('post-tool', None, stdin=b'not json'), s('post-tool', None, stdin=b'[1]'),
        s('post-tool', None, stdin=b''), s('bogus'), {'mode': 'handed-off', 'sid': 'S', 'args': ['wrong']},
        s('post-tool', None, no_transcript=True)],
    'a seat role, a non-seat role and a retire': [
        s('prompt', tokens(61), hook={'prompt': '/demo-cto now'}, sid='C'), s('post-tool', tokens(52), sid='C'),
        s('prompt', tokens(57), hook={'prompt': '/other'}, sid='O'), s('post-tool', tokens(61), sid='O'),
        s('prompt', tokens(1), hook=ROLE, sid='R'), s('post-tool', tokens(61), sid='R'),
        {'mode': 'handed-off', 'sid': 'R', 'args': ['R', '--retire']},
        s('session-start', hook={'source': 'compact'}, sid='R')],
    'the config is missing or has no roles': [
        s('prompt', tokens(90), hook=ROLE, sid='X')],
}


# The head also runs as the pre-compact entry that can hold (gate 2) is written: with no state file no gate applies,
# so its output must be the base's too.
@pytest.mark.parametrize('hold', [False, True], ids=['entry-before-gate-2', 'entry-that-may-hold'])
@pytest.mark.parametrize('prose', [False, True], ids=['no-profile', 'prose-only-profile'])
@pytest.mark.parametrize('name', list(SCRIPTS))
def test_old_behaviour_is_unchanged_where_the_spec_does_not_change_it(tmp_path: Path, name: str, prose: bool,
                                                                      hold: bool) -> None:
    base = base_script(tmp_path)
    cfg = {'roles': {}} if name.startswith('the config') else CFG
    a = Side(tmp_path, 'a', base, cfg, prose)
    b = Side(tmp_path, 'b', HEAD, cfg, prose, ('--may-hold',) if hold else ())
    for step in SCRIPTS[name]:
        ra, rb = a.run(step), b.run(step)
        assert ra == rb, f'{step["mode"]}: base {ra} != head {rb}'
    assert a.seats() == b.seats()
    sa, sb = a.states(), b.states()
    assert set(sa) == set(sb)
    for f, old in sa.items():
        new = {k: v for k, v in sb[f].items() if k not in NEW_KEYS}
        assert {k: v for k, v in old.items() if k not in VOLATILE} == \
               {k: v for k, v in new.items() if k not in VOLATILE}, f
    shutil.rmtree(tmp_path / 'a', ignore_errors=True)
