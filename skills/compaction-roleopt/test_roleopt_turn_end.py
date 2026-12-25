"""Gate 1 with the words of 2.10 (ticket T-5): a turn does not end while the role's own work is not committed, and the
state file is asked for only above 200,000 tokens, after a commit of the role's own. The switch is a key at the top of
.claude/roleopt.json; without it the gauge answers and writes byte for byte what it did before the change.

    <full-path python> -m pytest test_roleopt_turn_end.py -q
"""
from __future__ import annotations

import datetime
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from types import ModuleType, SimpleNamespace
from typing import Any

import pytest

from test_roleopt_gate1_shell import commit_file, shell
from test_roleopt_gates import IDENT, SCRIPT, USABLE, G, _gauge, asst, g, gated, git, state_text  # noqa: F401
# gate 3's own tests, collected here again: the fixture below runs each of them with the key set. The two that name the
# headings a file lacks are not here: with the key those are other headings (test_roleopt_hand_over.py)
from test_roleopt_gates import (  # noqa: F401
    test_a_fault_in_gate_3_is_logged_said_once_and_lets_the_hand_over_through,
    test_a_missing_state_file_is_refused_and_logged_and_nothing_is_marked,
    test_a_role_may_name_its_own_headings, test_a_role_may_set_its_cap,
    test_a_state_file_far_over_its_cap_is_refused, test_a_state_file_not_committed_is_refused,
    test_a_state_file_older_than_the_warning_is_refused_until_it_is_written_again,
    test_each_log_line_carries_the_state_files_write_time,
    test_the_gates_git_call_drops_inherited_git_variables,
    test_the_warning_time_survives_a_resume_and_a_compaction_clears_it,
    test_without_the_state_file_key_handed_off_is_todays)
from test_roleopt_gates_phase2 import call, load, main_in, stop, working

BASE = '2a3f2c9669eeaef0983217bdae830c7b3a9c163b'  # main before this change
OPEN, STATE = 'work of yours is not committed: ', 'your state file board/state/tl.md is older than your own work'


def words(g: G, value: Any = '2.10') -> None:
    """The project's switch as `value`; None takes the key out."""
    p = g.proj / '.claude' / 'roleopt.json'
    cfg = json.loads(p.read_text('utf-8'))
    cfg.pop('words', None)
    p.write_text(json.dumps(cfg if value is None else {**cfg, 'words': value}), 'utf-8')


@pytest.fixture(autouse=True)
def switched_on(monkeypatch: pytest.MonkeyPatch) -> None:
    """Every project these tests make has the key; a test of the old way takes it out."""
    plain = G.config

    def config(self: G, roles: dict[str, Any]) -> None:
        plain(self, roles)
        words(self)
    monkeypatch.setattr(G, 'config', config)


def write(g: G, sid: str, path: Path | str, tool: str = 'Write', used: int = 90_000, **more: Any) -> Path:
    """A file tool's write: the file, then the post-tool hook that follows it."""
    p = g.proj / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'{time.time_ns()}\n', 'utf-8')
    told = {'notebook_path' if tool == 'NotebookEdit' else 'file_path': str(p)}
    r = call(g, 'post-tool', sid, used=used, tool_name=tool, tool_input=told, **more)
    assert r.returncode == 0, r.stderr
    return p


def save(where: Path, *paths: str) -> None:
    git(where, 'add', '-A', '--', *(paths or ('.',)))
    git(where, 'commit', '-q', '-m', 'work')


def worktree(g: G, name: str = 'x') -> Path:
    git(g.proj, 'worktree', 'add', '-q', '-b', name, f'.worktrees/{name}')
    return g.proj / '.worktrees' / name


def misses(g: G, sid: str) -> list[dict[str, Any]]:
    return [e['detail'] for e in g.named(sid, 'gate miss')]


def asked_for(why: str) -> str:
    """The names a refusal gives, up to its way out."""
    assert OPEN in why, why
    return why.split(OPEN)[1].split(': commit it on its branch, or take it back')[0]


# ---- the switch ----

class Clock:
    """A clock both runs of a comparison read the same: it goes on a little at each look, and by a minute at each step."""

    def __init__(self, start: float) -> None:
        self.now = start

    def time(self) -> float:
        self.now += 0.001
        return self.now


def played(source: Path, g: G, monkeypatch: pytest.MonkeyPatch, start: float) -> tuple[list[Any], dict[str, bytes]]:
    """One gauge taken through a fixed story in a fresh project: its answers, and every file it wrote."""
    for d in (g.proj, g.states):
        shutil.rmtree(d, ignore_errors=True, onexc=lambda f, p, _: (os.chmod(p, 0o700), f(p)))
    (g.proj / '.claude').mkdir(parents=True)
    g.config({'demo-tl': {'oldtonew': 'demo-tl-oldtonew', 'state_file': 'board/state/tl.md'},
              'demo-cto': {'state_file': 'board/state/cto.md', 'boot_gate': True}, 'demo-architect': {}})
    words(g, None)
    clock = Clock(start)
    env = {**os.environ, **IDENT}

    def stamp(p: Path) -> None:
        os.utime(p, (clock.now, clock.now))

    def commit(*rels: str) -> None:
        when = {k: f'{int(clock.now)} +0000' for k in ('GIT_COMMITTER_DATE', 'GIT_AUTHOR_DATE')}
        for args in (['add', '--', *rels], ['commit', '-q', '-m', 'x']):
            r = _gauge().run_git(args, cwd=str(g.proj), env={**env, **when}, capture_output=True, check=False)
            assert r.returncode == 0, r.stderr
        for p in (g.proj / '.git' / 'logs').rglob('*'):
            stamp(p)

    def put(rel: str, text: str = 'x') -> str:
        p = g.proj / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, 'utf-8')
        stamp(p)
        return str(p)

    spec = importlib.util.spec_from_file_location('gauge_played', source)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.SELF = 'the/gauge.py'  # the path it prints in its commands
    mod.time = SimpleNamespace(time=clock.time, sleep=time.sleep, monotonic=time.monotonic)

    class Now(datetime.datetime):
        @classmethod
        def now(cls, tz: Any = None) -> datetime.datetime:
            return datetime.datetime.fromtimestamp(clock.time(), tz)
    mod.datetime = SimpleNamespace(datetime=Now, timezone=datetime.timezone)
    said: list[Any] = []

    def run(sid: str, *argv: str, used: int = 90_000, **hook: Any) -> None:
        clock.now += 60
        g.transcript.write_text(asst(used) + '\n', 'utf-8')
        body = {'session_id': sid, 'transcript_path': str(g.transcript), 'cwd': str(g.proj), **hook}
        out, err = io.StringIO(), io.StringIO()
        with monkeypatch.context() as m:
            m.setattr(sys, 'stdin', io.TextIOWrapper(io.BytesIO(json.dumps(body).encode())))
            m.setattr(sys, 'stdout', out)
            m.setattr(sys, 'stderr', err)
            m.setenv('CLAUDE_CODE_SESSION_ID', sid)
            code = mod.main(['gauge', *argv])
        said.append((argv, code, out.getvalue(), err.getvalue()))

    git(g.proj, 'init', '-q')
    put('board/state/tl.md', '# state\n')
    commit('board/state/tl.md')
    for sid, role in (('S1', 'tl'), ('S2', 'cto')):
        run(sid, 'prompt', prompt=f'/demo-{role}')
        run(sid, 'stop', stop_hook_active=False)
        for used in (90_000, 210_000):
            run(sid, 'post-tool', used=used, tool_name='Write', tool_input={'file_path': put(f'docs/{sid}{used}.md')})
            run(sid, 'stop', stop_hook_active=False)
            run(sid, 'stop', stop_hook_active=True)
            run(sid, 'post-tool', used=used, tool_name='SendMessage', tool_input={'to': 'x', 'message': 'y'})
            run(sid, 'stop', stop_hook_active=False)
            put(f'board/state/{role}.md', '# state\nnow\n')
            run(sid, 'stop', stop_hook_active=True)
            run(sid, 'pre-tool', tool_name='Bash', tool_input={'command': 'x'}, tool_use_id=f't{used}')
            commit(f'docs/{sid}{used}.md')
            run(sid, 'post-tool', used=used, tool_name='Bash', tool_input={'command': 'x'}, tool_use_id=f't{used}')
            run(sid, 'stop', stop_hook_active=False)
        run(sid, 'post-tool', used=210_000, tool_name='Edit', tool_input={'file_path': str(g.tmp / 'out.md')})
        run(sid, 'post-tool', used=210_000, agent_id='a1', tool_name='Edit',
            tool_input={'file_path': str(g.proj / 'docs' / 'agent.md')})
        run(sid, 'pre-tool', tool_name='Agent', tool_input={'prompt': 'x'})
        run(sid, 'booted', sid)
        run(sid, 'post-tool', used=USABLE - 1_000, tool_name='Read', tool_input={'file_path': str(g.sfile)})
        run(sid, 'handed-off', sid)
        put(f'board/state/{role}.md', state_text())
        commit(f'board/state/{role}.md')
        for verb in ('status', 'handed-off', 'check'):
            run(sid, verb, sid)
        run(sid, 'pre-compact', trigger='auto')
        run(sid, 'session-start', source='compact')
        run(sid, 'stop', stop_hook_active=False)
        run(sid, 'status', sid)
    return said, {p.name: p.read_bytes() for p in sorted(g.states.iterdir())}


def test_without_the_key_every_answer_and_every_written_byte_is_the_old_gauges(
        g: G, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Old against new, side by side. A later change that alters the way without the key on purpose moves BASE to the
    commit of main that holds it; when the way without the key is taken out, this test goes with it."""
    r = _gauge().run_git(['-C', str(Path(SCRIPT).parent), 'show', f'{BASE}:skills/compaction-roleopt/roleopt_gauge.py'],
                         capture_output=True, check=False)
    if r.returncode:
        pytest.skip(f'the commit {BASE[:8]} is not in this clone; fetch it to run')
    old = tmp_path / 'old_gauge.py'
    old.write_bytes(r.stdout)
    for k, v in g.env.items():
        if k.startswith(('CLAUDE_', 'ROLEOPT_')):
            monkeypatch.setenv(k, v)
    monkeypatch.delenv('CLAUDE_CODE_AUTO_COMPACT_WINDOW', raising=False)
    start = float(int(time.time()) - 86_400)
    before, after = (played(p, g, monkeypatch, start) for p in (old, Path(SCRIPT)))
    assert before[0] == after[0]
    assert before[1] == after[1]
    text = str(before[0])
    for reached in ('is older than this turn', 'the boot is not done', 'handed-off refused', 'marked handed off',
                    'a turn let end with its state file older'):
        assert reached in text, f'the story does not reach "{reached}"'


def test_another_value_counts_as_absent_and_status_says_so(g: G) -> None:
    for i, value in enumerate(('2.11', 2.10, True, None, ['2.10'])):
        sid = f'V{i}'
        p = g.proj / '.claude' / 'roleopt.json'
        p.write_text(json.dumps({**json.loads(p.read_text('utf-8')), 'words': value}), 'utf-8')
        working(g, sid)
        write(g, sid, f'docs/{sid}.md')
        assert not {'wrote', 'own_commit'} & set(g.state(sid)), value
        assert 'is older than this turn' in stop(g, sid), 'the old gate 1'
        line = g.cli('status', sid, sid=sid).stdout
        assert f'"words" in .claude/roleopt.json is {json.dumps(value)}, not "2.10": it counts as absent' in line
    for value in ('2.10', None):
        words(g, value)
        assert 'counts as absent' not in g.cli('status', 'V0', sid='V0').stdout


def test_a_role_without_a_state_file_has_no_gate_1(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {}})
    working(g, 'V9')
    write(g, 'V9', 'docs/a.md')
    assert stop(g, 'V9') == '' and 'wrote' not in g.state('V9')


# ---- the open work ----

def test_an_open_file_of_the_roles_own_holds_the_turn_until_the_commit(g: G) -> None:
    working(g, 'A1')
    write(g, 'A1', 'docs/a.md')
    why = stop(g, 'A1')
    assert asked_for(why) == 'docs/a.md' and STATE not in why
    assert g.named('A1', 'refused')[-1]['detail']['gate'] == 1
    save(g.proj, 'docs/a.md')
    assert stop(g, 'A1') == ''
    assert g.state('A1')['wrote'] == {} and not misses(g, 'A1'), 'what is committed leaves the list'


@pytest.mark.parametrize('active', [True, False])
def test_a_reason_is_said_once_and_the_second_stop_logs_a_miss(g: G, active: bool) -> None:
    working(g, 'A2')
    write(g, 'A2', 'docs/a.md')
    assert OPEN in stop(g, 'A2')
    for _ in range(3):
        assert stop(g, 'A2', active=active) == ''
    assert misses(g, 'A2') == [{'gate': 1, 'call': 'stop', 'open': 1, 'files': ['docs/a.md'], 'blocked': True}]
    assert 'a turn let end with 1 file not committed, after its block (gate 1)' in g.cli('check', 'A2').stdout
    write(g, 'A2', 'docs/a.md')
    assert OPEN in stop(g, 'A2'), 'written again: a new reason'


def test_under_the_flag_nothing_blocks_and_the_next_turn_asks(g: G) -> None:
    working(g, 'A3')
    write(g, 'A3', 'docs/a.md')
    assert stop(g, 'A3', active=True) == ''
    assert OPEN in stop(g, 'A3') and stop(g, 'A3') == ''
    assert [m['blocked'] for m in misses(g, 'A3')] == [False, True]


def test_another_roles_open_file_in_the_main_checkout_is_not_asked_for(g: G) -> None:
    working(g, 'A4')
    (g.proj / 'docs').mkdir()
    (g.proj / 'docs' / 'theirs.md').write_text('x', 'utf-8')
    write(g, 'A4', 'docs/mine.md')
    assert asked_for(stop(g, 'A4')) == 'docs/mine.md'
    save(g.proj, 'docs/mine.md')
    assert stop(g, 'A4') == '' and not misses(g, 'A4')


@pytest.mark.parametrize('tool', ['Write', 'Edit', 'NotebookEdit', 'MultiEdit'])
def test_every_file_tool_is_remembered(g: G, tool: str) -> None:
    working(g, 'A5')
    write(g, 'A5', 'docs/a.ipynb', tool=tool)
    assert asked_for(stop(g, 'A5')) == 'docs/a.ipynb'


def test_nothing_outside_the_project_and_nothing_of_a_sub_agent_is_kept(g: G) -> None:
    working(g, 'A6')
    write(g, 'A6', g.tmp / 'outside.md')
    write(g, 'A6', g.tmp / 'project-like' / 'a.md')
    write(g, 'A6', 'docs/agent.md', agent_id='a1')
    call(g, 'post-tool', 'A6', used=90_000, tool_name='Read', tool_input={'file_path': str(g.sfile)})
    assert 'wrote' not in g.state('A6') and stop(g, 'A6') == ''


def test_a_worktree_is_looked_at_whole_and_says_where(g: G) -> None:
    working(g, 'B1')
    w = worktree(g)
    write(g, 'B1', w / 'code.py')
    save(w)
    (w / 'by_shell.py').write_text('x', 'utf-8')
    (w / 'board' / 'state' / 'tl.md').write_text('x', 'utf-8')
    assert asked_for(stop(g, 'B1')) == '.worktrees/x/board/state/tl.md, .worktrees/x/by_shell.py'
    assert stop(g, 'B1') == '' and misses(g, 'B1')[0]['open'] == 2, 'still open, though the written file is committed'
    save(w)
    assert stop(g, 'B1') == '' and g.state('B1')['wrote'] == {} == g.state('B1')['open_asked']


def test_an_agents_open_work_in_the_roles_worktree_is_asked_about_once(g: G) -> None:
    working(g, 'B2')
    w = worktree(g)
    write(g, 'B2', w / 'code.py')
    assert OPEN in stop(g, 'B2')
    for i in range(3):
        (w / f'agent{i}.py').write_text('x', 'utf-8')
        assert stop(g, 'B2') == ''
    assert len(misses(g, 'B2')) == 1


def test_a_project_that_is_itself_a_worktree_is_shared(g: G) -> None:
    w = worktree(g)
    (w / '.claude').mkdir()
    shutil.copy(g.proj / '.claude' / 'roleopt.json', w / '.claude')
    g.env['CLAUDE_PROJECT_DIR'] = str(w)
    working(g, 'B3')
    write(g, 'B3', w / 'mine.md')
    (w / 'theirs.md').write_text('x', 'utf-8')
    assert asked_for(stop(g, 'B3')) == 'mine.md'


def test_a_nested_repository_is_asked_for_the_roles_own_files_only(g: G) -> None:
    working(g, 'B4')
    sub = g.proj / 'nested'
    sub.mkdir()
    git(sub, 'init', '-q')
    write(g, 'B4', sub / 'mine.md')
    (sub / 'theirs.md').write_text('x', 'utf-8')
    assert asked_for(stop(g, 'B4')) == 'nested/mine.md'


def test_five_names_at_most_the_newest_first_and_the_rest_counted(g: G) -> None:
    working(g, 'B5')
    for i in range(7):
        write(g, 'B5', f'docs/f{i}.md')
    assert asked_for(stop(g, 'B5')) == ', '.join(f'docs/f{i}.md' for i in (6, 5, 4, 3, 2)) + ' and 2 more'


def test_ignored_and_gone_files_do_not_count_and_a_new_worktree_neither(g: G) -> None:
    (g.proj / '.gitignore').write_text('*.log\n', 'utf-8')
    working(g, 'B6')
    write(g, 'B6', 'run.log')
    write(g, 'B6', '.git/info/exclude')
    write(g, 'B6', 'docs/gone.md').unlink()
    (write(g, 'B6', 'below/name.md')).unlink()
    (g.proj / 'below').rmdir()
    (g.proj / 'below').write_text('a file now', 'utf-8')  # the written name lies below a file
    w = worktree(g)
    write(g, 'B6', w / 'a.md')
    git(g.proj, 'worktree', 'remove', '--force', str(w))
    assert len(g.state('B6')['wrote']) == 5
    assert stop(g, 'B6') == '' and g.state('B6')['wrote'] == {}
    assert not g.named('B6', 'gate fault')


def test_a_name_with_signs_git_reads_as_a_pattern(g: G) -> None:
    working(g, 'B7')
    write(g, 'B7', 'docs/[a] b\u00e9.md')
    (g.proj / 'docs' / 'a b\u00e9.md').write_text('x', 'utf-8')
    assert asked_for(stop(g, 'B7')) == 'docs/[a] b\u00e9.md'


def test_a_name_in_another_letter_case_is_the_same_file_only_where_the_disk_says_so(g: G) -> None:
    working(g, 'B8')
    write(g, 'B8', 'docs/Mine.md')
    save(g.proj, 'docs/Mine.md')
    write(g, 'B8', 'docs/mine.md')
    one = (g.proj / 'docs' / 'Mine.md').samefile(g.proj / 'docs' / 'mine.md')
    named = asked_for(stop(g, 'B8'))
    assert named.lower() == 'docs/mine.md' if one else named == 'docs/mine.md'
    save(g.proj, 'docs')
    if not one:
        (g.proj / 'docs' / 'Mine.md').write_text('another role changed it', 'utf-8')
    write(g, 'B8', 'docs/other.md')
    assert asked_for(stop(g, 'B8')) == 'docs/other.md'


def test_a_project_named_through_a_link_or_in_another_case_is_the_same_project(g: G) -> None:
    link = g.tmp / 'link'
    if os.name == 'nt':  # a junction: an account without the right to make links may make one
        import _winapi
        _winapi.CreateJunction(str(g.proj), str(link))
    else:
        link.symlink_to(g.proj, target_is_directory=True)
    working(g, 'B9')
    write(g, 'B9', link / 'docs' / 'a.md')
    assert asked_for(stop(g, 'B9')) == 'docs/a.md'
    other = g.tmp / 'PROJ'
    if other.exists():
        write(g, 'B9', other / 'docs' / 'b.md')
        assert 'b.md' in asked_for(stop(g, 'B9'))


def test_very_many_files_are_asked_for_without_naming_them_to_git(g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    mod = load(monkeypatch, g)
    (g.proj / 'theirs.md').write_text('x', 'utf-8')
    (g.proj / 'mine.md').write_text('x', 'utf-8')
    monkeypatch.setattr(mod, 'PATHSPEC_CHARS', 0)
    top = os.path.realpath(g.proj)
    assert mod.open_files(top, {os.path.join(top, 'mine.md'): 1.0}, False) == [os.path.join(top, 'mine.md')]


def test_two_spellings_of_one_file_keep_the_newer_write(g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    mod = load(monkeypatch, g)
    top = os.path.realpath(g.proj)
    old, new = os.path.join(top, 'Mine.md'), os.path.join(top, 'mine.md')
    Path(old).write_text('x', 'utf-8')
    if not os.path.exists(new):
        os.link(old, new)  # a disk that tells letter cases apart: one file under both names
    assert set(mod.open_files(top, {old: 1.0, new: 2.0}, False)) == {new}


def test_the_text_leaves_an_agents_file_alone(g: G) -> None:
    working(g, 'E1')
    write(g, 'E1', 'docs/a.md')
    assert 'or take it back, but leave a file an agent is still working on' in stop(g, 'E1')


def test_the_roles_own_state_file_counts_as_open_work(g: G) -> None:
    working(g, 'E2')
    write(g, 'E2', 'board/state/tl.md')
    assert asked_for(stop(g, 'E2')) == 'board/state/tl.md'


def test_new_files_count_where_the_repository_hides_them_from_status(g: G) -> None:
    git(g.proj, 'config', 'status.showUntrackedFiles', 'no')
    working(g, 'E3')
    write(g, 'E3', 'docs/a.md')
    assert asked_for(stop(g, 'E3')) == 'docs/a.md'


def test_a_renamed_file_is_named_by_both_its_names(g: G) -> None:
    working(g, 'E4')
    w = worktree(g)
    write(g, 'E4', w / 'before.md')
    save(w)
    git(w, 'mv', 'before.md', 'after.md')
    assert sorted(asked_for(stop(g, 'E4')).split(', ')) == ['.worktrees/x/after.md', '.worktrees/x/before.md']


def test_a_worktree_is_asked_about_again_after_a_new_write_there(g: G) -> None:
    working(g, 'E5')
    w = worktree(g)
    write(g, 'E5', w / 'code.py')
    (w / 'by_shell.py').write_text('x', 'utf-8')
    save(w, 'code.py')
    assert asked_for(stop(g, 'E5')) == '.worktrees/x/by_shell.py' and stop(g, 'E5') == ''
    write(g, 'E5', w / 'code.py')
    save(w, 'code.py')
    assert asked_for(stop(g, 'E5')) == '.worktrees/x/by_shell.py' and stop(g, 'E5') == ''


# ---- the state file ----

@pytest.mark.parametrize(('used', 'asked'), [(199_999, False), (200_000, False), (200_001, True)])
def test_the_state_file_is_asked_for_only_above_the_line(g: G, used: int, asked: bool) -> None:
    working(g, 'C1')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    [h] = shell(g, 'C1', 'docs/a.md')
    g.said('post-tool', 'C1', used)
    why = stop(g, 'C1')
    assert (STATE in why) is asked and (h in why) is asked
    assert stop(g, 'C1') == '' == stop(g, 'C1'), 'said once'
    assert [m['blocked'] for m in misses(g, 'C1')] == ([True] if asked else [])


def test_with_no_reading_the_state_file_is_not_asked_for(g: G) -> None:
    working(g, 'C2')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    shell(g, 'C2', 'docs/a.md')
    g.said('post-tool', 'C2', 210_000)
    st = g.state('C2')
    del st['reading']['used']  # as a compaction leaves it
    g.put('C2', st)
    assert stop(g, 'C2') == ''


def test_only_a_commit_newer_than_the_state_file_asks_and_a_message_does_not(g: G) -> None:
    working(g, 'C3')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    g.tool('C3', 'SendMessage', used=210_000, to='x', message='y')
    g.tool('C3', 'Agent', used=210_000, prompt='x')
    assert stop(g, 'C3') == '', 'no commit of its own'
    shell(g, 'C3', 'docs/a.md')
    new = time.time() + 100
    os.utime(g.sfile, (new, new))
    g.tool('C3', 'SendMessage', used=210_000, to='x', message='y')
    assert stop(g, 'C3') == '', 'the state file is newer than the commit'
    os.utime(g.sfile, (old, old))
    assert STATE in stop(g, 'C3'), 'a message after the commit does not hide it, nor does the end of its turn'


def test_an_older_commit_does_not_take_the_place_of_a_newer_one(g: G) -> None:
    working(g, 'C5')
    newer = {'at': time.time() + 100, 'what': 'a newer commit'}
    g.put('C5', {**g.state('C5'), 'own_commit': newer})
    shell(g, 'C5', 'docs/a.md')
    assert g.state('C5')['own_commit'] == newer


@pytest.mark.parametrize('at', [10 ** 400, 1e300, float('inf'), float('nan'), [1]])
def test_a_damaged_time_of_the_own_commit_counts_as_no_commit_and_the_next_one_replaces_it(g: G, at: Any) -> None:
    working(g, 'C6')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    g.said('post-tool', 'C6', 210_000)
    g.put('C6', {**g.state('C6'), 'own_commit': {'at': at, 'what': 'a commit'}})
    write(g, 'C6', 'docs/b.md', used=210_000)
    why = stop(g, 'C6')
    assert OPEN in why and STATE not in why, 'the rest of the check goes on'
    assert stop(g, 'C6') == '' and not g.named('C6', 'gate fault')
    [h] = shell(g, 'C6', 'docs/a.md')
    g.said('post-tool', 'C6', 210_000)
    why = stop(g, 'C6')
    assert STATE in why and h in why
    assert not g.named('C6', 'gate fault')


def test_both_reasons_come_in_one_refusal(g: G) -> None:
    working(g, 'C4')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    shell(g, 'C4', 'docs/a.md')
    write(g, 'C4', 'docs/b.md', used=210_000)
    why = stop(g, 'C4')
    assert OPEN in why and STATE in why


# ---- a fault, and the bound ----

def hang(*_: Any, **__: Any) -> Any:
    raise subprocess.TimeoutExpired('git', 3)


def gone(*_: Any, **__: Any) -> Any:
    raise FileNotFoundError('git')


@pytest.mark.parametrize('fault', [hang, gone])
def test_git_that_hangs_or_is_missing_lets_the_turn_end_and_is_said_once(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], fault: Any) -> None:
    g = gated(tmp_path)
    g.boot('D1')  # the boot is open too: the fault must not hide it
    write(g, 'D1', 'docs/a.md')
    mod = load(monkeypatch, g)
    real, limits = mod.run_git, []

    def broken(*a: Any, **k: Any) -> Any:
        limits.append(k['timeout'])
        return fault()
    monkeypatch.setattr(mod, 'run_git', broken)
    hook = {'session_id': 'D1', 'cwd': str(g.proj), 'transcript_path': str(g.transcript)}
    first = main_in(mod, monkeypatch, capsys, 'stop', hook)[1]
    assert 'the boot is not done' in first and OPEN not in first, 'the rest of the check goes on'
    assert main_in(mod, monkeypatch, capsys, 'stop', hook)[:2] == (0, '')
    assert limits == [mod.SHELL_GIT_TIMEOUT_S] * 2
    assert len(g.named('D1', 'gate fault')) == 2 and len(g.named('D1', 'refused')) == 1
    said = [g.said('prompt', 'D1', 90_000, prompt='go on') for _ in range(2)]
    assert said[0].count('gate 1 failed') == 1 and 'gate 1 failed' not in said[1]
    monkeypatch.setattr(mod, 'run_git', real)
    assert OPEN in main_in(mod, monkeypatch, capsys, 'stop', hook)[1], 'what could not be read stays on the list'


def unreadable(w: Path) -> Path:
    """The worktree, as git cannot read it."""
    (w / '.git').unlink()  # hidden on Windows, where a hidden file cannot be opened to be written anew
    (w / '.git').write_text('gitdir: /nowhere/.git/worktrees/x\n', 'utf-8')
    return w


def test_a_checkout_git_cannot_read_lets_the_turn_end(g: G) -> None:
    working(g, 'D2')
    w = worktree(g)
    write(g, 'D2', w / 'a.md')
    unreadable(w)
    assert stop(g, 'D2') == '' and len(g.named('D2', 'gate fault')) == 1


def test_a_checkout_git_cannot_read_hides_neither_the_others_nor_the_state_file(g: G) -> None:
    working(g, 'D5')
    old = time.time() - 100
    os.utime(g.sfile, (old, old))
    shell(g, 'D5', 'docs/a.md')
    write(g, 'D5', unreadable(worktree(g)) / 'a.md')
    write(g, 'D5', 'docs/mine.md', used=210_000)
    why = stop(g, 'D5')
    assert asked_for(why) == 'docs/mine.md' and STATE in why
    said = [g.said('prompt', 'D5', 210_000, prompt='go on') for _ in range(2)]
    assert '.worktrees/x: ' in said[0] and 'took that checkout as having nothing open' in said[0]
    assert 'let the call through' not in said[0]
    assert stop(g, 'D5') == ''
    write(g, 'D5', 'docs/next.md', used=210_000)
    assert asked_for(stop(g, 'D5')) == 'docs/next.md, docs/mine.md'
    said.append(g.said('prompt', 'D5', 210_000, prompt='go on'))
    assert not any('gate 1 failed' in x for x in said[1:]), 'said once'


def test_a_checkout_whose_fault_changes_kind_is_said_once(
        g: G, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'D6')
    write(g, 'D6', 'docs/a.md')
    mod = load(monkeypatch, g)
    hook = {'session_id': 'D6', 'cwd': str(g.proj), 'transcript_path': str(g.transcript)}
    said = []
    for fault in (hang, gone, hang):
        monkeypatch.setattr(mod, 'run_git', fault)
        assert main_in(mod, monkeypatch, capsys, 'stop', hook)[:2] == (0, '')
        said.append(g.said('prompt', 'D6', 90_000, prompt='go on'))
    assert ['gate 1 failed' in x for x in said] == [True, False, False]


def test_each_checkout_git_cannot_read_is_named_the_folders_first(g: G) -> None:
    working(g, 'F1')
    first, second, third = (worktree(g, n) for n in ('one', 'two', 'three'))
    for w in (first, second):
        write(g, 'F1', w / 'a.md')
        unreadable(w)
    assert stop(g, 'F1') == ''
    said = [g.said('prompt', 'F1', 90_000, prompt='go on')]
    assert '(UnreadCheckout: .worktrees/two, .worktrees/one: OSError: git status exited' in said[0]
    assert 'took those checkouts as having nothing open' in said[0]
    assert stop(g, 'F1') == ''
    said.append(g.said('prompt', 'F1', 90_000, prompt='go on'))
    write(g, 'F1', third / 'a.md')
    unreadable(third)
    assert stop(g, 'F1') == '' == stop(g, 'F1')
    said += [g.said('prompt', 'F1', 90_000, prompt='go on') for _ in range(2)]
    assert ['gate 1 failed' in x for x in said] == [True, False, True, False], 'one that breaks later is said too'
    assert '(UnreadCheckout: .worktrees/three, ' in said[2]


def test_a_checkout_with_no_room_in_the_fault_line_is_said_at_the_next_stop(g: G) -> None:
    working(g, 'F2')
    trees = [worktree(g, c * 60) for c in 'abc']
    for w in trees:
        write(g, 'F2', w / 'a.md')
        unreadable(w)
    said = []
    for _ in range(4):
        assert stop(g, 'F2') == ''
        said.append(g.said('prompt', 'F2', 90_000, prompt='go on'))
    named = [x.split('(UnreadCheckout: .worktrees/')[1].split(' and 2 more: OSError')[0] for x in said[:3]]
    assert sorted(named) == [c * 60 for c in 'abc']
    assert 'gate 1 failed' not in said[3]


def test_a_damaged_memory_of_what_was_said_says_it_again_and_no_more(g: G) -> None:
    working(g, 'F3')
    w = worktree(g)
    write(g, 'F3', w / 'a.md')
    unreadable(w)
    g.put('F3', {**g.state('F3'), 'open_unread_said': [str(w), {}]})
    said = []
    for _ in range(2):
        assert stop(g, 'F3') == ''
        said.append(g.said('prompt', 'F3', 90_000, prompt='go on'))
    assert ['.worktrees/x: ' in x for x in said] == [True, False]


def test_checkouts_git_cannot_read_do_not_take_every_look(g: G) -> None:
    working(g, 'D7')
    write(g, 'D7', 'docs/mine.md')
    trees = [worktree(g, f'w{i}') for i in range(4)]
    for w in trees:
        write(g, 'D7', w / 'a.md')
    link = (trees[0] / '.git').read_text('utf-8')
    for w in trees:
        unreadable(w)
    assert stop(g, 'D7') == '', 'three that cannot be read, newer than the rest'
    assert asked_for(stop(g, 'D7')) == 'docs/mine.md'
    (trees[0] / '.git').write_text(link, 'utf-8')
    assert asked_for(stop(g, 'D7') or stop(g, 'D7')) == '.worktrees/w0/a.md', 'readable again: its turn comes'


def test_an_unusable_entry_on_the_list_is_dropped(g: G) -> None:
    working(g, 'D8')
    write(g, 'D8', 'docs/a.md')
    st = g.state('D8')
    top = os.path.realpath(g.proj)
    st['wrote'].update({'': 1.0, os.path.join(top, 'a\0b'): 1.0, os.path.join(top, 'huge.md'): 10 ** 400,
                        os.path.join(top, 'endless.md'): float('inf'), os.path.join(top, 'none.md'): float('nan')})
    g.put('D8', st)
    assert asked_for(stop(g, 'D8')) == 'docs/a.md'
    assert list(g.state('D8')['wrote']) == [os.path.join(top, 'docs', 'a.md')] and not g.named('D8', 'gate fault')


def test_three_checkouts_at_most_the_newest_first_and_a_line_when_there_were_more(g: G) -> None:
    working(g, 'D3')
    for name in ('w1', 'w2', 'w3', 'w4'):
        write(g, 'D3', worktree(g, name) / 'a.md')
    assert asked_for(stop(g, 'D3')) == ', '.join(f'.worktrees/{n}/a.md' for n in ('w4', 'w3', 'w2'))
    assert [e['detail']['left'] for e in g.named('D3', 'checkouts left')] == [1]
    assert asked_for(stop(g, 'D3')) == '.worktrees/w1/a.md', 'three that stay open do not hide the fourth'
    assert stop(g, 'D3') == ''
    write(g, 'D3', '.worktrees/w2/b.md')
    assert asked_for(stop(g, 'D3')) == '.worktrees/w2/b.md, .worktrees/w2/a.md'


def test_no_git_runs_when_the_role_wrote_nothing(g: G, monkeypatch: pytest.MonkeyPatch,
                                                 capsys: pytest.CaptureFixture[str]) -> None:
    working(g, 'D4')
    mod = load(monkeypatch, g)
    monkeypatch.setattr(mod, 'run_git', gone)
    hook = {'session_id': 'D4', 'cwd': str(g.proj), 'transcript_path': str(g.transcript)}
    assert main_in(mod, monkeypatch, capsys, 'stop', hook)[:2] == (0, '')
    assert not g.named('D4', 'gate fault')
