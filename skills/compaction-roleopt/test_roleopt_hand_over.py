"""The hand-over and the boot with the words of 2.10 (ticket T-7): the hand-over line names the state file and its five
parts, gate 3 takes them or today's headings whole, the drain asks for a commit, and a boot ends without check-ins.
The switch is a key at the top of .claude/roleopt.json; without it every line, refusal and written byte is today's.

    <full-path python> -m pytest test_roleopt_hand_over.py -q
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from typing import Any

import pytest

import test_roleopt_gates
import test_roleopt_gates_phase2
from test_roleopt_gates import (HAND, HEADINGS, SCRIPT, WARN, G, _gauge, at_the_line, boot_steps, fresh,  # noqa: F401
                                g, gated, handed, state_text)
from test_roleopt_gates_phase2 import boom, load, main_in, stop, working
from test_roleopt_turn_end import words

BASE = '982237867f9a54c676a9240e5552cb6013094002'  # main before this change
FIVE = ['In work', 'Waiting for', 'Decided, and where', 'Known and written nowhere', 'Lessons']
FIVE_SAID = '"In work", "Waiting for", "Decided, and where", "Known and written nowhere", "Lessons"'
SENTENCE = f' Write board/state/tl.md in place under these headings: {FIVE_SAID}.'
DRAIN = ('Drain your sub-agents now: start no new sub-agent; send each running one, by its id, one line: finish your '
         'current phase, {}, put your report in your last commit message, and end your turn. Never stop one from your '
         'side, since a stopped sub-agent cannot be resumed. Hand over when all have ended, or at the hand-over line, '
         'or 40 minutes after this warning, whichever comes first. Write each sub-agent\'s id, branch and phase in '
         'your state file: ids, not names.')
KEYS = [None, '2.10']


def the_line(sid: str) -> str:
    """Today's hand-over line, letter for letter."""
    exe, gauge = (x.replace(os.sep, '/') for x in (sys.executable, os.path.abspath(SCRIPT)))
    cmd = f'{exe} {gauge}' if ' ' not in exe + gauge else f'(in Bash) "{exe}" "{gauge}"'
    return (f'[roleopt demo-tl] context {HAND} tokens used, past the hand-over line ({HAND} tokens): at the next safe '
            f'step run /demo-tl-oldtonew in place. It ends by running: {cmd} handed-off {sid[:8]}. The compaction '
            'follows, and this window boots again as /demo-tl.')


# ---- the hand-over line ----

@pytest.mark.parametrize('key', KEYS)
def test_the_line_names_the_state_file_and_the_five_after_all_of_todays(g: G, key: Any) -> None:
    words(g, key)
    working(g, 'L1')
    g.said('post-tool', 'L1', WARN)
    want = the_line('L1') + (SENTENCE if key else '')
    assert g.said('post-tool', 'L1', HAND) == want
    assert g.said('prompt', 'L1', HAND, prompt='go on') == want, 'said again at each prompt'


@pytest.mark.parametrize('key', KEYS)
def test_a_line_reached_in_one_jump_ends_with_the_drain(g: G, key: Any) -> None:
    words(g, key)
    working(g, 'L2')
    assert g.said('post-tool', 'L2', HAND) == (
        the_line('L2') + (SENTENCE if key else '') + ' ' + DRAIN.format('commit' if key else 'push'))


@pytest.mark.parametrize('key', KEYS)
def test_the_drain_at_the_short_step_line_asks_for_a_commit(g: G, key: Any) -> None:
    words(g, key)
    working(g, 'L3')
    said = g.said('post-tool', 'L3', WARN)
    assert said.endswith('before it is read. ' + DRAIN.format('commit' if key else 'push'))
    assert 'under these headings' not in said


def test_the_line_and_the_gate_ask_for_a_roles_own_headings(tmp_path: Path) -> None:
    g = G(tmp_path, state_headings=['Ledger', 5, ' ', 'Decisions'])
    words(g)
    at_the_line(g, 'L4')
    assert g.said('prompt', 'L4', HAND, prompt='go on').endswith(
        ' Write board/state/tl.md in place under these headings: "Ledger", "Decisions".')
    for text in (state_text(20), state_text(20, headings=FIVE)):  # neither list stands in for the role's own
        fresh(g, text)
        assert 'headings "Ledger"' in handed(g, 'L4').stderr
    fresh(g, state_text(20, headings=['Ledger', 'Decisions']))
    assert handed(g, 'L4').returncode == 0


def test_a_role_with_no_headings_or_no_state_file_gets_todays_line(tmp_path: Path) -> None:
    for i, spec in enumerate(({'state_headings': [5]}, {'state_file': None})):
        (tmp_path / str(i)).mkdir()
        g = G(tmp_path / str(i), **spec)
        words(g)
        at_the_line(g, 'L5')
        assert g.said('prompt', 'L5', HAND, prompt='go on') == the_line('L5')
        assert not g.named('L5', 'gate fault')


def named_seat(tmp: Path) -> G:
    g = G(tmp, state_file='board/state/{seat}.md', named=True)
    words(g)
    return g


def test_a_named_seats_line_names_its_own_file(tmp_path: Path) -> None:
    g = named_seat(tmp_path)
    g.said('prompt', 'N1', prompt='/demo-tl second')
    g.cli('booted', 'N1', sid='N1')
    assert (' Write board/state/tl-second.md in place under these headings: ' + FIVE_SAID + '.') in g.said(
        'post-tool', 'N1', HAND)


def test_a_window_that_holds_no_seat_gets_the_line_without_the_sentence(tmp_path: Path) -> None:
    g = named_seat(tmp_path)
    at_the_line(g, 'N2')
    st = g.state('N2')
    del st['seat']  # as a claim that failed leaves it
    g.put('N2', st)
    assert g.said('prompt', 'N2', HAND, prompt='go on') == the_line('N2')


def test_a_fault_in_the_sentence_leaves_the_line_and_goes_to_the_log(
        g: G, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    words(g)
    at_the_line(g, 'L6')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'wanted_headings', boom)
    hook = {'session_id': 'L6', 'cwd': str(g.proj), 'transcript_path': str(g.transcript), 'prompt': 'go on'}
    code, out, _ = main_in(mod, monkeypatch, capsys, 'prompt', hook)
    assert code == 0 and the_line('L6') in out and 'under these headings' not in out
    assert out.count('gate 3 failed (RuntimeError: forced)') == 1 and 'said without the headings' in out
    assert g.named('L6', 'gate fault')[-1]['detail']['gate'] == 3


# ---- gate 3 ----

@pytest.mark.parametrize(('key', 'headings', 'lacking'), [
    ('2.10', FIVE, None),
    ('2.10', HEADINGS, None),
    ('2.10', HEADINGS + FIVE, None),
    ('2.10', FIVE[:2] + HEADINGS[:6], '"Decided, and where", "Known and written nowhere", "Lessons"'),
    ('2.10', HEADINGS[1:], '"In work", "Waiting for", "Decided, and where", "Known and written nowhere"'),
    ('2.10', [], FIVE_SAID),
    (None, HEADINGS, None),
    (None, FIVE, '"Decisions", "Work in flight", "Messages received", "Messages sent" and 6 more'),
])
def test_the_hand_over_takes_the_five_or_todays_headings_whole(g: G, key: Any, headings: list[str],
                                                               lacking: str | None) -> None:
    words(g, key)
    at_the_line(g, 'H1')
    fresh(g, state_text(30, headings=headings))
    r = handed(g, 'H1')
    if lacking is None:
        assert r.returncode == 0, r.stderr
    else:
        assert r.returncode == 1 and f"The state file board/state/tl.md: it lacks the template's headings {lacking}: " \
                                     'add them. Then run handed-off again.' in r.stderr


def test_the_other_reasons_stand_beside_the_five(g: G) -> None:
    words(g)
    at_the_line(g, 'H2')
    g.write_state(state_text(300, headings=FIVE[1:]))
    os.utime(g.sfile, (1_000_000_000, 1_000_000_000))
    assert handed(g, 'H2').returncode == 1
    assert [w.split(':')[0] for w in g.named('H2', 'refused')[-1]['detail']['why']] == [
        'it was last written before the short-step line', "it lacks the template's headings \"In work\"",
        'it has 300 lines, far over its cap of about 150', 'it is not committed']


# ---- the boot ----

def test_a_boot_that_sent_no_message_ends_with_no_count(tmp_path: Path) -> None:
    g = gated(tmp_path)
    words(g)
    g.boot('B1')
    why = stop(g, 'B1')
    assert 'the boot is not done' in why and 'check-in' not in why
    r = g.cli('booted', 'B1', sid='B1')
    assert r.returncode == 1 and [w.split(':')[0] for w in g.named('B1', 'refused')[-1]['detail']['why']] == [
        'the state file board/state/tl.md has not been read to its end from line 1',
        'the installation profile has not been read']
    g.tool('B1', 'Read', file_path=str(g.sfile))
    g.tool('B1', 'Read', file_path=str(g.profile))
    r = g.cli('booted', 'B1', sid='B1')
    assert (r.returncode, r.stdout) == (0, "roleopt: session B1 marked booted: the boot's checks passed\n")
    assert g.named('B1', 'booted')[-1]['detail'] == {'checks': 'passed'}
    assert 'check-in' not in g.cli('check', 'B1').stdout


def test_the_other_checks_of_a_boot_are_asked_for_as_today(tmp_path: Path) -> None:
    g = gated(tmp_path)
    words(g)
    g.boot('B2')
    boot_steps(g, 'B2')
    seat = g.proj / '.claude' / 'atrio' / 'seats' / 'tl.json'
    seat.write_text(seat.read_text('utf-8').replace('B2', 'someone-else'), 'utf-8')
    assert 'the tl seat file does not name this session' in g.cli('booted', 'B2', sid='B2').stderr


def test_without_the_key_the_check_ins_are_asked_for_and_counted(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B3')
    g.tool('B3', 'Read', file_path=str(g.sfile))
    g.tool('B3', 'Read', file_path=str(g.profile))
    assert ('0 of 2 check-in lines have been sent: send one line to each other role whose window is open'
            in g.cli('booted', 'B3', sid='B3').stderr)
    assert g.cli('booted', 'B3', sid='B3').stdout == (
        "roleopt: session B3 marked booted: the boot's checks passed (0 of 2 check-in lines sent: a note)\n")
    assert g.named('B3', 'booted')[-1]['detail'] == {'checks': 'passed', 'sent': 0, 'others': 2}


# ---- without the key, old against new ----

def story(g: G) -> list[Any]:
    """A named seat's window and a plain one, each from its boot to its next boot: every answer, and at the end every
    file the gauge wrote."""
    said: list[Any] = []

    def run(*args: str, sid: str) -> None:
        r = g.cli(*args, sid=sid)
        said.append((args, r.returncode, r.stdout, r.stderr))
    for sid, typed, jump in (('S1', '/demo-tl second', False), ('S2', '/demo-tl', True), ('S3', '/demo-cto', False)):
        sfile = g.proj / 'board' / 'state' / {'S1': 'tl-second.md', 'S2': 'tl.md', 'S3': 'cto.md'}[sid]

        def put(text: str, late: int = 0) -> None:
            sfile.write_text(text, 'utf-8')
            t = int(sfile.stat().st_mtime) + late
            os.utime(sfile, (t, t))
        put(state_text())
        said.append(g.said('prompt', sid, prompt=typed))
        run('booted', sid, sid=sid)
        said.append(stop(g, sid))
        said.append(g.tool(sid, 'Read', file_path=str(sfile)))
        said.append(g.tool(sid, 'Read', file_path=str(g.profile)))
        run('booted', sid, sid=sid)
        for used in (HAND,) if jump else (WARN, HAND):
            said.append(g.said('post-tool', sid, used))
        said.append(g.said('prompt', sid, HAND, prompt='go on'))
        run('handed-off', sid, sid=sid)
        for text in (state_text(300, headings=FIVE), state_text(41)):
            put(text, late=60)
            test_roleopt_gates.git(g.proj, 'add', '--', 'board')
            test_roleopt_gates.git(g.proj, 'commit', '-q', '-m', 'state')
            run('handed-off', sid, sid=sid)
        said.append(g.said('pre-compact', sid, trigger='auto'))
        said.append(g.said('session-start', sid, source='compact'))
        for verb in ('status', 'check'):
            run(verb, sid, sid=sid)
    return [*said, *((p.name, p.read_text('utf-8')) for p in sorted(g.states.iterdir()) if p.is_file())]


def test_without_the_key_each_line_heading_and_check_in_is_the_old_gauges(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A later change that alters the way without the key on purpose moves BASE to the commit of main that holds it."""
    r = _gauge().run_git(['-C', str(Path(SCRIPT).parent), 'show', f'{BASE}:skills/compaction-roleopt/roleopt_gauge.py'],
                         capture_output=True, check=False)
    if r.returncode:
        pytest.skip(f'the commit {BASE[:8]} is not in this clone; fetch it to run')
    told = []
    for name, gauge in (('a', r.stdout), ('b', Path(SCRIPT).read_bytes())):
        script = str(tmp_path / f'{name}.py')  # paths of one length: the log counts the characters said
        Path(script).write_bytes(gauge)
        for module in (test_roleopt_gates, test_roleopt_gates_phase2):
            monkeypatch.setattr(module, 'SCRIPT', script)
        (tmp_path / name).mkdir()
        g = gated(tmp_path / name)
        role = {'oldtonew': 'demo-tl-oldtonew', 'boot_gate': True}
        g.config({'demo-tl': {**role, 'state_file': 'board/state/{seat}.md', 'named': True},
                  'demo-cto': {**role, 'state_file': 'board/state/cto.md'}, 'demo-architect': {}})
        text = re.sub(r'\\+', '/', '\n'.join(map(str, story(g))))  # a Windows path, escaped once or twice
        for path, plain in ((script, 'GAUGE'), (str(g.tmp), 'TMP')):
            text = text.replace(path.replace(os.sep, '/'), plain)
        # what the clock alone changes: a time of day, a date, a stamp in seconds, an age
        told.append(re.sub(r'(\d{4}-\d\d-\d\dT)?\d\d:\d\d:\d\d( UTC|Z)?|\b\d{10}(\.\d+)?\b|\b\d+s (?=ago|before)'
                           r'|(?<="hook_age_s": )\d+', 'TIME', text).splitlines())
    assert told[0] == told[1]
    text = '\n'.join(told[0])
    for reached in ('0 of 2 check-in lines', 'phase, push', 'board/state/tl-second.md', 'past the hand-over line',
                    'lacks the template', 'far over its cap', 'marked handed off', 'just compacted'):
        assert reached in text, f'the story does not reach "{reached}"'
