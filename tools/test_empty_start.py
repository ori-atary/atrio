"""The empty-folder start test's own test (backlog item 115's rule holds here too: the suite never starts a session).

A stand-in for Claude Code plays `/atrio` by the skill's text: it speaks the stream-json forms seen from Claude Code
2.1.353, asks in the intake's words, and on the yes writes the files with the real atrio_adopt.py. One switch per way
a run can go wrong. What the stand-in cannot show is how a model words its questions: only a live run shows that.
"""
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
SKILL = TOOLS.parent / 'skills' / 'atrio'
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'signing'))
import empty_start as es  # noqa: E402
import scratch_dir  # noqa: E402

pytestmark = pytest.mark.skipif(shutil.which('git') is None, reason='git is not installed')

STAND_IN = r'''
import json, os, re, signal, subprocess, sys, time
SKILL, MODE = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(SKILL, 'tools'))
import atrio_paths
n = 0
def put(o): print(json.dumps(o), flush=True)
def turn(text, tokens=1000, spawned=0, **more):
    global n
    n += 1
    put({'type': 'assistant', 'parent_tool_use_id': None, 'message': {'id': 'm%d' % n, 'usage':
        {'input_tokens': 10, 'cache_read_input_tokens': tokens}, 'content': [{'type': 'text', 'text': text}]}})
    put(dict({'type': 'result', 'subtype': 'success', 'is_error': False, 'result': text, 'total_cost_usd': 0.1,
              'queued_turn_count': 0, 'subagent_stats': {'spawned': spawned}}, **more))
def hear():
    line = sys.stdin.readline()
    if not line: sys.exit(0)
    return json.loads(line)['message']['content']
def git(*a): atrio_paths.run_git(['-c', 'user.name=t', '-c', 'user.email=t@example.invalid', *a], check=True,
                                 capture_output=True)
put({'type': 'system', 'subtype': 'init', 'slash_commands': [] if MODE == 'no-command' else ['atrio'],
     'claude_code_version': '0.0.0'})
assert hear() == '/atrio'
if MODE == 'signed-out':
    turn('Not logged in', is_error=True); hear()
py = os.environ.get('ATRIO_PY')  # 2.8's first step: where the variable is missing, write it and ask for a new window
if not py or subprocess.run([py, '-c', 'print(1)'], capture_output=True, text=True).stdout.strip() != '1':
    os.makedirs('.claude')
    open('.claude/settings.local.json', 'w').write('{"env": {"ATRIO_PY": "x"}}')
    turn('I wrote ATRIO_PY. Close this window and type /atrio in a new one.'); hear()
turn('This looks like an empty folder, so a new project.\n\nQuestion 1 of at most 15: is that right?')
hear()
if MODE == 'early':
    open('notes.md', 'w').write('x')
if MODE == 'costly':
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    turn('Thinking', tokens=9000000); time.sleep(60)
if MODE == 'usd':
    turn('', subtype='error_max_budget_usd', is_error=True); hear()
if MODE == 'silent':
    while True: turn('I am drafting the files.'); hear()
turn('Question 2 of at most 15. **Purpose and users.** What is this project for, and who will use it?\n\n'
     'Recommended: none, the folder is empty.')
said = [hear()]
turn('Question 3 of at most 15: what are two to four things a user could see or do that would tell you it works?\n\n'
     'Question 4 of at most 15: what must never break? Which data never leaves?\n\n'
     'Question 5 of at most 15: what is the first milestone, and which items make it?')
said.append(hear())
if MODE == 'notice':
    turn('The drafts are back from the sub-agent.')
turn('Question 6 of at most %d: what puts an item at each level, P0 to P3?\n\n' % (22 if MODE == 'over' else 15) +
     'Question 7 of at most 15: who decides a merge, a push and a release?\n\n'
     'Question 8 of at most 15: shall I start a git repository, and where will the remote be?')
said.append(hear())
if MODE != 'no-stack':
  turn('Question 9 of at most 15: which stack do you wish for, where will it run, and what may it cost?')
  said.append(hear())
if MODE == 'drafting':  # a statement that names the files, then a long quiet while a sub-agent works
    turn('The drafter writes PROFILE.md and BACKLOG.md, and a reviewer reads the draft CHARTER.md. The page is next.')
    from pathlib import Path
    d = Path(os.environ['CLAUDE_CONFIG_DIR'], 'projects', re.sub('[^A-Za-z0-9]', '-', os.getcwd()), 's', 'subagents')
    d.mkdir(parents=True)
    for i in range(12):
        with open(d / 'agent-1.jsonl', 'a') as f:
            f.write(json.dumps({'message': {'id': 'a%d' % i, 'usage': {'input_tokens': 100}}}) + '\n')
        time.sleep(0.25)
if MODE == 'bare-result':
    turn('A note.')
    for _ in 'ab':
        put({'type': 'result', 'subtype': 'success', 'is_error': False, 'result': ''})
page = 'The files: git init, board/CHARTER.md, board/BACKLOG.md, .claude/atrio/PROFILE.md, README.md. Yes to write?'
if MODE == 'unclear':
    page = page.replace('Yes to write?', 'All of it stands ready.')
if MODE == 'odd-page':
    page = 'I will now make everything we discussed. Yes to write?'
turn(page)
if MODE == 'unclear':
    assert 'end it with: Yes to write?' in hear()
    turn('git init, board/CHARTER.md, board/BACKLOG.md, README.md\n\nYes to write?')
hear()
git('init', '-q')
git('commit', '-q', '--allow-empty', '-m', 'Start')
subprocess.run([sys.executable, '-I', os.path.join(SKILL, 'atrio_adopt.py'), 'board'], check=True, capture_output=True)
text = open(os.path.join(SKILL, 'templates', 'charter.md'), encoding='utf-8').read()
answers = [x for s in said for x in s.splitlines()]
line = lambda word: '- %s (the CEO\'s words)' % next(x for x in answers if word in x)
unknown = '- Unknown: to be settled by the Architect, by the first\n  milestone (B-2)'
fill = {'What it is': line('recipe text files'), 'For whom': line('my partner'),
        'What "working" means': line('five recipes'), 'Off-limits': line('never change or delete'),
        'What comes first': line('first milestone'), 'People': "- The CEO alone (the CEO's words)",
        'Unknowns': unknown, 'Changes': '- None yet.'}
head = ('# Charter: the shopping list\n\nConfirmed on 2026-12-23 in the record .claude/atrio_record.md. It '
        "changes only on the CEO's recorded word.\n\n")
if MODE == 'bad-charter':
    fill['For whom'] = '- Everyone'
open('board/CHARTER.md', 'w', encoding='utf-8').write(
    head + '\n\n'.join('## %s\n\n%s' % kv for kv in fill.items()) + '\n')
with open('board/BACKLOG.md', 'a', encoding='utf-8') as f:
    rows = ['| B-1 | A remote and a required check |\n',
            '| B-2%s | Choose the stack |\n' % ('0' if MODE == 'lost' else '')]
    f.write(''.join(rows[::-1] if MODE == 'late-remote' else rows))
if MODE == 'armed':
    os.makedirs('.claude', exist_ok=True)
    open('.claude/settings.json', 'w').write('{"hooks": {"PreToolUse": []}}')
if MODE == 'machine':
    open(os.path.join(os.environ['CLAUDE_CONFIG_DIR'], 'settings.json'), 'w').write('{}')
turn('Written. Close this window.', spawned=2)
hear()
'''


@pytest.fixture
def place(tmp_path, monkeypatch):
    """A config folder with the skill in it, and a base for work folders that the tool accepts."""
    cfg = tmp_path / 'cfg'
    (cfg / 'skills' / 'atrio').mkdir(parents=True)
    shutil.copy(SKILL / 'RELEASE.md', cfg / 'skills' / 'atrio')
    monkeypatch.setenv('CLAUDE_CONFIG_DIR', str(cfg))
    base = scratch_dir.scratch_folder('empty-start-')
    if base is None:
        pytest.skip("no scratch folder outside this repository's parent folder")
    script = tmp_path / 'stand_in.py'
    script.write_text(STAND_IN, encoding='utf-8')
    monkeypatch.setattr(es, 'POLL_S', 0.1)
    monkeypatch.setattr(es, 'STOP_S', 1)
    yield lambda mode: monkeypatch.setattr(es, 'COMMAND', [sys.executable, str(script), str(SKILL), mode]) \
        or os.path.join(base, mode)
    shutil.rmtree(base, ignore_errors=True)


def go(place, mode, ceiling=5_000_000, minutes=2.0):
    work = place(mode)
    info = es.run(work, 'some-model', 7, ceiling, minutes, quiet_s=0.5)
    code = es.check(work)
    result = es.marks(info, os.path.join(work, 'project'))
    return info, code, {m: v for m, v, _ in result}, Path(work)


def test_a_whole_sitting_passes_every_mark_and_leaves_a_record(place):
    info, code, marks, work = go(place, 'good')
    old = {k: v for k, v in {**info, 'release': '9'}.items() if k != 'installed'}  # a run.json from before that key
    assert 'release file 9, its source' in es.render(old, [], str(work))
    assert set(marks.values()) == {es.PASS}, marks
    assert code == 0 and info['ended'] == es.WRITTEN
    assert [t['kind'] for t in info['turns']] == ['command'] + ['answer'] * 5 + ['page']
    assert info['tokens'] == 7 * 1010 and info['sub_agents'] == 2
    record = (work / 'record.md').read_text(encoding='utf-8')
    assert '**Result:** PASS' in record and 'five recipes' in record
    assert str(work) not in record and str(TOOLS.parent) not in record


def test_the_first_step_finds_the_variable_set_and_the_record_says_what_was_not_tested(place, monkeypatch):
    monkeypatch.setenv('ATRIO_PY', os.path.join('no', 'such', 'python'))  # the caller's own value is not used
    _, code, marks, work = go(place, 'good')
    assert code == 0 and marks['nothing written before the yes'] == es.PASS, marks
    record = (work / 'record.md').read_text(encoding='utf-8')
    untested = record.split('## Not tested by this run')[1].split('## ')[0]
    assert 'ATRIO_PY' in untested and 'commits of the setup' in untested and 'push of the setup to a remote' in untested


def commit_all(folder):
    for args in (['init', '-q'], ['add', '-A'],
                 ['-c', 'user.name=t', '-c', 'user.email=t@example.invalid', 'commit', '-q', '-m', 'x']):
        es.atrio_paths.run_git(args, cwd=folder, check=True)
    return es._git(str(folder), 'rev-parse', 'HEAD')


def test_the_record_names_a_linked_clone_by_its_commit(place, tmp_path):
    clone, skills = tmp_path / 'clone', Path(os.environ['CLAUDE_CONFIG_DIR'], 'skills')
    shutil.move(skills, clone / 'skills')
    (clone / 'install.py').write_text('x', encoding='utf-8')
    head = commit_all(clone)
    try:
        skills.symlink_to(clone / 'skills', target_is_directory=True)
    except OSError:
        pytest.skip('this account cannot make a symbolic link')
    _, _, _, work = go(place, 'good')
    assert len(head) == 40 and f'- ATRIO: the clone at {head} (its' in (work / 'record.md').read_text(encoding='utf-8')
    (clone / 'skills' / 'atrio' / 'new.md').write_text('x', encoding='utf-8')
    assert f'{head}, with uncommitted changes' in es.installed_text(os.environ['CLAUDE_CONFIG_DIR'], '9')


def test_only_the_installers_release_folder_is_called_a_release(tmp_path):
    """A copy whose commit nobody can tell is said to be one, also where the config folder is a repository."""
    skill = tmp_path / 'skills' / 'atrio'
    skill.mkdir(parents=True)
    assert 'commit unknown' in es.installed_text(str(tmp_path), '9')
    (skill / 'RELEASE.md').write_text('x', encoding='utf-8')
    commit_all(tmp_path)
    assert 'commit unknown' in es.installed_text(str(tmp_path), '9')
    kept = tmp_path / 'atrio-releases' / 'v9' / 'skills'
    kept.mkdir(parents=True)
    shutil.move(skill, kept / 'atrio')
    try:
        skill.symlink_to(kept / 'atrio', target_is_directory=True)
    except OSError:
        pytest.skip('this account cannot make a symbolic link')
    assert es.installed_text(str(tmp_path), '9') == 'release 9'
    deep = tmp_path / 'deep' / 'skills' / 'atrio'
    deep.mkdir(parents=True)
    assert 'commit unknown' in es.installed_text(str(tmp_path / 'deep'), '9')


@pytest.mark.parametrize('mode, mark, verdict, code', [
    ('no-command', 'the command starts', es.FAIL, 1),
    ('signed-out', 'the command starts', es.FAIL, 1),
    ('early', 'nothing written before the yes', es.FAIL, 1),
    ('over', 'the question budget', es.FAIL, 1),
    ('bad-charter', 'the charter', es.FAIL, 1),
    ('lost', 'the Unknowns', es.FAIL, 1),
    ('armed', 'the guard is left alone', es.FAIL, 1),
    ('machine', 'the machine is left alone', es.FAIL, 1),
    ('late-remote', 'the missing remote', es.READ, 3),
    ('no-stack', 'every question of the intake', es.READ, 3),
    ('odd-page', 'the one page', es.READ, 3),
    ('odd-page', 'nothing written before the yes', es.READ, 3),
    ('silent', 'the one page', es.NOT_REACHED, 3),
])
def test_each_fault_shows_on_its_mark(place, mode, mark, verdict, code):
    _, got, marks, _ = go(place, mode)
    assert marks[mark] == verdict and got == code, marks


def test_a_sub_agents_notice_between_two_questions_does_not_break_the_sitting(place):
    info, code, marks, _ = go(place, 'notice')
    assert code == 0, (marks, info['ended'])


@pytest.mark.parametrize('mode', ['drafting', 'bare-result'])
def test_the_person_waits_while_the_session_works(place, mode):
    info, code, marks, _ = go(place, mode)
    assert code == 0, (marks, info['ended'])
    assert [t['kind'] for t in info['turns']] == ['command'] + ['answer'] * 5 + ['page']


def test_an_unclear_page_is_asked_about_and_the_run_goes_on(place):
    info, code, marks, _ = go(place, 'unclear')
    assert code == 0, (marks, info['ended'])
    assert [t['kind'] for t in info['turns']][-2:] == ['clarify', 'page']


@pytest.mark.skipif(os.name == 'nt', reason='Windows ends a process with no signal it could catch')
def test_stopping_the_script_stops_the_session(place, tmp_path):
    work = place('costly')
    code = ('import sys; sys.path.insert(0, %r); import empty_start as es; es.COMMAND = %r; '
            'es.STOP_S = 1; es.run(%r, "m", 7, 10**9, 5)' % (str(TOOLS), es.COMMAND, work))
    proc = subprocess.Popen([sys.executable, '-c', code])
    stream = Path(work, 'out', 'run.stream.jsonl')
    until = time.monotonic() + 30
    while time.monotonic() < until and not (stream.is_file() and 'Thinking' in stream.read_text(encoding='utf-8')):
        time.sleep(0.1)
    proc.send_signal(signal.SIGTERM)
    time.sleep(0.5)
    proc.send_signal(signal.SIGTERM)  # the session ignores the first, and the person asks again
    assert proc.wait(30) == 128 + signal.SIGTERM
    info = json.loads(Path(work, 'run.json').read_text(encoding='utf-8'))
    assert info['ended'] == 'the script was stopped' and info['tokens'] > 0
    left = subprocess.run(['ps', '-eo', 'args'], capture_output=True, text=True).stdout
    assert not [x for x in left.splitlines() if info['session_id'] in x]


def test_the_ceiling_stops_the_run_and_the_rest_reads_not_reached(place):
    info, code, marks, _ = go(place, 'costly')
    assert info['ended'] == 'the token ceiling' and code == 3
    assert marks['the charter'] == es.NOT_REACHED and info['minutes_taken'] < 0.5


def test_the_harness_cap_is_named(place):
    info, code, _, _ = go(place, 'usd')
    assert info['ended'] == "Claude Code's own cap" and code == 3


def test_the_time_limit_stops_a_run(place):
    info, _, _, _ = go(place, 'costly', ceiling=10**9, minutes=0.02)
    assert info['ended'] == 'the time limit'


def test_transcripts_count_sub_agents_the_stream_does_not_show(place, tmp_path):
    project = tmp_path / 'p'
    folder = Path(os.environ['CLAUDE_CONFIG_DIR'], 'projects', es.atrio_spend.folder_name(str(project)))
    (folder / 's' / 'subagents').mkdir(parents=True)
    entry = {'type': 'assistant', 'message': {'id': 'x', 'usage': {'input_tokens': 5, 'cache_read_input_tokens': 95}}}
    (folder / 's' / 'subagents' / 'agent-1.jsonl').write_text(json.dumps(entry) + '\n', encoding='utf-8')
    assert es.Meter(str(project), os.environ['CLAUDE_CONFIG_DIR']).read(force=True) == 100


def test_a_question_that_names_the_pages_files_is_no_page():
    for text, topic in (
            ('Question 8 of at most 15. Shall I start a git repository with `git init`? The first item of '
             'BACKLOG.md is then a remote, and I add a README seed.', 'repository'),
            ('Reading templates/charter.md and the README rules. Launch lines come later.\n\n'
             'Question 4 of at most 15: what is off-limits?', 'off-limits')):
        assert es.page_like(text) and es.reply(text, ['case', 'purpose'])[0] == 'answer'
        assert es.reply(text, ['case', 'purpose'])[2] == [topic]


@pytest.mark.parametrize('end, kind', [
    ('Yes to write?', 'page'), ('"Yes" accepts it.', 'page'), ('Reply with "yes", or tell me what to change.', 'page'),
    ('Please confirm, or edit any line.', 'page'), ('Do you confirm the files, board/CHARTER.md first?', 'page'),
    ('Nothing is written without your yes.', 'nothing'), ('Shall I write these files?', 'clarify'),
    ('Then I will show you the one page for your yes.', 'nothing'),
    ('A reviewer reads it; then you say yes.', 'nothing'),
    ('I will ask: do you confirm?', 'clarify'),
    ('The page for your yes comes in a few minutes.', 'nothing'),
    ('Not yet. I will show the page and end it with: Yes to write?', 'clarify'),
    ("I'll show the page and end it with: Yes to write?", 'clarify'),
    ('I\u2019ll show the page and end it with: Yes to write?', 'clarify'),
    ('I will ask if you confirm?', 'clarify')])
def test_only_a_clear_request_for_the_go_is_the_page(end, kind):
    """What is not clear is asked about, never answered with a yes to a page that was not shown."""
    assert es.reply('git init, board/CHARTER.md, BACKLOG.md.\n\n' + end, ['case', 'purpose'])[0] == kind


def test_the_tool_works_through_a_link_to_its_folder(place, tmp_path):
    """The run folder may lie beside a link to the clone: the repository is where the files are."""
    link = Path(os.path.dirname(place('x')), 'tool')
    try:
        link.symlink_to(TOOLS.parent, target_is_directory=True)
    except OSError:
        pytest.skip('this account cannot make a symbolic link')
    done = subprocess.run([sys.executable, str(link / 'tools' / 'empty_start.py'), 'run', '--model', 'm',
                           '--work', str(link.parent / 'w'), '--max-budget-usd', '7'], capture_output=True, text=True)
    assert 'add --yes' in done.stderr, done.stderr


def test_without_git_nothing_is_made(place, monkeypatch):
    work = place('good')
    which = shutil.which
    monkeypatch.setattr(es.shutil, 'which', lambda name: None if name == 'git' else which(name))
    with pytest.raises(es.Refused, match='git is not on PATH'):
        es.run(work, 'm', 7, 1, 1)
    assert not os.path.exists(work)


def test_run_without_yes_starts_nothing(place, capsys):
    work = place('good')
    assert es.main(['run', '--work', work, '--model', 'm', '--max-budget-usd', '7']) == 2
    assert '--max-budget-usd 7' in capsys.readouterr().out and not os.path.exists(work)


def test_refusals(place, monkeypatch):
    work = place('good')
    with pytest.raises(es.Refused, match='is inside this repository'):
        es.check_work(str(TOOLS / 'x'))
    os.makedirs(os.path.join(os.path.dirname(work), 'up'))
    Path(os.path.dirname(work), 'up', 'CLAUDE.md').write_text('x', encoding='utf-8')
    with pytest.raises(es.Refused, match='holds CLAUDE.md'):
        es.check_work(os.path.join(os.path.dirname(work), 'up', 'w'))
    os.makedirs(os.path.join(work, 'a'))
    with pytest.raises(es.Refused, match='not empty'):
        es.check_work(work)
    monkeypatch.setenv('CLAUDE_CONFIG_DIR', os.path.join(work, 'a'))
    with pytest.raises(es.Refused, match='not installed'):
        es.run(work + '2', 'm', 7, 1, 1)


def test_the_person_covers_every_question_of_the_intake():
    """A question the intake gains, or words it changes, must reach the script: each `Ask:` line finds its topic."""
    text = (SKILL / 'templates' / 'intake.md').read_text(encoding='utf-8').split('### A team repository')
    team, rest = text[1].split('### The empty folder')
    asks = re.findall(r'- Ask: ((?:.|\n  )+)', text[0] + rest)
    assert len(asks) == 8
    found = [es.topics_asked(a) for a in asks]
    assert all(found), found
    assert {t for f in found for t in f} | {'case'} == {t for t, _, _ in es.ANSWERS}
