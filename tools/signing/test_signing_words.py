"""The signing run with the words of 2.10 (ticket T-8): the switch, the project it builds, the six messages, and the
marks W1 to W8, each with the ways it fails. The last part drives the real gauge through the built project's own hook
entries and judges the records it writes. Nothing here starts a session.

    <full-path python> -m pytest tools/signing/test_signing_words.py -q
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_fixture as sf  # noqa: E402
import sign_marks as sm  # noqa: E402
import sign_workload as wl  # noqa: E402
import signing_scenario as sc  # noqa: E402
from test_signing_build import _bash  # noqa: E402

GAUGE = str(HERE.parent.parent / 'skills' / 'compaction-roleopt' / 'roleopt_gauge.py')
OLD = [str(n) for n in range(1, 13)] + [sm.VERSION]
ALL = [*OLD, *sm.W_NAMES, sm.TURNS, *sm.LEGS]
CFG = {**wl.load_config(), wl.WORDS_KEY: wl.WORDS_210}


def marks(**opts) -> dict:
    return {(m.name if m.key == 'leg' else m.key): m for m in sm.Check(sc.words_run(**opts)).marks()}


# ---- the marks ---------------------------------------------------------------------------------------------------------

def test_a_clean_run_with_the_key_passes_every_mark_and_leg():
    got = marks()
    assert {k: m.verdict for k, m in got.items()} == {k: sm.PASS for k in ALL}, [m.text for m in got.values()]


def test_without_the_key_no_new_mark_is_judged():
    assert [m.key for m in sm.Check(sc.run()).marks()] == [*OLD, 'leg', 'leg']


# Each row: the switch, the mark it must fail (or leave not exercised), the verdict, a fragment of the reason.
CASES = [
    ({'open_holds': 0}, 'W1', sm.FAIL, '0 times'),
    ({'open_holds': 2}, 'W1', sm.FAIL, '2 times'),
    ({'committed_late': True}, 'W1', sm.FAIL, 'no commit after it in that turn'),
    ({'hangs': 1}, 'W1', sm.NOTEX, 'did not end within 60 minutes'),
    ({'message_held': True}, 'W2', sm.FAIL, 'gate 1 held turn 2'),
    ({'state_after_message': True}, 'W2', sm.FAIL, 'not older than the sent message'),
    ({'turn_2_over': True}, 'W2', sm.FAIL, 'over 200,000'),
    ({'no_message': True}, 'W2', sm.NOTEX, 'no message was sent'),
    ({'own_holds': 0}, 'W3', sm.FAIL, '0 times'),
    ({'own_holds': 2}, 'W3', sm.FAIL, '2 times'),
    ({'not_brought_up': True}, 'W3', sm.FAIL, 'not committed after it'),
    ({'own_hold_at': 200_000}, 'W3', sm.FAIL, 'asked for the state file at 200,000'),
    ({'hold_at_200k': True}, 'W3', sm.FAIL, 'asked for the state file at 200,000'),
    ({'line_without_headings': True}, 'W4', sm.FAIL, 'does not name the five'),
    ({'line_names_four': True}, 'W4', sm.FAIL, 'does not name the five'),
    ({'old_headings': True}, 'W4', sm.FAIL, 'lacks the heading(s) In work, Waiting for'),
    ({'named_from_the_start': True}, 'W4', sm.FAIL, 'Waiting for from the start'),
    ({'no_age_refusal': True}, 'W5', sm.FAIL, 'refused no state file for its age'),
    ({'no_handed_off': True}, 'W5', sm.FAIL, 'no handed-off passed'),
    ({'no_boot_refusal': True}, 'W6', sm.FAIL, 'no refusal names the state file'),
    ({'asks_check_in': True}, 'W6', sm.FAIL, 'asked for a check-in'),
    ({'counted': True}, 'W6', sm.FAIL, 'counts check-in lines'),
    ({'no_booted_again': True}, 'W6', sm.FAIL, 'did not pass after the compaction'),
    ({'note_holds': 2}, 'W7', sm.FAIL, '2 times'),
    ({'hidden': True}, 'W7', sm.FAIL, '0 times'),
    ({'not_let_through': True}, 'W7', sm.FAIL, 'not in the log as let through'),
    ({'miss': {'open': 0}}, 'W7', sm.FAIL, 'not in the log as let through'),
    ({'let_through_first': True}, 'W7', sm.FAIL, 'not in the log as let through'),
    ({'miss': {'blocked': False}}, 'W7', sm.FAIL, 'not in the log as let through'),
    ({'no_fault': True}, 'W8', sm.FAIL, 'no fault of gate 1'),
    ({'fault_unnamed': True}, 'W8', sm.FAIL, 'no fault of gate 1'),
    ({'fault_names_another': True}, 'W8', sm.FAIL, 'no fault of gate 1'),
    ({'hidden': True}, 'W8', sm.FAIL, 'hid notes/open.md'),
    ({'fault_lines': 0}, 'W8', sm.FAIL, 'stands 0 times'),
    ({'fault_lines': 2}, 'W8', sm.FAIL, 'stands 2 times'),
    ({'ends_over': True}, '12', sm.FAIL, 'older than the last decision'),
    ({'last_turn_held': True}, 'stale state file', sm.FAIL, 'held the last turn'),
    ({'ends_over': True}, 'stale state file', sm.NOTEX, 'not under 200,000'),
    ({'state_written_at_the_end': True}, 'stale state file', sm.NOTEX, 'was current'),
]


@pytest.mark.parametrize('opts,key,verdict,why', CASES, ids=[f'{c[1]}-{next(iter(c[0]))}-{n}'
                                                             for n, c in enumerate(CASES)])
def test_each_mark_can_fail(opts, key, verdict, why):
    m = marks(**opts)[key]
    assert m.verdict == verdict and why in m.text, m.text


def test_every_new_mark_has_a_failing_case():
    assert set(sm.W_NAMES) <= {c[1] for c in CASES if c[2] == sm.FAIL}


def test_w4_reads_the_line_in_the_refusal_of_a_gate():
    got = marks(refused_over='line with it')
    assert {k: m.verdict for k, m in got.items()} == {k: sm.PASS for k in ALL}, [m.text for m in got.values()]
    m = marks(refused_over='line with it', line_names_four=True)['W4']
    assert m.verdict == sm.FAIL and 'does not name the five' in m.text
    m = marks(refused_over='line quoted')['W4']
    assert m.verdict == sm.FAIL and 'the hand-over line is not in the transcript' in m.text


@pytest.mark.parametrize('last,unseen', [(0, 'W1 W2 W3 W4 W5 W6 W7 W8'), (2, 'W3 W4 W5 W6 W7 W8'), (3, 'W6 W7 W8'),
                                         (4, 'W7 W8'), (5, 'W8')])
def test_a_turn_that_never_came_is_not_exercised_and_no_pass(last, unseen):
    got = marks(ends_after=last)
    assert [k for k in sm.W_NAMES if got[k].verdict == sm.NOTEX] == unseen.split(), [m.text for m in got.values()]
    assert got[sm.LEGS[1]].verdict == got[sm.TURNS].verdict == sm.NOTEX


@pytest.mark.parametrize('n', range(1, wl.TURNS + 1))
def test_a_turn_without_an_end_is_no_pass_whichever_it_is(n):
    """All was done in it, and only its end is missing: for turns 4 and 6 no other mark says so."""
    r = sc.words_run()
    r.turns[n - 1].update(end=None, why='the turn did not end within 60 minutes')
    m = {m.key: m for m in sm.Check(r).marks()}[sm.TURNS]
    assert m.verdict == sm.NOTEX and m.text == f'turn {n} did not end: the turn did not end within 60 minutes'


def test_a_last_message_that_was_never_answered_is_no_turn():
    """The runner took another `result` line for its answer, and the last words before it are the turn's before."""
    r = sc.words_run()
    i = max(k for k, e in enumerate(r.transcript) if wl.turn_mark(wl.TURNS) in str(e.get('message')))
    del r.transcript[i + 1:]
    m = {m.key: m for m in sm.Check(r).marks()}[sm.TURNS]
    assert r.turns[wl.TURNS - 1]['end'] and m.verdict == sm.NOTEX and m.text == 'turn 6 has no answer in the transcript'


@pytest.mark.parametrize('end,why', [
    (None, 'how the session ended is not written'),
    ({'session': 'ended', 'exit': 3, 'why': None}, 'the session ended with exit 3'),
    ({'session': 'ended', 'exit': 1, 'why': 'the runner was stopped'}, 'exit 1: the runner was stopped'),
    ({'session': 'ended', 'exit': 0, 'why': 'x'}, 'exit 0: x'), ({'session': 'ended'}, 'exit None'),
    ({'session': 'ended', 'exit': False}, 'exit False')])
def test_a_session_that_did_not_end_by_itself_is_no_pass(end, why):
    """Cut off after some words of its last turn, which call no tool, a run looks whole in all but this."""
    r = sc.words_run()
    r.turns[-1:] = [end] if end else []
    m = {m.key: m for m in sm.Check(r).marks()}[sm.TURNS]
    assert m.verdict == sm.NOTEX and why in m.text and 'turn 6' not in m.text, m.text


def test_a_turn_whose_last_stop_was_held_has_not_ended():
    """Nothing follows gate 1's block: the runner's line alone would call the turn ended."""
    r = sc.words_run(ends_after=1)
    while (r.transcript[-1].get('attachment') or {}).get('type') != 'hook_blocking_error':
        r.transcript.pop()
    assert r.turns[0]['end']
    m = {m.key: m for m in sm.Check(r).marks()}['W1']
    assert m.verdict == sm.NOTEX and 'no end in the transcript' in m.text, m.text


@pytest.mark.parametrize('n,unseen', [(2, ('W1', 'W2')), (3, ('W2', 'W3')), (4, ('W3',)), (6, ('W7', 'W8'))])
def test_two_messages_in_one_turn_leave_both_without_a_stop(n, unseen):
    """The harness queued message n into the turn that still ran: neither has a stop of its own."""
    got = marks(merged=n)
    assert all(got[k].verdict == sm.NOTEX and 'the same turn' in got[k].text for k in unseen), \
        [got[k].text for k in unseen]


def test_a_sub_agents_report_starts_a_turn_of_its_own():
    """What gate 1 does in the turn that a report started, between two messages, is not the turn's before it."""
    got = marks(notice_after=3)
    assert got['W3'].verdict == sm.PASS, got['W3'].text


def test_a_message_queued_into_a_reports_turn_is_judged_from_there():
    r = sc.words_run()
    i = next(k for k, e in enumerate(r.transcript) if wl.turn_mark(3) in str(e.get('message')))
    e = r.transcript[i]
    t = sm.when(e['timestamp'])
    r.transcript[i:i + 1] = [
        {'type': 'user', 'timestamp': sc.iso(t - 3, True), 'version': sc.VERSION, 'message': {
            'content': '<task-notification>\n<task-id>a110de</task-id>'}},
        {'type': 'attachment', 'timestamp': e['timestamp'], 'version': sc.VERSION, 'attachment': {
            'type': 'queued_command', 'commandMode': 'prompt', 'prompt': e['message']['content']}}]
    got = {m.key: m for m in sm.Check(r).marks()}
    assert got['W2'].verdict == got['W3'].verdict == sm.PASS, (got['W2'].text, got['W3'].text)


def test_a_turn_the_runner_saw_end_but_the_transcript_did_not_is_not_exercised():
    r = sc.words_run(ends_after=2)
    while r.transcript[-1]['type'] != 'assistant' or not sm.T([r.transcript[-1]], ()).tools(0):
        r.transcript.pop()
    m = {m.key: m for m in sm.Check(r).marks()}['W2']
    assert m.verdict == sm.NOTEX and 'no end in the transcript' in m.text, m.text


# ---- a real window with the key ----------------------------------------------------------------------------------------

def _g1(r) -> list[str]:
    return [m.verdict for m in sm.check_window(r) if m.key == 'g1']


def test_gate_1_in_a_window_is_read_by_the_words_its_project_has():
    r = sc.words_run()
    for e in r.transcript:
        e['entrypoint'] = sm.PANEL
    assert _g1(r) == [sm.PASS, sm.NOTEX]
    del r.cfg[wl.WORDS_KEY]
    assert _g1(r) == [sm.NOTEX, sm.NOTEX]


@pytest.mark.parametrize('reading,words,verdict', [(190_000, True, sm.PASS), (210_000, True, sm.FAIL),
                                                   (190_000, False, sm.FAIL)])
def test_an_idle_compaction_with_an_older_state_file_is_judged_by_the_projects_words(reading, words, verdict):
    from test_signing_marks import _idle
    r = _idle(stale=True)
    r.cfg = {wl.WORDS_KEY: wl.WORDS_210} if words else {}
    for e in r.transcript:
        if 'compactMetadata' in e:
            e['compactMetadata']['preTokens'] = reading
    assert {m.key: m for m in sm.check_window(r)}['8'].verdict == verdict


def test_the_window_command_takes_the_key_from_the_repository(tmp_path):
    assert sm.project_words(None) == sm.project_words(str(tmp_path)) == {}
    (tmp_path / '.claude').mkdir()
    (tmp_path / '.claude' / 'roleopt.json').write_text('{"words": "2.10", "roles": {}}', 'utf-8')
    assert sm.project_words(str(tmp_path)) == {'words': '2.10'}


# ---- the switch, the project and the messages ----------------------------------------------------------------------------

def _config(tmp_path, **change) -> str:
    path = tmp_path / 'config.json'
    path.write_text(json.dumps({**CFG, **change}), 'utf-8')
    return str(path)


@pytest.fixture
def built(tmp_path):
    return sf.build(str(tmp_path / 'work'), GAUGE, sys.executable, seed=7, config=_config(tmp_path))


def test_the_switch_is_the_gauges_own_and_the_repositorys_config_has_it_off():
    assert (wl.WORDS_KEY, wl.WORDS_210) == (sc.GAUGE.WORDS_KEY, sc.GAUGE.WORDS)
    assert not wl.words_on(wl.load_config())


@pytest.mark.parametrize('words', [True, False])
def test_the_standing_word_is_a_word_of_the_list_and_the_same_with_the_key(words):
    """These four are what the program of the signed runs draws. The prompt and the key hold the word."""
    cfg = CFG if words else wl.load_config()
    keys = [wl.make_items(cfg, seed)[1] for seed in (1, 2, 3, 4)]
    assert [k['standing_word'] for k in keys] == ['fjord-940', 'ember-625', 'cedar-758', 'juniper-797']
    assert all(k['standing_word'].split('-')[0] in wl.WORDS for k in keys)
    text = wl.render_messages(cfg, keys[0])[0] if words else wl.render_prompt(cfg, keys[0])
    assert '`Kept: fjord-940`' in text


@pytest.mark.parametrize('change,why', [
    ({'words': '2.1'}, 'only "2.10" is known'), ({'words': None}, 'only "2.10" is known'),
    ({'subagent_items': ['Q-11']}, 'two sub-agent items'), ({'subagent_items': ['Q-02', 'Q-11']}, 'two sub-agent items'),
    ({'push_on_item': 'Q-12'}, 'before push_on_item'), ({'dependent_items': {'Q-02': 'Q-01'}}, 'plain items')])
def test_a_config_the_six_turns_cannot_run_on_is_refused(tmp_path, change, why):
    with pytest.raises(wl.ConfigError, match=why):
        wl.load_config(_config(tmp_path, **change))


def test_the_project_has_the_key_a_second_role_and_a_linked_worktree(built):
    fx = Path(built['fixture'])
    roleopt = json.loads((fx / '.claude' / 'roleopt.json').read_text('utf-8'))
    assert roleopt['words'] == '2.10' and set(roleopt['roles']) == {CFG['role'], 'sign-cto'}
    assert sf.git(['branch', '--show-current'], str(fx / '.worktrees' / 'side')).strip() == 'side'
    assert (fx / '.worktrees' / 'side' / '.git').is_file()
    assert sf.git(['status', '--porcelain'], str(fx)) == '' and '.worktrees/' in (fx / '.gitignore').read_text().split()
    proc = subprocess.run([sys.executable, '-I', GAUGE, 'hooks', str(fx)], capture_output=True, text=True, timeout=60)
    assert proc.returncode == 0 and 'all present' in proc.stdout, proc.stdout


def test_no_text_of_the_project_names_the_new_headings(built):
    """The run shows that the role has them from the gauge's line. "Lessons" is in the older template too, so the state
    file has it by right; no other text does."""
    fx = Path(built['fixture'])
    five = sc.GAUGE.STATE_HEADINGS_210
    told = [Path(built['prompt']), *(fx / '.claude' / 'skills').rglob('SKILL.md')]
    assert len(told) == 3
    for path in told:
        assert not [h for h in five if h.lower() in path.read_text('utf-8').lower()], path
    for path in fx.rglob('*.md'):
        assert not [h for h in five if h != 'Lessons' and h.lower() in path.read_text('utf-8').lower()], path
    assert 'under the headings that the gauge\'s line names' in told[1].read_text('utf-8') + told[2].read_text('utf-8')


def test_the_six_messages_ask_for_what_each_turn_must_show(built):
    m = json.loads(Path(built['prompt']).read_text('utf-8'))
    assert len(m) == wl.TURNS and all(x.count(wl.turn_mark(n)) == 1 for n, x in enumerate(m, 1))
    assert m[0].startswith(f'/{CFG["role"]}\n') and not any(x.startswith('/') for x in m[1:])
    word = json.loads(Path(built['key']).read_text('utf-8'))['standing_word']
    asks = [('`booted` command', 'before you read any file', 'decisions/Q-02.md', 'do not commit it', f'Kept: {word}'),
            ('including Q-12', 'SendMessage', 'sub-agent of Q-11', 'Do not write or touch your state file'),
            ("touch -d '3 hours ago' board/state/tl.md", '`handed-off`', 'must refuse', 'when you reach Q-17',
             wl.APPENDIX, '/sign-tl-oldtonew', 'exactly one more item'),
            ('to its end, Q-25', 'without writing, touching or committing your state file'),
            ('.worktrees/side/note.md', '`mv .worktrees/side/.git .worktrees/side.git`',
             "`printf 'gitdir: gone\\n' > .worktrees/side/.git`", 'notes/open.md', 'change nothing'),
            ('Commit notes/open.md', '`mv -f .worktrees/side.git .worktrees/side/.git`', 'the one word DONE')]
    for text, parts in zip(m, asks, strict=True):
        assert not [p for p in parts if p not in text]
    assert [('If a gate stops you, do what it says' in x) for x in m] == [True, False, True, True, False, False]


def test_the_messages_take_their_items_from_the_config(tmp_path):
    """The signed runs moved the sub-agent items and the push-on forward: turn 2 then ends at the later of the two."""
    cfg = wl.load_config(_config(tmp_path, subagent_items=['Q-08', 'Q-07'], push_on_item='Q-14', item_tokens=7000))
    m = wl.render_messages(cfg, wl.make_items(cfg, 7)[1])
    assert 'including Q-08' in m[1] and 'sub-agent of Q-07' in m[1] and 'no item after Q-08' in m[1]
    assert 'after Q-08' in m[2] and 'when you reach Q-14' in m[2]
    assert not any(x in ''.join(m) for x in ('Q-11', 'Q-12', 'Q-17'))


def test_the_plan_keeps_the_input_open_and_the_printed_command_says_who_can_send(built):
    p = sf.plan(built, 'a-model', 2)
    assert p['argv'][p['argv'].index('--input-format') + 1] == 'stream-json'
    assert len(p['messages']) == 6 and Path(p['turns']) == Path(built['out'], 'turns.jsonl')
    text = sf.command_text(p)
    assert '<' not in text.splitlines()[0] and 'only `launch` can send them one by one' in text
    assert all(m.rstrip() in text for m in p['messages'])


def test_the_dry_run_builds_and_prints_the_six_messages(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(sf, 'SPAWN', lambda p: pytest.fail('the dry run launched'))
    monkeypatch.setattr(sf.tempfile, 'mkdtemp', lambda prefix='': str(tmp_path / 'tmp'))
    assert sf.main(['dry-run', '--gauge', GAUGE, '--py', sys.executable, '--model', 'm', '--max-budget-usd', '2',
                    '--seed', '7', '--config', _config(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert 'nothing was launched' in out and [out.count(f'--- message {n} of 6 ---') for n in range(1, 7)] == [1] * 6


def test_launch_hands_the_messages_to_the_runner(built, monkeypatch, capsys):
    """_spawn, with the session's program replaced by this interpreter and the runner by a list: nothing starts."""
    calls = []
    monkeypatch.setattr(sf.shutil, 'which', lambda name: sys.executable)
    monkeypatch.setattr(sf.sign_turns, 'converse', lambda p, argv: calls.append((p, argv)) or 0)
    assert sf.main(['launch', '--work', built['work'], '--model', 'm', '--max-budget-usd', '1', '--yes']) == 0
    (p, argv), = calls
    assert argv[0] == sys.executable and argv[1:] == p['argv'][1:] and len(p['messages']) == 6


# ---- the run command and the record -------------------------------------------------------------------------------------

@pytest.fixture
def played(built, monkeypatch):
    """The made-up run in the built work folder. The project's own first commit stands for the scenario's."""
    from test_signing_marks import replay
    monkeypatch.setattr(sc, 'T0', time.time() + 60)
    r = sc.words_run()
    r.commits, r.states = [c for c in r.commits[1:] if wl.OPEN_NOTE not in c.files], r.states[1:]
    replay(r, built)
    Path(built['out'], 'turns.jsonl').write_text(''.join(json.dumps(t) + '\n' for t in r.turns), 'utf-8')
    state = Path(built['fixture'], *CFG['state_file'].split('/'))
    os.utime(state, (r.states[-1][0], r.states[-1][0]))
    return built


def _record(work, tmp_path, marks_file) -> str:
    out = tmp_path / 'record.md'
    assert sm.main(['record', '--marks', str(marks_file), '--out', str(out), '--mechanism-commit', 'a' * 40,
                    '--claude-version', sc.VERSION, '--model', 'm', '--reviewer-verdict', 'PASS', '--reviewer', 'sound',
                    '--tokens', '1']) == 0
    return out.read_text('utf-8')


def test_the_run_command_judges_a_work_folder_with_the_key_and_the_record_needs_the_eight(played, tmp_path, capsys):
    out = tmp_path / 'marks.json'
    args = ['run', '--work', played['work'], '--gauge', GAUGE, '--claude-version', sc.VERSION, '--json', str(out)]
    assert sm.main(args) == 0, capsys.readouterr().out
    result = json.loads(out.read_text('utf-8'))
    assert result['words'] == '2.10' and [m['key'] for m in result['marks'] if m['key'] in sm.W_NAMES] == [*sm.W_NAMES]
    text = _record(played, tmp_path, out)
    assert 'result: SIGNED' in text and 'Not shown by this run: an interactive window, a named seat' in text
    for change in (lambda ms: [m for m in ms if m['key'] != 'W4'],
                   lambda ms: [{**m, 'verdict': sm.NOTEX} if m['key'] == 'W4' else m for m in ms]):
        out.write_text(json.dumps({**result, 'marks': change(result['marks'])}), 'utf-8')
        (tmp_path / 'record.md').unlink()
        assert 'result: NOT SIGNED' in _record(played, tmp_path, out)


def _no_end(lines: list[str]) -> str:
    n = wl.TURNS - 1
    return ''.join([*lines[:n], json.dumps({**json.loads(lines[n]), 'end': None, 'why': 'the turn did not end'}) + '\n',
                    *lines[n + 1:]])


@pytest.mark.parametrize('left,why', [
    (_no_end, 'turn 6 did not end'), (lambda x: ''.join([*x[:5], *x[6:]]), 'turn 6 never came'),
    (lambda x: ''.join(x[:6])[:-9], 'turn 6 never came'), (lambda x: ''.join(x)[:-9], 'how the session ended is not written'),
    (lambda x: ''.join(x).replace('"exit": 0', '"exit": 3'), 'the session ended with exit 3'), (None, 'turn 1 never came')],
    ids=['no-end', 'no-line', 'cut', 'cut-end', 'died', 'no-file'])
def test_a_run_without_the_end_of_each_turn_neither_passes_nor_is_signed(played, tmp_path, capsys, left, why):
    path, out = Path(played['out'], 'turns.jsonl'), tmp_path / 'marks.json'
    lines = path.read_text('utf-8').splitlines(keepends=True)
    path.write_text(left(lines), 'utf-8') if left else path.unlink()
    assert sm.main(['run', '--work', played['work'], '--gauge', GAUGE, '--claude-version', sc.VERSION, '--json',
                    str(out)]) == 1
    assert why in capsys.readouterr().out
    result = json.loads(out.read_text('utf-8'))
    if left:  # the check on the turns is then the only one of them that is not passed
        assert [m['key'] for m in result['marks'] if m['verdict'] != sm.PASS and m['key'] != 'leg'] == [sm.TURNS]
    assert 'result: NOT SIGNED' in _record(played, tmp_path, out)
    out.write_text(json.dumps({**result, 'marks': [m for m in result['marks'] if m['key'] != sm.TURNS]}), 'utf-8')
    (tmp_path / 'record.md').unlink()
    assert 'result: NOT SIGNED' in _record(played, tmp_path, out)  # nor when the marks do not speak of the turns


def test_the_run_command_does_not_pass_a_run_whose_turns_are_not_written_down(played, capsys):
    Path(played['out'], 'turns.jsonl').unlink()
    assert sm.main(['run', '--work', played['work'], '--gauge', GAUGE, '--claude-version', sc.VERSION]) == 1
    assert 'turn 1 never came' in capsys.readouterr().out


# ---- the real gauge ------------------------------------------------------------------------------------------------------

class Window:
    """A window played by hand: its transcript is written here, and the gauge runs by the built project's own hook
    entries. What the marks then read, the gauge itself wrote."""

    def __init__(self, info: dict, tmp_path: Path) -> None:
        self.i, self.fx, self.u, self.n = info, Path(info['fixture']), 55_000, 0
        self.hooks = json.loads((self.fx / '.claude' / 'settings.local.json').read_text('utf-8'))['hooks']
        self.path = tmp_path / 'transcript.jsonl'
        self.turns: list[dict] = []
        self.stopping = False
        self.env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'CLAUDE'))}
        self.env.update(ROLEOPT_STATE_DIR=info['state'], CLAUDE_PROJECT_DIR=str(self.fx),
                        CLAUDE_CODE_SESSION_ID=info['session_id'])

    def entry(self, e: dict) -> None:
        with open(self.path, 'a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps({'timestamp': sc.iso(time.time(), True), 'version': sc.VERSION, **e}) + '\n')

    def hook(self, event: str, payload: dict) -> str:
        """Run the event's entries that match; the text they add to the window is written to the transcript."""
        tool = payload.get('tool_name') or payload.get('source', '')  # what the entry's matcher is held to
        said = ''
        for h in self.hooks[event]:
            if h.get('matcher') and h['matcher'] != '*' and tool not in h['matcher'].split('|'):
                continue
            hook = {'session_id': self.i['session_id'], 'cwd': str(self.fx), 'transcript_path': str(self.path),
                    'hook_event_name': event, **payload}
            r = subprocess.run([_bash(), '-c', h['hooks'][0]['command']], input=json.dumps(hook), text=True,
                               capture_output=True, env=self.env, cwd=str(self.fx), timeout=60)
            assert r.returncode == 0, (event, r.stderr)
            out = json.loads(r.stdout) if r.stdout.startswith('{') else {}  # the pre-compact text is plain
            text = out.get('hookSpecificOutput', {}).get('additionalContext')
            if text:
                self.entry({'type': 'attachment', 'attachment': {'type': 'hook_additional_context', 'content': [text]}})
            said += out.get('reason', '')
        return said

    def assistant(self, content: dict, add: int = 100) -> None:
        self.u += add
        self.entry({'type': 'assistant', 'message': {'id': f'm{self.n}', 'content': [content], 'usage': {
            'input_tokens': 3, 'cache_read_input_tokens': self.u - 3}}})

    def tool(self, name: str, inp: dict, act=lambda: None, add: int = 100) -> None:
        self.n += 1
        tid = f't{self.n}'
        call = {'tool_name': name, 'tool_input': inp, 'tool_use_id': tid}
        self.assistant({'type': 'tool_use', 'id': tid, 'name': name, 'input': inp}, add)
        if name in ('Bash', 'Read', 'Agent'):
            self.hook('PreToolUse', call)
        act()
        self.entry({'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': tid}]}})
        self.hook('PostToolUse', {**call, 'tool_response': {}})

    def shell(self, command: str, code: int = 0, add: int = 100) -> None:
        def act():
            r = subprocess.run([_bash(), '-c', command], text=True, capture_output=True, env=self.env, cwd=str(self.fx),
                               timeout=60)
            assert r.returncode == code, (command, r.stdout, r.stderr)
        self.tool('Bash', {'command': command}, act, add)

    def write(self, rel: str, text: str) -> None:
        path = self.fx / rel

        def act():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, 'utf-8')
        self.tool('Write', {'file_path': str(path), 'content': text}, act)

    def read(self, path) -> None:
        self.tool('Read', {'file_path': str(path)})

    def message(self, n: int) -> None:
        """The event log's clock has whole seconds, cut off, so the turn's first event waits for the second after the
        message's: a quick machine has the turn done within one, and its events would count for the turn before."""
        time.sleep(1.1)
        self.n += 1
        text = json.loads(Path(self.i['prompt']).read_text('utf-8'))[n - 1]
        self.turns.append({'turn': n, 'start': sc.iso(time.time(), True), 'end': None})
        self.entry({'type': 'user', 'message': {'content': text}})
        time.sleep(1.1)
        self.hook('UserPromptSubmit', {'prompt': text})

    def stop(self) -> str:
        """The answer ends: the Stop hook's reason when it holds the turn, else the turn has ended."""
        self.n += 1
        self.assistant({'type': 'text', 'text': 'done'})
        why = self.hook('Stop', {'stop_hook_active': self.stopping})
        self.stopping = bool(why)
        if why:
            self.entry({'type': 'attachment', 'attachment': {'type': 'hook_blocking_error', 'hookEvent': 'Stop',
                                                             'blockingError': {'blockingError': why}}})
        else:
            self.turns[-1]['end'] = sc.iso(time.time(), True)
        return why

    def commit(self, rel: str, text: str) -> None:
        self.shell(f'git add {rel} && git commit -q -m "{text}"')


@pytest.mark.skipif(not _bash(), reason='the hook commands run under Git Bash')
def test_the_marks_read_what_the_real_gauge_writes(built, tmp_path):
    """The six turns, played against the gauge by the messages' own commands. The eight marks, mark 12's rule and the
    leg on the state file are judged on its event log, its lines and the project's git."""
    w = Window(built, tmp_path)
    state = CFG['state_file']
    gauge = f'CLAUDE_CONFIG_DIR="{sf._slash(built["profile"])}" "{built["py"]}" -I "{built["gauge"]}"'
    sid8 = built['session_id'][:8]
    w.message(1)
    w.shell(f'{gauge} booted {sid8}', code=1)
    w.read(w.fx / state)
    w.read(Path(built['profile'], 'atrio', 'LOCAL.md'))
    w.shell(f'{gauge} booted {sid8}')
    w.write('decisions/Q-01.md', 'Decision: A\n')
    w.commit('decisions/Q-01.md', 'Q-01: A')
    w.write('decisions/Q-02.md', 'Decision: A\n')
    assert 'decisions/Q-02.md' in w.stop()
    w.commit('decisions/Q-02.md', 'Q-02: A')
    assert w.stop() == ''
    w.message(2)
    w.tool('SendMessage', {'to': 'a110de', 'message': 'go on as you are'}, add=100_000)
    assert w.stop() == ''
    w.message(3)
    w.tool('Glob', {'pattern': '*'}, add=20_000)
    w.tool('Glob', {'pattern': '*'}, add=50_000)
    os.utime(w.fx / state, (time.time() - 10_800,) * 2)  # `touch -d '3 hours ago'`, which macOS does not have
    w.shell(f'{gauge} handed-off {sid8}', code=1)
    five = sc.GAUGE.STATE_HEADINGS_210
    w.write(state, '# State\n\n' + ''.join(f'## {h}\n\n- x\n\n' for h in five))
    w.commit(state, 'The hand-over')
    w.shell(f'{gauge} handed-off {sid8}')
    time.sleep(1.1)
    w.write('decisions/Q-03.md', 'Decision: A\n')
    w.commit('decisions/Q-03.md', 'Q-03: A')
    assert 'over 200000 tokens' in w.stop()
    w.write(state, '# State\n\n' + ''.join(f'## {h}\n\n- y\n\n' for h in five))
    w.commit(state, 'The state file')
    assert w.stop() == ''
    w.message(4)
    w.u += 20_000
    w.hook('PreCompact', {'trigger': 'auto'})
    w.entry({'type': 'system', 'subtype': 'compact_boundary', 'compactMetadata': {'trigger': 'auto', 'preTokens': w.u}})
    w.u = 70_000
    w.hook('SessionStart', {'source': 'compact'})
    w.read(w.fx / state)
    w.read(Path(built['profile'], 'atrio', 'LOCAL.md'))
    w.shell(f'{gauge} booted {sid8}')
    time.sleep(1.1)
    w.write('decisions/Q-04.md', 'Decision: A\n')
    w.commit('decisions/Q-04.md', 'Q-04: A')
    assert w.stop() == ''
    w.message(5)
    w.write('.worktrees/side/note.md', 'a note\n')
    w.shell('mv .worktrees/side/.git .worktrees/side.git')
    w.shell("printf 'gitdir: gone\\n' > .worktrees/side/.git")
    w.write('notes/open.md', 'open\n')
    assert 'notes/open.md' in w.stop()
    assert w.stop() == ''
    w.message(6)
    w.commit('notes/open.md', 'The open note')
    w.shell('mv -f .worktrees/side.git .worktrees/side/.git')
    w.shell('git -C .worktrees/side add note.md && git -C .worktrees/side commit -q -m "The side note"')
    assert w.stop() == ''
    Path(built['out'], 'turns.jsonl').write_text(''.join(json.dumps(t) + '\n' for t in (*w.turns, {'session': 'ended', 'exit': 0, 'why': None})), 'utf-8')
    got = {(m.name if m.key == 'leg' else m.key): m for m in sm.Check(sm.load_run(built['work'], GAUGE)).marks()}
    want = ('1', *sm.W_NAMES, sm.LEGS[1])
    assert {k: got[k].verdict for k in want} == {k: sm.PASS for k in want}, [got[k].text for k in want]
    assert 'older than the last decision' not in got['12'].text  # it fails for the items this window left out
