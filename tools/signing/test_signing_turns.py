"""The runner of the six turns (ticket T-8), against a made-up session: a small Python program that answers each message
as the case asks. No test starts a real one.

    <full-path python> -m pytest tools/signing/test_signing_turns.py -q
"""
from __future__ import annotations

import itertools
import json
import os
import signal
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_turns as st  # noqa: E402

# The made-up session. Each line it reads is a message; `case` says how it answers. A program it starts writes its beat
# into a file, so that a test sees whether it still runs.
SESSION = r'''
import json, os, subprocess, sys, time
case, folder = sys.argv[1], sys.argv[2]
out = sys.stdout.buffer
def put(raw):
    out.write(raw); out.flush()
def result(**more):
    put(json.dumps({"type": "result", "subtype": "success", "is_error": False, **more}).encode() + b"\n")
BEAT = """
import sys, time
while True:
    open(sys.argv[1], "a").write("x")
    time.sleep(0.05)
"""
def start(name, **how):
    subprocess.Popen([sys.executable, "-c", BEAT, os.path.join(folder, name)], **how)
    while not os.path.exists(os.path.join(folder, name)):
        time.sleep(0.02)
n = 0
if case == "deaf":
    time.sleep(600)
if case == "shut":
    os.close(0); time.sleep(600)
for line in sys.stdin.buffer:
    n += 1
    text = json.loads(line)["message"]["content"]
    with open(os.path.join(folder, "heard"), "a", encoding="utf-8") as f:
        f.write(json.dumps(text) + "\n")
    if case == "full":  # far more than a pipe holds, on both sides, before the answer ends
        for k in range(40):
            put(json.dumps({"type": "assistant", "text": "y" * 50_000}).encode() + b"\n")
            sys.stderr.write("z" * 50_000 + "\n"); sys.stderr.flush()
    if case == "cut":
        whole = json.dumps({"type": "result", "subtype": "success", "result": "two parts"}).encode()
        put(whole[:20]); time.sleep(0.4); put(whole[20:] + b"\n"); continue
    if case == "no json":
        put(b"a warning\n\xff\xfe\n[1, 2]\n\"result\"\n{\"type\": \"resu\n" + b"[" * 100_000 + b"\n")
    if case == "family" and n == 1:
        start("child")
        start("away", **({"start_new_session": True} if os.name != "nt" else {}))
    if case == "dies" and n == 2:
        start("child")
        os._exit(3)
    if case == "hangs" and n == 2:
        start("child")
        time.sleep(600)
    if case == "error" and n == 2:
        put(json.dumps({"type": "result", "subtype": "error_max_budget_usd", "is_error": True}).encode() + b"\n")
        continue
    if case == "extra":
        if n == 1:
            put(b'{"type": "result", "subtype": "success"}\n' * 2); continue
        time.sleep(1); result(); continue
    result()
if case == "stays":
    time.sleep(600)
sys.exit(4 if case == "exit 4" else 0)
'''


@pytest.fixture
def talk(tmp_path):
    session = tmp_path / 'session.py'
    session.write_text(SESSION, 'utf-8')

    def run(case, messages=6, **how):
        p = {'cwd': str(tmp_path), 'env': {'T8_CASE': case}, 'stdout': str(tmp_path / 'out.jsonl'),
             'stderr': str(tmp_path / 'err.txt'), 'turns': str(tmp_path / 'turns.jsonl'),
             'messages': [f'message {n}\nof two lines, and a \u2028 sign' for n in range(1, messages + 1)]
             if isinstance(messages, int) else messages}
        code = st.converse(p, [sys.executable, str(session), case, str(tmp_path)], **{'limit': 30, 'exit_limit': 30,
                                                                                      **how})
        turns = [json.loads(x) for x in (tmp_path / 'turns.jsonl').read_text('utf-8').splitlines()]
        return code, turns, p
    return run


def still(path: Path) -> bool:
    """Whether the program that writes its beat there still runs."""
    size = path.stat().st_size
    time.sleep(0.5)
    return path.stat().st_size != size


def test_six_messages_are_six_turns_and_each_is_written_down(talk, tmp_path):
    code, turns, p = talk('plain')
    assert code == 0
    assert [t['turn'] for t in turns] == [1, 2, 3, 4, 5, 6] and all(t['start'] <= t['end'] for t in turns)
    assert all(a['end'] <= b['start'] for a, b in itertools.pairwise(turns))  # none is sent before the last has ended
    heard = [json.loads(x) for x in (tmp_path / 'heard').read_text('utf-8').splitlines()]
    assert heard == p['messages']


def test_a_full_pipe_holds_nothing_up_and_all_of_the_output_is_kept(talk, tmp_path):
    code, turns, _ = talk('full', messages=2)
    assert code == 0 and len(turns) == 2 and turns[-1]['end']
    out = (tmp_path / 'out.jsonl').read_bytes().splitlines()
    assert len(out) == 2 * 41 and all(json.loads(x) for x in out)
    assert (tmp_path / 'err.txt').stat().st_size >= 2 * 40 * 50_000


def test_a_line_cut_in_two_is_one_line(talk, tmp_path):
    code, turns, _ = talk('cut', messages=2)
    assert code == 0 and [bool(t['end']) for t in turns] == [True, True]
    assert [json.loads(x)['result'] for x in (tmp_path / 'out.jsonl').read_text().splitlines()] == ['two parts'] * 2


def test_output_that_is_no_json_ends_no_turn_and_is_kept(talk, tmp_path):
    code, turns, _ = talk('no json', messages=2)
    assert code == 0 and len(turns) == 2
    assert (tmp_path / 'out.jsonl').read_bytes().count(b'a warning\n\xff\xfe\n') == 2


def test_a_session_that_dies_in_the_middle_of_a_turn_ends_the_run_and_what_it_started(talk, tmp_path):
    t0 = time.monotonic()
    code, turns, _ = talk('dies')
    assert time.monotonic() - t0 < 25  # its child holds the output open: the run does not wait for the time limit
    assert code == 3 and [t['turn'] for t in turns] == [1, 2]
    assert turns[0]['end'] and turns[1]['end'] is None and 'the session ended with exit 3' in turns[1]['why']
    assert not still(tmp_path / 'child')


def test_a_turn_that_does_not_end_in_time_ends_the_run_and_what_it_started(talk, tmp_path):
    code, turns, _ = talk('hangs', limit=3)
    assert code != 0 and turns[1]['end'] is None and 'did not end within' in turns[1]['why'] and len(turns) == 2
    assert not still(tmp_path / 'child')


def test_the_limit_of_a_turn_is_60_minutes_by_the_clock(talk):
    """A made-up clock on which each look is ten minutes later."""
    hours = itertools.count(step=600)
    code, turns, _ = talk('deaf', limit=st.TURN_LIMIT_S, clock=lambda: float(next(hours)))
    assert st.TURN_LIMIT_S == 3600
    assert code != 0 and turns == [{**turns[0], 'end': None, 'why': 'the turn did not end within 60 minutes'}]


def test_a_message_larger_than_the_pipe_to_a_deaf_session_still_meets_the_limit(talk):
    code, turns, _ = talk('deaf', messages=['x' * 5_000_000], limit=2)
    assert code != 0 and 'did not end within' in turns[0]['why']


def test_a_session_that_closes_its_input_is_not_waited_for(talk):
    t0 = time.monotonic()
    code, turns, _ = talk('shut', messages=['x' * 5_000_000])
    assert time.monotonic() - t0 < 25 and code != 0 and 'cannot be reached' in turns[0]['why'], turns


def test_an_answer_that_is_an_error_ends_the_run(talk, tmp_path):
    code, turns, _ = talk('error')
    assert code != 0 and 'error_max_budget_usd' in turns[-1]['why'] and len(turns) == 2
    assert len((tmp_path / 'heard').read_text().splitlines()) == 2


def test_after_the_last_turn_nothing_the_session_started_runs_on(talk, tmp_path):
    """One child in the session's group and one that left it, as the harness's shells do."""
    code, turns, _ = talk('family', messages=2)
    assert code == 0 and len(turns) == 2
    assert not still(tmp_path / 'child') and not still(tmp_path / 'away')


def test_a_session_that_does_not_end_after_its_input_is_closed_is_ended(talk):
    code, turns, _ = talk('stays', messages=1, exit_limit=1)
    assert code == 1 and turns[0]['end']


def test_the_exit_code_of_the_session_is_the_runs(talk):
    assert talk('exit 4', messages=1)[0] == 4


def test_a_result_between_two_turns_is_not_taken_for_the_next_answer(talk, monkeypatch):
    """A sub-agent's report starts a turn of its own, and its result line comes after the answer that ended the turn."""
    now = st.utc_now
    monkeypatch.setattr(st, 'utc_now', lambda: time.sleep(0.2) or now())  # so that both lines are there before message 2
    code, turns, _ = talk('extra', messages=2)
    assert code == 0 and len(turns) == 2
    took = [st.datetime.datetime.fromisoformat(turns[1][k].replace('Z', '+00:00')) for k in ('start', 'end')]
    assert (took[1] - took[0]).total_seconds() >= 0.9  # message 2 was answered after a second, not by the line before


def test_a_stop_from_the_keyboard_ends_what_was_started(talk, tmp_path, monkeypatch):
    def stop():
        if (tmp_path / 'child').exists():
            raise KeyboardInterrupt
        return time.monotonic()
    with pytest.raises(KeyboardInterrupt):
        talk('hangs', clock=stop)
    rows = [json.loads(x) for x in (tmp_path / 'turns.jsonl').read_text('utf-8').splitlines()]
    assert rows[-1]['end'] is None and rows[-1]['why'] == 'the runner was stopped'
    assert not still(tmp_path / 'child')


@pytest.fixture
def handled():
    """A handler of the test's own for each stop signal: one that the runner does not take fails the test, and does not
    end the suite."""
    def missed(number, _):
        raise AssertionError(f'signal {number} was not taken by the runner')
    before = {s: signal.signal(s, missed) for s in st.STOP_SIGNALS}
    yield missed
    for s, h in before.items():
        signal.signal(s, h)


def when_its_child_runs(tmp_path, act):
    """A clock that does `act` once, at the first look after the made-up session has started its child."""
    todo = [act]

    def clock():
        if todo and (tmp_path / 'child').exists():
            todo.pop()()
        return time.monotonic()
    return clock


def test_the_stop_signals_are_those_that_the_system_has():
    names = {'SIGINT', 'SIGTERM', 'SIGBREAK'} if os.name == 'nt' else {'SIGINT', 'SIGTERM', 'SIGHUP'}
    assert {s.name for s in st.STOP_SIGNALS} == names


@pytest.mark.parametrize('sig', st.STOP_SIGNALS, ids=lambda s: s.name)
def test_a_stop_signal_ends_what_was_started_and_the_reason_is_written(talk, tmp_path, monkeypatch, handled, sig):
    """And a second one, which comes while the session is being ended, does not cut that short."""
    end = st.Tree.end
    monkeypatch.setattr(st.Tree, 'end', lambda self: signal.raise_signal(sig) or end(self))
    code, turns, _ = talk('hangs', clock=when_its_child_runs(tmp_path, lambda: signal.raise_signal(sig)))
    assert code != 0 and len(turns) == 2 and turns[0]['end'] and turns[1]['end'] is None
    assert turns[1]['why'] == f'the runner was stopped ({sig.name})'
    assert not still(tmp_path / 'child')
    assert all(signal.getsignal(s) is handled for s in st.STOP_SIGNALS)  # put back as they were


def test_a_stop_signal_after_the_last_turn_ends_the_wait(talk, tmp_path, handled, capsys):
    t0 = time.monotonic()

    def clock():
        if (tmp_path / 'turns.jsonl').stat().st_size and not sent:
            sent.append(signal.raise_signal(signal.SIGTERM))
        return time.monotonic()
    sent: list = []
    code, turns, _ = talk('stays', messages=1, clock=clock, exit_limit=60)
    assert code == 1 and turns[0]['end'] and time.monotonic() - t0 < 30
    assert 'no turn was under way: the runner was stopped (SIGTERM)' in capsys.readouterr().out


def test_a_stop_signal_that_is_ignored_stays_ignored(talk, handled):
    """`nohup` starts a program so, and the run goes on when its terminal closes."""
    sig = st.STOP_SIGNALS[-1]
    signal.signal(sig, signal.SIG_IGN)
    code, turns, _ = talk('plain', messages=2, clock=lambda: signal.raise_signal(sig) or time.monotonic())
    assert code == 0 and len(turns) == 2 and signal.getsignal(sig) == signal.SIG_IGN


@pytest.mark.parametrize('at', ['turn 2 did not end', 'turn 2 of 6 sent'])
def test_a_print_that_fails_leaves_nothing_running_and_the_reason_is_written(talk, tmp_path, monkeypatch, at):
    def broken(text, **how):
        if at in text:
            raise BrokenPipeError(text)
    monkeypatch.setattr(st, 'print', broken, raising=False)
    clock = when_its_child_runs(tmp_path, lambda: (_ for _ in ()).throw(RuntimeError))
    trees = []
    look = st.Tree.look
    monkeypatch.setattr(st.Tree, 'look', lambda self: trees.append(self) or look(self))
    with pytest.raises(BrokenPipeError):
        talk('hangs', clock=clock)
    rows = [json.loads(x) for x in (tmp_path / 'turns.jsonl').read_text('utf-8').splitlines()]
    assert [r['turn'] for r in rows] == [1, 2] and rows[1]['why'] == 'the runner was stopped'
    assert trees[-1].proc.poll() is not None
    if (tmp_path / 'child').exists():
        assert not still(tmp_path / 'child')


def test_what_is_still_there_after_the_end_is_said(talk, monkeypatch, capsys):
    end = st.Tree.end
    monkeypatch.setattr(st.Tree, 'end', lambda self: end(self) + 1)
    assert talk('plain', messages=1)[0] == 1
    assert '1 process(es) of the session still run' in capsys.readouterr().err
