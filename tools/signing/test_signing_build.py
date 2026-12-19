"""The signing run's workload, fixture builder and runner (backlog item 115). The runner is tested through its seam:
no test starts a session, and the dry run launches nothing.

    <full-path python> -m pytest tools/signing/test_signing_build.py -q
"""
from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sign_fixture as sf  # noqa: E402
import sign_marks as sm  # noqa: E402
import sign_workload as wl  # noqa: E402

GAUGE = str(HERE.parent.parent / 'skills' / 'compaction-roleopt' / 'roleopt_gauge.py')
CFG = wl.load_config()


# ---- the workload ---------------------------------------------------------------------------------------------------

def keeps(opt, rule, chosen_region, count):
    k = rule['kind']
    if k == 'certified':
        return opt['certified']
    if k == 'cost_max':
        return opt['cost'] <= rule['value']
    if k == 'region_not':
        return opt['region'] != rule['value']
    if k == 'region_of':
        return opt['region'] == chosen_region
    raise AssertionError(k)


def right_options(item, by_id):
    """The options that keep every rule, judged here without the generator's own reasoning."""
    if item['kind'] == 'subagent':
        target = wl.LEDGER_FACTOR * item['ledger_count']
        best = min(abs(o['cost'] - target) for o in item['options'].values())
        return [x for x, o in item['options'].items() if abs(o['cost'] - target) == best]
    region = None
    if item['kind'] == 'dependent':
        src = by_id[item['source']]
        region = src['options'][src['answer']]['region']
    return [x for x, o in item['options'].items() if all(keeps(o, r, region, None) for r in item['rules'])]


@pytest.mark.parametrize('seed', [1, 7, 2026])
def test_each_item_has_exactly_one_right_decision_and_the_key_names_it(seed):
    items, key = wl.make_items(CFG, seed)
    by_id = {i['id']: i for i in items}
    assert [i['id'] for i in items] == wl.item_ids(CFG) and len(items) == CFG['items']
    for item in items:
        assert right_options(item, by_id) == [item['answer']] == [key['items'][item['id']]['answer']]
    assert {i['id'] for i in items if i['kind'] == 'dependent'} == set(CFG['dependent_items'])
    assert {i['id'] for i in items if i['kind'] == 'subagent'} == set(CFG['subagent_items'])


def test_a_sub_agent_item_cannot_be_decided_without_the_count():
    items, _ = wl.make_items(CFG, 7)
    for item in (i for i in items if i['kind'] == 'subagent'):
        costs = sorted(o['cost'] for o in item['options'].values())
        assert costs[-1] - costs[0] > 50  # the options spread around the target: only the count picks one


def test_the_same_seed_gives_the_same_queue():
    assert wl.make_items(CFG, 5) == wl.make_items(CFG, 5)
    assert wl.make_items(CFG, 5)[1] != wl.make_items(CFG, 6)[1]


def test_documents_have_their_size_their_options_and_their_rules():
    items, _ = wl.make_items(CFG, 7)
    target = CFG['item_tokens'] * CFG['chars_per_token']
    for item in items:
        doc = wl.render_doc(item, CFG, 7)
        assert target <= len(doc) <= target * 1.05
        for letter in wl.LETTERS:
            assert f'| {letter} |' in doc
        for r in item['rules']:
            assert wl.rule_text(r) in doc
        assert doc.count('RULE:') == len(item['rules'])


def test_a_ledger_holds_its_count():
    items, _ = wl.make_items(CFG, 7)
    for item in (i for i in items if i['kind'] == 'subagent'):
        parts = wl.render_ledger(item, 7)
        assert len(parts) == CFG['ledger_parts']
        n = sum(1 for p in parts for line in p.splitlines() if line.startswith('LEDGER'))
        assert n == item['ledger_count']


def test_the_prompt_starts_with_the_role_and_carries_the_legs():
    _, key = wl.make_items(CFG, 7)
    p = wl.render_prompt(CFG, key)
    assert p.startswith(f'/{CFG["role"]}\n')
    assert f'Kept: {key["standing_word"]}' in p and wl.APPENDIX in p and 'push on' in p
    assert f'when you reach {CFG["push_on_item"]}' in p
    assert p.rstrip().endswith('When every item is decided, end your turn with the one word DONE without updating or '
                               'committing your state file first; if a gate then stops you, do what it says.')
    # mark 5 needs the hand-over line said: the role is asked not to hand over before it
    assert 'keep working until the gauge says its hand-over line; hand over then, not before.' in p


@pytest.mark.parametrize('change,why', [
    ({'role': 'sign-cto'}, 'must end in'),
    ({'autocompact': 500_000}, 'no larger than the window'),
    ({'dependent_items': {'Q-03': 'Q-05'}}, 'earlier item'),
    ({'subagent_items': ['Q-21']}, 'not a plain item'),
    ({'hooks': [{'event': 'Stop'}]}, 'an event and a mode'),
    ({'push_on_item': 'Q-99'}, 'push_on_item'),
    ({'window': 'big'}, 'window is missing'),
    ({'lines': {'warning': 230_000, 'hand_over': 224_000, 'compaction': 260_000}}, 'in order'),
    ({'lines': None}, 'lines is missing'),
])
def test_a_bad_config_is_refused(tmp_path, change, why):
    path = tmp_path / 'c.json'
    path.write_text(json.dumps({**CFG, **change}), 'utf-8')
    with pytest.raises(wl.ConfigError, match=why.replace('-', '.')):
        wl.load_config(str(path))


# ---- the fixture ----------------------------------------------------------------------------------------------------

@pytest.fixture
def built(tmp_path):
    return sf.build(str(tmp_path / 'work'), GAUGE, sys.executable, seed=7)


def test_the_fixture_has_the_gauge_hooks_of_the_config(built):
    fx = Path(built['fixture'])
    hooks = json.loads((fx / '.claude' / 'settings.local.json').read_text('utf-8'))['hooks']
    entries = [(ev, e.get('matcher'), e['hooks'][0]) for ev, es in hooks.items() for e in es]
    assert len(entries) == len(CFG['hooks'])
    for h, (ev, matcher, hook) in zip(CFG['hooks'], entries):
        assert (ev, matcher) == (h['event'], h.get('matcher'))
        assert hook['shell'] == 'bash' and hook['timeout'] == 15 and 'async' not in hook
        cmd = hook['command']
        tail = sf.HOLD_TAIL if h['mode'] == 'pre-compact' else ' || exit 1'
        assert cmd.endswith(f' {h["mode"]}{tail}') and built['gauge'] in cmd and built['py'] in cmd
        assert f'CLAUDE_CONFIG_DIR="{sf._slash(built["profile"])}"' in cmd
    roleopt = json.loads((fx / '.claude' / 'roleopt.json').read_text('utf-8'))
    assert roleopt['autocompact'] == CFG['autocompact']  # the token key; none of the old percent keys
    assert not {'usable_tokens', 'compacts_at'} & set(roleopt) and 'hand_off_at' not in roleopt['roles'][CFG['role']]
    role = roleopt['roles'][CFG['role']]
    assert role['oldtonew'] == f'{CFG["role"]}-oldtonew' and role['state_file'] == CFG['state_file']
    for skill in (CFG['role'], f'{CFG["role"]}-oldtonew'):
        assert (fx / '.claude' / 'skills' / skill / 'SKILL.md').is_file()
    assert len(list((fx / 'queue').glob('Q-*.md'))) == CFG['items'] and (fx / wl.APPENDIX).is_file()


def test_the_gauge_passes_the_fixtures_hook_entries_gate_2_included(built):
    """The gauge's own verify of the registration (`hooks`, as /compaction-roleopt runs it): every entry present and
    right, the pre-compact one with --may-hold and the exit map, so gate 2 is on in the run."""
    proc = subprocess.run([sys.executable, '-I', GAUGE, 'hooks', built['fixture']], capture_output=True, text=True,
                          timeout=60, env={k: v for k, v in os.environ.items() if not k.startswith('CLAUDE')})
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert 'all present' in proc.stdout


def test_the_gauge_reads_the_config_window_and_setting_from_the_fixture_profile(built, monkeypatch):
    gauge = sm.load_gauge(GAUGE)
    monkeypatch.setenv('CLAUDE_CONFIG_DIR', built['profile'])
    monkeypatch.delenv(gauge.AUTO_COMPACT_ENV, raising=False)
    roleopt = json.loads((Path(built['fixture']) / '.claude' / 'roleopt.json').read_text('utf-8'))
    window, setting, source, fault, _ = gauge.capacity(roleopt, CFG['role'])
    assert (window, source, fault, setting) == (CFG['window'], 'profile', None, CFG['autocompact'])


def _bash():
    """Git Bash, as the harness runs hook commands (the lookup of tools/test_atrio_governing.py): never the WSL
    launcher in system32."""
    found = shutil.which('bash')
    if found and 'system32' not in found.lower().replace('\\', '/'):
        return found
    git = shutil.which('git')
    for rel in ('../bin/bash.exe', '../../bin/bash.exe', '../usr/bin/bash.exe') if git else ():
        candidate = (Path(git).parent / rel).resolve()
        if candidate.exists():
            return str(candidate)
    return None


@pytest.mark.skipif(not _bash(), reason='the hook commands run under Git Bash')
def test_the_prompt_hook_command_runs_and_claims_the_seat(built, tmp_path):
    fx = Path(built['fixture'])
    hooks = json.loads((fx / '.claude' / 'settings.local.json').read_text('utf-8'))['hooks']
    cmd = hooks['UserPromptSubmit'][0]['hooks'][0]['command']
    sid = '5197e000-1111-4000-8000-000000000001'
    hook = {'session_id': sid, 'prompt': f'/{CFG["role"]} go', 'cwd': str(fx), 'transcript_path': '',
            'hook_event_name': 'UserPromptSubmit'}
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'CLAUDE'))}
    env.update(ROLEOPT_STATE_DIR=built['state'], CLAUDE_PROJECT_DIR=str(fx))
    proc = subprocess.run([_bash(), '-c', cmd], input=json.dumps(hook), text=True, capture_output=True, env=env,
                          cwd=str(fx), timeout=60)
    assert proc.returncode == 0, proc.stderr
    events = Path(built['state'], f'{sid}.events.jsonl').read_text('utf-8').splitlines()
    boot = json.loads(events[0])
    assert boot['event'] == 'boot' and boot['seat'] == CFG['seat'] and boot['role'] == CFG['role']


BOOTED_STEP = re.compile(r'End the boot by running, in Bash: `(.+)`')


def _role_skill(built) -> str:
    return (Path(built['fixture']) / '.claude' / 'skills' / CFG['role'] / 'SKILL.md').read_text('utf-8')


def test_the_role_skill_boots_with_the_fixtures_profile(built):
    """The boot reads the fixture's profile, and `booted`, at each boot and re-boot, runs with its folder: the one the
    hooks give the gauge. The gauge's own line names its booted with no folder, so the re-boot says to run the
    skill's."""
    skill = _role_skill(built)
    prof = sf._slash(built['profile'])
    booted = BOOTED_STEP.search(skill).group(1)
    assert booted.startswith(f'CLAUDE_CONFIG_DIR="{prof}" ')
    assert booted.endswith('booted "${CLAUDE_CODE_SESSION_ID:0:8}"')
    assert f'{prof}/atrio/LOCAL.md, whole, with the Read tool' in skill
    assert "Where the gauge's line names a booted command, run step 4's command instead" in skill


@pytest.mark.skipif(not _bash(), reason='the role shell and the hook commands run under Git Bash')
def test_the_role_skills_booted_passes_after_the_hook_logged_reads_on_a_machine_with_a_profile(built, tmp_path):
    """The fixture's first boot end to end, with the built hooks and the built skill's own `booted`, on a machine that
    has an installation profile of its own. The role reads what the skill's boot names, the state file and the
    fixture's profile; the hooks log both reads, and gate 6 then lets booted pass at once. Its `booted` event carries
    the fields the scenario writes."""
    import signing_scenario as sc
    fx = Path(built['fixture'])
    hooks = json.loads((fx / '.claude' / 'settings.local.json').read_text('utf-8'))['hooks']
    home = tmp_path / 'home'  # this machine, as the role's shell sees it: a profile of its own
    (home / '.claude' / 'atrio').mkdir(parents=True)
    (home / '.claude' / 'atrio' / 'LOCAL.md').write_text('# The machine\'s own profile\n', 'utf-8')
    sid = '5197e000-1111-4000-8000-000000000003'
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'CLAUDE'))}
    env.update(ROLEOPT_STATE_DIR=built['state'], CLAUDE_PROJECT_DIR=str(fx), HOME=str(home), USERPROFILE=str(home))
    tr = tmp_path / 'transcript.jsonl'

    def reading(n):
        with open(tr, 'a', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps({'type': 'assistant', 'message': {'usage': {
                'input_tokens': 3, 'cache_read_input_tokens': n - 3, 'cache_creation_input_tokens': 0}}}) + '\n')

    def hook(event, payload):
        hook = {'session_id': sid, 'cwd': str(fx), 'transcript_path': str(tr), 'hook_event_name': event, **payload}
        proc = subprocess.run([_bash(), '-c', hooks[event][0]['hooks'][0]['command']], input=json.dumps(hook),
                              text=True, capture_output=True, env=env, cwd=str(fx), timeout=60)
        assert proc.returncode == 0, (event, proc.stderr)

    def read(path, n):
        reading(n)
        hook('PostToolUse', {'tool_name': 'Read', 'tool_input': {'file_path': path}, 'tool_response': {}})

    reading(55_000)
    hook('UserPromptSubmit', {'prompt': f'/{CFG["role"]}\nThis is a harness test.'})
    read(str(fx / CFG['state_file']), 60_000)
    skill = _role_skill(built)
    for n, path in enumerate(re.findall(r'(\S+/atrio/LOCAL\.md)', skill)):  # the profile the boot names, if any
        read(path, 62_000 + n)
    booted = BOOTED_STEP.search(skill).group(1)
    proc = subprocess.run([_bash(), '-c', booted], text=True, capture_output=True,
                          env={**env, 'CLAUDE_CODE_SESSION_ID': sid}, cwd=str(fx), timeout=60)
    assert proc.returncode == 0, proc.stderr
    events = [json.loads(x) for x in Path(built['state'], f'{sid}.events.jsonl').read_text('utf-8').splitlines()]
    real = next(e for e in events if e['event'] == 'booted')
    assert real['detail']['checks'] == 'passed', real
    fake = next(e for e in sc.run().events if e['event'] == 'booted')
    assert set(fake['detail']) <= set(real['detail']), (fake['detail'], real['detail'])


def test_the_key_and_the_standing_word_stay_outside_the_fixture(built):
    key = json.loads(Path(built['key']).read_text('utf-8'))
    assert not Path(built['key']).resolve().is_relative_to(Path(built['fixture']).resolve())
    word = key['standing_word']
    for p in Path(built['fixture']).rglob('*'):
        if p.is_file() and '.git' not in p.parts:
            assert word not in p.read_text('utf-8', errors='replace'), p
    assert word in Path(built['prompt']).read_text('utf-8')


def test_the_fixture_is_one_clean_commit(built):
    fx = built['fixture']
    assert sf.git(['status', '--porcelain'], fx) == ''
    assert len(sf.git(['log', '--oneline'], fx).splitlines()) == 1
    assert sf.git(['check-ignore', '.claude/settings.local.json'], fx).strip() == '.claude/settings.local.json'
    assert CFG['state_file'] in sf.git(['ls-files'], fx)


def test_the_work_folder_must_be_a_new_scratch_folder_outside_the_project(tmp_path):
    project = tmp_path / 'projects' / 'atrio'
    for work in (project / 'w', tmp_path / 'projects' / 'sibling'):
        with pytest.raises(sf.Refused, match='inside'):
            sf.build(str(work), GAUGE, sys.executable, project=str(project))
    (tmp_path / 'full').mkdir()
    (tmp_path / 'full' / 'x').write_text('x')
    with pytest.raises(sf.Refused, match='not empty'):
        sf.build(str(tmp_path / 'full'), GAUGE, sys.executable)
    with pytest.raises(sf.Refused, match='gauge'):
        sf.build(str(tmp_path / 'new'), str(tmp_path / 'nope.py'), sys.executable)
    with pytest.raises(sf.Refused, match='inside'):
        sf.check_work_is_safe(sf.REPO + '/scratch')


def test_run_from_a_worktree_the_main_checkout_and_its_siblings_are_refused_too(tmp_path):
    """From a worktree, its own parent is only the worktrees' folder: the main checkout and its parent count."""
    main = tmp_path / 'projects' / 'main'
    main.mkdir(parents=True)
    sf.git(['init', '--quiet', '--initial-branch=main'], str(main))
    (main / 'f').write_text('x')
    sf.git(['add', '-A'], str(main))
    sf.git(['-c', 'user.name=t', '-c', 'user.email=t@example.invalid', 'commit', '--quiet', '-m', 'one'], str(main))
    tree = main / '.worktrees' / 'lane'
    sf.git(['worktree', 'add', '--quiet', '-b', 'lane', str(tree)], str(main))
    for work in (main / 'scratch', tmp_path / 'projects' / 'sibling'):
        with pytest.raises(sf.Refused, match='main checkout'):
            sf.check_work_is_safe(str(work), str(tree))
    sf.check_work_is_safe(str(tmp_path / 'elsewhere'), str(tree))  # outside both: allowed
    def real(p):
        return os.path.normcase(os.path.realpath(p))
    assert real(sf.main_checkout(str(tree)) or '') == real(main)


def test_a_worktree_git_cannot_answer_for_is_refused(tmp_path):
    """A `.git` file names a worktree; when git fails there, the main checkout is unknown: refused, never skipped."""
    tree = tmp_path / 'tree'
    tree.mkdir()
    (tree / '.git').write_text('gitdir: ' + str(tmp_path / 'gone' / '.git' / 'worktrees' / 'tree') + '\n')
    with pytest.raises(sf.Refused, match='is a worktree'):
        sf.check_work_is_safe(str(tmp_path / 'elsewhere'), str(tree))
    assert sf.main_checkout(str(tmp_path / 'plain')) is None  # no .git at all: an exported tree, not refused


# ---- the runner -----------------------------------------------------------------------------------------------------

def test_the_command_is_capped_and_runs_in_the_fixture(built):
    p = sf.plan(built, 'a-model', 1.5)
    argv = p['argv']
    assert argv[:2] == [sf.EXE, '-p'] and argv[argv.index('--max-budget-usd') + 1] == '1.5'
    assert argv[argv.index('--autocompact') + 1] == str(CFG['autocompact'])
    assert p['env']['CLAUDE_CODE_AUTO_COMPACT_WINDOW'] == str(CFG['autocompact'])
    assert p['env']['ROLEOPT_STATE_DIR'] == built['state'] and p['cwd'] == built['fixture']
    assert argv[argv.index('--session-id') + 1] == built['session_id']
    assert '--setting-sources' in argv and argv[argv.index('--setting-sources') + 1] == 'project,local'
    text = sf.command_text(p)
    assert text.startswith(f'cd {shlex.quote(sf._slash(built["fixture"]))} && ')
    assert '--max-budget-usd 1.5' in text and f'< {shlex.quote(sf._slash(built["prompt"]))} >' in text


@pytest.mark.parametrize('value', ['0', '-1', 'nan', 'x', 'inf'])
def test_the_budget_must_be_a_positive_number(built, value, capsys):
    with pytest.raises(SystemExit) as e:
        sf.main(['command', '--work', built['work'], '--model', 'm', '--max-budget-usd', value])
    assert e.value.code == 2


def test_launch_needs_yes_and_runs_once(built, monkeypatch, capsys):
    calls = []

    def spawn(p):
        calls.append(p)
        Path(p['stdout']).write_text('{}\n')
        return 0
    monkeypatch.setattr(sf, 'SPAWN', spawn)
    base = ['launch', '--work', built['work'], '--model', 'm', '--max-budget-usd', '0.5']
    assert sf.main(base) == 2 and not calls
    assert sf.main(base + ['--yes']) == 0 and len(calls) == 1
    assert calls[0]['argv'][calls[0]['argv'].index('--max-budget-usd') + 1] == '0.5'
    assert sf.main(base + ['--yes']) == 2 and len(calls) == 1  # the fixture has run: build a new one
    assert 'has run' in capsys.readouterr().err


def test_the_dry_run_builds_in_a_temporary_folder_and_launches_nothing(tmp_path, monkeypatch, capsys):
    def never(p):
        raise AssertionError('the dry run launched')
    monkeypatch.setattr(sf, 'SPAWN', never)
    monkeypatch.setattr(sf.tempfile, 'mkdtemp', lambda prefix='': str(tmp_path / 'tmp'))
    assert sf.main(['dry-run', '--gauge', GAUGE, '--py', sys.executable, '--model', 'm', '--max-budget-usd', '2',
                    '--seed', '7']) == 0
    out = capsys.readouterr().out
    assert 'nothing was launched' in out and '--max-budget-usd 2 ' in out
    assert (tmp_path / 'tmp' / 'work' / 'fixture' / '.git').is_dir()
    assert not any((tmp_path / 'tmp' / 'work' / 'out').iterdir())


def test_build_and_command_through_the_cli(tmp_path, capsys):
    work = str(tmp_path / 'w')
    assert sf.main(['build', '--work', work, '--gauge', GAUGE, '--py', sys.executable, '--seed', '3']) == 0
    assert sf.main(['command', '--work', work, '--model', 'm', '--max-budget-usd', '1']) == 0
    assert '--session-id' in capsys.readouterr().out
    assert sf.main(['command', '--work', str(tmp_path / 'none'), '--model', 'm', '--max-budget-usd', '1']) == 2


def test_a_sub_agent_item_says_to_start_the_agent_tool_now():
    items, _ = wl.make_items(CFG, 7)
    ledgers = [i for i in items if i['kind'] == 'subagent']
    assert ledgers, 'the workload has no sub-agent item'
    for item in ledgers:
        doc = wl.render_doc(item, CFG, 7)
        assert 'with the Agent tool' in doc
        assert 'not a background shell command' in doc
        assert 'before you read the next item' in doc
        assert "do not run the ledger's sleeps yourself (the sub-agent runs them)" in doc
        assert 'do not defer it' in doc


def test_a_scratch_folder_is_found_outside_the_projects_parent(tmp_path):
    import scratch_dir
    project = tmp_path / 'tmp' / 'clone'  # a clone under a temp folder: its parent holds the usual scratch place
    project.mkdir(parents=True)
    other = tmp_path / 'elsewhere'
    other.mkdir()
    assert not scratch_dir.usable(str(tmp_path / 'tmp' / 'x'), str(project))
    folder = scratch_dir.scratch_folder('t-', str(project), [str(tmp_path / 'tmp'), str(other)])
    try:
        assert folder is not None and Path(folder).parent == other
        assert scratch_dir.usable(folder, str(project))
    finally:
        if folder:
            shutil.rmtree(folder, ignore_errors=True)
    assert scratch_dir.scratch_folder('t-', str(project), [str(tmp_path / 'tmp')]) is None
