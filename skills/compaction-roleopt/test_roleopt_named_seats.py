"""Named TL seats of roleopt_gauge: the switch (`"named": true` on a role's entry) and the seat-name rule.

    <full-path python> -m pytest test_roleopt_named_seats.py -q
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from test_roleopt_seats import KEYS, P, load

# Lane A's table of seat names, copied verbatim from tools/test_atrio_guard.py (branch
# issue/atrio-20261212-4-guard-entry, head c0b6d9d4), so that the guard and the gauge hold the same table.
# The seat-name table: (name, its kind, or None when it is not a seat). Lane B's gauge holds the same rule and cannot
# import from tools/, so its tests hold this same table, copied verbatim. A seat is `cto`, `architect`, `tl` or
# `tl-<name>`, the name a lower-case ASCII letter then up to 15 lower-case ASCII letters or digits; the kind is the
# part before the first '-'.
SEAT_NAME_TABLE = [
    ("cto", "cto"), ("architect", "architect"), ("tl", "tl"),
    ("tl-a", "tl"), ("tl-backend", "tl"), ("tl-a1", "tl"), ("tl-x9y8", "tl"),
    ("tl-abcdefghijklmnop", "tl"),            # a name of 16 characters, the longest
    ("tl-abcdefghijklmnopq", None),           # 17
    ("", None), ("TL", None), ("Tl", None), ("CTO", None), ("tl-Backend", None), ("tl-BACKEND", None),
    ("tl-", None), ("tl-1", None), ("tl-1a", None), ("tl-_a", None), ("tl--a", None),
    ("tl-back-end", None), ("tl-back_end", None), ("tl-back end", None), ("tl-back.end", None),
    ("cto-x", None), ("architect-x", None), ("lead", None), ("tlx", None), ("-tl", None), ("x-tl", None),
    ("atrio-tl", None), ("tl.json", None), (" tl", None), ("tl ", None), ("tl\n", None), ("tl-a\n", None),
    ("tl-é", None), ("tl-ı", None), ("tl-ａ", None), ("tl-١", None), ("tl-á", None),
    ("tl-*", None), ("tl-?", None), ("tl-[a]", None), ("tl-{seat}", None), ("tl-a/b", None), ("tl-a\\b", None),
    ("tl-..", None), ("..", None), (".", None),
]

# Cases of this lane's own that the table lacks: names that are not seats, or not names at all.
EXTRA = [('tl-a.json', None), ('lock', None), ('.gitignore', None), ('../tl', None), ('tl/a', None),
         ('x', None), ('tl-' + 'a' * 16, 'tl'), ('tl-tl', 'tl'), ('tl-cto', 'tl')]

NAMED = {**KEYS, 'demo-tl': {'named': True}}


@pytest.mark.parametrize('name, kind', SEAT_NAME_TABLE + EXTRA)
def test_seat_names_and_kinds(name: str, kind: str | None) -> None:
    g = load()
    assert g.seat_name_ok(name) == (kind is not None)
    assert g.seat_kind(name) == kind


@pytest.mark.parametrize('value', [None, 5, ['tl'], b'tl'])
def test_a_name_that_is_not_text_is_no_seat(value: Any) -> None:
    assert not load().seat_name_ok(value)
    assert load().seat_kind(value) is None


def test_the_claim_refuses_a_bad_name_itself(tmp_path: Path) -> None:
    with pytest.raises(AssertionError):
        load().claim_seat(str(tmp_path), 'demo-tl', 'tl-Bad', 's1')


@pytest.fixture
def p(tmp_path: Path) -> P:
    return P(tmp_path, NAMED)


def test_switch_off_ignores_the_words_after_the_command(tmp_path: Path) -> None:
    off = P(tmp_path)  # the same keys without "named"
    assert off.call('s1', '/demo-tl please boot now') == (0, '')
    assert sorted(f.name for f in off.seats.glob('*.json')) == ['tl.json']
    assert off.call('s2', '/demo-tl backend') == (0, '')
    assert off.seat()['session_id'] == 's2'


@pytest.mark.parametrize('value', [False, 'true', 1, None])
def test_only_true_switches_it_on(tmp_path: Path, value: Any) -> None:
    q = P(tmp_path, {**KEYS, 'demo-tl': {'named': value}})
    assert q.call('s1', '/demo-tl backend') == (0, '')
    assert [f.name for f in q.seats.glob('*.json')] == ['tl.json']


def test_only_the_team_lead_of_this_repository_may_be_named() -> None:
    claude = Path(__file__).resolve().parents[2] / '.claude'
    cfg = json.loads((claude / 'roleopt.json').read_text('utf-8'))
    allow = json.loads((claude / 'atrio.json').read_text('utf-8'))['write_allowlist']
    own = 'board/state/{seat}.md'
    for key, r in cfg['roles'].items():
        if isinstance(r, dict) and r.get('named'):
            assert key == 'atrio-tl', f'{key} is named, but only the Team Lead may be: mend .claude/roleopt.json'
            assert r['named'] is True, f'{key}: named must be exactly true: mend .claude/roleopt.json'
            assert r.get('state_file') == own, f'{key} is named, so state_file must be {own}: mend .claude/roleopt.json'
            assert own in allow[key], f'{key} is named but may not write {own}: mend write_allowlist in .claude/atrio.json'


def test_a_good_name_claims_its_file(p: P) -> None:
    assert p.call('s1', '/demo-tl backend') == (0, '')
    s = p.seat('tl-backend')
    assert (s['role'], s['skill'], s['session_id'], s['generation'], s['replaced']) == \
        ('tl-backend', 'demo-tl', 's1', 1, [])
    assert not (p.seats / 'tl.json').exists()


def test_two_names_are_two_seats_for_two_windows(p: P) -> None:
    p.call('s1', '/demo-tl a')
    p.call('s2', '/demo-tl b')
    p.call('s3', '/demo-tl')
    assert [p.seat(n)['session_id'] for n in ('tl-a', 'tl-b', 'tl')] == ['s1', 's2', 's3']


def test_a_new_holder_of_a_named_seat_lists_the_old_one(p: P) -> None:
    p.call('s1', '/demo-tl a')
    p.call('s2', '/demo-tl a')
    assert (p.seat('tl-a')['session_id'], p.seat('tl-a')['replaced'], p.seat('tl-a')['generation']) == \
        ('s2', ['s1'], 2)


@pytest.mark.parametrize('word', ['Backend', '1a', 'a_b', 'a-b', 'x' * 17, '-'])
def test_a_bad_name_claims_nothing_and_never_the_bare_seat(p: P, word: str) -> None:
    code, out = p.call('s1', f'/demo-tl {word}')
    assert code == 0 and 'is not a seat name' in out and 'no seat was claimed' in out
    assert not p.seats.exists() or list(p.seats.glob('*.json')) == []


def test_two_words_claim_nothing_and_say_why(p: P) -> None:
    code, out = p.call('s1', '/demo-tl please boot')
    assert code == 0 and 'takes one name' in out and 'no seat was claimed' in out
    assert not p.seats.exists() or list(p.seats.glob('*.json')) == []


def test_a_bare_command_in_a_named_window_is_that_seat(p: P) -> None:
    p.call('s1', '/demo-tl backend')
    f = p.seats / 'tl-backend.json'
    before = f.read_bytes()
    assert p.call('s1', '/demo-tl') == (0, '')
    assert not (p.seats / 'tl.json').exists() and f.read_bytes() == before
    assert json.loads((Path(p.env['ROLEOPT_STATE_DIR']) / 's1.json').read_text('utf-8'))['seat'] == 'tl-backend'


def test_a_bare_command_elsewhere_is_the_bare_seat(p: P) -> None:
    p.call('s1', '/demo-tl backend')
    assert p.call('s2', '/demo-tl') == (0, '')
    assert p.seat('tl')['session_id'] == 's2'


def test_one_seat_per_session_across_names(p: P) -> None:
    p.call('s1', '/demo-tl a')
    code, out = p.call('s1', '/demo-tl b')
    assert 'already holds the tl-a seat' in out
    assert not (p.seats / 'tl-b.json').exists()
    code, out = p.call('s1', '/demo-cto')
    assert 'already holds the tl-a seat' in out
    assert p.call('s1', '/demo-tl a') == (0, '')  # its own seat by name is no refusal


def test_a_name_on_a_cto_command_is_ignored_even_when_on(tmp_path: Path) -> None:
    q = P(tmp_path, {**NAMED, 'demo-cto': {'named': True}})
    assert q.call('s1', '/demo-cto extra words') == (0, '')
    assert [f.name for f in q.seats.glob('*.json')] == ['cto.json']


def test_the_reboot_line_names_a_named_seat(p: P) -> None:
    p.call('s1', '/demo-tl backend')
    _, out = p.call('s1', '', mode='session-start', source='compact')
    assert 'holds the tl-backend seat' in out


def test_the_seats_command_lists_a_named_seat(p: P) -> None:
    import os
    import subprocess
    import sys
    from test_roleopt_seats import SCRIPT
    p.call('s1abcdefgh', '/demo-tl backend')
    env = dict(p.env, CLAUDE_CODE_SESSION_ID='s1abcdefgh')
    r = subprocess.run([sys.executable, SCRIPT, 'seats'], capture_output=True, env=env, timeout=60, check=False,
                       stdin=subprocess.DEVNULL, cwd=str(p.root))
    out = r.stdout.decode('utf-8')
    assert 'holds the tl-backend seat' in out and 'tl-backend: holder s1abcdef' in out
    assert os.path.isdir(p.seats)


@pytest.mark.parametrize('prompt', ['/demo-tl Bad', '/demo-tl two words', '/demo-tl backend'])
def test_a_refused_named_claim_keeps_the_role_of_a_cto_window(tmp_path: Path, prompt: str) -> None:
    q = P(tmp_path, {**NAMED, 'demo-cto': {}})
    q.call('s1', '/demo-cto')
    code, out = q.call('s1', prompt)
    assert 'no seat was claimed' in out
    st = json.loads((Path(q.env['ROLEOPT_STATE_DIR']) / 's1.json').read_text('utf-8'))
    assert (st['role'], st['seat']) == ('demo-cto', 'cto')
    _, line = q.call('s1', '', mode='session-start', source='compact')
    assert 'demo-cto skill' in line and 'demo-tl' not in line
    assert [f.name for f in q.seats.glob('*.json')] == ['cto.json']


def test_a_bad_name_in_a_window_with_no_seat_claims_nothing(p: P) -> None:
    assert 'is not a seat name' in p.call('s1', '/demo-tl Bad')[1]
    assert list(p.seats.glob('*.json')) == [] if p.seats.exists() else True
