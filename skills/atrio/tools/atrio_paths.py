"""Path classes for ATRIO: the one home of "which class is this path".

Callers: the role guard (lane A2, `tools/atrio_guard.py`) and the merge tool (lane C, `tools/merge.py`). It also
reads the installation profile's values block for the guard (brief atrio-20261215-1). And it is the one way the
tools, the skills' scripts and their tests run git (backlog item 120): see "running git" at the end.

Contract
  parse_config(text)         -> dict   validate `.claude/atrio.json` text; raise ConfigError, never a default
  load_config(path)          -> dict   read a file, then parse_config; a missing file raises ConfigError
  to_repo_relative(p, root)  -> str | None
                                       the repo-relative POSIX path of a tool call's path, or None when the
                                       path lies outside the repository ("." is the root itself); below
                                       `.worktrees/` the name inside a real worktree, else the whole name with its
                                       prefix, which unsure() knows and classify calls governing (so too a name
                                       in a linked worktree elsewhere in the main checkout: Rules). Raises
                                       PathError for a path it cannot place: not a string, not absolute,
                                       starting with "~", or still UNC or device form after resolution.
                                       Callers treat PathError as "refuse".
  place(p, root)             -> (str | None, str | None, str | None)
                                       (name, slug, folder): the name as to_repo_relative gives it; the slug when
                                       the path lies in a real worktree one level deep, else None (the rule is
                                       below); and the `.worktrees/<slug>` folder the name was read from, None
                                       when no such prefix was taken off. Raises PathError as to_repo_relative does.
  place_into(p, root)        -> str | None
                                       the name a file put into the folder `p` would have, as to_repo_relative gives
                                       it but without the file's own part (`docs/`); None when no folder is there or
                                       it lies outside the repository. Raises PathError as to_repo_relative does.
  unsure(rel)                -> bool   True for a name of to_repo_relative that lies below `.worktrees/`, or in a
                                       linked worktree elsewhere in the main checkout: it is not known which
                                       checkout the file is in, so not what its name there is
  holds_git(folder)          -> bool   True when the folder has a `.git` of its own, file or folder; raises OSError
                                       when it cannot look
  classify(rel, config)      -> str    "governing", "ceo_gated", "code" or "docs"; raises PathError for a
                                       non-string or a name with a ".." segment
  profile_path(env)          -> str | None
                                       the private installation profile, <config folder>/atrio/LOCAL.md
  profile_values(text)       -> (dict | None, str | None)
                                       its values block: (values, None), (None, None) when it has none, or
                                       (None, why) when the block is broken
  git_env(env=None)          -> dict   a copy of env (default os.environ) without the GIT_DROPPED_ENV variables
  run_git(args, cwd=None, env=None, **kw)
                                       subprocess.run(["git", *args], cwd=cwd, env=git_env(env), **kw)

The guard calls to_repo_relative first and then classify. The merge tool calls classify directly on raw git
names; classify takes every name literally, so `.worktrees/x/docs/a.md` in a git tree is a path in no list,
which is "code".

Both errors subclass ValueError, so a caller may catch that one type and fail closed.

Rules
  - Classes are checked in that order, most protective first; a path in no list is "code".
  - The name set is closed. Every segment of a repo-relative name must be printable ASCII (space to `~`),
    contain none of `: < > " | ? *`, and not end in a dot or a space. A name outside the set is never
    guessed at: to_repo_relative raises PathError (the guard refuses), and classify classes it "governing"
    (see the next rule). This removes Unicode look-alikes, stream suffixes (`name::$DATA`) and
    trailing-dot names in one rule. `.claude`, `.worktrees`, `-` and `_` are legal.
  - classify splits a raw git name on `/` only and puts it in a plain set: the closed set above, and no `~`
    in any segment (a `~` is how Windows spells a short-name alias such as `CLAUDE~1`). A name outside the
    plain set, a backslash, empty or `.` segment included, is classed "governing", which the merge tool always
    refuses; classify does not try to work out what such a name imitates. A `..` segment still raises
    PathError.
    Named limit: an honest name outside the plain set (an editor backup ending in `~`, a name with a
    non-ASCII letter, a trailing dot or space) cannot merge through the merge tool; it needs a rename or the
    CEO's `/atrio` window.
    A name with a `.git` segment anywhere is "governing" as well. A name whose last segment is `.gitattributes`,
    `.gitignore` or `.gitmodules` (ASCII case-folded) is never "docs": it classes as "code" at least, because
    git reads those files as configuration wherever they sit.
    A git name whose first segment is `.worktrees` (any ASCII case) is outside the plain set too, so it is
    "governing": a tracked path under `.worktrees/` is never legitimate. A disk path inside a worktree is not
    refused: to_repo_relative strips the prefix of a real worktree, and classify sees the name within it.
    The guard runs classify after to_repo_relative, so a role's write to a name outside the plain set is
    refused. to_repo_relative itself allows `~`; its set is the closed set only.
  - Case is folded for ASCII letters only, on the name and on the pattern, and then matched exactly
    (`full_match(case_sensitive=True)`) for governing, ceo_gated and code, the more protective classes. The
    docs class is the exception: it is matched on the raw name with exact case, because on a case-sensitive
    file system `DOCS/` is another folder; a name that matches a docs pattern only case-insensitively is
    "code". So `.CLAUDE/x` is governing, `README.MD` is "code", while `doc\u017f/x` and `NOT\u0130CE` (a long s and a
    dotted capital I, written here as escapes), whose letters Unicode would fold onto ASCII, are outside the set.
    parse_config refuses a non-ASCII pattern. A list that GRANTS a write (the guard's allowlists) matches with
    exact case, through match_any(exact=True); lists that protect fold ASCII case. check_patterns applies
    parse_config's pattern rules to any list.
  - Patterns use PurePosixPath.full_match: `**` spans any number of segments
    (none included in the middle of a pattern, so `skills/**/*.py` matches `skills/x.py`); a trailing `/**`
    needs at least one name below its folder, so `.claude/**` does not match `.claude` itself. `*` stays
    inside one segment. Python 3.13 or later.
  - to_repo_relative strips `.worktrees/<slug>/` when a path remains after the slug and the name is sure to be the
    name inside that worktree (the next rule), so a file in a worktree is judged by its name there. Anywhere else
    below `.worktrees/` the prefix stays and the name is governing: a checkout can lie at any depth, so what is left
    after the slug need not be the name inside one. It is a name and no PathError, because the guard's shell scan
    passes over a name it cannot place. `.worktrees` and `.worktrees/<slug>` alone stay literal. classify never strips.
  - place gives the slug beside the name, for a rule that holds in a worktree only, and only where the name is sure
    to be the name inside that worktree: the prefix is exactly `.worktrees` (this case) and stands once, the folder
    `<slug>` holds a `.git` file, as a linked worktree does, and no folder between it and the target holds a `.git`
    of its own. Anything else, and any place it cannot look at, has no slug. It is read from the resolved path, so a
    link in a worktree that leads back into the main checkout has none. It looks at the disk and starts no program;
    it does not ask git whether it knows the folder.
  - A linked worktree that lies in the main checkout but not below `.worktrees/` is no place to write either: its
    files are not the main checkout's. A name in it is given with an empty segment where that worktree begins
    (`docs/in//README.md`), which is outside the plain set, so governing. Every folder with a `.git` that is not a
    plain folder (a file, a link, a junction) counts as one, unless it is shown to lead to a git directory of the
    folder's own, as a submodule's does: the target, fully resolved, is there, holds a `HEAD`, has no `commondir`, and
    is not the root's own git directory nor in it, but for what lies below its `modules`. So a target that is not
    there, a network or device name (that of a `.git` file is told by its text, never looked at) and another
    repository's worktree count too. A submodule and a folder with a plain `.git` folder keep their plain names.
  - `root` is the main checkout, the folder that holds `.worktrees/`, never the session's cwd and never a
    worktree. It goes through the same absolute-path handling as a target and must be an existing directory
    that holds a `.git` folder, or a `.git` file whose gitdir pointer leads to a repository folder that is not a
    linked worktree's (a submodule); a worktree's `.git` file or a subfolder is refused with PathError.
  - to_repo_relative resolves both sides with resolve, so neither a symlink or junction nor, on a disk that folds
    case, another spelling can disguise the target, and compares case-insensitively on Windows. Either
    separator is accepted; `..` is resolved.
    On Windows the forms `\\\\?\\X:\\...`, `//?/X:/...` and the Git Bash `/x/...` (one letter) are first
    rewritten to `X:\\...`, because writes through them land inside the repository.

Merge tool: classify takes raw names, not git's quoted output, and `git diff --name-only` hides the source
side of a rename and the file mode. List files with `git diff --raw -z --no-renames` (NUL-separated, nothing
quoted, modes shown), so both sides of a rename are classed and a mode other than 100644 or 100755 is seen.

Importing from a hook: a hook runs `python -I`, which does not put the script's folder on sys.path. A caller
that lives in `tools/` adds its own folder first:

    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import atrio_paths
"""
import json
import os
import re
import stat
import string
import unicodedata
from pathlib import PurePosixPath

CLASSES = ("governing", "ceo_gated", "code", "docs")  # check order; "code" is also the fallback
_WORKTREES = ".worktrees"
_POINTER_LIMIT = 4096  # characters read of a `.git` file: every tool call may read one, however large it is
_NEW_FILE = "a-file-put-into-this-folder"  # place_into asks for it; long, so that no link of that name is there
_FOLD = str.maketrans(string.ascii_uppercase, string.ascii_lowercase)
_REALPATH_SPELLS = os.name == "nt"  # there os.path.realpath gives a name in the disk's own letters (see resolve)
_BAD_CHARS = set(':<>"|?*')
_GIT_FILES = (".gitattributes", ".gitignore", ".gitmodules")


def _legal(segment):
    return (bool(segment) and not segment.endswith((" ", "."))
            and all(" " <= c <= "~" and c not in _BAD_CHARS for c in segment))


def _plain(segment):
    """The stricter set classify uses for git names: the closed set, and no `~` (a Windows short-name alias)."""
    return _legal(segment) and "~" not in segment and "\\" not in segment


class ConfigError(ValueError):
    """The config is missing, not JSON, or its `paths` section is absent or malformed. Callers fail closed."""


class PathError(ValueError):
    """A path that cannot be placed safely in the repository. Callers refuse the call."""


def check_patterns(label, patterns):
    """Raise ConfigError unless `patterns` is a list of usable patterns (the rules of parse_config)."""
    if not isinstance(patterns, list) or not all(isinstance(p, str) and p for p in patterns):
        raise ConfigError("atrio.json %s must be a list of non-empty strings" % label)
    for pattern in patterns:
        if not pattern.isascii():
            raise ConfigError("atrio.json %s: pattern %r is not ASCII" % (label, pattern))
        # a pattern like these never matches, so one typo would empty a list silently
        if "\\" in pattern or any(seg in ("", ".", "..") for seg in pattern.split("/")):
            raise ConfigError("atrio.json %s: bad pattern %r (no backslash, leading or trailing "
                              "slash, or . and .. segments)" % (label, pattern))


def fold(text):
    """Fold ASCII letters to lower case and nothing else."""
    return text.translate(_FOLD)


def match_any(rel, patterns, exact):
    """True when the repo-relative name `rel` matches one of `patterns`: with exact case when `exact`
    (lists that grant a write), otherwise with ASCII letters folded (lists that protect)."""
    if exact:
        posix = PurePosixPath(rel)
        return any(posix.full_match(p, case_sensitive=True) for p in patterns)
    posix = PurePosixPath(fold(rel))
    return any(posix.full_match(fold(p), case_sensitive=True) for p in patterns)


def parse_config(text):
    try:
        config = json.loads(text)
    except (TypeError, ValueError) as exc:
        raise ConfigError("atrio.json is not valid JSON: %s" % exc) from None
    paths = config.get("paths") if isinstance(config, dict) else None
    if not isinstance(paths, dict):
        raise ConfigError("atrio.json has no `paths` object")
    for name in CLASSES:
        check_patterns("paths." + name, paths.get(name))
    return config


RECORDS_PATH_DEFAULT = "board"  # the records' folder when the config has no `records` key: this repository's
_BRANCH_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]*\Z")


def branch_name_ok(name):
    """True for a plain branch name the tools accept: ASCII letters, digits, `.`, `_`, `-` and `/`, starting with a
    letter or digit, with no `..`, no `//`, and no trailing `/`, `.` or `.lock`."""
    return (isinstance(name, str) and bool(_BRANCH_NAME.match(name)) and ".." not in name and "//" not in name
            and not name.endswith(("/", ".", ".lock")))


def records_place(config):
    """(branch or None, folder) of the records: verdicts in `<folder>/reviews/`, waivers and the CEO's go in
    `<folder>/decisions/`. The config key `records` is {"path": folder} for records on the integration branch, or
    {"branch": name, "path": folder} for records on another branch; with no key, (None, "board"). The merge tool
    reads the records there and the guard keeps a worker out of the two folders. Raises ConfigError for any other
    shape: callers fail closed."""
    if not isinstance(config, dict) or "records" not in config:
        return None, RECORDS_PATH_DEFAULT
    records = config["records"]
    if not isinstance(records, dict) or "path" not in records or not set(records) <= {"path", "branch"}:
        raise ConfigError('atrio.json records must be {"path": folder} or {"branch": name, "path": folder}')
    folder = records["path"]
    if not isinstance(folder, str):
        raise ConfigError("atrio.json records.path must be a folder name")
    check_patterns("records.path", [folder])
    if any(c in folder for c in "*?[]{}") or not all(_plain(p) for p in folder.split("/")):
        raise ConfigError("atrio.json records.path must be a plain folder name, not %r" % folder)
    branch = records.get("branch")
    if "branch" in records and not branch_name_ok(branch):
        raise ConfigError("atrio.json records.branch is not a plain branch name: %r" % (branch,))
    return branch, folder


def record_folders(config):
    """The two record folders as patterns of everything below them, from records_place."""
    folder = records_place(config)[1]
    return [folder + "/reviews/**", folder + "/decisions/**"]


def load_config(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            text = handle.read()
    except (OSError, UnicodeError) as exc:
        raise ConfigError("cannot read atrio.json: %s" % exc) from None
    return parse_config(text)


# -- the installation profile's values block ---------------------------------------------------------------------
# The profile is private to the machine, outside every repository: <config folder>/atrio/LOCAL.md. Its values block
# has two readers, the context gauge (skills/compaction-roleopt/roleopt_gauge.py, profile_block) and the guard
# (through profile_values). This unit cannot import the gauge, which lives in another skill, so the grammar is read
# here a second time; both test suites run the same sample texts, so the two readers keep one contract.

PROFILE_HEADING = "Values the tools read"


def profile_path(env):
    """The installation profile's path for the environment `env` (a mapping such as os.environ): `atrio/LOCAL.md`
    in CLAUDE_CONFIG_DIR, or in `.claude` under the user's home folder, as the gauge's config_dir finds it. The
    home comes from `env` (USERPROFILE, else HOMEDRIVE and HOMEPATH, on Windows; HOME elsewhere), so a caller that
    passes an environment without one gets None: no profile."""
    folder = env.get("CLAUDE_CONFIG_DIR")
    if not folder:
        if os.name == "nt":
            home = env.get("USERPROFILE") or (env.get("HOMEDRIVE", "") + env.get("HOMEPATH", "")
                                              if env.get("HOMEPATH") else None)
        else:
            home = env.get("HOME")
        if not home:
            return None
        folder = os.path.join(home, ".claude")
    return os.path.join(folder, "atrio", "LOCAL.md")


def profile_values(text):
    """The values block of the profile's text: the first json fence under the heading PROFILE_HEADING (at any
    level), the section ending at the next heading of that level or above. The gauge's grammar.

    Returns (values, None) for a block that holds a JSON object; (None, None) when there is no values block (no
    such heading, or no json fence in its section); (None, why) when the block is there and broken (a fence that
    is never closed, an empty block, text that is not JSON, JSON that is not an object)."""
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines)
                  if ln.lstrip().startswith("#") and ln.strip().lstrip("#").strip() == PROFILE_HEADING), None)
    if start is None:
        return None, None
    level = len(lines[start].strip()) - len(lines[start].strip().lstrip("#"))
    body, state = [], "seek"  # seek -> in -> done
    for ln in lines[start + 1:]:
        t = ln.strip()
        if state == "seek" and t.startswith("#") and len(t) - len(t.lstrip("#")) <= level:
            break  # the next heading of this level or above ends the section
        if state == "seek" and t.lower() == "```json":
            state = "in"
        elif state == "in" and t == "```":
            state = "done"
            break
        elif state == "in":
            body.append(ln)
    if state == "seek":
        return None, None
    if state != "done" or not any(x.strip() for x in body):
        return None, 'the "%s" section has no complete json block' % PROFILE_HEADING
    try:
        values = json.loads("\n".join(body))
    except (ValueError, RecursionError) as exc:  # RecursionError: deeply nested brackets
        return None, "its json block does not parse (%s)" % exc
    if not isinstance(values, dict):
        return None, "its json block is not an object"
    return values, None


def from_git_bash(path):
    """On Windows, rewrite a Git Bash drive path (`/d/work`, one letter) to `d:/work`; any other text is unchanged."""
    match = re.match(r"/([A-Za-z])(?:/|$)", path) if os.name == "nt" else None
    return match.group(1) + ":" + path[2:] if match else path


def _absolute(path):
    if not isinstance(path, str):
        raise PathError("path is not a string")
    text = path.replace("\\", "/")
    if os.name == "nt":
        if text[:4] == "//?/":
            text = text[4:]  # `\\?\X:\...` is `X:\...`; `\\?\UNC\...` is left non-absolute and refused below
        text = from_git_bash(text)  # Git Bash `/d/...`
    # The next check and the absolute test in _real are redundant with the closed name set; they stay as
    # defence in depth, because a stray colon makes Windows realpath drop the whole prefix.
    if os.name == "nt" and ":" in text[2:]:
        raise PathError("path has a stray colon (stream or drive-relative form): %r" % path)
    if text.startswith("~") or not os.path.isabs(text) or (os.name == "nt" and text.startswith("//")):
        raise PathError("path is not an absolute path inside a drive (write it as d:/folder/file): %r" % path)
    return text


def resolve(path):
    """os.path.realpath, with every name that is there in the disk's own letters. Windows' realpath gives those itself.
    Elsewhere it keeps the caller's, and on a disk that folds case (macOS) one file would then have many names."""
    real = os.path.realpath(path)
    if _REALPATH_SPELLS:
        return real
    drive, top, tail = os.path.splitroot(real)
    spelled = drive + top
    for part in tail.split(os.sep):
        spelled = os.path.join(spelled, _spelling(spelled, part))
    return spelled


def _spelling(folder, part):
    """`part` as `folder` lists it. As given when it is not there, or when the folder may not be listed (a limit: a
    second spelling of such a name is not known as one)."""
    try:
        here = os.lstat(os.path.join(folder, part))
        if part.isascii():  # a folder is listed only when it folds case: most do not outside macOS
            other = part.swapcase()
            if other == part or not os.path.samestat(here, os.lstat(os.path.join(folder, other))):
                return part
        names = os.listdir(folder)
    except (OSError, ValueError):
        return part
    if part in names:
        return part
    return next((name for name in names if _folded(name) == _folded(part)), part)


def _folded(name):
    return unicodedata.normalize("NFD", unicodedata.normalize("NFD", name).casefold())


def _real(absolute):
    real = resolve(absolute)
    if not os.path.isabs(real):  # a stray `:` can make Windows realpath drop the whole prefix
        raise PathError("path did not resolve to an absolute path: %r" % absolute)
    if real.replace("\\", "/").startswith("//"):
        raise PathError("path resolves to a UNC or device form: %r" % absolute)
    return real


def _long(path):
    # the \\?\ form: without it a path past 260 characters reads as "not there" on Windows
    return "\\\\?\\" + os.path.normpath(path) if os.name == "nt" else path


def _git_dir(folder):
    """The git directory that `folder`'s own `.git` gives: the `.git` folder, or the `gitdir:` target of a `.git` file,
    which need not be there. None without one. Raises OSError when it cannot read the file, or when the file's first
    line is longer than any path (_POINTER_LIMIT)."""
    dot_git = os.path.join(folder, ".git")
    if os.path.isdir(_long(dot_git)):
        return dot_git
    if not os.path.isfile(_long(dot_git)):
        return None
    with open(_long(dot_git), "r", encoding="utf-8", errors="replace") as handle:
        first = handle.readline(_POINTER_LIMIT + 1)
    if len(first) > _POINTER_LIMIT:
        raise OSError("the first line of %s is longer than any path" % dot_git)
    first = first.strip()
    if not first.startswith("gitdir:"):
        return None
    return os.path.join(folder, first[len("gitdir:"):].strip())


def _is_git_directory(target):
    """True when `target` is there, holds a `HEAD` and is not a linked worktree's, which carries a `commondir`."""
    return (os.path.isdir(target) and os.path.isfile(os.path.join(target, "HEAD"))
            and not os.path.exists(os.path.join(target, "commondir")))


def _is_main_checkout(folder):
    """True when `folder` holds a repository's own git directory: a `.git` folder, or a `.git` file (a submodule, or
    a repository whose git directory lives elsewhere) whose `gitdir:` target is not a linked worktree's. That is
    where `git rev-parse --git-common-dir` equals `--git-dir`; it is read from the files here because the guard
    runs no git on a tool call."""
    if os.path.isdir(os.path.join(folder, ".git")):
        return True
    try:
        target = _git_dir(folder)
    except OSError:
        return False
    return target is not None and _is_git_directory(target)


def to_repo_relative(path, root):
    return place(path, root)[0]


def unsure(rel):
    return "//" in rel or ("/" in rel and fold(rel.split("/")[0]) == _WORKTREES)


def place(path, root):
    name, prefixes, root_real = _split(path, root)
    if not prefixes:
        return name and _mark_linked(root_real, name), None, None
    folder = os.path.join(root_real, *[part for prefix in prefixes for part in prefix])
    if len(prefixes) == 1 and prefixes[0][0] == _WORKTREES and _in_worktree(folder, name):
        return name, prefixes[0][1], folder
    return "/".join([part for prefix in prefixes for part in prefix] + [name]), None, None


def place_into(path, root):
    folder = _real(_absolute(path))
    if not os.path.isdir(_long(folder)):
        return None
    name = to_repo_relative(folder + "/" + _NEW_FILE, root)
    return name and name[:-len(_NEW_FILE)]


def _mark_linked(root, name):
    """`name`, or, when a folder above the file is a checkout that is not known (_not_known), `name` with an empty
    segment after that folder."""
    parts = name.split("/")
    for depth in range(1, len(parts)):
        if _not_known(os.path.join(root, *parts[:depth]), root):
            return "/".join(parts[:depth]) + "//" + "/".join(parts[depth:])
    return name


def _not_known(folder, root):
    """True when `folder` has a `.git` and is not shown to be a repository of its own or a submodule. A plain `.git`
    folder shows it; a `.git` file, link or junction does when it leads to a git directory that is not the root's."""
    dot_git = os.path.join(folder, ".git")
    try:
        mode = _lstat(dot_git).st_mode
    except (FileNotFoundError, NotADirectoryError):
        return False
    except (OSError, ValueError):
        return True
    if stat.S_ISDIR(mode) and not os.path.isjunction(_long(dot_git)):
        return False
    try:
        target = _git_dir(folder)
        # a network or device name is judged by its text: a look there can wait long for a computer that does not answer
        if target is None or target.replace("\\", "/").startswith("//"):
            return True
        target = _real(target)
        return not _is_git_directory(target) or _in_git_directory_of(root, target)
    except (OSError, ValueError):
        return True


def _in_git_directory_of(root, target):
    """True when `target`, a resolved path, is the git directory of `root` or lies in it, but not below its `modules`,
    where git keeps those of the submodules. It asks the disk whether two folders are one, so no spelling matters."""
    top, below = _git_dir(root), []
    while not os.path.samefile(target, top):
        above, name = os.path.split(target)
        if above == target:
            return False
        below.append(name)
        target = above
    return len(below) < 2 or below[-1] != "modules"


def _lstat(path):
    return os.lstat(_long(path))


def holds_git(folder):
    try:
        _lstat(os.path.join(folder, ".git"))
    except (FileNotFoundError, NotADirectoryError):  # the second below a file, on Linux and macOS: not there either
        return False
    return True


def _in_worktree(folder, name):
    """True when `folder` is a linked worktree's (it holds a `.git` file) and `name`, below it, lies in no other
    checkout: no folder on the way holds a `.git`. False when it cannot look."""
    try:
        if not stat.S_ISREG(_lstat(os.path.join(folder, ".git")).st_mode):
            return False
        for part in name.split("/")[:-1]:
            folder = os.path.join(folder, part)
            if holds_git(folder):
                return False
    except (OSError, ValueError):
        return False
    return True


def _split(path, root):
    """(name, prefixes, root): the name after the (`.worktrees`, slug) pairs that lead it, those pairs as the disk
    spells them, and the resolved root."""
    root_real = _real(_absolute(os.fspath(root) if isinstance(root, os.PathLike) else root))
    if not _is_main_checkout(root_real):
        raise PathError("root is not the main checkout's directory: %r" % (root,))
    target = _real(_absolute(path))
    root_n, target_n = os.path.normcase(root_real), os.path.normcase(target)
    if target_n != root_n and not target_n.startswith(root_n.rstrip(os.sep) + os.sep):
        return None, [], root_real
    parts = [p for p in target[len(root_real):].replace("\\", "/").split("/") if p]
    prefixes = []
    while len(parts) >= 3 and parts[0].translate(_FOLD) == _WORKTREES:
        prefixes.append((parts[0], parts[1]))
        parts = parts[2:]
    if not all(_legal(p) for p in parts):
        raise PathError("name is outside the closed name set: %r" % path)
    return "/".join(parts) or ".", prefixes, root_real


def classify(rel, config):
    if not isinstance(rel, str):
        raise PathError("path is not a string")
    if ".." in [p for p in rel.replace("\\", "/").split("/") if p]:
        raise PathError("name has a .. segment: %r" % rel)
    raw = rel.split("/")  # in a git name only `/` separates
    folded = [p.translate(_FOLD) for p in raw]
    if not all(_plain(p) for p in raw) or folded[0] == _WORKTREES or ".git" in folded:
        return "governing"  # outside the plain set: not guessed at, and the merge tool always refuses governing
    posix = PurePosixPath("/".join(folded))
    for name in CLASSES:
        if name == "docs":  # exact case: on a case-sensitive file system `DOCS/` is another folder
            hit = any(PurePosixPath("/".join(raw)).full_match(p, case_sensitive=True) for p in config["paths"][name])
            if hit and folded[-1] not in _GIT_FILES:
                return name
        elif any(posix.full_match(p.translate(_FOLD), case_sensitive=True) for p in config["paths"][name]):
            return name
    return "code"


# ---------------------------------------------------------------------------------------------------- running git
# On 2026-12-18 a test fixture ran `git init` and `git add -A` in its own temp folder while the caller's GIT_DIR named
# the main checkout, and git emptied that checkout's index (docs/architect-findings.md, A16). So no git call of the
# tools, the skills' scripts or their tests takes these variables from its caller: each names its repository by
# `cwd` or `-C`. The list is the one git itself clears when it moves into another repository (`git rev-parse
# --local-env-vars`, git 2.51: the repository, work tree, index, object store, grafts and replacements, the shallow
# file, the prefix, and the config a parent git passes down), plus GIT_NAMESPACE, which narrows the refs a command
# sees. Identity, dates, GIT_CONFIG_GLOBAL, GIT_CONFIG_NOSYSTEM and GIT_TERMINAL_PROMPT stay: tests and the merge
# tool set them on purpose. GIT_CEILING_DIRECTORIES stays too: it can only stop git's search, never redirect it.
# tools/test_git_env.py fails when the git on the machine names a variable that is not here, and when a git call
# bypasses run_git. A skill that cannot import this module (the roadmap page's git_hours.py) holds a copy of these
# lines, and that test keeps the copy equal.

GIT_DROPPED_ENV = ("GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                   "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_GRAFT_FILE",
                   "GIT_NO_REPLACE_OBJECTS", "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_PREFIX",
                   "GIT_CONFIG", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_NAMESPACE")


def git_env(env=None):
    """A copy of `env` (default os.environ) without the variables of GIT_DROPPED_ENV, in any letter case."""
    return {k: v for k, v in (os.environ if env is None else env).items() if k.upper() not in GIT_DROPPED_ENV}


def run_git(args, cwd=None, env=None, **kwargs):
    """Run `git *args` in `cwd` (or with `-C` in args) with git_env(env); other keywords go to subprocess.run."""
    import subprocess  # here, not at the top: the guard imports this module on every tool call and runs no git
    return subprocess.run(["git"] + list(args), cwd=cwd, env=git_env(env), **kwargs)

