#!/usr/bin/env python3
"""Install, update-check or remove ATRIO's skills in a Claude Code config folder, from a numbered release.

Usage:  <python> install.py [--release vX.Y | --from-checkout] [--replace] [--dry-run] [--config-dir DIR]
                            [--old-checkout PATH]
        <python> install.py --uninstall [--config-dir DIR]

It installs a release, not the live checkout: the skills folder of a release tag (vX.Y) of the checkout it is run
from is extracted into <config>/atrio-releases/<tag> (the newest tag, or the one --release names), and every folder
under skills/ that holds a SKILL.md (the entry skill, skills/trio or skills/atrio, see GENERATIONS, and the others)
is linked from there into <config>/skills (a directory junction on Windows, a symbolic link elsewhere). It says which
release it installed. A release folder is never changed once made; a later release goes beside it.
--from-checkout links the checkout's own skills instead, for development only.
It creates the profile <config>/<profile folder>/LOCAL.md from the entry skill's LOCAL.example.md when no profile
exists.

It knows two generations of names and converges the machine on the generation of the checkout it is run from:
the other generation's skill link is removed when it is ours, and the other generation's profile folder is
renamed to this generation's name as one rename. Run in the old checkout again, it migrates back.
--old-checkout PATH names a checkout folder that was renamed: links that point into it count as ours and are remade (or removed, when
what is installed has no such skill).
If the other generation's skill path holds something that is not ours (another install's link, or a real folder)
and its profile folder exists, the whole run changes nothing, with or without --replace: a link, a profile or a
rename made now would leave two profile folders for the next run. The message says how to get past it.

A link is ours only if the target it stores is, as text, one this installer writes: the skill of the link's own name in
this checkout, in a renamed one (--old-checkout) or in a release folder of this config folder. Only such a link is
remade or removed. A link of yours that reaches one of our skills by any other road (a second name, a link of your own
in between, a relative target) is left and named. A link with exactly the name and target of ours cannot be told apart
and counts as ours.

A link of ours to a skill that the tree being installed does not have (removed or renamed since) is removed, on the
way to a release and on the way back; anything not known to be a link we made stays.

It checks everything and prints the plan before it changes anything; a failed check changes nothing. It never
edits an existing profile, settings or hooks, and it never deletes what it did not make. Standard library only.
"""
import argparse
import datetime
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

# The two generations of names: (entry skill, profile folder in the config folder). The old row goes when the
# first release after the rename is out.
# The rename map and the name check must leave this table, old row included, alone: without the old row the
# installer cannot recognise an old install and refuses at the cut-over.
GENERATIONS = (('trio', 'ceo-trio'), ('atrio', 'atrio'))
COMPACTION = 'compaction-roleopt'
MIN_PYTHON = (3, 13)
MIN_CLAUDE = (2, 1, 340)  # the lowest version the harness facts were verified on
PROFILE_HEADING = '## Values the tools read'
PLACEHOLDER = '<full path of the interpreter>'
RELEASES_DIR = 'atrio-releases'  # in the config folder: one folder per installed release, named by its tag
MARKER = '.atrio-release.json'  # in each release folder: the tag, its commit and the skills tree it was made from
VERSION_FILE = os.path.join('skills', 'atrio', 'RELEASE.md')  # the version and the notes, inside the payload
TAG_RE = re.compile(r'^v(\d+)\.(\d+)(?:\.(\d+))?$')
IS_WINDOWS = os.name == 'nt'


def repo_root():
    return os.path.dirname(os.path.abspath(__file__))


def config_dir(override=None):
    """The one place that resolves the Claude Code config folder."""
    d = override or os.environ.get('CLAUDE_CONFIG_DIR') or os.path.join(os.path.expanduser('~'), '.claude')
    return os.path.abspath(d)


def _same(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def is_link(path):
    if os.path.islink(path):
        return True
    return bool(getattr(os.path, 'isjunction', lambda p: False)(path))


def _inside(path, root):
    p, r = os.path.normcase(os.path.realpath(path)), os.path.normcase(os.path.realpath(root))
    try:
        return os.path.commonpath([p, r]) == r
    except ValueError:  # different drives
        return False


def detect_generation(repo):
    """(this, other): the generation whose entry skill this checkout holds, and the other one.

    Raises ValueError when the checkout holds both entry skills or neither: it cannot say which to converge on."""
    have = [g for g in GENERATIONS if os.path.isfile(os.path.join(repo, 'skills', g[0], 'SKILL.md'))]
    if len(have) != 1:
        raise ValueError('this checkout holds %s of skills/%s/SKILL.md: cannot tell which generation of names it is'
                         % ('both' if have else 'neither', ' and skills/'.join(g[0] for g in GENERATIONS)))
    this = have[0]
    return this, [g for g in GENERATIONS if g is not this][0]


def skills_of(repo):
    """The names of the skills this tree installs: its entry skill first, then every other folder under skills/
    that holds a SKILL.md, in name order. A new skill needs no change here."""
    entry = detect_generation(repo)[0][0]
    root = os.path.join(repo, 'skills')
    others = sorted(n for n in os.listdir(root)
                    if n != entry and os.path.isfile(os.path.join(root, n, 'SKILL.md')))
    return tuple([entry] + others)


def release_roots(cfg):
    """The release folders already in this config folder: links into them are ours."""
    base = os.path.join(cfg, RELEASES_DIR)
    try:
        return [os.path.join(base, d) for d in sorted(os.listdir(base)) if os.path.isdir(os.path.join(base, d))]
    except OSError:
        return []


def _norm(p):
    return os.path.normcase(os.path.abspath(p))


def link_target(link):
    """The target stored in a link or junction, readable even when it dangles; None if it cannot be read."""
    try:
        t = os.readlink(link)
    except OSError:
        return None
    if t.startswith('\\\\?\\'):
        t = t[4:]
    return os.path.join(os.path.dirname(link), t)  # join keeps an absolute `t` as it is


def points_to(link, target):
    """True when `link` is a link whose stored target is `target` (a path, which need not exist)."""
    if not is_link(link):
        return False
    t = link_target(link)
    return (t is not None and _norm(t) == _norm(target)) or _same(link, target)


def classify(link, target, repo=None):
    """What stands at `link`: 'absent', 'ours' (a link to `target`), 'other-link', 'in-checkout' or 'folder'.

    'in-checkout' is a real path that resolves into this checkout, for example when the config folder's `skills`
    is itself a link to the checkout's `skills`: the thing there is the checkout's own folder, never to be moved.
    """
    if not os.path.lexists(link):
        return 'absent'
    if is_link(link):
        return 'ours' if _same(link, target) else 'other-link'
    if _same(link, target) or (repo and _inside(link, repo)):
        return 'in-checkout'
    return 'folder'


def made_for(link, name, cfg, checkouts):
    """True when the target `link` stores is, as text, one this installer writes: skills/`name` of one of
    `checkouts`, or of a release folder of this config folder, there or not. Nothing in the target is resolved (only
    the case rule of the system applies), so a relative target, or one that goes through any other link, does not count as ours.
    The config folder alone may be spelled two ways: as given, or as its real path."""
    try:
        t = os.readlink(link)
    except OSError:
        return False
    if t.startswith('\\\\?\\'):
        t = t[4:]
    if not os.path.isabs(t):
        return False
    wanted = [os.path.join(r, 'skills', name) for r in checkouts]
    tag = os.path.basename(os.path.dirname(os.path.dirname(t)))
    if TAG_RE.match(tag):
        wanted += [os.path.join(c, RELEASES_DIR, tag, 'skills', name) for c in (cfg, os.path.realpath(cfg))]
    return os.path.normcase(t) in [os.path.normcase(w) for w in wanted]


def into_atrio(link):
    """True when `link` leads to a skill of some ATRIO tree, a clone or a release folder. Only for naming it."""
    t = link_target(link)
    if t is None or os.path.basename(os.path.dirname(os.path.normpath(t))) != 'skills':
        return False
    root = os.path.dirname(os.path.dirname(os.path.normpath(t)))
    return (os.path.isfile(os.path.join(root, MARKER))
            or any(os.path.isfile(os.path.join(root, 'skills', g[0], 'SKILL.md')) for g in GENERATIONS))


def broken_skill_link(link, name):
    """True when `link` leads nowhere and its stored target ends in skills/`name`: perhaps one of ours, left behind by
    a renamed checkout. Only for naming it."""
    t = link_target(link)
    if t is None or os.path.exists(link):
        return False
    tail = os.path.join('skills', name)
    return os.path.normcase(os.path.normpath(t)).endswith(os.path.normcase(os.sep + tail))


def reaches_skill(link, roots):
    """True when `link` leads, by whatever road, to a skill of one of `roots` or of another ATRIO tree."""
    return any(_inside(link, os.path.join(r, 'skills')) for r in roots) or into_atrio(link)


NOT_KNOWN = '%s is not known to be a link this installer made'
REACHES = NOT_KNOWN + ', though it reaches a skill of ATRIO.'


def plan_gone(cfg, keep, roots, checkouts):
    """(actions, notes) for what stands in <config>/skills under a name not in `keep`: a link we made is removed;
    anything else that carries one of our skills' names, leads into one of `roots` or another ATRIO tree, or is a
    broken link to a skills/<its name>, stays and is named. The rest is none of our business. `checkouts`: see made_for. Reads only."""
    sdir = os.path.join(cfg, 'skills')
    if not os.path.isdir(sdir):
        return [], []
    keep = {os.path.normcase(n) for n in keep}
    ours_names = set()
    for r in roots:
        d = os.path.join(r, 'skills')
        if os.path.isdir(d):
            ours_names.update(os.path.normcase(n) for n in os.listdir(d)
                              if os.path.isfile(os.path.join(d, n, 'SKILL.md')))
    actions, notes = [], []
    for name in sorted(os.listdir(sdir)):
        path = os.path.join(sdir, name)
        if os.path.normcase(name) in keep:
            continue
        if is_link(path) and made_for(path, name, cfg, checkouts):
            actions.append(('unlink-gone', name, path))
        elif is_link(path) and reaches_skill(path, roots):
            notes.append(REACHES % path + ' Left as it is.')
        elif os.path.normcase(name) in ours_names or is_link(path) and (
                broken_skill_link(path, name) or any(_inside(path, r) for r in roots)):
            notes.append(NOT_KNOWN % path + ', and what is installed now has no skill of that name. Left as it is.')
    return actions, notes


def make_link(link, target):
    if IS_WINDOWS:
        try:
            import _winapi
            _winapi.CreateJunction(target, link)
            return
        except (ImportError, AttributeError):
            pass
        r = subprocess.run(['cmd', '/c', 'mklink', '/J', link, target], capture_output=True, text=True)
        if r.returncode != 0:
            raise OSError('mklink /J failed: ' + (r.stderr or r.stdout).strip())
    else:
        os.symlink(target, link, target_is_directory=True)


def remove_link(link):
    """Remove a link or junction itself, never what it points to."""
    if not is_link(link):
        raise OSError('refusing to remove %s: it is not a link' % link)
    if os.path.islink(link) and not IS_WINDOWS:
        os.unlink(link)
    else:
        os.rmdir(link)  # on a junction this removes the junction only; on a real non-empty folder it fails


def profile_values(text):
    """The parsed json block under PROFILE_HEADING, or None."""
    i = text.find(PROFILE_HEADING)
    if i < 0:
        return None
    m = re.search(r'^```json[ \t]*\r?\n(.*?)^```', text[i:], re.S | re.M)
    if not m:
        return None
    try:
        v = json.loads(m.group(1))
    except ValueError:
        return None
    return v if isinstance(v, dict) else None


def render_profile(example_text, python_path):
    """The example with the interpreter filled in; ValueError if the example cannot take it."""
    if example_text.count(PLACEHOLDER) != 1:
        raise ValueError('the example profile must hold the interpreter placeholder exactly once')
    out = example_text.replace(PLACEHOLDER, json.dumps(python_path)[1:-1])
    v = profile_values(out)
    if v is None or v.get('python') != python_path:
        raise ValueError('the example profile has no valid values block')
    return out


def _parse_version(s):
    m = re.search(r'(\d+)\.(\d+)\.(\d+)', s or '')
    return tuple(int(x) for x in m.groups()) if m else None


def claude_version(claude_path):
    try:
        r = subprocess.run([claude_path, '--version'], capture_output=True, text=True, timeout=30)
        return _parse_version(r.stdout)
    except (OSError, subprocess.SubprocessError):
        return None


def find_git_bash(git_path):
    """Git for Windows' own bash, found from git's location; a bash on PATH may be WSL's."""
    d = os.path.dirname(os.path.realpath(git_path))
    for _ in range(4):
        for rel in (('bin', 'bash.exe'), ('usr', 'bin', 'bash.exe')):
            p = os.path.join(d, *rel)
            if os.path.isfile(p):
                return p
        d = os.path.dirname(d)
    return None


def check_prerequisites(repo):
    """Returns (failures, warnings, notes). Changes nothing."""
    fails, warns, notes = [], [], []
    v = sys.version_info
    if (v.major, v.minor) < MIN_PYTHON:
        fails.append('Python %d.%d or later is required; this is %d.%d (%s).'
                     % (MIN_PYTHON + (v.major, v.minor, sys.executable)))
    else:
        notes.append('Python %d.%d.%d at %s' % (v.major, v.minor, v.micro, sys.executable))
        if (v.major, v.minor) != (3, 14):
            warns.append('The tests run on Python 3.14 only; this is %d.%d.' % (v.major, v.minor))
    git = shutil.which('git')
    if not git:
        fails.append('git was not found on PATH.')
    else:
        notes.append('git at ' + git)
        if IS_WINDOWS:
            bash = find_git_bash(git)
            if bash:
                notes.append('Git Bash at ' + bash)
            else:
                fails.append("Git Bash was not found next to git: the hooks are registered to run in `bash`.")
    claude = shutil.which('claude')
    if not claude:
        fails.append('claude (Claude Code) was not found on PATH.')
    else:
        ver = claude_version(claude)
        if ver is None:
            warns.append('Could not read the version of claude at %s.' % claude)
        elif ver < MIN_CLAUDE:
            warns.append('claude %s is older than %s, the lowest version the harness facts were verified on.'
                         % ('.'.join(map(str, ver)), '.'.join(map(str, MIN_CLAUDE))))
            notes.append('claude at %s' % claude)
        else:
            notes.append('claude %s at %s' % ('.'.join(map(str, ver)), claude))
    try:
        names = skills_of(repo)
    except ValueError as e:
        fails.append(str(e))
        return fails, warns, notes
    if COMPACTION not in names:
        fails.append('This checkout has no skills/%s/SKILL.md.' % COMPACTION)
    ex = os.path.join(repo, 'skills', names[0], 'LOCAL.example.md')
    try:
        with open(ex, encoding='utf-8') as f:
            render_profile(f.read(), sys.executable)
    except (OSError, ValueError) as e:
        fails.append('The example profile %s is unusable: %s' % (ex, e))
    return fails, warns, notes


def plan_install(repo, cfg, replace, old_checkout=None, target=None, also_ours=()):
    """Returns (actions, conflicts, notes). An action is (kind, name, detail). Reads only.

    Order matters: the other generation's link goes first, then the profile folder's rename, so that a backup
    made by --replace lands in the renamed folder, then this generation's links.

    `repo` is the tree read; `target` is where the links will point (the same, unless the tree is a staged release
    that is moved to its folder only when the plan holds). A link this installer made (made_for) into the checkout, a
    renamed checkout (`old_checkout`), `also_ours` or any release folder of this config folder is remade, not refused."""
    (this_skill, this_prof), (other_skill, other_prof) = detect_generation(repo)
    actions, conflicts, notes = [], [], []
    troot = target or repo
    old_roots = [old_checkout] if old_checkout else []
    checkouts = [troot] + old_roots + list(also_ours)  # see made_for, which knows the release folders itself
    ours_roots = checkouts + release_roots(cfg)

    # 2. the other generation's skill link: removed when it is ours, otherwise reported and left
    olink = os.path.join(cfg, 'skills', other_skill)
    foreign_olink, unlink_old = False, None
    if os.path.lexists(olink):
        if is_link(olink) and made_for(olink, other_skill, cfg, checkouts):
            unlink_old = ('unlink-old', other_skill, olink)  # added after the profile rename: see below
        else:
            foreign_olink = True
            if is_link(olink) and reaches_skill(olink, ours_roots):
                notes.append(REACHES % olink + ' Left as it is.')
            else:
                notes.append('%s is not a link to this checkout, so it is not ours. Reported and left.' % olink)

    # 3. the other generation's profile folder: one rename; both present changes nothing
    oprof, nprof = os.path.join(cfg, other_prof), os.path.join(cfg, this_prof)
    way_past = ('to get past a link that is not ours, run --uninstall from the other checkout, or, if that checkout '
                'was only renamed, name its old path with --old-checkout <path>, or remove the link by hand.')
    if os.path.lexists(oprof) and other_prof != this_prof:
        if os.path.lexists(nprof):
            conflicts.append('Both profile folders exist (%s and %s). Nothing is renamed or merged; move or remove '
                             'one by hand, then run again.%s'
                             % (oprof, nprof, (' Also, ' + way_past) if foreign_olink else ''))
        elif foreign_olink and not is_link(olink):
            conflicts.append('%s is a real folder or file, not ours, and the profile folder %s goes with the other '
                             'generation. This run changes nothing, --replace or not: a link, a profile or a rename '
                             'made now would leave two profile folders for the next run. Move it away by hand, then '
                             'run again.' % (olink, oprof))
        elif foreign_olink:
            conflicts.append('%s is not known to be a link this installer made (another install\'s, or your own), '
                             'and the profile folder %s goes with the other generation. This run changes nothing, --replace or not: a link, a profile or a '
                             'rename made now would leave two profile folders for the next run. %s'
                             % (olink, oprof, way_past[0].upper() + way_past[1:]))
        elif is_link(oprof) or not os.path.isdir(oprof):
            conflicts.append('%s is not a plain folder. Left untouched; it cannot be renamed safely.' % oprof)
        else:
            actions.append(('profile-rename', oprof, nprof))
    if unlink_old:  # after the rename: if the rename fails, the old link is still there and a rerun finishes
        actions.append(unlink_old)

    # 4. this generation's links
    for name in skills_of(repo):
        link = os.path.join(cfg, 'skills', name)
        want = os.path.join(troot, 'skills', name)
        state = classify(link, want, troot)
        if state in ('ours', 'other-link'):  # where it leads does not say who made it
            if not made_for(link, name, cfg, checkouts):
                state = 'theirs' if state == 'ours' else 'other-link'
            elif state == 'other-link':
                state = 'old-path'
        if state == 'folder' and any(_inside(link, r) for r in also_ours):
            state = 'in-checkout'  # a release install must not move the checkout's own folder either
        if state == 'in-checkout':
            conflicts.append('%s resolves to %s, inside this checkout (a linked parent folder?). It is the checkout\'s '
                             'own folder: never moved, not even with --replace. Point --config-dir or CLAUDE_CONFIG_DIR '
                             'at a folder whose skills/ is not a link into this checkout.'
                             % (link, os.path.realpath(link)))
        elif state == 'absent':
            actions.append(('link', name, link))
        elif state == 'ours':
            actions.append(('keep', name, link))
        elif state == 'old-path':
            actions.append(('relink', name, link))
        elif state == 'theirs':  # it already leads where ours would
            notes.append(REACHES % link + ' Left as it is.')
        elif replace:
            actions.append(('backup+link', name, link))
        else:
            what = '%s is a link to somewhere else' if state == 'other-link' else '%s is a real folder or file'
            if state == 'other-link' and reaches_skill(link, ours_roots):
                what = REACHES[:-1]
            more = (' If it points into a checkout folder that was renamed, name that folder\'s old path with '
                    '--old-checkout.') if state == 'other-link' else ''
            conflicts.append('%s. Left untouched. Run with --replace to move it to a dated backup first.%s'
                             % (what % link, more))
    # 5. links of ours to skills this tree does not have: after the new links, so that a failure before this point
    # leaves the old skill in place
    gone, left = plan_gone(cfg, skills_of(repo) + (other_skill,), ours_roots, [troot] + old_roots + list(also_ours))
    actions += gone
    notes += left
    prof = os.path.join(nprof, 'LOCAL.md')
    renamed = any(a[0] == 'profile-rename' for a in actions)
    if os.path.lexists(os.path.join(oprof, 'LOCAL.md') if renamed else prof):
        actions.append(('profile-keep', 'LOCAL.md', prof))
    else:
        actions.append(('profile-create', 'LOCAL.md', prof))
    return actions, conflicts, notes


def describe(action, repo, backup_root):
    kind, name, detail = action
    return {
        'unlink-old': 'remove the old-generation link %s (it points to this checkout\'s skills/%s; only the link goes)'
                      % (detail, name),
        'profile-rename': 'rename the profile folder %s to %s (one rename; its files are not copied or edited)'
                          % (name, detail),
        'link': 'link %s -> %s' % (detail, os.path.join(repo, 'skills', name)),
        'relink': 'remake %s -> %s (it pointed into another checkout or release of ours; only the link changes)'
                  % (detail, os.path.join(repo, 'skills', name)),
        'keep': '%s already linked, no change' % detail,
        'unlink-gone': 'remove the link %s (a link of ours to a skill that what is installed now does not have; only '
                       'the link goes)' % detail,
        'backup+link': 'move %s%s to %s, then link it to %s'
                       % (detail, (' (a link to %s; only the link moves)' % os.path.realpath(detail))
                          if is_link(detail) else '',
                          os.path.join(backup_root, name), os.path.join(repo, 'skills', name)),
        'profile-keep': 'profile %s exists, never edited' % detail,
        'profile-create': 'create profile %s from the example, python = %s' % (detail, sys.executable),
    }[kind]


def backup_root_for(cfg, profile_dir, now=None):
    stamp = (now or datetime.datetime.now()).strftime('%Y%m%d-%H%M%S')
    return os.path.join(cfg, profile_dir, 'backup-' + stamp)


def _makedirs(path, changed):
    """os.makedirs that records each folder it really creates, outermost first."""
    missing, p = [], os.path.abspath(path)
    while not os.path.lexists(p):
        missing.append(p)
        parent = os.path.dirname(p)
        if parent == p:
            break
        p = parent
    os.makedirs(path, exist_ok=True)
    for m in reversed(missing):
        changed.append('created folder %s' % m)


def apply_install(repo, cfg, actions, backup_root, changed, current):
    """Performs the plan. Appends each completed change to `changed`; `current` (a list) always holds the action
    in progress, so a caller that catches an exception knows what failed."""
    for kind, name, detail in actions:
        current[:] = [describe((kind, name, detail), repo, backup_root)]
        target = os.path.join(repo, 'skills', name)
        if kind in ('unlink-old', 'unlink-gone'):
            remove_link(detail)
            changed.append('removed link %s' % detail)  # recorded at once: a later failure must report it
        elif kind == 'profile-rename':
            os.rename(name, detail)
            changed.append('renamed %s to %s' % (name, detail))
        elif kind == 'relink':
            remove_link(detail)
            changed.append('removed link %s' % detail)
            make_link(detail, target)
            changed.append('relinked %s -> %s' % (detail, target))
        elif kind in ('link', 'backup+link'):
            _makedirs(os.path.dirname(detail), changed)
            if kind == 'backup+link':
                _makedirs(backup_root, changed)
                dest = os.path.join(backup_root, name)
                n = 1
                while os.path.lexists(dest):
                    n += 1
                    dest = os.path.join(backup_root, '%s-%d' % (name, n))
                os.rename(detail, dest)
                changed.append('moved %s to %s' % (detail, dest))
            make_link(detail, target)
            changed.append('linked %s -> %s' % (detail, target))
        elif kind == 'profile-create':
            with open(os.path.join(repo, 'skills', skills_of(repo)[0], 'LOCAL.example.md'), encoding='utf-8') as f:
                text = render_profile(f.read(), sys.executable)
            _makedirs(os.path.dirname(detail), changed)
            with open(detail, 'x', encoding='utf-8', newline='\n') as f:  # 'x': never overwrite
                f.write(text)
            changed.append('created %s' % detail)


def install(repo, cfg, replace=False, dry_run=False, out=print, old_checkout=None, target=None, label=None,
            publish=None, also_ours=()):
    """Checks, plans and installs. `repo` is the tree read; `target` where the links will point (default `repo`);
    `label` one line saying what is being installed; `publish(changed, current)` makes `target` from `repo` and runs
    only when the plan holds and this is not a dry run; `also_ours` more roots whose links count as ours."""
    target = target or repo
    if _inside(cfg, repo):
        out('The config folder %s is inside this checkout (%s). Nothing was changed. Choose a config folder outside it.'
            % (cfg, repo))
        return 1
    if label:
        out('Installing: ' + label)
    fails, warns, notes = check_prerequisites(repo)
    out('Prerequisites:')
    for n in notes:
        out('  ok    ' + n)
    for w in warns:
        out('  warn  ' + w)
    for f in fails:
        out('  FAIL  ' + f)
    if fails:
        out('A check failed. Nothing was changed.')
        return 1
    (this_skill, this_prof), _ = detect_generation(repo)
    backup_root = backup_root_for(cfg, this_prof)
    actions, conflicts, notes = plan_install(repo, cfg, replace, old_checkout, target, also_ours)
    out('Config folder: %s' % cfg)
    out('Plan:')
    for a in actions:
        out('  ' + describe(a, target, backup_root))
    for n in notes:
        out('  note  ' + n)
    for c in conflicts:
        out('  CONFLICT  ' + c)
    if conflicts:
        out('Nothing was changed.')
        return 1
    prof = os.path.join(cfg, this_prof, 'LOCAL.md')
    values_prof = prof  # where the profile is now: still in the old folder until the rename
    if any(a[0] == 'profile-rename' for a in actions):
        values_prof = os.path.join(cfg, detect_generation(repo)[1][1], 'LOCAL.md')
    if os.path.isfile(values_prof):
        try:
            with open(values_prof, encoding='utf-8') as f:
                has_values = profile_values(f.read()) is not None
        except (OSError, ValueError):
            has_values = False
        if not has_values:
            out('  note  your profile has no "%s" block; see %s for its form. It was not touched.'
                % (PROFILE_HEADING[3:], os.path.join(target, 'skills', this_skill, 'LOCAL.example.md')))
    if dry_run:
        out('Dry run: nothing was changed.')
        return 0
    changed, current = [], []
    try:
        if publish:
            publish(changed, current)
        apply_install(target, cfg, actions, backup_root, changed, current)
    except Exception as e:  # report exactly what happened, whatever failed
        out('FAILED: %s: %s' % (type(e).__name__, e))
        out('  while doing: %s' % (current[0] if current else '(nothing yet)'))
        out('Changed before the failure:' if changed else 'Nothing had been changed before the failure.')
        for c in changed:
            out('  ' + c)
        out('Run the installer again to finish: it converges from wherever it stopped.')
        moved = [c for c in changed if c.startswith('moved ')]
        if moved or os.path.isdir(backup_root):
            out('Backup folder: %s' % backup_root)
            out('To restore a moved folder, move it back to its old path (the "moved ... to ..." lines above).')
        return 1
    out('Changed:' if changed else 'Nothing changed: everything was already in place.')
    for c in changed:
        out('  ' + c)
    out('Next: edit the profile (%s): model ids, owner, machine rules. Then run /%s in your project.' % (prof, this_skill))
    if label:
        out('Installed: ' + label)
    out('Upgrade the machine: git pull --tags in this checkout, then run install.py again; it installs the newest '
        'release beside the old one. Upgrade a project: run /%s in it. Remove: install.py --uninstall.' % this_skill)
    return 0


class ReleaseError(Exception):
    pass


# Running git: a copy of the tools' rule (tools/atrio_paths.py, "running git"). The installer is one file that runs
# on its own (the rehearsal copies it alone into a checkout of another commit), so it imports nothing from tools/.
# No inherited variable may point git at another repository than the one named by `-C`. tools/test_git_env.py holds
# this copy equal to its home.
GIT_DROPPED_ENV = ("GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                   "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_GRAFT_FILE",
                   "GIT_NO_REPLACE_OBJECTS", "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_PREFIX",
                   "GIT_CONFIG", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_NAMESPACE")


def git_env(env=None):
    """A copy of `env` (default os.environ) without the variables of GIT_DROPPED_ENV, in any letter case."""
    return {k: v for k, v in (os.environ if env is None else env).items() if k.upper() not in GIT_DROPPED_ENV}


def run_git(args, cwd=None, env=None, **kwargs):
    """Run `git *args` in `cwd` (or with `-C` in args) with git_env(env); other keywords go to subprocess.run."""
    import subprocess  # as in the home copy, so the two read the same
    return subprocess.run(["git"] + list(args), cwd=cwd, env=git_env(env), **kwargs)


def _git(checkout, *args):
    try:
        r = run_git(['-C', checkout] + list(args), capture_output=True)
    except OSError as e:
        raise ReleaseError('git could not be run: %s' % e)
    if r.returncode != 0:
        raise ReleaseError('git %s failed: %s' % (args[0], r.stderr.decode('utf-8', 'replace').strip()))
    return r.stdout


def release_tags(checkout):
    """The release tags of the checkout (vX.Y or vX.Y.Z), newest first."""
    names = _git(checkout, 'tag', '--list', 'v*').decode('utf-8', 'replace').split()
    tags = [t for t in names if TAG_RE.match(t)]
    return sorted(tags, key=lambda t: tuple(int(x or 0) for x in TAG_RE.match(t).groups()), reverse=True)


def resolve_release(checkout, tag=None):
    """(tag, commit, skills tree) of the release to install: the tag named, else the newest release tag."""
    if tag is None:
        tags = release_tags(checkout)
        if not tags:
            raise ReleaseError('This checkout holds no release tag (a tag named vX.Y). Fetch them with '
                               '`git fetch --tags`, or, for development only, install the checkout itself with '
                               '--from-checkout.')
        tag = tags[0]
    elif not TAG_RE.match(tag):
        raise ReleaseError('%r is not a release name; a release is a tag like v2.3.' % tag)
    try:
        commit = _git(checkout, 'rev-parse', '--verify', '--quiet', 'refs/tags/%s^{commit}' % tag).decode().strip()
        tree = _git(checkout, 'rev-parse', '--verify', '--quiet', 'refs/tags/%s:skills' % tag).decode().strip()
    except ReleaseError:
        raise ReleaseError('This checkout has no release tag %s (or its tag holds no skills/ folder). Fetch the '
                           'tags with `git fetch --tags`.' % tag)
    return tag, commit, tree


def extract_release(checkout, tag, dest, commit, tree):
    """Extract the tag's skills/ folder into `dest` (made if absent) and write the marker. Nothing else of the
    repository is taken: the installer delivers the skill folders and nothing more."""
    data = _git(checkout, 'archive', '--format=tar', 'refs/tags/%s' % tag, 'skills')
    os.makedirs(dest, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        t.extractall(dest, filter='data')
    with open(os.path.join(dest, MARKER), 'w', encoding='utf-8', newline='\n') as f:
        json.dump({'tag': tag, 'commit': commit, 'skills_tree': tree}, f, indent=2)
        f.write('\n')


def version_of(tree):
    """The version the tree's version file states, or None."""
    try:
        with open(os.path.join(tree, VERSION_FILE), encoding='utf-8') as f:
            m = re.search(r'^version:[ \t]*(\S+)', f.read(), re.M)
    except OSError:
        return None
    return m.group(1) if m else None


def release_problem(tree, tag, commit, skills_tree, installed):
    """Why this tree cannot be the release `tag`, or None. `installed`: it is an existing release folder."""
    if installed:
        try:
            with open(os.path.join(tree, MARKER), encoding='utf-8') as f:
                m = json.load(f)
        except (OSError, ValueError):
            return ('%s exists but has no readable %s: it is not a folder this installer made. Left untouched; move '
                    'it away by hand, then run again.' % (tree, MARKER))
        if m.get('commit') != commit or m.get('skills_tree') != skills_tree:
            return ('release %s is already installed at %s from a different commit (%s; the tag now names %s). A '
                    'release tag is never moved. Left untouched; if the tag was moved on purpose, remove that '
                    'folder by hand and run again.' % (tag, tree, m.get('commit'), commit))
    v = version_of(tree)
    if v is None:
        return 'release %s has no version in %s: it is not a complete release.' % (tag, VERSION_FILE)
    if v != tag[1:]:
        return ('the tag %s and %s disagree: the file says version %s. A release is tagged on the commit that '
                'states its own version.' % (tag, VERSION_FILE, v))
    return None


def install_release(checkout, cfg, tag=None, replace=False, dry_run=False, out=print, old_checkout=None):
    """Install a release of `checkout`: the tag named, else the newest. Nothing is made in the config folder
    until every check and the plan hold; the release is extracted to a temporary folder first."""
    if _inside(cfg, checkout):
        out('The config folder %s is inside this checkout (%s). Nothing was changed. Choose a config folder outside it.'
            % (cfg, checkout))
        return 1
    try:
        tag, commit, tree = resolve_release(checkout, tag)
    except ReleaseError as e:
        out(str(e))
        out('Nothing was changed.')
        return 1
    dest = os.path.join(cfg, RELEASES_DIR, tag)
    stage = None
    try:
        if os.path.lexists(dest):
            src = dest
            problem = release_problem(dest, tag, commit, tree, True)
        else:
            stage = tempfile.mkdtemp(prefix='atrio-release-')
            extract_release(checkout, tag, stage, commit, tree)
            src = stage
            problem = release_problem(stage, tag, commit, tree, False)
        if problem:
            out(problem)
            out('Nothing was changed.')
            return 1

        def publish(changed, current):
            if stage is None:
                return
            _makedirs(os.path.dirname(dest), changed)
            partial = dest + '.partial'
            if os.path.lexists(partial):
                raise OSError('%s is left from an earlier run that stopped; remove it by hand' % partial)
            current[:] = ['extract release %s to %s' % (tag, dest)]
            shutil.copytree(stage, partial)
            os.rename(partial, dest)
            changed.append('extracted release %s to %s' % (tag, dest))

        label = 'release %s (commit %s), in %s' % (tag, commit[:10], dest)
        return install(src, cfg, replace=replace, dry_run=dry_run, out=out, old_checkout=old_checkout, target=dest,
                       label=label, publish=publish, also_ours=[checkout])
    except (ReleaseError, OSError, tarfile.TarError) as e:
        out('FAILED while preparing the release: %s: %s' % (type(e).__name__, e))
        out('Nothing was changed in %s.' % cfg)
        return 1
    finally:
        if stage:
            shutil.rmtree(stage, ignore_errors=True)


def same_entry(folder, a, b):
    """True when the names `a` and `b` are one entry of `folder`: by the system's case rule, or, where only the file
    system ignores case (macOS), because both lead to the same entry."""
    if os.path.normcase(a) == os.path.normcase(b):
        return True
    if a.casefold() != b.casefold():
        return False
    try:
        return os.path.samestat(os.lstat(os.path.join(folder, a)), os.lstat(os.path.join(folder, b)))
    except OSError:
        return False


def uninstall(repo, cfg, out=print, dry_run=False):
    if _inside(cfg, repo):
        out('The config folder %s is inside this checkout (%s). Nothing was changed. Choose a config folder outside it.'
            % (cfg, repo))
        return 1
    removed, left, own = [], [], []
    current = []
    try:
        (_, this_prof), other_gen = detect_generation(repo)
        roots = [repo] + release_roots(cfg)
        names = list(skills_of(repo))
        sdir = os.path.join(cfg, 'skills')
        if os.path.isdir(sdir):  # any other name too: a skill since removed, or a link of the user's own
            names += [n for n in sorted(os.listdir(sdir)) if not any(same_entry(sdir, n, m) for m in names)]
        ours = []
        # Everything is judged before anything goes: a link of the user's may run through one of ours.
        for name in names:
            link = os.path.join(cfg, 'skills', name)
            listed = name in skills_of(repo)
            if is_link(link) and made_for(link, name, cfg, [repo]):
                if name == other_gen[0]:
                    left.append('Left %s: a link of ours from the other generation of names. Run the installer in a '
                                'checkout of that generation, or remove the link by hand.' % link)
                else:
                    ours.append(link)
            elif is_link(link) and reaches_skill(link, roots):
                left.append(REACHES % link + ' Left as it is.')
            elif is_link(link) and broken_skill_link(link, name):
                left.append(NOT_KNOWN % link + ', and it leads nowhere now. Left as it is.')
            elif listed and not os.path.lexists(link):
                out('  %s: not installed' % link)
            elif listed and classify(link, os.path.join(repo, 'skills', name), repo) == 'in-checkout':
                own.append("Left %s: it is this checkout's own folder. Do not delete it. Only the `skills` link "
                           'that leads to it may go.' % link)
            elif listed:
                left.append('Left %s: it is not a link to this checkout or to a release of ours.' % link)
        for link in ours:
            if dry_run:
                removed.append(link)
                continue
            current[:] = [link]
            remove_link(link)
            removed.append(link)
    except Exception as e:  # report exactly what happened, whatever failed
        out('FAILED: %s: %s' % (type(e).__name__, e))
        out('  while removing: %s' % (current[0] if current else '(nothing yet)'))
        out('Removed before the failure:' if removed else 'Nothing had been removed before the failure.')
        for r in removed:
            out('  ' + r)
        return 1
    head = 'Would remove:' if dry_run else 'Removed:'
    out(head if removed else 'Removed nothing.')
    for r in removed:
        out('  ' + r)
    for l in own:  # ahead of the heading below, whose advice must never cover the checkout's source
        out(l)
    if left:
        out('Left in place (for any of these, remove it by hand if you do not want it):')
    for l in left:
        out('  ' + l)
    out('Stays, remove by hand if you want it gone:')
    out('  the profile and any backups: %s' % os.path.join(cfg, this_prof))
    out('  the installed releases: %s' % os.path.join(cfg, RELEASES_DIR))
    out("  the gauge's state folder: ROLEOPT_STATE_DIR, else ~/.claude/roleopt-state")
    out('  in each project that uses ATRIO: the hook entries /compaction-roleopt wrote in .claude/settings.local.json,')
    out('  .claude/roleopt.json, the role skills in .claude/skills and the board.')
    out('Until those hook entries are removed, those projects show a failed-hook notice on every prompt.')
    if dry_run:
        out('Dry run: nothing was changed.')
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Install a numbered ATRIO release's skills into Claude Code.")
    g = p.add_mutually_exclusive_group()
    g.add_argument('--release', metavar='TAG', help='the release to install, a tag like v2.3 (default: the newest)')
    g.add_argument('--from-checkout', action='store_true', help='development only: link this checkout\'s own '
                   'skills, not a release')
    p.add_argument('--uninstall', action='store_true', help='remove our links only, and say what stays')
    p.add_argument('--replace', action='store_true', help='move a conflicting folder or link to a dated backup')
    p.add_argument('--dry-run', action='store_true', help='check and print the plan, change nothing')
    p.add_argument('--config-dir', help='the Claude Code config folder (default: CLAUDE_CONFIG_DIR, else ~/.claude)')
    p.add_argument('--old-checkout', help='the path this checkout had before it was renamed: links into it count '
                   'as ours: they are remade, or removed when what is installed has no '
                   'such skill')
    a = p.parse_args(argv)
    repo, cfg = repo_root(), config_dir(a.config_dir)
    if a.uninstall:
        return uninstall(repo, cfg, dry_run=a.dry_run)
    old = os.path.abspath(a.old_checkout) if a.old_checkout else None
    untagged = False
    if not a.from_checkout and not a.release:
        try:
            untagged = not release_tags(repo)
        except ReleaseError:
            untagged = False  # git failed: let install_release report it
    if untagged:
        print('No release is tagged yet, so this installs from this checkout.')
    if a.from_checkout or untagged:
        v = version_of(repo)
        return install(repo, cfg, replace=a.replace, dry_run=a.dry_run, old_checkout=old,
                       label='the live checkout %s (version file: %s). This is not a release.'
                       % (repo, v or 'none'))
    return install_release(repo, cfg, a.release, replace=a.replace, dry_run=a.dry_run, old_checkout=old)


if __name__ == '__main__':
    sys.exit(main())
