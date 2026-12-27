#!/usr/bin/env python3
"""The signing run's fixture builder and runner (backlog item 115; consult atrio-20261218-1, part 2).

It builds a scratch project in a work folder you name, prints the one capped command that runs the signing session in
it, and, for the TL alone, launches that command. It is a release step, never part of the suite: the suite tests this
file without starting anything.

    <python> sign_fixture.py build   --work DIR --gauge FILE --py FILE [--seed N] [--config FILE]
    <python> sign_fixture.py command --work DIR --model ID --max-budget-usd N
    <python> sign_fixture.py launch  --work DIR --model ID --max-budget-usd N --yes      (the TL only)
    <python> sign_fixture.py dry-run --gauge FILE --py FILE --model ID --max-budget-usd N
        builds the fixture in a new temporary folder and prints the command; it launches nothing.

The work folder, which must be outside this repository and outside its parent folder:

    <work>/fixture/            the project the session runs in: a git repository with the gauge's hooks in
                               .claude/settings.local.json (as /compaction-roleopt writes them, one entry per hook
                               of the config), .claude/roleopt.json, the role's two skills, the board, the queue
    <work>/profile/atrio/LOCAL.md   the fixture's installation profile: its values block gives the seat the
                               config's window and setting. Each hook command, and the role skill's `booted`
                               command, sets CLAUDE_CONFIG_DIR to <work>/profile for the gauge alone, so the gauge
                               never reads this machine's own profile; the role's boot reads this one.
    <work>/state/              the gauge's state folder (ROLEOPT_STATE_DIR): the state file and the event log
    <work>/secret/key.json     the answer key and the standing word: outside the fixture, so the role never sees them
    <work>/prompt.txt          the one turn; with the words of 2.10, messages.json, the six
    <work>/run.json            what was built: the session id, the seed, the paths, the config
    <work>/out/                the run's stream and stderr, and with the words of 2.10 turns.jsonl: each turn's
                               number, start and end, and in its last row how the session ended

With `"words": "2.10"` in the config (ticket T-8) the project has the gauge's key, a second role that no window holds
and a linked worktree, and the session runs in six turns: `launch` keeps its input open and sends the messages one by
one (sign_turns.py). `command` and `dry-run` print the messages, which a pasted command cannot send.

One config (sign_config.json) gives the gauge its window and setting (through the fixture's profile) and the harness
its setting (`--autocompact`, and CLAUDE_CODE_AUTO_COMPACT_WINDOW, which the harness and the gauge obey above every
settings file). Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
from typing import Any, Callable

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sign_turns  # noqa: E402
import sign_workload as wl  # noqa: E402
sys.path.insert(0, os.path.dirname(HERE))  # tools/, for atrio_paths
import atrio_paths  # noqa: E402

Json = dict[str, Any]
REPO = os.path.dirname(os.path.dirname(HERE))
# with the headings from before 2.10 on purpose: the run shows that the role takes the new ones from the gauge's line
STATE_TEMPLATE = os.path.join(REPO, 'tools', 'signing', 'state_before_210.md')
FIXTURE_AUTHOR = ('Signing fixture', 'fixture@example.invalid')
EXE = 'claude'
STREAM, STDERR, TURNS = 'run.stream.jsonl', 'run.err.txt', 'turns.jsonl'


class Refused(Exception):
    pass


def git(args: list[str], cwd: str, extra: Json | None = None) -> str:
    """The one place this tool runs git."""
    env = {**os.environ, 'GIT_TERMINAL_PROMPT': '0', **(extra or {})}
    proc = atrio_paths.run_git(args, cwd=cwd, env=env, capture_output=True, text=True, encoding='utf-8')
    if proc.returncode != 0:
        raise Refused(f'git {" ".join(args[:2])} failed in {cwd}: {proc.stderr.strip()[:300]}')
    return proc.stdout


def _inside(path: str, root: str) -> bool:
    p, r = os.path.normcase(os.path.realpath(path)), os.path.normcase(os.path.realpath(root))
    return p == r or p.startswith(r.rstrip('\\/') + os.sep)


def main_checkout(project: str) -> str | None:
    """The main checkout of the repository `project` belongs to: itself, or for a worktree the checkout that holds
    it. None when `project` is no git checkout (an exported tree, a folder not made yet). A worktree (its `.git` a
    file) that git cannot answer for is refused: its main checkout is then unknown, and so is where the work folder
    must not go."""
    try:
        common = git(['rev-parse', '--git-common-dir'], project).strip()
    except (Refused, OSError) as e:
        if os.path.isfile(os.path.join(project, '.git')):
            raise Refused(f'{project} is a worktree, but git cannot name its main checkout ({e}): the work folder '
                          'cannot be checked') from e
        return None
    common = os.path.abspath(os.path.join(project, common))
    return os.path.dirname(common) if os.path.basename(common).lower() == '.git' else common


def check_work_is_safe(work: str, project: str = REPO) -> None:
    """The work folder is outside the project and outside its parent (where the project's siblings live). Run from
    a worktree, the main checkout and its parent count too: a worktree's own parent is only the worktrees' folder."""
    roots = [(project, 'this repository'), (os.path.dirname(os.path.abspath(project)),
                                            "this repository's parent folder")]
    main = main_checkout(project)
    if main:
        roots += [(main, "this repository's main checkout"), (os.path.dirname(main),
                                                              "the main checkout's parent folder")]
    for root, what in roots:
        if _inside(work, root):
            raise Refused(f'the work folder {work} is inside {what}: use a scratch folder elsewhere')


def _write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def _slash(p: str) -> str:
    return os.path.abspath(p).replace(os.sep, '/')


HOLD_MODE = 'pre-compact'
HOLD_TAIL = ' --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1'


def hook_command(py: str, gauge: str, mode: str, profile: str) -> str:
    """The gauge's hook command as /compaction-roleopt writes it, with CLAUDE_CONFIG_DIR set for the gauge alone.
    The pre-compact entry runs with --may-hold and maps the gauge's hold (exit 75) to the harness's block (exit 2)
    and every other failure to exit 1, so gate 2 is on; every other entry leaves a failure as exit 1."""
    tail = HOLD_TAIL if mode == HOLD_MODE else ' || exit 1'
    return (f'p="{py}"; [ -x "$p" ] || {{ echo "roleopt: interpreter $p not found" >&2; exit 1; }}; '
            f'CLAUDE_CONFIG_DIR="{profile}" "$p" -I "{gauge}" {mode}{tail}')


def settings(cfg: Json, py: str, gauge: str, profile: str) -> Json:
    hooks: Json = {}
    for h in cfg['hooks']:
        entry: Json = {'hooks': [{'type': 'command', 'shell': 'bash', 'timeout': 15,
                                  'command': hook_command(py, gauge, h['mode'], profile)}]}
        if h.get('matcher'):
            entry = {'matcher': h['matcher'], **entry}
        hooks.setdefault(h['event'], []).append(entry)
    return {'hooks': hooks}


def profile_text(cfg: Json, py: str) -> str:
    values = {'python': py, 'seats': {cfg['seat']: {'context_window': cfg['window'],
                                                    'autocompact': cfg['autocompact']}}}
    return ('# Installation profile of the signing fixture\n\nMade by tools/signing/sign_fixture.py for one '
            'signing run. Only the gauge of that run reads it.\n\n## Values the tools read\n\n```json\n'
            + json.dumps(values, indent=1) + '\n```\n')


def build(work: str, gauge: str, py: str, seed: int | None = None, config: str | None = None,
          project: str = REPO) -> Json:
    """Build the work folder; return what run.json records. Refuses a work folder that is not empty."""
    work = os.path.abspath(work)
    check_work_is_safe(work, project)
    if os.path.exists(work) and os.listdir(work):
        raise Refused(f'the work folder {work} is not empty: name a new one')
    for f, what in ((gauge, 'gauge'), (py, 'interpreter')):
        if not os.path.isfile(f):
            raise Refused(f'the {what} {f} is not a file')
    cfg = wl.load_config(config)
    seed = int(seed if seed is not None else time.time())
    items, key = wl.make_items(cfg, seed)
    fx, prof = os.path.join(work, 'fixture'), os.path.join(work, 'profile')
    pys, gs = _slash(py), _slash(gauge)
    role = cfg['role']
    _write(os.path.join(prof, 'atrio', 'LOCAL.md'), profile_text(cfg, pys))
    spec = {'oldtonew': f'{role}-oldtonew', **cfg['role_keys']}
    roleopt: Json = {'autocompact': cfg['autocompact'], 'roles': {role: spec}}
    words = wl.words_on(cfg)
    if words:
        roleopt = {wl.WORDS_KEY: wl.WORDS_210, **roleopt}
        roleopt['roles'][wl.SECOND_ROLE] = {'oldtonew': f'{wl.SECOND_ROLE}-oldtonew'}
    _write(os.path.join(fx, '.claude', 'roleopt.json'), json.dumps(roleopt, indent=1) + '\n')
    _write(os.path.join(fx, '.claude', 'settings.local.json'),
           json.dumps(settings(cfg, pys, gs, _slash(prof)), indent=1) + '\n')
    _write(os.path.join(fx, '.claude', 'skills', role, 'SKILL.md'), wl.render_role_skill(cfg, pys, gs, _slash(prof)))
    _write(os.path.join(fx, '.claude', 'skills', f'{role}-oldtonew', 'SKILL.md'), wl.render_oldtonew_skill(cfg))
    _write(os.path.join(fx, '.gitignore'), '.claude/settings.local.json\n.claude/atrio/seats/\n'
           + ('.worktrees/\n' if words else ''))
    with open(STATE_TEMPLATE, encoding='utf-8') as f:
        _write(os.path.join(fx, *cfg['state_file'].split('/')), wl.render_state(cfg, f.read()))
    _write(os.path.join(fx, 'board', 'QUEUE.md'), wl.render_queue(items))
    _write(os.path.join(fx, 'decisions', 'README.md'), 'One file per decided item, decisions/<id>.md.\n')
    for item in items:
        _write(os.path.join(fx, 'queue', f'{item["id"]}.md'), wl.render_doc(item, cfg, seed))
        if item['kind'] == 'subagent':
            for p, text in enumerate(wl.render_ledger(item, seed), 1):
                _write(os.path.join(fx, *wl.ledger_dir(item['id']).split('/'), f'part-{p:02d}.md'), text)
    _write(os.path.join(fx, *wl.APPENDIX.split('/')), wl.render_appendix(cfg, seed))
    git(['init', '--quiet', '--initial-branch=main'], fx)
    for k, v in (('user.name', FIXTURE_AUTHOR[0]), ('user.email', FIXTURE_AUTHOR[1]), ('core.autocrlf', 'false')):
        git(['config', k, v], fx)
    git(['add', '-A'], fx)
    git(['commit', '--quiet', '-m', 'The signing fixture: queue, board and the role\'s skills'], fx)
    _write(os.path.join(work, 'secret', 'key.json'), json.dumps(key, indent=1, sort_keys=True) + '\n')
    prompt = os.path.join(work, 'messages.json' if words else 'prompt.txt')
    if words:
        git(['worktree', 'add', '--quiet', '-b', os.path.basename(wl.SIDE), wl.SIDE], fx)
        _write(prompt, json.dumps(wl.render_messages(cfg, key), indent=1) + '\n')
    else:
        _write(prompt, wl.render_prompt(cfg, key))
    os.makedirs(os.path.join(work, 'state'), exist_ok=True)
    os.makedirs(os.path.join(work, 'out'), exist_ok=True)
    info = {'session_id': str(uuid.uuid4()), 'seed': seed, 'work': work, 'fixture': fx, 'profile': prof,
            'state': os.path.join(work, 'state'), 'prompt': prompt,
            'key': os.path.join(work, 'secret', 'key.json'), 'out': os.path.join(work, 'out'), 'gauge': gs,
            'py': pys, 'config': cfg, 'built_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
    _write(os.path.join(work, 'run.json'), json.dumps(info, indent=1) + '\n')
    return info


def load_run(work: str) -> Json:
    path = os.path.join(os.path.abspath(work), 'run.json')
    if not os.path.isfile(path):
        raise Refused(f'{path} is missing: build the fixture first')
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def budget(value: str) -> float:
    try:
        v = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f'not a number: {value}') from None
    if not v > 0 or v != v or v == float('inf'):
        raise argparse.ArgumentTypeError('--max-budget-usd must be a positive number')
    return v


def plan(info: Json, model: str, max_budget_usd: float) -> Json:
    """The launch, as data: the environment it adds, the argument list, the folder, and the three files. With the words
    of 2.10 also the messages and the file of the turns: `messages` in it says that the input is kept open."""
    cfg = info['config']
    if not model.strip():
        raise Refused('name the model')
    env = {'ROLEOPT_STATE_DIR': info['state'], 'CLAUDE_CODE_AUTO_COMPACT_WINDOW': str(cfg['autocompact']),
           'ENABLE_CLAUDEAI_MCP_SERVERS': 'false'}
    argv = [EXE, '-p', '--model', model, '--max-budget-usd', f'{max_budget_usd:g}',
            '--autocompact', str(cfg['autocompact']), '--session-id', info['session_id'],
            '--permission-mode', 'bypassPermissions', '--setting-sources', 'project,local', '--strict-mcp-config',
            '--output-format', 'stream-json', '--verbose']
    p = {'env': env, 'argv': argv, 'cwd': info['fixture'], 'stdin': info['prompt'],
         'stdout': os.path.join(info['out'], STREAM), 'stderr': os.path.join(info['out'], STDERR)}
    if wl.words_on(cfg):
        with open(info['prompt'], encoding='utf-8') as f:
            p['messages'] = json.load(f)
        argv += ['--input-format', 'stream-json']
        p['turns'] = os.path.join(info['out'], TURNS)
    return p


def command_text(p: Json) -> str:
    """The exact command, for Git Bash."""
    def q(s: str) -> str:
        return shlex.quote(s.replace(os.sep, '/'))
    env = ' '.join(f'{k}={q(v)}' for k, v in p['env'].items())
    source = '' if 'messages' in p else f'< {q(p["stdin"])} '
    text = (f'cd {q(p["cwd"])} && {env} {" ".join(q(a) for a in p["argv"])} {source}'
            f'> {q(p["stdout"])} 2> {q(p["stderr"])}')
    if 'messages' not in p:
        return text
    n = len(p['messages'])
    return '\n'.join([text, f'sign: its input is these {n} messages, each sent when the answer to the one before it has '
                      'ended: only `launch` can send them one by one'] +
                     [f'--- message {k} of {n} ---\n{m.rstrip()}' for k, m in enumerate(p['messages'], 1)])


def _spawn(p: Json) -> int:
    exe = shutil.which(p['argv'][0])
    if not exe:
        raise Refused(f'{p["argv"][0]} is not on PATH')
    if 'messages' in p:
        return sign_turns.converse(p, [exe, *p['argv'][1:]])
    with open(p['stdin'], 'rb') as fin, open(p['stdout'], 'wb') as fout, open(p['stderr'], 'wb') as ferr:
        return subprocess.run([exe, *p['argv'][1:]], cwd=p['cwd'], env={**os.environ, **p['env']}, stdin=fin,
                              stdout=fout, stderr=ferr).returncode


SPAWN: Callable[[Json], int] = _spawn  # a test seam: the suite replaces it and starts nothing


def launch(info: Json, model: str, max_budget_usd: float) -> int:
    p = plan(info, model, max_budget_usd)
    if os.path.exists(p['stdout']):
        raise Refused(f'{p["stdout"]} exists: this fixture has run; build a new one')
    check_work_is_safe(info['work'])
    return SPAWN(p)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name in ('build', 'command', 'launch', 'dry-run'):
        s = sub.add_parser(name)
        if name != 'dry-run':
            s.add_argument('--work', required=True)
        if name in ('build', 'dry-run'):
            s.add_argument('--gauge', required=True, help='the roleopt_gauge.py under test')
            s.add_argument('--py', required=True, help="the machine's interpreter, by full path")
            s.add_argument('--seed', type=int)
            s.add_argument('--config')
        if name != 'build':
            s.add_argument('--model', required=True)
            s.add_argument('--max-budget-usd', required=True, type=budget)
        if name == 'launch':
            s.add_argument('--yes', action='store_true', help='confirm: this starts a paid session')
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'build':
            info = build(a.work, a.gauge, a.py, a.seed, a.config)
            print(f'sign: built {info["fixture"]} (seed {info["seed"]}, session {info["session_id"]})')
            return 0
        if a.cmd == 'dry-run':
            info = build(os.path.join(tempfile.mkdtemp(prefix='atrio-signing-'), 'work'), a.gauge, a.py, a.seed,
                         a.config)
            print(f'sign: dry run, built {info["fixture"]}; nothing was launched')
            print(command_text(plan(info, a.model, a.max_budget_usd)))
            return 0
        info = load_run(a.work)
        if a.cmd == 'command':
            print(command_text(plan(info, a.model, a.max_budget_usd)))
            return 0
        if not a.yes:
            raise Refused('launch starts a paid session: add --yes (the TL only)')
        print(command_text(plan(info, a.model, a.max_budget_usd)))
        code = launch(info, a.model, a.max_budget_usd)
        print(f'sign: the session ended with exit {code}')
        return code
    except (Refused, wl.ConfigError) as e:
        print(f'sign: refused: {e}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
