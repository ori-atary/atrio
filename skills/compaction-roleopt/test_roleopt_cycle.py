"""The cycle's states, its event log and the checker (brief atrio-20261216-2, Lane Log; consult atrio-20261218-1).

Each hook run is a subprocess fed the hook's JSON, as Claude Code runs it.

    <full-path python> -m pytest test_roleopt_cycle.py -q
"""
from __future__ import annotations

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
WARN, HAND, COMP = 529_950, 579_950, SETTING - 34_000
FIELDS = {'at', 'session', 'session_id', 'seat', 'role', 'transcript', 'event', 'from', 'to', 'reading', 'lines',
          'detail'}


def asst(used: int) -> str:
    return json.dumps({'type': 'assistant', 'message': {'usage': {'input_tokens': 3,
                                                                  'cache_read_input_tokens': used - 3}}})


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
    assert r.returncode == 0 and 'marked booted' in r.stdout and 'gates' in r.stdout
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


def test_a_reading_over_the_warning_while_booting_is_unexpected_and_moves_on(c: C) -> None:
    c.boot('S6')
    c.said('post-tool', 'S6', WARN + 1)
    assert c.state('S6')['cycle'] == 'warned'
    assert c.moves('S6')[1:] == [('warning', 'booting', 'warned'), ('unexpected', 'booting', 'warned')]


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


def test_a_resume_reboots_and_from_working_it_is_unexpected(c: C) -> None:
    c.boot('S8')
    c.cli('booted', 'S8', sid='S8')
    assert 'just resumed' in c.said('session-start', 'S8', source='resume')
    assert c.state('S8')['cycle'] == 'booting'
    assert c.moves('S8')[-2:] == [('session-start', 'working', 'booting'), ('unexpected', 'working', 'booting')]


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

def test_each_line_carries_every_field(c: C) -> None:
    c.boot('abcdef1234567890')
    c.said('post-tool', 'abcdef1234567890', WARN)
    for e in c.events('abcdef1234567890'):
        assert set(e) == FIELDS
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
    assert f'reading {WARN}' in mark(out, 'the warning') and f'reading {HAND}' in mark(out, 'the hand-over line')
    assert 'present 2026-12-18T08:22:00Z' in mark(out, 'the hand-over')
    comp = mark(out, 'the compaction')
    assert 'kind at the line, trigger auto, size 600000 (the last reading)' in comp
    assert f'in the band {SETTING - 39_000} to {SETTING - 15_000}' in comp
    assert 'source compact, 300 characters' in mark(out, 'the session-start line')
    assert 'booted at 2026-12-18T08:26:00Z' in mark(out, 'the boot again')
    for label in ("the boot's checks", 'the step rule', 'gate refusals'):
        assert mark(out, label).endswith('not available until gates')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing'
    labels = [x[5:29].strip() for x in out.splitlines() if x.startswith('  ') and x[2:4].strip().isdigit()]
    assert labels == ['the boot', 'the warning', 'the hand-over line', 'the hand-over', 'the compaction',
                      'the session-start line', 'the boot again']


def test_the_checker_says_a_missing_mark(c: C) -> None:
    write_log(c, [e for e in FULL if e['event'] != 'handed-off'][:-1])  # no hand-over, no boot again
    out = check(c, 'cafe0001')
    assert mark(out, 'the hand-over').endswith('missing') and mark(out, 'the boot again').endswith('missing')
    assert out.strip().splitlines()[-1] == 'roleopt check: 2 marks missing'


def test_the_checker_reads_an_idle_cycle(c: C) -> None:
    idle = [FULL[0], FULL[1],
            ev('compaction', 'working', 'compacting', 59, 465_000, kind='idle', trigger='auto', hook_age_s=3240,
               over_line=False, handed_off=False),
            ev('session-start', 'compacting', 'booting', 59, None, source='compact', chars=280, handed_off=False)]
    write_log(c, idle)
    out = check(c, 'cafe0001')
    assert 'the last cycle, kind idle' in out
    for label in ('the warning', 'the hand-over line', 'the hand-over'):
        assert mark(out, label).endswith('not expected in an idle cycle')
    assert 'no band' in mark(out, 'the compaction') and 'newest hook 3240s before' in mark(out, 'the compaction')
    assert out.strip().splitlines()[-1] == 'roleopt check: 1 mark missing'  # only the boot again


def test_a_log_that_starts_mid_cycle_is_incomplete_not_a_failure(c: C) -> None:
    write_log(c, FULL[3:])
    out = check(c, 'cafe0001')
    assert 'incomplete: the log starts in the middle of this cycle' in out
    assert mark(out, 'the boot').endswith('before the log')
    assert mark(out, 'the warning').endswith('not in the log, which began mid-cycle')
    assert out.strip().splitlines()[-1] == 'roleopt check: 0 marks missing (the cycle is incomplete in the log)'
    write_log(c, FULL[3:5] + FULL[6:])  # no compaction logged: the cycle is in progress
    assert mark(check(c, 'cafe0001'), 'the compaction').endswith('not yet')


def test_the_checker_takes_the_last_cycle_and_names_unexpected_changes(c: C) -> None:
    later = [ev('warning', 'booting', 'warned', 40, WARN), ev('unexpected', 'booting', 'warned', 40, WARN,
                                                               by='warning'),
             ev('compaction', 'warned', 'compacting', 50, 590_000, kind='at the line', trigger='auto',
                hook_age_s=5, over_line=False, handed_off=False)]
    write_log(c, FULL[:-1] + later)
    out = check(c, 'cafe0001')
    assert 'present 2026-12-18T08:24:00Z' in mark(out, 'the boot')  # the session-start began this cycle
    assert 'below the hand-over line during a turn' in mark(out, 'the compaction')
    assert 'unexpected: booting -> warned by warning at 2026-12-18T08:40:00Z' in out
    assert mark(out, 'the session-start line').endswith('missing')


def test_the_checker_reads_the_harness_count_from_the_transcript(c: C) -> None:
    t = c.tmp / 'real.jsonl'
    t.write_text('\n'.join([asst(600_000), json.dumps(
        {'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-18T08:23:10.500Z',
         'compactMetadata': {'trigger': 'auto', 'preTokens': 617_538}})]) + '\n', 'utf-8')
    events = [dict(e, transcript=str(t)) for e in FULL]
    write_log(c, events)
    comp = mark(check(c, 'cafe0001'), 'the compaction')
    assert "size 617538 (the harness's count)" in comp and 'OUT OF the band' in comp


def test_a_cycle_in_progress_has_marks_not_yet_come(c: C) -> None:
    write_log(c, FULL[:3])
    out = check(c, 'cafe0001')
    assert 'the cycle in progress: no compaction yet' in out
    assert mark(out, 'the compaction').endswith('not yet') and mark(out, 'the hand-over').endswith('missing')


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
