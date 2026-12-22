"""The late reading and gate 5's sizing (brief atrio-20261219-1, lane Gauge272; consult atrio-20261219-1, parts 1, 2, 4
and 5). The harness writes a reply to the transcript only when the whole reply is complete, so a tool hook can start
before its own call's entry is there.

Gate 5 never waits, so its tests run the hook as Claude Code does. The post-tool hook's wait is run in-process, with
its clock and its pause replaced: no test here really waits, and "no wait" is a count of pauses and looks.

    <full-path python> -m pytest test_roleopt_late_reading.py -q
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

from test_roleopt_gates import G, HAND, WARN, asst, at_the_line, fresh, g  # noqa: F401
from test_roleopt_gates_phase2 import big, call, denied, load, warned, working

Entry = dict[str, Any]


def reply(used: int, *calls: str, mid: str = 'm1', out: int = 0) -> list[Entry]:
    """One reply as the harness writes it: an entry for each tool call, all with the reply's id and usage."""
    usage = {'input_tokens': 3, 'cache_read_input_tokens': used - 3, 'output_tokens': out}
    return [{'type': 'assistant', 'message': {'id': mid, 'usage': usage,
                                              'content': [{'type': 'tool_use', 'id': c, 'name': 'Bash'}]}}
            for c in calls or ('t0',)]


def result(call_id: str, content: Any) -> Entry:
    return {'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': call_id,
                                                     'content': content}]}}


def text(tokens: int) -> str:
    return 'x' * (tokens * 2)


BOUNDARY: Entry = {'type': 'system', 'subtype': 'compact_boundary'}
IMAGE: Entry = {'type': 'image', 'source': {'type': 'base64', 'data': 'A' * 400_000}}


def write(g: G, *parts: Any, tail: str = '') -> None:
    entries = [e for p in parts for e in (p if isinstance(p, list) else [p])]
    g.transcript.write_text(''.join(json.dumps(e) + '\n' for e in entries) + tail, 'utf-8')


def late(g: G, old: int, grown: int, *, ids: str = 'A') -> None:
    """The trial's case: the previous reply's entry, its result of `grown` tokens, and no entry yet for this call."""
    write(g, reply(old, ids), result(ids, text(grown)))


def seen(mod: ModuleType, g: G, call_id: str = 'B') -> Any:
    return mod.look(str(g.transcript), call_id)


@pytest.fixture
def mod(monkeypatch: pytest.MonkeyPatch, g: G) -> ModuleType:
    return load(monkeypatch, g)


# ---- what the tail says ----

def test_the_own_entry_is_the_size_and_not_simply_the_newest(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'B'), reply(150_000, 'C', mid='m2'), result('B', 'r'))
    assert seen(mod, g) == ('own', 100_000, 100_000)
    assert seen(mod, g, '') == ('own', 150_000, 150_000), 'with no call id, the newest is current, as before'


def test_without_the_own_entry_the_estimate_adds_the_output_and_what_came_since(mod: ModuleType, g: G) -> None:
    write(g, result('z', text(9_000)), reply(100_000, 'A', out=700), result('A', text(3_000)),
          {'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': text(100)}})
    kind, used, estimate = seen(mod, g)
    assert (kind, used) == ('old', 100_000)
    assert 100_000 + 700 + 3_100 <= estimate < 100_000 + 700 + 3_200, 'what came before the reply is in its usage'


def test_parallel_results_among_the_replys_entries_are_counted(mod: ModuleType, g: G) -> None:
    a, b = reply(100_000, 'A', 'A2', out=10)
    write(g, reply(80_000, 'z', mid='m0'), result('z', text(50_000)), a, result('A', text(4_000)), b,
          result('A2', text(1_000)))
    estimate = seen(mod, g)[2]
    assert 105_010 <= estimate < 105_100, 'both results, and nothing from before the reply'


def test_an_image_counts_as_the_fixed_allowance(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), result('A', [IMAGE]))
    assert 100_000 + mod.IMAGE_TOKENS <= seen(mod, g)[2] < 100_000 + mod.IMAGE_TOKENS + 50


def test_records_that_are_not_sent_and_a_sub_agents_entries_add_nothing(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), {'type': 'attachment', 'attachment': {'type': 'prompt_snapshot', 'p': text(30_000)}},
          {'type': 'attachment', 'attachment': {'type': 'hook_success', 'stdout': text(30_000), 'content': text(10)}},
          {**result('s', text(30_000)), 'isSidechain': True}, {**reply(5_000, 'B', mid='s1')[0], 'isSidechain': True})
    assert seen(mod, g) == ('old', 100_000, 100_010)


def test_a_compaction_is_never_read_past(mod: ModuleType, g: G) -> None:
    write(g, reply(300_000, 'A'), BOUNDARY, {'type': 'user', 'message': {'content': text(2_000)}})
    assert seen(mod, g) == ('compacted', 0, 0) and seen(mod, g, 'A') == ('compacted', 0, 0)
    write(g, result('z', text(9_000)), BOUNDARY, reply(100_000, 'A'), result('A', text(10)))
    assert 100_010 <= seen(mod, g)[2] < 100_050, 'the entries before the boundary are not added'


def test_half_a_line_at_the_end_is_no_fault(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), result('A', text(2_000)), tail='{"type":"assistant","message":{"usage":{"inp')
    assert 102_000 <= seen(mod, g)[2] < 102_100


def test_a_result_larger_than_the_first_tail_still_finds_the_old_entry(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), result('A', text(200_000)))  # 400,000 bytes: past the first 256 KiB
    assert seen(mod, g)[2] >= 300_000


def test_a_fault_in_the_new_reading_gives_no_answer(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    assert mod.look(str(g.tmp / 'missing.jsonl'), 'B') is None
    monkeypatch.setattr(mod, '_look', boom)
    write(g, reply(100_000, 'A'))
    assert seen(mod, g) is None


def boom(*_: Any, **__: Any) -> Any:
    raise RuntimeError('forced')


# ---- gate 5 ----

def read(g: G, sid: str, path: Path, call_id: str = 'B', **ti: Any) -> str:
    return denied(call(g, 'pre-tool', sid, tool_name='Read', tool_use_id=call_id,
                       tool_input={'file_path': str(path), **ti}))


@pytest.mark.parametrize('state', ['warned', 'working'])
def test_gate_5_refuses_on_the_estimate_what_the_old_reading_would_let_through(g: G, state: str) -> None:
    if state == 'warned':
        warned(g, 'L1', WARN + 1)
    else:
        working(g, 'L1')  # the late post-tool hook has not set `warned` yet
    late(g, WARN - 100, HAND - WARN - 900)  # the old reading is under the line; about 1,000 tokens are left
    p = big(g)  # about 6,600 tokens
    why = read(g, 'L1', p)
    assert 'this read is refused (gate 5)' in why and 'about ' in why and 'an estimate' in why
    detail = g.named('L1', 'refused')[-1]['detail']
    assert detail['size_from'] == 'estimate' and HAND - 1_000 <= detail['size'] < HAND - 900
    assert read(g, 'L1', p, limit=20) == '', 'a read that fits the room still passes'


def test_gate_5_judges_on_the_own_entrys_exact_size_and_says_no_about(g: G) -> None:
    working(g, 'L2')
    write(g, reply(HAND - 1_000, 'B'), result('B', text(40_000)))
    why = read(g, 'L2', big(g))
    assert 'the 1000 tokens of room left' in why and 'about' not in why
    assert g.named('L2', 'refused')[-1]['detail']['size_from'] == 'exact'


def test_with_only_the_estimate_over_the_hand_over_line_there_is_no_room(g: G) -> None:
    warned(g, 'L3', WARN + 1)
    late(g, HAND - 500, 5_000)
    small = g.proj / 'small.md'
    small.write_bytes(b'one line\n')
    why = read(g, 'L3', small)
    assert 'about 0 tokens' in why and 'is reached' in why
    assert read(g, 'L3', g.sfile) == '', 'the state file is never refused'


def test_past_an_exact_reading_over_the_hand_over_line_reads_pass(g: G) -> None:
    warned(g, 'L4', WARN + 1)
    write(g, reply(HAND + 10, 'B'))
    assert read(g, 'L4', big(g, 5_000)) == ''
    late(g, HAND + 10, 5_000)  # an old reading over the line is over it too
    assert read(g, 'L4', big(g, 5_000)) == ''


def test_a_handed_off_window_stays_exempt(g: G) -> None:
    at_the_line(g, 'L5')
    fresh(g)
    assert g.cli('handed-off', 'L5', sid='L5').returncode == 0
    late(g, HAND - 1_000, 500)
    assert read(g, 'L5', big(g, 5_000)) == ''


def test_after_a_compaction_the_saved_reading_refuses_nothing(g: G) -> None:
    warned(g, 'L6', HAND - 1_000)
    write(g, reply(HAND - 1_000, 'A'), BOUNDARY)
    assert read(g, 'L6', big(g)) == ''


def test_without_a_reading_in_the_transcript_gate_5_takes_the_saved_one(g: G) -> None:
    warned(g, 'L7', HAND - 1_000)
    g.transcript.write_text('not a transcript\n', 'utf-8')
    assert 'this read is refused (gate 5)' in read(g, 'L7', big(g))
    assert g.named('L7', 'refused')[-1]['detail']['size_from'] == 'saved'


def test_allow_large_changes_nothing_in_what_the_gate_counts(g: G) -> None:
    warned(g, 'L8', HAND - 1_000)
    assert 'this read is refused (gate 5)' in read(g, 'L8', big(g), allow_large=True)


def test_a_read_is_sized_at_two_bytes_a_token_and_six_bytes_a_line(mod: ModuleType, tmp_path: Path) -> None:
    p = tmp_path / 'f.txt'
    p.write_bytes(b'abc\n' * 100)
    assert mod.read_tokens(str(p), None, None, 10**9) == (100 * (4 + 6)) // 2
    assert mod.read_tokens(str(p), 1, 7, 10**9) == (7 * 10) // 2


# ---- the post-tool hook's wait ----

class Clock:
    """A clock that only its own pauses move, and a count of the looks at the transcript."""

    def __init__(self, mod: ModuleType, monkeypatch: pytest.MonkeyPatch) -> None:
        self.now, self.pauses, self.looks, self.on_pause = 0.0, 0, 0, None
        real = mod.look

        def look(*a: Any) -> Any:
            self.looks += 1
            return real(*a)

        monkeypatch.setattr(mod, 'CLOCK', lambda: self.now)
        monkeypatch.setattr(mod, 'PAUSE', self.pause)
        monkeypatch.setattr(mod, 'look', look)

    def pause(self, s: float) -> None:
        self.now += s
        self.pauses += 1
        if self.on_pause:
            self.on_pause()


def post(mod: ModuleType, g: G, sid: str, call_id: str = 'B', **more: Any) -> str:
    hook = {'session_id': sid, 'transcript_path': str(g.transcript), 'tool_name': 'Bash', 'tool_input': {},
            'tool_use_id': call_id, **more}
    return mod.run('post-tool', hook) or ''


def near(g: G, sid: str, line: int = WARN) -> None:
    """A working window whose old reading is 1,000 under `line` and whose estimate is 4,000 over it."""
    working(g, sid)
    late(g, line - 1_000, 5_000)


def test_the_entry_that_comes_during_the_wait_gives_the_exact_reading(mod: ModuleType, g: G,
                                                                      monkeypatch: pytest.MonkeyPatch) -> None:
    near(g, 'W1')
    c = Clock(mod, monkeypatch)
    c.on_pause = lambda: write(g, reply(WARN + 123, 'B')) if c.pauses == 3 else None
    said = post(mod, g, 'W1')
    assert f'context {WARN + 123} tokens used, past the short-step line' in said
    assert c.pauses == 3 and g.state('W1')['reading']['used'] == WARN + 123
    assert not g.named('W1', 'reading late')


@pytest.mark.parametrize('line', [WARN, HAND])
def test_a_wait_that_runs_out_keeps_the_old_reading_says_no_line_and_logs_once(
        mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch, line: int) -> None:
    if line == HAND:
        warned(g, 'W2', WARN + 1)
        late(g, HAND - 1_000, 5_000)
    else:
        near(g, 'W2')
    before = g.state('W2')['cycle']
    c = Clock(mod, monkeypatch)
    said = post(mod, g, 'W2')
    assert 'past the short-step line' not in said and 'past the hand-over line' not in said
    assert c.pauses == 20 and c.now <= mod.ENTRY_WAIT_S + 1e-9 and c.looks == 22, 'one first look, 20 more, one reading'
    assert g.state('W2')['reading']['used'] == line - 1_000
    assert g.state('W2')['cycle'] == ('warned' if line == HAND else before)
    logged = g.named('W2', 'reading late')
    assert len(logged) == 1 and logged[0]['reading'] == line - 1_000
    assert logged[0]['detail']['estimate'] > line and logged[0]['detail']['waited_ms'] <= 1000
    assert not g.named('W2', 'unexpected')


def test_a_clock_that_does_not_move_still_ends_the_wait(mod: ModuleType, g: G,
                                                        monkeypatch: pytest.MonkeyPatch) -> None:
    near(g, 'W3')
    c = Clock(mod, monkeypatch)
    monkeypatch.setattr(mod, 'CLOCK', lambda: 0.0)
    post(mod, g, 'W3')
    assert c.pauses == 20


@pytest.mark.parametrize('case', ['far below', 'own entry there', 'no call id', 'line already said',
                                  "a sub-agent's call", 'no role'])
def test_no_wait_where_none_is_wanted(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch, case: str) -> None:
    more: dict[str, Any] = {}
    if case == 'line already said':
        warned(g, 'W4', WARN + 1)
        late(g, WARN - 1_000, 5_000)  # over the short-step line only, which is said
    elif case != 'no role':
        working(g, 'W4')
        late(g, 90_000 if case == 'far below' else WARN - 1_000, 5_000)
    else:
        late(g, WARN - 1_000, 5_000)
    if case == 'own entry there':
        write(g, reply(WARN - 1_000, 'B'), result('B', text(5_000)))
    if case == 'no call id':
        more = {'tool_use_id': None}
    if case == "a sub-agent's call":
        more = {'agent_id': 'a1'}
    c = Clock(mod, monkeypatch)
    post(mod, g, 'W4', **more)
    assert c.pauses == 0 and not g.named('W4', 'reading late')
    if case in ("a sub-agent's call", 'no role'):
        assert c.looks == 0


def test_the_other_hooks_do_not_wait(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    near(g, 'W5')
    c = Clock(mod, monkeypatch)
    hook = {'session_id': 'W5', 'transcript_path': str(g.transcript), 'tool_use_id': 'B', 'trigger': 'auto',
            'prompt': 'go on', 'source': 'resume'}
    for mode in ('prompt', 'stop', 'pre-compact', 'session-start'):
        mod.run(mode, hook)
    for tool in ('Read', 'Agent'):
        mod.run('pre-tool', {**hook, 'tool_name': tool, 'tool_input': {'file_path': str(big(g))}})
    assert c.pauses == 0


def test_two_hooks_at_once_wait_outside_the_lock_and_both_read(mod: ModuleType, g: G,
                                                              monkeypatch: pytest.MonkeyPatch) -> None:
    near(g, 'W6')
    c = Clock(mod, monkeypatch)
    lock = g.states / 'W6.json.lock'
    said: list[str] = []
    second: list[bool] = []

    def while_the_first_waits() -> None:
        assert not lock.exists(), 'never a wait inside the state lock'
        if not second:
            second.append(True)
            said.append(post(mod, g, 'W6', 'C'))  # it waits too, and its own pause brings the reply's entries
        else:
            write(g, reply(WARN + 50, 'B', 'C'))

    c.on_pause = while_the_first_waits
    said.append(post(mod, g, 'W6', 'B'))
    assert f'context {WARN + 50} tokens used' in said[0], 'the second hook read and said the line'
    assert said[1] == '' or 'tokens used' not in said[1], 'said once'
    assert g.state('W6')['reading']['used'] == WARN + 50 and len(g.named('W6', 'warning')) == 1
    assert c.pauses == 2 and not g.named('W6', 'reading late')


@pytest.mark.parametrize('broken', ['PAUSE', 'look'])
def test_a_fault_in_the_wait_leaves_todays_reading(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch,
                                                   broken: str) -> None:
    near(g, 'W7')
    Clock(mod, monkeypatch)
    monkeypatch.setattr(mod, broken if broken == 'PAUSE' else '_look', boom)
    said = post(mod, g, 'W7')
    assert 'tokens used' not in said and 'context monitoring failed' not in said
    assert g.state('W7')['reading']['used'] == WARN - 1_000


def test_a_reading_late_line_leaves_check_working(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch) -> None:
    near(g, 'W8')
    Clock(mod, monkeypatch)
    post(mod, g, 'W8')
    r = g.cli('check', 'W8')
    assert r.returncode == 0 and r.stdout and 'Traceback' not in r.stderr


# ---- a tail that starts inside the newest reply (review of 5e85486e, must-fix 1) ----

def stored_twice(call_id: str, content: str) -> Entry:
    """A Read's result as the harness writes it: once for the model, once in the line's own record."""
    return {**result(call_id, content), 'toolUseResult': {'file': {'content': content}}}


def between(g: G, old: int, tokens: int) -> None:
    """The harness's order for a reply of two calls: entry A, result A, entry B, result B; no entry yet for the next
    call. Each result adds `tokens`; from about 33,000 on, the first 256 KiB tail starts inside this reply."""
    a, b = reply(old, 'A', 'A2')
    write(g, reply(old - 9_000, 'z', mid='m0'), result('z', 'r'), a, stored_twice('A', text(tokens)), b,
          stored_twice('A2', text(tokens)))
    assert g.transcript.stat().st_size > 256 * 1024


def test_a_reply_that_began_before_the_first_tail_is_counted_whole(mod: ModuleType, g: G) -> None:
    between(g, 100_000, 36_000)
    kind, used, estimate = seen(mod, g)
    assert (kind, used) == ('old', 100_000) and 172_000 <= estimate < 172_100, 'both results'


def test_gate_5_refuses_on_results_between_the_replys_entries_past_the_first_tail(g: G) -> None:
    working(g, 'C1')
    between(g, HAND - 77_000, 36_000)  # about 5,000 tokens are left; without the first result, 41,000
    why = read(g, 'C1', big(g, 600))  # about 19,800 tokens
    assert 'this read is refused (gate 5)' in why and 'an estimate' in why
    assert HAND - 5_100 < g.named('C1', 'refused')[-1]['detail']['size'] <= HAND - 4_900


def test_the_post_tool_hook_waits_on_results_between_the_replys_entries(mod: ModuleType, g: G,
                                                                        monkeypatch: pytest.MonkeyPatch) -> None:
    working(g, 'C2')
    between(g, WARN - 50_000, 36_000)  # over the line with both results, under it with the last alone
    c = Clock(mod, monkeypatch)
    c.on_pause = lambda: write(g, reply(WARN + 22_000, 'B', mid='m2'))
    assert f'context {WARN + 22_000} tokens used, past the short-step line' in post(mod, g, 'C2')
    assert c.pauses == 1


def test_a_compaction_before_the_reply_is_reached_in_the_next_tail(mod: ModuleType, g: G) -> None:
    a, b = reply(100_000, 'A', 'A2')
    write(g, result('z', text(9_000)), BOUNDARY, a, stored_twice('A', text(36_000)), b, stored_twice('A2', text(36_000)))
    assert 172_000 <= seen(mod, g)[2] < 172_100


def images(n: int) -> list[Entry]:
    """`n` images of 400,000 bytes, each worth 5,000 tokens: many bytes and few tokens."""
    return [result('A', [IMAGE]) for _ in range(n)]


def test_a_reply_past_the_largest_tail_counts_every_unread_byte(mod: ModuleType, g: G) -> None:
    a, b = reply(100_000, 'A', 'A2', out=10)
    write(g, reply(90_000, 'z', mid='m0'), a, images(6), b, images(6))
    size, largest = g.transcript.stat().st_size, mod.TAILS[-1]
    assert size > largest
    kind, used, estimate = seen(mod, g)
    assert (kind, used) == ('old', 100_000)
    assert estimate >= 100_010 + 10 * mod.IMAGE_TOKENS + (size - largest) // 2, 'never less than what is unread'
    assert seen(mod, g, 'A2')[:2] == ('own', 100_000), 'the own entry is exact in any tail'


def test_no_usage_within_the_largest_tail_is_an_estimate_with_no_old_reading(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), images(12))
    kind, used, estimate = seen(mod, g)
    assert (kind, used) == ('old', 0) and estimate >= 10 * mod.IMAGE_TOKENS
    assert seen(mod, g, '') is None, 'with no call id: no reading, as before'


@pytest.mark.parametrize('shape', ['the reply is cut', 'no usage at all'])
def test_past_the_largest_tail_gate_5_refuses_until_later_replies_are_there(g: G, shape: str) -> None:
    working(g, 'C3')  # the saved reading is 90,000: far under the lines
    a, b = reply(100_000, 'A', 'A2')
    if shape == 'the reply is cut':
        huge: list[Any] = [a, images(8), b, images(8)]
    else:
        huge = [a, b, images(16)]
    write(g, *huge)
    why = read(g, 'C3', big(g))
    assert 'about 0 tokens' in why and 'after your next two replies' in why
    assert read(g, 'C3', g.sfile) == '', 'the state file is never refused'
    write(g, *huge, reply(180_000, 'B', mid='m2'), result('B', 'r'), reply(180_100, 'D', mid='m3'), result('D', 'r'))
    assert read(g, 'C3', big(g), call_id='E') == '', 'two later replies: a new count'


def test_with_no_usage_in_the_largest_tail_what_came_since_is_put_on_the_saved_reading(mod: ModuleType, g: G) -> None:
    write(g, reply(100_000, 'A'), images(11))
    hook = {'transcript_path': str(g.transcript), 'tool_use_id': 'B'}
    since = seen(mod, g)[2]
    assert mod.gate_size({'reading': {'used': HAND - 9}}, hook, []) == (HAND - 9 + since, HAND - 9, 'estimate')
    assert mod.gate_size({}, hook, []) == (since, 0, 'estimate')


def test_past_the_largest_tail_a_saved_reading_over_the_line_still_lets_reads_pass(g: G) -> None:
    at_the_line(g, 'C4')
    write(g, reply(HAND + 10, 'A'), images(12))
    assert read(g, 'C4', big(g, 5_000)) == '', 'the hand-over itself reads'


def test_past_the_largest_tail_the_wait_is_bounded_and_no_line_is_said(mod: ModuleType, g: G,
                                                                       monkeypatch: pytest.MonkeyPatch) -> None:
    working(g, 'C5')
    write(g, reply(100_000, 'A'), images(16))
    c = Clock(mod, monkeypatch)
    assert 'tokens used' not in post(mod, g, 'C5')
    assert c.pauses == 20 and len(g.named('C5', 'reading late')) == 1


# ---- a call with no id, a fault in the reading, the reading a compaction leaves ----

def test_without_a_call_id_gate_5_takes_the_estimate_and_says_so(g: G) -> None:
    working(g, 'D1')
    late(g, WARN - 100, HAND - WARN - 900)  # about 1,000 tokens are left; by the old reading, over 50,000
    why = read(g, 'D1', big(g), call_id='')
    assert 'tokens of room left' in why and 'an estimate: this call carries no id' in why
    detail = g.named('D1', 'refused')[-1]['detail']
    assert detail['size_from'] == 'estimate' and HAND - 1_000 <= detail['size'] < HAND - 900


def pre_read(mod: ModuleType, g: G, sid: str, call_id: str = 'B') -> str:
    return mod.run('pre-tool', {'session_id': sid, 'transcript_path': str(g.transcript), 'tool_name': 'Read',
                                'tool_use_id': call_id, 'tool_input': {'file_path': str(big(g))}}) or ''


@pytest.mark.parametrize('order', ['both hooks', 'another call between'])
def test_a_fault_in_the_reading_is_logged_once_for_a_call(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch,
                                                          order: str) -> None:
    warned(g, 'D2', HAND - 1_000)
    monkeypatch.setattr(mod, '_look', boom)
    assert 'refused (gate 5)' in pre_read(mod, g, 'D2'), 'it falls back to the saved reading'
    assert g.named('D2', 'refused')[-1]['detail']['size_from'] == 'saved'
    if order == 'another call between':
        pre_read(mod, g, 'D2', 'C')
    assert 'failed' not in post(mod, g, 'D2') and 'failed' not in post(mod, g, 'D2')
    logged = g.named('D2', 'reading fault')
    assert len(logged) == (1 if order == 'both hooks' else 2)
    assert logged[0]['detail'] == {'why': 'RuntimeError: forced'} and logged[0]['event'] == 'reading fault'
    assert not g.named('D2', 'gate fault')


@pytest.mark.parametrize('broken', ['PAUSE', '_look'])
def test_a_fault_in_the_wait_is_logged_once(mod: ModuleType, g: G, monkeypatch: pytest.MonkeyPatch,
                                            broken: str) -> None:
    near(g, 'D3')
    Clock(mod, monkeypatch)
    monkeypatch.setattr(mod, broken, boom)
    post(mod, g, 'D3')
    assert len(g.named('D3', 'reading fault')) == 1 and not g.named('D3', 'reading late')
    assert g.state('D3')['reading']['used'] == WARN - 1_000


def test_the_saved_reading_does_not_outlive_a_compaction(g: G) -> None:
    warned(g, 'D4', HAND - 1_000)
    call(g, 'pre-compact', 'D4', trigger='auto')
    g.said('session-start', 'D4', source='compact')
    assert g.named('D4', 'session-start')[-1]['reading'] == HAND - 1_000, 'the log keeps the number it had'
    assert 'no reading yet' in g.cli('status', 'D4', sid='D4').stdout
    g.transcript.write_text('no reading here\n', 'utf-8')
    assert read(g, 'D4', big(g)) == '', "the boot's reads are not judged on the old context"


def test_a_resume_keeps_the_saved_reading(g: G) -> None:
    warned(g, 'D5', HAND - 1_000)
    g.said('session-start', 'D5', source='resume')
    assert g.state('D5')['reading']['used'] == HAND - 1_000
