"""Gate 1 and a commit made in a shell (brief atrio-20261216-2, Lane Gate1Bash; consult atrio-20261218-1, its forward
line of 2026-12-19; ruling 83). The shell call's pre-tool hook keeps HEAD, its post-tool hook reads HEAD again, and a
new commit in between is a record when it is this seat's. The command and the call's response are never read: the
tests below pass commands that say nothing about what the shell did.

    <full-path python> -m pytest test_roleopt_gate1_shell.py -q
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any

import pytest

from test_roleopt_gates import IDENT, G, _gauge, fresh, git, g  # noqa: F401
from test_roleopt_gates_phase2 import call, load, stop, working

GUARD = {'write_allowlist': {'demo-tl': ['board/state/tl.md', 'board/tl/**'],
                             'demo-cto': ['board/cto/**', 'board/state/cto.md']}}


def guarded(g: G) -> None:
    (g.proj / '.claude' / 'atrio.json').write_text(json.dumps(GUARD), 'utf-8')


def commit_file(g: G, rel: str, when: int | None = None, text: str = 'x') -> str:
    p = g.proj / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'{text} {time.time()}\n', 'utf-8')
    git(g.proj, 'add', '--', rel)
    env = {} if when is None else {'GIT_COMMITTER_DATE': f'{when} +0000', 'GIT_AUTHOR_DATE': f'{when} +0000'}
    r = _gauge().run_git(['commit', '-q', '-m', rel], cwd=str(g.proj), env={**os.environ, **IDENT, **env},
                         capture_output=True, text=True, check=False)
    assert r.returncode == 0, r.stderr
    return git(g.proj, 'rev-parse', '--short', 'HEAD').strip()


def shell(g: G, sid: str, *rels: str, tid: str = 'tu1', when: int | None = None, tool: str = 'Bash') -> list[str]:
    """One shell call: its pre-tool hook, the commits it makes (by the test, not by the command), its post-tool hook."""
    r = call(g, 'pre-tool', sid, tool_name=tool, tool_input={'command': 'true'}, tool_use_id=tid)
    assert r.returncode == 0 and r.stdout == '', 'a shell call is never refused'
    hashes = [commit_file(g, rel, when) for rel in rels]
    r = call(g, 'post-tool', sid, used=90_000, tool_name=tool, tool_input={'command': 'true'}, tool_use_id=tid,
             tool_response={'stdout': 'ignored'})
    assert r.returncode == 0, r.stderr
    return hashes


def rec(g: G, sid: str) -> Any:
    return g.state(sid).get('record')


# ---- the attribution, before..after ----

def test_a_commit_on_this_seats_path_counts_with_its_hash(g: G) -> None:
    guarded(g)
    working(g, 'A1')
    [h] = shell(g, 'A1', 'board/tl/decisions.md')
    assert rec(g, 'A1')['what'] == f'a commit in a shell ({h})'
    assert 'shell_heads' not in g.state('A1'), 'the snapshot is used once'


def test_powershell_counts_as_a_shell(g: G) -> None:
    working(g, 'A2')
    [h] = shell(g, 'A2', 'docs/x.md', tool='PowerShell')
    assert rec(g, 'A2')['what'] == f'a commit in a shell ({h})'


def test_a_commit_only_on_another_seats_path_does_not_count(g: G) -> None:
    guarded(g)
    working(g, 'A3')
    shell(g, 'A3', 'board/cto/note.md')
    assert rec(g, 'A3') is None


def test_a_merge_does_not_count(g: G) -> None:
    guarded(g)
    working(g, 'A4')
    main = git(g.proj, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
    git(g.proj, 'checkout', '-q', '-b', 'side')
    commit_file(g, 'board/cto/side.md')
    git(g.proj, 'checkout', '-q', main)
    commit_file(g, 'board/cto/main.md')
    r = call(g, 'pre-tool', 'A4', tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='m')
    assert r.returncode == 0
    git(g.proj, 'merge', '-q', '--no-ff', '--no-edit', 'side')
    assert len(git(g.proj, 'rev-parse', 'HEAD^@').split()) == 2, 'a merge commit was made'
    call(g, 'post-tool', 'A4', used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='m')
    assert rec(g, 'A4') is None


def test_a_merge_does_not_count_even_on_this_seats_path(g: G) -> None:
    """The merge commit itself touches a path of this seat; the commit it brings in is older than the call."""
    guarded(g)
    working(g, 'A4b')
    main = git(g.proj, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
    git(g.proj, 'checkout', '-q', '-b', 'side')
    commit_file(g, 'board/tl/side.md', when=int(time.time()) - 3600)
    git(g.proj, 'checkout', '-q', main)
    commit_file(g, 'board/cto/main.md', when=int(time.time()) - 3600)
    call(g, 'pre-tool', 'A4b', tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='m')
    git(g.proj, 'merge', '-q', '--no-ff', '--no-edit', 'side')
    call(g, 'post-tool', 'A4b', used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='m')
    assert rec(g, 'A4b') is None


def test_a_commit_outside_the_calls_window_does_not_count(g: G) -> None:
    guarded(g)
    working(g, 'A5')
    shell(g, 'A5', 'board/tl/old.md', when=int(time.time()) - 3600)
    assert rec(g, 'A5') is None


def test_without_a_guard_config_every_commit_counts(g: G) -> None:
    working(g, 'A6')
    [h] = shell(g, 'A6', 'board/cto/note.md')
    assert rec(g, 'A6')['what'] == f'a commit in a shell ({h})'


def test_a_commit_of_only_the_state_file_does_not_count(g: G) -> None:
    for name, guard in (('A7', True), ('A8', False)):
        if guard:
            guarded(g)
        else:
            (g.proj / '.claude' / 'atrio.json').unlink(missing_ok=True)
        working(g, name)
        shell(g, name, 'board/state/tl.md', tid=name)
        assert rec(g, name) is None, name


def test_no_commit_and_no_snapshot_are_no_record(g: G) -> None:
    working(g, 'A9')
    shell(g, 'A9')
    assert rec(g, 'A9') is None
    commit_file(g, 'docs/y.md')  # a post-tool hook whose pre-tool hook never ran (no entry, another id)
    call(g, 'post-tool', 'A9', used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='other')
    assert rec(g, 'A9') is None


def test_the_seats_name_fills_the_pattern(tmp_path: Path) -> None:
    mod = _gauge()
    root = tmp_path
    (root / '.claude').mkdir()
    (root / '.claude' / 'atrio.json').write_text(json.dumps({'write_allowlist': {
        'demo-tl': ['board/state/{seat}.md', 'board/{seat}/**']}}), 'utf-8')
    assert mod.seat_write_list(str(root), 'demo-tl', 'tl-backend') == ['board/state/tl-backend.md',
                                                                         'board/tl-backend/**']
    assert mod.seat_write_list(str(root), 'other-tl', None) == ['board/state/tl.md', 'board/tl/**'], \
        'the one key of the seat kind'
    assert mod.seat_write_list(str(tmp_path / 'none'), 'demo-tl', None) is None
    assert mod.path_matches('board/tl/a/b.md', 'board/tl/**') and mod.path_matches('docs/x.md', 'docs/*.md')
    assert not mod.path_matches('Docs/x.md', 'docs/**') and not mod.path_matches('docs/a/x.md', 'docs/*.md')


@pytest.mark.parametrize('fault', ['no git', 'git fails', 'timeout', 'not a repository', 'detached'])
def test_git_missing_or_failing_is_no_record_and_no_raise(g: G, monkeypatch: pytest.MonkeyPatch, fault: str) -> None:
    import subprocess
    working(g, 'F1')
    mod = load(monkeypatch, g)
    st: dict[str, Any] = {'role': 'demo-tl', 'shell_heads': {'t': {'head': 'a' * 40, 'at': time.time() - 1}}}
    hook = {'tool_name': 'Bash', 'tool_use_id': 't'}
    root = str(g.proj)
    if fault == 'no git':
        def gone(*_: Any, **__: Any) -> Any:
            raise FileNotFoundError('git')
        monkeypatch.setattr(mod, 'run_git', gone)
    elif fault == 'git fails':
        monkeypatch.setattr(mod, 'run_git', lambda *a, **k: subprocess.CompletedProcess(a, 128, b'', b'fatal'))
    elif fault == 'timeout':
        def slow(*_: Any, **__: Any) -> Any:
            raise subprocess.TimeoutExpired('git', 3)
        monkeypatch.setattr(mod, 'run_git', slow)
    elif fault == 'not a repository':
        root = str(g.tmp)
    else:
        git(g.proj, 'checkout', '-q', '--detach')
    mod.note_record(st, hook, root, str(g.sfile))
    assert 'record' not in st and 'shell_heads' not in st
    st2: dict[str, Any] = {}
    mod.shell_start(st2, hook, root)
    assert 'shell_heads' not in st2, 'no snapshot when HEAD cannot be read'


def test_a_role_without_a_state_file_is_not_touched_by_a_shell_call(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {'hand_off_at': 60}, 'demo-cto': {'hand_off_at': 60}})
    g.boot('P1')
    g.said('post-tool', 'P1', 90_000)
    before = g.state('P1')
    call(g, 'pre-tool', 'P1', tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='x')
    assert g.state('P1') == before


# ---- the gate ----

def test_a_shell_commit_after_the_state_write_blocks_once_and_a_state_write_clears_it(g: G) -> None:
    guarded(g)
    working(g, 'G1')
    assert stop(g, 'G1') == ''
    [h] = shell(g, 'G1', 'board/tl/decisions.md')
    why = stop(g, 'G1')
    assert 'the turn does not end yet (gate 1' in why and f'a commit in a shell ({h})' in why
    assert stop(g, 'G1') == '', 'one block per record'
    # the next turn: a commit again, then the state file brought up to date: the turn ends with no block
    shell(g, 'G1', 'board/tl/more.md', tid='tu2')
    fresh(g)
    assert stop(g, 'G1') == ''
    assert len(g.named('G1', 'refused')) == 1


def test_a_decision_committed_with_the_state_file_lets_the_turn_end(g: G) -> None:
    """The gate's own advice: write the decision, then the state file, then commit both in one shell call. The state
    file in that commit covers the decision: no record, no block (review M1)."""
    guarded(g)
    working(g, 'M1')
    assert stop(g, 'M1') == ''
    call(g, 'pre-tool', 'M1', tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='j')
    (g.proj / 'board' / 'tl').mkdir(parents=True, exist_ok=True)
    (g.proj / 'board' / 'tl' / 'decisions.md').write_text('a decision\n', 'utf-8')
    g.sfile.write_text(g.sfile.read_text('utf-8') + 'state\n', 'utf-8')
    git(g.proj, 'add', '--', 'board/tl/decisions.md', 'board/state/tl.md')
    when = f'{int(time.time()) + 1} +0000'  # a commit time past the state file's write
    r = _gauge().run_git(['commit', '-q', '-m', 'both'], cwd=str(g.proj), check=False, capture_output=True, text=True,
                         env={**os.environ, **IDENT, 'GIT_COMMITTER_DATE': when, 'GIT_AUTHOR_DATE': when})
    assert r.returncode == 0, r.stderr
    call(g, 'post-tool', 'M1', used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='j')
    assert rec(g, 'M1') is None
    assert stop(g, 'M1') == ''
    assert g.named('M1', 'refused') == []


def early_in_a_second() -> None:
    """Wait until the clock is early in a second, so the next few steps share one committer second."""
    while time.time() % 1 > 0.3:
        time.sleep(0.05)


def two_commits(g: G, sid: str, first: str, second: str, tid: str, delay: float = 0.0) -> str:
    """One shell call that commits `first` and then `second`, with real commit times; `delay` seconds pass inside the
    call before the first write (a slow runner). Returns the second commit's short hash."""
    call(g, 'pre-tool', sid, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id=tid)
    time.sleep(delay)
    commit_file(g, first)
    h = commit_file(g, second)
    call(g, 'post-tool', sid, used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id=tid)
    return h


def test_a_decision_committed_after_a_state_only_commit_still_counts(g: G) -> None:
    """The walk is newest first: a decision committed after the state file, in the same call, is a record, and gate 1
    blocks, though the state file was written in the decision's own committer second (a commit time is cut to the
    second). Real commit times, no file time set by hand."""
    guarded(g)
    working(g, 'M2')
    early_in_a_second()
    h = two_commits(g, 'M2', 'board/state/tl.md', 'board/tl/decisions.md', 'tu2')
    assert rec(g, 'M2')['what'] == f'a commit in a shell ({h})'
    assert os.path.getmtime(g.sfile) < rec(g, 'M2')['at'], "the record is after the state file's write"
    assert f'a commit in a shell ({h})' in stop(g, 'M2')


def test_a_decision_after_a_state_only_commit_on_a_slow_runner_still_blocks(g: G) -> None:
    """The same with time passing in the call before the state write: the state file is then written well after the
    call began, and its write may share the decision's committer second or not; the gate blocks either way."""
    guarded(g)
    working(g, 'M4')
    h = two_commits(g, 'M4', 'board/state/tl.md', 'board/tl/decisions.md', 'tu4', delay=1.2)
    assert rec(g, 'M4')['what'] == f'a commit in a shell ({h})'
    assert f'a commit in a shell ({h})' in stop(g, 'M4')


def test_a_decision_then_the_state_file_is_no_record(g: G) -> None:
    """The same two commits the other way round: the state file's commit covers the decision before it."""
    guarded(g)
    working(g, 'M3')
    early_in_a_second()
    two_commits(g, 'M3', 'board/tl/decisions2.md', 'board/state/tl.md', 'tu3')
    assert rec(g, 'M3') is None
    assert stop(g, 'M3') == ''


def test_a_state_write_after_the_decision_commit_in_the_same_call_covers_it(g: G) -> None:
    """A decision committed, then the state file written (not committed) in the same call: the state file differs
    from its committed copy, the record keeps the commit's time, and the write after it lets the turn end."""
    guarded(g)
    working(g, 'M5')
    early_in_a_second()
    call(g, 'pre-tool', 'M5', tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='tu5')
    h = commit_file(g, 'board/tl/decisions3.md')
    g.sfile.write_text(g.sfile.read_text('utf-8') + 'the decision\n', 'utf-8')
    call(g, 'post-tool', 'M5', used=90_000, tool_name='Bash', tool_input={'command': 'true'}, tool_use_id='tu5')
    assert rec(g, 'M5')['what'] == f'a commit in a shell ({h})'
    assert stop(g, 'M5') == ''


def test_the_snapshot_store_keeps_the_newest_by_count(g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    """Snapshots whose post-tool hook never came are bounded by count as well as by age (review S1)."""
    working(g, 'S1')
    mod = load(monkeypatch, g)
    now = time.time()
    n = mod.SHELL_KEEP_N
    st: dict[str, Any] = {'shell_heads': {f'old{i}': {'head': 'a' * 40, 'at': now - 100 + i} for i in range(n + 10)}}
    mod.shell_start(st, {'tool_name': 'Bash', 'tool_use_id': 'new'}, str(g.proj))
    kept = st['shell_heads']
    assert len(kept) == n and 'new' in kept
    assert set(kept) == {'new'} | {f'old{i}' for i in range(11, n + 10)}, 'the oldest go first'


def test_outside_a_git_repository_no_git_runs(g: G, monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A cheap `.git` check upward from the root comes before any git call (review N2); a worktree's `.git` file
    counts as a repository."""
    working(g, 'N2')
    mod = load(monkeypatch, g)
    calls: list[Any] = []
    monkeypatch.setattr(mod, 'run_git', lambda *a, **k: calls.append(a))
    bare = tmp_path / 'nogit' / 'sub'
    bare.mkdir(parents=True)
    st: dict[str, Any] = {}
    mod.shell_start(st, {'tool_name': 'Bash', 'tool_use_id': 't'}, str(bare))
    assert calls == [] and 'shell_heads' not in st
    assert not mod.in_git_repo(str(bare))
    (tmp_path / 'nogit' / '.git').write_text('gitdir: elsewhere\n', 'utf-8')
    assert mod.in_git_repo(str(bare)) and mod.in_git_repo(str(g.proj))
