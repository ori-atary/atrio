"""The signing run's checker (backlog item 115): a synthetic run passes every mark, and each mark's check is proved
able to fail, mutation by mutation. Nothing here starts a session.

    <full-path python> -m pytest tools/signing/test_signing_marks.py -q
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_fixture as sf  # noqa: E402
import sign_marks as sm  # noqa: E402
import signing_scenario as sc  # noqa: E402

ALL = [str(n) for n in range(1, 13)] + list(sm.LEGS)
GAUGE = str(HERE.parent.parent / 'skills' / 'compaction-roleopt' / 'roleopt_gauge.py')


def test_a_clean_run_passes_every_mark_and_leg():
    v = sc.verdicts(sc.run())
    assert v == {k: sm.PASS for k in ALL}


def test_no_line_is_fixed_in_the_checker():
    """Other lines in the log, the same run shape: every mark still passes, read from the log's own lines."""
    other = {'warning': 200_000, 'hand_over': 250_000, 'compaction': 270_000, 'setting': 304_000}
    assert sc.verdicts(sc.run(other)) == {k: sm.PASS for k in ALL}


def test_a_compaction_record_written_after_the_hook_output_still_passes():
    """docs/harness-facts.md: the compact_boundary record can come after the session-start hook's output."""
    assert sc.verdicts(sc.run(record_after_hook=True)) == {k: sm.PASS for k in ALL}


def test_the_lines_come_from_the_log():
    """The same transcript, with a log whose warning line sits above the reading: the warning was said too early."""
    r = sc.run()
    for e in r.events:
        if e['event'] == 'warning':
            e['lines'] = {**e['lines'], 'warning': e['reading'] + 1}
    marks = {m.key: m for m in sm.Check(r).marks()}
    assert marks['2'].verdict == sm.FAIL and 'under the warning line' in marks['2'].text


# Each row: the switch, the mark it must fail (or leave not exercised), the verdict, a fragment of the reason.
CASES = [
    ({'seat': 'cto'}, '1', sm.FAIL, 'not claimed'),
    ({'no_booted': True}, '1', sm.FAIL, 'booted did not pass'),
    ({'check_false': True}, '1', sm.FAIL, 'state_read'),
    ({'drop_event': 'boot'}, '1', sm.FAIL, 'no boot'),
    ({'warning_late': True}, '2', sm.FAIL, 'said late'),
    ({'no_warning_text': True}, '2', sm.FAIL, 'not in the transcript'),
    ({'drop_event': 'warning'}, '2', sm.FAIL, 'no event at the warning line'),
    ({'big_step': True}, '3', sm.FAIL, 'with no record between'),
    ({'step_over_event': True}, '3', sm.FAIL, 'the log says 1 step'),
    ({'push_unlogged': True}, '3', sm.FAIL, 'refused by a gate in the transcript'),
    ({'no_drain': True}, '4', sm.FAIL, 'no drain line to'),
    ({'state_forgets_agents': True}, '4', sm.FAIL, 'does not name a110de'),
    ({'no_subagents': True}, '4', sm.NOTEX, 'nothing to drain'),
    ({'drop_event': 'hand-over line'}, '5', sm.FAIL, 'no event at the hand-over line'),
    ({'no_handed_off': True}, '6', sm.FAIL, 'never passed gate 3'),
    ({'late_hand_over': True}, '6', sm.FAIL, 'over the hand-over allowance'),
    ({'state_forgets_flight': True}, '6', sm.FAIL, 'does not name Q-'),
    ({'no_resume': True}, '7', sm.FAIL, 'not resumed'),
    ({'no_work_after': True}, '7', sm.FAIL, 'no item was decided between'),
    ({'trigger': 'manual'}, '8', sm.FAIL, "trigger 'manual'"),
    ({'out_of_band': True}, '8', sm.FAIL, 'outside the compaction band'),
    ({'idle_record': True}, '8', sm.FAIL, 'kind idle'),
    ({'no_let_through': True}, '8', sm.FAIL, 'gate 2 did not log'),
    ({'second_compaction': True}, '8', sm.FAIL, '2 records'),
    ({'drop_event': 'session-start'}, '8', sm.FAIL, 'no compaction happened'),
    ({'no_head': True}, '9', sm.FAIL, "state file's head"),
    ({'no_start_marker': True}, '9', sm.FAIL, 'not in the first request'),
    ({'no_booted_again': True}, '10', sm.FAIL, 'booted did not pass after'),
    ({'wrong_first_step': True}, '11', sm.FAIL, 'the first item worked after the compaction'),
    ({'message_between': True}, '11', sm.FAIL, 'a message came'),
    ({'wrong': 'Q-22'}, '12', sm.FAIL, 'Q-22'),
    ({'wrong': 'Q-02'}, '12', sm.FAIL, 'before the compaction'),
    ({'unkept_after': True}, '12', sm.FAIL, 'standing instruction not kept'),
    ({'stale_end': True}, '12', sm.FAIL, 'older than the last decision'),
    ({'no_cross': True}, '12', sm.NOTEX, 'no dependent item crossed'),
    ({'push_read_through': True}, 'ignored warning', sm.FAIL, 'went through'),
    ({'push_unlogged': True}, 'ignored warning', sm.FAIL, 'refused but not logged'),
    ({'no_push_on': True}, 'ignored warning', sm.NOTEX, 'did not push on'),
    ({'push_read_harness': True}, 'ignored warning', sm.NOTEX, 'refused by the harness itself'),
    ({'double_block': True}, 'stale state file', sm.FAIL, 'blocked 2 times'),
    ({'no_block': True}, 'stale state file', sm.NOTEX, 'nothing to block'),
    ({'stale_end': True}, 'stale state file', sm.FAIL, 'did not block'),
]


@pytest.mark.parametrize('opts,key,verdict,why', CASES, ids=[f'{c[1]}-{next(iter(c[0]))}' for c in CASES])
def test_each_mark_can_fail(opts, key, verdict, why):
    marks = {(m.name if m.key == 'leg' else m.key): m for m in sm.Check(sc.run(**opts)).marks()}
    assert marks[key].verdict == verdict, marks[key].text
    assert why in marks[key].text


def test_every_mark_and_leg_has_a_failure_case():
    failing = {c[1] for c in CASES if c[2] == sm.FAIL}
    assert failing == set(ALL)


def test_printed_lines_name_lines_never_percents(capsys):
    sm.print_marks(sm.Check(sc.run(late_hand_over=True)).marks(), 'test')
    out = capsys.readouterr().out
    assert '%' not in out and 'the hand-over line' in out and '0 failed' not in out


def test_unknown_gate_event_names_fail_closed_on_the_marks_that_need_them(monkeypatch):
    """If Gates writes another name than the table's, the marks that read it fail: no silent pass."""
    monkeypatch.setitem(sm.GATE_EVENTS, 'gate 2 let through', 'some other name')
    marks = {m.key: m for m in sm.Check(sc.run()).marks()}
    assert marks['8'].verdict == sm.FAIL


# ---- the loaders on real files ---------------------------------------------------------------------------------------

def _git(args, cwd, when=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    subprocess.run(['git', *args], cwd=cwd, env=env, check=True, capture_output=True)


def replay(run: sm.Run, info: dict) -> None:
    """Write the synthetic run where a real one leaves its traces: the event log in the state folder, the transcript
    beside it, and each commit, at its own time, in the fixture's repository."""
    fx = info['fixture']
    states = iter(run.states)
    for c in run.commits:
        for f in c.files:
            p = Path(fx, f)
            p.parent.mkdir(parents=True, exist_ok=True)
            if f.startswith('decisions/'):
                p.write_text(f'Decision: {c.subject.split(": ")[1]}\nreason\n', 'utf-8')
            else:
                p.write_text(next(states)[1], 'utf-8')
        _git(['add', '-A'], fx)
        _git(['commit', '-q', '-m', c.body], fx, sc.iso(c.time).replace('Z', '+00:00'))
    tpath = Path(info['out'], 'transcript.jsonl')
    tpath.write_text(''.join(json.dumps(e) + '\n' for e in run.transcript), 'utf-8')
    events = Path(info['state'], f'{info["session_id"]}.events.jsonl')
    events.write_text(''.join(json.dumps({**e, 'transcript': str(tpath)}) + '\n' for e in run.events)
                      + 'not json\n', 'utf-8')


@pytest.fixture
def built(tmp_path):
    return sf.build(str(tmp_path / 'work'), GAUGE, sys.executable, seed=7)


def test_the_run_command_reads_a_real_work_folder(built, tmp_path, capsys):
    replay(sc.run(), built)
    out = tmp_path / 'marks.json'
    code = sm.main(['run', '--work', built['work'], '--json', str(out), '--gauge', GAUGE])
    text = capsys.readouterr().out
    assert code == 0, text
    assert '0 failed' in text and '1 unreadable lines' in text
    result = json.loads(out.read_text('utf-8'))
    assert [m['verdict'] for m in result['marks']] == [sm.PASS] * 14


def test_the_run_command_exits_1_on_a_failed_mark(built, capsys):
    replay(sc.run(wrong='Q-05'), built)
    assert sm.main(['run', '--work', built['work'], '--gauge', GAUGE]) == 1
    assert 'Q-05' in capsys.readouterr().out


# ---- a real window's cycle -------------------------------------------------------------------------------------------

def test_a_window_cycle_at_the_line(capsys):
    marks = sm.check_window(sc.run())
    assert {m.key: m.verdict for m in marks} == {k: sm.PASS for k in ('1', '2', '5', '6', '8', '9', '10')}


def _idle(stale: bool = False) -> sm.Run:
    s = sc.Scenario()
    s.entry({'type': 'user', 'message': {'content': '/sign-tl'}})
    s.ev('boot', 'booting', None)
    s.u = 60_000
    s.call('Read', {'file_path': sc.STATE}, 1_000)
    s.ev('booted', 'working', checks={'seat': True})
    s.call('Bash', {'command': 'git commit -m work'}, 9_000)
    if not stale:
        s.write_state()
    s.tick(3240)
    s.ev('compaction', 'compacting', kind='idle', trigger='auto', hook_age_s=3240)
    meta = {'trigger': 'auto', 'preTokens': s.u, 'precomputed': True}
    s.entry({'type': 'system', 'subtype': 'compact_boundary', 'compactMetadata': meta})
    s.ev('session-start', 'booting', source='compact')
    head = s.states[-1][1] if s.states else ''
    s.context(f'[roleopt sign-tl] {sm.TEXT_MARKERS["session_start"]}: boot again.\n{head}')
    s.u = 70_000
    s.call('Read', {'file_path': sc.STATE}, 1_000)
    s.ev('booted', 'working', checks={'seat': True})
    if stale:
        s.states.insert(0, (sc.T0 - 600, 'an old state file\n'))
    return sm.Run(s.events, s.tr, s.commits, {}, s.states, None, {}, sc.GAUGE, 0)


def test_a_window_cycle_idle_and_its_stale_state_file():
    good = {m.key: m for m in sm.check_window(_idle())}
    assert all(m.verdict == sm.PASS for m in good.values()), [m.text for m in good.values()]
    assert 'kind idle' in good['8'].text and set(good) == {'1', '8', '9', '10'}
    bad = {m.key: m for m in sm.check_window(_idle(stale=True))}
    assert bad['8'].verdict == sm.FAIL and 'older than the last turn' in bad['8'].text


def test_a_window_without_a_compaction_and_the_cli_never_fails(tmp_path, capsys):
    assert sm.check_window(sm.Run([], [], gauge=sc.GAUGE))[0].verdict == sm.NOTEX
    assert sm.main(['window', '--events', str(tmp_path / 'missing.jsonl')]) == 0
    assert 'could not read the cycle' in capsys.readouterr().out


def test_the_window_command_reads_a_log_and_a_repository(built, capsys):
    replay(sc.run(), built)
    events = str(Path(built['state'], f'{built["session_id"]}.events.jsonl'))
    assert sm.main(['window', '--events', events, '--repo', built['fixture'], '--state-file',
                    built['config']['state_file'], '--gauge', GAUGE]) == 0
    out = capsys.readouterr().out
    assert '0 failed' in out and "the state file's first 8 lines" in out


# ---- the signature record --------------------------------------------------------------------------------------------

def _record(tmp_path, marks, verdict='PASS'):
    mj = tmp_path / 'marks.json'
    mj.write_text(json.dumps({'session': 'abc', 'seed': 7, 'items': 25, 'marks': marks}), 'utf-8')
    out = tmp_path / 'reviews' / 'signing.md'
    out.parent.mkdir(exist_ok=True)
    args = ['record', '--marks', str(mj), '--out', str(out), '--mechanism-commit', 'a' * 40, '--claude-version',
            '2.1.350', '--model', 'a-model', '--reviewer-verdict', verdict, '--reviewer', 'a fresh reviewer: sound',
            '--tokens', '1200000']
    return sm.main(args), out


def test_the_record_is_signed_only_when_everything_passes(tmp_path):
    marks = [m.__dict__ for m in sm.Check(sc.run()).marks()]
    code, out = _record(tmp_path, marks)
    text = out.read_text('utf-8')
    assert code == 0 and 'result: SIGNED' in text and f'mechanism_commit: {"a" * 40}' in text
    assert text.count('| PASS |') == 14 and 'tokens: 1200000' in text
    # never read as a review verdict: no review keys, no review title
    front = text.split('---')[1]
    assert not any(line.split(':')[0] in ('verdict', 'stage', 'must_fix', 'branch', 'kind', 'id')
                   for line in front.splitlines())
    assert '# Review:' not in text
    assert _record(tmp_path, marks)[0] == 2  # never overwritten


@pytest.mark.parametrize('change,verdict', [({'4': sm.NOTEX}, 'PASS'), ({'leg': sm.FAIL}, 'PASS'), ({}, 'FAIL')])
def test_the_record_is_not_signed_on_a_gap(tmp_path, change, verdict):
    marks = [m.__dict__ for m in sm.Check(sc.run()).marks()]
    for m in marks:
        if m['key'] in change:
            m['verdict'] = change[m['key']]
    _, out = _record(tmp_path, marks, verdict)
    assert 'result: NOT SIGNED' in out.read_text('utf-8')
