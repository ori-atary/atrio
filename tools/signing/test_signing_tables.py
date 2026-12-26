"""The checker's tables against the merged gauge (backlog item 115; brief atrio-20261216-2, Lane HarnessFU).

Each event and field (GATE_EVENTS), printed text (TEXT_MARKERS), line key (LINE_KEYS), constant and name the checker
reads, the gauge's own source must still produce. A gauge change that renames one fails here, not silently in a
signing run. The config's lines are the gauge's, placed in tokens down from its setting. Nothing here starts a session.

    <full-path python> -m pytest tools/signing/test_signing_tables.py -q
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_marks as sm  # noqa: E402
import sign_workload as wl  # noqa: E402
import signing_scenario as sc  # noqa: E402

GAUGE = sm.load_gauge()
TREE = ast.parse(Path(sm.GAUGE).read_text(encoding='utf-8'))
ANY = object()  # a field the gauge fills at run time


def _consts(node: ast.AST) -> set | None:
    """The constants an expression can take, where it is made of them alone (a constant, or `a if c else b`)."""
    if isinstance(node, ast.Constant):
        return {node.value}
    if isinstance(node, ast.IfExp):
        a, b = _consts(node.body), _consts(node.orelse)
        return a | b if a is not None and b is not None else None
    return None


def _assigned(fn: ast.AST) -> dict[str, set | None]:
    """Each name a function assigns, and the constants it can take there (None: something else)."""
    out: dict[str, set | None] = {}

    def put(name: str, vals: set | None) -> None:
        old = out.get(name, set())
        out[name] = None if vals is None or old is None else old | vals
    for a in ast.walk(fn):
        if isinstance(a, ast.Assign):
            for t in a.targets:
                if isinstance(t, ast.Name):
                    put(t.id, _consts(a.value))
                elif isinstance(t, ast.Tuple):
                    vals = a.value.elts if isinstance(a.value, ast.Tuple) and len(a.value.elts) == len(t.elts) \
                        else [None] * len(t.elts)
                    for x, v in zip(t.elts, vals):
                        if isinstance(x, ast.Name):
                            put(x.id, _consts(v) if v is not None else None)
    return out


def _move() -> tuple[ast.AST, int, int]:
    """_run_core, and where its helper `move` takes the event and the detail it hands to set_cycle. A helper that is
    gone, renamed or no longer hands both on fails here: its callers' events would not reach the log."""
    cores = [n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == '_run_core']
    assert len(cores) == 1, f'the gauge has {len(cores)} _run_core'
    moves = [n for n in ast.walk(cores[0]) if isinstance(n, ast.FunctionDef) and n.name == 'move']
    assert len(moves) == 1, f'_run_core has {len(moves)} helper named move'
    params = [a.arg for a in moves[0].args.args]
    assert any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == 'set_cycle' and len(c.args) > 6
               and [getattr(c.args[i], 'id', None) for i in (4, 6)] == ['event', 'detail']
               for c in ast.walk(moves[0])), 'move no longer hands its event and detail to set_cycle'
    return cores[0], params.index('event'), params.index('detail')


def _events() -> list[tuple[str, dict[str, Any] | None]]:
    """(event, its detail's literal fields, or None) for every set_cycle and log_event call in the gauge, and every
    call of _run_core's `move`. A field holds the set of constants it can take; a name the function sets only to
    constants counts as those, anything else as ANY."""
    out = []
    core, move_at, move_dat = _move()
    for fn in (n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)):
        names = _assigned(fn)
        takes = {'set_cycle': (4, 6), 'log_event': (3, 4)}
        if fn is core:
            takes['move'] = (move_at, move_dat)
        for n in ast.walk(fn):
            if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                    and n.func.id in takes):
                continue
            at, dat = takes[n.func.id]
            if len(n.args) <= at or not isinstance(n.args[at], ast.Constant):
                continue
            det = n.args[dat] if len(n.args) > dat else next((k.value for k in n.keywords if k.arg == 'detail'), None)
            fields = None
            if isinstance(det, ast.Dict):
                fields = {}
                for k, v in zip(det.keys, det.values):
                    if isinstance(k, ast.Constant):
                        vals = _consts(v) if not isinstance(v, ast.Name) else names.get(v.id)
                        fields[k.value] = ANY if vals is None else vals
            out.append((n.args[at].value, fields))
    return out


def _texts() -> list[str]:
    """Every string the gauge can print: its literals, and its f-strings with the line names put in. Docstrings are
    left out: they print nothing, and a text reworded in the code but still quoted in one must not pass."""
    out = []
    docs = {id(d.body[0].value) for d in ast.walk(TREE)
            if isinstance(d, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and d.body
            and isinstance(d.body[0], ast.Expr) and isinstance(d.body[0].value, ast.Constant)
            and isinstance(d.body[0].value.value, str)}
    for n in ast.walk(TREE):
        if id(n) in docs:
            continue
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            out.append(n.value)
        elif isinstance(n, ast.JoinedStr):
            parts = []
            for v in n.values:
                if isinstance(v, ast.Constant):
                    parts.append(str(v.value))
                elif isinstance(v, ast.FormattedValue) and isinstance(v.value, ast.Subscript) \
                        and isinstance(v.value.value, ast.Name) and v.value.value.id == 'NAMES' \
                        and isinstance(v.value.slice, ast.Constant):
                    parts.append(GAUGE.NAMES[v.value.slice.value])
                else:
                    parts.append('\x00')
            out.append(''.join(parts))
    return out


def _logged_line_keys() -> set[str]:
    """The keys of `lines` that the gauge's one log writer (_append) puts in each event."""
    fn = next(n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) and n.name == '_append')
    return {e.value for g in ast.walk(fn) if isinstance(g, ast.comprehension) and isinstance(g.iter, ast.Tuple)
            for e in g.iter.elts if isinstance(e, ast.Constant)}


def stale(gate_events: dict, markers: dict, line_keys: dict, names: dict) -> list[str]:
    """Every table entry the gauge no longer produces."""
    out = []
    calls = _events()
    for name, (event, fields) in gate_events.items():
        if not any(ev == event and (not fields or (got is not None and all(
                k in got and (got[k] is ANY or v in got[k]) for k, v in fields.items()))) for ev, got in calls):
            out.append(f'GATE_EVENTS {name!r}: no {event!r} event with {fields}')
    texts = _texts()
    for name, marker in markers.items():
        frag = marker.replace('{n}', '\x00')
        if not any(frag.lower() in t.lower() for t in texts):
            out.append(f'TEXT_MARKERS {name!r}: {marker!r} is in no text the gauge prints')
    logged = _logged_line_keys()
    out += [f'LINE_KEYS {k!r}: the log carries no {v!r} line' for k, v in line_keys.items() if v not in logged]
    for k, gk in sm.GAUGE_NAMES.items():
        if names.get(k) != GAUGE.NAMES.get(gk):
            out.append(f'NAMES {k!r}: {names.get(k)!r}, the gauge prints {GAUGE.NAMES.get(gk)!r}')
    return out


def test_every_table_names_what_the_merged_gauge_produces():
    assert stale(sm.GATE_EVENTS, sm.TEXT_MARKERS, sm.LINE_KEYS, sm.NAMES) == []


def test_a_stale_entry_in_any_table_is_caught():
    """Proof that the check can fail: one wrong entry in each table."""
    got = stale({**sm.GATE_EVENTS, 'gate 1 block': ('turn end held', {})},
                {**sm.TEXT_MARKERS, 'hand_over': 'at the hand-over line now'},
                {**sm.LINE_KEYS, 'step': 'step'},
                {**sm.NAMES, 'warning': 'the warning line'})
    assert len(got) == 4, got
    got = stale({'x': ('refused', {'gate': 1, 'call': 'compaction'})}, {}, {}, sm.NAMES)
    assert got == ["GATE_EVENTS 'x': no 'refused' event with {'gate': 1, 'call': 'compaction'}"]


def test_a_printed_text_reworded_in_the_code_alone_is_caught(monkeypatch):
    """The hand-over text and gate 1's record reason, reworded where the gauge prints them; its docstrings still quote
    the old words, and must not keep the tables passing."""
    src = Path(sm.GAUGE).read_text(encoding='utf-8')
    a = 'tokens used, past {NAMES["hand_over"]} ({hand_at} tokens)'
    b = "is older than this turn\\'s newest record '"
    assert src.count(a) == 1 and src.count(b) == 1, (src.count(a), src.count(b))
    mutated = src.replace(a, a.replace('past', 'over')).replace(b, b.replace('older than', 'behind'))
    monkeypatch.setattr(sys.modules[__name__], 'TREE', ast.parse(mutated))
    got = stale(sm.GATE_EVENTS, sm.TEXT_MARKERS, sm.LINE_KEYS, sm.NAMES)
    assert sorted(x.split(':')[0] for x in got) == ["TEXT_MARKERS 'gate_1_record'", "TEXT_MARKERS 'hand_over'"], got


def test_the_fields_and_names_of_the_words_of_210_are_in_the_gauge():
    """Mark W7 reads `open` beside the table's fields; W4 and the line of 200,000 tokens are the gauge's own names."""
    assert any(ev == 'gate miss' and got and {'open', 'files', 'blocked'} <= set(got) for ev, got in _events())
    assert (GAUGE.WORDS_KEY, GAUGE.WORDS, GAUGE.STATE_ASKED_OVER) == (wl.WORDS_KEY, wl.WORDS_210, 200_000)
    assert len(GAUGE.STATE_HEADINGS_210) == 5 and set(GAUGE.STATE_HEADINGS_210) & set(GAUGE.STATE_HEADINGS) == {'Lessons'}
    assert GAUGE.heading_key('## Decided, and where') == 'decided, and where'


def test_each_text_of_the_words_of_210_reworded_in_the_gauge_is_caught(monkeypatch):
    src = Path(sm.GAUGE).read_text(encoding='utf-8')
    for name in ('gate_1_own', 'gate_1_open', 'gate_1_unread', 'headings', 'gate_3_old', 'gate_6_unread',
                 'gate_6_check_in'):
        monkeypatch.setattr(sys.modules[__name__], 'TREE', ast.parse(src.replace(sm.TEXT_MARKERS[name], 'reworded')))
        got = stale({}, sm.TEXT_MARKERS, {}, sm.NAMES)
        assert [x.split(':')[0] for x in got] == [f'TEXT_MARKERS {name!r}'], got


def test_the_constants_the_checker_reads_are_in_the_gauge():
    for const in (*sm.GAUGE_CONSTANTS.values(), 'BAND_BELOW', 'FLOOR_SETTING', 'USAGE_KEYS', 'EVENTS_SUFFIX'):
        assert hasattr(GAUGE, const), const
    assert GAUGE.CHECKS.get('passed') and sm.BOOT_CHECKS[1]('passed') and not sm.BOOT_CHECKS[1]('off')
    texts = _texts()
    for field in (sm.BOOT_CHECKS[0], sm.BOOT_GATE_FIELD, *sm.HEAD_FIELD):
        assert field in texts, field


def test_the_config_sets_a_setting_at_or_over_the_floor_and_the_gauges_lines():
    cfg = wl.load_config()
    assert cfg['autocompact'] >= GAUGE.FLOOR_SETTING
    placed = GAUGE.place_lines(cfg['autocompact'])
    assert tuple(cfg['lines'][k] for k in ('warning', 'hand_over', 'compaction')) == placed
    assert tuple(sc.LINES[k] for k in ('warning', 'hand_over', 'compaction')) == placed
    assert 'hand_off_at' not in cfg
