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


def _events() -> list[tuple[str, dict[str, Any] | None]]:
    """(event, its detail's literal fields, or None) for every set_cycle and log_event call in the gauge. A field
    holds the set of constants it can take; a name the function sets only to constants counts as those, anything
    else as ANY."""
    out = []
    for fn in (n for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)):
        names = _assigned(fn)
        for n in ast.walk(fn):
            if not (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                    and n.func.id in ('set_cycle', 'log_event')):
                continue
            at, dat = (4, 6) if n.func.id == 'set_cycle' else (3, 4)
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
    """Every string the gauge can print: its literals, and its f-strings with the line names put in."""
    out = []
    for n in ast.walk(TREE):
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
