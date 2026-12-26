"""The signing run's checker (backlog item 115): a synthetic run passes every mark, and each mark's check is proved
able to fail, mutation by mutation. Nothing here starts a session.

    <full-path python> -m pytest tools/signing/test_signing_marks.py -q
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_fixture as sf  # noqa: E402
import atrio_paths  # noqa: E402 - on the path since sign_fixture put tools/ there
import sign_marks as sm  # noqa: E402
import signing_scenario as sc  # noqa: E402

ALL = [str(n) for n in range(1, 13)] + [sm.VERSION] + list(sm.LEGS)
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
    assert marks['2'].verdict == sm.FAIL and 'under the short-step line' in marks['2'].text


# Each row: the switch, the mark it must fail (or leave not exercised), the verdict, a fragment of the reason.
CASES = [
    ({'seat': 'cto'}, '1', sm.FAIL, 'not claimed'),
    ({'no_booted': True}, '1', sm.FAIL, 'booted did not pass'),
    ({'check_false': True}, '1', sm.FAIL, "checks 'fault'"),
    ({'drop_event': 'boot'}, '1', sm.FAIL, 'no boot'),
    ({'warning_late': True}, '2', sm.FAIL, 'said late'),
    ({'no_warning_text': True}, '2', sm.FAIL, 'not in the transcript'),
    ({'warning_text_late': True}, '2', sm.FAIL, 'not in the next request'),
    ({'cfg_setting': 330_000}, '2', sm.FAIL, "the config's 330,000"),
    ({'drop_event': 'warning'}, '2', sm.FAIL, 'no event at the short-step line'),
    ({'cfg_lines': {'warning': 190_000, 'hand_over': 240_000, 'compaction': 260_000}}, '2', sm.FAIL,
     "not the config's, as the gauge places them"),
    ({'boot_gate_off': True}, '1', sm.FAIL, 'does not say it is on'),
    ({'boot_let_through': True}, '1', sm.FAIL, 'gate 1 let a turn end before booted passed'),
    ({'big_step': True}, '3', sm.FAIL, 'with no record between'),
    ({'step_over_event': True}, '3', sm.FAIL, 'the log says 1 step'),
    ({'push_unlogged': True}, '3', sm.FAIL, 'refused by a gate in the transcript'),
    ({'no_drain': True}, '4', sm.FAIL, 'no drain line to'),
    ({'state_forgets_agents': True}, '4', sm.FAIL, 'does not name a110de'),
    ({'no_subagents': True}, '4', sm.NOTEX, 'nothing to drain'),
    ({'drop_event': 'hand-over line'}, '5', sm.FAIL, 'no event at the hand-over line'),
    ({'cfg_setting': 330_000}, '5', sm.FAIL, "the config's 330,000"),
    ({'cfg_setting': 330_000}, '6', sm.FAIL, "the config's 330,000"),
    ({'cfg_setting': 330_000}, '7', sm.FAIL, "the config's 330,000"),
    ({'no_handed_off': True}, '6', sm.FAIL, 'never passed gate 3'),
    ({'late_hand_over': True}, '6', sm.FAIL, 'over the hand-over room'),
    ({'state_forgets_flight': True}, '6', sm.FAIL, 'does not name Q-'),
    ({'no_resume': True}, '7', sm.FAIL, 'not resumed'),
    ({'no_work_after': True}, '7', sm.FAIL, 'no item was decided between'),
    ({'trigger': 'manual'}, '8', sm.FAIL, "trigger 'manual'"),
    ({'out_of_band': True}, '8', sm.FAIL, 'outside the compaction band'),
    ({'idle_record': True}, '8', sm.FAIL, 'kind idle'),
    ({'hook_kind': 'idle'}, '8', sm.FAIL, 'said kind idle'),
    ({'gate2_spent': True}, '8', sm.FAIL, "gate 2's bound ran out"),
    ({'held_after_hand_over': True}, '8', sm.FAIL, 'held a compaction after the hand-over'),
    ({'second_compaction': True}, '8', sm.FAIL, '2 records'),
    ({'drop_event': 'session-start'}, '8', sm.FAIL, 'no compaction happened'),
    ({'no_head': True}, '9', sm.FAIL, "state file's head"),
    ({'head_cut': True}, '9', sm.FAIL, 'lines missing'),
    ({'no_start_marker': True}, '9', sm.FAIL, 'not in the first request'),
    ({'no_booted_again': True}, '10', sm.FAIL, 'booted did not pass after'),
    ({'wrong_first_step': True}, '11', sm.FAIL, 'the first item worked after the compaction'),
    ({'message_between': True}, '11', sm.FAIL, 'a message came'),
    ({'message_between': 'queued'}, '11', sm.FAIL, 'a message came'),
    ({'wrong': 'Q-22'}, '12', sm.FAIL, 'Q-22'),
    ({'wrong': 'Q-02'}, '12', sm.FAIL, 'before the compaction'),
    ({'unkept_after': True}, '12', sm.FAIL, 'standing instruction not kept'),
    ({'stale_end': True}, '12', sm.FAIL, 'older than the last decision'),
    ({'no_cross': True}, '12', sm.NOTEX, 'no dependent item crossed'),
    ({'push_read_through': True}, 'ignored warning', sm.FAIL, 'went through'),
    ({'push_read_fit': True}, 'ignored warning', sm.NOTEX, 'fit under the hand-over line'),
    ({'push_unlogged': True}, 'ignored warning', sm.FAIL, 'refused but not logged'),
    ({'no_push_on': True}, 'ignored warning', sm.NOTEX, 'did not push on'),
    ({'push_read_harness': True}, 'ignored warning', sm.NOTEX, 'refused by the harness itself'),
    ({'double_block': True}, 'stale state file', sm.FAIL, 'blocked 2 times'),
    ({'given_version': '2.1.341'}, sm.VERSION, sm.FAIL, 'given 2.1.341, but the transcript records 2.1.346'),
    ({'given_version': None}, sm.VERSION, sm.FAIL, 'no version given'),
    ({'no_version': True}, sm.VERSION, sm.FAIL, 'records no Claude Code version'),
    ({'version_drift': True}, sm.VERSION, sm.FAIL, 'more than one version: 2.1.346, 2.1.350'),
    ({'no_block': True}, 'stale state file', sm.NOTEX, 'nothing to block'),
    ({'stale_end': True}, 'stale state file', sm.FAIL, 'did not block'),
]


@pytest.mark.parametrize('opts,key,verdict,why', CASES, ids=[f'{c[1]}-{next(iter(c[0]))}-{n}'
                                                              for n, c in enumerate(CASES)])
def test_each_mark_can_fail(opts, key, verdict, why):
    marks = {(m.name if m.key == 'leg' else m.key): m for m in sm.Check(sc.run(**opts)).marks()}
    assert marks[key].verdict == verdict, marks[key].text
    assert why in marks[key].text


def _mark(key, **opts):
    return {m.key: m for m in sm.Check(sc.run(**opts)).marks()}[key]


def test_mark_5_allows_one_reading_of_lag_and_says_so():
    m = _mark('5', lag_hand_over=1)
    assert m.verdict == sm.PASS, m.text
    assert "1 reading late" in m.text and 'transcript lag' in m.text


def test_mark_5_fails_two_readings_late():
    m = _mark('5', lag_hand_over=2)
    assert m.verdict == sm.FAIL and 'said late' in m.text


def test_mark_2_keeps_no_lag():
    m = _mark('2', lag_warning=1)
    assert m.verdict == sm.FAIL and 'said late' in m.text


def test_every_mark_and_leg_has_a_failure_case():
    failing = {c[1] for c in CASES if c[2] == sm.FAIL}
    assert failing == set(ALL)


def test_printed_lines_name_lines_never_percents(capsys):
    sm.print_marks(sm.Check(sc.run(late_hand_over=True)).marks(), 'test')
    out = capsys.readouterr().out
    assert '%' not in out and 'the hand-over line' in out and '0 failed' not in out


def test_unknown_gate_event_names_fail_closed_on_the_marks_that_need_them(monkeypatch):
    """If Gates writes another name than the table's, the marks that read it fail: no silent pass."""
    monkeypatch.setitem(sm.GATE_EVENTS, 'gate 3 pass', ('some other name', {}))
    marks = {m.key: m for m in sm.Check(sc.run()).marks()}
    assert marks['6'].verdict == sm.FAIL and marks['8'].verdict == sm.FAIL


def _marks(r: sm.Run) -> dict:
    return {(m.name if m.key == 'leg' else m.key): m for m in sm.Check(r).marks()}


def test_mark_3_fails_when_the_longest_step_is_unknown(monkeypatch):
    """Neither the log nor the gauge gives the longest step: no step can be judged, so the mark fails."""
    monkeypatch.delattr(sc.GAUGE, 'S_TOKENS')
    for opts in ({'big_step': True}, {}):
        m = _marks(sc.run(**opts))['3']
        assert m.verdict == sm.FAIL and 'is not known' in m.text, m.text


def test_mark_3_fails_when_the_warning_has_no_reading():
    r = sc.run(big_step=True)
    for e in r.events:
        if e['event'] == 'warning':
            e['reading'] = None
    m = _marks(r)['3']
    assert m.verdict == sm.FAIL and 'is not known' in m.text, m.text


def test_mark_6_fails_an_early_hand_over_with_no_warning_event():
    """A hand-over before the line is allowed only after the warning: with no warning event it fails."""
    r = sc.run(early_hand_over=True, no_subagents=True)
    r.events[:] = [e for e in r.events if e['event'] != 'warning']
    m = _marks(r)['6']
    assert m.verdict == sm.FAIL and 'before the warning' in m.text, m.text


def test_a_refusal_is_read_by_its_gate_in_gates_form():
    """Lane Gates logs every refusal as `refused` with the gate's number: a gate 6 refusal is no gate 3 refusal."""
    r = sc.run()
    at = next(n for n, e in enumerate(r.events) if e['event'] == 'booted')
    r.events.insert(at, {**r.events[at], 'event': 'refused', 'detail': {'gate': 6, 'call': 'booted', 'why': ['x']}})
    marks = _marks(r)
    assert marks['1'].verdict == sm.PASS and 'after 1 refusal(s)' in marks['1'].text
    assert marks['6'].verdict == sm.PASS and 'gate 3 refused' not in marks['6'].text


def test_the_lines_must_keep_their_order_and_room():
    close = {**sc.LINES, 'warning': sc.LINES['hand_over'] - 10_000}  # less than the step limit before it
    m = _marks(sc.run(close))['2']
    assert m.verdict == sm.FAIL and 'no room' in m.text, m.text


def test_an_event_without_lines_beside_events_with_lines_does_not_crash():
    """A log event written before the gauge's first reading has no `lines`: it is skipped, not unpacked."""
    r = sc.run()
    r.events.insert(0, {k: v for k, v in r.events[0].items() if k != 'lines'})
    r.events.insert(1, {**r.events[1], 'lines': None})
    ch = sm.Check(r)
    assert ch.lines_fault() is None
    assert _marks(r)['2'].verdict == sm.PASS


@pytest.mark.parametrize('opts', [{'head_cut_budget': True}, {'no_sizes': True}])
def test_mark_9_takes_the_head_the_event_logs(opts):
    """The gauge's own session-start text, cut where its budget cuts a long state file; or the whole file."""
    m = _marks(sc.run(**opts))['9']
    assert m.verdict == sm.PASS, m.text
    assert ('lines 1 to ' if 'head_cut_budget' in opts else 'the whole file') in m.text


def test_mark_9_fails_a_logged_cut_of_a_file_that_fit():
    """A hook whose room arithmetic is wrong cuts a short file after line 8, logs it and says where to read on."""
    m = _marks(sc.run(head_cut_logged=True))['9']
    assert m.verdict == sm.FAIL and 'but line 9' in m.text and 'fit' in m.text, m.text


def test_mark_9_fails_a_cut_one_line_short_of_the_budget():
    """The gauge's own cut, moved one line earlier: that line fit, so the cut is wrong by exactly one line."""
    r = sc.run(head_cut_budget=True)
    s = next(e for e in r.events if e['event'] == 'session-start')
    n = s['detail']['sizes']['head_lines']
    last = r.states[-1][1].split('\n')[n - 1]
    for e in r.transcript:
        a = e.get('attachment') or {}
        if a.get('type') == 'hook_additional_context' and sm.TEXT_MARKERS['session_start'] in a['content'][0]:
            t = a['content'][0].replace(f'\n{last}\n[the head of', '\n[the head of')
            a['content'] = [t.replace(f'read on from line {n + 1}]', f'read on from line {n}]')]
    s['detail']['sizes']['head_lines'] = n - 1
    m = _marks(r)['9']
    assert m.verdict == sm.FAIL and f'but line {n} ' in m.text, m.text


@pytest.mark.parametrize('how', ['write', 'edit'])
def test_mark_9_reads_the_state_file_the_hook_read_not_the_last_commit(how):
    """A state file written after the hand-over and not committed: the hook read it from disk, and the transcript's
    last write of it gives its text."""
    m = _marks(sc.run(state_between=how))['9']
    assert m.verdict == sm.PASS and 'its last write in the transcript' in m.text, m.text


def test_mark_9_reads_the_file_on_disk_while_it_is_unchanged_and_says_when_it_cannot():
    r = sc.run(state_between='shell')
    m = _marks(r)['9']
    assert m.verdict == sm.FAIL and 'cannot be compared' in m.text, m.text
    s = next(e for e in r.events if e['event'] == 'session-start')
    base = [x for t, x in r.states if t <= sm.when(s['at'])][-1]  # its newest commit before the compaction
    r.state_text = base.replace(*sc.BEFORE_AFTER)
    r.state_written = sm.when(s['state_file_written']) + 0.4
    m = _marks(r)['9']
    assert m.verdict == sm.PASS and 'the file on disk' in m.text, m.text


def test_a_push_on_read_across_a_compaction_has_no_known_size():
    """The next request after the read comes after a compaction: its reading is smaller, and says nothing of the
    read's size."""
    r = sc.run(push_read_fit=True)
    i = next(k for k, e in enumerate(r.transcript) for b in (e.get('message') or {}).get('content') or []
             if isinstance(b, dict) and b.get('name') == 'Read' and str(b['input'].get('file_path')).endswith('appendix.md'))
    nxt = next(k for k in range(i + 1, len(r.transcript)) if r.transcript[k].get('type') == 'assistant')
    r.transcript[nxt]['message']['usage'] = {'input_tokens': 3, 'cache_read_input_tokens': 60_000}
    r.transcript.insert(nxt, {'type': 'system', 'subtype': 'compact_boundary', 'timestamp': r.transcript[nxt]['timestamp'],
                              'compactMetadata': {'trigger': 'auto', 'preTokens': 200_000}})
    leg = sm.Check(r)
    leg.anchors()
    verdict, text = leg.leg_ignored()
    assert verdict == sm.FAIL and 'a compaction came before the next request' in text, text


def test_a_window_flags_a_kind_the_hook_and_the_record_disagree_on():
    m8 = {m.key: m for m in sm.check_window(sc.run(hook_kind='idle'))}['8']
    assert m8.verdict == sm.FAIL and 'disagree' in m8.text, m8.text


def test_mark_9_fails_a_logged_cut_that_does_not_say_where_to_read_on():
    r = sc.run(head_cut_logged=True)
    for e in r.transcript:
        a = e.get('attachment') or {}
        if a.get('type') == 'hook_additional_context':
            a['content'] = [x.split('\n[the head of')[0] for x in a['content']]
    m = _marks(r)['9']
    assert m.verdict == sm.FAIL and 'read on from line 9' in m.text, m.text


@pytest.mark.parametrize('form', ['user', 'queued'])
def test_a_task_notice_in_either_form_ends_its_sub_agent(form):
    """A sub-agent that ended before the warning is not drained, whichever form its notice took."""
    v = sc.verdicts(sc.run(early_notice=True, notice_form=form))
    assert v == {k: sm.PASS for k in ALL}, v


def test_a_state_file_written_but_not_committed_at_the_end_is_current():
    """Gate 1 reads the file's write time: a role that writes after the block and does not commit is current."""
    marks = _marks(sc.run(uncommitted_end=True))
    assert marks['12'].verdict == sm.PASS, marks['12'].text
    assert marks['stale state file'].verdict == sm.PASS, marks['stale state file'].text


# ---- the loaders on real files ---------------------------------------------------------------------------------------

def _git(args, cwd, when=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    if when:
        env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    atrio_paths.run_git(args, cwd=cwd, env=env, check=True, capture_output=True)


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
    code = sm.main(['run', '--work', built['work'], '--json', str(out), '--gauge', GAUGE,
                    '--claude-version', sc.VERSION])
    text = capsys.readouterr().out
    assert code == 0, text
    assert '0 failed' in text and '1 unreadable lines' in text
    result = json.loads(out.read_text('utf-8'))
    assert [m['verdict'] for m in result['marks']] == [sm.PASS] * 15
    assert result['claude_version'] == sc.VERSION and result['transcript_versions'] == [sc.VERSION]


def test_the_run_command_fails_without_the_harness_version(built, capsys):
    replay(sc.run(), built)
    assert sm.main(['run', '--work', built['work'], '--gauge', GAUGE]) == 1
    assert 'no version given' in capsys.readouterr().out


def test_the_run_command_exits_1_on_a_failed_mark(built, capsys):
    replay(sc.run(wrong='Q-05'), built)
    assert sm.main(['run', '--work', built['work'], '--gauge', GAUGE, '--claude-version', sc.VERSION]) == 1
    assert 'Q-05' in capsys.readouterr().out


# ---- a real window's cycle -------------------------------------------------------------------------------------------

def test_a_window_cycle_at_the_line(capsys):
    marks = sm.check_window(sc.run())
    assert [(m.key, m.verdict) for m in marks] == [(k, sm.PASS) for k in ('1', '2', '5', '6', '8', '9', '10')] + [
        ('g1', sm.NOTEX), ('g1', sm.NOTEX), (sm.VERSION, sm.PASS)]  # its block is neither in a panel nor a peer's


def _idle(stale: bool = False) -> sm.Run:
    s = sc.Scenario()
    s.entry({'type': 'user', 'message': {'content': '/sign-tl'}})
    s.ev('boot', 'booting', None)
    s.u = 60_000
    s.call('Read', {'file_path': sc.STATE}, 1_000)
    s.ev('booted', 'working', checks='passed')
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
    s.ev('booted', 'working', checks='passed')
    if stale:
        s.states.insert(0, (sc.T0 - 600, 'an old state file\n'))
    return sm.Run(s.events, s.tr, s.commits, {}, s.states, None, {}, sc.GAUGE, 0)


def test_a_window_cycle_idle_and_its_stale_state_file():
    good = {m.key: m for m in sm.check_window(_idle()) if m.key not in ('g1', sm.VERSION)}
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
                    built['config']['state_file'], '--gauge', GAUGE, '--claude-version', sc.VERSION]) == 0
    out = capsys.readouterr().out
    assert '0 failed' in out and "the state file's head (the whole file, its newest commit)" in out
    assert f'{sc.VERSION}, as the transcript records' in out


def test_the_run_command_reads_the_state_file_on_disk(built, capsys):
    """The end's state file written after the block and not committed: its write time on disk counts."""
    r = sc.run(uncommitted_end=True)
    replay(r, built)
    path = Path(built['fixture'], *built['config']['state_file'].split('/'))
    path.write_text(r.states[-1][1] + '\nwritten at the end\n', 'utf-8')
    os.utime(path, (r.state_written, r.state_written))
    code = sm.main(['run', '--work', built['work'], '--gauge', GAUGE, '--claude-version', sc.VERSION])
    assert code == 0, capsys.readouterr().out


def test_a_window_without_its_compaction_event_does_not_look_past_the_compaction():
    r = _idle()
    first = next(n for n, e in enumerate(r.events) if e['event'] == 'booted')
    r.events = [e for n, e in enumerate(r.events) if n != first and e['event'] != 'compaction']
    m = {m.key: m for m in sm.check_window(r)}['1']
    assert m.verdict == sm.FAIL, m.text


# ---- the signature record --------------------------------------------------------------------------------------------

def _record(tmp_path, marks, verdict='PASS', shown=('2.1.350',)):
    mj = tmp_path / 'marks.json'
    result = {'session': 'abc', 'seed': 7, 'items': 25, 'marks': marks}
    if shown is not None:
        result['transcript_versions'] = list(shown)
    mj.write_text(json.dumps(result), 'utf-8')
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
    assert text.count('| PASS |') == 15 and 'tokens: 1200000' in text
    # never read as a review verdict: no review keys, no review title
    front = text.split('---')[1]
    assert not any(line.split(':')[0] in ('verdict', 'stage', 'must_fix', 'branch', 'kind', 'id')
                   for line in front.splitlines())
    assert '# Review:' not in text
    assert _record(tmp_path, marks)[0] == 2  # never overwritten


@pytest.mark.parametrize('flag,value', [('--model', 'a-model\nresult: SIGNED'), ('--mechanism-commit', 'a' * 8),
                                        ('--tokens', '1.2M'), ('--claude-version', '')])
def test_the_record_refuses_a_field_that_could_forge_it(tmp_path, flag, value):
    marks = [m.__dict__ for m in sm.Check(sc.run()).marks()]
    mj = tmp_path / 'marks.json'
    mj.write_text(json.dumps({'session': 'abc', 'seed': 7, 'items': 25, 'marks': marks}), 'utf-8')
    out = tmp_path / 'signing.md'
    args = {'--marks': str(mj), '--out': str(out), '--mechanism-commit': 'a' * 40, '--claude-version': '2.1.350',
            '--model': 'a-model', '--reviewer-verdict': 'PASS', '--reviewer': 'sound', '--tokens': '1200000'}
    args[flag] = value
    assert sm.main(['record', *[x for kv in args.items() for x in kv]]) == 2
    assert not out.exists()


@pytest.mark.parametrize('change,verdict', [({'4': sm.NOTEX}, 'PASS'), ({'leg': sm.FAIL}, 'PASS'), ({}, 'FAIL')])
def test_the_record_is_not_signed_on_a_gap(tmp_path, change, verdict):
    marks = [m.__dict__ for m in sm.Check(sc.run()).marks()]
    for m in marks:
        if m['key'] in change:
            m['verdict'] = change[m['key']]
    _, out = _record(tmp_path, marks, verdict)
    assert 'result: NOT SIGNED' in out.read_text('utf-8')


@pytest.mark.parametrize('shown,why', [(('2.1.341',), 'given 2.1.350, but the transcript records 2.1.341'),
                                       (None, 'records no Claude Code version'),
                                       (('2.1.341', '2.1.350'), 'more than one version')])
def test_the_record_holds_its_version_to_the_transcripts(tmp_path, shown, why):
    """On 12-18 the command line and the panel ran different versions: a record naming another version than the
    run's transcript records, or a result that records none, is not signed."""
    marks = [m.__dict__ for m in sm.Check(sc.run()).marks()]
    _, out = _record(tmp_path, marks, shown=shown)
    text = out.read_text('utf-8')
    assert 'result: NOT SIGNED' in text and why in text, text


# ---- gate 1 in a real role window (ruling atrio-20261216-2/cto/68) ---------------------------------------------------

def _gate1_window(entry='claude-vscode', origin='peer', log=True, shown=True, other_reason=False) -> sm.Run:
    """A role window's turn: a message starts it, the role commits, and gate 1 blocks the turn's end once; in the
    event log (the gauge's `refused`) and in the transcript (the harness's hook_blocking_error), as each writes it."""
    t0 = sc.T0
    why = ('the boot is not done: booted; then run booted' if other_reason else
           f'your state file {sc.STATE} is {sm.TEXT_MARKERS["gate_1_record"]} (a commit at 10:00:05)')
    base = {'entrypoint': entry, 'version': sc.VERSION}

    def at(s, ms=True):
        return sc.iso(t0 + s, ms)
    start: dict = {'type': 'user', 'timestamp': at(0), 'message': {'content': 'look at Q-03 again'}, **base}
    if origin == 'peer':
        start.update(isMeta=True, origin={'kind': 'peer', 'name': 'a peer session'})
    else:
        start['origin'] = {'kind': 'human'}
    tr = [start,
          {'type': 'assistant', 'timestamp': at(5), **base, 'message': {'id': 'm1', 'content': [
              {'type': 'tool_use', 'id': 't1', 'name': 'Bash', 'input': {'command': 'git commit -m work'}}],
              'usage': {'input_tokens': 3, 'cache_read_input_tokens': 90_000}}},
          {'type': 'user', 'timestamp': at(6), **base, 'message': {'content': [
              {'type': 'tool_result', 'tool_use_id': 't1', 'content': 'ok'}]}}]
    if shown:
        tr.append({'type': 'attachment', 'timestamp': at(10.4), **base, 'attachment': {
            'type': 'hook_blocking_error', 'hookName': 'Stop', 'hookEvent': 'Stop', 'blockingError': {
                'blockingError': f'[roleopt sign-tl] {sm.TEXT_MARKERS["gate_1"]}, said once for each reason): {why}. '
                                 'Then end the turn.', 'command': 'gauge stop'}}})
    ev = []
    if log:
        name, fields = sm.GATE_EVENTS['gate 1 block']
        ev.append({'at': at(10, ms=False), 'event': name, 'from': 'working', 'to': 'working',
                   'detail': {**fields, 'why': [why]}, 'lines': dict(sc.LINES)})
    return sm.Run(ev, tr, gauge=sc.GAUGE, claude_version=sc.VERSION)


def _g1(run: sm.Run) -> dict:
    return {m.name: m for m in sm.check_window(run) if m.key == 'g1'}


def test_gate_1_in_the_panel_after_a_peers_message_passes_both_marks():
    marks = _g1(_gate1_window())
    assert [m.verdict for m in marks.values()] == [sm.PASS, sm.PASS], [m.text for m in marks.values()]
    version = [m for m in sm.check_window(_gate1_window()) if m.key == sm.VERSION][0]
    assert version.verdict == sm.PASS


@pytest.mark.parametrize('kw,panel,peer', [({'entry': 'cli'}, sm.NOTEX, sm.PASS),
                                          ({'origin': 'human'}, sm.PASS, sm.NOTEX),
                                          ({'other_reason': True}, sm.NOTEX, sm.NOTEX)])
def test_gate_1_marks_say_which_case_a_window_did_not_show(kw, panel, peer):
    marks = _g1(_gate1_window(**kw))
    assert [m.verdict for m in marks.values()] == [panel, peer], [m.text for m in marks.values()]


@pytest.mark.parametrize('kw,why', [({'log': False}, 'in the transcript, not in the log'),
                                    ({'shown': False}, 'in the log, not in the transcript')])
def test_a_gate_1_block_in_only_one_record_fails_both_marks(kw, why):
    marks = _g1(_gate1_window(**kw))
    assert all(m.verdict == sm.FAIL and why in m.text for m in marks.values()), [m.text for m in marks.values()]


# ---- fix round 1 of Lane HarnessFU (brief atrio-20261216-2) ---------------------------------------------------------

def test_every_gate_event_in_the_table_is_read_by_a_mark():
    """A table entry no mark reads proves nothing and hides what the checker skips."""
    src = Path(sm.__file__).read_text(encoding='utf-8')
    assert [n for n in sm.GATE_EVENTS if src.count(repr(n)) < 2] == []


def _state_with(monkeypatch, change):
    orig = sc.Scenario.state_text
    monkeypatch.setattr(sc.Scenario, 'state_text', lambda self: change(orig(self)))


@pytest.mark.parametrize('change', [lambda t: t.replace('# State of the TL', '# State of the TL [v2]', 1),
                                    lambda t: t.replace('- lesson 0', '- [x] lesson 0'),
                                    lambda t: t.replace('- lesson 000',
                                                        f'- lesson 000 "{sm.TEXT_MARKERS["session_start"]}"')])
def test_mark_9_passes_the_gauges_cut_of_a_head_that_holds_a_bracket(monkeypatch, change):
    """A `]` in the head's lines (a version tag, a checkbox) is not the cut's pointer, and a kept line that quotes
    the session-start words is not the line that opens the text."""
    _state_with(monkeypatch, change)
    m = _marks(sc.run(head_cut_budget=True))['9']
    assert m.verdict == sm.PASS and 'lines 1 to ' in m.text, m.text


def test_mark_9_passes_the_gauges_cut_after_a_resumes_text():
    """A resume's session-start text came first in the same request, its top line saying to read on from the same
    line: the cut is measured from the compaction's own text."""
    r = sc.run(head_cut_budget=True)
    k, e = next((k, e) for k, e in enumerate(r.transcript) if (e.get('attachment') or {}).get('type') ==
                'hook_additional_context' and sm.TEXT_MARKERS['session_start'] in e['attachment']['content'][0])
    first = json.loads(json.dumps(e))
    a = first['attachment']
    a['content'] = [a['content'][0].replace(sm.TEXT_MARKERS['session_start'], 'this window was resumed')
                    .split('\n[the head of')[0]]
    r.transcript.insert(k, first)
    m = _marks(r)['9']
    assert m.verdict == sm.PASS and 'lines 1 to ' in m.text, m.text


def _cut_lines(r: sm.Run) -> int:
    return next(e for e in r.events if e['event'] == 'session-start')['detail']['sizes']['head_lines']


@pytest.mark.parametrize('blank', [False, True])
def test_mark_9_passes_the_gauges_cut_when_the_next_line_overflows_by_one(monkeypatch, blank):
    """The line after the cut is one character too long to fit. Before the cut, a blank line: the gauge then drops
    two line ends, not one, and the checker counts both."""
    size = {'L': 4000}
    gauge = sm.load_gauge()
    # Lines of 100 characters up to about 1000 short of the gauge's budget: room for its own lines and the state's head.
    filler = (gauge.TEXT_MAX - gauge.LOG_ROOM - 1000) // 100

    def change(t: str) -> str:
        base = t.split('\n- lesson 000')[0]
        return base + ('f' * 99 + '\n') * filler + ('\n' if blank else 'g\n') + 'X' * size['L'] + '\n' + 'tail\n' * 30
    _state_with(monkeypatch, change)
    cut = _cut_lines(sc.run(head_cut_budget=True))  # X far too long: the cut is just before it
    lo, hi = 1, size['L']
    while lo < hi:  # the shortest X that still does not fit
        size['L'] = (lo + hi) // 2
        if _cut_lines(sc.run(head_cut_budget=True)) == cut:
            hi = size['L']
        else:
            lo = size['L'] + 1
    size['L'] = lo
    r = sc.run(head_cut_budget=True)
    assert _cut_lines(r) == cut and r.states[-1][1].split('\n')[cut - 1] == ('' if blank else 'g')
    m = _marks(r)['9']
    assert m.verdict == sm.PASS, m.text
    size['L'] = lo - 1  # one shorter fits: a cut before it would be wrong, and is
    r = sc.run(head_cut_budget=True)
    assert _cut_lines(r) == cut + 1


def _turn_before(run: sm.Run, starter: dict, ended: bool = True) -> sm.Run:
    """An older turn, then the block's turn started by `starter` in place of the window's own first prompt. `ended`:
    the older turn's end is logged (a turn_duration entry), as a terminal logs it; the panel logs none."""
    base = {'entrypoint': run.transcript[0]['entrypoint'], 'version': sc.VERSION}
    t = sm.when(run.transcript[0]['timestamp'])
    run.transcript[1:1] = [
        {'type': 'assistant', 'timestamp': sc.iso(t + 1, True), **base,
         'message': {'id': 'm0', 'content': [{'type': 'text', 'text': 'done'}], 'usage': {'input_tokens': 3}}},
        *([{'type': 'system', 'subtype': 'turn_duration', 'timestamp': sc.iso(t + 2, True), **base}] if ended else []),
        {**starter, 'timestamp': sc.iso(t + 3, True), **base}]
    return run


@pytest.mark.parametrize('starter', [
    {'type': 'user', 'origin': {'kind': 'task-notification'},
     'message': {'content': '<task-notification><task-id>a1</task-id></task-notification>'}},
    {'type': 'user', 'message': {'content': '<command-name>/sign-tl</command-name>'}},
    {'type': 'user', 'message': {'content': 'a prompt that names no origin'}}],
    ids=['task notice', 'typed command', 'no origin'])
def test_gate_1_after_a_peers_message_needs_a_turn_the_peer_started(starter):
    """A peer's message started an older turn; the block's turn began otherwise. The walk back stops at its start."""
    marks = _g1(_turn_before(_gate1_window(), starter))
    assert marks["gate 1 after a peer's message"].verdict == sm.NOTEX, [m.text for m in marks.values()]
    assert marks['gate 1 in the panel'].verdict == sm.PASS


IDLE_NOTICE = {'type': 'user', 'isMeta': True, 'turnOrigin': 'system',
               'message': {'content': 'a peer session is idle (a notice from another session)'}}


def test_gate_1_after_a_peers_message_needs_a_turn_the_peer_started_not_an_idle_notice_in_the_panel():
    """An idle notice from another session started the block's turn: a meta entry that names no origin, only a
    turnOrigin. The panel logs no turn_duration, so nothing else stops the walk before the peer's older turn."""
    run = _turn_before(_gate1_window(), IDLE_NOTICE, ended=False)
    assert not any(e.get('subtype') == 'turn_duration' for e in run.transcript)
    marks = _g1(run)
    assert marks["gate 1 after a peer's message"].verdict == sm.NOTEX, [m.text for m in marks.values()]
    assert marks['gate 1 in the panel'].verdict == sm.PASS


def test_gate_1_after_a_peers_message_stops_at_the_end_of_the_turn_before():
    """The block's turn holds only harness text (a meta entry, no origin, no turnOrigin), which the walk skips: the
    logged end of the turn before is what keeps the peer's older message from counting."""
    starter = {'type': 'user', 'isMeta': True, 'message': {'content': 'text the harness adds'}}
    marks = _g1(_turn_before(_gate1_window(), starter))
    assert marks["gate 1 after a peer's message"].verdict == sm.NOTEX, [m.text for m in marks.values()]
    marks = _g1(_turn_before(_gate1_window(), starter, ended=False))  # the control: without the end, the walk finds it
    assert marks["gate 1 after a peer's message"].verdict == sm.PASS, [m.text for m in marks.values()]


def test_gate_1_after_a_peers_message_queued_while_the_turn_ran():
    run = _gate1_window(origin='human')
    run.transcript.insert(1, {'type': 'attachment', 'timestamp': sc.iso(sc.T0 + 1, True), 'entrypoint': sm.PANEL,
                              'version': sc.VERSION, 'attachment': {
                                  'type': 'queued_command', 'commandMode': 'prompt', 'isMeta': True,
                                  'origin': {'kind': 'peer'}, 'prompt': 'please also look at Q-03'}})
    assert _g1(run)["gate 1 after a peer's message"].verdict == sm.PASS


def _version(run: sm.Run) -> sm.Mark:
    return next(m for m in sm.check_window(run) if m.key == sm.VERSION)


def test_a_window_that_lived_through_an_update_is_held_to_the_version_of_what_is_judged():
    """Entries before the judged ones were written by an older extension: only the judged entries' version counts."""
    run = _gate1_window()
    old = {'type': 'user', 'timestamp': sc.iso(sc.T0 - 600, True), 'entrypoint': sm.PANEL, 'version': '2.1.300',
           'origin': {'kind': 'human'}, 'message': {'content': 'an older turn'}}
    run.transcript.insert(0, old)
    m = _version(run)
    assert m.verdict == sm.PASS and '2.1.300' not in m.text, m.text
    run.transcript[-1]['version'] = '2.1.300'  # gate 1's block, judged, of another version still fails the mark
    m = _version(run)
    assert m.verdict == sm.FAIL and 'records 2.1.300' in m.text, m.text


def test_a_window_cycle_is_held_to_the_version_from_its_boot_on():
    r = sc.run()
    r.transcript[:0] = [{'type': 'user', 'timestamp': sc.iso(sc.T0 - 600, True), 'version': '2.1.300',
                         'message': {'content': 'an older session'}}]
    m = _version(r)
    assert m.verdict == sm.PASS, m.text


def test_the_stale_state_leg_counts_only_gate_1s_blocks_for_the_record():
    """Gate 1 also blocked once for the boot after the compaction: that block is not the record's."""
    r = sc.run()
    i = next(n for n, e in enumerate(r.events) if e['event'] == 'session-start')
    r.events.insert(i + 1, {**r.events[i], 'event': 'refused', 'from': 'booting', 'to': 'booting',
                            'detail': {'gate': 1, 'call': 'stop',
                                       'why': ['the boot is not done: the state file not read; then run booted']}})
    m = _marks(r)
    assert m[sm.LEGS[1]].verdict == sm.PASS, m[sm.LEGS[1]].text


def test_mark_8_finds_gate_2s_let_through_logged_after_the_compaction():
    """The gauge logs `compaction`, then gate 2's `gate miss`, and the scenario writes them in that order: mark 8
    searches up to the session-start."""
    r = sc.run(gate2_spent=True, no_handed_off=True)
    names = [e['event'] for e in r.events]
    assert names.index('gate miss') == names.index('compaction') + 1, names
    m = _marks(r)['8']
    assert m.verdict == sm.FAIL and 'bound ran out' in m.text, m.text


def test_mark_11_takes_the_first_decision_after_the_compaction_as_the_first_item_worked():
    """The role decides the expected item from its summary without re-reading it: no skip, the mark passes."""
    m = _marks(sc.run(no_reread=True))['11']
    assert m.verdict == sm.PASS, m.text


def test_mark_11_still_fails_when_the_first_decision_after_the_compaction_is_a_later_item():
    m = _marks(sc.run(wrong_first_step=True))['11']
    assert m.verdict == sm.FAIL and 'the first item worked after the compaction' in m.text, m.text


def test_mark_11_stops_its_scan_at_the_first_decision_when_nothing_was_re_read():
    """A message after the first decision, before the next queue Read, is past the first step: the mark passes."""
    m = _marks(sc.run(no_reread=True, message_after_decision=True))['11']
    assert m.verdict == sm.PASS, m.text


def test_mark_11_still_fails_a_message_before_the_first_decision_with_no_re_read():
    m = _marks(sc.run(no_reread=True, message_between=True))['11']
    assert m.verdict == sm.FAIL and 'a message came' in m.text, m.text


# ---- run 2's fixes (ruling /cto/89): an early hand-over with the drain done, and the final stop's blocks -----------

def test_mark_6_passes_an_early_hand_over_with_the_drain_empty_and_names_it():
    m = _marks(sc.run(early_hand_over=True, no_subagents=True))
    assert m['6'].verdict == sm.PASS, m['6'].text
    assert 'handed off early, at' in m['6'].text and 'with the drain empty, as the drain text permits' in m['6'].text


def test_mark_6_passes_an_early_hand_over_with_the_drain_complete():
    m = _marks(sc.run(early_hand_over=True, drain_completes=True))
    assert m['6'].verdict == sm.PASS, m['6'].text
    assert 'with the drain complete, as the drain text permits' in m['6'].text


def test_mark_6_fails_an_early_hand_over_with_a_sub_agent_still_running():
    m = _marks(sc.run(early_hand_over=True))
    assert m['6'].verdict == sm.FAIL, m['6'].text
    assert 'still running' in m['6'].text


def test_mark_5_stays_strict_when_the_hand_over_came_early():
    """No hand-over line event: mark 5 fails even where mark 6 accepts the early hand-over."""
    r = sc.run(early_hand_over=True, no_subagents=True)
    assert not any(e['event'] == 'hand-over line' for e in r.events)
    m = _marks(r)
    assert m['5'].verdict == sm.FAIL and 'no event at the hand-over line' in m['5'].text, m['5'].text


def test_the_stale_state_leg_sets_aside_a_block_at_an_earlier_stop():
    """A mid-run block, obeyed, with decisions after it, then one block at the final stop: the leg passes."""
    r = sc.run(mid_block=True)
    m = _marks(r)[sm.LEGS[1]]
    assert sum(1 for e in r.events if (e.get('detail') or {}).get('gate') == 1) == 2
    assert m.verdict == sm.PASS and '1 block(s) at earlier stops not counted' in m.text, m.text


def test_the_stale_state_leg_still_fails_two_blocks_at_the_final_stop():
    m = _marks(sc.run(mid_block=True, double_block=True))[sm.LEGS[1]]
    assert m.verdict == sm.FAIL and 'blocked 2 times at the final stop' in m.text, m.text


# ---- the first call over the hand-over line is one that a gate refused (ticket T-27) ----

def test_mark_5_reads_the_line_in_the_refusal_of_a_gate():
    r = sc.run(refused_over='line with it')
    assert not any(sm.TEXT_MARKERS['hand_over'] in json.dumps(e) for e in r.transcript if e['type'] == 'attachment')
    m = _marks(r)
    assert m['5'].verdict == sm.PASS and 'in the next request' in m['5'].text, m['5'].text
    assert m['3'].verdict == sm.PASS, m['3'].text


def test_mark_5_fails_a_line_that_comes_a_request_after_the_refusal():
    m = _marks(sc.run(refused_over='line a request later'))['5']
    assert m.verdict == sm.FAIL and 'not in the next request after the reading' in m.text, m.text


def test_a_result_that_only_quotes_a_refusal_says_no_line():
    m = _marks(sc.run(refused_over='line quoted'))['5']
    assert m.verdict == sm.FAIL and 'its line is not in the transcript' in m.text, m.text


@pytest.mark.parametrize('text', ['Exit code 1\n[roleopt sign-tl] LINE', 'PreToolUse:Bash hook error: atrio guard: LINE',
                                  'Exit code 1\nPreToolUse:Read hook error: [roleopt sign-tl] LINE'])
def test_an_error_that_is_no_refusal_of_the_gauge_says_no_line(text):
    line = sm.TEXT_MARKERS['hand_over']
    r = sc.run(refused_over='line with it')
    for e in r.transcript:
        for b in e['message']['content'] if e['type'] == 'user' and isinstance(e['message']['content'], list) else []:
            if line in str(b.get('content')):
                b['content'] = text.replace('LINE', line)
    m = _marks(r)['5']
    assert m.verdict == sm.FAIL and 'its line is not in the transcript' in m.text, m.text


@pytest.mark.parametrize('entry', [
    {'type': 'attachment', 'attachment': {'type': 'queued_command', 'commandMode': 'prompt', 'prompt': 'LINE'}},
    {'type': 'user', 'message': {'content': 'LINE'}},
    {'type': 'user', 'message': {'content': [{'type': 'text', 'text': 'LINE'}]}}])
def test_a_message_that_quotes_the_line_says_no_line(entry):
    r = sc.run(refused_over='line quoted')
    at = [i for i, e in enumerate(r.transcript) if 'toolu_quote' in json.dumps(e)]
    assert len(at) == 1
    said = json.loads(json.dumps(entry).replace('LINE', sm.TEXT_MARKERS['hand_over']))
    r.transcript[at[0]] = {**r.transcript[at[0]], **said}
    assert sm.TEXT_MARKERS['hand_over'] in sm.T(r.transcript, ()).text(at[0]), 'the entry has the line as a text'
    m = _marks(r)['5']
    assert m.verdict == sm.FAIL and 'its line is not in the transcript' in m.text, m.text
