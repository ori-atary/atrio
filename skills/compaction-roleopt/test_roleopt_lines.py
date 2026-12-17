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
GAP = 34_000  # the default gap the gauge uses until it has seen a compaction (the Architect's ruling)


def load() -> Any:
    spec = importlib.util.spec_from_file_location('roleopt_gauge_lines', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = load()


# ---- the arithmetic ----

def test_m_and_s_are_the_measured_values() -> None:
    assert (G.M_TOKENS, G.S_TOKENS, G.GAP_DEFAULT) == (14_600, 50_000, 34_000)
    assert G.floor_need() == 112_000 + 14_600 + 100_000


def lines(window: int, pct: int = 65, gap: int = GAP) -> tuple[int, int, int]:
    return G.place_lines(window, window * pct // 100 + gap, gap, 60, 55)


def test_at_one_million_the_lines_are_the_percents() -> None:
    assert lines(1_000_000) == (550_000, 600_000, 650_000)


def test_at_600k_the_step_minimum_moves_the_warning_only() -> None:
    assert lines(600_000) == (310_000, 360_000, 390_000)


def test_at_400k_the_hand_over_keeps_60_and_the_warning_moves() -> None:
    assert lines(400_000) == (190_000, 240_000, 260_000)


def test_at_250k_the_minimum_m_moves_the_hand_over_too() -> None:
    warn, hand, comp = lines(250_000)
    assert comp == 162_500 and hand == 162_500 - 14_600 == 147_900 and warn == hand - 50_000 == 97_900


def test_the_floor_is_the_largest_of_three_bounds() -> None:
    # (boot + S) / 0.55, (boot + 2 S) / 0.60, (boot + M + 2 S) / 0.65 with boot 112,000: 294,546, 353,334 and
    # 348,616; the Architect's ruling is the largest
    assert G.floor_window() == 353_334
    assert G.below_floor(353_333) and not G.below_floor(353_334)
    assert not G.below_floor(1_000_000) and G.below_floor(300_000) and G.below_floor(348_616)


def test_at_the_floor_the_warning_leaves_exactly_one_step_after_the_boot() -> None:
    warn, hand, comp = lines(353_334)
    assert (warn, hand, comp) == (162_000, 212_000, 229_667)
    assert warn - 112_000 == 50_000 and hand - warn == 50_000 and comp - hand >= 14_600


def test_below_the_floor_the_lines_leave_less_than_one_step() -> None:
    assert lines(348_616)[0] - 112_000 < 50_000
    assert lines(353_333)[0] - 112_000 < 50_000


def test_a_minimum_that_does_not_fit_never_gives_a_line_below_one() -> None:
    assert G.place_lines(1_000_000, 10_000, GAP, 60, 55) == (1, 1, 1)  # a setting below the gap
    assert G.place_lines(1_000_000, 100_000, GAP, 60, 55) == (1_400, 51_400, 66_000)


def test_a_role_with_its_own_percent_keeps_five_points_for_the_warning() -> None:
    assert G.place_lines(1_000_000, 682_500, GAP, 50, 45) == (450_000, 500_000, 648_500)


def test_the_environment_value_is_ascii_digits_clamped_to_the_floor_and_the_window(
        monkeypatch: pytest.MonkeyPatch) -> None:
    for bad in ('\u00b2', '\u0663\u0660\u0660\u0660\u0660\u0660', 'abc', '', '0', '-5'):
        monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', bad)
        assert G.env_setting() is None, bad
        assert G.effective_setting(1_000_000, 650_000, 'profile') == (650_000, 'profile')
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '65')
    assert G.effective_setting(1_000_000, 650_000, 'profile') == (100_000, 'env')
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '5000000')
    assert G.effective_setting(1_000_000, 650_000, 'profile') == (1_000_000, 'env')
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '400000')
    assert G.effective_setting(1_000_000, 650_000, 'profile') == (400_000, 'env')


# ---- what the transcript says about a compaction ----

def boundary(pre: int | None, trigger: str = 'auto') -> str:
    rec: dict[str, Any] = {'type': 'system', 'subtype': 'compact_boundary'}
    if pre is not None:
        rec['compactMetadata'] = {'trigger': trigger, 'preTokens': pre}
    return json.dumps(rec)


def asst(used: int) -> str:
    usage = {'input_tokens': 3, 'cache_read_input_tokens': used - 3}
    return json.dumps({'type': 'assistant', 'isSidechain': False, 'message': {'usage': usage}})


def filler(n: int = 3_000) -> str:
    return '\n'.join(asst(100_000 + i) for i in range(n)) + '\n'  # about 125 bytes each: past 300 KB


def test_a_learned_gap_replaces_the_default_for_its_setting(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    t.write_text(boundary(617_538) + '\n', 'utf-8')
    assert G.learned_gap(650_000) is None
    assert G.learn_gap(str(t), 650_000, 'profile') == ('learned', 617_538, 32_462)
    assert G.learned_gap(650_000) == 32_462
    assert G.learned_gap(700_000) is None, 'a gap belongs to the setting it was seen under'
    rec = json.loads((tmp_path / 'state' / 'learned' / 'compaction-gaps.json').read_text('utf-8'))
    assert rec['650000']['pre_tokens'] == 617_538 and rec['650000']['setting_source'] == 'profile'


def test_the_record_300kb_back_is_found(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    t.write_text(boundary(617_538) + '\n' + filler(), 'utf-8')
    assert t.stat().st_size > 300_000
    assert G.last_compaction(str(t)) == 617_538
    assert G.learn_gap(str(t), 650_000) == ('learned', 617_538, 32_462)


def test_a_newer_manual_record_hides_an_older_automatic_one(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    t.write_text(boundary(617_538) + '\n' + asst(50_000) + '\n' + boundary(335_000, 'manual') + '\n', 'utf-8')
    assert G.last_compaction(str(t)) is None
    assert G.learn_gap(str(t), 650_000) is None and G.learned_gap(650_000) is None


@pytest.mark.parametrize('meta', [
    {'trigger': 'manual', 'preTokens': 617_538},   # a typed /compact is not where the harness fires
    {'trigger': 'auto'}, {'preTokens': 617_538}, None])
def test_a_compaction_that_is_not_the_harness_firing_is_not_learned(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                                    meta: Any) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    rec: dict[str, Any] = {'type': 'system', 'subtype': 'compact_boundary'}
    if meta is not None:
        rec['compactMetadata'] = meta
    t.write_text(json.dumps(rec) + '\n', 'utf-8')
    assert G.learn_gap(str(t), 650_000) is None
    assert G.learned_gap(650_000) is None


def test_a_far_compaction_is_reported_and_not_kept(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(tmp_path / 'state'))
    t = tmp_path / 't.jsonl'
    t.write_text(boundary(300_000) + '\n', 'utf-8')
    assert G.learn_gap(str(t), 650_000) == ('far', 300_000, 350_000)
    assert G.learned_gap(650_000) is None


# ---- the hook ----

class W:
    def __init__(self, tmp: Path, window: int | None, autocompact: int | None, legacy: bool = False) -> None:
        (tmp / 'proj' / '.claude').mkdir(parents=True)
        cfg: dict[str, Any] = {'roles': {'demo-tl': {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew'},
                                         'demo-cto': {'hand_off_at': 60, 'oldtonew': 'demo-cto-oldtonew'}}}
        if legacy:  # this repository's live configuration: no profile value
            cfg.update(usable_tokens=967_000, compacts_at=65)
        (tmp / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(cfg), 'utf-8')
        (tmp / 'cfg' / 'atrio').mkdir(parents=True)
        if window:
            entry: dict[str, Any] = {'context_window': window}
            if autocompact:
                entry['autocompact'] = autocompact
            block = json.dumps({'seats': {'tl': entry, 'cto': entry}})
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

    def compacted(self, sid: str, pre: int | None, trigger: str = 'auto', source: str = 'compact',
                  read: int = 100_000, **more: Any) -> str:
        """A reading, then a compaction record, then the re-boot hook: a window that filled and compacted."""
        self.said('post-tool', sid, read)
        return self.said('session-start', sid, read, tail=boundary(pre, trigger) + '\n', source=source, **more)

    def state(self, sid: str) -> dict[str, Any]:
        return json.loads((self.tmp / 'state' / f'{sid}.json').read_text('utf-8'))

    def age_reading(self, sid: str, seconds: float) -> None:
        p = self.tmp / 'state' / f'{sid}.json'
        st = json.loads(p.read_text('utf-8'))
        st['reading']['at'] -= seconds
        p.write_text(json.dumps(st), 'utf-8')

    def gaps(self) -> dict[str, Any]:
        p = self.tmp / 'state' / 'learned' / 'compaction-gaps.json'
        return json.loads(p.read_text('utf-8')) if p.exists() else {}


def test_the_lines_at_one_million_from_the_hook(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)  # a setting of 650,000: the compaction really fires near 616,000
    w.start('S')
    assert w.said('post-tool', 'S', 549_000) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 551_000)
    assert w.state('S')['lines'] == {'warning': 550_000, 'hand_over': 600_000, 'compaction': 616_000,
                                     'setting': 650_000, 'setting_source': 'profile', 'gap': GAP,
                                     'gap_source': 'default', 'below_floor': False}
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 600_000)


def test_at_600k_the_warning_comes_at_310k_and_the_hand_over_at_360k(tmp_path: Path) -> None:
    w = W(tmp_path, 600_000, 424_000)  # 65 % plus the default gap
    w.start('S')
    assert w.said('post-tool', 'S', 309_000) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 311_000)
    assert w.said('post-tool', 'S', 359_000) == ''
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 360_000)


def test_the_hand_over_order_comes_at_c_minus_m_not_at_the_percent(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)  # compaction 306,000; C - M = 291,400; 60 % would be 300,000
    w.start('S')
    first = w.said('post-tool', 'S', 291_399)
    assert 'Start no long step' in first and 'run /demo-tl-oldtonew' not in first
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 291_400)
    assert w.state('S')['lines']['hand_over'] == 291_400


def test_the_live_configuration_967000_at_65_with_no_profile_value(tmp_path: Path) -> None:
    w = W(tmp_path, None, None, legacy=True)
    w.start('S')
    w.said('post-tool', 'S', 100_000)
    ln = w.state('S')['lines']
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['setting'], ln['setting_source']) == \
        (529_950, 579_950, 594_550, 628_550, 'percent')
    # the plain 60 % of 967,000 is 580,200: the default gap of 34,000 moves the hand-over 250 tokens earlier, and the
    # warning from 531,850 (the base gauge's 55 %) to 529,950
    assert w.said('post-tool', 'S', 529_949) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 529_950)
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 579_950)


def test_the_live_configuration_after_a_learned_compaction_keeps_580200(tmp_path: Path) -> None:
    w = W(tmp_path, None, None, legacy=True)
    w.start('S')
    w.compacted('S', 617_538)
    assert w.gaps()['628550']['setting_source'] == 'percent'
    w.start('N')
    w.said('post-tool', 'N', 100_000)
    ln = w.state('N')['lines']
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['gap_source']) == (530_200, 580_200, 617_538, 'learned')


def test_a_window_only_profile_uses_the_percent_of_the_window_as_its_setting(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, None)  # no autocompact: not the whole window
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert ln['setting'] == 650_000 and ln['setting_source'] == 'percent' and ln['compaction'] == 616_000


def test_the_warning_names_the_step_rule_with_s_as_given(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S', 'demo-cto')
    text = w.said('post-tool', 'S', 551_000)
    assert 'more than 50000 tokens of context' in text and 'the hand-over is at 600000 tokens (60%)' in text
    assert 'Drain' not in text, 'only the TL drains'


DRAIN_PARTS = ('Drain your sub-agents', 'start no new sub-agent', 'by its id', 'finish your current phase', 'push',
               'last commit message', 'end your turn', 'Never stop one', 'cannot be resumed',
               'or at the hand-over line', '40 minutes after this warning', 'ids, not names')


def test_the_tls_warning_names_the_drain(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    text = w.said('post-tool', 'S', 551_000)
    for part in DRAIN_PARTS:
        assert part in text, part
    assert G.DRAIN_MINUTES < 55, 'under the shortest idle compaction measured, 55.2 minutes'


def test_the_drain_is_said_once_with_the_warning(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    assert 'Drain' in w.said('post-tool', 'S', 551_000)
    assert w.said('post-tool', 'S', 560_000) == ''
    assert 'Drain' not in w.said('post-tool', 'S', 600_000), 'the warning came: the hand-over line is the old text'


def test_the_tl_hears_the_drain_when_one_reading_jumps_past_the_warning(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    assert w.said('post-tool', 'S', 540_000) == ''
    text = w.said('post-tool', 'S', 601_000)
    assert 'run /demo-tl-oldtonew' in text
    for part in DRAIN_PARTS:
        assert part in text, part
    assert 'Drain' not in w.said('post-tool', 'S', 640_000), 'said once'


def test_a_jump_in_another_seat_carries_no_drain(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S', 'demo-cto')
    text = w.said('post-tool', 'S', 601_000)
    assert 'run /demo-cto-oldtonew' in text and 'Drain' not in text


# ---- learning at the re-boot ----

def test_a_compaction_seen_by_the_gauge_moves_the_lines_for_its_setting(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)  # default gap 34k: compaction 306,000, hand-over 291,400
    w.start('A')
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'A', 295_000)
    w.start('B')  # a compaction at 330,000 under the same setting: the gap is 10,000
    w.compacted('B', 330_000)
    w.start('C')
    text = w.said('post-tool', 'C', 295_000)
    assert 'run /demo-tl-oldtonew' not in text and 'Start no long step' in text  # hand-over 300,000, warning 250,000
    assert w.state('C')['lines']['gap'] == 10_000 and w.state('C')['lines']['gap_source'] == 'learned'
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'C', 300_000)


def test_the_re_boot_learns_from_a_record_far_back_in_the_transcript(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    w.transcript.write_text(boundary(330_000) + '\n' + filler(), 'utf-8')
    assert w.transcript.stat().st_size > 300_000
    w.said('session-start', 'B', source='compact')
    assert w.gaps()['340000']['gap'] == 10_000


def test_an_idle_or_late_compaction_is_not_learned(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    w.age_reading('B', 55 * 60)  # an idle compaction: 55 minutes after the last reading
    text = w.said('session-start', 'B', 100_000, tail=boundary(335_000) + '\n', source='compact')
    assert w.gaps() == {} and 'far from where' not in text
    w.said('post-tool', 'B', 100_000)
    w.age_reading('B', 31 * 60)  # a late one: over 30 minutes
    w.said('session-start', 'B', 100_000, tail=boundary(335_000) + '\n', source='compact')
    assert w.gaps() == {}


def test_an_idle_far_compaction_is_not_called_far(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    w.age_reading('B', 56 * 60)
    text = w.said('session-start', 'B', 100_000, tail=boundary(300_000) + '\n', source='compact')
    assert 'far from where' not in text and 'far_compaction' not in w.state('B')


def test_a_compaction_within_30_minutes_of_the_last_reading_is_learned(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    w.age_reading('B', 29 * 60)
    w.said('session-start', 'B', 100_000, tail=boundary(335_000) + '\n', source='compact')
    assert w.gaps()['340000']['gap'] == 5_000


def test_no_reading_before_the_compaction_means_nothing_is_learned(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('session-start', 'B', 100_000, tail=boundary(335_000) + '\n', source='compact')
    assert w.gaps() == {}


def test_a_far_automatic_compaction_is_said_once_and_not_learned(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)
    w.start('B')
    text = w.compacted('B', 467_000)  # a window set at 500,000 compacts near 467,000: far from 616,000
    assert 'far from where the gauge expected it' in text and '467000' in text and '616000' in text
    assert w.gaps() == {}
    far = w.state('B')['far_compaction']
    assert (far['pre_tokens'], far['expected'], far['setting']) == (467_000, 616_000, 650_000)
    again = w.compacted('B', 468_000)
    assert 'far from where' not in again, 'said once'
    assert 'boot again in place now' in again


def test_a_near_compaction_is_not_called_far(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)
    w.start('B')
    text = w.compacted('B', 617_538)
    assert 'far from where' not in text and w.gaps()['650000']['gap'] == 32_462
    assert 'far_compaction' not in w.state('B')


def test_a_manual_compaction_is_neither_learned_nor_called_far(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)
    w.start('B')
    text = w.compacted('B', 200_000, trigger='manual')
    assert 'far from where' not in text and w.gaps() == {}


def test_a_resume_learns_nothing(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)
    w.start('B')
    w.compacted('B', 617_538, source='resume')
    assert w.gaps() == {}


def test_the_environment_value_sets_the_key_it_learns_under(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'
    w.start('B')
    w.compacted('B', 370_000)
    assert list(w.gaps()) == ['400000'] and w.gaps()['400000']['setting_source'] == 'env'
    w.said('post-tool', 'B', 10_000)
    assert w.state('B')['lines']['gap'] == 30_000 and w.state('B')['lines']['setting_source'] == 'env'


def test_the_environment_value_beats_the_profile(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'  # the harness obeys it above every file
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert ln['setting'] == 400_000 and ln['compaction'] == 366_000 and ln['hand_over'] == 351_400


def test_an_odd_environment_value_never_stops_the_gauge(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    for i, (val, setting) in enumerate((('\u00b2', 684_000), ('65', 100_000), ('9999999', 1_000_000))):
        w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = val
        sid = f'E{i}'
        w.start(sid)
        assert 'monitoring failed' not in w.said('post-tool', sid, 10_000)
        assert w.state(sid)['lines']['setting'] == setting


# ---- a broken store, and sub-agents ----

def test_a_learned_folder_that_is_a_file_costs_the_re_boot_nothing(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    (tmp_path / 'state').mkdir()
    (tmp_path / 'state' / 'learned').write_text('not a folder', 'utf-8')
    w.start('B')
    text = w.compacted('B', 330_000)
    assert 'boot again in place now' in text and 'monitoring failed' not in text
    assert 'learning the compaction gap failed' in w.state('B')['last_fault']['why']
    assert 'fault_sig' not in w.state('B'), 'kept in the state, not said in the window'


@pytest.mark.parametrize('store', [
    '[1, 2]', '"x"', '{"340000": "x"}', '{"340000": [1]}', '{"340000": {"gap": true}}',
    '{"340000": {"gap": "5"}}', '{"340000": {"gap": 1000000}}', '{"340000": {"gap": -1000000}}', '{"340000": {}}',
    'not json'])
def test_a_broken_gap_file_gives_the_default_gap_and_no_fault(tmp_path: Path, store: str) -> None:
    w = W(tmp_path, 500_000, 340_000)
    d = tmp_path / 'state' / 'learned'
    d.mkdir(parents=True)
    (d / 'compaction-gaps.json').write_text(store, 'utf-8')
    w.start('B')
    text = w.said('post-tool', 'B', 295_000)
    assert 'monitoring failed' not in text and 'run /demo-tl-oldtonew' in text
    assert w.state('B')['lines']['gap'] == GAP and w.state('B')['lines']['gap_source'] == 'default'


def test_a_sub_agents_compaction_is_ignored(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    before = w.state('B')
    sub = {'agent_id': 'a1b2c3', 'agent_type': 'atrio-worker', 'source': 'compact'}
    text = w.said('session-start', 'B', 100_000, tail=boundary(330_000) + '\n', **sub)
    assert text == '' and w.gaps() == {}
    assert w.state('B') == before, 'no re-boot, no state change'
    assert w.said('pre-compact', 'B', agent_id='a1b2c3', agent_type='atrio-worker') == ''
    assert w.state('B') == before
    # the same event without an agent id is the role's own compaction
    assert 'boot again in place now' in w.said('session-start', 'B', source='compact')


def test_an_empty_agent_id_is_the_role_itself(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    text = w.said('session-start', 'B', 100_000, tail=boundary(330_000) + '\n', agent_id='', source='compact')
    assert 'boot again in place now' in text and w.gaps()['340000']['gap'] == 10_000


def test_a_sub_agents_reading_and_prompt_are_ignored(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    assert w.said('post-tool', 'B', 295_000, agent_id='a1', agent_type='x') == ''
    assert w.said('prompt', 'B', 295_000, agent_id='a1', prompt='/demo-cto') == ''
    assert w.state('B').get('role') == 'demo-tl' and 'lines' not in w.state('B')


# ---- the floor, the pre-compact line and status ----

def test_a_window_below_the_floor_is_told_once_per_boot(tmp_path: Path) -> None:
    w = W(tmp_path, 300_000, 229_500)
    w.start('S')
    text = w.said('post-tool', 'S', 60_000)
    assert 'below the floor' in text and 'at least 353334 tokens' in text and 'Work continues' in text
    assert 'below the floor' not in w.said('post-tool', 'S', 61_000)
    assert w.state('S')['lines']['below_floor'] is True
    w.said('session-start', 'S', 150_000, tail=boundary(None) + '\n', source='compact')
    assert 'below the floor' in w.said('post-tool', 'S', 70_000), 'a re-boot checks the floor again'


def test_a_window_just_under_the_floor_is_told_and_one_at_it_is_not(tmp_path: Path) -> None:
    w = W(tmp_path, 353_333, 263_700)
    w.start('S')
    assert 'below the floor' in w.said('post-tool', 'S', 100_000)
    x = W(tmp_path / 'x', 353_334, 263_700)
    x.start('S')
    assert x.said('post-tool', 'S', 100_000) == ''
    assert x.state('S')['lines']['below_floor'] is False


def test_the_pre_compact_line_does_not_name_a_percent(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('S')
    w.said('post-tool', 'S', 295_000)
    subprocess.run([sys.executable, SCRIPT, 'handed-off', 'S'], env=dict(w.env, CLAUDE_CODE_SESSION_ID='S'),
                   capture_output=True, check=False)
    brief = w.said('pre-compact', 'S')
    assert 'handed over at its hand-over line' in brief and '60%' not in brief


def test_status_shows_the_lines_and_the_floor(tmp_path: Path) -> None:
    w = W(tmp_path, 300_000, 229_500)
    w.start('S')
    w.said('post-tool', 'S', 60_000)
    r = subprocess.run([sys.executable, SCRIPT, 'status'], capture_output=True, text=True, check=False,
                       env=dict(w.env, CLAUDE_CODE_SESSION_ID='S'))
    assert 'lines warning' in r.stdout and 'BELOW THE FLOOR' in r.stdout and 'default' in r.stdout
