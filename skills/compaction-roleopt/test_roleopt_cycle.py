"""The cycle's states, its event log and the checker (brief atrio-20261216-2, Lane Log; consult atrio-20261218-1).

Each hook run is a subprocess fed the hook's JSON, as Claude Code runs it.

    <full-path python> -m pytest test_roleopt_cycle.py -q
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import pytest

SCRIPT = str(Path(__file__).resolve().parent / 'roleopt_gauge.py')
USABLE = 967_000
# the lines with no profile value: the setting is 65 % of the window, the compaction that less the gap of 34,000
SETTING = USABLE * 65 // 100
# the context plan down from the setting: less the gap (34,000), the reserve (20,000), the room (16,000), the step
# limit (50,000)
WARN, HAND, COMP = 508_550, 558_550, SETTING - 34_000
FIELDS = {'at', 'session', 'session_id', 'seat', 'role', 'transcript', 'event', 'from', 'to', 'reading', 'lines',
          'detail', 'state_file_written'}


def asst(used: int) -> str:
    return json.dumps({'type': 'assistant', 'message': {'usage': {'input_tokens': 3,
                                                                  'cache_read_input_tokens': used - 3}}})


def test_the_cycle_allows_these_six_changes_and_no_other() -> None:
    """Any other change is logged as `unexpected`: one that slips into the table would no longer be."""
    spec = importlib.util.spec_from_file_location('roleopt_gauge_cycle_pairs', SCRIPT)
    assert spec and spec.loader
    gauge = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gauge)
    assert gauge.ALLOWED == {('working', 'warned'), ('warned', 'at the line'), ('warned', 'handed off'),
                             ('at the line', 'handed off'), ('compacting', 'booting'), ('booting', 'working')}


def test_each_of_the_six_states_stands_in_a_pair_and_none_beside_them() -> None:
    """A state in no pair could only be reached outside the table, and one the table names alone would be read as
    unknown: a seventh, in either place, is a change of the cycle that is made here too."""
    spec = importlib.util.spec_from_file_location('roleopt_gauge_cycle_states', SCRIPT)
    assert spec and spec.loader
    gauge = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gauge)
    six = ['at the line', 'booting', 'compacting', 'handed off', 'warned', 'working']
    assert sorted(gauge.CYCLE) == six
    assert sorted({state for pair in gauge.ALLOWED for state in pair}) == six


class C:
    def __init__(self, tmp: Path) -> None:
        (tmp / 'proj' / '.claude').mkdir(parents=True)
        cfg = {'usable_tokens': USABLE, 'roles': {'demo-tl': {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew'}}}
        (tmp / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(cfg), 'utf-8')
        self.tmp, self.transcript, self.states = tmp, tmp / 't.jsonl', tmp / 'state'
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(tmp / 'proj'), ROLEOPT_STATE_DIR=str(self.states),
                        PYTHONIOENCODING='utf-8', CLAUDE_CONFIG_DIR=str(tmp / 'no-profile'))
        self.env.pop('CLAUDE_CODE_SESSION_ID', None)
        self.env.pop('CLAUDE_CODE_AUTO_COMPACT_WINDOW', None)

    def said(self, mode: str, sid: str, used: int | None = None, **more: Any) -> str:
        if used is not None:
            self.transcript.write_text(asst(used) + '\n', 'utf-8')
        hook = {'session_id': sid, 'transcript_path': str(self.transcript), **more}
        r = subprocess.run([sys.executable, SCRIPT, mode], input=json.dumps(hook).encode(), capture_output=True,
                           env=self.env, timeout=60, check=False)
        assert r.returncode == 0, r.stderr
        out = r.stdout.decode('utf-8')
        return json.loads(out)['hookSpecificOutput']['additionalContext'] if out.startswith('{') else out

    def cli(self, *args: str, sid: str = '') -> subprocess.CompletedProcess[str]:
        env = dict(self.env, CLAUDE_CODE_SESSION_ID=sid) if sid else self.env
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, encoding='utf-8',
                              env=env, timeout=60, check=False)

    def boot(self, sid: str) -> None:
        self.transcript.unlink(missing_ok=True)
        assert self.said('prompt', sid, prompt='/demo-tl') == ''

    def state(self, sid: str) -> dict[str, Any]:
        return json.loads((self.states / f'{sid}.json').read_text('utf-8'))

    def put(self, sid: str, st: dict[str, Any]) -> None:
        (self.states / f'{sid}.json').write_text(json.dumps(st), 'utf-8')

    def log_path(self, sid: str) -> Path:
        return self.states / f'{sid}.events.jsonl'

    def events(self, sid: str) -> list[dict[str, Any]]:
        p = self.log_path(sid)
        return [json.loads(x) for x in p.read_text('utf-8').splitlines() if x] if p.exists() else []

    def moves(self, sid: str) -> list[tuple[str, Any, str]]:
        return [(e['event'], e['from'], e['to']) for e in self.events(sid)]


@pytest.fixture
def c(tmp_path: Path) -> C:
    return C(tmp_path)


def age_hooks(c: C, sid: str, seconds: float) -> None:
    st = c.state(sid)
    st['seen'] = {m: time.time() - seconds for m in st.get('seen', {})}
    c.put(sid, st)


# ---- the states ----

def test_a_typed_role_command_starts_the_cycle_booting_and_booted_ends_it(c: C) -> None:
    c.boot('S1')
    assert c.state('S1')['cycle'] == 'booting'
    assert c.moves('S1') == [('boot', None, 'booting')]
    r = c.cli('booted', 'S1', sid='S1')
    assert r.returncode == 0 and 'marked booted' in r.stdout and 'the boot gate is off' in r.stdout
    assert c.state('S1')['cycle'] == 'working'
    assert c.moves('S1')[-1] == ('booted', 'booting', 'working')
    c.boot('S1')  # a role command typed again mid-cycle is no new entry
    assert len(c.events('S1')) == 2


def test_booted_from_the_wrong_shell_is_refused_and_logs_nothing(c: C) -> None:
    c.boot('S1')
    assert c.cli('booted', 'XX', sid='S1').returncode == 2
    assert c.cli('booted', 'S1').returncode == 2
    assert len(c.events('S1')) == 1


def test_readings_move_working_to_warned_to_at_the_line_once_each(c: C) -> None:
    c.boot('S2')
    c.cli('booted', 'S2', sid='S2')
    c.said('post-tool', 'S2', WARN - 1)
    assert c.state('S2')['cycle'] == 'working' and len(c.events('S2')) == 2
    assert 'Start no long step' in c.said('post-tool', 'S2', WARN)
    c.said('post-tool', 'S2', WARN + 1000)
    c.said('prompt', 'S2', HAND - 1, prompt='go on')
    assert c.state('S2')['cycle'] == 'warned'
    assert 'the hand-over line' in c.said('post-tool', 'S2', HAND)
    c.said('post-tool', 'S2', HAND + 5000)
    assert c.state('S2')['cycle'] == 'at the line'
    ev = c.events('S2')
    assert [(e['event'], e['from'], e['to'], e['reading']) for e in ev[2:]] == [
        ('warning', 'working', 'warned', WARN), ('hand-over line', 'warned', 'at the line', HAND)]


def test_one_reading_past_both_lines_logs_both_with_no_unexpected(c: C) -> None:
    c.boot('S3')
    c.cli('booted', 'S3', sid='S3')
    c.said('post-tool', 'S3', HAND + 10)
    assert c.moves('S3')[2:] == [('warning', 'working', 'warned'), ('hand-over line', 'warned', 'at the line')]


@pytest.mark.parametrize('used', [WARN, HAND], ids=['from-warned', 'from-at-the-line'])
def test_handed_off_from_warned_or_the_line_is_listed(c: C, used: int) -> None:
    c.boot('S4')
    c.cli('booted', 'S4', sid='S4')
    c.said('post-tool', 'S4', used)
    r = c.cli('handed-off', 'S4', sid='S4')
    assert r.returncode == 0 and r.stdout.strip() == 'roleopt: session S4 marked handed off'
    assert c.state('S4')['cycle'] == 'handed off'
    assert c.moves('S4')[-1][0] == 'handed-off' and all(e['event'] != 'unexpected' for e in c.events('S4'))


def test_a_transition_the_table_does_not_list_is_logged_and_the_state_still_follows(c: C) -> None:
    c.boot('S5')
    c.cli('booted', 'S5', sid='S5')
    assert c.cli('handed-off', 'S5', sid='S5').returncode == 0  # from working: not in the table
    assert c.state('S5')['cycle'] == 'handed off'
    last = c.events('S5')[-2:]
    assert [(e['event'], e['from'], e['to']) for e in last] == [('handed-off', 'working', 'handed off'),
                                                                 ('unexpected', 'working', 'handed off')]
    assert last[1]['detail'] == {'by': 'handed-off'}


def test_a_reading_over_the_warning_while_booting_implies_the_boot_then_logs_the_warning(c: C) -> None:
    c.boot('S6')
    c.said('post-tool', 'S6', WARN - 1)  # below the warning a boot with no `booted` goes on
    assert c.state('S6')['cycle'] == 'booting'
    c.said('post-tool', 'S6', WARN + 1)
    assert c.state('S6')['cycle'] == 'warned'
    assert c.moves('S6')[1:] == [('boot implied', 'booting', 'working'), ('warning', 'working', 'warned')]
    assert c.events('S6')[1]['detail'] == {'by': 'warning'}


def test_any_state_goes_to_compacting_and_a_compaction_reboots_to_booting(c: C) -> None:
    c.boot('S7')
    c.cli('booted', 'S7', sid='S7')
    c.said('post-tool', 'S7', HAND + 1)
    c.cli('handed-off', 'S7', sid='S7')
    brief = c.said('pre-compact', 'S7', trigger='auto')
    assert brief.startswith('This window is /demo-tl. It handed over')  # the summary's brief is unchanged
    assert c.state('S7')['cycle'] == 'compacting'
    c.said('pre-compact', 'S7', trigger='auto')  # a blocked compaction tried again: logged again, same state
    out = c.said('session-start', 'S7', source='compact')
    assert out.startswith('[roleopt demo-tl] this window was just compacted')
    assert c.state('S7')['cycle'] == 'booting'
    assert [m for m in c.moves('S7')][-3:] == [('compaction', 'handed off', 'compacting'),
                                               ('compaction', 'compacting', 'compacting'),
                                               ('session-start', 'compacting', 'booting')]
    assert all(e['event'] != 'unexpected' for e in c.events('S7'))
    start = c.events('S7')[-1]['detail']
    assert start['source'] == 'compact' and start['chars'] == len(out) and start['handed_off'] is True
    c.said('session-start', 'S7', source='startup')  # neither compact nor resume: no event
    assert len(c.events('S7')) == 8


def test_a_resume_from_working_reboots_with_no_unexpected_and_the_boot_ends_in_working(c: C) -> None:
    c.boot('S8')
    c.cli('booted', 'S8', sid='S8')
    assert 'just resumed' in c.said('session-start', 'S8', source='resume')
    assert c.state('S8')['cycle'] == 'booting'
    assert c.moves('S8')[-1] == ('session-start', 'working', 'booting')
    assert c.events('S8')[-1]['detail']['left'] == 'working'
    c.cli('booted', 'S8', sid='S8')
    assert c.state('S8')['cycle'] == 'working'
    assert all(e['event'] != 'unexpected' for e in c.events('S8'))


def to_state(c: C, sid: str, where: str) -> None:
    """A booted window brought to `where`: warned, at the line or handed off."""
    c.boot(sid)
    c.cli('booted', sid, sid=sid)
    c.said('post-tool', sid, WARN if where == 'warned' else HAND)
    if where == 'handed off':
        c.cli('handed-off', sid, sid=sid)
    assert c.state(sid)['cycle'] == where


@pytest.mark.parametrize('where', ['warned', 'at the line', 'handed off'])
def test_a_resume_returns_to_the_state_it_left_and_logs_no_crossing_twice(c: C, where: str) -> None:
    to_state(c, 'R1', where)
    c.said('session-start', 'R1', source='resume')
    assert c.state('R1')['cycle'] == 'booting' and c.state('R1')['resume_from'] == where
    assert c.events('R1')[-1]['detail']['left'] == where
    c.said('post-tool', 'R1', WARN + 1000 if where == 'warned' else HAND + 2000)  # the boot ends where it was
    assert c.state('R1')['cycle'] == where
    assert c.moves('R1')[-2:] == [('session-start', where, 'booting'), ('boot implied', 'booting', where)]
    c.said('post-tool', 'R1', HAND + 4000)
    names = [e['event'] for e in c.events('R1')]
    assert names.count('warning') == names.count('hand-over line') == 1  # each line crossed once in all
    assert 'unexpected' not in names and 'resume_from' not in c.state('R1')


def test_booted_after_a_resume_returns_to_the_state_it_left(c: C) -> None:
    to_state(c, 'R2', 'warned')
    c.said('session-start', 'R2', source='resume')
    c.cli('booted', 'R2', sid='R2')
    assert c.state('R2')['cycle'] == 'warned' and c.moves('R2')[-1] == ('booted', 'booting', 'warned')


def test_a_resume_during_a_boot_keeps_that_boots_end(c: C) -> None:
    c.boot('R3')
    c.said('session-start', 'R3', source='resume')  # a first boot cut off: it still ends in working
    assert c.events('R3')[-1]['detail']['left'] == 'booting' and 'resume_from' not in c.state('R3')
    c.cli('booted', 'R3', sid='R3')
    assert c.state('R3')['cycle'] == 'working'
    to_state(c, 'R4', 'warned')
    c.said('session-start', 'R4', source='resume')
    c.said('session-start', 'R4', source='resume')  # a resume of a resume's boot: the first one's end stands
    c.cli('booted', 'R4', sid='R4')
    assert c.state('R4')['cycle'] == 'warned'
    assert all(e['event'] != 'unexpected' for e in c.events('R3') + c.events('R4'))


def test_a_resume_while_compacting_returns_to_the_state_the_compaction_left(c: C) -> None:
    to_state(c, 'R5', 'warned')
    c.said('pre-compact', 'R5', trigger='auto')
    c.said('session-start', 'R5', source='resume')  # the compaction it cut off did not happen
    assert c.events('R5')[-1]['detail']['left'] == 'warned' and 'compact_from' not in c.state('R5')
    c.cli('booted', 'R5', sid='R5')
    assert c.state('R5')['cycle'] == 'warned'
    assert all(e['event'] != 'unexpected' for e in c.events('R5'))


def test_a_compaction_after_a_resume_ends_its_boot_in_working(c: C) -> None:
    to_state(c, 'R6', 'warned')
    c.said('session-start', 'R6', source='resume')
    c.said('pre-compact', 'R6', trigger='auto')
    c.said('session-start', 'R6', source='compact')
    st = c.state('R6')
    assert 'resume_from' not in st and 'compact_from' not in st
    c.cli('booted', 'R6', sid='R6')
    assert c.state('R6')['cycle'] == 'working'


def test_a_compaction_that_did_not_happen_returns_at_the_next_tool_call(c: C) -> None:
    to_state(c, 'X1', 'warned')
    c.said('pre-compact', 'X1', trigger='manual')  # cancelled: no session-start follows
    c.said('prompt', 'X1', WARN + 10, prompt='go on')  # a prompt is no sign: an idle compaction's comes first
    assert c.state('X1')['cycle'] == 'compacting'
    c.said('post-tool', 'X1', WARN + 20)
    assert c.state('X1')['cycle'] == 'warned' and 'compact_from' not in c.state('X1')
    assert c.moves('X1')[-2:] == [('compaction', 'warned', 'compacting'), ('no compaction', 'compacting', 'warned')]
    assert c.events('X1')[-1]['detail'] == {'by': 'post-tool'}
    assert 'the hand-over line' in c.said('post-tool', 'X1', HAND)  # the cycle goes on from where it was
    assert c.moves('X1')[-1] == ('hand-over line', 'warned', 'at the line')
    assert all(e['event'] != 'unexpected' for e in c.events('X1'))


def test_booted_is_refused_in_a_window_with_no_role_and_writes_nothing(c: C) -> None:
    r = c.cli('booted', 'B1', sid='B1')
    assert r.returncode == 2 and 'holds no role' in r.stderr
    assert not (c.states / 'B1.json').exists() and not c.log_path('B1').exists()
    to_state(c, 'B2', 'at the line')
    c.cli('handed-off', 'B2', '--retire', sid='B2')  # handed to a new window: this one holds no role now
    before, log = (c.states / 'B2.json').read_bytes(), c.log_path('B2').read_bytes()
    assert c.cli('booted', 'B2', sid='B2').returncode == 2
    assert (c.states / 'B2.json').read_bytes() == before and c.log_path('B2').read_bytes() == log


def test_booted_outside_a_boot_keeps_the_state(c: C) -> None:
    to_state(c, 'B3', 'at the line')
    assert c.cli('booted', 'B3', sid='B3').returncode == 0
    assert c.state('B3')['cycle'] == 'at the line'
    e = c.events('B3')[-1]
    assert (e['event'], e['from'], e['to'], e['detail']) == ('booted', 'at the line', 'at the line',
                                                            {'booting': False})
    assert all(e['event'] != 'unexpected' for e in c.events('B3'))


def test_no_unexpected_when_the_earlier_state_was_not_known(c: C) -> None:
    c.boot('U1')
    st = c.state('U1')
    del st['cycle']  # a session whose log began in the middle
    c.put('U1', st)
    c.said('session-start', 'U1', source='resume')
    assert c.moves('U1')[-1] == ('session-start', None, 'booting')
    st = c.state('U1')
    del st['cycle']
    c.put('U1', st)
    c.cli('handed-off', 'U1', sid='U1')  # from working it would be unexpected
    assert c.moves('U1')[-1] == ('handed-off', None, 'handed off')
    assert all(e['event'] != 'unexpected' for e in c.events('U1'))


# ---- the compaction's kind ----

def compaction(c: C, sid: str) -> dict[str, Any]:
    return [e for e in c.events(sid) if e['event'] == 'compaction'][-1]


def test_a_compaction_a_minute_after_the_last_hook_at_the_line_is_at_the_line(c: C) -> None:
    c.boot('K1')
    c.said('post-tool', 'K1', HAND + 1)
    age_hooks(c, 'K1', 60)
    c.said('pre-compact', 'K1', trigger='auto')
    e = compaction(c, 'K1')
    assert e['detail']['kind'] == 'at the line' and e['detail']['trigger'] == 'auto'
    assert e['detail']['over_line'] is True and 55 <= e['detail']['hook_age_s'] <= 120
    assert e['reading'] == HAND + 1


def test_a_compaction_54_minutes_after_the_last_hook_is_idle_even_after_a_hand_over(c: C) -> None:
    c.boot('K2')
    c.said('post-tool', 'K2', HAND + 1)
    c.cli('handed-off', 'K2', sid='K2')
    age_hooks(c, 'K2', 54 * 60)
    c.said('pre-compact', 'K2', trigger='auto')
    d = compaction(c, 'K2')['detail']
    assert d['kind'] == 'idle' and d['handed_off'] is True and d['hook_age_s'] >= 54 * 60


def test_without_a_hook_time_the_reading_and_the_hand_over_tell_the_kind(c: C) -> None:
    c.boot('K3')
    c.said('post-tool', 'K3', 100_000)
    st = c.state('K3')
    st['seen'] = {}
    c.put('K3', st)
    c.said('pre-compact', 'K3', trigger='manual')
    d = compaction(c, 'K3')['detail']
    assert d['kind'] == 'idle' and d['hook_age_s'] is None and d['trigger'] == 'manual'
    st = c.state('K3')
    st['seen'], st['handed_off'] = {}, True
    c.put('K3', st)
    c.said('pre-compact', 'K3')
    d = compaction(c, 'K3')['detail']
    assert d['kind'] == 'at the line' and d['trigger'] is None


# ---- the log ----

def test_each_line_carries_every_field_and_the_reserved_state_file_time_is_null(c: C) -> None:
    c.boot('abcdef1234567890')
    c.said('post-tool', 'abcdef1234567890', WARN)
    for e in c.events('abcdef1234567890'):
        assert set(e) == FIELDS and e['state_file_written'] is None
        assert e['session'] == 'abcdef12' and e['session_id'] == 'abcdef1234567890'
        assert e['seat'] == 'tl' and e['role'] == 'demo-tl'
        assert e['at'].endswith('Z') and len(e['at']) == 20
    w = c.events('abcdef1234567890')[-1]
    assert w['transcript'] == str(c.transcript)
    assert w['lines'] == {'warning': WARN, 'hand_over': HAND, 'compaction': COMP, 'setting': SETTING}


def test_the_log_is_only_ever_appended(c: C) -> None:
    c.boot('A1')
    c.cli('booted', 'A1', sid='A1')
    before = c.log_path('A1').read_bytes()
    c.said('post-tool', 'A1', HAND)
    c.said('pre-compact', 'A1')
    after = c.log_path('A1').read_bytes()
    assert after.startswith(before) and len(after.splitlines()) == len(before.splitlines()) + 3


def test_a_window_that_is_no_role_logs_nothing(c: C) -> None:
    c.said('prompt', 'N1', HAND + 1, prompt='hello')
    c.said('post-tool', 'N1', HAND + 1)
    c.said('pre-compact', 'N1')
    assert not c.log_path('N1').exists()
    c.said('post-tool', 'N1', HAND + 1, agent_id='a1')
    assert not c.log_path('N1').exists()


def test_status_shows_the_state(c: C) -> None:
    c.boot('T1')
    c.said('post-tool', 'T1', WARN)
    assert '| state warned |' in c.cli('status', sid='T1').stdout


# ---- faults: the log never stops work ----

def test_an_unwritable_log_says_one_fault_line_and_work_goes_on(c: C) -> None:
    c.boot('F1')
    c.log_path('F1').unlink()
    c.log_path('F1').mkdir()  # a folder where the file should be: every append fails
    out = c.said('post-tool', 'F1', WARN)
    assert 'Start no long step' in out  # the warning itself is said as always
    assert out.count('context monitoring failed') == 1 and 'event log cannot be written' in out
    assert c.state('F1')['cycle'] == 'warned'
    out = c.said('post-tool', 'F1', HAND)
    assert 'the hand-over line' in out and 'monitoring failed' not in out  # said once
    assert c.state('F1')['cycle'] == 'at the line'
    assert c.said('pre-compact', 'F1') == ''  # never in the summary's brief
    r = c.cli('handed-off', 'F1', sid='F1')
    assert r.returncode == 0 and 'marked handed off' in r.stdout and r.stderr == ''
    assert 'event log' in c.cli('status', sid='F1').stdout


def test_a_fault_in_a_command_is_said_and_the_command_still_succeeds(c: C) -> None:
    c.boot('F2')
    c.log_path('F2').unlink()
    c.log_path('F2').mkdir()
    r = c.cli('booted', 'F2', sid='F2')
    assert r.returncode == 0 and 'marked booted' in r.stdout and 'event log cannot be written' in r.stderr
    assert c.state('F2')['cycle'] == 'working'


def test_a_fault_at_the_first_boot_is_said_with_the_boot(c: C) -> None:
    c.states.mkdir()
    (c.states / 'F3.events.jsonl').mkdir()
    out = c.said('prompt', 'F3', prompt='/demo-tl')
    assert out.count('context monitoring failed') == 1 and c.state('F3')['cycle'] == 'booting'


# ---- the checker ----

def ev(event: str, frm: Any, to: str, minute: int, reading: int | None = None, **detail: Any) -> dict[str, Any]:
    return {'at': f'2026-12-18T08:{minute:02d}:00Z', 'session': 'cafe0001', 'session_id': 'cafe0001-full',
            'seat': 'tl', 'role': 'demo-tl', 'transcript': None, 'event': event, 'from': frm, 'to': to,
            'reading': reading, 'detail': detail,
            'lines': {'warning': WARN, 'hand_over': HAND, 'compaction': COMP, 'setting': SETTING}}


FULL = [ev('boot', None, 'booting', 0, by='the typed command'), ev('booted', 'booting', 'working', 1, 90_000),
        ev('warning', 'working', 'warned', 10, WARN), ev('hand-over line', 'warned', 'at the line', 20, HAND),
        ev('handed-off', 'at the line', 'handed off', 22, HAND + 9000),
        ev('compaction', 'handed off', 'compacting', 23, 600_000, kind='at the line', trigger='auto',
           hook_age_s=12, over_line=True, handed_off=True),
        ev('session-start', 'compacting', 'booting', 24, None, source='compact', chars=300, handed_off=True),
        ev('booted', 'booting', 'working', 26, 110_000)]


def write_log(c: C, events: list[dict[str, Any]], sid: str = 'cafe0001-full', junk: bool = False) -> None:
    c.states.mkdir(exist_ok=True)
    body = ''.join(json.dumps(e) + '\n' for e in events) + ('{"cut short\n' if junk else '')
    (c.states / f'{sid}.events.jsonl').write_text(body, 'utf-8')


def check(c: C, *args: str, sid: str = '') -> str:
    r = c.cli('check', *args, sid=sid)
    assert r.returncode == 0, r.stderr
    return r.stdout


def mark(out: str, label: str) -> str:
    return next(x for x in out.splitlines() if x[5:29].strip() == label)


def test_the_checker_reads_a_full_cycle_in_order(c: C) -> None:
    write_log(c, FULL, junk=True)
    out = check(c, 'cafe0001')
    assert 'session cafe0001 (tl seat), 8 events, 1 unreadable lines skipped' in out
    assert 'the last cycle, kind at the line' in out and 'incomplete' not in out
    assert 'present 2026-12-18T08:00:00Z' in mark(out, 'the boot') and 'booted at 2026-12-18T08:01:00Z' in out
    assert f'reading {WARN}' in mark(out, 'the short-step line') and f'reading {HAND}' in mark(out, 'the hand-over line')
    assert 'present 2026-12-18T08:22:00Z' in mark(out, 'the hand-over')
    comp = mark(out, 'the compaction point')
    assert 'kind at the line, trigger auto, size 600000 (the last reading)' in comp
    assert f'in the band {SETTING - 39_000} to {SETTING - 15_000}' in comp
    assert 'source compact, 300 characters' in mark(out, 'the session-start line')
    assert 'booted at 2026-12-18T08:26:00Z' in mark(out, 'the boot again')
    assert mark(out, 'the step limit').endswith('off: no state file for this role, so it is not measured')
    assert mark(out, "the boot's checks").endswith('off: the boot gate is off for this role')
    assert mark(out, 'gate refusals').endswith('none')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'
    labels = [x[5:29].strip() for x in out.splitlines() if x.startswith('  ') and x[2:4].strip().isdigit()]
    assert labels == ['the boot', 'the short-step line', 'the hand-over line', 'the hand-over', 'the compaction point',
                      'the session-start line', 'the boot again']


def test_the_checker_says_a_missing_mark(c: C) -> None:
    write_log(c, [e for e in FULL if e['event'] != 'handed-off'][:-1])  # no hand-over, no boot again
    out = check(c, 'cafe0001')
    assert mark(out, 'the hand-over').endswith('missing')
    assert out.strip().splitlines()[-1] == 'roleopt check: 1 mark missing'  # the boot again is a note
    assert 'boot not confirmed' in mark(out, 'the boot again')


def test_the_checker_reads_an_idle_cycle(c: C) -> None:
    idle = [FULL[0], FULL[1],
            ev('compaction', 'working', 'compacting', 59, 465_000, kind='idle', trigger='auto', hook_age_s=3240,
               over_line=False, handed_off=False),
            ev('session-start', 'compacting', 'booting', 59, None, source='compact', chars=280, handed_off=False)]
    write_log(c, idle)
    out = check(c, 'cafe0001')
    assert 'the last cycle, kind idle' in out
    for label in ('the short-step line', 'the hand-over line', 'the hand-over'):
        assert mark(out, label).endswith('not expected in an idle cycle')
    assert 'no band' in mark(out, 'the compaction point') and 'newest hook 3240s before' in mark(out, 'the compaction point')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'  # the boot again: a note


def test_a_log_that_starts_mid_cycle_is_incomplete_not_a_failure(c: C) -> None:
    write_log(c, FULL[3:])
    out = check(c, 'cafe0001')
    assert 'incomplete: the log starts in the middle of this cycle' in out
    assert mark(out, 'the boot').endswith('before the log')
    assert mark(out, 'the short-step line').endswith('not in the log, which began mid-cycle')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing (the cycle is incomplete in the log)'
    write_log(c, FULL[3:5] + FULL[6:])  # no compaction logged: the cycle is in progress
    assert mark(check(c, 'cafe0001'), 'the compaction point').endswith('not yet')


def test_the_checker_takes_the_last_cycle_and_names_unexpected_changes(c: C) -> None:
    later = [ev('warning', 'booting', 'warned', 40, WARN), ev('unexpected', 'booting', 'warned', 40, WARN,
                                                               by='warning'),
             ev('compaction', 'warned', 'compacting', 50, 590_000, kind='at the line', trigger='auto',
                hook_age_s=5, over_line=False, handed_off=False)]
    write_log(c, FULL[:-1] + later)
    out = check(c, 'cafe0001')
    assert 'present 2026-12-18T08:24:00Z' in mark(out, 'the boot')  # the session-start began this cycle
    assert 'below the hand-over line during a turn' in mark(out, 'the compaction point')
    assert 'unexpected: booting -> warned by warning at 2026-12-18T08:40:00Z' in out
    assert mark(out, 'the session-start line').endswith('missing')


def test_the_checker_reads_the_harness_count_from_the_transcript(c: C) -> None:
    t = c.tmp / 'real.jsonl'
    t.write_text('\n'.join([asst(600_000), json.dumps(
        {'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-18T08:23:10.500Z',
         'compactMetadata': {'trigger': 'auto', 'preTokens': 617_538}})]) + '\n', 'utf-8')
    events = [dict(e, transcript=str(t)) for e in FULL]
    write_log(c, events)
    comp = mark(check(c, 'cafe0001'), 'the compaction point')
    assert "size 617538 (the harness's count)" in comp and 'OUT OF the band' in comp


def test_a_cycle_in_progress_has_marks_not_yet_come(c: C) -> None:
    write_log(c, FULL[:3])
    out = check(c, 'cafe0001')
    assert 'the cycle in progress: no compaction yet' in out
    assert mark(out, 'the compaction point').endswith('not yet') and mark(out, 'the hand-over').endswith('missing')


def test_the_checker_finds_a_session_by_its_seat_or_its_shell_and_always_exits_zero(c: C) -> None:
    c.boot('seat0001-x')
    assert 'session seat0001 (tl seat)' in check(c, 'tl')
    assert 'session seat0001' in check(c, sid='seat0001-x')
    assert 'no readable seat file for the cto seat' in check(c, 'cto')
    assert 'no event log for session beef' in check(c, 'beef')
    assert 'no session id' in check(c)
    write_log(c, [], sid='empty001')
    assert '0 events' in check(c, 'empty001')


def test_the_checker_reads_a_cycle_the_gauge_wrote(c: C) -> None:
    sid = 'live0001-cycle'
    c.boot(sid)
    c.cli('booted', sid[:8], sid=sid)
    c.said('post-tool', sid, WARN)
    c.said('post-tool', sid, HAND)
    c.cli('handed-off', sid[:8], sid=sid)
    c.said('post-tool', sid, HAND + 9000)
    c.said('pre-compact', sid, trigger='auto')
    c.said('session-start', sid, source='compact')
    c.cli('booted', sid[:8], sid=sid)
    out = check(c, sid[:8])
    assert 'the last cycle, kind at the line' in out and 'unexpected' not in out
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing', out


# ---- the checker: a resume, the record's kind, gate 6 off ----

def test_the_checker_starts_no_cycle_at_a_resume(c: C) -> None:
    resumed = FULL[:3] + [ev('session-start', 'warned', 'booting', 12, None, source='resume', chars=200,
                             left='warned'),
                          ev('boot implied', 'booting', 'warned', 15, WARN + 2000, by='warning')] + FULL[3:]
    write_log(c, resumed)
    out = check(c, 'cafe0001')
    assert 'present 2026-12-18T08:00:00Z' in mark(out, 'the boot')  # the typed command, not the resume
    assert f'reading {WARN}' in mark(out, 'the short-step line') and 'present' in mark(out, 'the hand-over')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'


def record_log(c: C, precomputed: bool | None) -> None:
    t = c.tmp / 'rec.jsonl'
    meta: dict[str, Any] = {'trigger': 'auto', 'preTokens': 600_500}
    if precomputed is not None:
        meta['precomputed'] = precomputed
    t.write_text(json.dumps({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-18T08:23:05Z',
                             'compactMetadata': meta}) + '\n', 'utf-8')
    write_log(c, [dict(e, transcript=str(t)) for e in FULL])


def test_the_checker_takes_the_kind_from_the_transcripts_record_and_notes_a_disagreement(c: C) -> None:
    record_log(c, True)  # the hook said at the line; the record says idle
    out = check(c, 'cafe0001')
    assert 'the last cycle, kind idle' in out and 'kind idle, trigger auto' in mark(out, 'the compaction point')
    assert ("  note: the transcript's record says idle, the pre-compact hook said at the line: the record's kind "
            'is used') in out.splitlines()
    assert 'no band' in mark(out, 'the compaction point')
    record_log(c, None)  # the record agrees: no note
    out = check(c, 'cafe0001')
    assert 'the last cycle, kind at the line' in out and 'note:' not in out


def test_while_gate_6_is_off_boot_not_confirmed_is_a_note_on_marks_1_and_7(c: C) -> None:
    implied = [FULL[0], ev('boot implied', 'booting', 'working', 9, WARN, by='warning')] + FULL[2:7] + [
        ev('boot implied', 'booting', 'working', 40, WARN, by='warning')]
    write_log(c, implied)
    out = check(c, 'cafe0001')
    one, seven = mark(out, 'the boot'), mark(out, 'the boot again')
    assert 'booted not run, boot implied at 2026-12-18T08:09:00Z; boot not confirmed' in one
    assert seven.endswith('boot implied at 2026-12-18T08:40:00Z; boot not confirmed (a note: roles do not run '
                          'booted while gate 6 is off)')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'


def gauge() -> Any:
    spec = importlib.util.spec_from_file_location('gauge_cycle', SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_with_gate_6_on_a_boot_again_with_no_booted_is_missing(c: C) -> None:
    gated = [dict(e, detail=dict(e['detail'], boot_gate=True)) if e['to'] == 'booting' else e for e in FULL[:-1]]
    write_log(c, gated)  # the boot events of a role whose gate is on say so
    out = check(c, 'cafe0001')
    assert mark(out, 'the boot again').endswith('missing') and 'boot not confirmed' not in out
    assert out.strip().splitlines()[-1] == 'roleopt check: 1 mark missing'


# ---- fail-open guards ----

def test_the_compaction_events_own_guard_keeps_the_summary_brief(c: C) -> None:
    to_state(c, 'G1', 'handed off')
    st = c.state('G1')
    st['seen'] = {'post-tool': float('inf')}  # an odd hook time: telling the kind fails
    c.put('G1', st)
    brief = c.said('pre-compact', 'G1', trigger='auto')
    assert brief.startswith('This window is /demo-tl. It handed over')
    st = c.state('G1')
    assert st['cycle'] == 'compacting' and 'the compaction event failed' in st['last_fault']['why']


def test_the_checker_skips_odd_lines_and_its_catch_all_still_exits_zero(c: C, monkeypatch: pytest.MonkeyPatch,
                                                                         capsys: pytest.CaptureFixture[str]) -> None:
    write_log(c, FULL)
    with (c.states / 'cafe0001-full.events.jsonl').open('a', encoding='utf-8') as f:
        f.write(json.dumps(dict(FULL[0], detail='a string')) + '\n' + '[' * 200_000 + '\n')
    out = check(c, 'cafe0001')
    assert '8 events, 2 unreadable lines skipped' in out
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'
    g = gauge()

    def boom(args: list[str]) -> None:
        raise KeyError('odd')

    monkeypatch.setattr(g, '_check', boom)
    assert g.check_cmd(['cafe0001']) == 0
    assert capsys.readouterr().out.strip() == "roleopt check: could not read the log (KeyError: 'odd')"


def test_the_kind_ignores_the_pre_compact_and_session_start_times(c: C) -> None:
    c.boot('G2')
    c.said('post-tool', 'G2', HAND + 1)
    st = c.state('G2')
    now = time.time()
    st['seen'] = {'prompt': now - 3600, 'post-tool': now - 3600, 'pre-compact': now - 5, 'session-start': now - 5}
    c.put('G2', st)
    c.said('pre-compact', 'G2', trigger='auto')
    d = compaction(c, 'G2')['detail']
    assert d['kind'] == 'idle' and d['hook_age_s'] >= 3600


# ---- a compaction that did not happen (the Log lane's delta review: S1, nice 2 and 3) ----

def test_a_second_try_keeps_the_state_the_first_try_left(c: C) -> None:
    to_state(c, 'N2', 'at the line')
    c.said('pre-compact', 'N2', trigger='auto')
    c.said('pre-compact', 'N2', trigger='auto')  # tried again with no tool call between
    assert c.state('N2')['compact_from'] == 'at the line'
    c.said('post-tool', 'N2', HAND + 10)
    assert c.state('N2')['cycle'] == 'at the line'
    assert c.moves('N2')[-1] == ('no compaction', 'compacting', 'at the line')


def test_a_compaction_that_did_not_happen_during_a_boot_returns_to_booting(c: C) -> None:
    c.boot('N3')
    c.said('pre-compact', 'N3', trigger='manual')
    c.said('post-tool', 'N3', 90_000)
    assert c.state('N3')['cycle'] == 'booting'
    assert c.moves('N3')[-1] == ('no compaction', 'compacting', 'booting')


def test_the_checker_skips_a_held_try_and_reads_the_compaction_that_happened(c: C) -> None:
    sid = 'heldtry1-a'  # review case A: at the line, a held try, the hand-over, then the real compaction
    to_state(c, sid, 'at the line')
    c.said('pre-compact', sid, HAND + 1000, trigger='auto')
    c.said('post-tool', sid, HAND + 3000)  # the held try did not happen
    c.cli('handed-off', sid[:8], sid=sid)
    c.said('pre-compact', sid, HAND + 9000, trigger='auto')
    c.said('session-start', sid, source='compact')
    out = check(c, sid[:8])
    assert 'present' in mark(out, 'the hand-over')
    comp = mark(out, 'the compaction point')
    assert f'size {HAND + 9000} (the last reading)' in comp and '2 tries, 1 did not happen' in comp
    assert 'source compact' in mark(out, 'the session-start line')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing', out


def test_the_checker_skips_a_cancelled_compaction_before_the_cycle(c: C) -> None:
    cancelled = FULL[:2] + [  # review case B: a cancelled /compact at 300k, then a full cycle
        ev('compaction', 'working', 'compacting', 5, 300_000, kind='at the line', trigger='manual', hook_age_s=3,
           over_line=False, handed_off=False),
        ev('no compaction', 'compacting', 'working', 6, by='post-tool')] + FULL[2:]
    t = c.tmp / 'real.jsonl'  # the real compaction's record, later than the cancelled try's sign: no tie-breaker
    t.write_text(json.dumps({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-18T08:23:05Z',
                             'compactMetadata': {'trigger': 'auto', 'preTokens': 600_500}}) + '\n', 'utf-8')
    write_log(c, [dict(e, transcript=str(t)) for e in cancelled])
    out = check(c, 'cafe0001')
    for label in ('the short-step line', 'the hand-over line', 'the hand-over'):
        assert 'present' in mark(out, label), out
    comp = mark(out, 'the compaction point')
    assert "trigger auto, size 600500 (the harness's count)" in comp and 'in the band' in comp
    assert '2 tries, 1 did not happen' in comp
    assert 'below the hand-over line' not in comp
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing', out


def test_the_checker_skips_a_compaction_a_resume_cut_off(c: C) -> None:
    cut = FULL[:4] + [  # review case E: a resume cuts a compaction off; the cycle goes on
        ev('compaction', 'at the line', 'compacting', 21, HAND + 500, kind='at the line', trigger='auto',
           hook_age_s=5, over_line=True, handed_off=False),
        ev('session-start', 'compacting', 'booting', 21, None, source='resume', chars=200, left='at the line'),
        ev('boot implied', 'booting', 'at the line', 21, HAND + 800, by='warning')]
    write_log(c, cut)
    out = check(c, 'cafe0001')
    assert 'the cycle in progress: no compaction yet' in out and mark(out, 'the compaction point').endswith('not yet')
    write_log(c, cut + FULL[4:])
    out = check(c, 'cafe0001')
    assert 'present 2026-12-18T08:23:00Z' in mark(out, 'the compaction point') and '2 tries' in mark(out, 'the compaction point')
    assert 'present 2026-12-18T08:24:00Z' in mark(out, 'the session-start line')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing', out


def test_the_transcripts_record_shows_a_compaction_whose_session_start_was_lost(c: C) -> None:
    t = c.tmp / 'lost.jsonl'
    t.write_text(json.dumps({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-18T08:23:30Z',
                             'compactMetadata': {'trigger': 'auto', 'preTokens': 600_400}}) + '\n', 'utf-8')
    lost = [dict(e, transcript=str(t)) for e in FULL[:6]] + [  # no session-start: a false `no compaction` follows
        ev('no compaction', 'compacting', 'handed off', 30, by='post-tool')]
    write_log(c, lost)
    out = check(c, 'cafe0001')
    comp = mark(out, 'the compaction point')
    assert "present 2026-12-18T08:23:00Z" in comp and "size 600400 (the harness's count)" in comp
    assert 'did not happen' not in comp
    assert mark(out, 'the session-start line').endswith('missing')


def held_cycle(first_hold_reading: int, comp_reading: int, holds: int = 3) -> list[dict[str, Any]]:
    """A cycle whose compaction gate 2 held `holds` times: the readings grow from the first hold to the compaction."""
    hold_evs = [ev('refused', 'at the line', 'at the line', 20 + i, first_hold_reading + i * 1000,
                   gate=2, call='compaction', hold=i + 1, of=10) for i in range(holds)]
    return FULL[:4] + hold_evs + [ev('compaction', 'handed off', 'compacting', 30, comp_reading, kind='at the line',
                                     trigger='auto', hook_age_s=12, over_line=True, handed_off=True)] + FULL[6:]


def test_a_compaction_gate_2_held_is_judged_by_the_growth_across_its_holds(c: C) -> None:
    hi = SETTING - 15_000
    write_log(c, held_cycle(hi - 5_000, hi + 8_000))  # first hold in the band, the compaction past it by 8000
    comp = mark(check(c, 'cafe0001'), 'the compaction point')
    assert 'OUT OF' not in comp
    assert (f'past the band {SETTING - 39_000} to {hi} by 8000; the first try came at {hi - 5_000}, in the band; '
            "the gauge's readings grew 13000 across 3 holds of gate 2") in comp


def test_a_held_compaction_whose_first_try_was_below_the_band_stays_out(c: C) -> None:
    hi, lo = SETTING - 15_000, SETTING - 39_000
    write_log(c, held_cycle(lo - 10_000, hi + 8_000))  # a wrong setting: the holds carry a low first try past the band
    comp = mark(check(c, 'cafe0001'), 'the compaction point')
    assert 'OUT OF the band' in comp and "the holds' doing" not in comp


def test_holds_then_handed_off_then_a_compaction_past_the_band_are_the_holds_doing(c: C) -> None:
    hi = SETTING - 15_000
    hold = lambda m, r, i: ev('refused', 'at the line', 'at the line', m, r, gate=2, call='compaction', hold=i, of=10)
    evs = FULL[:4] + [hold(20, hi - 5_000, 1), hold(21, hi - 4_000, 2), FULL[4],
                      ev('compaction', 'handed off', 'compacting', 30, hi + 8_000, kind='at the line', trigger='auto',
                         hook_age_s=12, over_line=True, handed_off=True)] + FULL[6:]
    write_log(c, evs)
    comp = mark(check(c, 'cafe0001'), 'the compaction point')
    assert "the holds' doing" in comp and 'across 2 holds of gate 2' in comp and 'OUT OF' not in comp


def test_a_compaction_past_the_band_with_no_holds_logged_stays_out_of_the_band(c: C) -> None:
    write_log(c, held_cycle(0, SETTING - 15_000 + 8_000, holds=0))
    comp = mark(check(c, 'cafe0001'), 'the compaction point')
    assert 'OUT OF the band' in comp and 'holds of gate 2' not in comp


def test_a_held_compaction_whose_first_hold_was_already_past_the_band_stays_out(c: C) -> None:
    hi = SETTING - 15_000
    write_log(c, held_cycle(hi + 2_000, hi + 8_000))
    assert 'OUT OF the band' in mark(check(c, 'cafe0001'), 'the compaction point')


def test_one_check_missing_is_singular(c: C) -> None:
    miss = ev('gate miss', 'booting', 'booting', 5, 90_000, gate=1, boot=True, missing=1)
    write_log(c, FULL[:2] + [miss] + FULL[2:])
    line = mark(check(c, 'cafe0001'), 'gate refusals')
    assert '(1 check missing, gate 1)' in line
