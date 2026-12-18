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

def test_the_context_plans_values() -> None:
    assert (G.M_TOKENS, G.S_TOKENS, G.GAP_DEFAULT) == (16_000, 50_000, 34_000)
    assert (G.BOOT_TOKENS, G.RESERVE_TOKENS) == (123_000, 20_000)
    assert G.FLOOR_RANGE == 123_000 + 2 * 50_000 == 223_000
    assert G.FLOOR_SETTING == 223_000 + 16_000 + 20_000 + 34_000 == 293_000


def test_place_lines_takes_no_percent() -> None:
    import inspect
    assert list(inspect.signature(G.place_lines).parameters) == ['setting', 'gap']


def test_at_300k_the_lines_come_down_from_the_setting() -> None:
    # compaction = setting - gap; hand-over = compaction - reserve - room; short-step = hand-over - step limit
    assert G.place_lines(300_000) == (180_000, 230_000, 266_000)
    assert not G.below_floor(300_000)


def test_at_400k_the_reference_settings_lines() -> None:
    assert G.place_lines(400_000) == (280_000, 330_000, 366_000)


def test_at_the_floor_the_working_room_holds_exactly_two_step_limits() -> None:
    warn, hand, comp = G.place_lines(293_000)
    assert (warn, hand, comp) == (173_000, 223_000, 259_000)
    assert hand == G.FLOOR_RANGE and warn - G.BOOT_TOKENS == hand - warn == G.S_TOKENS
    assert not G.below_floor(293_000) and G.below_floor(292_999)


def test_below_the_floor_the_lines_keep_their_order_and_never_go_under_one() -> None:
    warn, hand, comp = G.place_lines(250_000)
    assert (warn, hand, comp) == (130_000, 180_000, 216_000) and G.below_floor(250_000)
    assert warn - G.BOOT_TOKENS < G.S_TOKENS, 'less than one step limit between the boot load and the short-step line'
    assert G.place_lines(100_000) == (1, 30_000, 66_000)
    assert G.place_lines(10_000) == (1, 1, 1)  # a setting below the gap


def test_the_gap_is_a_parameter_for_the_rule_not_a_percent() -> None:
    assert G.place_lines(684_000, 50_000) == (548_000, 598_000, 634_000)


def test_the_environment_value_is_ascii_digits_clamped_to_the_floor_and_the_window(
        monkeypatch: pytest.MonkeyPatch) -> None:
    for bad in ('\u00b2', '\u0663\u0660\u0660\u0660\u0660\u0660', 'abc', '', '0', '-5', '9' * 5_000, '1' * 13):
        monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', bad)
        assert G.env_setting() is None, bad[:20]
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '65')
    assert G.effective_setting(1_000_000, 650_000) == 100_000
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '5000000')
    assert G.effective_setting(1_000_000, 650_000) == 1_000_000
    monkeypatch.setenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', '400000')
    assert G.effective_setting(1_000_000, 650_000) == 400_000
    monkeypatch.delenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW')
    assert G.effective_setting(1_000_000, 650_000) == 650_000


# ---- a compaction record, for the hook tests ----

def boundary(pre: int | None, trigger: str = 'auto') -> str:
    rec: dict[str, Any] = {'type': 'system', 'subtype': 'compact_boundary'}
    if pre is not None:
        rec['compactMetadata'] = {'trigger': trigger, 'preTokens': pre}
    return json.dumps(rec)


def asst(used: int) -> str:
    usage = {'input_tokens': 3, 'cache_read_input_tokens': used - 3}
    return json.dumps({'type': 'assistant', 'isSidechain': False, 'message': {'usage': usage}})


# ---- the hook ----

class W:
    def __init__(self, tmp: Path, window: int | None, autocompact: int | None, legacy: bool = False) -> None:
        (tmp / 'proj' / '.claude').mkdir(parents=True)
        cfg: dict[str, Any] = {'roles': {'demo-tl': {'oldtonew': 'demo-tl-oldtonew'},
                                         'demo-cto': {'oldtonew': 'demo-cto-oldtonew'}}}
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

    def state(self, sid: str) -> dict[str, Any]:
        return json.loads((self.tmp / 'state' / f'{sid}.json').read_text('utf-8'))


def test_the_lines_at_one_million_from_the_hook(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 650_000)  # a setting of 650,000: the compaction really fires near 616,000
    w.start('S')
    assert w.said('post-tool', 'S', 529_999) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 530_000)
    assert w.state('S')['lines'] == {'warning': 530_000, 'hand_over': 580_000, 'compaction': 616_000,
                                     'setting': 650_000, 'gap': GAP, 'below_floor': False}
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 580_000)


def test_at_a_setting_of_300k_the_hook_says_each_line_at_its_token(tmp_path: Path) -> None:
    w = W(tmp_path, 400_000, 300_000)  # compaction 266,000, hand-over 230,000, short-step 180,000
    w.start('S')
    assert w.said('post-tool', 'S', 179_999) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 180_000)
    assert w.said('post-tool', 'S', 229_999) == ''
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 230_000)
    ln = w.state('S')['lines']
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['setting']) == (180_000, 230_000, 266_000, 300_000)


def test_the_hand_over_line_is_the_compaction_point_less_the_reserve_and_the_room(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)  # compaction 306,000; less 20,000 and 16,000: 270,000
    w.start('S')
    first = w.said('post-tool', 'S', 269_999)
    assert 'Start no long step' in first and 'run /demo-tl-oldtonew' not in first
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 270_000)
    assert w.state('S')['lines']['hand_over'] == 270_000


def test_the_live_configuration_967000_at_65_with_no_profile_value(tmp_path: Path) -> None:
    w = W(tmp_path, None, None, legacy=True)
    w.start('S')
    w.said('post-tool', 'S', 100_000)
    ln = w.state('S')['lines']
    # the old keys imply a setting of 65 % of 967,000, 628,550; the lines come down from it by the context plan
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['setting']) == \
        (508_550, 558_550, 594_550, 628_550)
    assert w.said('post-tool', 'S', 508_549) == ''
    assert 'Start no long step' in w.said('post-tool', 'S', 508_550)
    assert 'run /demo-tl-oldtonew' in w.said('post-tool', 'S', 558_550)


def test_a_window_only_profile_uses_the_percent_of_the_window_as_its_setting(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, None)  # no autocompact: not the whole window
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert ln['setting'] == 650_000 and ln['compaction'] == 616_000


def test_the_warning_names_the_step_rule_with_s_as_given(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S', 'demo-cto')
    text = w.said('post-tool', 'S', 565_000)  # compaction 650,000, hand-over 614,000, short-step 564,000
    assert 'more than the step limit, 50000 tokens of context' in text and 'the hand-over line is at 614000 tokens' in text
    assert 'Drain' not in text, 'only the TL drains'


DRAIN_PARTS = ('Drain your sub-agents', 'start no new sub-agent', 'by its id', 'finish your current phase', 'push',
               'last commit message', 'end your turn', 'Never stop one', 'cannot be resumed',
               'or at the hand-over line', '40 minutes after this warning', 'ids, not names')


def test_the_tls_warning_names_the_drain(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    text = w.said('post-tool', 'S', 565_000)
    for part in DRAIN_PARTS:
        assert part in text, part
    assert G.DRAIN_MINUTES < 55, 'under the shortest idle compaction measured, 55.2 minutes'


def test_the_drain_is_said_once_with_the_warning(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    assert 'Drain' in w.said('post-tool', 'S', 565_000)
    assert w.said('post-tool', 'S', 570_000) == ''
    assert 'Drain' not in w.said('post-tool', 'S', 614_000), 'the warning came: the hand-over line is the old text'


def test_the_tl_hears_the_drain_when_one_reading_jumps_past_the_warning(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S')
    assert w.said('post-tool', 'S', 540_000) == ''
    text = w.said('post-tool', 'S', 615_000)
    assert 'run /demo-tl-oldtonew' in text
    for part in DRAIN_PARTS:
        assert part in text, part
    assert 'Drain' not in w.said('post-tool', 'S', 640_000), 'said once'


def test_a_jump_in_another_seat_carries_no_drain(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.start('S', 'demo-cto')
    text = w.said('post-tool', 'S', 615_000)
    assert 'run /demo-cto-oldtonew' in text and 'Drain' not in text


def test_the_environment_value_beats_the_profile(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'  # the harness obeys it above every file
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert ln['setting'] == 400_000 and ln['compaction'] == 366_000 and ln['hand_over'] == 330_000


def test_an_odd_environment_value_never_stops_the_gauge(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    for i, (val, setting) in enumerate((('\u00b2', 684_000), ('65', 100_000), ('9999999', 1_000_000))):
        w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = val
        sid = f'E{i}'
        w.start(sid)
        assert 'monitoring failed' not in w.said('post-tool', sid, 10_000)
        assert w.state(sid)['lines']['setting'] == setting


# ---- a broken store, and sub-agents ----

def test_a_sub_agents_compaction_is_ignored(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    before = w.state('B')
    sub = {'agent_id': 'a1b2c3', 'agent_type': 'atrio-worker', 'source': 'compact'}
    text = w.said('session-start', 'B', 100_000, tail=boundary(330_000) + '\n', **sub)
    assert text == ''
    assert not (tmp_path / 'state' / 'learned').exists(), 'nothing is learned from any compaction'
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
    assert 'boot again in place now' in text and 'far from where' not in text
    assert not (tmp_path / 'state' / 'learned').exists()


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
    assert 'below the floor' in text and 'at least 293000 tokens' in text and 'Work continues' in text
    assert 'at least 223000 tokens' in text and 'the hand-over line at 159500 tokens' in text and '%' not in text
    assert 'below the floor' not in w.said('post-tool', 'S', 61_000)
    assert w.state('S')['lines']['below_floor'] is True
    w.said('session-start', 'S', 150_000, tail=boundary(None) + '\n', source='compact')
    assert 'below the floor' in w.said('post-tool', 'S', 70_000), 'a re-boot checks the floor again'


def test_a_setting_just_under_the_floor_is_told_and_one_at_it_is_not(tmp_path: Path) -> None:
    w = W(tmp_path, 400_000, 292_999)
    w.start('S')
    assert 'below the floor' in w.said('post-tool', 'S', 100_000)
    x = W(tmp_path / 'x', 400_000, 293_000)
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
    assert 'the short-step line 109500, the hand-over line 159500, the compaction point 195500' in r.stdout
    assert 'the auto-compact setting 229500 (the harness gap 34000)' in r.stdout and 'BELOW THE FLOOR' in r.stdout
    assert 'warning' not in r.stdout and '%' not in r.stdout


def test_a_compaction_moves_no_line(tmp_path: Path) -> None:
    w = W(tmp_path, 500_000, 340_000)  # the gap is fixed: compaction 306,000 whatever the transcript shows
    w.start('B')
    w.said('post-tool', 'B', 100_000)
    text = w.said('session-start', 'B', 100_000, tail=boundary(330_000) + '\n', source='compact')
    assert 'boot again in place now' in text and 'far from where' not in text
    assert not (tmp_path / 'state' / 'learned').exists() and 'far_compaction' not in w.state('B')
    w.said('post-tool', 'B', 100_000)
    assert w.state('B')['lines']['gap'] == GAP and w.state('B')['lines']['compaction'] == 306_000
    far = w.said('session-start', 'B', 100_000, tail=boundary(467_000) + '\n', source='compact')
    assert 'far from where' not in far


def test_a_huge_digit_string_in_the_environment_never_stops_the_gauge(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '9' * 6_000
    w.start('S')
    assert 'monitoring failed' not in w.said('post-tool', 'S', 10_000)
    assert w.state('S')['lines']['setting'] == 684_000


def test_the_skill_text_names_the_gauges_gap() -> None:
    text = ' '.join((Path(__file__).resolve().parent / 'SKILL.md').read_text(encoding='utf-8').split())
    assert f'the harness gap of {G.GAP_DEFAULT:,} tokens' in text
    assert f'{G.GAP_DEFAULT:,} is the largest gap measured' in text


# ---- the setting from a token key, and the old keys for one release ----

def project(w: W, **keys: Any) -> None:
    cfg = {'roles': {'demo-tl': {'oldtonew': 'demo-tl-oldtonew'}}, **keys}
    (w.tmp / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(cfg), 'utf-8')


def status_line(w: W, sid: str) -> str:
    return subprocess.run([sys.executable, SCRIPT, 'status'], capture_output=True, text=True, check=False,
                          env=dict(w.env, CLAUDE_CODE_SESSION_ID=sid)).stdout


def test_the_projects_autocompact_is_the_setting_where_the_profile_gives_none(tmp_path: Path) -> None:
    w = W(tmp_path, None, None)
    project(w, autocompact=300_000)
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    ln = w.state('S')['lines']
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['setting']) == (180_000, 230_000, 266_000, 300_000)
    assert w.state('S')['capacity']['source'] == 'project' and 'note' not in w.state('S')['capacity']
    assert 'old keys' not in status_line(w, 'S')


def test_the_projects_autocompact_fills_a_seat_whose_profile_gives_a_window_only(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, None)
    project(w, autocompact=330_000, usable_tokens=967_000, compacts_at=65)
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    assert w.state('S')['lines']['setting'] == 330_000 and w.state('S')['lines']['hand_over'] == 260_000


def test_the_seats_profile_setting_wins_over_the_projects(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 400_000)
    project(w, autocompact=300_000)
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    assert w.state('S')['lines']['setting'] == 400_000 and w.state('S')['capacity']['source'] == 'profile'


def test_status_drops_the_old_keys_note_where_the_environment_variable_sets_the_line(tmp_path: Path) -> None:
    w = W(tmp_path, None, None)
    project(w, usable_tokens=500_000, compacts_at=66)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    out = status_line(w, 'S')
    assert w.state('S')['capacity']['source'] == 'env' and 'old keys' not in out


def test_only_the_old_keys_still_work_by_the_new_arithmetic_and_status_names_the_new_key(tmp_path: Path) -> None:
    w = W(tmp_path, None, None)
    project(w, usable_tokens=500_000, compacts_at=66)
    spec = json.loads((w.tmp / 'proj' / '.claude' / 'roleopt.json').read_text('utf-8'))
    spec['roles']['demo-tl']['hand_off_at'] = 60
    (w.tmp / 'proj' / '.claude' / 'roleopt.json').write_text(json.dumps(spec), 'utf-8')
    w.start('S')
    assert w.said('post-tool', 'S', 10_000).count('hand_off_at places no line now') == 1
    ln = w.state('S')['lines']
    # the setting the old keys imply: 66 % of 500,000; hand_off_at moves no line
    assert (ln['warning'], ln['hand_over'], ln['compaction'], ln['setting']) == (210_000, 260_000, 296_000, 330_000)
    assert 'Start no long step' in w.said('post-tool', 'S', 210_000)
    out = status_line(w, 'S')
    assert 'old keys usable_tokens and compacts_at' in out and '"autocompact"' in out
    assert 'hand_off_at places no line' in out and out.startswith('roleopt status: OK')


def test_a_project_autocompact_that_is_no_number_is_a_fault_said_once(tmp_path: Path) -> None:
    w = W(tmp_path, None, None)
    project(w, autocompact='three hundred thousand')
    w.start('S')
    text = w.said('post-tool', 'S', 10_000)
    assert 'context monitoring failed' in text and 'autocompact' in text and 'not an authority guard' in text
    assert 'only watches' not in text


def test_status_names_the_settings_own_source_not_the_windows(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, None)  # the profile gives the window only
    project(w, autocompact=330_000)
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    out = status_line(w, 'S')
    assert 'window 1000000 tokens, setting from the project autocompact' in out and 'profile' not in out


def test_a_roles_old_hand_off_at_is_said_once_per_boot_in_the_window_and_kept_in_status(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 400_000)
    project(w, autocompact=400_000)
    cfg_path = w.tmp / 'proj' / '.claude' / 'roleopt.json'
    cfg = json.loads(cfg_path.read_text('utf-8'))
    cfg['roles']['demo-tl']['hand_off_at'] = 40
    cfg_path.write_text(json.dumps(cfg), 'utf-8')
    w.start('S')
    first = w.said('post-tool', 'S', 10_000)
    assert 'hand_off_at places no line now' in first
    assert w.said('post-tool', 'S', 11_000) == ''
    assert 'hand_off_at places no line now' in status_line(w, 'S')
    w.said('pre-compact', 'S')
    w.said('session-start', 'S', source='compact')  # a new boot: said again
    assert 'hand_off_at places no line now' in w.said('post-tool', 'S', 12_000)


def test_the_alarm_names_both_places_and_waits_for_growth_after_a_late_hand_over(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 400_000)
    w.start('S')
    w.said('post-tool', 'S', 401_000)
    w.said('post-tool', 'S', 404_000)  # gate 2 held the hand-over until the context stood at the setting
    subprocess.run([sys.executable, SCRIPT, 'handed-off', 'S'], env=dict(w.env, CLAUDE_CODE_SESSION_ID='S'),
                   capture_output=True, check=False)
    # `handed-off` saved no reading; its own post-tool hook is the first reading after it: the baseline, no alarm
    assert 'no compaction came' not in w.said('post-tool', 'S', 405_500)
    assert w.state('S')['handed_off_used'] == 405_500
    alarm = w.said('post-tool', 'S', 405_501)
    assert '--autocompact' in alarm and 'autoCompactWindow' in alarm and 'probably not in force' in alarm
    assert 'likely launched' not in alarm and '%' not in alarm


def test_status_and_the_alarm_name_the_environment_variable_when_it_sets_the_setting(tmp_path: Path) -> None:
    w = W(tmp_path, 1_000_000, 684_000)
    w.env['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] = '400000'
    w.start('S')
    w.said('post-tool', 'S', 10_000)
    assert 'setting from the environment variable CLAUDE_CODE_AUTO_COMPACT_WINDOW' in status_line(w, 'S')
    w.said('post-tool', 'S', 404_000)
    subprocess.run([sys.executable, SCRIPT, 'handed-off', 'S'], env=dict(w.env, CLAUDE_CODE_SESSION_ID='S'),
                   capture_output=True, check=False)
    w.said('post-tool', 'S', 405_000)
    alarm = w.said('post-tool', 'S', 406_000)
    assert '--autocompact' in alarm and 'autoCompactWindow' in alarm and 'CLAUDE_CODE_AUTO_COMPACT_WINDOW' in alarm
