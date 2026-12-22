"""Gates 1, 2, 4 and 5, the step limit's measure, the printed names and the hook registration (brief
atrio-20261216-2, Lane Gates, phase 2; consult atrio-20261218-1, part 1 and its forward lines).

Each hook run is a subprocess fed the hook's JSON, as Claude Code runs it. A gate's fault is forced in-process, with
the gate replaced by one that raises: the gauge has no test switch of its own.

    <full-path python> -m pytest test_roleopt_gates_phase2.py -q
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from test_roleopt_gates import (G, HAND, PERCENT, SCRIPT, WARN, asst, at_the_line, boot_steps, fresh,  # noqa: F401
                                g, gated, state_text)

SKILL = Path(SCRIPT).with_name('SKILL.md')


def call(g: G, mode: str, sid: str, *flags: str, used: int | None = None, **more: Any) -> subprocess.CompletedProcess[str]:
    if used is not None:
        g.transcript.write_text(asst(used) + '\n', 'utf-8')
    hook = {'session_id': sid, 'transcript_path': str(g.transcript), 'cwd': str(g.proj), **more}
    return subprocess.run([sys.executable, SCRIPT, mode, *flags], input=json.dumps(hook), capture_output=True,
                          text=True, encoding='utf-8', env=g.env, timeout=60, check=False)


def blocked(r: subprocess.CompletedProcess[str]) -> str:
    """The Stop hook's block reason; '' when it lets the turn end."""
    assert r.returncode == 0, r.stderr
    if not r.stdout:
        return ''
    out = json.loads(r.stdout)
    assert out['decision'] == 'block'
    return str(out['reason'])


def denied(r: subprocess.CompletedProcess[str]) -> str:
    """The pre-tool hook's refusal; '' when it lets the call run."""
    assert r.returncode == 0, r.stderr
    if not r.stdout:
        return ''
    out = json.loads(r.stdout)['hookSpecificOutput']
    assert out['hookEventName'] == 'PreToolUse' and out['permissionDecision'] == 'deny'
    return str(out['permissionDecisionReason'])


def stop(g: G, sid: str, active: bool = False) -> str:
    return blocked(call(g, 'stop', sid, stop_hook_active=active))


def spawn(g: G, sid: str) -> str:
    return denied(call(g, 'pre-tool', sid, tool_name='Agent', tool_input={'prompt': 'x'}))


def read(g: G, sid: str, path: Path, **ti: Any) -> str:
    return denied(call(g, 'pre-tool', sid, tool_name='Read', tool_input={'file_path': str(path), **ti}))


def working(g: G, sid: str) -> None:
    g.boot(sid)
    g.cli('booted', sid, sid=sid)
    g.said('post-tool', sid, 90_000)
    assert g.state(sid)['cycle'] == 'working'


def warned(g: G, sid: str, used: int = WARN + 1) -> None:
    working(g, sid)
    g.said('post-tool', sid, used)
    assert g.state(sid)['cycle'] == 'warned'


def compact(g: G, sid: str, *flags: str, trigger: str = 'auto') -> subprocess.CompletedProcess[str]:
    return call(g, 'pre-compact', sid, *flags, trigger=trigger)


def load(monkeypatch: pytest.MonkeyPatch, g: G) -> ModuleType:
    """The gauge in-process, in the fixture's folders."""
    for k, v in g.env.items():
        if k.startswith(('CLAUDE_', 'ROLEOPT_')):
            monkeypatch.setenv(k, v)
    for k in ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_AUTO_COMPACT_WINDOW'):
        monkeypatch.delenv(k, raising=False)
    spec = importlib.util.spec_from_file_location('roleopt_gauge_phase2', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main_in(mod: ModuleType, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], mode: str,
            hook: dict[str, Any], *flags: str) -> tuple[int, str, str]:
    monkeypatch.setattr(sys, 'stdin', io.TextIOWrapper(io.BytesIO(json.dumps(hook).encode())))
    code = mod.main(['gauge', mode, *flags])
    out = capsys.readouterr()
    return code, out.out, out.err


def boom(*_: Any, **__: Any) -> Any:
    raise RuntimeError('forced')


# ---- gate 1: the turn's end ----

def test_a_record_newer_than_the_state_file_blocks_the_stop_once(g: G) -> None:
    working(g, 'T1')
    assert stop(g, 'T1') == '', 'no record in this turn: the turn ends'
    g.tool('T1', 'SendMessage', to='cto-window', message='done')
    why = stop(g, 'T1')
    assert 'the turn does not end yet (gate 1' in why and 'board/state/tl.md' in why and 'a sent message' in why
    assert not PERCENT.search(why)
    assert g.named('T1', 'refused')[-1]['detail']['gate'] == 1
    assert stop(g, 'T1', active=True) == '', 'one block per stop: never while a stop hook keeps the turn going'
    assert g.named('T1', 'gate miss')[-1]['detail'] == {'gate': 1, 'call': 'stop', 'record': 'a sent message',
                                                        'blocked': True}, 'the let-through is logged, never silent'
    assert stop(g, 'T1') == '', 'the next turn looks only at its own records'
    assert len(g.named('T1', 'gate miss')) == 1


def test_a_stop_blocked_for_the_boot_logs_no_miss_for_the_record(tmp_path: Path) -> None:
    """Item 128: a stop that is blocked has let nothing through, so it logs no `gate miss`. A second, real boot (the
    first one ended by `booted`, the second begun by a resume) is blocked once again, with no miss logged."""
    g = gated(tmp_path)
    g.boot('B20')
    g.tool('B20', 'Write', file_path=str(g.proj / 'notes.md'))
    first = stop(g, 'B20')
    assert 'the boot is not done' in first and 'is older than this turn' in first
    assert not g.named('B20', 'gate miss')
    boot_steps(g, 'B20')
    assert g.cli('booted', 'B20', sid='B20').returncode == 0
    g.said('session-start', 'B20', source='resume')
    again = stop(g, 'B20')
    assert 'the boot is not done' in again  # the first boot's steps were records too: this stop is blocked for both
    assert not g.named('B20', 'gate miss'), 'blocked for the boot: nothing was let through'


def test_a_resumed_boot_gets_its_one_block_too(tmp_path: Path) -> None:
    """Item 128: `boot_blocked` is cleared whenever a boot starts, a resume included, and when `booted` ends one."""
    g = gated(tmp_path)
    g.boot('B22')
    assert 'the boot is not done' in stop(g, 'B22')
    assert stop(g, 'B22') == ''
    boot_steps(g, 'B22')
    assert g.cli('booted', 'B22', sid='B22').returncode == 0
    assert 'boot_blocked' not in g.state('B22'), '`booted` ends the boot: the flag goes with it'
    g.said('session-start', 'B22', source='resume')
    assert g.state('B22')['cycle'] == 'booting'
    boot_misses = lambda: [m for m in g.named('B22', 'gate miss') if m['detail'].get('boot')]  # noqa: E731
    before = len(boot_misses())
    assert 'the boot is not done' in stop(g, 'B22'), 'the resumed boot is blocked once'
    assert len(boot_misses()) == before, 'a blocked stop logs no miss'
    assert stop(g, 'B22') == '' and len(boot_misses()) == before + 1


def test_a_stop_blocked_for_the_record_after_the_boots_block_logs_no_boot_miss(tmp_path: Path) -> None:
    """Item 128: the boot's let-through is logged only when nothing else blocks that stop."""
    g = gated(tmp_path)
    g.boot('B23')
    assert 'the boot is not done' in stop(g, 'B23')  # the boot's one block
    g.tool('B23', 'Write', file_path=str(g.proj / 'notes.md'))
    second = stop(g, 'B23')
    assert 'older than this turn' in second and 'the boot is not done' not in second
    assert not g.named('B23', 'gate miss'), 'a blocked stop logged a gate miss'
    assert stop(g, 'B23') == ''
    assert len([m for m in g.named('B23', 'gate miss') if m['detail'].get('boot')]) == 1


def test_check_says_a_boot_miss_as_one_not_as_a_record_miss(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B24')
    stop(g, 'B24')
    stop(g, 'B24')
    line = [x for x in g.cli('check', 'B24').stdout.splitlines() if 'gate refusals' in x]
    assert line and 'a turn let end during an open boot' in line[0] and 'older than its record' not in line[0]


def test_the_boot_reason_blocks_once_per_boot_then_the_let_throughs_are_logged(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B21')
    outs = [stop(g, 'B21') for _ in range(6)]
    assert 'the boot is not done' in outs[0] and 'said once for each reason' in outs[0]
    assert outs[1:] == [''] * 5, 'one block for the boot, then the turn ends'
    miss = g.named('B21', 'gate miss')
    assert len(miss) == 5 and all(m['detail']['gate'] == 1 and m['detail']['boot'] is True for m in miss)
    assert g.state('B21')['cycle'] == 'booting', 'only `booted` clears the boot'
    g.said('pre-compact', 'B21')
    g.said('session-start', 'B21', source='compact')  # a new boot: gate 1 may block it once more
    assert 'the boot is not done' in stop(g, 'B21') and stop(g, 'B21') == ''


def test_stops_without_the_flag_block_once_for_a_record_then_log_a_miss(g: G) -> None:
    """The gauge keeps the record a block was given for: with no `stop_hook_active` and no write of the state file,
    several stops in a row give one block, and the let-through after it is a miss that `check` shows."""
    working(g, 'T10')
    g.tool('T10', 'SendMessage', to='x', message='y')
    whys = [stop(g, 'T10') for _ in range(4)]
    assert whys[0] and whys[1:] == ['', '', '']
    assert [e['detail']['gate'] for e in g.named('T10', 'refused')] == [1]
    miss = g.named('T10', 'gate miss')
    assert len(miss) == 1 and miss[0]['detail'] == {'gate': 1, 'call': 'stop', 'record': 'a sent message',
                                                    'blocked': True}
    out = g.cli('check', 'T10').stdout
    assert 'a turn let end with its state file older than its record (a sent message), after its block (gate 1)' in out
    g.tool('T10', 'Agent', prompt='work')
    assert 'a spawn' in stop(g, 'T10'), 'a new record has its own block'


def test_a_stop_under_the_flag_with_a_record_never_blocked_is_a_miss(g: G) -> None:
    """Another stop hook kept the turn going: gate 1 does not block under the flag, and says so in the log."""
    working(g, 'T11')
    g.tool('T11', 'SendMessage', to='x', message='y')
    assert stop(g, 'T11', active=True) == ''
    assert g.named('T11', 'gate miss')[-1]['detail']['blocked'] is False and not g.named('T11', 'refused')


def test_a_state_file_written_after_the_record_lets_the_turn_end(g: G) -> None:
    working(g, 'T2')
    g.tool('T2', 'Agent', prompt='work')
    fresh(g)
    assert stop(g, 'T2') == ''
    assert not g.named('T2', 'refused')


@pytest.mark.parametrize('what,record', [('a spawn', True), ('a write of docs/x.md', True), ('the state file', False),
                                         ('outside the project', False), ('a read', False), ('a shell call', False)])
def test_which_calls_are_records(g: G, what: str, record: bool) -> None:
    working(g, 'T3')
    if what == 'a spawn':
        g.tool('T3', 'Agent', prompt='work')
    elif what.startswith('a write'):
        g.tool('T3', 'Edit', file_path=str(g.proj / 'docs' / 'x.md'))
    elif what == 'the state file':
        g.tool('T3', 'Write', file_path=str(g.sfile))
    elif what == 'outside the project':
        g.tool('T3', 'Write', file_path=str(g.tmp / 'scratch.md'))
    elif what == 'a read':
        g.tool('T3', 'Read', file_path=str(g.proj / 'docs' / 'x.md'))
    else:
        g.tool('T3', 'Bash', command='git commit -m x')
    why = stop(g, 'T3')
    assert bool(why) is record and (not record or what in why)


def test_without_a_state_file_the_stop_says_nothing(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {'hand_off_at': 60}, 'demo-cto': {'hand_off_at': 60}})
    working(g, 'T4')
    g.tool('T4', 'SendMessage', to='x', message='y')
    assert stop(g, 'T4') == ''
    assert 'record' not in g.state('T4')


def test_a_window_that_is_no_role_and_a_missing_state_file(g: G) -> None:
    assert stop(g, 'NOROLE') == ''
    working(g, 'T5')
    g.tool('T5', 'SendMessage', to='x', message='y')
    g.sfile.unlink()
    assert 'older than this turn' in stop(g, 'T5'), 'a missing state file is older than any record'


def test_while_booting_with_the_boot_gate_on_the_turn_waits_for_booted(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('T6')
    why = stop(g, 'T6')
    assert 'the boot is not done' in why and 'then run booted' in why
    assert stop(g, 'T6', active=True) == ''
    boot_steps(g, 'T6')
    assert g.cli('booted', 'T6', sid='T6').returncode == 0
    fresh(g)  # the check-in messages were records
    assert stop(g, 'T6') == ''


def test_with_the_boot_gate_off_a_booting_window_is_not_held_for_booted(g: G) -> None:
    g.boot('T7')
    assert stop(g, 'T7') == ''


def test_a_fault_in_gate_1_lets_the_turn_end_is_logged_and_said_once(g: G, monkeypatch: pytest.MonkeyPatch,
                                                                    capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'T8')
    g.tool('T8', 'SendMessage', to='x', message='y')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'gate1', boom)
    hook = {'session_id': 'T8', 'cwd': str(g.proj)}
    assert main_in(mod, monkeypatch, capsys, 'stop', hook) == (0, '', '')
    assert main_in(mod, monkeypatch, capsys, 'stop', hook) == (0, '', '')
    faults = g.named('T8', 'gate fault')
    assert len(faults) == 2 and faults[0]['detail']['gate'] == 1
    said = g.tool('T8', 'Read', file_path=str(g.sfile))
    assert said.count('gate 1 failed (RuntimeError: forced)') == 1 and 'Gate 1 let the call through' in said
    assert 'gate 1 failed' not in g.tool('T8', 'Read', file_path=str(g.sfile))


def test_a_crash_in_the_stop_hook_is_no_block(g: G, monkeypatch: pytest.MonkeyPatch,
                                              capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'T9')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'stop_hook', boom)
    code, out, _ = main_in(mod, monkeypatch, capsys, 'stop', {'session_id': 'T9', 'cwd': str(g.proj)})
    assert (code, out) == (0, '')
    assert 'RuntimeError: forced' in g.tool('T9', 'Read', file_path=str(g.sfile)), 'said by the next hook'


# ---- gate 2: the compaction, at the line only ----

def test_a_compaction_at_the_line_is_held_until_the_hand_over(g: G) -> None:
    at_the_line(g, 'C1')
    r = compact(g, 'C1', '--may-hold')
    assert r.returncode == 75 and r.stdout == '' and 'held for the hand-over (gate 2, hold 1 of 10)' in r.stderr
    assert g.state('C1')['cycle'] == 'at the line', 'a held try did not happen'
    assert [e['event'] for e in g.events('C1')[-3:]] == ['compaction', 'refused', 'no compaction']
    said = g.said('post-tool', 'C1', HAND + 10)
    assert 'held for your hand-over (gate 2, hold 1 of 10)' in said and 'handed-off C1' in said
    assert 'held for your hand-over' not in g.said('post-tool', 'C1', HAND + 20), 'said once for each hold'
    fresh(g)
    assert g.cli('handed-off', 'C1', sid='C1').returncode == 0
    r = compact(g, 'C1', '--may-hold')
    assert r.returncode == 0 and 'Keep the summary under 25 lines' in r.stdout, 'after the hand-over: the brief'


def test_the_holds_are_bounded_then_the_compaction_goes_through_as_a_miss(g: G) -> None:
    at_the_line(g, 'C2')
    for _ in range(10):
        assert compact(g, 'C2', '--may-hold').returncode == 75
    r = compact(g, 'C2', '--may-hold')
    assert r.returncode == 0 and r.stdout == ''
    miss = g.named('C2', 'gate miss')
    assert len(miss) == 1 and miss[0]['detail'] == {'gate': 2, 'call': 'compaction', 'holds': 10}
    assert g.state('C2')['cycle'] == 'compacting'
    out = g.cli('check', 'C2').stdout
    assert 'gate 2: 10' in out and 'a compaction let through after 10 holds (gate 2)' in out


def test_after_a_miss_the_holds_do_not_start_again_until_the_cycle_moves_on(g: G) -> None:
    """A let-through that did not compact leaves the count as it is: every later try of the cycle goes through and
    is logged. The count clears at the compaction's session-start."""
    at_the_line(g, 'C6')
    for _ in range(10):
        assert compact(g, 'C6', '--may-hold').returncode == 75
    for n in (1, 2, 3):
        r = compact(g, 'C6', '--may-hold')
        assert r.returncode == 0 and 'held for the hand-over' not in r.stderr
        assert len(g.named('C6', 'gate miss')) == n
        g.said('post-tool', 'C6', HAND + 10)  # the let-through did not compact: the cycle goes back
        assert g.state('C6')['cycle'] == 'at the line'
    assert compact(g, 'C6', '--may-hold').returncode == 0
    g.said('session-start', 'C6', source='compact')
    assert 'holds' not in g.state('C6'), 'the compaction moved the cycle on: the bound starts again'


@pytest.mark.parametrize('case', ['manual', 'idle', 'below the warning', 'no flag', 'no state file'])
def test_a_compaction_gate_2_does_not_hold(tmp_path: Path, case: str) -> None:
    g = G(tmp_path)
    if case == 'no state file':
        g.config({'demo-tl': {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew'}})
    if case == 'below the warning':
        working(g, 'C3')
    else:
        at_the_line(g, 'C3')
    if case == 'idle':
        st = g.state('C3')
        st['seen'] = {k: time.time() - 3600 for k in st['seen']}
        g.put('C3', st)
    r = compact(g, 'C3', *(() if case == 'no flag' else ('--may-hold',)), trigger='manual' if case == 'manual' else 'auto')
    assert r.returncode == 0 and r.stdout == '' and r.stderr == ''
    assert not g.named('C3', 'refused') and g.state('C3')['cycle'] == 'compacting'


def test_an_idle_compaction_logs_a_stale_state_file_and_the_reboot_says_so(g: G) -> None:
    working(g, 'C4')
    g.tool('C4', 'SendMessage', to='x', message='y')
    st = g.state('C4')
    st['seen'] = {k: time.time() - 3600 for k in st['seen']}
    g.put('C4', st)
    assert compact(g, 'C4', '--may-hold').returncode == 0
    assert g.named('C4', 'compaction')[-1]['detail']['state_file_stale'] is True
    said = g.said('session-start', 'C4', source='compact')
    assert 'An idle compaction found your state file older than your last records' in said
    fresh(g)
    g.tool('C4', 'Read', file_path=str(g.sfile))
    assert compact(g, 'C4').returncode == 0
    assert g.named('C4', 'compaction')[-1]['detail']['state_file_stale'] is False


def test_a_fault_in_gate_2_lets_the_compaction_through(g: G, monkeypatch: pytest.MonkeyPatch,
                                                       capsys: pytest.CaptureFixture[str]) -> None:
    at_the_line(g, 'C5')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'gate2', boom)
    hook = {'session_id': 'C5', 'cwd': str(g.proj), 'transcript_path': str(g.transcript), 'trigger': 'auto'}
    assert main_in(mod, monkeypatch, capsys, 'pre-compact', hook, '--may-hold') == (0, '', '')
    assert g.named('C5', 'gate fault')[-1]['detail']['gate'] == 2
    assert 'gate 2 failed (RuntimeError: forced)' in g.said('post-tool', 'C5', HAND + 5)


def test_the_pre_compact_entry_maps_only_the_hold_to_exit_2(tmp_path: Path) -> None:
    """The command the skill writes, exactly: exit 75 (the hold) becomes 2, the block; every other failure becomes 1,
    so only the gate holds a compaction. A stub stands in for the interpreter and exits with each code from 0 to 255:
    3 (an aborted interpreter), 120, 126, 127 and the signals' numbers among them. No real interpreter is aborted."""
    bash = shutil.which('bash')
    if not bash:
        pytest.skip('no bash on this machine')
    line = next(x.strip() for x in SKILL.read_text('utf-8').splitlines() if 'pre-compact --may-hold; c=$?' in x)
    stub = tmp_path / 'stub-python'
    stub.write_bytes(b'#!/bin/sh\nexit "$ROLEOPT_STUB_EXIT"\n')
    stub.chmod(0o755)
    cmd = line.replace('<PY>', stub.as_posix()).replace('<absolute path of roleopt_gauge.py>', '/x/roleopt_gauge.py')
    loop = f'for n in $(seq 0 255); do export ROLEOPT_STUB_EXIT=$n; ( {cmd} ); echo "$n $?"; done'
    r = subprocess.run([bash, '-c', loop], capture_output=True, text=True, timeout=300, check=False)
    got = dict(tuple(map(int, x.split())) for x in r.stdout.splitlines())
    assert got == {n: 0 if n == 0 else 2 if n == 75 else 1 for n in range(256)}, r.stderr
    # the real interpreter's own exits: 2 for a script it cannot open, and an interpreter that is not there
    py = Path(sys.executable).as_posix()
    real = line.replace('<PY>', py).replace('<absolute path of roleopt_gauge.py>', (tmp_path / 'nowhere.py').as_posix())
    assert subprocess.run([bash, '-c', real], capture_output=True, timeout=60, check=False).returncode == 1
    gone = line.replace('<PY>', (tmp_path / 'no-python').as_posix()).replace('<absolute path of roleopt_gauge.py>',
                                                                              '/x/roleopt_gauge.py')
    assert subprocess.run([bash, '-c', gone], capture_output=True, timeout=60, check=False).returncode == 1


# ---- gate 4: the spawn ----

def test_a_tl_spawns_nothing_from_the_warning_to_the_hand_over(g: G) -> None:
    working(g, 'S1')
    assert spawn(g, 'S1') == ''
    g.said('post-tool', 'S1', WARN + 1)
    why = spawn(g, 'S1')
    assert 'no spawn from the short-step line to the hand-over (gate 4)' in why and not PERCENT.search(why)
    assert g.named('S1', 'refused')[-1]['detail'] == {'gate': 4, 'call': 'Agent', 'why': [why.split('] ', 1)[1][:-1]]}
    g.said('post-tool', 'S1', HAND + 1)
    assert spawn(g, 'S1')
    fresh(g)
    assert g.cli('handed-off', 'S1', sid='S1').returncode == 0
    assert spawn(g, 'S1') == ''


def test_another_seat_spawns_only_with_a_state_file_newer_than_the_warning(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-cto': {'hand_off_at': 60, 'state_file': 'board/state/tl.md'}, 'demo-tl': {'hand_off_at': 60}})
    g.boot('S2', 'demo-cto')
    g.cli('booted', 'S2', sid='S2')
    g.said('post-tool', 'S2', WARN + 1)
    why = spawn(g, 'S2')
    assert 'no spawn while your state file board/state/tl.md is older than the short-step line (gate 4)' in why
    fresh(g)
    assert spawn(g, 'S2') == ''


def test_no_spawn_while_booting_with_the_boot_gate_on(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('S3')
    assert 'no spawn while booting (gate 4)' in spawn(g, 'S3')
    boot_steps(g, 'S3')
    assert g.cli('booted', 'S3', sid='S3').returncode == 0
    assert spawn(g, 'S3') == ''


def test_with_the_boot_gate_off_a_booting_window_with_a_state_file_spawns(g: G) -> None:
    """The boot hold is the boot gate's alone: a role with a state file but no boot gate spawns while booting."""
    g.boot('S8')
    assert g.state('S8')['cycle'] == 'booting'
    assert spawn(g, 'S8') == ''
    assert not g.named('S8', 'refused')


def test_a_role_with_no_gate_and_other_tools_and_sub_agents_are_never_refused(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {'hand_off_at': 60}, 'demo-cto': {'hand_off_at': 60}})
    warned(g, 'S4')
    before = g.state('S4')
    assert spawn(g, 'S4') == ''
    assert g.state('S4') == before, 'a role with no gate: its state is not touched'
    g2 = G(tmp_path / 'b')
    warned(g2, 'S5')
    assert denied(call(g2, 'pre-tool', 'S5', tool_name='Bash', tool_input={'command': 'x'})) == ''
    assert denied(call(g2, 'pre-tool', 'S5', tool_name='Agent', tool_input={}, agent_id='a1')) == ''
    assert spawn(g2, 'NOROLE') == ''


def test_a_fault_in_gate_4_lets_the_spawn_run(g: G, monkeypatch: pytest.MonkeyPatch,
                                              capsys: pytest.CaptureFixture[str]) -> None:
    warned(g, 'S6')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'gate4', boom)
    hook = {'session_id': 'S6', 'cwd': str(g.proj), 'tool_name': 'Agent', 'tool_input': {}}
    assert main_in(mod, monkeypatch, capsys, 'pre-tool', hook) == (0, '', '')
    assert g.named('S6', 'gate fault')[-1]['detail']['gate'] == 4
    assert 'gate 4 failed (RuntimeError: forced)' in g.said('post-tool', 'S6', WARN + 2)


def test_a_crash_in_the_pre_tool_hook_is_no_refusal(g: G, monkeypatch: pytest.MonkeyPatch,
                                                    capsys: pytest.CaptureFixture[str]) -> None:
    warned(g, 'S7')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'pre_tool_hook', boom)
    hook = {'session_id': 'S7', 'cwd': str(g.proj), 'tool_name': 'Agent', 'tool_input': {}}
    assert main_in(mod, monkeypatch, capsys, 'pre-tool', hook)[:2] == (0, '')


# ---- gate 5: the big read ----

def big(g: G, lines: int = 200, width: int = 60) -> Path:
    p = g.proj / 'docs' / 'big.md'
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b''.join(f'{i:05d} '.encode().ljust(width - 1, b'y') + b'\n' for i in range(lines)))
    return p


def test_past_the_warning_a_read_larger_than_the_room_is_refused(g: G) -> None:
    warned(g, 'R1', HAND - 1000)  # 1000 tokens of room before the hand-over line
    p = big(g)  # 12,000 bytes and 200 lines: about 6600 tokens
    why = read(g, 'R1', p)
    assert 'this read is refused (gate 5): it adds more than the 1000 tokens of room left before the hand-over line' in why
    assert 'Read it in parts' in why and not PERCENT.search(why)
    assert g.named('R1', 'refused')[-1]['detail']['gate'] == 5
    assert read(g, 'R1', p, offset=10, limit=20) == '', '20 lines: about 660 tokens'
    assert read(g, 'R1', p, offset=150, limit=60), 'the range is read from its offset'
    g.write_state(state_text(200))  # 12,000 bytes: past the room, as any other file would be
    assert read(g, 'R1', g.sfile) == '', 'the state file is never refused'
    assert read(g, 'R1', g.proj / 'missing.md') == ''
    png = p.with_suffix('.png')
    png.write_bytes(p.read_bytes())
    assert read(g, 'R1', png) == '', 'not text: not sized'


@pytest.mark.parametrize('state', ['working', 'at the line', 'handed off'])
def test_a_big_read_outside_the_warned_state_is_not_refused(g: G, state: str) -> None:
    if state == 'working':
        working(g, 'R2')
    else:
        at_the_line(g, 'R2')
    if state == 'handed off':
        fresh(g)
        assert g.cli('handed-off', 'R2', sid='R2').returncode == 0
    assert read(g, 'R2', big(g, 5000)) == ''


def test_a_fault_in_gate_5_lets_the_read_run(g: G, monkeypatch: pytest.MonkeyPatch,
                                             capsys: pytest.CaptureFixture[str]) -> None:
    warned(g, 'R3', HAND - 1000)
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'read_tokens', boom)
    hook = {'session_id': 'R3', 'cwd': str(g.proj), 'tool_name': 'Read', 'tool_input': {'file_path': str(big(g))}}
    assert main_in(mod, monkeypatch, capsys, 'pre-tool', hook) == (0, '', '')
    assert g.named('R3', 'gate fault')[-1]['detail']['gate'] == 5


def test_read_tokens_counts_the_lines_asked_and_stops_early(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    spec = importlib.util.spec_from_file_location('roleopt_gauge_rt', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    p = tmp_path / 'f.txt'
    p.write_bytes(b'abcdefghi\n' * 3000)  # 10 bytes a line, sized with 6 more for the line's number
    assert mod.read_tokens(str(p), None, None, 10**9) == 2000 * 16 // 2, 'the tool reads 2000 lines by default'
    assert mod.read_tokens(str(p), 2991, 50, 10**9) == 10 * 16 // 2, 'from its offset to the end'
    assert mod.read_tokens(str(p), 1, 5, 10**9) == 5 * 16 // 2
    assert mod.read_tokens(str(p), None, None, 30) <= 40, 'counting stops once past the room'
    one = tmp_path / 'one.txt'
    one.write_bytes(b'x' * (3 << 20))  # one line of 3 MiB: read in pieces
    assert mod.read_tokens(str(one), None, None, 10**9) == ((3 << 20) + 3 * 6) // 2
    monkeypatch.setattr(mod, 'READ_SCAN_MAX', 1000)
    assert mod.read_tokens(str(p), 2000, 10, 10**9) is None, 'past the scan cap: not sized'


# ---- the step limit, measured after the fact ----

def test_a_step_over_the_limit_past_the_warning_is_logged_and_said_once(g: G) -> None:
    working(g, 'P1')
    assert 'step' not in g.said('post-tool', 'P1', WARN - 10_000), 'before the line the step is not judged'
    said = g.said('post-tool', 'P1', WARN + 40_000)
    assert 'over the step limit' not in said, 'a step begun before the line is measured from the line'
    said = g.said('post-tool', 'P1', WARN + 49_000)
    assert 'over the step limit' not in said
    said = g.said('post-tool', 'P1', WARN + 51_000)
    assert 'this step has added' in said and 'over the step limit (50000 tokens) past the short-step line' in said
    assert not PERCENT.search(said)
    assert 'this step has added' not in g.said('post-tool', 'P1', WARN + 60_000), 'said once for the step'
    over = g.named('P1', 'step over')
    assert len(over) == 1 and over[0]['detail']['limit'] == 50_000 and over[0]['detail']['added'] > 50_000
    g.tool('P1', 'SendMessage', used=WARN + 61_000, to='x', message='record')
    assert 'this step has added' not in g.said('post-tool', 'P1', WARN + 100_000), 'a record starts a new step'
    assert 'this step has added' in g.said('post-tool', 'P1', WARN + 112_000)
    out = g.cli('check', 'P1').stdout
    assert 'FAILED: 2 steps over the step limit (50000 tokens), the largest' in out


def test_a_commit_seen_after_a_shell_call_is_a_record(g: G) -> None:
    working(g, 'P2')
    g.said('post-tool', 'P2', WARN + 1)
    g.said('post-tool', 'P2', WARN + 40_000)
    fresh(g)  # writes and commits: the git logs move
    g.tool('P2', 'Bash', used=WARN + 41_000, command='anything')
    assert 'this step has added' not in g.said('post-tool', 'P2', WARN + 80_000)
    out = g.cli('check', 'P2').stdout
    assert 'kept: no step over the step limit past the short-step line' in out


def test_the_step_limit_is_not_measured_without_a_state_file(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {'hand_off_at': 60}})
    working(g, 'P3')
    g.said('post-tool', 'P3', WARN + 1)
    assert 'this step has added' not in g.said('post-tool', 'P3', WARN + 80_000)
    assert not g.named('P3', 'step over')
    assert 'off: no state file for this role' in g.cli('check', 'P3').stdout


def test_check_says_the_step_limit_is_not_reached_before_the_warning(g: G) -> None:
    working(g, 'P4')
    assert 'not reached: it is measured past the short-step line' in g.cli('check', 'P4').stdout


def test_a_fault_in_the_measure_lets_the_hook_go_on(g: G, monkeypatch: pytest.MonkeyPatch,
                                                    capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'P5')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'step_measure', boom)
    monkeypatch.setattr(mod, 'note_record', boom)
    g.transcript.write_text(asst(WARN + 1) + '\n', 'utf-8')
    hook = {'session_id': 'P5', 'cwd': str(g.proj), 'transcript_path': str(g.transcript), 'tool_name': 'Read'}
    code, out, _ = main_in(mod, monkeypatch, capsys, 'post-tool', hook)
    text = json.loads(out)['hookSpecificOutput']['additionalContext']
    assert code == 0 and 'Start no long step' in text and 'gate 1 failed' in text and 'gate 5 failed' in text
    assert g.state('P5')['cycle'] == 'warned'


# ---- the printed names ----

def test_no_printed_line_names_a_percent(tmp_path: Path) -> None:
    g = G(tmp_path, hand_off_at=60)
    g.profile.parent.mkdir(parents=True)
    g.profile.write_text('# Local\n\n## Values the tools read\n\n```json\n{"seats": {"tl": {"context_window": 300000}}}\n'
                         '```\n', 'utf-8')
    outs = [g.said('prompt', 'N1', 10_000, prompt='/demo-tl')]
    outs += [g.said('post-tool', 'N1', u) for u in (50_000, 120_000, 180_000, 190_000)]
    outs += [stop(g, 'N1'), spawn(g, 'N1')]
    fresh(g)
    outs.append(g.cli('handed-off', 'N1', sid='N1').stdout)
    outs.append(g.said('post-tool', 'N1', 298_000))  # the first reading after handed-off: the baseline
    outs.append(g.said('post-tool', 'N1', 299_000))  # a later, larger one with no compaction: the alarm
    outs.append(g.said('session-start', 'N1', source='compact'))
    outs.append(g.cli('check', 'N1').stdout)
    text = '\n'.join(outs)
    assert 'below the floor' in text and 'the boot load' in text and 'the hand-over room' in text
    assert 'past the compaction point' in text and 'past the hand-over line' in text
    assert not PERCENT.search(text), PERCENT.search(text)


# ---- the registration: /compaction-roleopt's entries and `hooks` ----

SHELL_ENTRY = ('PreToolUse', 'Bash|PowerShell', 'pre-tool')  # gate 1's shell commits (ruling /cto/84)


def skill_text_entries() -> list[tuple[str, str, str]]:
    """The (event, matcher, mode) entries the skill's text lists."""
    text = ' '.join(SKILL.read_text('utf-8').split())
    return re.findall(r'`(\w+)`, (?:matcher `([^`]+)`, )?mode `([a-z -]+?)(?: --may-hold)?`', text)


def skill_settings(gauge: str = '/x/roleopt_gauge.py', shell: bool = True) -> dict[str, Any]:
    """The entries as the skill's text writes them; with shell=False, the shell entry left out (a project set up
    before gate 1 saw shell commits)."""
    plain = next(x.strip() for x in SKILL.read_text('utf-8').splitlines() if x.strip().endswith('<mode> || exit 1'))
    hold = next(x.strip() for x in SKILL.read_text('utf-8').splitlines() if 'pre-compact --may-hold; c=$?' in x)
    entries = skill_text_entries()
    assert len(entries) == 8 and SHELL_ENTRY in entries, entries
    if not shell:
        entries = [e for e in entries if e != SHELL_ENTRY]
    hooks: dict[str, list[Any]] = {}
    for event, matcher, mode in entries:
        cmd = (hold if mode == 'pre-compact' else plain.replace('<mode>', mode))
        cmd = cmd.replace('<absolute path of roleopt_gauge.py>', gauge)
        grp = {'hooks': [{'type': 'command', 'shell': 'bash', 'timeout': 15, 'command': cmd}]}
        hooks.setdefault(event, []).append({**grp, **({'matcher': matcher} if matcher else {})})
    return {'hooks': hooks}


def hooks(g: G, settings: dict[str, Any]) -> subprocess.CompletedProcess[str]:
    (g.proj / '.claude' / 'settings.local.json').write_text(json.dumps(settings), 'utf-8')
    return g.cli('hooks', str(g.proj))


def test_the_eight_entries_pass_the_verify(g: G) -> None:
    r = hooks(g, skill_settings())
    assert r.returncode == 0 and r.stdout.strip().endswith('roleopt hooks: all present'), r.stdout
    names = [x.split()[0] for x in r.stdout.splitlines() if x.startswith('  ')]
    assert names == ['UserPromptSubmit', 'PostToolUse', 'PreCompact', 'SessionStart', 'Stop'] + ['PreToolUse'] * 3
    assert 'matcher Bash|PowerShell' in r.stdout


def test_a_project_without_the_shell_entry_is_told_it_is_missing(g: G) -> None:
    """A project set up before gate 1 saw shell commits: its seven entries leave the shell entry to fix."""
    r = hooks(g, skill_settings(shell=False))
    bad = [x for x in r.stdout.splitlines() if x.startswith('  ') and not x.rstrip().endswith('present')]
    assert r.returncode == 1 and len(bad) == 1, r.stdout
    assert bad[0].split()[:3] == ['PreToolUse', 'matcher', 'Bash|PowerShell'] and bad[0].rstrip().endswith('missing')
    assert r.stdout.splitlines()[-1] == 'roleopt hooks: 1 entry to fix'


def test_a_shell_entry_on_one_tool_only_is_not_enough(g: G) -> None:
    """The matcher must name both shells: a Bash-only entry leaves a PowerShell commit unseen."""
    s = skill_settings()
    next(e for e in s['hooks']['PreToolUse'] if e.get('matcher') == 'Bash|PowerShell')['matcher'] = 'Bash'
    r = hooks(g, s)
    assert r.returncode == 1 and 'roleopt hooks: 1 entry to fix' in r.stdout, r.stdout


def test_the_skills_text_and_the_shell_entry() -> None:
    """The skill's text lists the eight entries /compaction-roleopt writes, the shell entry among them, and its
    verify step expects eight."""
    entries = skill_text_entries()
    assert len(entries) == 8 and SHELL_ENTRY in entries, entries
    text = ' '.join(SKILL.read_text('utf-8').split())
    assert 'Add eight hook entries' in text and 'it lists the eight entries' in text


@pytest.mark.parametrize('fault,want', [
    ('no stop', 'missing'), ('every tool', 'runs on every tool: set its matcher to Agent'),
    ('async', 'async: it must run synchronously'), ('old pre-compact', 'it cannot hold a compaction (gate 2 is off)'),
    ('old exit map', 'it cannot hold a compaction (gate 2 is off)'), ('before phase 2', 'missing')])
def test_the_verify_names_each_wrong_entry(g: G, fault: str, want: str) -> None:
    s = skill_settings()
    h = s['hooks']
    if fault == 'no stop':
        del h['Stop']
    elif fault == 'every tool':
        h['PreToolUse'][0]['matcher'] = '*'
    elif fault == 'async':
        h['PostToolUse'][0]['hooks'][0]['async'] = True
    elif fault == 'old pre-compact':
        c = h['PreCompact'][0]['hooks'][0]
        c['command'] = c['command'].split(' pre-compact')[0] + ' pre-compact || exit 1'
    elif fault == 'old exit map':  # an entry that maps another number than the gauge's hold: it never holds
        c = h['PreCompact'][0]['hooks'][0]
        c['command'] = c['command'].replace('-eq 75 ]', '-eq 3 ]')
    else:  # a project set up before: its four entries, as they were
        for k in ('Stop', 'PreToolUse'):
            del h[k]
        c = h['PreCompact'][0]['hooks'][0]
        c['command'] = c['command'].split(' pre-compact')[0] + ' pre-compact || exit 1'
    r = hooks(g, s)
    assert r.returncode == 1 and any(x.rstrip().endswith(want) or want in x for x in r.stdout.splitlines()), r.stdout
    assert 'to fix' in r.stdout.splitlines()[-1]


def test_the_verify_with_no_settings_says_every_entry_missing(g: G) -> None:
    r = g.cli('hooks', str(g.proj))
    assert r.returncode == 1 and r.stdout.count(' missing') == 8 and 'roleopt hooks: 8 entries to fix' in r.stdout


# ---- the phase 1 review's items that touch these gates ----

def test_handed_off_after_a_compaction_try_logs_the_return_first(g: G) -> None:
    """A compaction try (let through, or by an entry that cannot hold) with no post-tool hook before `handed-off`:
    the try did not happen, and the log says so before the hand-over, with no `unexpected`."""
    at_the_line(g, 'H1')
    assert compact(g, 'H1').returncode == 0 and g.state('H1')['cycle'] == 'compacting'
    fresh(g)
    assert g.cli('handed-off', 'H1', sid='H1').returncode == 0
    evs = g.events('H1')
    assert [(e['event'], e['from'], e['to']) for e in evs[-2:]] == [
        ('no compaction', 'compacting', 'at the line'), ('handed-off', 'at the line', 'handed off')]
    assert evs[-2]['detail'] == {'by': 'handed-off'}
    assert not g.named('H1', 'unexpected')


def test_a_booting_window_whose_log_cannot_be_written_is_not_held(tmp_path: Path) -> None:
    """Gates 1 and 4 read the boot's checks from the event log: a log that cannot be written is their fault, and
    the turn ends and the spawn runs."""
    g = gated(tmp_path)
    g.boot('L1')
    log = g.states / 'L1.events.jsonl'
    log.unlink()
    log.mkdir()  # a folder where the log should be: it cannot be written
    assert spawn(g, 'L1') == ''
    assert stop(g, 'L1') == ''
    pending = ' '.join(g.state('L1').get('pending', []))
    assert 'gate 4 failed' in pending and 'gate 1 failed' in pending


def boot_misses(g: Any, sid: str) -> list[Any]:
    return [m for m in g.named(sid, 'gate miss') if m['detail'].get('boot')]


def test_a_second_boot_by_compaction_with_the_record_already_blocked_logs_no_record_miss(tmp_path: Path) -> None:
    """Item 128: the stop that the boot blocks lets nothing through, so the record's miss waits behind `if not why`.
    The second boot here is a compaction with no boot steps: the record that blocked once is still older than the
    turn, and the stop says only that the boot is not done."""
    g = gated(tmp_path)
    g.boot('B21')
    g.tool('B21', 'Write', file_path=str(g.proj / 'notes.md'))
    first = stop(g, 'B21')
    assert 'the boot is not done' in first and 'older than this turn' in first
    g.said('pre-compact', 'B21')
    g.said('session-start', 'B21', source='compact')
    again = stop(g, 'B21')
    assert 'the boot is not done' in again and 'older than this turn' not in again
    assert not g.named('B21', 'gate miss'), 'the record was not let through: the boot blocked this stop'


def test_a_resume_during_an_open_boot_blocks_the_stop_again(tmp_path: Path) -> None:
    """Item 128: a resume starts a boot, so it clears `boot_blocked`: the stop after it is blocked for the boot
    with no miss logged, and the next stop lets the turn end with one boot miss."""
    g = gated(tmp_path)
    g.boot('B22')
    assert 'the boot is not done' in stop(g, 'B22')
    g.said('session-start', 'B22', source='resume')
    assert g.state('B22')['cycle'] == 'booting'
    assert 'the boot is not done' in stop(g, 'B22')
    assert not boot_misses(g, 'B22')
    assert stop(g, 'B22') == '' and len(boot_misses(g, 'B22')) == 1


# ---- finding 7: a boot that never ends with `booted` is still held at the lines ----

def booting_past(tmp_path: Path, sid: str, used: int = WARN + 10) -> G:
    g = gated(tmp_path)
    g.boot(sid)
    g.said('post-tool', sid, used)
    assert g.state(sid)['cycle'] == 'booting'
    return g


def test_past_the_line_while_booting_the_compaction_is_held_and_bounded(tmp_path: Path) -> None:
    g = booting_past(tmp_path, 'F1', HAND + 10)
    r = compact(g, 'F1', '--may-hold')
    assert r.returncode == 75 and 'held for the hand-over' in r.stderr
    assert g.state('F1')['cycle'] == 'booting', 'only `booted` ends the boot'
    assert [compact(g, 'F1', '--may-hold').returncode for _ in range(9)] == [75] * 9
    assert compact(g, 'F1', '--may-hold').returncode == 0, 'the bound stands: no window can be locked'
    assert g.named('F1', 'gate miss')[-1]['detail']['gate'] == 2
    assert not g.named('F1', 'unexpected')
    g.said('post-tool', 'F1', HAND + 20)  # a tool call: that compaction did not happen, the boot goes on
    assert g.cli('booted', 'F1', sid='F1').returncode == 1, 'gate 6 still refuses a boot with checks missing'


def test_while_booting_below_the_line_the_compaction_is_not_held(tmp_path: Path) -> None:
    g = booting_past(tmp_path, 'F2', 90_000)
    assert compact(g, 'F2', '--may-hold').returncode == 0


def test_a_resume_of_a_warned_window_is_held_before_its_first_reading(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('F3')
    boot_steps(g, 'F3')
    assert g.cli('booted', 'F3', sid='F3').returncode == 0
    g.said('post-tool', 'F3', WARN + 10)
    g.said('session-start', 'F3', source='resume')
    assert compact(g, 'F3', '--may-hold').returncode == 75


def test_past_the_line_while_booting_gate_4_holds_a_tl_without_the_event_log(tmp_path: Path) -> None:
    g = booting_past(tmp_path, 'F4')
    assert 'drain your sub-agents' in spawn(g, 'F4')
    (g.states / 'F4.events.jsonl').unlink()  # gate 4's boot rule cannot answer and lets through; the drain stands
    assert 'drain your sub-agents' in spawn(g, 'F4')


def test_past_the_warning_while_booting_gate_5_refuses_a_big_read_but_no_boot_read(tmp_path: Path) -> None:
    g = booting_past(tmp_path, 'F5', HAND - 1000)
    p = big(g)
    assert 'this read is refused (gate 5)' in read(g, 'F5', p)
    g.profile.write_bytes(p.read_bytes())
    assert read(g, 'F5', g.profile) == '' and read(g, 'F5', g.sfile) == ''


def test_a_hand_over_from_a_boot_past_the_line_is_no_unexpected_change(tmp_path: Path) -> None:
    g = booting_past(tmp_path, 'F6')
    fresh(g)
    r = g.cli('handed-off', 'F6', sid='F6')
    assert r.returncode == 0, r.stderr
    assert g.state('F6')['cycle'] == 'handed off' and not g.named('F6', 'unexpected')
    assert 'boot_line' not in g.state('F6')


# ---- finding 8: a state write that fails is said, and no log line claims what the state did not take ----

def held_state(mod: ModuleType, monkeypatch: pytest.MonkeyPatch, sid: str) -> None:
    """Every replace of the session's state file is refused, as while a reader holds it on Windows."""
    real = os.replace

    def replace(src: str, dst: str) -> None:
        if os.path.basename(dst) == f'{sid}.json':
            raise PermissionError('held')
        real(src, dst)

    monkeypatch.setattr(mod.os, 'replace', replace)


def log_bytes(g: G, sid: str) -> bytes:
    return (g.states / f'{sid}.events.jsonl').read_bytes()


def test_write_json_raises_after_its_tries_and_leaves_no_temporary_file(g: G, monkeypatch: pytest.MonkeyPatch,
                                                                       tmp_path: Path) -> None:
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'x')
    with pytest.raises(PermissionError):
        mod.write_json(str(tmp_path / 'x.json'), {'a': 1})
    assert not list(tmp_path.glob('x.json*'))


@pytest.mark.parametrize('command', ['booted', 'handed-off'])
def test_a_command_whose_state_write_fails_exits_nonzero_and_logs_nothing(
        g: G, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str) -> None:
    g.boot('E1')
    if command == 'handed-off':
        assert g.cli('booted', 'E1', sid='E1').returncode == 0
    before = log_bytes(g, 'E1')
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'E1')
    monkeypatch.setenv('CLAUDE_CODE_SESSION_ID', 'E1')
    assert mod.main(['gauge', command, 'E1']) == 1
    out = capsys.readouterr()
    assert 'PermissionError' in out.err and 'marked' not in out.out
    assert log_bytes(g, 'E1') == before


@pytest.mark.skipif(sys.platform != 'win32', reason='only Windows refuses to replace a file that is held open')
def test_booted_on_a_state_file_held_open_exits_nonzero_and_logs_nothing(g: G) -> None:
    g.boot('E2')
    before = log_bytes(g, 'E2')
    with open(g.states / 'E2.json', 'rb'):
        r = g.cli('booted', 'E2', sid='E2')
    assert r.returncode == 1 and 'PermissionError' in r.stderr
    assert log_bytes(g, 'E2') == before and not list(g.states.glob('*.tmp'))


def test_a_stop_hook_that_cannot_save_lets_the_turn_end_and_the_next_hook_says_it(
        g: G, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'E3')
    g.tool('E3', 'SendMessage', to='x', message='y')
    before = log_bytes(g, 'E3')
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'E3')
    assert main_in(mod, monkeypatch, capsys, 'stop', {'session_id': 'E3', 'cwd': str(g.proj)}) == (0, '', '')
    assert log_bytes(g, 'E3') == before
    monkeypatch.undo()
    assert 'context monitoring failed: PermissionError' in g.said('post-tool', 'E3', 90_000)
    assert 'PermissionError' not in g.said('post-tool', 'E3', 90_000)


def test_a_compaction_the_state_cannot_count_is_not_held(g: G, monkeypatch: pytest.MonkeyPatch,
                                                         capsys: pytest.CaptureFixture[str]) -> None:
    warned(g, 'E4')
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'E4')
    hook = {'session_id': 'E4', 'cwd': str(g.proj), 'transcript_path': str(g.transcript), 'trigger': 'auto'}
    assert main_in(mod, monkeypatch, capsys, 'pre-compact', hook, '--may-hold') == (0, '', '')
    assert not g.named('E4', 'refused') and not g.named('E4', 'compaction')
    assert (g.states / 'E4.json.say').is_file()


@pytest.mark.parametrize('source', ['compact', 'resume'])
def test_the_order_to_boot_survives_a_state_that_cannot_be_saved(
        g: G, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], source: str) -> None:
    working(g, 'E5')
    before = log_bytes(g, 'E5')
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'E5')
    hook = {'session_id': 'E5', 'cwd': str(g.proj), 'transcript_path': str(g.transcript), 'source': source}
    code, out, _ = main_in(mod, monkeypatch, capsys, 'session-start', hook)
    assert code == 0 and 'boot again in place now' in out and 'state file could not be written' in out
    assert log_bytes(g, 'E5') == before


def test_a_refusal_the_state_cannot_keep_is_not_made(g: G, monkeypatch: pytest.MonkeyPatch,
                                                     capsys: pytest.CaptureFixture[str]) -> None:
    warned(g, 'E6')
    before = log_bytes(g, 'E6')
    mod = load(monkeypatch, g)
    held_state(mod, monkeypatch, 'E6')
    hook = {'session_id': 'E6', 'cwd': str(g.proj), 'tool_name': 'Agent', 'tool_input': {}}
    assert main_in(mod, monkeypatch, capsys, 'pre-tool', hook) == (0, '', '')
    assert log_bytes(g, 'E6') == before


# ---- finding 9: a state file that cannot be read is not taken for a missing one ----

def truncated(g: G, sid: str) -> bytes:
    working(g, sid)
    p = g.states / f'{sid}.json'
    bad = p.read_bytes()[:40]
    p.write_bytes(bad)
    return bad


def test_a_truncated_state_file_is_said_once_named_by_status_and_not_overwritten(g: G) -> None:
    bad = truncated(g, 'U1')
    p = g.states / 'U1.json'
    assert stop(g, 'U1') == '' and spawn(g, 'U1') == '' and compact(g, 'U1', '--may-hold').returncode == 0
    assert p.read_bytes() == bad and not (g.states / 'U1.json.said').exists(), 'no line yet, so nothing marked said'
    out = g.said('post-tool', 'U1', 90_000)
    assert 'context monitoring failed' in out and 'cannot be read' in out
    assert g.said('post-tool', 'U1', 90_000) == ''
    r = g.cli('status', 'U1', sid='U1')
    assert r.returncode == 1 and 'cannot be read' in r.stdout and 'U1.json' in r.stdout
    for command in ('booted', 'handed-off'):
        r = g.cli(command, 'U1', sid='U1')
        assert r.returncode == 1 and 'cannot be read' in r.stderr
    assert p.read_bytes() == bad
    assert 'cannot be read' in g.said('session-start', 'U1', source='compact'), 'a new context hears it again'
    assert p.read_bytes() == bad


def test_a_typed_role_command_keeps_the_unreadable_file_aside_and_watches_again(g: G) -> None:
    bad = truncated(g, 'U2')
    out = g.said('prompt', 'U2', prompt='/demo-tl')
    assert 'cannot be read' in out and 'kept as' in out
    assert (g.states / 'U2.json.unreadable').read_bytes() == bad
    assert g.state('U2')['role'] == 'demo-tl' and g.state('U2')['cycle'] == 'booting'


def test_a_missing_state_file_is_as_before(g: G) -> None:
    working(g, 'U3')
    (g.states / 'U3.json').unlink()
    assert g.said('post-tool', 'U3', 90_000) == '' and stop(g, 'U3') == ''
    out = g.said('prompt', 'U3', prompt='/demo-tl')
    assert 'cannot be read' not in out and g.state('U3')['role'] == 'demo-tl'
    assert not list(g.states.glob('U3.json.*'))
