"""The gauge's board note (brief atrio-20261216-2, Lane Records): with a role's boot line and on its prompt hook it
runs the project's `atrio_check.py --board` and prints each stale record with its owner, never failing the hook.

    <full-path python> -m pytest test_roleopt_board.py -q
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_roleopt_gauge import G, tokens  # noqa: E402

FAKE = """import sys
print(open(sys.argv[0] + '.out', encoding='utf-8').read(), end='')
sys.exit(1)
"""
REAL_TOOLS = Path(__file__).resolve().parents[1] / 'atrio' / 'tools'  # beside this skill, installed or not


def stale(n: int) -> str:
    return ''.join(f'STALE  board/briefs/b{i}.md:8: items: absent (owner: CTO)\n' for i in range(n)) + (
        f'FAIL  board records: {n} stale\n')


def fake_check(g: G, text: str, rel: str = 'tools/atrio_check.py') -> Path:
    script = g.tmp / 'proj' / Path(rel)
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(FAKE, 'utf-8')
    Path(str(script) + '.out').write_text(text, 'utf-8')
    return script


@pytest.fixture
def g(tmp_path: Path) -> G:
    return G(tmp_path)


def test_the_boot_prompt_prints_each_stale_record_with_its_owner(g: G) -> None:
    fake_check(g, stale(2))
    out = g.said('prompt', 'B1', 100, prompt='/demo-tl')
    assert out.count('(owner: CTO)') == 2 and 'board/briefs/b0.md:8' in out and 'board/briefs/b1.md:8' in out, out
    assert '[roleopt demo-tl] stale board records' in out
    assert 'FAIL  board records' not in out  # one line per record, not the check's own closing line


def test_the_lines_are_capped_and_the_rest_counted(g: G) -> None:
    fake_check(g, stale(8))
    out = g.said('prompt', 'B2', 100, prompt='/demo-tl')
    assert out.count('(owner: CTO)') == 5 and 'and 3 more' in out, out


def test_a_long_record_line_is_cut(g: G) -> None:
    fake_check(g, 'STALE  ' + 'x' * 600 + ' (owner: TL)\n')
    out = g.said('prompt', 'B3', 100, prompt='/demo-tl')
    assert max(len(x) for x in out.splitlines()) < 300 and '...' in out, out


@pytest.mark.parametrize('source', ['compact', 'resume'])
def test_the_re_boot_line_carries_the_stale_records(g: G, source: str) -> None:
    g.said('prompt', 'B4', 100, prompt='/demo-tl')
    fake_check(g, stale(1))
    out = g.said('session-start', 'B4', source=source)
    assert 'boot again in place now' in out and 'board/briefs/b0.md:8' in out, out


def test_a_later_prompt_says_it_again_only_after_the_interval(g: G) -> None:
    fake_check(g, stale(1))
    assert 'stale board records' in g.said('prompt', 'B5', 100, prompt='/demo-tl')
    assert g.said('prompt', 'B5', 100, prompt='go on') == ''  # just looked
    state = next((g.tmp / 'state').glob('*B5*.json'))  # the state file, not the event log beside it
    data = json.loads(state.read_text('utf-8'))
    data['board_at'] = time.time() - 3600
    state.write_text(json.dumps(data), 'utf-8')
    assert 'stale board records' in g.said('prompt', 'B5', 100, prompt='go on')


def test_a_window_that_is_no_role_hears_nothing_of_the_board(g: G) -> None:
    fake_check(g, stale(1))
    assert g.said('prompt', 'B6', 100, prompt='hello') == ''


def test_nothing_stale_adds_nothing(g: G) -> None:
    fake_check(g, 'ok    board records: none stale\n')
    assert g.said('prompt', 'B7', 100, prompt='/demo-tl') == ''


def test_no_check_in_the_project_adds_nothing(g: G) -> None:
    assert g.said('prompt', 'B8', 100, prompt='/demo-tl') == ''


def test_a_check_that_fails_to_run_adds_nothing_and_the_hook_still_succeeds(g: G) -> None:
    script = fake_check(g, '')
    script.write_text('raise SystemExit(7 // 0)\n', 'utf-8')
    code, out = g.call('prompt', 'B9', 100, prompt='/demo-tl')
    assert code == 0 and out == ''


def test_an_adopting_projects_copy_is_read_before_the_repositorys_own(g: G) -> None:
    fake_check(g, 'STALE  own.md:1: from tools (owner: CTO)\n', 'tools/atrio_check.py')
    fake_check(g, 'STALE  copy.md:1: from the copy (owner: TL)\n', '.claude/atrio/tools/atrio_check.py')
    out = g.said('prompt', 'B10', 100, prompt='/demo-tl')
    assert 'copy.md:1' in out and 'own.md' not in out, out


@pytest.mark.real_checkout
def test_the_real_check_reports_a_stale_page_through_the_gauge(g: G) -> None:
    dest = g.tmp / 'proj' / 'tools'
    dest.mkdir(parents=True, exist_ok=True)
    for name in ('atrio_check.py', 'atrio_paths.py', 'merge.py'):
        shutil.copy(REAL_TOOLS / name, dest / name)
    board = g.tmp / 'proj' / 'board'
    (board / 'decisions').mkdir(parents=True)
    (board / 'BOARD.md').write_text('# Board\nRefreshed: 2026-12-17 09:00 local.\n', 'utf-8')
    (board / 'decisions' / '2026-12-18-x.md').write_text('---\ndate: 2026-12-18\nkind: direction\n---\n# x\n', 'utf-8')
    out = g.said('prompt', 'B11', 100, prompt='/demo-tl')
    assert 'board/BOARD.md:2:' in out and '(owner: CTO)' in out, out
    assert os.path.isdir(board)


def test_a_fresh_start_is_not_a_re_boot_and_hears_nothing_of_the_board(g: G) -> None:
    g.said('prompt', 'B12', 100, prompt='/demo-tl')
    fake_check(g, stale(1))
    assert g.said('session-start', 'B12', source='startup') == ''


def test_a_check_that_times_out_adds_nothing_and_raises_nothing(tmp_path: Path) -> None:
    import importlib.util
    spec = importlib.util.spec_from_file_location('gauge_board_timeout', str(Path(__file__).parent / 'roleopt_gauge.py'))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    script = tmp_path / 'tools' / 'atrio_check.py'
    script.parent.mkdir()
    script.write_text('import time\ntime.sleep(30)\n', 'utf-8')
    mod.BOARD_TIMEOUT_S = 1
    assert mod.board_note(str(tmp_path), '[x]') is None


def test_a_check_slower_than_the_limit_adds_nothing_and_the_hook_still_succeeds(g: G) -> None:
    script = fake_check(g, '')
    script.write_text('import time\ntime.sleep(60)\n', 'utf-8')
    started = time.time()
    code, out = g.call('prompt', 'B11', 100, prompt='/demo-tl')
    assert code == 0 and 'stale board records' not in out
    assert time.time() - started < 15


def test_the_check_limit_stays_well_inside_the_hooks_fifteen_seconds() -> None:
    import roleopt_gauge
    assert roleopt_gauge.BOARD_TIMEOUT_S <= 5


def test_a_fault_in_the_boards_own_step_never_fails_the_hook(g: G) -> None:
    fake_check(g, stale(1))
    g.said('prompt', 'B12', 100, prompt='/demo-tl')
    state = next((g.tmp / 'state').glob('*B12*.json'))
    data = json.loads(state.read_text('utf-8'))
    data['board_at'] = 'not a number'  # the board step's own read of it raises outside the check's call
    state.write_text(json.dumps(data), 'utf-8')
    code, out = g.call('prompt', 'B12', tokens(62), prompt='go on')  # past the hand-over line: the core speaks
    assert code == 0 and 'stale board records' not in out
    assert 'monitoring failed' not in out, out  # the board's own guard holds it; the gauge's outer guard is not reached


def warned(n: int) -> str:
    return ''.join(f'WARN  board/briefs/w{i}.md:8: front matter: items: absent (owner: CTO)\n' for i in range(n)) + (
        f'ok    board records: none stale ({n} warnings)\n')


@pytest.mark.parametrize('faults, warnings', [(10, 100), (60, 30)])
def test_the_warning_count_comes_from_the_closing_line_past_the_fifty_line_cap(g: G, faults: int,
                                                                               warnings: int) -> None:
    shown = ''.join(f'STALE  board/briefs/b{i}.md:8: items: absent (owner: CTO)\n' for i in range(min(faults, 50)))
    shown += ''.join(f'WARN  board/briefs/w{i}.md:8: items: absent (owner: CTO)\n' for i in range(50 - min(faults, 50)))
    fake_check(g, shown + f'FAIL  board records: {faults} stale ({warnings} warnings)\n')
    out = g.said('prompt', 'B23', 100, prompt='/demo-tl')
    assert f'{warnings} board warnings' in out and 'stale board records' in out, out


def test_the_note_with_warnings_only_counts_them_and_names_the_command(g: G) -> None:
    fake_check(g, warned(3))
    out = g.said('prompt', 'B20', 100, prompt='/demo-tl')
    assert '3 board warnings' in out and 'atrio_check.py --board' in out and 'board/briefs/w0.md' not in out, out
    assert 'stale board records' not in out


def test_the_note_with_one_fault_and_warnings_lists_the_fault_then_counts_the_warnings(g: G) -> None:
    fake_check(g, 'STALE  board/briefs/x/lanes.md:8: Lane S has no state line (owner: TL)\n' + warned(6))
    out = g.said('prompt', 'B21', 100, prompt='/demo-tl')
    assert out.count('(owner: TL)') == 1 and '6 board warnings' in out, out
    assert out.index('lanes.md:8') < out.index('6 board warnings')


def test_a_lane_gap_behind_six_warning_briefs_is_in_the_notes_first_lines(g: G) -> None:
    dest = g.tmp / 'proj' / 'tools'
    dest.mkdir(parents=True, exist_ok=True)
    for name in ('atrio_check.py', 'atrio_paths.py', 'merge.py'):
        shutil.copy(REAL_TOOLS / name, dest / name)
    briefs = g.tmp / 'proj' / 'board' / 'briefs'
    (briefs / 'atrio-20261299-9').mkdir(parents=True)
    for n in range(6):
        (briefs / f'atrio-20261299-{n}.md').write_text(
            '---\nid: atrio-20261299-1\nfrom: CTO\nto: TL\ndate: 2026-12-18\nform: short\nclass: standard\n---\n# B\n',
            'utf-8')
    (briefs / 'atrio-20261299-9' / 'lanes.md').write_text(
        '# Lanes\n\n## Lanes\n\n- **Lane S**: `issue/s`.\n\n## Lane states\n', 'utf-8')
    out = g.said('prompt', 'B22', 100, prompt='/demo-tl')
    assert 'Lane S' in out and '(owner: TL)' in out and '6 board warnings' in out, out
