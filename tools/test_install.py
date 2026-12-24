"""Tests of install.py, each against a temporary config folder. The real Claude Code folder is never touched.

Lives in tools/ so that `pytest skills tools` collects it; install.py sits at the repository root and is imported
from there.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import install  # noqa: E402

REPO = install.repo_root()


@pytest.fixture(autouse=True)
def ok_environment(monkeypatch, tmp_path):
    """Prerequisites pass by default; a test breaks one on purpose. Never let a test see the real config folder."""
    monkeypatch.setattr(install.shutil, 'which', lambda n: str(tmp_path / n))
    monkeypatch.setattr(install, 'claude_version', lambda p: (2, 1, 345))
    monkeypatch.setattr(install, 'find_git_bash', lambda p: str(tmp_path / 'bash'))
    monkeypatch.delenv('CLAUDE_CONFIG_DIR', raising=False)
    monkeypatch.setenv('HOME', str(tmp_path / 'home'))
    monkeypatch.setenv('USERPROFILE', str(tmp_path / 'home'))


@pytest.fixture
def cfg(tmp_path):
    return str(tmp_path / 'cfg')


def run(cfg, *args):
    lines = []
    code = install.install(REPO, cfg, replace='--replace' in args, dry_run='--dry-run' in args, out=lines.append)
    return code, '\n'.join(lines)


def snapshot(root):
    out = {}
    for d, dirs, files in os.walk(root):
        for n in dirs + files:
            p = os.path.join(d, n)
            out[os.path.relpath(p, root)] = (os.path.islink(p) or install.is_link(p), os.path.getsize(p) if os.path.isfile(p) else -1)
    return out


def link_of(cfg, name):
    return os.path.join(cfg, 'skills', name)


def test_config_dir_honours_env_and_override(monkeypatch, tmp_path):
    monkeypatch.setenv('CLAUDE_CONFIG_DIR', str(tmp_path / 'x'))
    assert install.config_dir() == str(tmp_path / 'x')
    assert install.config_dir(str(tmp_path / 'y')) == str(tmp_path / 'y')
    monkeypatch.delenv('CLAUDE_CONFIG_DIR')
    assert install.config_dir().endswith('.claude')


def test_fresh_install_links_and_creates_profile(cfg):
    code, out = run(cfg)
    assert code == 0, out
    for name in install.skills_of(REPO):
        assert install.classify(link_of(cfg, name), os.path.join(REPO, 'skills', name)) == 'ours'
        assert os.path.isfile(os.path.join(link_of(cfg, name), 'SKILL.md'))
    prof = os.path.join(cfg, 'atrio', 'LOCAL.md')
    values = install.profile_values(open(prof, encoding='utf-8').read())
    assert values['python'] == sys.executable
    assert set(values['seats']) == {'cto', 'architect', 'tl'}


def test_second_run_changes_nothing(cfg):
    run(cfg)
    before = snapshot(cfg)
    code, out = run(cfg)
    assert code == 0 and 'Nothing changed' in out
    assert snapshot(cfg) == before


def test_dry_run_changes_nothing(cfg):
    code, out = run(cfg, '--dry-run')
    assert code == 0 and not os.path.exists(cfg)


def test_real_folder_in_the_way_is_refused_and_untouched(cfg):
    os.makedirs(link_of(cfg, 'atrio'))
    mine = os.path.join(link_of(cfg, 'atrio'), 'mine.txt')
    open(mine, 'w').write('keep me')
    before = snapshot(cfg)
    code, out = run(cfg)
    assert code == 1 and 'CONFLICT' in out
    assert snapshot(cfg) == before  # also: the other skill was not linked, the profile not created


def test_replace_backs_up_then_links(cfg):
    os.makedirs(link_of(cfg, 'atrio'))
    open(os.path.join(link_of(cfg, 'atrio'), 'mine.txt'), 'w').write('keep me')
    code, out = run(cfg, '--replace')
    assert code == 0, out
    assert install.classify(link_of(cfg, 'atrio'), os.path.join(REPO, 'skills', 'atrio')) == 'ours'
    found = [os.path.join(d, 'mine.txt') for d, _, fs in os.walk(os.path.join(cfg, 'atrio')) if 'mine.txt' in fs]
    assert len(found) == 1 and open(found[0]).read() == 'keep me'


def test_link_elsewhere_is_refused(cfg, tmp_path):
    other = tmp_path / 'other'
    other.mkdir()
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'atrio'), str(other))
    code, out = run(cfg)
    assert code == 1 and 'somewhere else' in out
    assert os.path.realpath(link_of(cfg, 'atrio')) == os.path.realpath(str(other))
    assert not os.path.lexists(link_of(cfg, 'compaction-roleopt'))


def test_replace_of_link_elsewhere_leaves_its_target(cfg, tmp_path):
    other = tmp_path / 'other'
    other.mkdir()
    (other / 'f.txt').write_text('x')
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'atrio'), str(other))
    assert run(cfg, '--replace')[0] == 0
    assert (other / 'f.txt').read_text() == 'x'


def test_uninstall_removes_only_our_links(cfg, tmp_path):
    run(cfg)
    foreign = link_of(cfg, 'something-else')
    os.makedirs(foreign)
    open(os.path.join(foreign, 'f'), 'w').write('x')
    lines = []
    assert install.uninstall(REPO, cfg, out=lines.append) == 0
    for name in install.skills_of(REPO):
        assert not os.path.lexists(link_of(cfg, name))
        assert os.path.isfile(os.path.join(REPO, 'skills', name, 'SKILL.md'))  # targets intact
    assert os.path.isfile(os.path.join(foreign, 'f'))
    assert os.path.isfile(os.path.join(cfg, 'atrio', 'LOCAL.md'))  # profile stays
    assert 'Stays' in '\n'.join(lines)


def test_uninstall_leaves_a_real_folder_and_a_foreign_link(cfg, tmp_path):
    os.makedirs(link_of(cfg, 'atrio'))
    open(os.path.join(link_of(cfg, 'atrio'), 'f'), 'w').write('x')
    other = tmp_path / 'other'
    other.mkdir()
    install.make_link(link_of(cfg, 'compaction-roleopt'), str(other))
    lines = []
    install.uninstall(REPO, cfg, out=lines.append)
    assert os.path.isfile(os.path.join(link_of(cfg, 'atrio'), 'f'))
    assert os.path.lexists(link_of(cfg, 'compaction-roleopt'))
    assert 'Left' in '\n'.join(lines)


def test_remove_link_refuses_a_real_folder(tmp_path):
    d = tmp_path / 'real'
    d.mkdir()
    with pytest.raises(OSError):
        install.remove_link(str(d))
    assert d.exists()


def test_existing_profile_is_never_changed(cfg):
    os.makedirs(os.path.join(cfg, 'atrio'))
    prof = os.path.join(cfg, 'atrio', 'LOCAL.md')
    open(prof, 'w').write('my private notes\n')
    code, out = run(cfg)
    assert code == 0 and 'no "Values the tools read" block' in out
    assert open(prof).read() == 'my private notes\n'
    run(cfg, '--replace')
    assert open(prof).read() == 'my private notes\n'


@pytest.mark.parametrize('missing', ['git', 'claude'])
def test_failing_check_changes_nothing(cfg, monkeypatch, tmp_path, missing):
    monkeypatch.setattr(install.shutil, 'which', lambda n: None if n == missing else str(tmp_path / n))
    code, out = run(cfg)
    assert code == 1 and 'FAIL' in out and 'Nothing was changed' in out
    assert not os.path.exists(cfg)


def test_old_python_changes_nothing(cfg, monkeypatch):
    monkeypatch.setattr(install, 'MIN_PYTHON', (99, 0))
    code, out = run(cfg)
    assert code == 1 and not os.path.exists(cfg)


def test_old_claude_only_warns(cfg, monkeypatch):
    monkeypatch.setattr(install, 'claude_version', lambda p: (2, 0, 1))
    code, out = run(cfg)
    assert code == 0 and 'warn' in out


def test_example_profile_is_public_safe_and_parses():
    text = open(os.path.join(REPO, 'skills', 'atrio', 'LOCAL.example.md'), encoding='utf-8').read()
    v = install.profile_values(text)
    assert v['python'] == install.PLACEHOLDER
    assert all(s['model'].startswith('<') for s in v['seats'].values())
    for s in v['seats'].values():  # working defaults: the reference window and the reference setting, as numbers
        assert s['context_window'] == 1000000 and s['autocompact'] == 400000
    assert '1,000,000-token' in text and '2.1.340' in text
    assert 'C:\\' not in text and '/home/' not in text and '/Users/' not in text


def test_profile_path_with_backslashes_survives(monkeypatch):
    text = open(os.path.join(REPO, 'skills', 'atrio', 'LOCAL.example.md'), encoding='utf-8').read()
    p = 'C:\\Some Dir\\python.exe'
    assert install.profile_values(install.render_profile(text, p))['python'] == p


def test_cli_main_with_config_dir(cfg, capsys):
    assert install.main(['--config-dir', cfg, '--dry-run', '--from-checkout']) == 0
    assert 'Dry run' in capsys.readouterr().out


@pytest.fixture
def fake_repo(tmp_path):
    """A disposable copy of the skills, so a regression in a data-loss test cannot damage the real checkout."""
    import shutil
    r = tmp_path / 'repo'
    shutil.copytree(os.path.join(REPO, 'skills'), str(r / 'skills'), ignore=shutil.ignore_patterns('__pycache__'))
    return str(r)


def run_in(repo, cfg, *args):
    lines = []
    code = install.install(repo, cfg, replace='--replace' in args, out=lines.append)
    return code, '\n'.join(lines)


def tree(root):
    return sorted(os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs)


@pytest.mark.parametrize('dry_run', [False, True])
def test_uninstall_never_advises_removing_the_checkouts_own_folders(fake_repo, cfg, dry_run):
    os.makedirs(cfg)
    install.make_link(os.path.join(cfg, 'skills'), os.path.join(fake_repo, 'skills'))
    before, lines = tree(fake_repo), []
    assert install.uninstall(fake_repo, cfg, out=lines.append, dry_run=dry_run) == 0
    for name in install.skills_of(fake_repo):
        named = [l for l in lines if link_of(cfg, name) + ':' in l]
        assert len(named) == 1 and "this checkout's own folder" in named[0], lines
        assert 'Do not delete it' in named[0] and 'Only the `skills` link that leads to it may go' in named[0], lines
    assert not any('by hand if you do not want it' in l for l in lines), lines
    assert tree(fake_repo) == before


@pytest.mark.parametrize('flag', [(), ('--replace',)])
def test_skills_folder_linked_to_checkout_is_never_moved(fake_repo, cfg, flag):
    os.makedirs(cfg)
    install.make_link(os.path.join(cfg, 'skills'), os.path.join(fake_repo, 'skills'))  # parent link into the checkout
    before = tree(fake_repo)
    code, out = run_in(fake_repo, cfg, *flag)
    assert code == 1 and 'inside this checkout' in out and 'never moved' in out
    assert tree(fake_repo) == before
    assert not os.path.exists(os.path.join(cfg, 'atrio'))  # nothing else was done either


def test_plan_names_the_backup_path(cfg):
    os.makedirs(link_of(cfg, 'atrio'))
    code, out = run(cfg, '--replace')
    assert code == 0 and os.path.join(cfg, 'atrio', 'backup-') in out


def test_failure_after_the_move_reports_changes_and_backup(fake_repo, cfg, monkeypatch):
    os.makedirs(link_of(cfg, 'atrio'))
    open(os.path.join(link_of(cfg, 'atrio'), 'mine.txt'), 'w').write('keep me')

    def boom(link, target):
        raise OSError('injected link failure')
    monkeypatch.setattr(install, 'make_link', boom)
    code, out = run_in(fake_repo, cfg, '--replace')
    assert code == 1
    assert 'FAILED' in out and 'injected link failure' in out
    assert 'while doing: move' in out
    assert 'moved ' in out and 'Backup folder:' in out
    found = [os.path.join(d, 'mine.txt') for d, _, fs in os.walk(os.path.join(cfg, 'atrio')) if 'mine.txt' in fs]
    assert len(found) == 1 and open(found[0]).read() == 'keep me'
    assert found[0].startswith(out.split('Backup folder: ')[1].splitlines()[0])


def test_installed_profile_carries_the_working_defaults(cfg):
    run(cfg)
    v = install.profile_values(open(os.path.join(cfg, 'atrio', 'LOCAL.md'), encoding='utf-8').read())
    assert v['python'] == sys.executable
    for s in v['seats'].values():
        assert s['context_window'] == 1000000 and s['autocompact'] == 400000


def test_uninstall_reports_a_partial_failure(cfg, monkeypatch):
    run(cfg)
    real, calls = install.remove_link, []

    def second_fails(link):
        calls.append(link)
        if len(calls) == 2:
            raise OSError('injected removal failure')
        real(link)
    monkeypatch.setattr(install, 'remove_link', second_fails)
    lines = []
    assert install.uninstall(REPO, cfg, out=lines.append) == 1
    out = '\n'.join(lines)
    assert 'FAILED: OSError: injected removal failure' in out
    names = install.skills_of(REPO)
    assert 'while removing: ' + link_of(cfg, names[1]) in out
    assert 'Removed before the failure:' in out and link_of(cfg, names[0]) in out
    assert not os.path.lexists(link_of(cfg, names[0]))
    assert os.path.lexists(link_of(cfg, names[1]))  # the failed one is still there


@pytest.mark.parametrize('what', ['install', 'uninstall'])
def test_config_folder_inside_the_checkout_is_refused(fake_repo, what):
    inside = os.path.join(fake_repo, 'cfg')
    before = tree(fake_repo)
    lines = []
    f = install.install if what == 'install' else install.uninstall
    assert f(fake_repo, inside, out=lines.append) == 1
    assert 'inside this checkout' in '\n'.join(lines)
    assert tree(fake_repo) == before and not os.path.exists(inside)


def test_fresh_install_lists_the_folders_it_created(cfg):
    code, out = run(cfg)
    assert code == 0
    assert 'created folder ' + os.path.join(cfg, 'skills') in out
    assert 'created folder ' + os.path.join(cfg, 'atrio') in out


def test_replace_plan_shows_where_a_link_points(cfg, tmp_path):
    other = tmp_path / 'other'
    other.mkdir()
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'atrio'), str(other))
    code, out = run(cfg, '--dry-run', '--replace')
    assert code == 0 and 'only the link moves' in out and os.path.realpath(str(other)) in out


# ---- two generations of names: the installer converges on the checkout it is run from ----------------------------

# The old generation's names are data here, as in install.GENERATIONS: the rename map and the name check leave both
# alone, or the installer cannot recognise an old install.
OLD, NEW = ('trio', 'ceo-trio'), ('atrio', 'atrio')


@pytest.fixture
def checkout(tmp_path):
    """A fixture checkout (never the real one) that can be put in either generation, in place, as a pull would."""
    import shutil
    src_skill = install.skills_of(REPO)[0]
    root = tmp_path / 'checkout'
    shutil.copytree(os.path.join(REPO, 'skills', src_skill), str(root / 'skills' / OLD[0]),
                    ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(os.path.join(REPO, 'skills', install.COMPACTION), str(root / 'skills' / install.COMPACTION),
                    ignore=shutil.ignore_patterns('__pycache__'))

    class Checkout:
        path = str(root)
        gen = OLD

        def put(self, gen):
            if gen != self.gen:
                os.rename(os.path.join(self.path, 'skills', self.gen[0]), os.path.join(self.path, 'skills', gen[0]))
                self.gen = gen

        def run(self, cfg, *args, old=None):
            lines = []
            code = install.install(self.path, cfg, replace='--replace' in args, dry_run='--dry-run' in args,
                                   out=lines.append, old_checkout=old)
            return code, '\n'.join(lines)
    return Checkout()


def profile_of(cfg, gen):
    return os.path.join(cfg, gen[1], 'LOCAL.md')


def test_fresh_install_in_each_generation(checkout, cfg):
    for gen in (OLD, NEW):
        c = cfg + '-' + gen[0]
        checkout.put(gen)
        code, out = checkout.run(c)
        assert code == 0, out
        assert os.path.isfile(os.path.join(link_of(c, gen[0]), 'SKILL.md'))
        assert os.path.isfile(os.path.join(link_of(c, install.COMPACTION), 'SKILL.md'))
        assert install.profile_values(open(profile_of(c, gen), encoding='utf-8').read())['python'] == sys.executable
        other = OLD if gen == NEW else NEW
        assert not os.path.lexists(link_of(c, other[0]))
        assert other[1] == gen[1] or not os.path.lexists(os.path.join(c, other[1]))


def test_old_install_new_checkout_migrates(checkout, cfg):
    assert checkout.run(cfg)[0] == 0
    prof = profile_of(cfg, OLD)
    open(prof, 'a').write('\nmy private notes\n')
    os.makedirs(os.path.join(cfg, 'ceo-trio', 'backup-20260101-000000'))
    open(os.path.join(cfg, 'ceo-trio', 'backup-20260101-000000', 'b.txt'), 'w').write('b')
    os.makedirs(os.path.join(cfg, 'ceo-trio', 'private'))
    text = open(prof, encoding='utf-8').read()
    checkout.put(NEW)  # the pull: the old link now dangles
    assert not os.path.exists(link_of(cfg, 'trio')) and os.path.lexists(link_of(cfg, 'trio'))
    code, out = checkout.run(cfg)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'trio'))
    assert install.classify(link_of(cfg, 'atrio'), os.path.join(checkout.path, 'skills', 'atrio')) == 'ours'
    assert install.classify(link_of(cfg, install.COMPACTION),
                            os.path.join(checkout.path, 'skills', install.COMPACTION)) == 'ours'
    assert not os.path.lexists(os.path.join(cfg, 'ceo-trio'))
    assert open(profile_of(cfg, NEW), encoding='utf-8').read() == text  # moved, not copied or edited
    assert os.path.isfile(os.path.join(cfg, 'atrio', 'backup-20260101-000000', 'b.txt'))
    assert os.path.isdir(os.path.join(cfg, 'atrio', 'private'))
    assert 'removed link' in out and 'renamed' in out
    assert checkout.run(cfg)[1].count('Nothing changed') == 1  # a second run changes nothing


def test_new_install_checkout_put_back_migrates_back(checkout, cfg):
    checkout.put(NEW)
    assert checkout.run(cfg)[0] == 0
    open(profile_of(cfg, NEW), 'a').write('\nnotes\n')
    text = open(profile_of(cfg, NEW), encoding='utf-8').read()
    checkout.put(OLD)  # the undo: the checkout goes back
    code, out = checkout.run(cfg)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'atrio')) and not os.path.lexists(os.path.join(cfg, 'atrio'))
    assert install.classify(link_of(cfg, 'trio'), os.path.join(checkout.path, 'skills', 'trio')) == 'ours'
    assert open(profile_of(cfg, OLD), encoding='utf-8').read() == text
    assert 'Nothing changed' in checkout.run(cfg)[1]


@pytest.mark.parametrize('gen', [OLD, NEW])
def test_already_right_changes_nothing(checkout, cfg, gen):
    checkout.put(gen)
    checkout.run(cfg)
    before = snapshot(cfg)
    code, out = checkout.run(cfg)
    assert code == 0 and 'Nothing changed' in out and snapshot(cfg) == before


def test_both_profile_folders_refuse_and_change_nothing(checkout, cfg):
    assert checkout.run(cfg)[0] == 0
    checkout.put(NEW)
    os.makedirs(os.path.join(cfg, 'atrio'))
    open(os.path.join(cfg, 'atrio', 'LOCAL.md'), 'w').write('already here')
    before = snapshot(cfg)
    code, out = checkout.run(cfg)
    assert code == 1 and 'Both profile folders exist' in out and 'Nothing was changed' in out
    assert snapshot(cfg) == before  # the old link stays, no new link, no rename
    assert os.path.lexists(link_of(cfg, 'trio')) and not os.path.lexists(link_of(cfg, 'atrio'))


def test_foreign_link_of_the_other_generation_is_reported_and_left(checkout, cfg, tmp_path):
    checkout.put(NEW)
    other = tmp_path / 'other'
    other.mkdir()
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'trio'), str(other))
    code, out = checkout.run(cfg)
    assert code == 0, out
    assert 'not ours' in out and link_of(cfg, 'trio') in out
    assert os.path.realpath(link_of(cfg, 'trio')) == os.path.realpath(str(other))
    assert os.path.isdir(str(other)) and os.path.lexists(link_of(cfg, 'atrio'))


def test_real_folder_of_the_other_generation_is_reported_and_left(checkout, cfg):
    checkout.put(NEW)
    os.makedirs(link_of(cfg, 'trio'))
    open(os.path.join(link_of(cfg, 'trio'), 'mine.txt'), 'w').write('keep me')
    code, out = checkout.run(cfg)
    assert code == 0 and 'not ours' in out
    assert open(os.path.join(link_of(cfg, 'trio'), 'mine.txt')).read() == 'keep me'


def test_a_link_to_another_checkout_is_not_ours(checkout, cfg, tmp_path):
    """A dangling link whose stored target is some other path is foreign too: the stored target decides."""
    import shutil
    checkout.put(NEW)
    gone = tmp_path / 'elsewhere'
    (gone / 'skills' / 'trio').mkdir(parents=True)
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'trio'), str(gone / 'skills' / 'trio'))
    shutil.rmtree(str(gone))
    assert os.path.lexists(link_of(cfg, 'trio')) and not os.path.exists(link_of(cfg, 'trio'))
    code, out = checkout.run(cfg)
    assert code == 0 and 'not ours' in out and os.path.lexists(link_of(cfg, 'trio'))


def test_failed_check_in_a_migration_changes_nothing(checkout, cfg, monkeypatch, tmp_path):
    checkout.run(cfg)
    checkout.put(NEW)
    before = snapshot(cfg)
    monkeypatch.setattr(install.shutil, 'which', lambda n: None if n == 'git' else str(tmp_path / n))
    code, out = checkout.run(cfg)
    assert code == 1 and 'Nothing was changed' in out and snapshot(cfg) == before


def test_checkout_with_both_or_neither_entry_skill_is_refused(checkout, cfg):
    os.makedirs(os.path.join(checkout.path, 'skills', 'atrio'))
    open(os.path.join(checkout.path, 'skills', 'atrio', 'SKILL.md'), 'w').write('x')
    code, out = checkout.run(cfg)
    assert code == 1 and 'both' in out and not os.path.exists(cfg)
    import shutil
    shutil.rmtree(os.path.join(checkout.path, 'skills', 'atrio'))
    shutil.rmtree(os.path.join(checkout.path, 'skills', 'trio'))
    code, out = checkout.run(cfg)
    assert code == 1 and 'neither' in out and not os.path.exists(cfg)


def test_migration_dry_run_prints_the_plan_and_changes_nothing(checkout, cfg):
    checkout.run(cfg)
    checkout.put(NEW)
    before = snapshot(cfg)
    code, out = checkout.run(cfg, '--dry-run')
    assert code == 0 and 'remove the old-generation link' in out and 'rename the profile folder' in out
    assert snapshot(cfg) == before


def test_old_checkout_option_remakes_links_into_the_renamed_folder(checkout, cfg, tmp_path):
    assert checkout.run(cfg)[0] == 0
    text = open(profile_of(cfg, OLD), encoding='utf-8').read()
    old_path = checkout.path
    new_path = str(tmp_path / 'checkout-renamed')
    os.rename(old_path, new_path)  # stage 2: the folder follows the new name; both links dangle
    checkout.path = new_path
    checkout.put(NEW)
    # without the option the links are someone else's
    before = snapshot(cfg)
    code, out = checkout.run(cfg)
    assert code == 1 and 'somewhere else' in out and snapshot(cfg) == before
    # with it, they are ours: the old-generation link goes, the others are remade
    code, out = checkout.run(cfg, old=old_path)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'trio'))
    for name in ('atrio', install.COMPACTION):
        assert install.classify(link_of(cfg, name), os.path.join(new_path, 'skills', name)) == 'ours'
    assert open(profile_of(cfg, NEW), encoding='utf-8').read() == text
    assert 'Nothing changed' in checkout.run(cfg, old=old_path)[1]


def test_old_checkout_option_same_generation(checkout, cfg, tmp_path):
    assert checkout.run(cfg)[0] == 0
    new_path = str(tmp_path / 'moved')
    old_path = checkout.path
    os.rename(old_path, new_path)
    checkout.path = new_path
    code, out = checkout.run(cfg, old=old_path)
    assert code == 0 and out.count('remake') == 2, out
    assert install.classify(link_of(cfg, 'trio'), os.path.join(new_path, 'skills', 'trio')) == 'ours'


def test_old_checkout_option_leaves_a_link_into_a_third_place(checkout, cfg, tmp_path):
    os.makedirs(os.path.join(cfg, 'skills'))
    third = tmp_path / 'third'
    third.mkdir()
    install.make_link(link_of(cfg, 'trio'), str(third))
    code, out = checkout.run(cfg, old=str(tmp_path / 'nowhere'))
    assert code == 1 and 'somewhere else' in out
    assert os.path.realpath(link_of(cfg, 'trio')) == os.path.realpath(str(third))


def test_uninstall_of_the_new_generation_keeps_its_meaning(checkout, cfg):
    checkout.put(NEW)
    checkout.run(cfg)
    lines = []
    assert install.uninstall(checkout.path, cfg, out=lines.append) == 0
    assert not os.path.lexists(link_of(cfg, 'atrio')) and not os.path.lexists(link_of(cfg, install.COMPACTION))
    assert os.path.isfile(profile_of(cfg, NEW))
    assert os.path.join(cfg, 'atrio') in '\n'.join(lines)


def test_cli_old_checkout_flag(checkout, cfg, tmp_path, capsys):
    assert install.main(['--config-dir', cfg, '--dry-run', '--from-checkout', '--old-checkout', str(tmp_path / 'x')]) == 0
    assert 'Dry run' in capsys.readouterr().out


@pytest.mark.parametrize('flag', [(), ('--replace',)])
def test_foreign_old_link_blocks_the_profile_rename(checkout, cfg, tmp_path, flag):
    checkout.run(cfg)
    checkout.put(NEW)
    install.remove_link(link_of(cfg, 'trio'))
    other = tmp_path / 'other'
    other.mkdir()
    install.make_link(link_of(cfg, 'trio'), str(other))
    before = snapshot(cfg)
    code, out = checkout.run(cfg, *flag)
    assert code == 1 and 'changes nothing, --replace or not' in out and 'Nothing was changed' in out
    assert '--uninstall' in out and '--old-checkout' in out and 'remove the link by hand' in out  # how to get past it
    assert snapshot(cfg) == before and os.path.isfile(profile_of(cfg, OLD))
    # the whole run: no new link, no new profile folder, no rename
    assert not os.path.lexists(link_of(cfg, 'atrio')) and not os.path.lexists(os.path.join(cfg, 'atrio'))
    assert not os.path.lexists(link_of(cfg, install.COMPACTION)) or install.classify(
        link_of(cfg, install.COMPACTION), os.path.join(checkout.path, 'skills', install.COMPACTION)) == 'ours'


def test_old_folder_with_only_backups_gets_a_profile_and_then_settles(checkout, cfg):
    os.makedirs(os.path.join(cfg, 'ceo-trio', 'backup-20260101-000000'))
    checkout.put(NEW)
    code, out = checkout.run(cfg)
    assert code == 0 and 'create profile' in out, out
    assert os.path.isdir(os.path.join(cfg, 'atrio', 'backup-20260101-000000')) and os.path.isfile(profile_of(cfg, NEW))
    assert not os.path.lexists(os.path.join(cfg, 'ceo-trio'))
    code, out = checkout.run(cfg)
    assert code == 0 and 'Nothing changed' in out


def test_failed_link_after_the_old_link_was_removed_reports_the_removal(checkout, cfg, monkeypatch):
    checkout.run(cfg)
    checkout.put(NEW)

    def boom(link, target):
        raise OSError('injected link failure')
    monkeypatch.setattr(install, 'make_link', boom)
    code, out = checkout.run(cfg)
    assert code == 1 and 'FAILED' in out
    assert 'removed link ' + link_of(cfg, 'trio') in out and 'renamed' in out
    assert 'Nothing had been changed' not in out


def test_broken_link_conflict_names_the_old_checkout_option(checkout, cfg, tmp_path):
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'trio'), str(tmp_path))
    code, out = checkout.run(cfg)
    assert code == 1 and '--old-checkout' in out


def test_no_values_block_check_reads_the_profile_before_the_rename(checkout, cfg):
    os.makedirs(os.path.join(cfg, 'ceo-trio'))
    open(os.path.join(cfg, 'ceo-trio', 'LOCAL.md'), 'w').write('my private notes\n')
    checkout.put(NEW)
    code, out = checkout.run(cfg)
    assert code == 0 and 'no "Values the tools read" block' in out


def test_uninstall_mentions_a_leftover_old_generation_link_of_ours(checkout, cfg):
    checkout.run(cfg)
    checkout.put(NEW)  # the old link now dangles; it is ours and uninstall of this generation leaves it, saying so
    lines = []
    assert install.uninstall(checkout.path, cfg, out=lines.append) == 0
    assert 'other generation' in '\n'.join(lines) and os.path.lexists(link_of(cfg, 'trio'))


# ---- N1-tail: the review's follow-ups --------------------------------------------------------------------------

def test_next_line_names_the_new_profile_path_after_a_migration(checkout, cfg):
    checkout.run(cfg)
    checkout.put(NEW)
    code, out = checkout.run(cfg)
    assert code == 0
    nxt = [l for l in out.splitlines() if l.startswith('Next:')][0]
    assert profile_of(cfg, NEW) in nxt and profile_of(cfg, OLD) not in nxt


def test_rename_failure_keeps_the_old_link_and_a_rerun_finishes(checkout, cfg, monkeypatch):
    checkout.run(cfg)
    checkout.put(NEW)
    real = os.rename

    def boom(a, b):
        raise PermissionError('injected: a handle is open in the folder')
    monkeypatch.setattr(install.os, 'rename', boom)
    code, out = checkout.run(cfg)
    assert code == 1 and 'FAILED' in out and 'Run the installer again to finish' in out
    assert os.path.lexists(link_of(cfg, 'trio'))  # the old link was not removed first
    assert os.path.isfile(profile_of(cfg, OLD))
    monkeypatch.setattr(install.os, 'rename', real)
    code, out = checkout.run(cfg)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'trio')) and os.path.isfile(profile_of(cfg, NEW))
    assert 'Nothing changed' in checkout.run(cfg)[1]


@pytest.mark.parametrize('flag', [(), ('--replace',)])
def test_real_folder_as_the_other_link_has_its_own_message(checkout, cfg, flag):
    checkout.run(cfg)
    checkout.put(NEW)
    install.remove_link(link_of(cfg, 'trio'))
    os.makedirs(link_of(cfg, 'trio'))
    open(os.path.join(link_of(cfg, 'trio'), 'mine.txt'), 'w').write('keep me')
    before = snapshot(cfg)
    code, out = checkout.run(cfg, *flag)
    assert code == 1 and 'move it away by hand' in out.lower() and 'Nothing was changed' in out
    assert '--uninstall' not in out
    assert snapshot(cfg) == before


def test_entry_skill_is_detected_by_its_skill_md(checkout, cfg):
    stray = os.path.join(checkout.path, 'skills', 'atrio')
    os.makedirs(stray)
    open(os.path.join(stray, 'stray.txt'), 'w').write('x')  # a folder without SKILL.md is not a generation
    assert install.detect_generation(checkout.path)[0] == OLD
    code, out = checkout.run(cfg)
    assert code == 0, out


def test_both_profile_folders_and_a_foreign_old_link_name_the_way_past(checkout, cfg, tmp_path):
    checkout.run(cfg)
    checkout.put(NEW)
    install.remove_link(link_of(cfg, 'trio'))
    other = tmp_path / 'other'
    other.mkdir()
    install.make_link(link_of(cfg, 'trio'), str(other))
    os.makedirs(os.path.join(cfg, 'atrio'))
    before = snapshot(cfg)
    code, out = checkout.run(cfg)
    assert code == 1 and 'Both profile folders exist' in out
    assert '--uninstall' in out and '--old-checkout' in out and 'remove the link by hand' in out
    assert snapshot(cfg) == before


# ---- releases: the installer installs a numbered release, not the live checkout ----------------------------------

GIT_ID = ['-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', '-c', 'commit.gpgsign=false',
          '-c', 'tag.gpgsign=false']


def git(repo, *args):
    r = install.run_git(['-C', repo] + GIT_ID + list(args), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


class ReleaseRepo:
    """A disposable git repository holding the real skills plus one extra skill, with `v2.3` tagged on a commit
    whose version file says 2.3. Never the real checkout: tags here are local to the fixture."""

    def __init__(self, root):
        import shutil
        self.path = str(root)
        shutil.copytree(os.path.join(REPO, 'skills'), os.path.join(self.path, 'skills'),
                        ignore=shutil.ignore_patterns('__pycache__'))
        os.makedirs(os.path.join(self.path, 'skills', 'extra-skill'))
        self.write('skills/extra-skill/SKILL.md', '---\nname: extra-skill\n---\n# extra\n')
        os.makedirs(os.path.join(self.path, 'skills', 'not-a-skill'))
        self.write('skills/not-a-skill/notes.txt', 'a folder with no SKILL.md is no skill')
        self.write('docs-only.txt', 'outside skills/: never delivered')
        self.write(install.VERSION_FILE, '# ATRIO releases\n\nversion: 2.3\n\n## Release 2.3\n')
        git(self.path, 'init', '-q')
        git(self.path, 'add', '-A')
        git(self.path, 'commit', '-q', '-m', 'release 2.3')
        git(self.path, 'tag', 'v2.3')

    def write(self, rel, text):
        p = os.path.join(self.path, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)

    def release(self, version, tag=None):
        """A new commit stating `version`, tagged `tag` (default v<version>)."""
        self.write(install.VERSION_FILE, '# ATRIO releases\n\nversion: %s\n\n## Release %s\n' % (version, version))
        git(self.path, 'add', '-A')
        git(self.path, 'commit', '-q', '-m', 'release ' + version)
        git(self.path, 'tag', tag or 'v' + version)

    def run(self, cfg, *args, tag=None):
        lines = []
        code = install.install_release(self.path, cfg, tag, replace='--replace' in args,
                                       dry_run='--dry-run' in args, out=lines.append)
        return code, '\n'.join(lines)


@pytest.fixture
def rel(tmp_path):
    return ReleaseRepo(tmp_path / 'clone')


def release_dir(cfg, tag='v2.3'):
    return os.path.join(cfg, install.RELEASES_DIR, tag)


def test_skills_of_lists_every_folder_with_a_skill_md(rel):
    names = install.skills_of(rel.path)
    held = {n for n in os.listdir(os.path.join(rel.path, 'skills'))
            if os.path.isfile(os.path.join(rel.path, 'skills', n, 'SKILL.md'))}  # whatever the fixture holds
    assert names[0] == 'atrio' and set(names) == held and 'extra-skill' in held
    assert 'not-a-skill' not in names


def test_install_from_a_release_links_every_skill_folder_and_says_which(rel, cfg):
    code, out = rel.run(cfg)
    assert code == 0, out
    assert 'Installing: release v2.3 (commit ' + git(rel.path, 'rev-parse', 'v2.3')[:10] in out
    assert 'Installed: release v2.3' in out
    for name in ('atrio', 'compaction-roleopt', 'extra-skill'):
        assert install.points_to(link_of(cfg, name), os.path.join(release_dir(cfg), 'skills', name))
        assert os.path.isfile(os.path.join(link_of(cfg, name), 'SKILL.md'))
    assert not os.path.lexists(link_of(cfg, 'not-a-skill'))
    assert os.path.isfile(os.path.join(cfg, 'atrio', 'LOCAL.md'))


def test_the_release_folder_holds_the_skills_and_a_marker_only(rel, cfg):
    assert rel.run(cfg)[0] == 0
    assert sorted(os.listdir(release_dir(cfg))) == sorted(['skills', install.MARKER])
    import json
    m = json.load(open(os.path.join(release_dir(cfg), install.MARKER), encoding='utf-8'))
    assert m['tag'] == 'v2.3' and m['commit'] == git(rel.path, 'rev-parse', 'v2.3^{commit}')
    assert m['skills_tree'] == git(rel.path, 'rev-parse', 'v2.3:skills')
    assert install.version_of(release_dir(cfg)) == '2.3'


def test_the_release_does_not_follow_the_checkout(rel, cfg):
    assert rel.run(cfg)[0] == 0
    rel.write('skills/atrio/SKILL.md', 'changed after the release was cut')  # the live files move on
    assert 'changed after' not in open(os.path.join(link_of(cfg, 'atrio'), 'SKILL.md'), encoding='utf-8').read()


def test_release_second_run_changes_nothing(rel, cfg):
    rel.run(cfg)
    before = snapshot(cfg)
    code, out = rel.run(cfg)
    assert code == 0 and 'Nothing changed' in out
    assert snapshot(cfg) == before


def test_release_dry_run_prints_the_plan_and_changes_nothing(rel, cfg):
    code, out = rel.run(cfg, '--dry-run')
    assert code == 0 and 'Dry run' in out and 'v2.3' in out
    assert 'link ' + link_of(cfg, 'extra-skill') in out
    assert not os.path.exists(cfg)


def test_release_dry_run_on_an_installed_machine_changes_nothing(rel, cfg):
    rel.run(cfg)
    before = snapshot(cfg)
    code, out = rel.run(cfg, '--dry-run')
    assert code == 0 and 'already linked, no change' in out
    assert snapshot(cfg) == before


def test_default_is_the_newest_release_and_the_old_one_stays_beside_it(rel, cfg):
    rel.run(cfg)
    rel.release('2.10')
    rel.release('2.4')
    code, out = rel.run(cfg)
    assert code == 0, out
    assert 'Installed: release v2.10' in out  # 2.10 is newer than 2.4: a number, not a string
    assert install.points_to(link_of(cfg, 'atrio'), os.path.join(release_dir(cfg, 'v2.10'), 'skills', 'atrio'))
    assert os.path.isdir(release_dir(cfg, 'v2.3'))  # the old release is left as it was


def test_going_back_to_an_older_release_by_name(rel, cfg):
    rel.release('2.4')
    assert rel.run(cfg)[0] == 0
    code, out = rel.run(cfg, tag='v2.3')
    assert code == 0, out
    assert install.points_to(link_of(cfg, 'atrio'), os.path.join(release_dir(cfg, 'v2.3'), 'skills', 'atrio'))
    assert install.points_to(link_of(cfg, 'extra-skill'), os.path.join(release_dir(cfg, 'v2.3'), 'skills', 'extra-skill'))


def test_the_live_checkout_link_moves_to_a_release_and_back(rel, cfg):
    lines = []
    assert install.install(rel.path, cfg, out=lines.append) == 0  # the old way: links into the checkout
    assert install.points_to(link_of(cfg, 'atrio'), os.path.join(rel.path, 'skills', 'atrio'))
    code, out = rel.run(cfg)  # no --replace needed: a link into this checkout is ours
    assert code == 0, out
    for name in install.skills_of(rel.path):
        assert install.points_to(link_of(cfg, name), os.path.join(release_dir(cfg), 'skills', name))
    code, out = rel.run(cfg, '--dry-run')
    assert 'Nothing' not in out and 'already linked' in out
    assert install.install(rel.path, cfg, out=lines.append) == 0  # the way back: --from-checkout
    for name in install.skills_of(rel.path):
        assert install.points_to(link_of(cfg, name), os.path.join(rel.path, 'skills', name))
    assert os.path.isdir(release_dir(cfg))  # the release folder stays; the way forward is one command


def test_no_release_tag_changes_nothing(tmp_path, cfg):
    r = ReleaseRepo(tmp_path / 'c2')
    git(r.path, 'tag', '-d', 'v2.3')
    code, out = r.run(cfg)
    assert code == 1 and 'no release tag' in out and not os.path.exists(cfg)


@pytest.mark.parametrize('bad', ['main', '../v2.3', 'v2', 'v2.3; echo', '-v2.3'])
def test_a_name_that_is_not_a_release_tag_is_refused(rel, cfg, bad):
    code, out = rel.run(cfg, tag=bad)
    assert code == 1 and 'not a release name' in out and not os.path.exists(cfg)


def test_an_unknown_release_is_refused(rel, cfg):
    code, out = rel.run(cfg, tag='v9.9')
    assert code == 1 and 'no release tag v9.9' in out and not os.path.exists(cfg)


def test_a_tag_that_disagrees_with_the_version_file_is_refused(rel, cfg):
    git(rel.path, 'tag', 'v2.5')  # same commit as v2.3: the file says 2.3
    code, out = rel.run(cfg, tag='v2.5')
    assert code == 1 and 'disagree' in out and not os.path.exists(cfg)


def test_a_release_without_a_version_file_is_refused(rel, cfg):
    os.remove(os.path.join(rel.path, install.VERSION_FILE))
    git(rel.path, 'add', '-A')
    git(rel.path, 'commit', '-q', '-m', 'drop the version file')
    git(rel.path, 'tag', 'v2.6')
    code, out = rel.run(cfg, tag='v2.6')
    assert code == 1 and 'no version' in out and not os.path.exists(cfg)


def test_a_conflict_extracts_nothing(rel, cfg):
    os.makedirs(link_of(cfg, 'atrio'))
    open(os.path.join(link_of(cfg, 'atrio'), 'mine.txt'), 'w').write('keep me')
    before = snapshot(cfg)
    code, out = rel.run(cfg)
    assert code == 1 and 'CONFLICT' in out
    assert snapshot(cfg) == before and not os.path.exists(os.path.join(cfg, install.RELEASES_DIR))


def test_replace_backs_up_and_links_to_the_release(rel, cfg):
    os.makedirs(link_of(cfg, 'atrio'))
    open(os.path.join(link_of(cfg, 'atrio'), 'mine.txt'), 'w').write('keep me')
    code, out = rel.run(cfg, '--replace')
    assert code == 0, out
    assert install.points_to(link_of(cfg, 'atrio'), os.path.join(release_dir(cfg), 'skills', 'atrio'))
    found = [d for d, _, fs in os.walk(os.path.join(cfg, 'atrio')) if 'mine.txt' in fs]
    assert len(found) == 1


def test_a_link_elsewhere_is_still_refused_for_a_release(rel, cfg, tmp_path):
    other = tmp_path / 'other'
    other.mkdir()
    os.makedirs(os.path.join(cfg, 'skills'))
    install.make_link(link_of(cfg, 'atrio'), str(other))
    code, out = rel.run(cfg)
    assert code == 1 and 'somewhere else' in out
    assert not os.path.exists(os.path.join(cfg, install.RELEASES_DIR))


def test_a_moved_tag_is_refused_and_the_installed_release_untouched(rel, cfg):
    rel.run(cfg)
    before = snapshot(cfg)
    rel.write('skills/atrio/extra.txt', 'x')
    git(rel.path, 'add', '-A')
    git(rel.path, 'commit', '-q', '-m', 'later')
    git(rel.path, 'tag', '-f', 'v2.3')  # a release tag moved on: never allowed to change what is installed
    code, out = rel.run(cfg)
    assert code == 1 and 'different commit' in out
    assert snapshot(cfg) == before


def test_a_folder_that_is_not_ours_where_a_release_belongs_is_refused(rel, cfg):
    os.makedirs(release_dir(cfg))
    code, out = rel.run(cfg)
    assert code == 1 and 'not a folder this installer made' in out
    assert not os.path.exists(link_of(cfg, 'atrio'))


def test_a_failed_extraction_publish_reports_and_changes_no_link(rel, cfg, monkeypatch):
    def boom(*a, **k):
        raise OSError('injected copy failure')
    monkeypatch.setattr(install.shutil, 'copytree', boom)
    code, out = rel.run(cfg)
    assert code == 1 and 'FAILED' in out and 'injected copy failure' in out
    assert not os.path.lexists(link_of(cfg, 'atrio'))


def test_uninstall_removes_release_links_and_keeps_the_releases(rel, cfg, tmp_path):
    rel.run(cfg)
    foreign = link_of(cfg, 'something-else')
    os.makedirs(foreign)
    lines = []
    assert install.uninstall(rel.path, cfg, out=lines.append) == 0
    for name in ('atrio', 'compaction-roleopt', 'extra-skill'):
        assert not os.path.lexists(link_of(cfg, name))
    assert os.path.isfile(os.path.join(release_dir(cfg), 'skills', 'atrio', 'SKILL.md'))
    assert os.path.isdir(foreign)
    assert install.RELEASES_DIR in '\n'.join(lines)


def test_uninstall_removes_a_link_to_a_skill_the_checkout_no_longer_holds(rel, cfg):
    rel.run(cfg)
    import shutil
    shutil.rmtree(os.path.join(rel.path, 'skills', 'extra-skill'))  # the checkout moved on; the release has it
    assert install.uninstall(rel.path, cfg, out=lambda s: None) == 0
    assert not os.path.lexists(link_of(cfg, 'extra-skill'))


# ---- a skill the tree being linked does not have --------------------------------------------------------------

def from_checkout(rel, cfg, dry_run=False):
    lines = []
    code = install.install(rel.path, cfg, dry_run=dry_run, out=lines.append)
    return code, '\n'.join(lines)


def drop_skill(rel, name='extra-skill'):
    import shutil
    shutil.rmtree(os.path.join(rel.path, 'skills', name))


def test_the_way_back_takes_away_a_skill_the_checkout_no_longer_has(rel, cfg):
    assert rel.run(cfg)[0] == 0
    drop_skill(rel)
    gone = link_of(cfg, 'extra-skill')
    before = snapshot(cfg)
    code, out = from_checkout(rel, cfg, dry_run=True)
    assert code == 0 and 'remove the link ' + gone in out, out
    assert snapshot(cfg) == before
    code, out = from_checkout(rel, cfg)
    assert code == 0 and 'removed link ' + gone in out, out
    assert not os.path.lexists(gone)
    assert os.path.isfile(os.path.join(release_dir(cfg), 'skills', 'extra-skill', 'SKILL.md'))
    code, out = from_checkout(rel, cfg)
    assert code == 0 and 'Nothing changed' in out and 'extra-skill' not in out, out


def test_a_release_takes_away_a_skill_it_does_not_have(rel, cfg):
    rel.write('skills/newer-skill/SKILL.md', '---\nname: newer-skill\n---\n')  # in the checkout, not in v2.3
    assert from_checkout(rel, cfg)[0] == 0
    gone = link_of(cfg, 'newer-skill')
    before = snapshot(cfg)
    code, out = rel.run(cfg, '--dry-run')
    assert code == 0 and 'remove the link ' + gone in out, out
    assert snapshot(cfg) == before
    code, out = rel.run(cfg)
    assert code == 0 and 'removed link ' + gone in out, out
    assert not os.path.lexists(gone)
    assert os.path.isfile(os.path.join(rel.path, 'skills', 'newer-skill', 'SKILL.md'))


def test_a_link_into_a_release_folder_removed_by_hand_is_taken_away(rel, cfg):
    drop_skill(rel)
    rel.release('2.4')
    assert rel.run(cfg)[0] == 0
    # what an older installer left behind: a link into v2.3, whose folder is gone now
    old = os.path.join(release_dir(cfg, 'v2.3'), 'skills', 'extra-skill')
    os.makedirs(old)
    install.make_link(link_of(cfg, 'extra-skill'), old)
    import shutil
    shutil.rmtree(release_dir(cfg, 'v2.3'))
    code, out = from_checkout(rel, cfg)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'extra-skill'))


@pytest.mark.parametrize('what', ['folder', 'elsewhere', 'other-config', 'chain'])
def test_what_is_not_our_link_stays_and_is_named(rel, cfg, tmp_path, what):
    assert rel.run(cfg)[0] == 0
    drop_skill(rel)
    path = link_of(cfg, 'extra-skill')
    install.remove_link(path)
    if what == 'folder':
        os.makedirs(path)
    else:
        target = tmp_path / 'theirs'
        if what == 'other-config':  # the same shape as ours, in another config folder
            target = tmp_path / 'other' / install.RELEASES_DIR / 'v2.3' / 'skills' / 'extra-skill'
        os.makedirs(str(target))
        if what == 'chain':  # their link, which leads on into our release
            target.rmdir()
            install.make_link(str(target), os.path.join(release_dir(cfg), 'skills', 'extra-skill'))
        install.make_link(path, str(target))
    code, out = from_checkout(rel, cfg)
    assert code == 0, out
    assert os.path.lexists(path)
    assert 'note  ' + path in out and 'remove the link' not in out, out


def test_our_release_under_another_name_stays_and_is_named(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    alias, mine = link_of(cfg, 'my-alias'), link_of(cfg, 'my-own')
    install.make_link(alias, os.path.join(release_dir(cfg), 'skills', 'extra-skill'))
    os.makedirs(str(tmp_path / 'own'))
    install.make_link(mine, str(tmp_path / 'own'))
    code, out = from_checkout(rel, cfg)
    assert code == 0, out
    assert os.path.lexists(alias) and 'note  ' + alias in out
    assert os.path.lexists(mine) and mine not in out  # nothing to do with us: not mentioned


@pytest.mark.parametrize('of', ['release', 'releases-folder', 'inside-releases', 'checkout'])
def test_a_link_through_the_users_own_alias_stays_and_is_named(rel, cfg, tmp_path, of):
    assert rel.run(cfg)[0] == 0
    path, alias = link_of(cfg, 'extra-skill'), str(tmp_path / 'my-alias')
    install.remove_link(path)
    if of == 'checkout':
        install.make_link(alias, rel.path)
        target = os.path.join(alias, 'skills', 'extra-skill')
    elif of == 'releases-folder':
        install.make_link(alias, os.path.join(cfg, install.RELEASES_DIR))
        target = os.path.join(alias, 'v2.3', 'skills', 'extra-skill')
    else:
        if of == 'inside-releases':
            alias = os.path.join(cfg, install.RELEASES_DIR, 'latest')
        install.make_link(alias, release_dir(cfg))
        target = os.path.join(alias, 'skills', 'extra-skill')
    install.make_link(path, target)
    drop_skill(rel)
    if of == 'checkout':
        os.makedirs(os.path.join(rel.path, 'skills', 'extra-skill'))  # there, but no skill: no SKILL.md
    code, out = from_checkout(rel, cfg)
    assert code == 0, out
    assert os.path.lexists(path) and 'note  ' + path in out and 'remove the link' not in out, out


def test_a_relative_target_is_never_ours(rel, cfg, monkeypatch):
    assert rel.run(cfg)[0] == 0
    drop_skill(rel)
    path, real = link_of(cfg, 'extra-skill'), os.readlink
    relative = os.path.join('..', install.RELEASES_DIR, 'v2.3', 'skills', 'extra-skill')  # reads as ours by text
    monkeypatch.setattr(os, 'readlink', lambda p, *a, **k: relative if p == path else real(p, *a, **k))
    code, out = from_checkout(rel, cfg, dry_run=True)
    assert code == 0 and 'note  ' + path in out and 'remove the link' not in out, out


def test_a_config_folder_reached_through_an_alias_is_still_ours(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    drop_skill(rel)
    alias = str(tmp_path / 'cfg-alias')
    install.make_link(alias, cfg)
    code, out = from_checkout(rel, alias)
    assert code == 0, out
    assert not os.path.lexists(link_of(cfg, 'extra-skill'))


def test_a_link_into_another_clone_stays_and_is_named(rel, cfg, tmp_path):
    drop_skill(rel)
    rel.release('2.4')
    assert rel.run(cfg)[0] == 0
    other = tmp_path / 'clone2' / 'skills'
    for name in ('atrio', 'their-old-skill'):
        os.makedirs(str(other / name))
        (other / name / 'SKILL.md').write_text('x')
    path = link_of(cfg, 'their-old-skill')
    install.make_link(path, str(other / 'their-old-skill'))
    code, out = from_checkout(rel, cfg)
    assert code == 0 and os.path.lexists(path) and 'note  ' + path in out, out


def test_a_link_kept_in_doubt_is_not_called_someone_elses(rel, cfg, tmp_path):
    os.makedirs(cfg)
    alias = str(tmp_path / 'cfg-alias')
    install.make_link(alias, cfg)
    assert rel.run(alias)[0] == 0  # the installer made it, under another spelling of the config folder
    drop_skill(rel)
    path = link_of(cfg, 'extra-skill')
    before = snapshot(cfg)
    code, out = from_checkout(rel, cfg)  # the links to skills still there cannot be told either: left, so no install
    assert code == 1 and snapshot(cfg) == before and '--replace' in out, out
    for name in install.skills_of(rel.path):
        install.remove_link(link_of(cfg, name))
    code, out = from_checkout(rel, cfg)
    assert code == 0 and os.path.lexists(path), out
    assert 'note  %s is not known to be a link this installer made' % path in out, out


def test_a_broken_link_to_a_skill_of_its_name_is_named(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    named, silent = link_of(cfg, 'left-behind'), link_of(cfg, 'my-broken')
    for path, target in ((named, tmp_path / 'gone' / 'skills' / 'left-behind'), (silent, tmp_path / 'gone' / 'mine')):
        os.makedirs(str(target))
        install.make_link(path, str(target))
        target.rmdir()
    code, out = from_checkout(rel, cfg)
    assert code == 0 and os.path.lexists(named) and os.path.lexists(silent), out
    assert 'note  ' + named in out and silent not in out, out


def test_the_old_skill_stays_until_the_new_links_are_made(rel, cfg, monkeypatch):
    assert rel.run(cfg)[0] == 0
    drop_skill(rel)

    def boom(link, target):
        raise OSError('no links today')
    monkeypatch.setattr(install, 'make_link', boom)
    code, out = from_checkout(rel, cfg)
    assert code == 1, out
    assert os.path.lexists(link_of(cfg, 'extra-skill'))


def test_release_config_folder_inside_the_checkout_is_refused(rel):
    inside = os.path.join(rel.path, 'cfg')
    code, out = rel.run(inside)
    assert code == 1 and 'inside this checkout' in out and not os.path.exists(inside)


def test_cli_installs_a_release_and_from_checkout_is_exclusive(rel, cfg, monkeypatch, capsys):
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    assert install.main(['--config-dir', cfg, '--release', 'v2.3']) == 0
    assert 'Installed: release v2.3' in capsys.readouterr().out
    with pytest.raises(SystemExit):
        install.main(['--config-dir', cfg, '--release', 'v2.3', '--from-checkout'])


def test_cli_from_checkout_says_it_is_not_a_release(rel, cfg, monkeypatch, capsys):
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    assert install.main(['--config-dir', cfg, '--from-checkout']) == 0
    out = capsys.readouterr().out
    assert 'This is not a release' in out and 'version file: 2.3' in out
    assert not os.path.exists(os.path.join(cfg, install.RELEASES_DIR))


def test_the_real_version_file_is_well_formed():
    v = install.version_of(REPO)
    assert v and install.TAG_RE.match('v' + v)


@pytest.mark.parametrize('flag', [(), ('--replace',)])
def test_release_install_never_moves_a_skills_folder_linked_into_the_checkout(rel, cfg, flag):
    os.makedirs(cfg)
    install.make_link(os.path.join(cfg, 'skills'), os.path.join(rel.path, 'skills'))
    before = tree(rel.path)
    code, out = rel.run(cfg, *flag)
    assert code == 1 and 'inside this checkout' in out and 'never moved' in out
    assert tree(rel.path) == before
    assert not os.path.exists(os.path.join(cfg, 'atrio'))
    assert not os.path.exists(os.path.join(cfg, install.RELEASES_DIR))


def test_cli_default_without_any_release_tag_installs_from_the_checkout(rel, cfg, monkeypatch, capsys):
    git(rel.path, 'tag', '-d', 'v2.3')
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    assert install.main(['--config-dir', cfg]) == 0
    out = capsys.readouterr().out
    assert 'No release is tagged yet, so this installs from this checkout.' in out
    assert 'This is not a release' in out
    assert install.points_to(link_of(cfg, 'atrio'), os.path.join(rel.path, 'skills', 'atrio'))
    assert not os.path.exists(os.path.join(cfg, install.RELEASES_DIR))


def test_cli_release_with_a_missing_tag_still_refuses_in_an_untagged_repository(rel, cfg, monkeypatch, capsys):
    git(rel.path, 'tag', '-d', 'v2.3')
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    assert install.main(['--config-dir', cfg, '--release', 'v2.3']) == 1
    out = capsys.readouterr().out
    assert 'no release tag v2.3' in out and 'No release is tagged yet' not in out
    assert not os.path.exists(cfg)


def test_cli_default_in_a_tagged_repository_installs_the_release_with_no_notice(rel, cfg, monkeypatch, capsys):
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    assert install.main(['--config-dir', cfg]) == 0
    out = capsys.readouterr().out
    assert 'Installed: release v2.3' in out and 'No release is tagged yet' not in out


# ---- a user's own link that reaches one of our skills ----------------------------------------------------------

SENTENCE = 'is not known to be a link this installer made'


def uninstall_lines(repo, cfg):
    lines = []
    assert install.uninstall(repo, cfg, out=lines.append) == 0
    return '\n'.join(lines)


def named(out, path):
    """The lines of `out` that name `path` itself as a link that stays."""
    return [l for l in out.splitlines() if path + ' ' in l and SENTENCE in l]


def users_links(rel, cfg, tmp_path):
    """Links of the user's own, each reaching one of our skills: a second name, a chain through their own link under
    our skill's name and under another, and one that goes through our own link."""
    alias = str(tmp_path / 'my-alias')
    install.make_link(alias, release_dir(cfg))
    second, chain_ours_name, chain, through = (link_of(cfg, n) for n in ('mine', 'extra-skill', 'mine-2', 'mine-3'))
    install.make_link(second, os.path.join(release_dir(cfg), 'skills', 'atrio'))
    install.remove_link(chain_ours_name)
    install.make_link(chain_ours_name, os.path.join(alias, 'skills', 'extra-skill'))
    install.make_link(chain, os.path.join(alias, 'skills', 'atrio'))
    install.make_link(through, link_of(cfg, 'atrio'))
    return [second, chain_ours_name, chain, through]


def test_uninstall_keeps_and_names_every_link_the_user_made(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    theirs = users_links(rel, cfg, tmp_path)
    out = uninstall_lines(rel.path, cfg)
    for path in theirs:
        assert os.path.lexists(path) and len(named(out, path)) == 1, out
    for name in ('atrio', install.COMPACTION):  # ours go, whatever the user hung on them
        assert not os.path.lexists(link_of(cfg, name)), out


def test_install_keeps_and_names_every_link_the_user_made(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    theirs = users_links(rel, cfg, tmp_path)
    stored = {p: os.readlink(p) for p in theirs}
    before = snapshot(cfg)
    for flags in (('--dry-run',), ()):
        code, out = rel.run(cfg, *flags)
        assert code == 0, out
        for path in theirs:
            assert len(named(out, path)) == 1, out
        assert link_of(cfg, 'extra-skill') + ' already linked' not in out
        assert snapshot(cfg) == before and {p: os.readlink(p) for p in theirs} == stored


def test_a_users_link_into_an_older_release_is_not_remade(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    rel.release('2.4')
    alias, path = str(tmp_path / 'my-alias'), link_of(cfg, 'atrio')
    install.make_link(alias, release_dir(cfg))
    install.remove_link(path)
    install.make_link(path, os.path.join(alias, 'skills', 'atrio'))
    stored, before = os.readlink(path), snapshot(cfg)
    for flags in (('--dry-run',), ()):
        code, out = rel.run(cfg, *flags)
        assert code == 1 and named(out, path) and 'remake ' + path not in out, out
        assert os.readlink(path) == stored and snapshot(cfg) == before


def test_a_users_link_of_the_other_generation_is_not_removed(checkout, cfg, tmp_path):
    assert checkout.run(cfg)[0] == 0
    alias, path = str(tmp_path / 'my-alias'), link_of(cfg, 'trio')
    install.make_link(alias, checkout.path)
    install.remove_link(path)
    install.make_link(path, os.path.join(alias, 'skills', 'trio'))
    out = uninstall_lines(checkout.path, cfg)
    assert os.path.lexists(path) and len(named(out, path)) == 1, out
    checkout.put(NEW)
    os.makedirs(os.path.join(alias, 'skills', 'trio'))  # their link still reaches a folder of the checkout
    import shutil
    shutil.rmtree(os.path.join(cfg, 'ceo-trio'))  # with no old profile the run goes on
    code, out = checkout.run(cfg)
    assert code == 0 and os.path.lexists(path) and named(out, path) and 'old-generation link' not in out, out


def test_uninstall_takes_a_name_in_another_case_once(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    ours, alias = link_of(cfg, 'Atrio'), str(tmp_path / 'my-alias')
    os.rename(link_of(cfg, 'atrio'), ours)
    if not os.path.lexists(link_of(cfg, 'atrio')):
        pytest.skip('this file system tells the two names apart')
    install.make_link(alias, release_dir(cfg))
    theirs = link_of(cfg, 'Extra-Skill')
    install.remove_link(link_of(cfg, 'extra-skill'))
    install.make_link(theirs, os.path.join(alias, 'skills', 'extra-skill'))
    out = uninstall_lines(rel.path, cfg)
    assert not os.path.lexists(ours) and os.path.lexists(theirs), out
    assert len([l for l in out.splitlines() if SENTENCE in l and 'extra-skill' in l.lower()]) == 1, out


def test_links_that_stay_are_not_listed_as_removed(rel, cfg, tmp_path):
    assert rel.run(cfg)[0] == 0
    mine = link_of(cfg, 'mine')
    install.make_link(mine, os.path.join(release_dir(cfg), 'skills', 'atrio'))
    lines = uninstall_lines(rel.path, cfg).splitlines()
    head = next(i for i, l in enumerate(lines) if l.startswith('Left'))
    assert 'remove it by hand if you do not want it' in lines[head], lines
    assert head < next(i for i, l in enumerate(lines) if mine + ' ' in l), lines


def test_uninstall_dry_run_changes_nothing_and_says_what_the_real_run_does(rel, cfg, tmp_path, capsys, monkeypatch):
    assert rel.run(cfg)[0] == 0
    install.make_link(link_of(cfg, 'mine'), os.path.join(release_dir(cfg), 'skills', 'atrio'))
    monkeypatch.setattr(install, 'repo_root', lambda: rel.path)
    before = snapshot(cfg)
    assert install.main(['--config-dir', cfg, '--uninstall', '--dry-run']) == 0
    dry = capsys.readouterr().out
    assert snapshot(cfg) == before
    assert install.main(['--config-dir', cfg, '--uninstall']) == 0
    real = capsys.readouterr().out
    assert not os.path.lexists(link_of(cfg, 'atrio'))
    assert dry == real.replace('Removed:', 'Would remove:') + 'Dry run: nothing was changed.\n'
