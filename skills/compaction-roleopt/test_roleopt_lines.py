"""The gauge's lines by the v2.7 rule (brief atrio-20261216-2, consult atrio-20261217-6, part 1).

    <full-path python> -m pytest test_roleopt_lines.py -q
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

SCRIPT = str(Path(__file__).resolve().parent / 'roleopt_gauge.py')
HEADING = '## Values the tools read'
GAP = 32_500  # the default gap the gauge uses until it has seen a compaction


def load() -> Any:
    spec = importlib.util.spec_from_file_location('roleopt_gauge_lines', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = load()


# ---- the arithmetic ----

def test_m_and_s_are_the_measured_values() -> None:
    assert (G.M_TOKENS, G.S_TOKENS) == (14_600, 50_000)
    assert G.floor_need() == 112_000 + 14_600 + 100_000


def lines(window: int, pct: int = 65, gap: int = GAP) -> tuple[int, int, int]:
    return G.place_lines(window, window * pct // 100 + gap, gap, 60, 55)


def test_at_one_million_the_lines_are_the_percents() -> None:
    assert lines(1_000_000) == (550_000, 600_000, 650_000)


def test_at_600k_the_step_minimum_moves_the_warning_only() -> None:
    assert lines(600_000) == (310_000, 360_000, 390_000)


def test_at_400k_the_hand_over_keeps_60_and_the_warning_moves() -> None:
    assert lines(400_000) == (190_000, 240_000, 260_000)


def test_at_300k_the_minimum_m_moves_the_hand_over_too() -> None:
    warn, hand, comp = lines(250_000)
    assert comp == 162_500 and hand == 162_500 - 14_600 == 147_900 and warn == hand - 50_000 == 97_900


def test_the_floor_is_65_percent_of_the_window_against_boot_plus_m_plus_2s() -> None:
    assert G.floor_window() == 348_616  # 226,600 / 0.65, rounded up: the lane file's "about 349k"
    assert G.below_floor(348_615) and not G.below_floor(348_616)
    assert not G.below_floor(1_000_000) and G.below_floor(300_000)


def test_at_the_floor_the_lines_leave_about_one_step_after_the_boot() -> None:
    # The consult's floor assumes the hand-over sits at C - M. At 349k the 60 % line (209k) is earlier than
    # C - M (212k), so the warning lands 47k above the boot, a little under S. Pinned as found; see the report.
    warn, hand, comp = lines(G.floor_window())
    assert (warn, hand, comp) == (159_170, 209_170, 226_600)
    assert 40_000 <= warn - 112_000 <= 50_000 and hand - warn >= 50_000 and comp - hand >= 14_600


def test_a_minimum_that_does_not_fit_never_gives_a_line_below_one() -> None:
    warn, hand, comp = G.place_lines(1_000_000, 10_000, GAP, 60, 55)  # a setting below the gap
    assert (warn, hand, comp) == (1, 1, 1)
    warn, hand, comp = G.place_lines(1_000_000, 100_000, GAP, 60, 55)
    assert comp == 67_500 and hand == 52_900 and warn == 2_900


def test_a_role_with_its_own_percent_keeps_five_points_for_the_warning() -> None:
    assert G.place_lines(1_000_000, 682_500, GAP, 50, 45) == (450_000, 500_000, 650_000)


def test_a_learned_gap_replaces_the_default_for_its_setting(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    t.write_text(json.dumps({'type': 'system', 'subtype': 'compact_boundary',
                             'compactMetadata': {'trigger': 'auto', 'preTokens': 617_538}}) + '\n', 'utf-8')
    assert G.learned_gap(650_000) is None
    G.learn_gap(str(t), 650_000)
    assert G.learned_gap(650_000) == 32_462
    assert G.learned_gap(700_000) is None, 'a gap belongs to the setting it was seen under'


@pytest.mark.parametrize('meta', [
    {'trigger': 'manual', 'preTokens': 617_538},   # a typed /compact is not where the harness fires
    {'trigger': 'auto', 'preTokens': 300_000},     # an idle compaction, far from the setting
    {'trigger': 'auto'}, {'preTokens': 617_538}, None])
def test_a_compaction_that_is_not_the_harness_firing_is_not_learned(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                                    meta: Any) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    rec: dict[str, Any] = {'type': 'system', 'subtype': 'compact_boundary'}
    if meta is not None:
        rec['compactMetadata'] = meta
    t.write_text(json.dumps(rec) + '\n', 'utf-8')
    G.learn_gap(str(t), 650_000)
    assert G.learned_gap(650_000) is None


# ---- the hook ----

def asst(used: int) -> str:
    usage = {'input_tokens': 3, 'cache_read_input_tokens': used - 3}
    return json.dumps({'type': 'assistant', 'isSidechain': False, 'message': {'usage': usage}})


def boundary(pre: int | None, trigger: str = 'auto') -> str:
    rec: dict[str, Any] = {'type': 'system', 'subtype': 'compact_boundary'}
    if pre is not None:
        rec['compactMetadata'] = {'trigger': trigger, 'preTokens': pre}
    return json.dumps(rec)


class W:
    def __init__(self, tmp: Path, window: int, autocompact: int | None) -> None:
        (tmp / 'proj' / '.claude').mkdir(parents=True)
        cfg = {'roles': {'demo-tl': {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew'},
                         'demo-cto': {'hand_off_at': 60, 'oldtonew': 'demo-cto-oldtonew'}}}
        (tmp / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(cfg), 'utf-8')
        entry: dict[str, Any] = {'context_window': window}
        if autocompact:
            entry['autocompact'] = autocompact
        block = json.dumps({'seats': {'tl': entry, 'cto': entry}})
        (tmp / 'cfg' / 'atrio').mkdir(parents=True)
        (tmp / 'cfg' / 'atrio' / 'LOCAL.md').write_text(f'# L\n\n{HEADING}\n\n```json\n{block}\n```\n', 'utf-8')
        self.tmp, self.transcript = tmp, tmp / 't.jsonl'
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(tmp / 'proj'), ROLEOPT_STATE_DIR=str(tmp / 'state'),
                        CLAUDE_CONFIG_DIR=str(tmp / 'cfg'), PYTHONIOENCODING='utf-8')
        self.env.pop('CLAUDE_CODE_SESSION_ID', None)
        self.env.pop('CLAUDE_CODE_AUTO_COMPACT_WINDOW', None)

    def said(self, mode: str, sid: str, used: int | None = None, *, tail: str = '', **more: Any) -> str:
        if used is not None:
            self.transcript.write_text(asst(used) + '\n' + tail, 'utf-8')
        hook = {'session_id': sid, 'transcript_path': str(self.transcript), **more}
        r = subprocess.run([sys.executable, SCRIPT, mode], input=json.dumps(hook).encode(),
                           capture_output=True, env=self.env, timeout=60, check=False)
        assert r.returncode == 0, r.stderr
        out = r.stdout.decode('utf-8')
        return json.loads(out)['hookSpecificOutput']['additionalContext'] if out.startswith('{') else out

    def start(self, sid: str, role: str = 'demo-tl') -> None:
        self.transcript.unlink(missing_ok=True)
        self.said('prompt', sid, prompt=f'/{role}')

    def state(self, sid: str) -> dict[str, Any]:
        return json.loads((self.tmp / 'state' / f'{sid}.json').read_text('utf-8'))


def test_the_lines_at_one_million_from_the_hook(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)  # the setting of today's profile: the compaction really fires at 617,500
    w.start('S')
    assert w.said('post-tool', 'S', 549_000) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 551_000)
    assert w.state('S')['lines'] == {'warning': 550_000, 'hand_over': 600_000, 'compaction': 617_500, 'setting': 650_000,
                                     'gap': GAP, 'gap_source': 'default', 'below_floor': False}
    assert 'hand-over line' in w.said('post-tool', 'S', 600_000)


def test_at_600k_the_warning_comes_at_310k_and_the_hand_over_at_360k(tmp_path: Path) -> None:
    w = W(tmp_path, 600_000, 422_500)  # 65 % plus the default gap
    w.start('S')
    assert w.said('post-tool', 'S', 309_000) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 311_000)
    assert 'hand-over line' not in w.said('post-tool', 'S', 359_000)
    assert 'hand-over line' in w.said('post-tool', 'S', 360_000)


def test_the_warning_names_the_step_rule_with_s_as_given(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 682_500)
    w.start('S', 'demo-cto')
    text = w.said('post-tool', 'S', 551_000)
    assert 'more than 50000 tokens of context' in text and 'the hand-over is at 600000 tokens (60%)' in text
    assert 'Drain' not in text, 'only the TL drains'


def test_the_tls_warning_names_the_drain(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 682_500)
    w.start('S')
    text = w.said('post-tool', 'S', 551_000)
    for part in ('Drain your sub-agents', 'start no new sub-agent', 'by its id', 'finish your current phase', 'push',
                 'last commit message', 'end your turn', 'Never stop one', 'cannot be resumed',
                 'or at the hand-over line', '40 minutes after this warning', 'ids, not names'):
        assert part in text, part
    assert G.DRAIN_MINUTES < 55, 'under the shortest idle compaction measured, 55.2 minutes'


def test_the_drain_is_said_once_with_the_warning(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 682_500)
    w.start('S')
    assert 'Drain' in w.said('post-tool', 'S', 551_000)
    assert w.said('post-tool', 'S', 560_000) == ''
    assert 'Drain' not in w.said('post-tool', 'S', 600_000), 'the hand-over line is the old text'


def test_a_compaction_seen_by_the_gauge_moves_the_lines_for_its_setting(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)  # default gap 32.5k: compaction 307.5k, hand-over 292.9k
    w.start('A')
    assert 'hand-over line' in w.said('post-tool', 'A', 295_000)
    w.start('B')  # a compaction at 330,000 under the same setting: the gap is 10,000
    w.said('session-start', 'B', 330_000, tail=boundary(330_000) + '\n', source='compact')
    w.start('C')
    text = w.said('post-tool', 'C', 295_000)
    assert 'run /demo-tl-oldtonew' not in text and 'Start no long step' in text  # hand-over 300,000, warning 250,000
    assert w.state('C')['lines']['gap'] == 10_000 and w.state('C')['lines']['gap_source'] == 'learned'
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'C', 300_000)


def test_an_idle_or_manual_compaction_does_not_move_the_lines(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('session-start', 'B', 250_000, tail=boundary(250_000) + '\n', source='compact')
    w.said('session-start', 'B', 335_000, tail=boundary(335_000, 'manual') + '\n', source='compact')
    w.start('C')
    w.said('post-tool', 'C', 100_000)
    assert w.state('C')['lines']['gap_source'] == 'default'


def test_the_environment_value_beats_the_profile(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 682_500)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'  # the harness obeys it above every file
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert ln['setting'] == 400_000 and ln['compaction'] == 367_500 and ln['hand_over'] == 352_900


def test_a_window_below_the_floor_is_told_once_per_boot(tmp_path: Path) -> None:
    w = W(tmp_path, 300_000, 227_500)
    w.start('S')
    text = w.said('post-tool', 'S', 60_000)
    assert 'below the floor' in text and 'at least 348616 tokens' in text and 'Work continues' in text
    assert 'below the floor' not in w.said('post-tool', 'S', 61_000)
    assert w.state('S')['lines']['below_floor'] is True
    w.said('session-start', 'S', 150_000, tail=boundary(None) + '\n', source='compact')
    assert 'below the floor' in w.said('post-tool', 'S', 70_000), 'a re-boot checks the floor again'


def test_a_window_at_the_floor_hears_nothing_about_it(tmp_path: Path) -> None:
    w = W(tmp_path, 348_616, 259_116)
    w.start('S')
    assert w.said('post-tool', 'S', 100_000) == ''
    assert w.state('S')['lines']['below_floor'] is False


def test_status_shows_the_lines_and_the_floor(tmp_path: Path) -> None:
    w = W(tmp_path, 300_000, 227_500)
    w.start('S')
    w.said('post-tool', 'S', 60_000)
    r = subprocess.run([sys.executable, SCRIPT, 'status'], capture_output=True, text=True, check=False,
                       env=dict(w.env, CLAUDE_CODE_SESSION_ID='S'))
    assert 'lines warning' in r.stdout and 'BELOW THE FLOOR' in r.stdout and 'default' in r.stdout
