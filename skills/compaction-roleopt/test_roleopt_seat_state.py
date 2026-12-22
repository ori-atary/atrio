"""`{seat}` in a role's `state_file`: two TL seats side by side are each judged on their own state file, at gates 1 to
4 and 6 and in the session-start text, and never on the other's.

    <full-path python> -m pytest test_roleopt_seat_state.py -q
"""
from __future__ import annotations

import importlib.util
import os
import subprocess
import time
from pathlib import Path

import pytest

from test_roleopt_gates import G, HAND, SCRIPT, WARN, git, state_text
from test_roleopt_gates_phase2 import call, compact, denied, stop

A, B = 'PLAIN', 'BACK'  # the sessions of the seats tl and tl-backend
FILES = {A: 'tl', B: 'tl-backend'}


def path(g: G, sid: str) -> Path:
    return g.proj / 'board' / 'state' / f'{FILES[sid]}.md'


def text(sid: str, lines: int = 40) -> str:
    return state_text(lines).replace('# TL state', f'# the state of {FILES[sid]}')


def save(g: G, sid: str, ahead: float = 2.0) -> None:
    """The seat's state file written now (a little ahead) and committed."""
    p = path(g, sid)
    p.write_bytes(text(sid, 41).encode())
    t = time.time() + ahead
    os.utime(p, (t, t))
    git(g.proj, 'add', '--', f'board/state/{p.name}')
    git(g.proj, 'commit', '-q', '--allow-empty', '-m', p.stem)


def two(tmp_path: Path, **spec: object) -> G:
    g = G(tmp_path, named=True, state_file='board/state/{seat}.md', **spec)
    for sid, command in ((A, 'demo-tl'), (B, 'demo-tl backend')):
        path(g, sid).write_bytes(text(sid).encode())
        git(g.proj, 'add', '--', f'board/state/{FILES[sid]}.md')
        git(g.proj, 'commit', '-q', '--allow-empty', '-m', FILES[sid])
        g.boot(sid, command)
        assert g.state(sid)['seat'] == FILES[sid]
    return g


def working(g: G, *sids: str) -> None:
    for sid in sids:
        g.cli('booted', sid, sid=sid)
        g.said('post-tool', sid, 90_000)
        assert g.state(sid)['cycle'] == 'working'


def test_each_seat_is_given_its_own_file_by_the_boot_and_the_session_start(tmp_path: Path) -> None:
    g = two(tmp_path)
    for sid, other in ((A, B), (B, A)):
        assert g.state(sid)['state_file'] == os.path.normpath(str(path(g, sid)))
        out = g.said('session-start', sid, source='compact')
        assert f'the state of {FILES[sid]}\n' in out and f'board/state/{FILES[sid]}.md' in out
        assert f'the state of {FILES[other]}\n' not in out


def test_gate_1_holds_a_turn_on_the_seats_own_file_alone(tmp_path: Path) -> None:
    g = two(tmp_path)
    working(g, A, B)
    for sid in (A, B):
        g.tool(sid, 'SendMessage', to='cto-window', message='done')
    save(g, A)  # the other seat's file is current; this one is not
    assert stop(g, A) == ''
    why = stop(g, B)
    assert 'board/state/tl-backend.md is older' in why and 'board/state/tl.md' not in why


def test_gate_2_marks_the_seats_own_file_stale(tmp_path: Path) -> None:
    g = two(tmp_path)
    working(g, A, B)
    for sid in (A, B):
        g.tool(sid, 'SendMessage', to='cto-window', message='done')
    save(g, A)
    for sid in (A, B):
        compact(g, sid, '--may-hold')
    stale = [g.named(sid, 'compaction')[-1]['detail']['state_file_stale'] for sid in (A, B)]
    assert stale == [False, True]


def test_gate_3_judges_the_hand_over_on_the_seats_own_file(tmp_path: Path) -> None:
    g = two(tmp_path)
    working(g, A, B)
    for sid in (A, B):
        g.said('post-tool', sid, HAND)
    save(g, A)
    r = g.cli('handed-off', B, sid=B)
    assert r.returncode == 1 and 'board/state/tl-backend.md' in r.stderr and 'before the short-step line' in r.stderr
    assert g.cli('handed-off', A, sid=A).returncode == 0
    path(g, A).unlink()
    save(g, B)
    assert g.cli('handed-off', B, sid=B).returncode == 0, "the other seat's missing file is not this seat's"


def test_gate_4_holds_each_seat_by_its_own_line(tmp_path: Path) -> None:
    g = two(tmp_path)
    working(g, A, B)
    g.said('post-tool', B, WARN + 10)
    spawn = {sid: denied(call(g, 'pre-tool', sid, tool_name='Agent', tool_input={})) for sid in (A, B)}
    assert spawn[A] == '' and 'gate 4' in spawn[B]
    written = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(os.path.getmtime(path(g, B))))
    assert g.named(B, 'refused')[-1]['state_file_written'] == written, "the refusal's record is of its own file"


def test_gate_6_asks_each_seat_to_read_its_own_file(tmp_path: Path) -> None:
    g = two(tmp_path, boot_gate=True)
    g.tool(B, 'Read', file_path=str(path(g, A)))  # the other seat's file is no boot step
    r = g.cli('booted', B, sid=B)
    assert r.returncode == 1 and 'board/state/tl-backend.md has not been read' in r.stderr
    g.tool(B, 'Read', file_path=str(path(g, B)))
    assert 'has not been read to its end' not in g.cli('booted', B, sid=B).stderr
    g.tool(A, 'Read', file_path=str(path(g, A)))
    g.cli('booted', A, sid=A)
    assert g.cli('booted', A, sid=A).returncode == 0


def test_a_lost_seat_file_names_the_seats_own_command(tmp_path: Path) -> None:
    g = two(tmp_path, boot_gate=True)
    (g.proj / '.claude' / 'atrio' / 'seats' / 'tl-backend.json').unlink()
    assert 'type /demo-tl backend again' in g.cli('booted', B, sid=B).stderr


def test_a_failed_claim_names_the_seats_own_command(tmp_path: Path) -> None:
    g = two(tmp_path)
    lock = g.proj / '.claude' / 'atrio' / 'seats' / 'tl-other.lock'
    lock.mkdir()  # the claim cannot open its lock
    assert 'Type /demo-tl other again' in g.said('prompt', 'NEW', prompt='/demo-tl other')


def gauge():
    spec = importlib.util.spec_from_file_location('roleopt_gauge_seat_state', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize('held', ['../../x', 'tl-../x', 'tl-a/b', 'tl-a\\b', '..', 'cto', 5, None])
def test_only_a_seat_name_of_the_roles_kind_is_filled(held: object) -> None:
    g = gauge()
    entry = {'state_file': 'board/state/{seat}.md'}
    assert g.seat_spec(entry, {'seat': held}, 'demo-tl')['state_file'] == 'board/state/tl.md'
    named = dict(entry, named=True)
    assert g.seat_spec(named, {'seat': held}, 'demo-tl') == named, "unfilled, never the plain seat's file"


def test_with_no_seat_in_the_setting_the_entry_is_taken_as_it_is() -> None:
    entry = {'state_file': 'board/state/tl.md'}
    assert gauge().seat_spec(entry, {'seat': 'tl-backend'}, 'demo-tl') is entry
