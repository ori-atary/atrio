"""A state file that cannot be written, or not at one write of a run (brief atrio-20261219-1, Lane Gauge272, fix round).

Each run is the gauge's own file started as the harness or the role's shell starts it, through a small driver that
refuses the chosen writes of the session's state file, as a reader holding it does on Windows. `fail` is 'all', or
the numbers of the run's state writes that fail ('2', '3,4').

    <full-path python> -m pytest test_roleopt_state_writes.py -q
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

from test_roleopt_gates import (G, HAND, SCRIPT, WARN, asst, at_the_line, boot_steps, fresh, g, gated,  # noqa: F401
                                state_text)
from test_roleopt_gates_phase2 import big, blocked, compact, denied, spawn, stop, truncated, warned, working

DRIVER = '''
import os, runpy, sys, time
fail, name, script = sys.argv[1:4]
sys.argv = sys.argv[3:]
real, at = os.replace, {'write': 0, 'tries': 0}
def replace(src, dst):
    if name not in (os.path.basename(src), os.path.basename(dst)):
        return real(src, dst)
    if not at['tries']:
        at['write'] += 1
    if fail == 'all' or str(at['write']) in fail.split(','):
        at['tries'] = (at['tries'] + 1) % 10  # the gauge tries one write ten times
        raise PermissionError('held')
    return real(src, dst)
os.replace, time.sleep = replace, lambda s: None
runpy.run_path(script, run_name='__main__')
'''
BOTH = pytest.mark.parametrize('fail', ['all', '2'])


def run(g: G, fail: str, mode: str, sid: str, *flags: str, used: int | None = None,
        **more: Any) -> subprocess.CompletedProcess[str]:
    """One hook run, or one command of the role's shell, with the chosen state writes refused."""
    driver = g.tmp / 'driver.py'
    driver.write_text(DRIVER, 'utf-8')
    if used is not None:
        g.transcript.write_text(asst(used) + '\n', 'utf-8')
    command = mode in ('booted', 'handed-off')
    hook = {'session_id': sid, 'transcript_path': str(g.transcript), 'cwd': str(g.proj), **more}
    args = [sys.executable, str(driver), fail, f'{sid}.json', SCRIPT, mode, *([sid] if command else flags)]
    env = {**g.env, **({'CLAUDE_CODE_SESSION_ID': sid} if command else {})}
    return subprocess.run(args, input=json.dumps(hook), capture_output=True, text=True, encoding='utf-8', env=env,
                          timeout=60, check=False)


def text(r: subprocess.CompletedProcess[str]) -> str:
    assert r.returncode == 0, r.stderr
    return str(json.loads(r.stdout)['hookSpecificOutput']['additionalContext']) if r.stdout else ''


def failing_stop(g: G, fail: str, sid: str) -> str:
    return blocked(run(g, fail, 'stop', sid))


def failing_spawn(g: G, fail: str, sid: str) -> str:
    return denied(run(g, fail, 'pre-tool', sid, tool_name='Agent', tool_input={'prompt': 'x'}))


def failing_read(g: G, fail: str, sid: str, path: Path, **ti: Any) -> str:
    return denied(run(g, fail, 'pre-tool', sid, tool_name='Read', tool_input={'file_path': str(path), **ti}))


def tries(g: G, fail: str, sid: str, n: int) -> list[int]:
    return [run(g, fail, 'pre-compact', sid, '--may-hold', trigger='auto').returncode for _ in range(n)]


def events(g: G, sid: str) -> list[str]:
    return [str(e['event']) for e in g.events(sid)]


# ---- item 4: `handed-off` marks all or nothing ----

def test_a_hand_over_that_exits_nonzero_has_marked_nothing(g: G) -> None:
    at_the_line(g, 'A1')
    assert compact(g, 'A1', '--may-hold').returncode == 75
    assert compact(g, 'A1').returncode == 0  # a try with no tool call since: handed-off puts the state back first
    fresh(g)
    r = run(g, '2', 'handed-off', 'A1')
    st = g.state('A1')
    assert r.returncode == 1 and 'marked' not in r.stdout
    assert not st.get('handed_off') and 'handed_off_at' not in st and st['holds'] == 1, 'no part of the mark'
    assert st['cycle'] == 'at the line' and 'handed-off' not in events(g, 'A1')
    assert compact(g, 'A1', '--may-hold').returncode == 75, 'gate 2 still holds for the hand-over'
    assert run(g, '', 'handed-off', 'A1').returncode == 0 and g.state('A1')['cycle'] == 'handed off'


def test_a_hand_over_that_is_marked_and_logged_exits_zero(g: G) -> None:
    at_the_line(g, 'A2')
    fresh(g)
    r = run(g, '2', 'handed-off', 'A2')
    assert r.returncode == 0 and 'marked handed off' in r.stdout and 'is saved and stands' in r.stderr
    assert g.state('A2')['handed_off'] is True and events(g, 'A2')[-1] == 'handed-off'


@pytest.mark.parametrize('command', ['booted', 'handed-off'])
def test_a_command_says_to_run_it_again(g: G, command: str) -> None:
    g.boot('A3')
    r = run(g, 'all', command, 'A3')
    assert r.returncode == 1 and 'PermissionError' in r.stderr and 'run it again' in r.stderr
    assert not g.state('A3').get('handed_off') and g.state('A3')['cycle'] == 'booting'


@pytest.mark.parametrize('command', ['booted', 'handed-off'])
def test_a_command_refused_by_its_gate_says_why_when_nothing_can_be_saved(tmp_path: Path, command: str) -> None:
    g = gated(tmp_path)
    g.boot('A4')
    g.sfile.unlink()
    r = run(g, 'all', command, 'A4')
    assert r.returncode == 1 and f'{command} refused (gate' in r.stderr and 'is missing' in r.stderr
    assert len(g.named('A4', 'refused')) == 1


# ---- item 5: a refusal that was saved is given ----

def test_gate_1s_saved_block_is_given(g: G) -> None:
    working(g, 'B1')
    g.tool('B1', 'SendMessage', to='x', message='y')
    assert 'gate 1' in failing_stop(g, '2', 'B1')
    assert len(g.named('B1', 'refused')) == 1
    said = g.said('post-tool', 'B1', 90_000)
    assert 'could not be written' in said and 'is saved and stands' in said


def test_gate_4s_saved_refusal_is_given(g: G) -> None:
    warned(g, 'B2')
    assert 'gate 4' in failing_spawn(g, '2', 'B2') and len(g.named('B2', 'refused')) == 1
    assert 'is saved and stands' in g.said('post-tool', 'B2', WARN + 2)


def test_gate_5s_saved_refusal_is_given(g: G) -> None:
    warned(g, 'B3', HAND - 1000)
    assert 'gate 5' in failing_read(g, '2', 'B3', big(g)) and len(g.named('B3', 'refused')) == 1


@pytest.mark.parametrize('fail', ['3', '4', '3,4'])
def test_gate_2s_counted_hold_is_given_and_the_state_goes_back(g: G, fail: str) -> None:
    at_the_line(g, 'B4')
    r = run(g, fail, 'pre-compact', 'B4', '--may-hold', trigger='auto')
    assert r.returncode == 75 and 'hold 1 of 10' in r.stderr and r.stdout == ''
    said = g.said('post-tool', 'B4', HAND + 10)
    assert 'held for your hand-over (gate 2, hold 1 of 10)' in said and 'could not be written' in said
    assert g.state('B4')['cycle'] == 'at the line' and 'compact_from' not in g.state('B4')
    assert events(g, 'B4')[-3:] == ['compaction', 'refused', 'no compaction'], 'each step logged once'


def test_a_hold_that_could_not_be_counted_is_neither_given_nor_told(g: G) -> None:
    at_the_line(g, 'B5')
    r = run(g, '2', 'pre-compact', 'B5', '--may-hold', trigger='auto')
    assert r.returncode == 0 and not g.named('B5', 'refused')
    assert 'holds' not in g.state('B5') and 'held for your hand-over' not in g.said('post-tool', 'B5', HAND + 10)


# ---- no lock-out: each gate's way out, with a file never written and with one that fails at a run's second write ----

@BOTH
def test_gate_1_ends_the_turn(g: G, fail: str) -> None:
    working(g, 'C1')
    g.tool('C1', 'SendMessage', to='x', message='y')
    got = [bool(failing_stop(g, fail, 'C1')) for _ in range(3)]
    assert got == [fail == '2', False, False], 'one block for a record at most'


@BOTH
def test_gate_1_ends_the_turn_of_an_open_boot(tmp_path: Path, fail: str) -> None:
    g = gated(tmp_path)
    g.boot('C2')
    got = [bool(failing_stop(g, fail, 'C2')) for _ in range(3)]
    assert got == [fail == '2', False, False], 'one block for a boot at most'


@pytest.mark.parametrize('fail,held', [('all', 0), ('1', 0), ('2', 0), ('3', 10), ('4', 10), ('3,4', 10)])
def test_gate_2_lets_the_compaction_through(g: G, fail: str, held: int) -> None:
    at_the_line(g, 'C3')
    assert tries(g, fail, 'C3', held + 2) == [75] * held + [0, 0]


@BOTH
def test_gate_4_past_the_line_opens_with_the_hand_over(g: G, fail: str) -> None:
    warned(g, 'C4')
    assert bool(failing_spawn(g, fail, 'C4')) is (fail == '2')
    if fail == '2':
        fresh(g)
        assert compact(g, 'C4').returncode == 0  # the longer way: the hand-over has a state to put back first
        assert [run(g, fail, 'handed-off', 'C4').returncode for _ in range(2)] == [1, 0]
        assert failing_spawn(g, fail, 'C4') == '' and tries(g, fail, 'C4', 1) == [0]


@BOTH
def test_gate_4_while_booting_opens_with_booted(tmp_path: Path, fail: str) -> None:
    g = gated(tmp_path)
    g.boot('C5')
    assert bool(failing_spawn(g, fail, 'C5')) is (fail == '2')
    if fail == '2':
        boot_steps(g, 'C5')
        r = run(g, fail, 'booted', 'C5')
        assert r.returncode == 0 and 'checks passed' in r.stdout and 'is saved and stands' in r.stderr
        assert failing_spawn(g, fail, 'C5') == ''
        got = [failing_stop(g, fail, 'C5') for _ in range(2)]  # the check-ins are records: one block, not the boot's
        assert 'older than this turn' in got[0] and 'the boot is not done' not in got[0] and got[1] == ''


@BOTH
def test_gate_5_lets_the_file_be_read_in_parts(g: G, fail: str) -> None:
    warned(g, 'C6', HAND - 1000)
    p = big(g)
    assert bool(failing_read(g, fail, 'C6', p)) is (fail == '2')
    assert failing_read(g, fail, 'C6', p, offset=1, limit=5) == '' and failing_read(g, fail, 'C6', g.sfile) == ''


# ---- item 6: a typed role command never ends in silence on a file that cannot be read ----

@pytest.mark.parametrize('why', ['its bytes, and it cannot be moved', 'the read'])
def test_a_typed_role_command_says_a_fault_that_was_said_before(g: G, why: str) -> None:
    truncated(g, 'D1')
    if why == 'the read':
        (g.states / 'D1.json').unlink()
        (g.states / 'D1.json').mkdir()  # no system reads a folder as a file
    assert 'cannot be read' in text(run(g, 'all', 'post-tool', 'D1', used=90_000))
    assert text(run(g, 'all', 'prompt', 'D1', prompt='go on')) == '', 'another prompt hears it once'
    for _ in range(2):
        assert 'cannot be read' in text(run(g, 'all', 'prompt', 'D1', prompt='/demo-tl'))


# ---- item 7: a failed write does not hide the hook's own text ----

@pytest.mark.parametrize('mode', ['prompt', 'post-tool'])
@pytest.mark.parametrize('fail', ['1', '2', '3', 'all'])
def test_the_hand_over_line_is_said_when_a_write_fails(g: G, mode: str, fail: str) -> None:
    working(g, 'H1')  # one reading over both lines: the two crossings, then the hook's last write
    said = text(run(g, fail, mode, 'H1', used=HAND + 1))
    assert 'past the hand-over line' in said and 'handed-off H1' in said
    assert said.count('could not be written') == 1 and said.index('past the hand-over') < said.index('could not be')
    g.said(mode, 'H1', HAND + 2)
    assert g.state('H1')['cycle'] == 'at the line'
    crossed = [e for e in events(g, 'H1') if e in ('warning', 'hand-over line', 'unexpected')]
    assert crossed == ['warning', 'hand-over line'], 'each is logged once, by the hook that kept it'


@pytest.mark.parametrize('fail', ['1', '2', 'all'])
def test_the_short_step_line_is_said_when_a_write_fails(g: G, fail: str) -> None:
    working(g, 'H2')
    said = text(run(g, fail, 'post-tool', 'H2', used=WARN + 1))
    assert 'past the short-step line' in said and 'could not be written' in said


def test_the_line_is_said_when_an_implied_boot_or_a_return_cannot_be_saved(g: G) -> None:
    g.boot('H3')
    assert 'past the hand-over line' in text(run(g, '1', 'post-tool', 'H3', used=HAND + 1))
    g.said('post-tool', 'H3', HAND + 2)
    assert events(g, 'H3')[-3:] == ['boot implied', 'warning', 'hand-over line'] and not g.named('H3', 'unexpected')
    compact(g, 'H3')
    assert 'past the hand-over line' in text(run(g, '1', 'post-tool', 'H3', used=HAND + 20_000))
    assert g.state('H3')['cycle'] == 'compacting' and g.state('H3')['compact_from'] == 'at the line'
    g.said('post-tool', 'H3', HAND + 20_001)
    assert g.state('H3')['cycle'] == 'at the line' and events(g, 'H3')[-1] == 'no compaction'


def test_a_state_file_written_after_the_line_was_said_stays_good_for_gate_3(g: G) -> None:
    """The crossing the state did not take is made at the next reading, with the first one's time."""
    working(g, 'H4')
    run(g, '1', 'post-tool', 'H4', used=WARN + 1)
    first = g.state('H4')['warned_at']
    g.said('post-tool', 'H4', WARN + 2)
    assert g.state('H4')['cycle'] == 'warned' and g.state('H4')['warned_at'] == first


def test_a_held_compactions_line_is_said_without_a_reading(g: G) -> None:
    at_the_line(g, 'H5')
    assert compact(g, 'H5', '--may-hold').returncode == 75
    g.transcript.unlink()
    said = text(run(g, 'all', 'post-tool', 'H5'))
    assert 'held for your hand-over' in said and 'could not be written' in said


@pytest.mark.parametrize('fail', ['1', 'all'])
@pytest.mark.parametrize('used,line', [(WARN + 1, 'past the short-step line'), (HAND + 1, 'past the hand-over line')])
def test_a_typed_role_command_says_its_line_when_its_first_write_fails(g: G, fail: str, used: int,
                                                                        line: str) -> None:
    working(g, 'H6')
    said = text(run(g, fail, 'prompt', 'H6', used=used, prompt='/demo-tl'))
    assert line in said and said.count('could not be written') == 1
    assert said.index(line) < said.index('could not be written')


def test_a_typed_role_command_says_a_held_compactions_line_when_nothing_can_be_saved(g: G) -> None:
    at_the_line(g, 'H7')
    assert compact(g, 'H7', '--may-hold').returncode == 75
    said = text(run(g, 'all', 'prompt', 'H7', prompt='/demo-tl'))
    assert 'held for your hand-over' in said and 'could not be written' in said


def test_a_first_boot_that_cannot_be_saved_says_the_fault_only(g: G) -> None:
    said = text(run(g, 'all', 'prompt', 'H8', used=HAND + 1, prompt='/demo-tl'))
    assert 'context monitoring failed' in said and 'not being watched' in said and 'past the' not in said


# ---- a state stuck in compacting: gate 4 judges on the state it left ----

def stuck(g: G, sid: str) -> None:
    """A held compaction whose write back failed."""
    assert run(g, '3', 'pre-compact', sid, '--may-hold', trigger='auto').returncode == 75
    st = g.state(sid)
    assert st['cycle'] == 'compacting' and st['holds'] == 1


@pytest.mark.parametrize('used', [WARN + 1, HAND])
def test_gate_4_judges_a_stuck_compaction_on_the_state_it_left(g: G, used: int) -> None:
    warned(g, 'G1', WARN + 1)
    g.said('post-tool', 'G1', used)
    stuck(g, 'G1')
    assert 'gate 4' in spawn(g, 'G1')
    st = g.state('G1')
    assert st['cycle'] == 'compacting' and st['compact_from'] and st['holds'] == 1, 'judged, not changed'
    fresh(g)
    assert run(g, '', 'handed-off', 'G1').returncode == 0 and spawn(g, 'G1') == ''


def test_gate_4_judges_a_stuck_compaction_of_an_open_boot(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('G2')
    compact(g, 'G2')
    assert g.state('G2')['compact_from'] == 'booting'
    assert 'no spawn while booting' in spawn(g, 'G2')
    fresh(g)
    assert run(g, '', 'handed-off', 'G2').returncode == 0 and spawn(g, 'G2') == ''


@pytest.mark.parametrize('left', [None, 'working', 'handed off'])
def test_gate_4_lets_a_spawn_through_in_compacting_with_nothing_to_judge(g: G, left: str | None) -> None:
    working(g, 'G3')
    path = g.states / 'G3.json'
    st = {**g.state('G3'), 'cycle': 'compacting', **({'compact_from': left} if left else {})}
    path.write_text(json.dumps(st), 'utf-8')
    assert spawn(g, 'G3') == ''


# ---- item 3: a session-start that cannot be saved says what it costs, and an act that works ----

def test_an_unwatched_cycle_is_said_and_status_carries_the_role_to_its_hand_over(g: G) -> None:
    at_the_line(g, 'I1')
    fresh(g)
    assert run(g, '', 'handed-off', 'I1').returncode == 0
    compact(g, 'I1')
    said = text(run(g, 'all', 'session-start', 'I1', source='compact'))
    assert 'boot again in place now' in said and 'may go unwatched' in said and 'status I1' in said
    assert g.said('post-tool', 'I1', HAND + 1) == '', 'the last hand-over is still in the state: no line comes'
    r = g.cli('status', 'I1', sid='I1')  # the act the line names
    assert f'last reading {HAND + 1} tokens' in r.stdout and f'the hand-over line {HAND},' in r.stdout
    fresh(g, state_text(42))
    assert run(g, '', 'handed-off', 'I1').returncode == 0
    assert compact(g, 'I1', '--may-hold').returncode == 0
    g.said('session-start', 'I1', source='compact')
    assert g.state('I1')['cycle'] == 'booting' and not g.state('I1')['handed_off']
    assert 'past the short-step line' in g.said('post-tool', 'I1', WARN + 1), 'the next cycle is watched again'


def test_an_unwatched_cycle_at_the_line_opens_with_the_hand_over(g: G) -> None:
    """With no hand-over in the last cycle its gates act on: the way out is theirs, the hand-over."""
    at_the_line(g, 'I2')
    compact(g, 'I2')
    run(g, 'all', 'session-start', 'I2', source='compact')
    g.said('post-tool', 'I2', 90_000)
    assert 'gate 4' in spawn(g, 'I2')
    fresh(g)
    assert run(g, '', 'handed-off', 'I2').returncode == 0 and spawn(g, 'I2') == '' and stop(g, 'I2') == ''


@pytest.mark.parametrize('fail', ['1', '2', 'all'])
def test_the_session_starts_fault_line_keeps_the_whole_within_9000(g: G, fail: str) -> None:
    g.write_state(state_text(400, width=70))
    g.commit()
    working(g, 'I3')
    compact(g, 'I3')
    said = text(run(g, fail, 'session-start', 'I3', source='compact'))
    assert 'could not be written' in said and len(said) <= 9000
    assert ('may go unwatched' in said) is (fail != '2'), 'after the first write the new cycle is saved'
