"""Path classes for ATRIO: the one home of "which class is this path".

Callers: the role guard (lane A2, `tools/atrio_guard.py`) and the merge tool (lane C, `tools/merge.py`). It also
reads the installation profile's values block for the guard (brief atrio-20261215-1). And it is the one way the
tools, the skills' scripts and their tests run git (backlog item 120): see "running git" at the end.

Contract
  parse_config(text)         -> dict   validate `.claude/atrio.json` text; raise ConfigError, never a default
  load_config(path)          -> dict   read a file, then parse_config; a missing file raises ConfigError
  to_repo_relative(p, root)  -> str | None
                                       the repo-relative POSIX path of a tool call's path, or None when the
                                       path lies outside the repository ("." is the root itself). Raises
                                       PathError for a path it cannot place: not a string, not absolute,
                                       starting with "~", or still UNC or device form after resolution.
                                       Callers treat PathError as "refuse".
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
    refused: to_repo_relative strips the prefix, and classify sees the name within the worktree.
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
  - to_repo_relative strips `.worktrees/<slug>/` (repeatedly) when a path remains after the slug, so a disk
    path inside a worktree gets its name within that worktree and `.worktrees/x/.claude/atrio.json` is
    governing. `.worktrees` and `.worktrees/<slug>` alone stay literal. classify never strips.
  - `root` is the main checkout, the folder that holds `.worktrees/`, never the session's cwd and never a
    worktree. It goes through the same absolute-path handling as a target and must be an existing directory
    that holds a `.git` directory (a worktree has a `.git` file, a subfolder has none); otherwise PathError.
  - to_repo_relative resolves both sides with os.path.realpath, so a symlink or junction cannot disguise the
    target, and compares case-insensitively on Windows. Either separator is accepted; `..` is resolved.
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
import string
from pathlib import PurePosixPath

CLASSES = ("governing", "ceo_gated", "code", "docs")  # check order; "code" is also the fallback
_WORKTREES = ".worktrees"
_FOLD = str.maketrans(string.ascii_uppercase, string.ascii_lowercase)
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
        if text == "/tmp" or text.startswith("/tmp/"):
            # Git Bash's `/tmp` is the temp folder. Python 3.13+ no longer counts a drive-less `/x` as absolute, so
            # it would be refused as "not inside a drive"; it is mapped to the folder it names instead.
            import tempfile  # here, not at the top: the guard imports this module on every tool call
            text = tempfile.gettempdir().replace("\\", "/") + text[len("/tmp"):]
    # The next check and the absolute test in _real are redundant with the closed name set; they stay as
    # defence in depth, because a stray colon makes Windows realpath drop the whole prefix.
    if os.name == "nt" and ":" in text[2:]:
        raise PathError("path has a stray colon (stream or drive-relative form): %r" % path)
    if text.startswith("~") or not os.path.isabs(text) or (os.name == "nt" and text.startswith("//")):
        raise PathError("path is not an absolute path inside a drive (write it as d:/folder/file): %r" % path)
    return text


def _real(absolute):
    real = os.path.realpath(absolute)
    if not os.path.isabs(real):  # a stray `:` can make Windows realpath drop the whole prefix
        raise PathError("path did not resolve to an absolute path: %r" % absolute)
    if real.replace("\\", "/").startswith("//"):
        raise PathError("path resolves to a UNC or device form: %r" % absolute)
    return real


def _is_main_checkout(folder):
    """True when `folder` holds a repository's own git directory: a `.git` folder, or a `.git` file (a submodule, or
    a repository whose git directory lives elsewhere) whose `gitdir:` target is not a linked worktree's. That is
    where `git rev-parse --git-common-dir` equals `--git-dir`; it is read from the files here because the guard
    runs no git on a tool call. A linked worktree's git directory carries a `commondir` file."""
    dot_git = os.path.join(folder, ".git")
    if os.path.isdir(dot_git):
        return True
    if not os.path.isfile(dot_git):
        return False
    try:
        with open(dot_git, "r", encoding="utf-8", errors="replace") as handle:
            first = handle.readline().strip()
    except OSError:
        return False
    if not first.startswith("gitdir:"):
        return False
    target = first[len("gitdir:"):].strip()
    if not os.path.isabs(target):
        target = os.path.join(folder, target)
    return os.path.isdir(target) and not os.path.exists(os.path.join(target, "commondir"))


def to_repo_relative(path, root):
    root_real = _real(_absolute(os.fspath(root) if isinstance(root, os.PathLike) else root))
    if not _is_main_checkout(root_real):
        raise PathError("root is not the main checkout's directory: %r" % (root,))
    target = _real(_absolute(path))
    root_n, target_n = os.path.normcase(root_real), os.path.normcase(target)
    if target_n != root_n and not target_n.startswith(root_n.rstrip(os.sep) + os.sep):
        return None
    parts = [p for p in target[len(root_real):].replace("\\", "/").split("/") if p]
    while len(parts) >= 3 and parts[0].translate(_FOLD) == _WORKTREES:
        parts = parts[2:]
    if not all(_legal(p) for p in parts):
        raise PathError("name is outside the closed name set: %r" % path)
    return "/".join(parts) or "."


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

