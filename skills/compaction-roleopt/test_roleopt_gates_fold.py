"""Lane Gates, the fold of the first review of phase 1 (brief atrio-20261216-2, item 114; the review record
board/reviews/issue-atrio-20261216-2-gates-597d0297.md): gate 6 fails open on an event log that cannot answer for the
boot (must-fix 1); the check-in is asked for once and the profile's read only where the profile exists (should-fix 1,
by the Architect's ruling atrio-20261218-1/architect/7); the short-step line's time is stamped while booting
(should-fix 2); the state file's lines are the Read tool's (should-fix 3); the tests that kill the surviving mutations
(should-fix 5); and nices 7 to 10."""
from __future__ import annotations

from pathlib import Path

from test_roleopt_gates import (G, WARN, at_the_line, boot_steps, compacted, g, gated, git, load,  # noqa: F401
                                state_text)
from test_roleopt_gates_phase2 import spawn, stop


def booted(g: G, sid: str):  # noqa: ANN201 - the CompletedProcess of the shell command
    return g.cli('booted', sid[:8], sid=sid)


def recompacted(g: G, sid: str) -> None:
    """A compaction and the session-start after it: a new boot of the same window."""
    g.said('pre-compact', sid, trigger='auto')
    g.said('session-start', sid, source='compact')
    assert g.state(sid)['cycle'] == 'booting'


# ---- must-fix 1: an event log that cannot answer for this boot is gate 6's fault ----

def test_with_no_event_log_booted_fails_open_once_and_ends_the_boot(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M1')
    (g.states / 'M1.events.jsonl').unlink()
    r = booted(g, 'M1')
    assert r.returncode == 0, r.stderr
    assert 'gate 6 failed (LogUnanswered: the event log is missing)' in r.stderr
    assert 'Gate 6 let the call through' in r.stderr and 'failed open' in r.stdout
    assert g.state('M1')['cycle'] == 'working' and g.events('M1')[-1]['detail'] == {'checks': 'fault'}


def test_with_an_event_log_that_cannot_be_written_booted_fails_open(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M2')
    log = g.states / 'M2.events.jsonl'
    log.unlink()
    log.mkdir()  # every step done now would be lost
    r = booted(g, 'M2')
    assert r.returncode == 0 and 'failed open' in r.stdout, r.stderr
    assert g.state('M2')['cycle'] == 'working'


def test_a_log_fault_during_the_boot_lets_booted_through_with_checks_fault(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M3')
    log = g.states / 'M3.events.jsonl'
    kept = log.read_bytes()
    log.unlink()
    log.mkdir()
    g.tool('M3', 'Read', file_path=str(g.sfile))  # done, but not in the log: the hook records the log's fault
    g.tool('M3', 'Read', file_path=str(g.profile))
    log.rmdir()
    log.write_bytes(kept)  # the log works again and holds the boot's start, not its steps
    assert isinstance(g.state('M3').get('log_fault_at'), float)
    r = booted(g, 'M3')
    assert r.returncode == 0 and 'the event log failed during this boot' in r.stderr, r.stderr
    assert g.events('M3')[-1]['event'] == 'booted' and g.events('M3')[-1]['detail'] == {'checks': 'fault'}


def test_a_log_with_no_start_of_the_boot_lets_booted_through(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M4')
    (g.states / 'M4.events.jsonl').write_bytes(b'')
    r = booted(g, 'M4')
    assert r.returncode == 0 and 'the event log holds no start of this boot' in r.stderr, r.stderr
    assert g.state('M4')['cycle'] == 'working'


def test_gates_1_and_4_fail_open_on_a_missing_log_and_say_it_once(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M5')
    (g.states / 'M5.events.jsonl').unlink()
    assert spawn(g, 'M5') == '' and spawn(g, 'M5') == ''
    assert stop(g, 'M5') == ''
    pending = g.state('M5').get('pending', [])
    assert sum('gate 4 failed' in p for p in pending) == 1 and sum('gate 1 failed' in p for p in pending) == 1


def test_a_log_that_answers_still_holds_the_boot(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('M6')
    assert booted(g, 'M6').returncode == 1 and 'no spawn while booting' in spawn(g, 'M6')
    assert g.state('M6')['cycle'] == 'booting' and not g.named('M6', 'gate fault')


# ---- should-fix 1: the Architect's ruling on the boot's checks ----

def test_with_no_profile_file_its_read_is_not_asked_for(tmp_path: Path) -> None:
    g = gated(tmp_path, profile=False)
    g.boot('P1')
    g.tool('P1', 'Read', file_path=str(g.sfile))
    g.tool('P1', 'SendMessage', to='a', message='x')
    g.tool('P1', 'SendMessage', to='b', message='x')
    r = booted(g, 'P1')
    assert r.returncode == 0 and "the boot's checks passed" in r.stdout, r.stderr


def test_the_check_in_is_asked_for_once_then_carried_as_a_note(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('cafe0101-x')
    g.tool('cafe0101-x', 'Read', file_path=str(g.sfile))
    g.tool('cafe0101-x', 'Read', file_path=str(g.profile))
    g.tool('cafe0101-x', 'SendMessage', to='cto-window', message='check-in')
    r = booted(g, 'cafe0101-x')
    assert r.returncode == 1
    assert ('1 of 2 check-in lines have been sent: send one line to each other role whose window is open. Then run '
            'booted again') in r.stderr
    assert 'Start' not in r.stderr and g.state('cafe0101-x')['cycle'] == 'booting'
    r = booted(g, 'cafe0101-x')  # the same boot: asked once, so the count no longer refuses
    assert r.returncode == 0 and '(1 of 2 check-in lines sent: a note)' in r.stdout, r.stderr
    assert g.events('cafe0101-x')[-1]['detail'] == {'checks': 'passed', 'sent': 1, 'others': 2}
    out = g.cli('check', 'cafe0101').stdout
    assert "the boot's checks        passed; a note: 1 of 2 check-in lines sent" in out


def test_only_a_refusal_of_this_boot_is_the_record_that_the_check_in_was_asked(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('P3')
    g.tool('P3', 'Read', file_path=str(g.sfile))
    g.tool('P3', 'Read', file_path=str(g.profile))
    assert booted(g, 'P3').returncode == 1
    assert booted(g, 'P3').returncode == 0  # boot one: asked, then passed with none sent
    recompacted(g, 'P3')
    g.tool('P3', 'Read', file_path=str(g.profile))
    r = booted(g, 'P3')
    assert r.returncode == 1 and '0 of 2 check-in lines have been sent' in r.stderr, r.stderr
    assert booted(g, 'P3').returncode == 0


def test_a_refusal_for_another_reason_also_asks_for_the_check_in(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('P4')
    r = booted(g, 'P4')  # nothing done: every miss is named, the count among them
    assert r.returncode == 1 and '0 of 2 check-in lines' in r.stderr
    g.tool('P4', 'Read', file_path=str(g.sfile))
    g.tool('P4', 'Read', file_path=str(g.profile))
    r = booted(g, 'P4')
    assert r.returncode == 0 and '(0 of 2 check-in lines sent: a note)' in r.stdout, r.stderr


def test_the_seat_file_and_the_two_reads_stay_refusals_after_the_ask(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('P5')
    assert booted(g, 'P5').returncode == 1
    r = booted(g, 'P5')
    assert r.returncode == 1 and 'has not been read to its end' in r.stderr
    assert 'the installation profile has not been read' in r.stderr and 'check-in' not in r.stderr


# ---- should-fix 2: the short-step line's time while booting ----

def test_the_short_step_lines_time_is_stamped_while_booting_and_kept_after_booted(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('W1')
    g.said('post-tool', 'W1', WARN + 10)
    st = g.state('W1')
    assert st['cycle'] == 'booting' and isinstance(st.get('warned_at'), float)
    first = st['warned_at']
    r = g.cli('handed-off', 'W1', sid='W1')  # gate 3's write-time check is on while booting
    assert r.returncode == 1 and 'it was last written before the short-step line' in r.stderr, r.stderr
    g.tool('W1', 'Read', file_path=str(g.sfile), used=WARN + 20)
    g.tool('W1', 'Read', file_path=str(g.profile), used=WARN + 20)
    booted(g, 'W1')
    assert booted(g, 'W1').returncode == 0
    g.said('post-tool', 'W1', WARN + 30)
    st = g.state('W1')
    assert st['cycle'] == 'warned' and st['warned_at'] == first and 'warned_booting' not in st


def test_with_the_boot_gate_off_the_warning_is_stamped_as_before(g: G) -> None:
    g.boot('W2')
    g.said('post-tool', 'W2', WARN + 10)
    st = g.state('W2')
    assert st['cycle'] == 'warned' and isinstance(st.get('warned_at'), float) and 'warned_booting' not in st


# ---- should-fix 3: the state file's lines are the Read tool's ----

def test_the_state_files_lines_split_on_a_newline_only(tmp_path: Path) -> None:
    mod = load()
    p = tmp_path / 's.md'
    p.write_bytes('one\x0ctwo\r\nthree\rfour five\x85six\nseven'.encode('utf-8'))
    assert mod.text_lines(str(p)) == ['one\x0ctwo\n', 'three\rfour five\x85six\n', 'seven']
    p.write_bytes(b'a\n\nb\n')
    assert mod.text_lines(str(p)) == ['a\n', '\n', 'b\n']


def test_a_form_feed_in_the_state_file_does_not_add_a_line_to_read(tmp_path: Path) -> None:
    g = gated(tmp_path)
    lines = state_text(40).splitlines(keepends=True)
    lines[30] = lines[30].replace('x', '\x0c', 1)
    g.write_state(''.join(lines))
    g.commit()
    g.boot('F1')
    g.tool('F1', 'Read', file_path=str(g.sfile), offset=1, limit=40)  # the Read tool's 40 lines: the whole file
    g.tool('F1', 'Read', file_path=str(g.profile))
    g.tool('F1', 'SendMessage', to='a', message='x')
    g.tool('F1', 'SendMessage', to='b', message='x')
    r = booted(g, 'F1')
    assert r.returncode == 0, r.stderr


# ---- should-fix 5: the three surviving mutations ----

def test_the_steps_of_an_earlier_boot_do_not_count(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('X1')
    g.tool('X1', 'Read', file_path=str(g.sfile))
    g.tool('X1', 'Read', file_path=str(g.profile))
    g.tool('X1', 'SendMessage', to='a', message='x')
    g.tool('X1', 'SendMessage', to='b', message='x')
    assert booted(g, 'X1').returncode == 0
    recompacted(g, 'X1')
    r = booted(g, 'X1')
    assert r.returncode == 1 and 'the installation profile has not been read' in r.stderr, r.stderr
    assert '0 of 2 check-in lines have been sent' in r.stderr


def test_a_reads_limit_bounds_the_lines_it_counts(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('X2')
    g.tool('X2', 'Read', file_path=str(g.sfile), offset=1, limit=5)
    g.tool('X2', 'Read', file_path=str(g.profile))
    r = booted(g, 'X2')
    assert r.returncode == 1 and 'has not been read to its end from line 1' in r.stderr, r.stderr
    assert g.named('X2', 'boot read')[0]['detail'] == {'file': 'state', 'from': 1, 'to': 5}


def untracked_state(g: G) -> None:
    g.config({'demo-tl': {'hand_off_at': 60, 'state_file': 'board/state/new.md'}})
    (g.proj / 'board' / 'state' / 'new.md').write_text(state_text(), 'utf-8')


def test_an_ignored_state_file_is_not_committed(g: G) -> None:
    at_the_line(g, 'X3')
    untracked_state(g)
    (g.proj / '.gitignore').write_text('board/state/new.md\n', 'utf-8')
    git(g.proj, 'add', '--', '.gitignore')
    git(g.proj, 'commit', '-q', '-m', 'ignore')
    r = g.cli('handed-off', 'X3', sid='X3')
    assert r.returncode == 1 and 'it is not committed: commit it' in r.stderr, r.stderr


# ---- nices 7 to 10 ----

def test_an_untracked_state_file_is_not_committed_where_status_hides_untracked_files(g: G) -> None:
    at_the_line(g, 'N7')
    untracked_state(g)
    git(g.proj, 'config', 'status.showUntrackedFiles', 'no')
    r = g.cli('handed-off', 'N7', sid='N7')
    assert r.returncode == 1 and 'it is not committed: commit it' in r.stderr, r.stderr


def test_booted_outside_a_boot_says_so_and_not_that_the_gate_is_off(tmp_path: Path) -> None:
    g = gated(tmp_path)
    g.boot('N8')
    boot_steps(g, 'N8')
    assert booted(g, 'N8').returncode == 0
    r = booted(g, 'N8')
    assert r.returncode == 0 and 'not booting' in r.stdout and 'gate is off' not in r.stdout, r.stdout
    assert g.events('N8')[-1]['detail'] == {'booting': False}


def test_the_state_head_gives_the_booted_command_only_where_the_gate_is_on(tmp_path: Path) -> None:
    on = gated(tmp_path / 'on')
    on.write_state(state_text(400, width=70))
    on.commit()
    text = compacted(on, 'cafe0110-x')
    assert ' booted cafe0110' in text and 'Then run booted: ' in text and 'before you run booted' not in text
    off = G(tmp_path / 'off')
    off.write_state(state_text(400, width=70))
    off.commit()
    text = compacted(off, 'cafe0111-x')
    assert 'booted' not in text.split('the head of your state file', 1)[1], text[:400]
    short = gated(tmp_path / 'short')
    assert ' booted cafe0112' in compacted(short, 'cafe0112-x')  # a state file given whole


def test_the_read_default_limit_is_named_where_it_is_used() -> None:
    src = Path(load().__file__).read_text('utf-8')  # nice 10 is a comment: this holds it in place
    assert "the Read tool's default line limit" in src and "the Read tool's default of 2000 lines" in src

