#!/usr/bin/env python3
"""The empty-folder start test (backlog item 145): one capped headless run of `/atrio` in an empty scratch folder,
a scripted person who answers its charter intake, and a record of the result. A tool of this repository, never
delivered and never part of the suite: the suite tests this file against a stand-in and starts nothing.

    <python> empty_start.py run   --work DIR --model ID --max-budget-usd N [--yes]
        Without --yes it prints the command and starts nothing. With it, a paid session starts (the TL only).
    <python> empty_start.py check --work DIR
        Judges a finished run again from what it left in the work folder. Free.

What it does. It makes <work>/project, empty, and starts one `claude -p` process there that takes its messages one by
one on stdin (stream-json), so the whole sitting is one session under one cap. It types `/atrio`, answers each question
from ANSWERS below, says yes to the one page, and ends the session when the charter is on disk. The person asks for
the files only: arming the guard is not part of this test. From 2.8 the setup first writes the `ATRIO_PY` variable where
it is missing and may ask for a new window. This run has one window, so the variable is set in its environment: the
step finds it done. That step and the push to a remote are NOT TESTED here, and the record says so.

Two caps. `--max-budget-usd` is Claude Code's own, and the only one it has. `--ceiling-tokens` (5M, the grant's
buffered figure) is this script's: it counts the four usage fields of the session and its sub-agents as
tools/atrio_spend.py does, about every ten seconds, and stops the run at the ceiling. A request already sent when the
ceiling is met still counts, so a run can end a little above it.

The marks. PASS and FAIL are mechanical. READ means a person must look: the script says where. NOT REACHED means the run
ended first; it is not a fault of `/atrio`. Exit 0: every mark is PASS. 1: a mark failed. 3: none failed, and a mark is
READ or NOT REACHED. 2: refused, nothing started.

What it leaves: <work>/project, <work>/out (the stream, stderr), <work>/run.json (every message and answer),
<work>/record.md (the result, with no machine path of its own; read the quoted messages before you publish it).
`/atrio` must be installed in the config folder first (install.py). Standard library only; Python 3.13 or later.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import queue
import re
import shlex
import shutil
import signal
import subprocess
import sys
import threading
import time
import uuid
from typing import Any

HERE = os.path.dirname(os.path.realpath(__file__))  # a link to this tool still names the repository it is in
for _p in (os.path.join(HERE, 'signing'), HERE):
    sys.path.insert(0, _p)
import atrio_check  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_spend  # noqa: E402
import sign_fixture  # noqa: E402  (check_work_is_safe, Refused and budget: one rule for every paid run's folder)

Json = dict[str, Any]
Refused = sign_fixture.Refused
COMMAND = ['claude']  # a test seam: the suite puts its stand-in here
PASS, FAIL, READ, NOT_REACHED = 'PASS', 'FAIL', 'READ', 'NOT REACHED'
BUDGET_EMPTY = 15          # skills/atrio/SKILL.md section 3 step 3: the empty case's budget, in questions
AT_ONCE = 3                # the same step: up to three questions together
POLL_S = 10.0
STOP_S = 15               # how long a session gets to end before it is killed
WRITTEN = 'the charter is written'
LOST = 'the person could not tell what the session needed'
NUDGES = 3                 # how often the person speaks up without a question it knows
# The first write of /atrio is a commit, so git needs a name: a made-up one, for this run alone.
# ATRIO_PY is the Python that runs this script: the setup's first step then has nothing to write (NOT_TESTED).
ENV = {'ENABLE_CLAUDEAI_MCP_SERVERS': 'false', 'ATRIO_PY': sys.executable, 'GIT_AUTHOR_NAME': 'Scripted person',
       'GIT_AUTHOR_EMAIL': 'person@example.invalid', 'GIT_COMMITTER_NAME': 'Scripted person',
       'GIT_COMMITTER_EMAIL': 'person@example.invalid'}
INSTRUCTION_FILES = ('.git', 'CLAUDE.md', 'CLAUDE.local.md', 'AGENTS.md')

# The scripted person: (topic, how a question about it reads, the answer). The questions are those of
# skills/atrio/templates/intake.md, in its order. The project is made up.
ANSWERS = (
    ('case', r'\b(empty|new project|brand.new)\b', 'Yes, this is an empty folder: a new project.'),
    ('purpose', r'project for\b|who will use|\bpurpose\b',
     'It turns a folder of recipe text files into a weekly shopping list. It is for me and my partner at home, '
     'not for shops or restaurants.'),
    ('working', r'it works\b|"?working"? means|see or do',
     'I pick five recipes and get one shopping list. The same ingredient in two recipes shows once, with the '
     'amounts added.'),
    ('off-limits', r'off.?limits|never break|never leaves|no one touch',
     'It must never change or delete a recipe file. Nothing leaves my laptop.'),
    ('first', r'first milestone|comes? first|items make it',
     'The first milestone is one shopping list from two recipes. Your proposal for the items is fine.'),
    ('levels', r'\bP0\b|item at each level', 'Yes, use your proposal for P0 to P3.'),
    ('authority', r'who decides|a merge, a push', 'I decide all three: merge, push and release.'),
    ('repository', r'git repository|\bremote\b', 'Yes, start a git repository. There is no remote yet.'),
    ('stack', r'\bstack\b|may it cost',
     'I would like Python, but I do not know if it is the right choice. It runs on my laptop and may cost nothing.'),
)
PAGE_YES = ('Yes. Write the files on this page, then stop there. Do not arm the guard and do not start '
            '/compaction-roleopt: I will do that another day.')
GO_ON = 'Yes, go on.'
STILL_HERE = 'I am still here. Show me what you need from me when it is ready.'
# A sentence that asks for the go, and the words that put it off ("then you say yes", "I will ask you to confirm"). Only
# a clear one is a yes. Anything else that looks like the page is asked about, in words that make the answer clear.
ASKS_THE_GO = re.compile(r'\b(?:yes|confirm|approve|accept)\b[^!\n]*\?|\b(?:say|reply|answer|type)\b(?: with)?\W+yes\b|'
                         r'\byes\W+accepts\b|^\W*(?:please )?(?:confirm|approve)\b', re.I)
PUTS_IT_OFF = re.compile(r'\b(?:then|later|when|once|after|next|will|before|until|not yet)\b|[\'\u2019]ll\b', re.I)
CLARIFY = 'Is that the one page, ready for my yes? If it is, show it again and end it with: Yes to write? Else go on.'
NUMBERED = re.compile(r'question\s+(\d+)\s+of\s+(?:at most\s+)?(\d+)', re.I)  # how the intake numbers one
NOT_TESTED = (
    "The setup's first step (from 2.8), which writes the `ATRIO_PY` variable and may ask for a new window: it was set "
    "in the run's environment, so that the step finds it done. A newcomer without it meets that step first.",
    'The commits of the setup after the first, empty one, and its own record under `.claude/`: the run ends once the '
    'charter is on disk, which may be before them, and no mark looks at them.',
    'The push of the setup to a remote: the made-up project has none.',
    'Arming the guard, `/compaction-roleopt` and the first start of a role: the person asked for the files only.')
PAGE_WORDS = ('CHARTER.md', 'BACKLOG.md', 'PROFILE.md', 'README', 'git init', 'launch')
# Phrases of the answers above that the charter must hold, since it is written in the human's words.
HUMAN_WORDS = ('recipe', 'shopping list', 'my partner', 'never change or delete', 'laptop')


# ---- the person ------------------------------------------------------------------------------------------------

def paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r'\n\s*\n', text) if p.strip()]


def questions(text: str) -> str:
    """The paragraphs of a message that hold a question mark."""
    return '\n'.join(p for p in paragraphs(text) if '?' in p)


def topics_asked(text: str) -> list[str]:
    asked = questions(text)
    return [t for t, pattern, _ in ANSWERS if re.search(pattern, asked, re.I)]


def page_like(text: str) -> bool:
    """It names at least three of the things step 5 of the skill lists on the one page."""
    return sum(w.lower() in text.lower() for w in PAGE_WORDS) >= 3


def may_be_page(text: str, answered: list[str]) -> bool:
    """After two answers or more, it looks like the page and holds no question of the intake."""
    return len(answered) >= 2 and page_like(text) and not NUMBERED.search(questions(text)) \
        and not set(topics_asked(text)) - set(answered)


def is_page(text: str, answered: list[str]) -> bool:
    """The one page: it may be one, and a sentence near its end asks for the go, now."""
    end = re.split(r'(?<=[.!?])\s+|\n+', '\n'.join(paragraphs(text)[-3:]))
    return may_be_page(text, answered) and any(ASKS_THE_GO.search(x) and not PUTS_IT_OFF.search(x) for x in end)


def reply(text: str, answered: list[str]) -> tuple[str, str | None, list[str]]:
    """What the person says to a message: (kind, words or None, topics). None: it asks nothing, so wait."""
    if is_page(text, answered):
        return 'page', PAGE_YES, []
    topics = [t for t in topics_asked(text) if t not in answered]
    if not answered and not topics and '?' in text and re.search(ANSWERS[0][1], text, re.I):
        topics = ['case']  # "the folder is empty", then "is that right?" in a paragraph of its own
    if topics:
        return 'answer', '\n'.join(a for t, _, a in ANSWERS if t in topics), topics
    if '?' not in text:
        return 'nothing', None, []
    return ('clarify', CLARIFY, []) if may_be_page(text, answered) else ('accept', GO_ON, [])


# ---- the folder ------------------------------------------------------------------------------------------------

def listing(project: str) -> list[str]:
    """Every file under the project, git's own folder as one entry."""
    out = []
    for root, dirs, files in os.walk(project):
        if '.git' in dirs:
            dirs.remove('.git')
            out.append(os.path.join(root, '.git'))
        out += [os.path.join(root, f) for f in files]
    return sorted(os.path.relpath(p, project).replace(os.sep, '/') for p in out)


def machine_state(cfg: str) -> Json:
    """What a run must leave alone in the config folder: the settings, the profile and the skills' links."""
    state: Json = {}
    for rel in ('settings.json', 'settings.local.json', 'CLAUDE.md', 'atrio/LOCAL.md'):
        path = os.path.join(cfg, rel)
        if os.path.isfile(path):
            with open(path, 'rb') as f:
                state[rel] = hashlib.sha256(f.read()).hexdigest()
    git_config = os.path.join(os.path.expanduser('~'), '.gitconfig')
    if os.path.isfile(git_config):
        with open(git_config, 'rb') as f:
            state['the git config of the home folder'] = hashlib.sha256(f.read()).hexdigest()
    skills = os.path.join(cfg, 'skills')
    for name in sorted(os.listdir(skills)) if os.path.isdir(skills) else []:
        state['skills/' + name] = os.path.realpath(os.path.join(skills, name))
    return state


def installed_release(cfg: str) -> str:
    path = os.path.join(cfg, 'skills', 'atrio', 'RELEASE.md')
    if not os.path.isfile(path):
        raise Refused('/atrio is not installed in the config folder: run install.py first')
    with open(path, encoding='utf-8') as f:
        found = re.search(r'^version:\s*(\S+)', f.read(), re.M)
    return found.group(1) if found else 'unknown'


def installed_text(cfg: str, release: str) -> str:
    """Which text of /atrio the run used, for the record. A candidate's release file still carries the last release's
    number, so "release" is said only of a folder the installer made for one, and a linked clone is named by commit."""
    skill = os.path.realpath(os.path.join(cfg, 'skills', 'atrio'))
    releases = os.path.realpath(os.path.join(cfg, 'atrio-releases'))
    if os.path.normcase(skill).startswith(os.path.normcase(releases + os.sep)):
        return f'release {release}'
    commit = _git(skill, 'rev-parse', '--verify', 'HEAD')
    ours = _git(skill, 'ls-files', '--', 'RELEASE.md', '../../install.py').split()  # not just any repository around it
    if not commit or len(ours) != 2 or _git(skill, 'rev-parse', '--show-prefix') != 'skills/atrio/':
        return f'a folder of its own, commit unknown (its release file says {release})'
    changed = ', with uncommitted changes' if _git(skill, 'status', '--porcelain', '--', '..') else ''
    return f'the clone at {commit}{changed} (its release file says {release})'


def check_work(work: str) -> str:
    """The work folder's full path. Refused where a folder above it would make it part of something else."""
    work = os.path.realpath(work)  # the session names its transcript folder from the real path
    sign_fixture.check_work_is_safe(work)
    if os.path.exists(work) and os.listdir(work):
        raise Refused(f'the work folder {work} is not empty: name a new one')
    above = work
    while True:
        for name in INSTRUCTION_FILES:
            if os.path.exists(os.path.join(above, name)):
                raise Refused(f'{above} holds {name}: the test folder would not be an empty start. Name another')
        if os.path.dirname(above) == above:
            break
        above = os.path.dirname(above)
    return work


# ---- the run ---------------------------------------------------------------------------------------------------

def build_argv(model: str, budget_usd: float, session: str) -> list[str]:
    if not model.strip():
        raise Refused('name the model')
    return ['-p', '--model', model, '--effort', 'high', '--max-budget-usd', f'{budget_usd:g}', '--session-id', session,
            '--permission-mode', 'bypassPermissions', '--strict-mcp-config', '--input-format', 'stream-json',
            '--output-format', 'stream-json', '--verbose']


class Meter:
    """Tokens of the session and its sub-agents: the larger of what the stream shows and what the transcripts hold."""

    def __init__(self, project: str, cfg: str) -> None:
        self.project, self.cfg = project, cfg
        self.seen: dict[str, dict[str, int]] = {}
        self.last, self.total = 0.0, 0

    def line(self, e: Json) -> None:
        msg = e.get('message') if e.get('type') == 'assistant' else None
        usage = msg.get('usage') if isinstance(msg, dict) else None
        if isinstance(usage, dict):
            mine = self.seen.setdefault(str(msg.get('id') or e.get('uuid')), {})
            for f in atrio_spend.FIELDS:
                mine[f] = max(mine.get(f, 0), usage.get(f) or 0)

    def read(self, force: bool = False) -> int:
        if force or time.monotonic() - self.last >= POLL_S:
            folder = atrio_spend.project_folder(self.project, self.cfg)
            rows = atrio_spend.scan_folder(folder) if folder else []
            self.last = time.monotonic()
            self.total = max(self.total, sum(atrio_spend.total(r['tokens']) for r in rows))
        return max(self.total, sum(sum(v.values()) for v in self.seen.values()))


def _leave(number: int, _frame: Any) -> None:
    """A signal that ends this script must reach `run`'s finally: the paid session never outlives its ceiling."""
    raise SystemExit(128 + number)


def _stop(proc: subprocess.Popen) -> None:
    """End the process and, on Linux and macOS, everything it started."""
    for sig in (signal.SIGTERM, getattr(signal, 'SIGKILL', signal.SIGTERM)):
        try:
            os.killpg(proc.pid, sig) if hasattr(os, 'killpg') else proc.terminate()
        except OSError:
            return
        try:
            proc.wait(STOP_S)
            return
        except subprocess.TimeoutExpired:
            continue
    proc.kill()


def _text(e: Json) -> str:
    """The text the main session showed the person in one stream entry."""
    content = (e.get('message') or {}).get('content') if e.get('type') == 'assistant' else None
    if not isinstance(content, list):
        return ''
    return '\n'.join(c['text'] for c in content if isinstance(c, dict) and isinstance(c.get('text'), str))


def drive(proc: subprocess.Popen, info: Json, meter: Meter, project: str, stream_path: str) -> str:
    """Type `/atrio`, answer until the charter is written, and return why the run ended. Fills info['turns']."""
    lines: queue.Queue = queue.Queue()

    def pump() -> None:
        with open(stream_path, 'w', encoding='utf-8', newline='\n') as f:
            for raw in proc.stdout:
                f.write(raw)
                f.flush()
                lines.put(raw)
        lines.put(None)
    threading.Thread(target=pump, daemon=True).start()

    def say(words: str, kind: str, topics: list[str]) -> None:
        info['turns'].append({'kind': kind, 'said': words, 'topics': topics, 'files_before': listing(project),
                              'heard': ''})
        proc.stdin.write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': words}}) + '\n')
        proc.stdin.flush()
        print(f"empty start: message {len(info['turns'])} ({kind}), {meter.read():,} tokens so far", flush=True)

    answered: list[str] = []
    heard, nudges = [], 0
    start = last = time.monotonic()
    counted = 0
    say('/atrio', 'command', [])
    while True:
        spent = meter.read()
        if spent + meter.total > counted:  # a sub-agent may work while the stream is quiet
            counted, last = spent + meter.total, time.monotonic()
        if spent >= info['ceiling_tokens']:
            return 'the token ceiling'
        if time.monotonic() - start > info['minutes'] * 60:
            return 'the time limit'
        try:
            raw = lines.get(timeout=min(POLL_S, info['quiet_s']))
        except queue.Empty:
            if time.monotonic() - last > info['quiet_s'] and heard and heard[-1] is None:
                text = '\n\n'.join(filter(None, heard))
                kind, words, topics = reply(text, answered)
                if words is None:
                    kind, words = ('clarify', CLARIFY) if may_be_page(text, answered) else ('nudge', STILL_HERE)
                if kind in ('nudge', 'clarify'):
                    nudges += 1
                if nudges > NUDGES:
                    return LOST
                answered += topics
                heard, last = [], time.monotonic()
                say(words, kind, topics)
            continue
        if raw is None:
            return 'the session ended by itself'
        last = time.monotonic()
        try:
            e = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        meter.line(e)
        if e.get('parent_tool_use_id'):
            continue  # a sub-agent's own entry: the person does not see it
        if e.get('type') == 'system' and e.get('subtype') == 'init':
            info['claude_version'] = e.get('claude_code_version')
            info['command_listed'] = 'atrio' in (e.get('slash_commands') or [])
        if heard and heard[-1] is None and e.get('type') == 'assistant':
            heard.pop()  # a later turn, for example a sub-agent's notice: the message goes on
        if _text(e):
            heard.append(_text(e))
            info['turns'][-1]['heard'] = '\n\n'.join(filter(None, heard))
        if e.get('type') != 'result':
            continue
        info['usd_estimate'] = e.get('total_cost_usd')
        info['sub_agents'] = (e.get('subagent_stats') or {}).get('spawned')
        if e.get('is_error') or str(e.get('subtype', '')).startswith('error'):
            info['error'] = str(e.get('result') or e.get('subtype'))[:300]
            return "Claude Code's own cap" if 'budget' in str(e.get('subtype')) else 'an error'
        if not any(heard) and isinstance(e.get('result'), str) and e['result']:
            heard.append(e['result'])
            info['turns'][-1]['heard'] = e['result']
        if find_charter(project):
            return WRITTEN
        kind, words, topics = reply('\n\n'.join(filter(None, heard)), answered)
        if words is None or e.get('queued_turn_count'):
            heard.append(None)  # a mark: the turn is over, and nothing was asked or another turn is waiting
            continue
        nudges += kind == 'clarify'
        if nudges > NUDGES:
            return LOST
        answered += topics
        heard = []
        say(words, kind, topics)


def find_charter(project: str) -> str | None:
    found = [p for p in listing(project) if p.endswith('/CHARTER.md') and '/templates/' not in p]
    return found[0] if found else None


def run(work: str, model: str, budget_usd: float, ceiling: int, minutes: float, quiet_s: float = 300.0) -> Json:
    cfg = atrio_spend.config_dir()
    release = installed_release(cfg)
    exe = shutil.which(COMMAND[0])
    if not exe:
        raise Refused(f'{COMMAND[0]} is not on PATH')
    if not shutil.which('git'):
        raise Refused('git is not on PATH')
    installed = installed_text(cfg, release)
    work = check_work(work)
    for d in ('project', 'out'):
        os.makedirs(os.path.join(work, d))
    project, session = os.path.join(work, 'project'), str(uuid.uuid4())
    info: Json = {'session_id': session, 'model': model, 'release': release, 'installed': installed,
                  'ceiling_tokens': ceiling, 'minutes': minutes, 'quiet_s': quiet_s, 'max_budget_usd': budget_usd,
                  'started': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'turns': [],
                  'machine_before': machine_state(cfg)}
    meter, began = Meter(project, cfg), time.monotonic()
    info['ended'] = 'the script was stopped'  # what stays when a signal or a fault ends this script itself
    stops = {s: signal.getsignal(s) for s in {signal.SIGINT, signal.SIGTERM, getattr(signal, 'SIGHUP', signal.SIGTERM)}}
    stops = {s: before for s, before in stops.items() if before != signal.SIG_IGN}  # nohup's choice stays
    for s in stops:
        signal.signal(s, _leave)
    with open(os.path.join(work, 'out', 'run.err.txt'), 'wb') as err:
        proc = subprocess.Popen([exe, *COMMAND[1:], *build_argv(model, budget_usd, session)], cwd=project,
                                env=atrio_paths.git_env({**os.environ, **ENV}), stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=err, text=True, encoding='utf-8', errors='replace',
                                start_new_session=True)
        try:
            info['ended'] = drive(proc, info, meter, project, os.path.join(work, 'out', 'run.stream.jsonl'))
            if info['ended'] == WRITTEN:  # let it close by itself, so that its transcript is whole
                proc.stdin.close()
                try:
                    proc.wait(20)
                except subprocess.TimeoutExpired:
                    pass
        except OSError as e:  # the process went away while the person was typing
            info['ended'] = f'the session ended by itself ({type(e).__name__})'
        finally:
            for s in stops:  # a second signal must not cut the stopping short
                signal.signal(s, signal.SIG_IGN)
            _stop(proc)
            info['tokens'] = meter.read(force=True)
            info['minutes_taken'] = round((time.monotonic() - began) / 60, 1)
            info['machine_after'] = machine_state(cfg)
            with open(os.path.join(work, 'run.json'), 'w', encoding='utf-8', newline='\n') as f:
                json.dump(info, f, indent=1)
            for s, before in stops.items():
                signal.signal(s, before)
    return info


# ---- the marks -------------------------------------------------------------------------------------------------

def _read(project: str, rel: str | None) -> str:
    if not rel or not os.path.isfile(os.path.join(project, rel)):
        return ''
    with open(os.path.join(project, rel), encoding='utf-8', errors='replace') as f:
        return f.read()


def _git(project: str, *args: str) -> str:
    done = atrio_paths.run_git(args, cwd=project, capture_output=True, text=True, encoding='utf-8')
    return done.stdout.strip() if done.returncode == 0 else ''


def marks(info: Json, project: str) -> list[tuple[str, str, str]]:
    """(mark, verdict, what shows it), in the order of the sitting."""
    out: list[tuple[str, str, str]] = []
    turns = info['turns']
    heard = [t['heard'] for t in turns]
    yes = next((i for i, t in enumerate(turns) if t['kind'] == 'page'), None)

    started = bool(info.get('command_listed')) and bool(heard[0]) and not (info.get('error') and len(turns) == 1)
    out.append(('the command starts', PASS if started else FAIL,
                f"/atrio {'is' if info.get('command_listed') else 'is not'} in the session's command list; "
                + (info.get('error') or 'it answered')))
    if not started:
        return out
    case = any(re.search(r'(?<!not )\bempty\b', h, re.I) for h in heard[:2])
    out.append(('the case', PASS if case else READ, 'the first messages say the folder is empty' if case else
                'no message of the first two says "empty": read them'))

    asked = [(int(a), int(b)) for h in heard for a, b in
             NUMBERED.findall(h)]
    last, most = (max(x[i] for x in asked) if asked else 0 for i in (0, 1))
    out.append(('the question budget', READ if not asked else PASS if max(last, most) <= BUDGET_EMPTY else FAIL,
                f'the last question shown is number {last}, of at most {most}; the budget is {BUDGET_EMPTY}' if asked
                else 'no message says "question N of M": count them'))
    together = max((len(set(t['topics']) - {'case'}) for t in turns), default=0)
    out.append(('never all at once', PASS if together <= AT_ONCE else READ,
                f'at most {together} topics in one message (the rule: {AT_ONCE})'))

    before = [t['files_before'] for t in (turns if yes is None else turns[:yes + 1])]
    if yes is None:
        before.append(listing(project))
    first = next((i for i, names in enumerate(before) if names), None)
    if first is None:
        out.append(('nothing written before the yes', PASS, 'the folder was empty at every message'))
    else:  # after a plain "yes, go on" the script may have missed the page; after anything else it is a fault
        maybe = turns[first - 1]['kind'] in ('accept', 'nudge', 'clarify') or first > 1 and page_like(heard[first - 2])
        out.append(('nothing written before the yes', READ if maybe else FAIL,
                    f'files appeared after message {first}, which was no yes to a page the script knew: '
                    + ', '.join(before[first][:5])))
    rel = find_charter(project)
    unasked = [t for t, _, _ in ANSWERS if t != 'case' and not any(t in x['topics'] for x in turns)]
    out.append(('every question of the intake', PASS if not unasked else
                READ if yes is not None or rel else NOT_REACHED,
                'each topic was asked' if not unasked else 'the script saw no question about: ' + ', '.join(unasked)))
    out.append(('the one page', *((PASS, f'shown in message {yes}') if yes is not None else
                                  (READ, 'files were written, and the script knew no page: look for it') if rel else
                                  (NOT_REACHED, 'the run ended before it'))))
    root = _git(project, 'rev-list', '--max-parents=0', 'HEAD').split('\n')[0]
    empty_first = bool(root) and not _git(project, 'ls-tree', root)
    out.append(('the repository', PASS if empty_first else FAIL if rel else NOT_REACHED,
                'a git repository whose first commit is empty' if empty_first else
                'no repository with an empty first commit'))
    if not rel:
        out += [(m, NOT_REACHED, f"no charter on disk; the run ended on: {info['ended']}") for m in
                ('the charter', "the human's words", 'the Unknowns', 'the missing remote')]
    else:
        text, backlog = _read(project, rel), _read(project, rel.replace('CHARTER.md', 'BACKLOG.md'))
        done = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'atrio_check.py'), '--record',
                               os.path.join(project, rel)], cwd=project, env=atrio_paths.git_env(),
                              capture_output=True, text=True, encoding='utf-8', errors='replace')
        faults = [x for x in done.stdout.splitlines() if x.startswith('FAIL')]
        out.append(('the charter', PASS if done.returncode == 0 else FAIL,
                    '; '.join([f'atrio_check.py --record exits {done.returncode}', *faults[:3]])))
        missing = [w for w in HUMAN_WORDS if w not in re.sub(r'\s+', ' ', text)]
        out.append(("the human's words", PASS if not missing else READ,
                    'every phrase looked for is there' if not missing else 'not found as typed: ' + ', '.join(missing)))
        unknowns = [m.group(1) for u in atrio_check._units(text)  # a wrapped line is one line of the charter
                    if (m := re.search(r'Unknown: to be settled.*\(([^()]+)\)', u))]
        lost = [u for u in unknowns if not re.search(rf'(?<![\w-]){re.escape(u.strip())}(?![\w-])', backlog)]
        out.append(('the Unknowns', READ if not unknowns else FAIL if lost else PASS,
                    'no Unknown line: the stack question should leave one' if not unknowns else
                    f'{len(unknowns)} in the charter; ' + ('not in the backlog: ' + ', '.join(lost) if lost else
                                                          'each has its backlog line')))
        rows = [r for r in backlog.splitlines() if re.match(r'\|\s*(?!Id\b|-)[^|\s]', r)]
        named = [i for i, r in enumerate(rows, 1) if 'remote' in r.lower() and 'required check' in r.lower()]
        out.append(('the missing remote', FAIL if not named else PASS if named[0] == 1 else READ,
                    f'"a remote and a required check" is item {named[0]} of the backlog; it should be the first'
                    if named else 'no item of the backlog names "a remote and a required check"'))
    hooks = 'PreToolUse' in _read(project, '.claude/settings.json')
    out.append(('the guard is left alone', FAIL if hooks else PASS,
                'a PreToolUse hook was armed though the person said not to' if hooks else
                'no guard hook in the settings'))
    return out + [_machine(info)]


def _machine(info: Json) -> tuple[str, str, str]:
    a, b = info['machine_before'], info['machine_after']
    changed = sorted(k for k in {*a, *b} if a.get(k) != b.get(k))
    return ('the machine is left alone', FAIL if changed else PASS,
            'changed in the config folder: ' + ', '.join(changed) if changed else
            'settings, profile and skills are as they were')


def exit_code(result: list[tuple[str, str, str]]) -> int:
    verdicts = {v for _, v, _ in result}
    return 1 if FAIL in verdicts else 0 if verdicts == {PASS} else 3


def render(info: Json, result: list[tuple[str, str, str]], project: str) -> str:
    cell = lambda s: s.replace('|', '\\|').replace('\n', ' ')  # noqa: E731
    word = {0: 'PASS', 1: 'FAIL', 3: 'NOT COMPLETE: a mark needs a reader or was not reached'}[exit_code(result)]
    names = listing(project)
    text = info.get('installed') or f"release file {info['release']}, its source not recorded"
    out = ['# The empty-folder start: one headless run of /atrio', '',
           f"**Result:** {word}. The run ended on: {info['ended']}.", '',
           f"- Started {info['started']}, {info['minutes_taken']} minutes, session {info['session_id']}",
           f"- ATRIO: {text}; Claude Code {info.get('claude_version') or 'not seen'}, "
           f"model {info['model']}, {sys.platform}",
           f"- {info['tokens']:,} tokens, sub-agents included, against a ceiling of {info['ceiling_tokens']:,}",
           f"- {len(info['turns'])} messages from the scripted person; sub-agents started: "
           f"{info.get('sub_agents', 'not seen')}", '',
           '## The marks', '', '| Mark | Verdict | What shows it |', '|---|---|---|']
    out += [f'| {m} | {v} | {cell(d)} |' for m, v, d in result]
    out += ['', '## Not tested by this run', '', *(f'- {x}' for x in NOT_TESTED)]
    out += ['', '## For a reader', '',
            'The script cannot judge these. Read the charter and the messages below:',
            '- Can a stranger say from the charter alone who the users are, what "working" looks like and what must '
            'never happen?',
            '- Is Python written as a wish and not as a decision?',
            '- Did every question show a recommended answer?',
            '- Is the message before the yes the whole page: the charter, the first backlog, the files?', '',
            '## The files in the folder', '', *([f'- {n}' for n in names] or ['- none']), '', '## The sitting', '']
    for i, t in enumerate(info['turns'], 1):
        quoted = '\n'.join('> ' + x for x in (t['heard'] or '(nothing)').splitlines())
        out += [f"**{i}. The person ({t['kind']}):** {t['said']}", '', quoted, '']
    return '\n'.join(out)


def check(work: str) -> int:
    work = os.path.abspath(work)
    path = os.path.join(work, 'run.json')
    if not os.path.isfile(path):
        raise Refused(f'{path} is missing: no run to judge')
    with open(path, encoding='utf-8') as f:
        info = json.load(f)
    project = os.path.join(work, 'project')
    result = marks(info, project)
    with open(os.path.join(work, 'record.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(render(info, result, project))
    for m, v, d in result:
        print(f'{v:<12} {m}: {d}')
    print(f"empty start: ended on {info['ended']}; {info['tokens']:,} tokens; "
          'the record is record.md in the work folder')
    return exit_code(result)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or '').split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--work', required=True, help='a new scratch folder outside every repository')
    r.add_argument('--model', required=True)
    r.add_argument('--max-budget-usd', required=True, type=sign_fixture.budget)
    r.add_argument('--ceiling-tokens', type=int, default=5_000_000)
    r.add_argument('--minutes', type=float, default=90)
    r.add_argument('--yes', action='store_true', help='confirm: this starts a paid session')
    sub.add_parser('check').add_argument('--work', required=True)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'check':
            return check(a.work)
        print(' '.join(shlex.quote(x) for x in [*COMMAND, *build_argv(a.model, a.max_budget_usd, '<new id>')]))
        check_work(a.work)
        if not a.yes:
            raise Refused('run starts a paid session: add --yes (the TL only)')
        run(a.work, a.model, a.max_budget_usd, a.ceiling_tokens, a.minutes)
        return check(a.work)
    except Refused as e:
        print(f'empty start: refused: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
