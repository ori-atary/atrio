"""Seat files written by roleopt_gauge: mapping, claim, lock and a two-process race.

    <full-path python> -m pytest test_roleopt_seats.py -q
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

HERE = Path(__file__).resolve().parent
SCRIPT = str(HERE / 'roleopt_gauge.py')
KEYS = {'demo-tl': {}, 'demo-tl-oldtonew': {}, 'demo-cto': {}, 'demo-architect': {}, 'x-lead': {}}


def load() -> Any:
    spec = importlib.util.spec_from_file_location('roleopt_gauge_under_test', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize('key, seat', [
    ('atrio-tl', 'tl'), ('atrio-cto', 'cto'), ('atrio-architect', 'architect'),
    ('atrio-tl-oldtonew', None), ('x-lead', None), ('tl', None), ('', None), ('a-b-TL', None)])
def test_mapping(key: str, seat: str | None) -> None:
    assert load().seat_of(key) == seat


class P:
    def __init__(self, tmp: Path, roles: dict[str, Any] | None = None) -> None:
        self.root = tmp / 'proj'
        (self.root / '.claude').mkdir(parents=True)
        (self.root / '.claude' / 'roleopt.json').write_text(json.dumps({'roles': roles or KEYS}), 'utf-8')
        self.seats = self.root / '.claude' / 'atrio' / 'seats'
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root),
                        ROLEOPT_STATE_DIR=str(tmp / 'state'), PYTHONIOENCODING='utf-8')

    def hook(self, sid: str, prompt: str) -> dict[str, Any]:
        return {'session_id': sid, 'prompt': prompt, 'transcript_path': str(self.root / 'none')}

    def call(self, sid: str, prompt: str, mode: str = 'prompt', **more: Any) -> tuple[int, str]:
        r = subprocess.run([sys.executable, SCRIPT, mode],
                           input=json.dumps({**self.hook(sid, prompt), **more}).encode(),
                           capture_output=True, env=self.env, timeout=60, check=False)
        out = r.stdout.decode('utf-8')
        if out.startswith('{'):
            out = json.loads(out)['hookSpecificOutput']['additionalContext']
        return r.returncode, out

    def seat(self, name: str = 'tl') -> dict[str, Any]:
        return json.loads((self.seats / f'{name}.json').read_text('utf-8'))


@pytest.fixture
def p(tmp_path: Path) -> P:
    return P(tmp_path)


def test_first_claim(p: P) -> None:
    assert p.call('s1', '/demo-tl go') == (0, '')
    s = p.seat()
    assert (s['role'], s['skill'], s['session_id'], s['generation']) == ('tl', 'demo-tl', 's1', 1)
    assert s['claimed_at'].endswith('Z')
    assert (p.seats / '.gitignore').read_text('utf-8') == '*\n'


def test_other_prompts_claim_nothing(p: P) -> None:
    for prompt in ('/demo-tl-oldtonew', '/x-lead', 'hello /demo-tl', '/unknown-tl', ''):
        assert p.call('s1', prompt) == (0, '')
    assert not p.seats.exists()
    p.call('s1', '/demo-tl', mode='post-tool')
    assert not p.seats.exists()


def test_same_session_writes_nothing(p: P) -> None:
    p.call('s1', '/demo-tl')
    f = p.seats / 'tl.json'
    before, mtime = f.read_bytes(), f.stat().st_mtime_ns
    time.sleep(0.05)
    p.call('s1', '/demo-tl again')
    assert f.read_bytes() == before and f.stat().st_mtime_ns == mtime


def test_new_session_raises_generation(p: P) -> None:
    p.call('s1', '/demo-tl')
    p.call('s2', '/demo-tl')
    assert (p.seat()['session_id'], p.seat()['generation']) == ('s2', 2)
    p.call('s1', '/demo-tl')
    assert (p.seat()['session_id'], p.seat()['generation']) == ('s1', 3)
    p.call('s9', '/demo-cto')
    assert p.seat('cto')['generation'] == 1  # seats are independent


# deeper than a default stack lets json parse; a parse would give a non-object, read the same way
DEEP = b'[' * 1_000_000 + b']' * 1_000_000


@pytest.mark.parametrize('junk', [b'', b'{not json', b'[1]', b'{"session_id": 3, "generation": "x"}',
                                  b'{"session_id": "a", "generation": 0}', pytest.param(DEEP, id='deeply-nested')])
def test_corrupt_file_repaired(p: P, junk: bytes) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'tl.json').write_bytes(junk)
    assert p.call('s1', '/demo-tl') == (0, '')
    assert (p.seat()['session_id'], p.seat()['generation']) == ('s1', 1)


def test_gitignore_written_once(p: P) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / '.gitignore').write_text('custom\n', 'utf-8')
    p.call('s1', '/demo-tl')
    assert (p.seats / '.gitignore').read_text('utf-8') == 'custom\n'


def hold(path: Path) -> Any:
    """Hold the seat lock in this process on its own handle, as another holder would."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(path), os.O_CREAT | os.O_RDWR)
    if sys.platform == 'win32':
        import msvcrt
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    return fd


def test_lock_busy_fails_the_claim_not_the_prompt(p: P) -> None:
    fd = hold(p.seats / 'tl.lock')
    try:
        t = time.monotonic()
        code, out = p.call('s1', '/demo-tl')
        assert time.monotonic() - t < 20
    finally:
        os.close(fd)
    assert code == 0
    assert 'claim failed' in out and 'Type /demo-tl again' in out
    assert not (p.seats / 'tl.json').exists()
    assert p.call('s1', '/demo-tl') == (0, '')  # lock released: the retry claims
    assert p.seat()['generation'] == 1


def test_lock_busy_leaves_other_modes_alone(p: P) -> None:
    fd = hold(p.seats / 'tl.lock')
    try:
        for mode in ('post-tool', 'pre-compact', 'session-start'):
            assert p.call('s1', '/demo-tl', mode=mode) == (0, '')
    finally:
        os.close(fd)
    assert not (p.seats / 'tl.json').exists()


def test_claim_does_not_wait_behind_state_lock(p: P) -> None:
    state = Path(p.env['ROLEOPT_STATE_DIR'])
    state.mkdir(parents=True)
    (state / 's1.json.lock').write_text('', 'utf-8')  # the gauge's per-session lock is held
    assert p.call('s1', '/demo-tl') == (0, '')
    assert p.seat()['generation'] == 1


RACER = '''
import importlib.util, json, os, sys, time
spec = importlib.util.spec_from_file_location("g", sys.argv[1]); g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
go = float(sys.argv[2])
while time.time() < go:
    pass
g.run("prompt", {"session_id": sys.argv[3], "prompt": "/demo-tl", "transcript_path": ""})
'''


def test_two_processes_claim_at_once(p: P, tmp_path: Path) -> None:
    racer = tmp_path / 'racer.py'
    racer.write_text(RACER, 'utf-8')
    rounds = 12
    for r in range(1, rounds + 1):
        go = time.time() + 1.0
        procs = [subprocess.Popen([sys.executable, str(racer), SCRIPT, str(go), f'r{r}-{n}'], env=p.env,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE) for n in 'ab']
        for pr in procs:
            _, err = pr.communicate(timeout=60)
            assert pr.returncode == 0, err
        seat = p.seat()  # always one valid file
        assert seat['session_id'] in (f'r{r}-a', f'r{r}-b')
        assert seat['generation'] == 2 * r  # two distinct claims per round, none lost
    assert [f.name for f in p.seats.iterdir() if f.name.endswith('.tmp')] == []


# ---- the replaced list, one seat per session, the seat in the state, resume, the seats command ----

def test_replaced_is_empty_on_a_first_claim_and_names_the_old_holder_after(p: P) -> None:
    p.call('s1', '/demo-tl')
    assert p.seat()['replaced'] == []
    p.call('s2', '/demo-tl')
    assert p.seat()['replaced'] == ['s1']
    p.call('s3', '/demo-tl')
    assert p.seat()['replaced'] == ['s2', 's1']  # newest first


def test_the_holder_is_never_in_replaced(p: P) -> None:
    for sid in ('s1', 's2', 's1', 's2', 's1'):
        p.call(sid, '/demo-tl')
        seat = p.seat()
        assert seat['session_id'] not in seat['replaced']
        assert len(seat['replaced']) == len(set(seat['replaced']))
    assert p.seat()['replaced'] == ['s2']


def test_replaced_is_cut_to_sixteen_newest_first(p: P) -> None:
    for n in range(1, 31):
        p.call(f's{n}', '/demo-tl')
    seat = p.seat()
    assert seat['session_id'] == 's30' and seat['generation'] == 30
    assert seat['replaced'] == [f's{n}' for n in range(29, 13, -1)] and len(seat['replaced']) == 16


def test_a_file_with_a_hand_made_replaced_list_is_normalised(p: P) -> None:
    p.seats.mkdir(parents=True)
    messy = {'session_id': 'a', 'generation': 4, 'replaced': ['b', 'b', 'new', 3, None, 'c'] + ['x'] * 3}
    (p.seats / 'tl.json').write_text(json.dumps(messy), 'utf-8')
    p.call('new', '/demo-tl')
    assert p.seat()['replaced'] == ['a', 'b', 'c', 'x']  # old holder first, no duplicates, not the new holder
    (p.seats / 'tl.json').write_text(json.dumps({'session_id': 'a', 'generation': 2, 'replaced': 'junk'}), 'utf-8')
    p.call('n2', '/demo-tl')
    assert p.seat()['replaced'] == ['a']


@pytest.mark.parametrize('junk', [b'', b'{not json', b'[1]', b'{"session_id": "q", "generation": 0, "replaced": ["z"]}'])
def test_a_broken_file_restarts_the_list(p: P, junk: bytes) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'tl.json').write_bytes(junk)
    p.call('s1', '/demo-tl')
    assert (p.seat()['generation'], p.seat()['replaced']) == (1, ['q', 'z'] if b'"q"' in junk else [])


def test_the_file_keeps_sorted_keys_and_the_contract_fields(p: P) -> None:
    p.call('s1', '/demo-tl')
    raw = (p.seats / 'tl.json').read_text('utf-8')
    keys = list(json.loads(raw))
    assert keys == sorted(keys)
    assert set(keys) == {'role', 'skill', 'session_id', 'generation', 'claimed_at', 'replaced'}


def test_a_reclaim_by_the_holder_writes_nothing_and_leaves_replaced(p: P) -> None:
    p.call('s1', '/demo-tl')
    p.call('s2', '/demo-tl')
    f = p.seats / 'tl.json'
    before, mtime = f.read_bytes(), f.stat().st_mtime_ns
    time.sleep(0.05)
    p.call('s2', '/demo-tl')
    assert f.read_bytes() == before and f.stat().st_mtime_ns == mtime


def test_one_seat_per_session(p: P) -> None:
    p.call('s1', '/demo-tl')
    code, out = p.call('s1', '/demo-cto')
    assert code == 0 and 'already holds the tl seat' in out and 'no seat was claimed' in out
    assert not (p.seats / 'cto.json').exists()
    assert p.call('s1', '/demo-tl') == (0, '')  # its own seat again is no refusal
    assert p.call('s2', '/demo-cto') == (0, '')  # another session is free to take the other seat
    assert p.seat('cto')['session_id'] == 's2'


def test_a_broken_other_file_does_not_block_a_claim(p: P) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'cto.json').write_bytes(b'{not json')
    (p.seats / 'architect.json').write_bytes(b'')
    assert p.call('s1', '/demo-tl') == (0, '')
    assert p.seat()['session_id'] == 's1'
    assert p.call('s2', '/demo-cto') == (0, '')  # and the broken file itself is a way back to a claim
    assert p.seat('cto')['session_id'] == 's2'


def test_a_replaced_session_may_claim_another_seat(p: P) -> None:
    p.call('s1', '/demo-tl')
    p.call('s2', '/demo-tl')  # s1 lost the tl seat
    assert p.call('s1', '/demo-cto') == (0, '')
    assert p.seat('cto')['session_id'] == 's1'


def test_other_names_in_the_folder_are_not_seat_files(p: P) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'notes.json').write_text(json.dumps({'session_id': 's1'}), 'utf-8')
    (p.seats / 'tl.json.123.tmp').write_text(json.dumps({'session_id': 's1'}), 'utf-8')
    (p.seats / 'TL.json').write_text(json.dumps({'session_id': 's1'}), 'utf-8')
    assert p.call('s1', '/demo-cto') == (0, '')  # none of them is a seat that s1 holds
    assert p.seat('cto')['session_id'] == 's1'


def state_of(p: P, sid: str) -> dict[str, Any]:
    return json.loads((Path(p.env['ROLEOPT_STATE_DIR']) / f'{sid}.json').read_text('utf-8'))


def test_the_seat_is_in_the_session_state(p: P) -> None:
    p.call('s1', '/demo-tl go')
    assert state_of(p, 's1')['seat'] == 'tl'
    p.call('s1', 'next prompt')
    assert state_of(p, 's1')['seat'] == 'tl'
    p.call('s2', '/demo-cto')
    p.call('s2', '/demo-tl')  # refused: still the cto seat
    assert state_of(p, 's2')['seat'] == 'cto'


def test_the_reboot_line_names_the_seat(p: P) -> None:
    p.call('s1', '/demo-tl')
    code, out = p.call('s1', '', mode='session-start', source='compact')
    assert code == 0 and 'compacted' in out and 'holds the tl seat' in out
    p.call('s2', '/demo-tl')  # s1 is replaced: the line is still safe and says no seat
    code, out = p.call('s1', '', mode='session-start', source='compact')
    assert 'compacted' in out and 'holds the tl seat' not in out


def test_the_resume_line(p: P) -> None:
    p.call('s1', '/demo-tl')
    code, out = p.call('s1', '', mode='session-start', source='resume')
    assert code == 0 and 'resumed' in out and 'holds the tl seat' in out and 'demo-tl skill' in out
    assert 'boot again in place now' in out and 'if the' not in out
    assert 'compacted' not in out
    assert p.call('s1', '', mode='session-start', source='startup') == (0, '')
    assert p.call('nobody', '', mode='session-start', source='resume') == (0, '')  # no role: silent


def test_resume_does_not_reset_a_handed_over_state(p: P) -> None:
    p.call('s1', '/demo-tl')
    st = Path(p.env['ROLEOPT_STATE_DIR']) / 's1.json'
    d = json.loads(st.read_text('utf-8'))
    d['handed_off'] = True
    st.write_text(json.dumps(d), 'utf-8')
    p.call('s1', '', mode='session-start', source='resume')
    assert state_of(p, 's1')['handed_off'] is True


def seats_cmd(p: P, *args: str, sid: str | None = 's1abcdefgh') -> tuple[int, str]:
    env = dict(p.env)
    env.pop('CLAUDE_CODE_SESSION_ID', None)
    if sid:
        env['CLAUDE_CODE_SESSION_ID'] = sid
    r = subprocess.run([sys.executable, SCRIPT, 'seats', *args], capture_output=True, env=env, timeout=60,
                       check=False, stdin=subprocess.DEVNULL, cwd=str(p.root))
    return r.returncode, r.stdout.decode('utf-8')


def test_seats_command_lists_the_files_and_this_session(p: P) -> None:
    p.call('s1abcdefgh', '/demo-tl')
    p.call('zzzzzzzzzzzz', '/demo-cto')
    code, out = seats_cmd(p)
    assert code == 0
    assert 'session s1abcdef holds the tl seat' in out
    assert 'tl: holder s1abcdef generation 1 claimed 20' in out
    assert 'cto: holder zzzzzzzz generation 1' in out


def test_seats_command_with_a_broken_file_and_no_seat(p: P) -> None:
    p.call('zzzzzzzzzzzz', '/demo-cto')
    (p.seats / 'tl.json').write_bytes(b'{not json')
    (p.seats / 'architect.json').write_text(json.dumps({'session_id': 7}), 'utf-8')
    code, out = seats_cmd(p)
    assert code == 0 and 'Traceback' not in out
    assert 'holds no seat' in out
    assert 'tl: unreadable (tl.json)' in out and 'architect: unreadable (architect.json)' in out
    assert 'cto: holder zzzzzzzz' in out


def test_seats_command_without_a_session_or_folder(p: P) -> None:
    code, out = seats_cmd(p, sid=None)
    assert code == 1 and 'no session id' in out and 'no seat files' in out


def test_a_refused_claim_keeps_the_role_and_its_skill(p: P) -> None:
    p.call('s1', '/demo-cto')
    code, out = p.call('s1', '/demo-tl')
    assert 'already holds the cto seat' in out
    st = state_of(p, 's1')
    assert (st['role'], st['seat']) == ('demo-cto', 'cto')
    _, line = p.call('s1', '', mode='session-start', source='compact')
    assert 'holds the cto seat' in line and 'demo-cto skill' in line and 'demo-tl' not in line


def test_the_seat_is_not_taken_back_by_a_later_refusal(p: P) -> None:
    p.call('s1', '/demo-cto')
    p.call('s1', '/demo-architect')
    p.call('s1', '/demo-tl')
    assert state_of(p, 's1')['role'] == 'demo-cto'
    assert not (p.seats / 'tl.json').exists() and not (p.seats / 'architect.json').exists()


def test_a_missing_seat_file_is_not_named_from_the_state(p: P) -> None:
    p.call('s1', '/demo-tl')
    (p.seats / 'tl.json').unlink()
    _, line = p.call('s1', '', mode='session-start', source='compact')
    assert 'compacted' in line and 'seat.' not in line
    (p.seats / 'tl.json').write_bytes(b'{not json')  # unreadable, not missing: the state's note is used
    _, line = p.call('s1', '', mode='session-start', source='compact')
    assert 'holds the tl seat' in line


def test_seats_command_from_a_subfolder_walks_up(p: P) -> None:
    p.call('s1abcdefgh', '/demo-tl')
    sub = p.root / '.worktrees' / 'x'
    sub.mkdir(parents=True)
    env = {k: v for k, v in p.env.items() if k != 'CLAUDE_PROJECT_DIR'}
    env['CLAUDE_CODE_SESSION_ID'] = 's1abcdefgh'
    r = subprocess.run([sys.executable, SCRIPT, 'seats'], capture_output=True, env=env, timeout=60, check=False,
                       stdin=subprocess.DEVNULL, cwd=str(sub))
    out = r.stdout.decode('utf-8')
    assert r.returncode == 0 and 'holds the tl seat' in out
    assert 'folder read' in out and str(p.seats) in out.replace('/', os.sep)


def test_an_invalid_file_with_a_string_holder_keeps_that_holder_in_replaced(p: P) -> None:
    p.seats.mkdir(parents=True)
    bad = {'session_id': 'old', 'generation': 'x', 'replaced': ['b', 'old', 'new', 5, 'c']}
    (p.seats / 'tl.json').write_text(json.dumps(bad), 'utf-8')
    p.call('new', '/demo-tl')
    s = p.seat()
    assert (s['generation'], s['session_id'], s['replaced']) == (1, 'new', ['old', 'b', 'c'])


def real_guard_reader() -> Any:
    """The guard's own seat reader, when tools/atrio_guard.py in this checkout has one; else None."""
    tools = HERE.parents[1] / 'tools'
    if not (tools / 'atrio_guard.py').is_file():
        return None
    sys.path.insert(0, str(tools))
    try:
        spec = importlib.util.spec_from_file_location('atrio_guard_under_test', tools / 'atrio_guard.py')
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)  # an import error raises: no silent fall-back to the copied rule
        return getattr(mod, '_read_seat', None)  # None only when the guard defines no `_read_seat`
    finally:
        sys.path.remove(str(tools))


def guard_reads_sound(path: Path) -> bool:
    """Whether the guard reads this seat file as sound: its real reader when this checkout has one, else a copy of
    its rule (tools/atrio_guard.py, branch issue/atrio-20261212-4-guard-entry): a holder that is a non-empty
    string, and a `replaced` that is absent or a list of strings."""
    reader = real_guard_reader()
    if reader is not None:
        return bool(reader(str(path))[1] is None)
    try:
        record = json.loads(path.read_text('utf-8'))
    except (OSError, ValueError, RecursionError):
        return False
    if not isinstance(record, dict):
        return False
    if not isinstance(record.get('session_id'), str) or not record['session_id']:
        return False
    replaced = record.get('replaced', [])
    return isinstance(replaced, list) and all(isinstance(r, str) for r in replaced)


@pytest.mark.parametrize('bad', ['junk', 5, None, {'a': 1}, ['b', 3, 'c'], [['x']], True])
def test_the_holders_reclaim_mends_a_malformed_replaced(p: P, bad: Any) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'tl.json').write_text(json.dumps(
        {'session_id': 's1', 'generation': 4, 'role': 'tl', 'skill': 'demo-tl', 'replaced': bad}), 'utf-8')
    assert not guard_reads_sound(p.seats / 'tl.json')
    assert p.call('s1', '/demo-tl') == (0, '')
    s = p.seat()
    assert guard_reads_sound(p.seats / 'tl.json')
    assert (s['session_id'], s['generation']) == ('s1', 4)  # the same holder, the same generation
    assert s['replaced'] == (['b', 'c'] if bad == ['b', 3, 'c'] else [])
    before = (p.seats / 'tl.json').read_bytes()
    p.call('s1', '/demo-tl')
    assert (p.seats / 'tl.json').read_bytes() == before  # now sound again: the shortcut returns


def test_a_file_without_replaced_is_sound_and_stays_untouched(p: P) -> None:
    p.seats.mkdir(parents=True)
    f = p.seats / 'tl.json'
    f.write_text(json.dumps({'session_id': 's1', 'generation': 2}), 'utf-8')
    before = f.read_bytes()
    p.call('s1', '/demo-tl')
    assert f.read_bytes() == before


def test_a_refused_claim_with_no_seat_takes_no_role_and_no_hand_over_line(tmp_path: Path) -> None:
    q = P(tmp_path, {**KEYS, 'demo-tl': {'named': True, 'hand_off_at': 60}})
    code, out = q.call('s1', '/demo-tl Bad')
    assert 'no seat was claimed' in out
    p_state = Path(q.env['ROLEOPT_STATE_DIR']) / 's1.json'
    assert 'role' not in json.loads(p_state.read_text('utf-8')) if p_state.exists() else True
    code, out = q.call('s1', '/demo-tl two words')
    assert 'no seat was claimed' in out
    assert not p_state.exists() or json.loads(p_state.read_text('utf-8')).get('role') is None


def test_a_failed_claim_is_not_a_refusal(p: P) -> None:
    fd = hold(p.seats / 'tl.lock')
    try:
        code, out = p.call('s1', '/demo-tl')
    finally:
        os.close(fd)
    assert 'claim failed' in out
    assert state_of(p, 's1')['role'] == 'demo-tl'  # a failure still takes the role: the gauge keeps watching


def test_a_deeply_nested_seat_file_blocks_nothing(p: P) -> None:
    p.seats.mkdir(parents=True)
    (p.seats / 'cto.json').write_bytes(DEEP)
    assert p.call('s1', '/demo-architect') == (0, '')
    assert p.seat('architect')['session_id'] == 's1'
    assert p.call('s1', '/demo-cto')[1].count('already holds the architect seat') == 1  # refused, no crash
    code, out = seats_cmd(p, sid='s1')
    assert code == 0 and 'Traceback' not in out and 'cto: unreadable (cto.json)' in out
    assert p.call('s2', '/demo-cto') == (0, '')  # the way back from the broken file
    assert p.seat('cto')['session_id'] == 's2'
