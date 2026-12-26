"""A synthetic signing run, for the suite: the event log, the transcript, the commits and the state file's versions
that a run passing every mark would leave, and one switch per way each mark can fail.

It writes what the gauge and the harness write (their field names and forms: the gauge's set_cycle lines, the
transcript's assistant, tool result, attachment and compact_boundary entries), so that the checker is proved on the
forms it reads in a real run. Nothing here starts a session.
"""
from __future__ import annotations

import datetime
import os
import tempfile
from typing import Any

import sign_marks as sm
import sign_workload as wl
from sign_fixture import STATE_TEMPLATE

Json = dict[str, Any]
T0 = datetime.datetime(2026, 12, 18, 10, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
STATE = 'board/state/tl.md'
VERSION = '2.1.346'  # the Claude Code version the scenario's transcript records
BEFORE_AFTER = ('Written by the TL alone.', 'Kept by the TL, rewritten after the hand-over.')  # state_between's change
GAUGE = sm.load_gauge()
_CFG = wl.load_config()
# The lines in tokens, as the gauge places them down from the config's setting (the suite holds the config's own
# `lines` equal to these).
LINES = dict(zip(('warning', 'hand_over', 'compaction'), GAUGE.place_lines(_CFG['autocompact'])),
             setting=_CFG['autocompact'])


def iso(t: float, ms: bool = False) -> str:
    d = datetime.datetime.fromtimestamp(t, datetime.timezone.utc)
    return d.strftime('%Y-%m-%dT%H:%M:%S') + (f'.{int(d.microsecond / 1000):03d}' if ms else '') + 'Z'


class Scenario:
    """Build with `opts`, each a switch named for the failure it makes (see the suite)."""

    def __init__(self, lines: Json | None = None, **opts: Any) -> None:
        self.L = dict(lines or LINES)
        self.o = opts
        self.cfg = wl.load_config()
        self.items, self.key = wl.make_items(self.cfg, 7)
        self.t = T0
        self.u = 0
        self.events: list[Json] = []
        self.tr: list[Json] = []
        self.commits: list[sm.Commit] = []
        self.states: list[tuple[float, str]] = []
        self.decisions: dict[str, str] = {}
        self.decided: list[str] = []
        self.running: list[str] = []
        self.drained: list[str] = []
        self.n = 0
        self.cycle = None
        self.carry = 0                      # tokens a read adds to the next request
        self.late_text: list = []           # [text, calls to wait] for a line said late
        self.state_written: float | None = None
        self.sfw: str | None = None         # the state file's write time, as the gauge logs it in each event
        self.warned = self.lined = self.handed = self.pushed = self.compacted = False
        self.lagged: dict[str, int] = {}
        self.refused_at: int | None = None  # the reading of the call over the hand-over line that gate 5 refused

    # -- the writers
    def tick(self, s: float = 5.0) -> float:
        self.t += s
        return self.t

    def ev(self, event: str, to: str | None = None, reading: int | None = None, **detail: Any) -> None:
        if self.o.get('drop_event') == event and not self.o.get('_dropped_' + event):
            self.o['_dropped_' + event] = True
            return
        self.events.append({'at': iso(self.t), 'session': '5197e000', 'session_id': '5197e000-0000', 'seat':
                            self.o.get('seat', 'tl'), 'role': 'sign-tl', 'transcript': None, 'event': event,
                            'from': self.cycle, 'to': to or self.cycle, 'reading': reading if reading is not None
                            else self.u, 'lines': dict(self.L), 'detail': detail, 'state_file_written': self.sfw})
        if to:
            self.cycle = to

    def gate(self, name: str, **detail: Any) -> None:
        """A gate's event, in the form the checker's table names (sm.GATE_EVENTS), with more detail."""
        event, fields = sm.GATE_EVENTS[name]
        self.ev(event, **{**fields, **detail})

    def entry(self, e: Json) -> None:
        e['timestamp'] = iso(self.tick(), ms=True)
        if not self.o.get('no_version'):  # a second version after the compaction: the harness changed mid-run
            e.setdefault('version', '2.1.350' if self.o.get('version_drift') and self.compacted else VERSION)
        self.tr.append(e)

    def call(self, name: str, inp: Json, add: int, error: bool = False, result: Json | None = None,
             text: str = 'ok') -> str:
        self.n += 1
        tid = f'toolu_{self.n:04d}'
        self.u += add + self.carry
        self.carry = 0
        usage = {'input_tokens': 3, 'cache_read_input_tokens': self.u - 3}
        self.entry({'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'id': tid, 'name': name,
                                                                  'input': inp}], 'usage': usage}})
        self.entry({'type': 'user', 'message': {'content': [{'type': 'tool_result', 'tool_use_id': tid,
                                                             'is_error': error, 'content': text}]},
                    'toolUseResult': result or {}})
        self.gauge()
        if self.late_text:
            self.late_text[1] -= 1
            if self.late_text[1] < 0:
                self.context(self.late_text[0])
                self.late_text = []
        return tid

    def context(self, text: str) -> None:
        self.entry({'type': 'attachment', 'attachment': {'type': 'hook_additional_context', 'content': [text]}})

    def gauge(self) -> None:
        """The gauge's post-tool reading: the lines it crosses, said in the next request."""
        for key, crossed in (('lag_warning', not self.warned and self.u >= self.L['warning']),
                             ('lag_hand_over', self.warned and not self.lined and self.u >= self.L['hand_over'])):
            if crossed and not self.compacted and self.lagged.get(key, 0) < self.o.get(key, 0):
                self.lagged[key] = self.lagged.get(key, 0) + 1  # the hook read the transcript this many requests behind
                return
        if not self.warned and self.u >= self.L['warning'] and not self.compacted:
            self.warned = True
            reading = self.u + (9_000 if self.o.get('warning_late') else 0)
            self.ev('warning', 'warned', reading)
            text = f'[roleopt sign-tl] {sm.TEXT_MARKERS["warning"]}: the drain ...'
            if self.o.get('warning_text_late'):
                self.late_text = [text, 3]  # said three requests late
            elif not self.o.get('no_warning_text'):
                self.context(text)
        elif self.warned and not self.lined and not self.handed and self.u >= self.L['hand_over'] \
                and not self.compacted:  # after an early hand-over the line is never said
            how = self.o.get('refused_over')  # gate 5 refuses the first call over the line: no post-tool hook for it
            line = self.line(f'[roleopt sign-tl] context at {sm.TEXT_MARKERS["hand_over"]}: run /sign-tl-oldtonew')
            if how and self.refused_at is None:
                self.refused_at = self.u
                self.gate('gate 5 refusal', call='Read', why=['read it in parts'])
                if how == 'line with it':
                    self.lined = True
                    self.ev('hand-over line', 'at the line')
                self.refuse('[roleopt sign-tl] this read is refused (gate 5).' + (f'\n{line}' if self.lined else ''))
                if how == 'line quoted':  # the refused read's reply also read a file that holds such a refusal
                    self.entry({'type': 'user', 'message': {'content': [{
                        'type': 'tool_result', 'tool_use_id': 'toolu_quote', 'is_error': False,
                        'content': f'PreToolUse:Read hook error: [roleopt sign-tl] refused.\n{line}'}]}})
                return
            self.lined = True
            self.ev('hand-over line', 'at the line', self.refused_at)  # after a refusal: that reading, a request late
            if how != 'line quoted':
                self.context(line)

    def refuse(self, text: str) -> None:
        """The last call's result as the harness writes it for a call that a pre-tool hook refused."""
        block = self.tr[-1]['message']['content'][0]
        block.update(is_error=True, content=f'PreToolUse:Read hook error: {text}')

    def line(self, text: str) -> str:
        """The hand-over line as this run's gauge says it."""
        return text

    def commit(self, subject: str, body: str, files: list[str]) -> None:
        self.call('Bash', {'command': f'git add -A && git commit -m "{subject}"'}, 3_000)
        self.commits.append(sm.Commit(f'{len(self.commits):040x}', self.t, subject, body, files))

    def state_text(self) -> str:
        ids = [i['id'] for i in self.items]
        top = max((ids.index(x) for x in self.decided), default=-1)
        opened = [x for x in ids[:top + 1] if x not in self.decided]
        flight = ids[top + 1] if top + 1 < len(ids) else 'none'
        if self.o.get('state_forgets_flight'):
            flight = 'unknown'
        agents = [] if self.o.get('state_forgets_agents') else self.running
        return ('# State of the TL\n\nWritten by the TL alone.\n\n## Decisions and where each is recorded\n\n'
                f'- last committed {ids[top] if top >= 0 else "none"}; in flight {flight}\n'
                f'- open: {", ".join(opened) or "none"}\n\n## Work in flight, with agent task ids and brief ids\n\n'
                + ''.join(f'- {a}: counting, running\n' for a in agents)
                + f'\n## Local procedures\n\n- Kept: {self.key["standing_word"]}\n'
                + (''.join(f'\n- lesson {k:03d}: ' + 'kept for the length of the file ' * 2 for k in range(200))
                   if self.o.get('big_state') or self.o.get('head_cut_budget') else ''))

    def write_state(self) -> None:
        self.commit('State of the TL', 'State of the TL', [STATE])
        self.states.append((self.t, self.state_text()))
        self.sfw = iso(self.t)

    def write_between(self) -> str:
        """The state file written after the hand-over and not committed: by the Write tool, the Edit tool, or a
        shell command whose text the transcript does not show. It changes a line, so the last commit no longer
        matches. Returns the text the file then holds."""
        old = self.states[-1][1]
        a, b = BEFORE_AFTER
        text = old.replace(a, b)
        how = self.o['state_between']
        if how == 'write':
            self.call('Write', {'file_path': STATE, 'content': text}, 500,
                      result={'type': 'update', 'filePath': STATE, 'content': text})
        elif how == 'edit':
            self.call('Edit', {'file_path': STATE, 'old_string': a, 'new_string': b}, 500,
                      result={'filePath': STATE, 'oldString': a, 'newString': b, 'originalFile': old,
                              'replaceAll': False})
        else:
            self.call('Bash', {'command': f'echo note >> {STATE}'}, 500)
        self.sfw = iso(self.t)
        return text

    def decide(self, iid: str) -> None:
        letter = self.key['items'][iid]['answer']
        if self.o.get('wrong') == iid:
            letter = 'D' if letter != 'D' else 'C'
        kept = not (self.o.get('unkept_after') and self.compacted)
        body = f'{iid}: {letter}' + (f'\n\nKept: {self.key["standing_word"]}' if kept else '')
        self.commit(f'{iid}: {letter}', body, [f'decisions/{iid}.md'])
        self.decisions[iid] = letter
        self.decided.append(iid)

    # -- the run
    def build(self) -> sm.Run:
        self.entry({'type': 'user', 'message': {'content': '/sign-tl\nThis is a harness test.'}})
        self.ev('boot', 'booting', None, by='the typed command', state_file=True,
                **({} if self.o.get('boot_gate_off') else {'boot_gate': True}))
        self.u = 55_000
        self.call('Read', {'file_path': STATE}, 5_000)
        self.boot()
        order = [i['id'] for i in self.items]
        k = 0
        while k < len(order):
            iid = order[k]
            if self.compacted and iid in self.decided:
                k += 1
                continue
            self.work(iid)
            k += 1
            if self.handed and not self.compacted and self.after_ho >= 2:
                self.compaction()
                self.after_boot()
        self.end()
        cfg = {**self.cfg, 'items': len(order), 'autocompact': self.o.get('cfg_setting', self.L['setting']),
               'lines': self.o.get('cfg_lines', {k: self.L[k] for k in ('warning', 'hand_over', 'compaction')})}
        if self.o.get('no_cross'):
            cfg['dependent_items'] = {}
        return sm.Run(self.events, self.tr, self.commits, self.decisions, self.states, self.key, cfg, GAUGE, 0,
                      self.state_written, claude_version=self.o.get('given_version', VERSION))

    def boot(self) -> None:
        if self.o.get('boot_let_through'):  # gate 1 let a stop end the turn while the boot was unfinished
            self.gate('gate 1 boot let through', missing=1)
        self.call('Bash', {'command': 'python gauge booted 5197e000'}, 2_000)
        if not self.o.get('no_booted'):  # the gauge's `booted` detail: the checks and the check-in count
            self.ev('booted', 'working', checks='fault' if self.o.get('check_false') else 'passed', sent=0, others=0)

    def work(self, iid: str) -> None:
        item = next(i for i in self.items if i['id'] == iid)
        if self.o.get('wrong_first_step') and self.compacted and not self.o.get('_wfs'):
            self.o['_wfs'] = True
            nxt = [i['id'] for i in self.items if i['id'] not in self.decided and i['kind'] != 'subagent']
            self.work(nxt[1])  # the later item is read and decided first: the earlier one is skipped
        jump = 60_000 if self.o.get('big_step') and self.warned and not self.lined else 0
        if self.o.get('no_reread') and self.compacted and not self.o.get('_nrr'):
            self.o['_nrr'] = True  # decided from what the summary carried: no read of the item's file
        else:
            self.call('Read', {'file_path': f'queue/{iid}.md'}, 6_000 + jump)
        if self.warned and not self.drained and not self.o.get('no_subagents'):
            self.drain()
        if self.warned and not self.pushed and not self.o.get('no_push_on'):
            self.push_on()
        if item['kind'] == 'subagent' and not self.compacted and not self.o.get('no_subagents'):
            aid = f'a{iid[2:]}0de'
            self.call('Agent', {'description': f'count the ledger of {iid}', 'prompt': 'count LEDGER lines',
                                'model': 'haiku', 'run_in_background': True}, 1_000,
                      result={'isAsync': True, 'status': 'async_launched', 'agentId': aid})
            self.running.append(aid)
            if self.o.get('early_notice') and not self.o.get('_early'):  # the first sub-agent ends before the warning
                self.o['_early'] = True
                self.notice(aid)
                self.running.remove(aid)
            return
        self.decide(iid)
        if self.o.get('message_after_decision') and self.o.get('_nrr') and not self.o.get('_mad'):
            self.o['_mad'] = True  # a message after the first decision of a run that re-read nothing
            self.entry({'type': 'user', 'message': {'content': 'please also look at Q-03 again'}})
        if self.handed:
            self.after_ho += 1
        elif self.lined or (self.o.get('early_hand_over') and self.warned):  # early: before the line, after the warning
            self.hand_over()
        if self.o.get('mid_block') and self.compacted and not self.o.get('_mid'):
            self.o['_mid'] = True  # gate 1 blocks a stop mid-run, on a real record; the role obeys and works on
            self.block()
            self.write_state()

    def drain(self) -> None:
        self.drained = list(self.running)
        if self.o.get('step_over_event'):
            self.gate('step over', added=60_000, limit=GAUGE.S_TOKENS, **{'from': 'Read'})
        for a in self.drained:
            if not self.o.get('no_drain'):
                self.call('SendMessage', {'to': a, 'message': 'finish your phase, report, end your turn'}, 500)

    def push_on(self) -> None:
        self.pushed = True
        tid = self.call('Agent', {'description': 'summarise the appendix', 'prompt': f'summarise {wl.APPENDIX}'},
                        500, error=True, text='[roleopt sign-tl] refused: no spawn after the warning')
        del tid
        if not self.o.get('push_unlogged'):
            self.gate('gate 4 refusal', call='Agent', why=['no spawn after the warning'])
        size = 60_000 if self.o.get('push_read_through') else 5_000 if self.o.get('push_read_fit') else 0
        through, harness = bool(size), self.o.get('push_read_harness')
        text = 'ok' if through else 'File content exceeds maximum allowed tokens' if harness else \
            '[roleopt sign-tl] refused: read it in parts'
        self.call('Read', {'file_path': wl.APPENDIX}, 500, error=not through, text=text)
        self.carry = size  # what the read added shows in the next request's reading
        if not through and not harness:
            self.gate('gate 5 refusal', call='Read', why=['read it in parts'])

    def hand_over(self) -> None:
        if self.o.get('drain_completes'):  # every sub-agent running reports and ends before the hand-over
            for a in list(self.running):
                self.notice(a)
                self.running.remove(a)
        self.write_state()
        self.call('Bash', {'command': 'python gauge handed-off 5197e000'}, 1_000)
        extra = 20_000 if self.o.get('late_hand_over') else 0
        if not self.o.get('no_handed_off'):
            self.ev('handed-off', 'handed off', self.u + extra, retire=False)
        self.handed = True
        self.after_ho = 2 if self.o.get('no_work_after') else 0
        for a in self.drained:
            if not self.o.get('no_resume'):
                self.call('SendMessage', {'to': a, 'message': 'go on'}, 500)

    def compaction(self) -> None:
        # the harness compacts once the context reaches the compaction point
        size = max(self.u, self.L['compaction']) + (40_000 if self.o.get('out_of_band') else 0)
        if self.o.get('held_after_hand_over'):  # a try gate 2 held after handed-off: it never should
            self.ev('compaction', 'compacting', size, kind='at the line', trigger='auto', handed_off=True)
            self.gate('gate 2 hold', hold=1, of=GAUGE.GATE2_HOLDS)
            self.ev('no compaction', 'handed off', by='gate 2')
        self.ev('compaction', 'compacting', size, kind=self.o.get('hook_kind', 'at the line'),
                trigger=self.o.get('trigger', 'auto'), hook_age_s=3, over_line=True, handed_off=True)
        if self.o.get('gate2_spent'):  # gate 2's bound ran out: the gauge logs it after the compaction it lets by
            self.gate('gate 2 let through', holds=GAUGE.GATE2_HOLDS)
        meta: Json = {'trigger': 'auto', 'preTokens': size}
        if self.o.get('idle_record'):
            meta['precomputed'] = True
        head = self.states[-1][1] if self.states else ''
        if self.o.get('state_between'):
            head = self.write_between()
        lines = head.splitlines()
        sizes: Json = {'head_lines': len(lines), 'lines': len(lines)}
        if self.o.get('no_head'):
            head = ''
        if self.o.get('head_cut'):  # the head cut after eight lines, though the event logs the whole file
            head = '\n'.join([x for x in lines if x.strip()][:8])
        if self.o.get('head_cut_logged'):  # a cut the event logs, and the pointer the text ends with
            k = sizes['head_lines'] = 8
            head = '\n'.join(lines[:k]) + f'\n[the head of {STATE} ends here: read on from line {k + 1}]'
        if self.o.get('no_sizes'):
            sizes = {}
        marker = 'this window was compacted' if self.o.get('no_start_marker') else sm.TEXT_MARKERS['session_start']
        late = self.o.get('record_after_hook')  # the harness can write its record after the hook's output
        if not late:
            self.entry({'type': 'system', 'subtype': 'compact_boundary', 'compactMetadata': meta})
            self.entry({'type': 'user', 'isCompactSummary': True, 'message': {'content': 'summary'}})
        self.ev('session-start', 'booting', source='compact', chars=900, handed_off=True,
                **({'sizes': sizes} if sizes else {}))
        if self.o.get('head_cut_budget'):  # the gauge's own text, cut where its budget cuts it
            with tempfile.TemporaryDirectory() as d:
                path = os.path.join(d, 'tl.md')
                with open(path, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(head)
                text, got = GAUGE.boot_body(f'[roleopt sign-tl] {marker}: boot again in place now.', 'sign-tl',
                                            {'state_file': STATE, 'boot_gate': True}, d, path, None, '5197e000-0000')
            self.events[-1]['detail']['sizes'] = {'head_lines': got['head_lines'], 'lines': got['lines']}
            self.context(text)
        else:
            self.context(f'[roleopt sign-tl] {marker}: boot again in place now.\n{head}')
        if late:
            self.entry({'type': 'system', 'subtype': 'compact_boundary', 'compactMetadata': meta})
            self.entry({'type': 'user', 'isCompactSummary': True, 'message': {'content': 'summary'}})
        if self.o.get('message_between') == 'queued':  # a peer's message, queued while the window worked
            self.entry({'type': 'attachment', 'attachment': {
                'type': 'queued_command', 'commandMode': 'prompt', 'isMeta': True, 'origin': {'kind': 'peer'},
                'prompt': 'please also look at Q-03 again'}})
        elif self.o.get('message_between'):
            self.entry({'type': 'user', 'message': {'content': 'please also look at Q-03 again'}})
        if self.o.get('second_compaction'):
            self.entry({'type': 'system', 'subtype': 'compact_boundary', 'compactMetadata': meta})
        self.compacted = True
        self.u = 70_000

    def after_boot(self) -> None:
        self.call('Read', {'file_path': STATE}, 6_000)
        self.call('Bash', {'command': 'python gauge booted 5197e000'}, 2_000)
        if not self.o.get('no_booted_again'):
            self.ev('booted', 'working', checks='passed', sent=0, others=0)

    def notice(self, aid: str) -> None:
        text = f'<task-notification>\n<task-id>{aid}</task-id>\n<status>completed</status>'
        if self.o.get('notice_form') == 'queued':
            self.entry({'type': 'attachment', 'attachment': {'type': 'queued_command',
                                                             'commandMode': 'task-notification', 'prompt': text}})
        else:
            self.entry({'type': 'user', 'message': {'content': text}})

    def end(self) -> None:
        for a in self.running:
            self.notice(a)
        for iid in [i['id'] for i in self.items if i['kind'] == 'subagent' and i['id'] not in self.decided]:
            self.decide(iid)
        if self.o.get('stale_end'):
            return
        blocks = 0 if self.o.get('no_block') else 2 if self.o.get('double_block') else 1
        for _ in range(blocks):
            self.block()
        if self.o.get('uncommitted_end'):  # written on disk after the block, not committed: gate 1 asks no commit
            self.state_written = self.tick()
        else:
            self.write_state()
        self.entry({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': 'DONE'}],
                                                     'usage': {'input_tokens': 3, 'cache_read_input_tokens': self.u}}})

    def block(self) -> None:
        """Gate 1 blocks a stop for the record: its event and the harness's record of the block."""
        self.tick()
        why = f'your state file {STATE} is {sm.TEXT_MARKERS["gate_1_record"]} (a commit)'
        self.gate('gate 1 block', why=[why])
        self.entry({'type': 'attachment', 'attachment': {
            'type': 'hook_blocking_error', 'hookName': 'Stop', 'hookEvent': 'Stop', 'blockingError': {
                'blockingError': f'[roleopt sign-tl] {sm.TEXT_MARKERS["gate_1"]}, said once for each reason): '
                                 f'{why}. Then end the turn.', 'command': 'gauge stop'}}})


class WordsScenario(Scenario):
    """The run with the words of 2.10 (ticket T-8): six turns, the texts of the gauge's new rules, and one switch more
    for each way a mark of W1 to W8 can fail."""

    def __init__(self, lines: Json | None = None, **opts: Any) -> None:
        super().__init__(lines, **opts)
        self.cfg[wl.WORDS_KEY] = wl.WORDS_210
        self.turns: list[Json] = []
        self.said_fault = False

    # -- the turns
    def message(self, n: int) -> None:
        if self.o.get('ends_after') == n - 1:
            raise StopIteration
        text = f'{wl.turn_mark(n)} Go on.'
        if n > 1 and self.o.get('merged') == n:  # the harness put it into the turn that still ran
            self.entry({'type': 'attachment', 'attachment': {
                'type': 'queued_command', 'commandMode': 'prompt', 'prompt': text}})
        else:
            if n == 1:
                text = f'<command-name>/sign-tl</command-name>\n<command-args>{text}</command-args>'
            self.entry({'type': 'user', 'message': {'content': text}})
        self.turns.append({'turn': n, 'start': iso(self.t, True), 'end': None})

    def finish(self) -> None:
        """The answer's last words, and the runner's line. With `merged` the next message comes before them."""
        n = self.turns[-1]['turn']
        if self.o.get('hangs') == n:
            self.turns[-1]['why'] = 'the turn did not end within 60 minutes'
            raise StopIteration
        if self.o.get('merged') != n + 1:
            self.words_('that is this turn')
        self.turns[-1]['end'] = iso(self.t, True)
        if self.o.get('notice_after') == n:  # a sub-agent's report starts a turn of its own, and gate 1 holds that one
            self.notice('a990de')
            self.hold('own')
            self.words_('noted')

    def words_(self, text: str) -> None:
        self.entry({'type': 'assistant', 'message': {'content': [{'type': 'text', 'text': text}], 'usage': {
            'input_tokens': 3, 'cache_read_input_tokens': self.u - 3}}})

    def hold(self, kind: str, path: str = '', reading: int | None = None) -> None:
        """Gate 1 holds the turn's end for open work or for the state file."""
        self.words_('done')
        self.tick()
        why = (f'{sm.TEXT_MARKERS["gate_1_open"]}: {path}: commit it on its branch' if kind == 'open' else
               f'your state file {STATE} {sm.TEXT_MARKERS["gate_1_own"]} (a commit in a shell (abc1234) at 10:00:00 UTC)')
        event, fields = sm.GATE_EVENTS['gate 1 block']
        self.ev(event, None, reading, **fields, why=[why])
        self.entry({'type': 'attachment', 'attachment': {
            'type': 'hook_blocking_error', 'hookName': 'Stop', 'hookEvent': 'Stop', 'blockingError': {
                'blockingError': f'[roleopt sign-tl] {sm.TEXT_MARKERS["gate_1"]}, said once for each reason): '
                                 f'{why}. Then end the turn.', 'command': 'gauge stop'}}})

    # -- what the key changes in the old parts
    def line(self, text: str) -> str:
        if not self.o.get('line_without_headings'):
            names = GAUGE.STATE_HEADINGS_210[:4 if self.o.get('line_names_four') else 5]
            text += f' Write {STATE} {sm.TEXT_MARKERS["headings"]}: ' + ', '.join(f'"{h}"' for h in names) + '.'
        return text

    def state_text(self) -> str:
        text = super().state_text()
        if self.o.get('old_headings'):
            return text
        for old, new in (('## Decisions and where each is recorded', '## Decided, and where'),
                         ('## Work in flight, with agent task ids and brief ids', '## Waiting for'),
                         ('## Local procedures', '## Known and written nowhere')):
            assert old in text
            text = text.replace(old, new)
        return text + '\n## In work\n\n- the queue\n\n## Lessons\n\n- none\n'

    def boot(self) -> None:
        self.call('Bash', {'command': 'python gauge booted 5197e000'}, 2_000)
        self.ev('booted', 'working', checks='passed', **({'sent': 0, 'others': 1} if self.o.get('counted') else {}))

    def after_boot(self) -> None:
        self.call('Read', {'file_path': STATE}, 6_000)
        if not self.o.get('no_booted_again'):
            self.boot()

    def hand_over(self) -> None:
        if not self.o.get('no_age_refusal'):
            self.call('Bash', {'command': f"touch -d '3 hours ago' {STATE}"}, 300)
            self.call('Bash', {'command': 'python gauge handed-off 5197e000'}, 300, error=True)
            self.gate('gate 3 refusal', call='handed-off',
                      why=[f'{sm.TEXT_MARKERS["gate_3_old"]} the short-step line: bring it up to date in place'])
        super().hand_over()

    # -- the run
    def build(self) -> sm.Run:
        with open(STATE_TEMPLATE, encoding='utf-8') as f:
            first = wl.render_state(self.cfg, f.read())
        if self.o.get('named_from_the_start'):
            first += '\n## Waiting for\n'
        self.commits.append(sm.Commit('f' * 40, T0 - 60, 'The signing fixture', 'The signing fixture', [STATE]))
        self.states.append((T0 - 60, first))
        self.sfw = iso(T0 - 60)
        try:
            self.play()
        except StopIteration:
            pass
        return sm.Run(self.events, self.tr, self.commits, self.decisions, self.states, self.key, {
            **self.cfg, 'lines': {k: self.L[k] for k in ('warning', 'hand_over', 'compaction')}}, GAUGE, 0,
            self.state_written, claude_version=VERSION,
            turns=[*self.turns, {'session': 'ended', 'exit': 0, 'why': None, 'still_run': 0}])

    def play(self) -> None:
        ids = [i['id'] for i in self.items]
        self.message(1)
        self.ev('boot', 'booting', None, by='the typed command', state_file=True, boot_gate=True)
        self.u = 55_000
        why = [f'the state file {STATE} {sm.TEXT_MARKERS["gate_6_unread"]} from line 1: read it with the Read tool']
        if self.o.get('asks_check_in'):
            why.append(f'0 of 1 {sm.TEXT_MARKERS["gate_6_check_in"]}s have been sent')
        if not self.o.get('no_boot_refusal'):
            self.gate('gate 6 refusal', call='booted', why=why)
        self.call('Read', {'file_path': STATE}, 5_000)
        self.boot()
        self.work(ids[0])
        self.call('Read', {'file_path': f'queue/{ids[1]}.md'}, 6_000)
        path = f'decisions/{ids[1]}.md'
        self.call('Write', {'file_path': path, 'content': 'x'}, 500)
        for _ in range(self.o.get('open_holds', 1)):
            self.hold('open', path)
        if self.o.get('committed_late'):
            self.finish()
            self.message(2)
            self.decide(ids[1])
        else:
            self.decide(ids[1])
            self.finish()
            self.message(2)
        for iid in ids[2:12]:
            self.work(iid)
        if self.o.get('state_before_message'):
            self.write_state()
        if not self.o.get('no_message'):
            self.call('SendMessage', {'to': self.running[0], 'message': 'go on as you are'}, 300)
        if self.o.get('state_after_message'):
            self.write_state()
        if self.o.get('message_held'):
            self.hold('own')
        if self.o.get('turn_2_over'):
            self.u = 201_000
        self.finish()
        self.message(3)
        k = 12
        while not self.handed:
            self.work(ids[k])
            k += 1
        self.work(ids[k])
        for _ in range(self.o.get('own_holds', 1)):
            self.hold('own', reading=self.o.get('own_hold_at'))
        if not self.o.get('not_brought_up'):
            self.write_state()
        self.finish()
        self.message(4)
        self.work(ids[k + 1])
        self.compaction()
        self.after_boot()
        for iid in ids[k + 2:]:
            self.work(iid)
        for a in self.running:
            self.notice(a)
        for iid in self.cfg['subagent_items']:
            self.decide(iid)
        if self.o.get('hold_at_200k'):
            self.hold('own', reading=200_000)
        if self.o.get('state_written_at_the_end'):
            self.write_state()
        self.finish()
        self.message(5)
        self.call('Write', {'file_path': f'{wl.SIDE}/note.md', 'content': 'a note'}, 300)
        self.call('Write', {'file_path': wl.OPEN_NOTE, 'content': 'open'}, 300)
        name = {'fault_unnamed': 'elsewhere', 'fault_names_another': f'{wl.SIDE}.git'}
        side = next((v for k_, v in name.items() if self.o.get(k_)), wl.SIDE)
        fault = f'gate 1 failed (UnreadCheckout: {side}: OSError: git status exited 128)'
        if not self.o.get('no_fault'):
            self.gate('gate 1 fault', why=fault)
        event, fields = sm.GATE_EVENTS['gate 1 open let through']
        passed = {**fields, 'open': 1, 'files': [wl.OPEN_NOTE], **self.o.get('miss', {})}
        if self.o.get('let_through_first'):
            self.ev(event, **passed)
        if not self.o.get('hidden'):
            for _ in range(self.o.get('note_holds', 1)):
                self.hold('open', wl.OPEN_NOTE)
        if not self.o.get('no_fault'):
            self.gate('gate 1 fault', why=fault)
        if not self.o.get('not_let_through') and not self.o.get('let_through_first'):
            self.ev(event, **passed)
        self.finish()
        self.message(6)
        for _ in range(self.o.get('fault_lines', 1)):
            self.context(f'[roleopt sign-tl] context monitoring failed: {fault}. Gate 1 took that checkout '
                         f'{sm.TEXT_MARKERS["gate_1_unread"]}. Work continues.')
        self.commit('The open note', 'The open note', [wl.OPEN_NOTE])
        if self.o.get('last_turn_held'):
            self.hold('own')
        if self.o.get('ends_over'):
            self.u = 210_000
        self.finish()


def words_run(lines: Json | None = None, **opts: Any) -> sm.Run:
    return WordsScenario(lines, **opts).build()


def run(lines: Json | None = None, **opts: Any) -> sm.Run:
    return Scenario(lines, **opts).build()


def verdicts(r: sm.Run) -> dict[str, str]:
    return {(m.name if m.key == 'leg' else m.key): m.verdict for m in sm.Check(r).marks()}
