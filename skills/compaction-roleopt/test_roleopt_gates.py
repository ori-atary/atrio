"""Gate 3 (the hand-over), gate 6 (the boot) and the session-start text (brief atrio-20261216-2, Lane Gates; consult
atrio-20261218-1, part 1 and its forward lines).

Each hook run is a subprocess fed the hook's JSON, as Claude Code runs it; the commands run as the role's shell does.

    <full-path python> -m pytest test_roleopt_gates.py -q
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import pytest

SCRIPT = str(Path(__file__).resolve().parent / 'roleopt_gauge.py')
USABLE = 967_000
WARN, HAND = 508_550, 558_550  # the short-step and hand-over lines down from the old keys' setting, 628,550
TEMPLATE = Path(__file__).resolve().parents[1] / 'atrio' / 'templates' / 'state.md'
HEADINGS = ['Decisions and where each is recorded', 'Work in flight (agent task ids, brief ids)',
            'Messages received, not yet handled', 'Messages sent, not yet acknowledged',
            'Message ids handled since the last hand-over', 'Messages drafted, not sent', 'Files outside the repo',
            'Honest misses', 'Lessons', 'Local procedures', 'Checklist']
GIT_VARS = ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_COMMON_DIR', 'GIT_PREFIX', 'GIT_OBJECT_DIRECTORY',
            'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_NAMESPACE')
IDENT = {'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@example.invalid', 'GIT_COMMITTER_NAME': 't',
         'GIT_COMMITTER_EMAIL': 't@example.invalid', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1'}
PERCENT = re.compile(r'\d+ ?%')


def asst(used: int) -> str:
    return json.dumps({'type': 'assistant', 'message': {'usage': {'input_tokens': 3,
                                                                  'cache_read_input_tokens': used - 3}}})


def state_text(lines: int = 40, width: int = 60, headings: list[str] | None = None) -> str:
    """A state file of `lines` lines: the headings first, then numbered filler lines of `width` characters."""
    out = ['# TL state'] + [f'## {h}' for h in (HEADINGS if headings is None else headings)]
    while len(out) < lines:
        out.append(f'line {len(out) + 1} '.ljust(width, 'x'))
    return '\n'.join(out[:lines]) + '\n'


_GAUGE: list[Any] = []


def _gauge() -> Any:
    """The gauge loaded once, for its run_git."""
    if not _GAUGE:
        _GAUGE.append(load())
    return _GAUGE[0]


def git(cwd: Path, *args: str) -> str:
    """Git in the fixture's folder, through the gauge's own run_git (its copy of tools/atrio_paths.py's)."""
    r = _gauge().run_git(list(args), cwd=str(cwd), env={**os.environ, **IDENT}, capture_output=True, text=True,
                       encoding='utf-8', check=False)
    assert r.returncode == 0, r.stderr
    return r.stdout


class G:
    def __init__(self, tmp: Path, **spec: Any) -> None:
        self.tmp, self.proj = tmp, tmp / 'proj'
        (self.proj / '.claude').mkdir(parents=True)
        tl = {'hand_off_at': 60, 'oldtonew': 'demo-tl-oldtonew', 'state_file': 'board/state/tl.md', **spec}
        self.config({'demo-tl': tl, 'demo-cto': {'hand_off_at': 60}, 'demo-architect': {'hand_off_at': 60}})
        self.transcript, self.states = tmp / 't.jsonl', tmp / 'state'
        self.profile = tmp / 'cfg' / 'atrio' / 'LOCAL.md'
        self.env = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.proj), ROLEOPT_STATE_DIR=str(self.states),
                        PYTHONIOENCODING='utf-8', CLAUDE_CONFIG_DIR=str(tmp / 'cfg'))
        for k in ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_AUTO_COMPACT_WINDOW', *GIT_VARS):
            self.env.pop(k, None)
        git(self.proj, 'init', '-q')
        self.write_state(state_text())
        self.commit()

    def config(self, roles: dict[str, Any]) -> None:
        (self.proj / '.claude' / 'roleopt.json').write_text(json.dumps({'usable_tokens': USABLE, 'roles': roles}),
                                                            'utf-8')

    @property
    def sfile(self) -> Path:
        return self.proj / 'board' / 'state' / 'tl.md'

    def write_state(self, text: str) -> None:
        self.sfile.parent.mkdir(parents=True, exist_ok=True)
        self.sfile.write_bytes(text.encode('utf-8'))

    def commit(self) -> None:
        git(self.proj, 'add', '--', 'board/state/tl.md')
        git(self.proj, 'commit', '-q', '-m', 'state')

    def said(self, mode: str, sid: str, used: int | None = None, **more: Any) -> str:
        if used is not None:
            self.transcript.write_text(asst(used) + '\n', 'utf-8')
        hook = {'session_id': sid, 'transcript_path': str(self.transcript), **more}
        r = subprocess.run([sys.executable, SCRIPT, mode], input=json.dumps(hook).encode(), capture_output=True,
                           env=self.env, timeout=60, check=False)
        assert r.returncode == 0, r.stderr
        out = r.stdout.decode('utf-8')
        return json.loads(out)['hookSpecificOutput']['additionalContext'] if out.startswith('{') else out

    def cli(self, *args: str, sid: str = '', env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
        e = dict(env or self.env, CLAUDE_CODE_SESSION_ID=sid) if sid else (env or self.env)
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, encoding='utf-8',
                              env=e, timeout=60, check=False)

    def boot(self, sid: str, role: str = 'demo-tl') -> None:
        self.transcript.unlink(missing_ok=True)
        self.said('prompt', sid, prompt=f'/{role}')

    def tool(self, sid: str, name: str, used: int = 90_000, **tool_input: Any) -> str:
        return self.said('post-tool', sid, used, tool_name=name, tool_input=tool_input)

    def state(self, sid: str) -> dict[str, Any]:
        return json.loads((self.states / f'{sid}.json').read_text('utf-8'))

    def put(self, sid: str, st: dict[str, Any]) -> None:
        (self.states / f'{sid}.json').write_text(json.dumps(st), 'utf-8')

    def events(self, sid: str) -> list[dict[str, Any]]:
        p = self.states / f'{sid}.events.jsonl'
        return [json.loads(x) for x in p.read_text('utf-8').splitlines() if x] if p.exists() else []

    def named(self, sid: str, event: str) -> list[dict[str, Any]]:
        return [e for e in self.events(sid) if e['event'] == event]


@pytest.fixture
def g(tmp_path: Path) -> G:
    return G(tmp_path)


def at_the_line(g: G, sid: str) -> None:
    g.boot(sid)
    g.cli('booted', sid, sid=sid)
    g.said('post-tool', sid, HAND)
    assert g.state(sid)['cycle'] == 'at the line'


def handed(g: G, sid: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    return g.cli('handed-off', sid, sid=sid, env=env)


def fresh(g: G, text: str | None = None, commit: bool = True) -> None:
    """The state file brought up to date after the warning (its write time now), and committed."""
    g.write_state(text or state_text(41))
    t = time.time() + 2
    os.utime(g.sfile, (t, t))
    if commit:
        g.commit()


# ---- gate 3: the hand-over ----

def test_without_the_state_file_key_handed_off_is_todays(tmp_path: Path) -> None:
    g = G(tmp_path)
    g.config({'demo-tl': {'hand_off_at': 60}})
    g.sfile.unlink()  # no key: the gate says nothing about a missing file
    at_the_line(g, 'H0')
    r = handed(g, 'H0')
    assert r.returncode == 0 and r.stderr == '' and 'marked handed off' in r.stdout
    assert g.state('H0')['cycle'] == 'handed off' and not g.named('H0', 'refused')


def test_a_missing_state_file_is_refused_and_logged_and_nothing_is_marked(g: G) -> None:
    at_the_line(g, 'H1')
    g.sfile.unlink()
    r = handed(g, 'H1')
    assert r.returncode == 1 and 'handed-off refused (gate 3)' in r.stderr
    assert 'The state file board/state/tl.md: it is missing: write it in place from the template' in r.stderr
    assert 'run handed-off again' in r.stderr and not PERCENT.search(r.stderr)
    st = g.state('H1')
    assert st['cycle'] == 'at the line' and not st.get('handed_off')
    ref = g.named('H1', 'refused')[-1]
    assert ref['from'] == ref['to'] == 'at the line'
    assert ref['detail'] == {'gate': 3, 'call': 'handed-off', 'why': ['it is missing: write it in place from the '
                                                                      'template']}


def test_a_state_file_older_than_the_warning_is_refused_until_it_is_written_again(g: G) -> None:
    at_the_line(g, 'H2')  # the state file was written and committed before the warning
    r = handed(g, 'H2')
    assert r.returncode == 1 and 'it was last written before the short-step line: bring it up to date in place' in r.stderr
    fresh(g)
    r = handed(g, 'H2')
    assert r.returncode == 0, r.stderr
    assert g.state('H2')['cycle'] == 'handed off' and len(g.named('H2', 'refused')) == 1


def test_a_state_file_without_the_templates_headings_is_refused(g: G) -> None:
    at_the_line(g, 'H3')
    fresh(g, state_text(30, headings=HEADINGS[:5]))
    r = handed(g, 'H3')
    assert r.returncode == 1
    assert ("it lacks the template's headings \"Messages drafted\", \"Files outside the repo\", \"Honest misses\", "
            '"Lessons" and 2 more: add them') in r.stderr


def test_the_default_headings_match_the_templates() -> None:
    g = load()
    heads = [g.heading_key(x) for x in TEMPLATE.read_text('utf-8').splitlines() if x.startswith('## ')]
    assert len(heads) == len(g.STATE_HEADINGS)
    assert all(h.startswith(g.heading_key(w)) for h, w in zip(heads, g.STATE_HEADINGS, strict=True))


def test_a_role_may_name_its_own_headings(tmp_path: Path) -> None:
    g = G(tmp_path, state_headings=['Decisions', 'Ledger'])
    at_the_line(g, 'H4')
    fresh(g, state_text(20))
    r = handed(g, 'H4')
    assert r.returncode == 1 and 'headings "Ledger": add them' in r.stderr


@pytest.mark.parametrize(('lines', 'ok'), [(225, True), (226, False)])
def test_a_state_file_far_over_its_cap_is_refused(g: G, lines: int, ok: bool) -> None:
    at_the_line(g, 'H5')
    fresh(g, state_text(lines))
    r = handed(g, 'H5')
    assert (r.returncode == 0) is ok, r.stderr
    if not ok:
        assert 'it has 226 lines, far over its cap of about 150: cut it in place, since history goes to git' in r.stderr


def test_a_role_may_set_its_cap(tmp_path: Path) -> None:
    g = G(tmp_path, state_cap_lines=20)
    at_the_line(g, 'H6')
    fresh(g, state_text(31))
    assert 'far over its cap of about 20' in handed(g, 'H6').stderr


@pytest.mark.parametrize('how', ['modified', 'staged', 'untracked'])
def test_a_state_file_not_committed_is_refused(g: G, how: str) -> None:
    at_the_line(g, 'H7')
    if how == 'untracked':
        g.config({'demo-tl': {'hand_off_at': 60, 'state_file': 'board/state/new.md'}})
        (g.proj / 'board' / 'state' / 'new.md').write_text(state_text(), 'utf-8')
    else:
        fresh(g, commit=False)
        if how == 'staged':
            git(g.proj, 'add', '--', 'board/state/tl.md')
    r = handed(g, 'H7')
    assert r.returncode == 1 and 'it is not committed: commit it' in r.stderr


def test_every_reason_is_said_in_one_refusal_with_no_percent(g: G) -> None:
    at_the_line(g, 'H8')
    g.write_state(state_text(300, headings=HEADINGS[1:]))
    t = time.time() - 3600
    os.utime(g.sfile, (t, t))
    r = handed(g, 'H8')
    assert r.returncode == 1 and not PERCENT.search(r.stderr)
    why = g.named('H8', 'refused')[-1]['detail']['why']
    assert [w.split(':')[0] for w in why] == ['it was last written before the short-step line',
                                              "it lacks the template's headings \"Decisions\"",
                                              'it has 300 lines, far over its cap of about 150',
                                              'it is not committed']


def test_the_gates_git_call_drops_inherited_git_variables(g: G) -> None:
    decoy = g.tmp / 'decoy'  # a repository in which the file would read as committed
    (decoy / 'board' / 'state').mkdir(parents=True)
    git(decoy, 'init', '-q')
    (decoy / 'board' / 'state' / 'tl.md').write_text(state_text(41), 'utf-8')
    git(decoy, 'add', '--', 'board/state/tl.md')
    git(decoy, 'commit', '-q', '-m', 'decoy')
    at_the_line(g, 'H9')
    fresh(g, commit=False)
    env = dict(g.env, GIT_DIR=str(decoy / '.git'), GIT_WORK_TREE=str(decoy))  # only in this subprocess
    r = handed(g, 'H9', env=env)
    assert r.returncode == 1 and 'it is not committed' in r.stderr


def test_a_fault_in_gate_3_is_logged_said_once_and_lets_the_hand_over_through(g: G) -> None:
    at_the_line(g, 'HA')
    fresh(g)
    nogit = dict(g.env, PATH=str(g.tmp / 'empty'))  # git cannot be found: the gate cannot check
    r = handed(g, 'HA', env=nogit)
    assert r.returncode == 0 and 'marked handed off' in r.stdout
    assert 'context monitoring failed: gate 3 failed (FileNotFoundError' in r.stderr
    assert 'Gate 3 let the call through' in r.stderr
    assert g.state('HA')['cycle'] == 'handed off'
    assert g.named('HA', 'gate fault')[-1]['detail']['gate'] == 3
    r = handed(g, 'HA', env=nogit)  # said once per session
    assert r.returncode == 0 and 'context monitoring failed' not in r.stderr
    assert len(g.named('HA', 'gate fault')) == 2


def test_the_warning_time_survives_a_resume_and_a_compaction_clears_it(g: G) -> None:
    at_the_line(g, 'HB')
    assert isinstance(g.state('HB')['warned_at'], float)
    g.said('session-start', 'HB', source='resume')
    assert 'warned_at' in g.state('HB')
    fresh(g)
    assert handed(g, 'HB').returncode == 0
    g.said('pre-compact', 'HB', trigger='auto')
    g.said('session-start', 'HB', source='compact')
    assert 'warned_at' not in g.state('HB')


def test_each_log_line_carries_the_state_files_write_time(g: G) -> None:
    g.boot('HC')
    t = os.path.getmtime(g.sfile)
    want = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t))
    assert g.events('HC')[0]['state_file_written'] == want
    assert g.state('HC')['state_file'] == str(g.sfile)


# ---- gate 6: the boot ----

def gated(tmp: Path, profile: bool = True) -> G:
    """A project whose TL has the boot gate on; the installation profile exists unless `profile` is false."""
    g = G(tmp, boot_gate=True)
    if profile:
        g.profile.parent.mkdir(parents=True, exist_ok=True)
        g.profile.write_text('# the installation profile\n', 'utf-8')
    return g


def boot_steps(g: G, sid: str, offset: int | None = None) -> None:
    """The boot's steps a tool call shows: the state file read (from `offset`), the profile read, two check-ins."""
    g.tool(sid, 'Read', file_path=str(g.sfile), **({'offset': offset} if offset else {}))
    g.tool(sid, 'Read', file_path=str(g.profile))
    g.tool(sid, 'SendMessage', to='cto-window', message='check-in')
    g.tool(sid, 'SendMessage', to='architect-window', message='check-in')


def test_with_the_boot_gate_on_booted_is_refused_until_the_boot_is_in_the_log(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B1')
    assert g.events('B1')[0]['detail'] == {'by': 'the typed command', 'boot_gate': True, 'state_file': True}
    r = g.cli('booted', 'B1', sid='B1')
    assert r.returncode == 1 and 'booted refused (gate 6)' in r.stderr and not PERCENT.search(r.stderr)
    why = g.named('B1', 'refused')[-1]['detail']
    assert why['gate'] == 6 and why['call'] == 'booted' and [w.split(':')[0] for w in why['why']] == [
        'the state file board/state/tl.md has not been read to its end from line 1',
        'the installation profile has not been read', '0 of 2 check-in lines have been sent']
    assert g.state('B1')['cycle'] == 'booting'
    boot_steps(g, 'B1')
    assert [e['detail'] for e in g.named('B1', 'boot read')] == [{'file': 'state', 'from': 1, 'to': 2000},
                                                                  {'file': 'profile'}]
    r = g.cli('booted', 'B1', sid='B1')
    assert r.returncode == 0 and "the boot's checks passed" in r.stdout
    assert g.state('B1')['cycle'] == 'working'
    assert g.events('B1')[-1]['detail'] == {'checks': 'passed', 'sent': 2, 'others': 2}


def test_the_seat_file_must_name_this_session(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B2')
    boot_steps(g, 'B2')
    seat = g.proj / '.claude' / 'atrio' / 'seats' / 'tl.json'
    seat.write_text(json.dumps(dict(json.loads(seat.read_text('utf-8')), session_id='someone-else')), 'utf-8')
    r = g.cli('booted', 'B2', sid='B2')
    assert r.returncode == 1 and 'the tl seat file does not name this session: type /demo-tl again' in r.stderr


def test_one_recipient_twice_is_one_check_in_and_other_files_do_not_count(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B3')
    g.tool('B3', 'Read', file_path=str(g.proj / 'README.md'))
    g.tool('B3', 'Read', file_path=str(g.sfile))
    g.tool('B3', 'Read', file_path=str(g.profile))
    g.tool('B3', 'SendMessage', to='cto-window', message='one')
    g.tool('B3', 'SendMessage', to='cto-window', message='two')
    r = g.cli('booted', 'B3', sid='B3')
    assert r.returncode == 1 and '1 of 2 check-in lines have been sent' in r.stderr
    assert len(g.named('B3', 'boot read')) == 2


def test_reading_the_state_file_must_reach_its_end_from_the_line_the_hook_named(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.write_state(state_text(400))  # too long for the session-start text: a head, then read on
    g.commit()
    g.boot('B4')
    g.cli('handed-off', 'B4', sid='B4')
    g.said('pre-compact', 'B4', trigger='auto')
    g.said('session-start', 'B4', source='compact')
    start = g.events('B4')[-1]
    k = start['detail']['read_from']
    assert 1 < k <= 400
    g.tool('B4', 'Read', file_path=str(g.profile))
    g.tool('B4', 'SendMessage', to='a', message='x')
    g.tool('B4', 'SendMessage', to='b', message='x')
    g.tool('B4', 'Read', file_path=str(g.sfile), offset=k + 1, limit=500)  # a gap: line k is not read
    r = g.cli('booted', 'B4', sid='B4')
    assert r.returncode == 1 and f'has not been read to its end from line {k}' in r.stderr
    g.tool('B4', 'Read', file_path=str(g.sfile), offset=k, limit=1)
    assert g.cli('booted', 'B4', sid='B4').returncode == 0


def test_with_the_boot_gate_on_no_boot_is_implied_and_the_lines_wait_for_booted(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('B5')
    assert 'Start no long step' in g.said('post-tool', 'B5', WARN + 10)  # the window is told at once
    assert g.state('B5')['cycle'] == 'booting'
    assert not g.named('B5', 'boot implied') and not g.named('B5', 'warning')
    boot_steps(g, 'B5')
    assert g.cli('booted', 'B5', sid='B5').returncode == 0
    g.said('post-tool', 'B5', HAND)
    assert [(e['event'], e['from'], e['to']) for e in g.events('B5') if e['from'] != e['to']][-3:] == [
        ('booted', 'booting', 'working'), ('warning', 'working', 'warned'), ('hand-over line', 'warned', 'at the line')]
    assert not g.named('B5', 'unexpected')


def test_with_the_boot_gate_off_booted_and_the_boot_steps_are_todays(g: G) -> None:
    g.boot('B6')
    g.tool('B6', 'Read', file_path=str(g.sfile))
    assert not g.named('B6', 'boot read')
    r = g.cli('booted', 'B6', sid='B6')
    assert r.returncode == 0 and 'the boot gate is off for this role' in r.stdout
    assert g.events('B6')[-1]['detail'] == {'checks': 'off'}


def test_a_fault_in_gate_6s_checks_is_logged_said_once_and_ends_the_boot(tmp_path: Path,
                                                                          monkeypatch: pytest.MonkeyPatch,
                                                                          capsys: pytest.CaptureFixture[str]) -> None:
    g = gated(tmp_path)
    g.boot('B7')
    mod = load()
    for k, v in g.env.items():
        monkeypatch.setenv(k, v)
    monkeypatch.setattr(mod, 'boot_missing', lambda st, sid, role, counts=None: [][1])
    monkeypatch.setenv('CLAUDE_CODE_SESSION_ID', 'B7')
    assert mod.booted(['B7']) == 0
    out = capsys.readouterr()
    assert 'gate 6 failed (IndexError' in out.err and 'Gate 6 let the call through' in out.err
    assert 'failed open' in out.out
    assert g.state('B7')['cycle'] == 'working' and g.events('B7')[-1]['detail'] == {'checks': 'fault'}
    assert g.named('B7', 'gate fault')[-1]['detail']['gate'] == 6


def test_a_fault_in_recording_a_boot_step_is_said_once_and_the_hook_goes_on(tmp_path: Path,
                                                                               monkeypatch: pytest.MonkeyPatch) -> None:
    g = gated(tmp_path)
    g.boot('B8')
    mod = load()
    monkeypatch.setenv('ROLEOPT_STATE_DIR', str(g.states))
    monkeypatch.setattr(mod, 'same_file', lambda a, b: 1 / 0)
    st = g.state('B8')
    one = mod.boot_step(st, 'B8', 'demo-tl', {'tool_name': 'Read', 'tool_input': {'file_path': 'x'}}, str(g.sfile))
    two = mod.boot_step(st, 'B8', 'demo-tl', {'tool_name': 'Read', 'tool_input': {'file_path': 'x'}}, str(g.sfile))
    assert 'gate 6 failed (ZeroDivisionError' in one and two is None
    assert [e['detail']['gate'] for e in g.named('B8', 'gate fault')] == [6, 6]


def test_check_shows_the_boot_checks_and_the_refusals(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('cafe0009-x')
    g.cli('booted', 'cafe0009', sid='cafe0009-x')
    boot_steps(g, 'cafe0009-x')
    g.cli('booted', 'cafe0009', sid='cafe0009-x')
    g.said('post-tool', 'cafe0009-x', HAND)
    g.cli('handed-off', 'cafe0009', sid='cafe0009-x')
    out = g.cli('check', 'cafe0009').stdout
    assert "the boot's checks        passed" in out
    assert 'gate refusals            2 (gate 3: 1, gate 6: 1)' in out


# ---- the session-start text ----

def test_a_cut_is_always_at_a_lines_end_and_never_over_the_room() -> None:
    fit = load().fit
    lines = ['aaa\n', 'bb\n', 'c\n']
    assert [fit(lines, n) for n in (0, 3, 4, 6, 7, 8, 9, 99)] == [0, 0, 1, 1, 2, 2, 3, 3]

def compacted(g: G, sid: str, source: str = 'compact', role: str = 'demo-tl') -> str:
    g.boot(sid, role)
    if source == 'compact':
        g.said('pre-compact', sid, trigger='auto')
    return g.said('session-start', sid, source=source)


def test_a_short_state_file_comes_whole_after_the_boot_line(g: G) -> None:
    text = compacted(g, 'S1')
    boot, rest = text.split('\n', 1)
    assert boot.startswith('[roleopt demo-tl] this window was just compacted')
    assert rest.startswith('[roleopt demo-tl] your state file, board/state/tl.md, whole (40 lines).')
    assert rest.endswith('[the end of board/state/tl.md]') and state_text().rstrip('\n') in rest
    d = g.events('S1')[-1]['detail']
    assert d['read_from'] == 41 and d['chars'] == len(text)
    assert d['sizes'] == {'boot': len(boot), 'next': 0, 'head': len(rest), 'board': 0, 'board_dropped': False,
                          'read_from': 41, 'lines': 40, 'head_lines': 40}


@pytest.mark.parametrize('source', ['compact', 'resume'])
def test_a_long_state_file_is_cut_at_a_lines_end_and_names_the_line_to_read_on_from(g: G, source: str) -> None:
    g.write_state(state_text(400, width=70))
    g.commit()
    text = compacted(g, 'S2', source)
    assert len(text) <= 9000
    d = g.events('S2')[-1]['detail']
    k = d['read_from']
    assert d['sizes']['head_lines'] == k - 1 and 50 < k < 400
    assert f'lines 1 to {k - 1} of 400' in text and f'Read on from line {k} with the Read tool' in text
    assert text.endswith(f'[the head of board/state/tl.md ends here: read on from line {k}]')
    body = text.split('Read tool.\n', 1)[1].rsplit('\n[the head', 1)[0]
    assert body == ''.join(state_text(400, width=70).splitlines(keepends=True)[:k - 1]).rstrip('\n')


def board_script(g: G, lines: int = 5) -> None:
    (g.proj / 'tools').mkdir(exist_ok=True)
    stale = ''.join(f"print('STALE board/briefs/b{i}.md: owner tl; ' + 'y' * 180)\n" for i in range(lines))
    (g.proj / 'tools' / 'atrio_check.py').write_text(stale + "print('FAIL  board records (0 warnings)')\n", 'utf-8')


def test_the_board_note_comes_last_and_is_dropped_first_when_room_runs_out(g: G) -> None:
    board_script(g)
    text = compacted(g, 'S3')
    assert text.index('your state file') < text.index('stale board records')
    assert g.events('S3')[-1]['detail']['sizes']['board'] > 0
    g.write_state(state_text(400, width=70))
    g.commit()
    text = compacted(g, 'S4')
    assert 'stale board records' not in text and len(text) <= 9000
    assert g.events('S4')[-1]['detail']['sizes']['board_dropped'] is True
    assert 'board_at' in g.state('S4')


def test_the_ctos_seat_is_given_next_for_the_ceo_before_its_state_file(tmp_path: Path) -> None:
    g = G(tmp_path)
    cto = {'hand_off_at': 60, 'state_file': 'board/state/tl.md', 'front_page': 'board/BOARD.md'}
    g.config({'demo-cto': cto, 'demo-tl': dict(cto)})
    (g.proj / 'board' / 'BOARD.md').write_text('# Board\n\n## Decisions waiting\n\nnone\n\n## Next for the CEO\n\n'
                                               '- Pick the names.\n- Go on the release note.\n\n## In flight\n\nx\n',
                                               'utf-8')
    text = compacted(g, 'S5', role='demo-cto')
    nxt = ('[roleopt demo-cto] the front page\'s "Next for the CEO" (board/BOARD.md), to tell the CEO after your '
           'boot:\n- Pick the names.\n- Go on the release note.')
    assert nxt in text and text.index(nxt) < text.index('your state file') and 'In flight' not in text
    assert g.events('S5')[-1]['detail']['sizes']['next'] == len(nxt)
    assert 'Next for the CEO' not in compacted(g, 'S6', role='demo-tl')  # only the CTO's seat


def test_a_long_next_for_the_ceo_is_cut_and_the_whole_stays_within_9000(tmp_path: Path) -> None:
    g = G(tmp_path, front_page='board/BOARD.md')
    g.config({'demo-cto': {'hand_off_at': 60, 'state_file': 'board/state/tl.md', 'front_page': 'board/BOARD.md'}})
    board_script(g)
    (g.proj / 'board' / 'BOARD.md').write_text('## Next for the CEO\n' + ''.join(f'- item {i} ' + 'z' * 90 + '\n'
                                                                                 for i in range(200)), 'utf-8')
    text = compacted(g, 'S7', role='demo-cto')
    assert len(text) <= 9000 and '[cut here for room: read the rest in board/BOARD.md]' in text
    assert 'your state file, board/state/tl.md (40 lines), had no room here: read it whole.' in text
    sizes = g.events('S7')[-1]['detail']['sizes']
    assert sizes['board_dropped'] is True and sizes['read_from'] == 1


def test_a_state_file_that_cannot_be_read_leaves_the_boot_line_and_a_line_that_says_so(g: G) -> None:
    g.sfile.unlink()
    g.sfile.mkdir()
    text = compacted(g, 'S8')
    assert text.startswith('[roleopt demo-tl] this window was just compacted')
    assert 'your state file, board/state/tl.md, could not be read here' in text
    assert g.events('S8')[-1]['detail']['sizes']['head_fault']
    g.sfile.rmdir()
    assert 'your state file, board/state/tl.md, is missing: reconcile from git first.' in compacted(g, 'S9')


def test_with_a_fault_line_the_whole_output_stays_within_9000(g: G) -> None:
    g.write_state(state_text(400, width=70))
    g.commit()
    g.boot('SA')
    g.said('pre-compact', 'SA', trigger='auto')
    log = g.states / 'SA.events.jsonl'
    log.unlink()
    log.mkdir()  # the log cannot be written: a fault line joins the text
    text = g.said('session-start', 'SA', source='compact')
    assert 'the event log cannot be written' in text and len(text) <= 9000


def load() -> Any:
    spec = importlib.util.spec_from_file_location('gauge_gates', SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
