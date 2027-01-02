"""The merge tool of ATRIO (brief ceo-trio-20261211-1, lane C).

    python tools/merge.py <branch> <head> [--brief ID] [--repo DIR] [--local-branch] [--on-github]

`<branch>` is `issue/<slug>` and `<head>` its full 40-character sha. The tool takes the run lock (one run at a time
per main checkout), fetches, refuses unless `origin`'s branch is at that head, checks the standard's
conditions of a merge at that exact head (and that the lane's state line in the brief's lane file is not older than
the verdict it merges on), merges in a scratch worktree, runs the required check on the merge result,
pushes that exact commit to `origin`'s integration branch with a plain push, then fast-forwards the main checkout.
When the push is rejected because that branch moved on the board only, it merges again on the new base, runs every
check but the required one again there, and pushes that (at most ten times; the tests that read the board run on the
first new base only). The contract, every refusal and the record formats are in `docs/merge-tool.md`; this
docstring only fixes the exit codes.
With `--local-branch` the branch is this repository's `refs/heads/<branch>` and origin must have no branch of
that name; the tool pushes the merge commit only, so the branch is never pushed as a branch.
Before the required check, `premerge.py` beside the tool searches what the branch adds for private text.
With `--on-github` the required check is GitHub's public check (`merge_github.py`) in place of the suite here: the
merge commit is made first, pushed to the passing branch `issue/candidate-<slug>`, and that commit goes to the
integration branch only when its check is green. The passing branch is deleted at every end.

Exit codes
  0  merged and the main checkout advanced, or already merged and nothing left to advance
  1  usage error or an unexpected failure (nothing was pushed)
  2  refused; the reason is printed and nothing was changed except the fetched remote-tracking refs
  3  the push was rejected: the base moved, and not on the board only (or kept moving): re-run. Or origin takes no
     push to that branch: the message names the way out. Nothing was changed on origin
  4  merged on origin, but the main checkout was not advanced. Re-run to retry only the fast-forward
  5  busy: another merge run holds the lock; its seat and start time are printed. Nothing was changed. Run again
     when it ends

Everything the tool trusts (path classes, verdicts, waivers, the CEO's go) is read from origin, never from the
branch or from a working tree: the config from the integration branch, the records from the branch the config's
`records` key names. Three config keys set the tool's shape for an adopting project (`integration_branch`,
`required_check`, `records`; `merge_settings`); with none of them it is this repository's: `main`, the suite,
`board/`. A fourth, `risky`, lists the paths whose change needs two readers, but for the smallest task, whose
ticket on the integration branch is read for it. The standard library only; Python 3.13
or later (atrio_paths needs it).
"""
import argparse
import collections
import datetime
import errno
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import unicodedata

sys.dont_write_bytecode = True  # it runs from a project's copy too, and leaves no __pycache__ there
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_paths  # noqa: E402

REMOTE = "origin"
BASE = "main"
SUITE = ["skills", "tools"]
# The required check (the config key `required_check`, ruling atrio-20261214-1/cto/2): the command's words, run with
# no shell in the scratch worktree. PYTHON_ARG as the first word is the tool's own interpreter, so no tracked file
# names a machine path. This default is this repository's suite; only with it do marked tests run again after a board-only
# move.
PYTHON_ARG = "{python}"
DEFAULT_CHECK = [PYTHON_ARG, "-m", "pytest"] + SUITE + ["-q", "-p", "no:cacheprovider"]
# Seconds for one run of the required check. It ends a hung run; it does not judge a slow machine.
SUITE_TIMEOUT = 5400
# The most parts of the suite side by side on this computer, seen to work in 14 to 32 minutes on 20 processors (T-67).
MOST_PARTS = 12
EXIT_OK, EXIT_ERROR, EXIT_REFUSED, EXIT_PUSH_REJECTED, EXIT_NOT_ADVANCED, EXIT_BUSY = 0, 1, 2, 3, 4, 5
# The run lock: a file in the main checkout's git folder, never deleted (deleting a lock file is what makes a
# stale-file rule necessary), and one byte of it locked by the operating system, far past the holder's line so that
# a reader of the line is never blocked (a Windows byte lock is mandatory). A dead holder frees it at once.
LOCK_FILE = "atrio-merge.lock"
LOCK_OFFSET = 2 ** 30
# The board-only re-merge: at most this many rebuilds in one run, then exit 3 as before.
REMERGE_LIMIT = 10
# The tests that list or walk this repository's own checkout carry this pytest marker. A re-merge runs them again on
# the first new base only (CEO-85): until then the suite's result is carried over only for the tests that cannot see a
# board path, and after it theirs is carried over as well.
CHECKOUT_MARKER = "real_checkout"
# The tests GitHub's runners skip for want of a signed-in program (conftest.py): `--on-github` runs them here.
SKIPPED_THERE_MARKER = "needs_claude"
SCRATCH_PREFIX = "atrio-merge-"
# `--on-github`: the branch whose push starts GitHub's check of the merge commit (the workflow runs on `issue/**`), and
# the file in the git folder that names each one pushed and not yet seen gone. Only what that file names is deleted,
# and only while origin's branch still holds the commit it names.
PASSING_PREFIX = "issue/candidate-"
PASSING_FILE = "atrio-merge-passing.json"

_BRANCH = re.compile(r"issue/[A-Za-z0-9][A-Za-z0-9._-]*\Z")
_BRIEF = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")
_TASK_BRANCH = re.compile(r"issue/(T-[1-9][0-9]{0,8})(?:-.*)?\Z")
_SHA = re.compile(r"[0-9a-f]{40}\Z")
_READER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")
_FOLD = atrio_paths._FOLD
_REGULAR_MODES = ("100644", "100755")
_ABSENT = "000000"
# Names a branch may never touch: the roles write them directly on the integration branch. The config key
# `main_only` adds patterns; no config can remove these.
MAIN_ONLY_DEFAULT = ("board/**",)
# The merge result's guard must start: its path in the result tree (one constant, so the rename can change it),
# the sub-agent entry the hook runs, and how long each harmless call may take.
GUARD_ENTRY = "tools/atrio_guard.py"
GUARD_TIMEOUT = 30
GUARD_PROBE_AGENT = "merge-tool-probe"
GUARD_PROBE_SESSION = "merge-tool-probe"  # the session id of the window that holds the probe seat
GUARD_PROBE_ROLE = "merge-tool-probe-role"
GUARD_PROBE_PLAIN = "merge-tool-probe-plain"  # the session id of a window that holds no seat
GUARD_WORDS = ("role", "subagent", "session")  # the guard's entries, the word after its script in a hook command
# The text a CEO-gated, governing or instruction file may hold (the CEO's ruling on invisible text, as the CTO's
# forward line turned it into an allowlist): printable ASCII, TAB, LF, a CR directly before LF, and a few characters
# the files use. The set is read from the config's `allowed_text`; this is the default when the key is absent, and
# a branch can change the key only as a governing change, which the tool always refuses.
ALLOWED_TEXT_DEFAULT = {"ranges": [["0020", "007E"]], "chars": ["0009", "000A", "00A7", "2026", "2260", "2192"],
                        "cr_before_lf": True}
_HEX = re.compile(r"[0-9A-Fa-f]{4,6}\Z")
_RESULT_LINE = re.compile(r"\d+ passed\b")
_BAD_RESULT = re.compile(r"\b(failed|errors?)\b")
_VERDICTS = ("PASS", "PASS-WITH-MINORS", "FAIL")
_OWNERS = ("CTO", "CEO")
# The path patterns the base config must list before the tool runs: the CEO's ruling on nested instruction and
# configuration files. A ruling change is one edit here.
REQUIRED_PATTERNS = {
    "governing": ("**/.claude/**", "**/.mcp.json", "**/.worktreeinclude", "**/.gitattributes"),
    "ceo_gated": ("**/CLAUDE.md", "**/CLAUDE.local.md", "**/AGENTS.md"),
}
_INSTRUCTION_FILES = ("claude.md", "claude.local.md", "agents.md")
# The blunt rule: an `@` not directly after an ASCII letter or digit may be an import, and no Markdown is parsed.
_AT = re.compile(r"(?<![A-Za-z0-9])@")


class Refusal(Exception):
    """The branch may not merge. `reasons` names each cause; nothing was changed."""

    def __init__(self, *reasons):
        super().__init__("; ".join(reasons))
        self.reasons = list(reasons)


class GitError(Exception):
    pass


class Busy(Exception):
    """Another run holds the run lock. `label` is its line, a dict or None: what it says, never a reason to act."""

    def __init__(self, label):
        super().__init__("another merge run holds the lock")
        self.label = label


def show(text):
    """A name safe to print on any console: non-ASCII and control characters are escaped."""
    return ascii(text)


# ---------------------------------------------------------------------------------------------------- git


def _env(extra=None):
    """The environment of every process the tool starts: without the inherited git variables that could point
    git at another repository (atrio_paths.GIT_DROPPED_ENV), and never waiting on a password prompt. Plain git
    calls of the required check read the original objects, as `git` below does. run_git drops that variable: `git` says
    it by an option, and a check that asks git through run_git still sees what `git replace` shows."""
    env = atrio_paths.git_env()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_NO_REPLACE_OBJECTS"] = "1"
    env.update(extra or {})
    return env


def git(args, cwd, input_bytes=None, check=True):
    """Run git; return the CompletedProcess (bytes). With check, a non-zero exit raises GitError. It never looks at what
    `git replace` shows in an object's place: a push sends the original, so that is what is searched and
    merged."""
    proc = atrio_paths.run_git(["--no-replace-objects"] + list(args), cwd=cwd, env=_env(), input=input_bytes,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and proc.returncode != 0:
        raise GitError("git %s failed (%d): %s" % (" ".join(args[:3]), proc.returncode,
                                                   proc.stderr.decode("utf-8", "replace").strip()))
    return proc


def git_text(args, cwd, **kw):
    return git(args, cwd, **kw).stdout.decode("utf-8", "replace").strip()


def default_repo(cwd):
    """The main checkout: the first worktree git lists for the repository that holds `cwd`."""
    out = git_text(["worktree", "list", "--porcelain"], cwd)
    first = out.splitlines()[0] if out else ""
    if not first.startswith("worktree "):
        raise GitError("cannot find the main checkout from %s" % cwd)
    return first[len("worktree "):]


def check_grafts(repo):
    """Refuse when `.git/info/grafts` holds anything: git's older way to show other parents, which no option turns
    off."""
    try:
        size = os.path.getsize(os.path.join(repo, git_text(["rev-parse", "--git-path", "info/grafts"], repo)))
    except FileNotFoundError:
        return
    if size:
        raise Refusal("this repository's .git/info/grafts is not empty: it makes git show other parents than a commit "
                      "has, so a commit could go unseen; remove the file and run again")


def is_ancestor(repo, ancestor, descendant):
    return git(["merge-base", "--is-ancestor", ancestor, descendant], repo, check=False).returncode == 0


def parse_raw(data, ids=False):
    """Parse `git diff --raw -z --no-renames`: [(old_mode, new_mode, status, name_bytes)]; with `ids`,
    [(old_mode, new_mode, old_id, new_id, status, name_bytes)]."""
    tokens = data.split(b"\0")
    if tokens and tokens[-1] == b"":
        tokens.pop()
    if len(tokens) % 2:
        raise GitError("unreadable raw diff output")
    entries = []
    for meta, name in zip(tokens[0::2], tokens[1::2]):
        fields = meta.decode("ascii", "replace").lstrip(":").split()
        if len(fields) != 5:
            raise GitError("unreadable raw diff entry")
        entries.append(tuple(fields) + (name,) if ids else (fields[0], fields[1], fields[4], name))
    return entries


def raw_diff(repo, args):
    cmd = ["diff", "--raw", "-z", "--no-renames", "--no-ext-diff", "--no-textconv", "--ignore-submodules=none"]
    return parse_raw(git(cmd + list(args), repo).stdout)


def tree_diff(repo, old, new):
    """Every entry that differs between two trees (or commits), with full object ids: [(old_mode, new_mode, old_id,
    new_id, status, name_bytes)]. The plumbing command, because `git diff --raw` shortens the ids. A submodule's
    `ignore` setting must never hide a gitlink, as in raw_diff."""
    cmd = ["diff-tree", "-r", "-z", "--no-renames", "--ignore-submodules=none", old, new]
    return parse_raw(git(cmd, repo).stdout, ids=True)


def find_imports(text):
    """Line numbers of every `@` not immediately preceded by an ASCII letter or digit. No Markdown is parsed: a
    fence, a code span or an odd space character hides nothing."""
    return [number for number, line in enumerate(text.split("\n"), 1) if _AT.search(line)]


def instruction_problem(data):
    """Why an instruction file's bytes are refused, or None: not strict UTF-8, a NUL byte, or a possible import."""
    if b"\0" in data:
        return "holds a NUL byte, so its text cannot be read reliably"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as err:
        return "is not strict UTF-8 (invalid byte at offset %d)" % err.start
    lines = find_imports(text)
    if lines:
        return ("has an @ not directly after a letter or digit on line %s: it may be an import that pulls in "
                "another file's text under this file's review" % ", ".join(map(str, lines[:5])))
    return None


def instruction_entries(repo):
    """Every instruction file in the index: [(name_bytes, mode, sha)], at any depth and in any ASCII case."""
    listing = git(["ls-files", "-s", "-z"], repo).stdout
    found = []
    for entry in listing.split(b"\0"):
        meta, _, raw = entry.partition(b"\t")
        fields = meta.split()
        name = raw.decode("utf-8", "replace")
        if len(fields) == 3 and name.rsplit("/", 1)[-1].translate(_FOLD) in _INSTRUCTION_FILES:
            found.append((raw, fields[0].decode("ascii"), fields[1].decode("ascii")))
    return found


def check_instruction_imports(repo, found=None):
    """Refuse reasons for every instruction file in the merge result (the index) that holds an `@` import, is not
    a blob, or is not plain text."""
    if found is None:
        found = instruction_entries(repo)
    blobs = read_blobs(repo, sorted({sha for _, _, sha in found}))
    reasons = []
    for raw, _mode, sha in found:
        name = raw.decode("utf-8", "replace")
        data = blobs.get(sha)
        if data is None:
            reasons.append("%s is not a regular file's contents (its index entry is not a blob), so it cannot be "
                           "read" % show(name))
            continue
        problem = instruction_problem(data)
        if problem:
            reasons.append("%s %s" % (show(name), problem))
    return reasons


_CHECKOUT_ATTRS = ("filter", "working-tree-encoding")


def check_instruction_attributes(repo, found=None):
    """Refuse reasons for every instruction file whose `filter` or `working-tree-encoding` attribute is set in the
    merge result's index: either can make the checked-out bytes differ from the reviewed, stored ones."""
    if found is None:
        found = instruction_entries(repo)
    if not found:
        return []
    proc = git(["check-attr", "--cached", "-z", "--stdin"] + list(_CHECKOUT_ATTRS), repo,
               input_bytes=b"".join(raw + b"\0" for raw, _m, _s in found))
    tokens = proc.stdout.split(b"\0")
    if tokens and tokens[-1] == b"":
        tokens.pop()
    if len(tokens) % 3:
        raise GitError("unreadable git check-attr output")
    reasons = []
    for path, attr, value in zip(tokens[0::3], tokens[1::3], tokens[2::3]):
        if value not in (b"unspecified", b"unset"):
            reasons.append("%s has the attribute %s set (%s): the checked-out text can differ from the stored, "
                           "reviewed text" % (show(path.decode("utf-8", "replace")), attr.decode("ascii", "replace"),
                                              show(value.decode("utf-8", "replace"))))
    return reasons


def allowed_text(config):
    """The allowed text as (ranges, chars, cr_before_lf), from the config's `allowed_text` or the default. The shape is
    {"ranges": [["0020", "007E"]], "chars": ["00A7"], "cr_before_lf": true}: code points as 4 to 6 hex digits, no
    other key. A malformed value is a refusal."""
    spec = config.get("allowed_text", ALLOWED_TEXT_DEFAULT)

    def code(value):
        if not isinstance(value, str) or not _HEX.match(value) or int(value, 16) > 0x10FFFF or (
                0xD800 <= int(value, 16) <= 0xDFFF):
            raise Refusal("allowed_text in the config is malformed: %r is not a code point as 4 to 6 hex digits" % (
                value,))
        return int(value, 16)

    if not isinstance(spec, dict) or set(spec) != {"ranges", "chars", "cr_before_lf"}:
        raise Refusal('allowed_text in the config is malformed: it must be an object with exactly the keys '
                      '"ranges", "chars" and "cr_before_lf"')
    if not isinstance(spec["ranges"], list) or not isinstance(spec["chars"], list) or not isinstance(
            spec["cr_before_lf"], bool):
        raise Refusal("allowed_text in the config is malformed: ranges and chars are lists, cr_before_lf a boolean")
    ranges = []
    for pair in spec["ranges"]:
        if not isinstance(pair, list) or len(pair) != 2:
            raise Refusal("allowed_text in the config is malformed: each range is a [low, high] pair")
        low, high = code(pair[0]), code(pair[1])
        if low > high:
            raise Refusal("allowed_text in the config is malformed: the range %s-%s is backwards" % tuple(pair))
        ranges.append((low, high))
    return ranges, {code(c) for c in spec["chars"]}, spec["cr_before_lf"]


def disallowed_characters(text, allowed):
    """[(line, column, character)] for every character outside the allowed text `allowed` (see allowed_text): a CR
    passes only directly before LF (a lone CR can overwrite a line on a terminal)."""
    ranges, chars, cr_before_lf = allowed
    found = []
    line, column = 1, 0
    for index, char in enumerate(text):
        column += 1
        point = ord(char)
        ok = point in chars or any(low <= point <= high for low, high in ranges)
        if char == "\r":
            ok = cr_before_lf and text[index + 1:index + 2] == "\n"
        if not ok:
            found.append((line, column, char))
        if char == "\n":
            line, column = line + 1, 0
    return found


def check_invisible_text(repo, config, found_instructions=None):
    """Refuse reasons for every CEO-gated, governing or instruction file of the merge result (the index) that is
    not strict UTF-8 or holds a character outside the allowed text (the config's `allowed_text`, else the default).
    Other characters can spell text a terminal and `git diff` do not show, so a go would approve words the CEO
    cannot see. Instruction files that are not UTF-8 are already reported by check_instruction_imports and are not
    reported twice."""
    allowed = allowed_text(config)
    if found_instructions is None:
        found_instructions = instruction_entries(repo)
    instruction_names = {raw for raw, _m, _s in found_instructions}
    listing = git(["ls-files", "-s", "-z"], repo).stdout
    wanted = []
    for entry in listing.split(b"\0"):
        meta, _, raw = entry.partition(b"\t")
        fields = meta.split()
        if len(fields) != 3:
            continue
        name = raw.decode("utf-8", "replace")
        try:
            klass = atrio_paths.classify(name, config)
        except atrio_paths.PathError:
            klass = "governing"
        if klass in ("governing", "ceo_gated") or raw in instruction_names:
            wanted.append((raw, fields[1].decode("ascii")))
    blobs = read_blobs(repo, sorted({sha for _, sha in wanted}))
    reasons = []
    for raw, sha in wanted:
        name = show(raw.decode("utf-8", "replace"))
        data = blobs.get(sha)
        if data is None:
            reasons.append("%s is not a regular file's contents (its index entry is not a blob), so it cannot be "
                           "checked against the allowed text" % name)
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as err:
            if raw not in instruction_names:
                reasons.append("%s is a CEO-gated or governing file that is not strict UTF-8 (invalid byte at "
                               "offset %d), so it cannot be checked against the allowed text" % (name, err.start))
            continue
        hits = disallowed_characters(text, allowed)
        if hits:
            shown = "; ".join("U+%04X (%s) at line %d, column %d" % (
                ord(c), unicodedata.name(c, unicodedata.category(c)), ln, col) for ln, col, c in hits[:3])
            reasons.append("%s holds %d character(s) outside the allowed text, %s: a go or review cannot see "
                           "them (allowed: printable ASCII, TAB, LF, CR before LF, and the config's allowed_text)"
                           % (name, len(hits), shown))
    return reasons


_PROJECT_DIR = "$CLAUDE_PROJECT_DIR"
_SEATS = ("cto", "architect", "tl")


def _dollar_in_single_quotes(command):
    """True when a `$` sits inside single quotes in `command`: the shell would not expand it."""
    single = double = escaped = False
    for char in command:
        if escaped:
            escaped = False
        elif char == "\\" and not single:
            escaped = True
        elif char == "'" and not double:
            single = not single
        elif char == '"' and not single:
            double = not double
        elif char == "$" and single:
            return True
    return False


def hook_scripts(command):
    """([(path in the project, the word after it)], the command's words) for the `.py` a hook command names. A command
    with no `.py` names none. The forms read: `"$CLAUDE_PROJECT_DIR/x.py"`, `"$CLAUDE_PROJECT_DIR"/x.py` (the docs'
    form), `${CLAUDE_PROJECT_DIR}/x.py` and a path relative to the project (`x.py`, `./x.py`). Anything else that
    names a `.py` refuses the merge, because the tool must not guess at what the hook runs: an absolute path,
    another variable, `~`, `..`, a command that does not parse, a `$` in single quotes, and a `.py` that is not a
    word of its own (inside a quoted program, say, or after `#`: the lexer reads no comments)."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        lexer.commenters = ""
        tokens = list(lexer)
    except ValueError as exc:
        if ".py" not in command:
            return [], []
        raise Refusal("a hook command in .claude/settings.json names a .py but cannot be read (%s): %s" % (
            exc, show(command[:200]))) from None
    if ".py" not in command:
        return [], tokens
    if _dollar_in_single_quotes(command):
        raise Refusal("a hook command in .claude/settings.json names a .py and has a $ inside single quotes, which "
                      "the shell does not expand: %s" % show(command[:200]))
    found = []
    for index, token in enumerate(tokens):
        if not token.endswith(".py"):
            continue
        rel = token.replace("${CLAUDE_PROJECT_DIR}", _PROJECT_DIR)
        if rel.startswith(_PROJECT_DIR + "/"):
            rel = rel[len(_PROJECT_DIR) + 1:]
        elif rel.startswith("./"):
            rel = rel[2:]
        if (not rel or rel.startswith(("/", "~")) or "$" in rel or "\\" in rel or ":" in rel
                or any(part in ("", "..") for part in rel.split("/"))):
            raise Refusal("a hook command in .claude/settings.json names %s, which the tool cannot place in the "
                          "project (it reads $CLAUDE_PROJECT_DIR/x.py, \"$CLAUDE_PROJECT_DIR\"/x.py, "
                          "${CLAUDE_PROJECT_DIR}/x.py and a relative x.py)" % show(token))
        found.append((rel, tokens[index + 1] if index + 1 < len(tokens) else None))
    if command.count(".py") > len(found):
        raise Refusal("a hook command in .claude/settings.json holds .py %d time(s) but only %d word(s) end in "
                      ".py: the tool cannot tell what it runs: %s" % (command.count(".py"), len(found),
                                                                      show(command[:200])))
    return found, tokens


def guard_entries(probe):
    """The guard scripts the result's own hooks run, in the result tree: every `.py` named by a command in
    `.claude/settings.json`'s hooks must exist, and those followed by `role`, `subagent` or `session` are the
    guards. With no settings file, or none naming a guard (not armed yet), the constant GUARD_ENTRY. A settings file
    that is not JSON, or a hook script that is missing, refuses: it would break every session as surely as a broken
    guard."""
    return list(dict.fromkeys(rel for rel, _word in _guard_hooks(probe))) or [GUARD_ENTRY]


def session_guards(probe):
    """The guard scripts a hook of the result's `.claude/settings.json` runs as `<script> session`: the probe calls
    that entry too (a settings file that does not name it may hold a guard that has no such entry)."""
    return list(dict.fromkeys(rel for rel, word in _guard_hooks(probe) if word == "session"))


def _guard_hooks(probe):
    """[(guard script, the entry word after it)] for every hook command of the result's settings file."""
    path = os.path.join(probe, ".claude", "settings.json")
    if not os.path.isfile(path):
        return []
    try:
        with open(path, encoding="utf-8-sig") as handle:
            settings = json.load(handle)
    except (OSError, ValueError) as exc:
        raise Refusal("the merge result's .claude/settings.json cannot be read (%s): every session in the project "
                      "would break" % exc) from None
    commands = []

    def walk(node):
        if isinstance(node, dict):
            if isinstance(node.get("command"), str):
                commands.append(node["command"])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(settings.get("hooks") if isinstance(settings, dict) else None)
    guards = []
    for command in commands:
        found, tokens = hook_scripts(command)
        for rel, following in found:
            if not os.path.isfile(os.path.join(probe, *rel.split("/"))):
                raise Refusal("a hook command in .claude/settings.json runs %s, which the merge result does not "
                              "have: every call it guards would fail" % show(rel))
            if following in GUARD_WORDS and (rel, following) not in guards:
                guards.append((rel, following))
        if any(t in GUARD_WORDS for t in tokens) and not any(f in GUARD_WORDS for _r, f in found):
            raise Refusal("a hook command in .claude/settings.json names role, subagent or session but no guard "
                          "script the tool can read (a module form, an option and the like are not read): %s"
                          % show(command[:200]))
    return guards


def _role_with_a_seat(config):
    """A role key of the config's write_allowlist that holds a seat (cto, architect or tl): (key, seat) or None."""
    table = config.get("write_allowlist")
    for key in sorted(table) if isinstance(table, dict) else []:
        if key.rsplit("-", 1)[-1] in _SEATS:
            return key, key.rsplit("-", 1)[-1]
    return None


def _allowlisted_path(config, role):
    """A repository path on `role`'s write allowlist that is neither governing nor CEO-gated, or None: a pattern
    without wildcards as it stands, else a probe file in the folder the pattern names."""
    for pattern in config["write_allowlist"][role]:
        if not isinstance(pattern, str):
            continue
        candidates = [pattern] if not any(c in pattern for c in "*?[") else (
            [pattern.rstrip("*").rstrip("/") + "/guard-probe.md"] if pattern.endswith(("/**", "/*")) else [])
        for path in candidates:
            try:
                klass = atrio_paths.classify(path, config)
            except atrio_paths.PathError:
                continue
            if klass not in ("governing", "ceo_gated") and atrio_paths.match_any(path, config["write_allowlist"][role],
                                                                                 exact=True):
                return path
    return None


def guard_probe_calls(probe, scratch_root, config, session=False):
    """The harmless calls the guard must answer, as [(entry args, hook input, expected)], `expected` True (allowed)
    or False (a well-formed deny): see `check_guard_starts`. `probe` is the folder the guard runs in; with a role
    that holds a seat, a seat file naming GUARD_PROBE_SESSION is written there, and only there. `scratch_root` holds
    the path no allowlist sees. With `session`, the `session` entry's calls follow. The merge tool and the setup
    check (tools/atrio_check.py) share this list and `run_guard_call`: one convention for calling the guard."""
    outside = os.path.join(scratch_root, "outside", "guard-probe.md")  # a Write the project's allowlists never see
    window = {"session_id": GUARD_PROBE_SESSION, "transcript_path": os.path.join(probe, "transcript.jsonl"),
              "cwd": probe, "permission_mode": "default", "hook_event_name": "PreToolUse",
              "tool_use_id": "toolu_merge_tool_probe"}
    tools = [("Bash", {"command": "echo guard probe"}), ("Write", {"file_path": outside, "content": "x\n"}),
             ("Read", {"file_path": outside}),
             ("Agent", {"description": "probe", "prompt": "say hello", "subagent_type": "general-purpose"}),
             ("Edit", {"file_path": outside, "old_string": "a", "new_string": "b"}),
             ("SendMessage", {"to": "nobody", "message": "hello"})]
    calls = [(["subagent"], dict(window, tool_name=name, tool_input=data), True) for name, data in tools]
    calls += [(["subagent"], dict(window, agent_type=GUARD_PROBE_AGENT, tool_name=name, tool_input=data), True)
              for name, data in tools[:2]]
    inside = os.path.join(probe, "docs", "guard-probe.md")  # a docs-class path: the guard answers, and writes nothing
    calls.append((["subagent"], dict(window, agent_type=GUARD_PROBE_AGENT, tool_name="Write",
                                     tool_input={"file_path": inside, "content": "x\n"}), True))
    write = dict(window, tool_name="Write", tool_input=tools[1][1])
    seated = _role_with_a_seat(config)
    if seated:
        seats = os.path.join(probe, ".claude", "atrio", "seats")
        os.makedirs(seats, exist_ok=True)
        with open(os.path.join(seats, seated[1] + ".json"), "w", encoding="utf-8") as handle:
            json.dump({"session_id": window["session_id"]}, handle)
        calls.append((["role", seated[0]], write, True))
        listed = _allowlisted_path(config, seated[0])
        if listed:  # past the seat check, the class check and the allowlist match
            calls.append((["role", seated[0]], dict(window, tool_name="Write", tool_input={
                "file_path": os.path.join(probe, *listed.split("/")), "content": "x\n"}), True))
    calls.append((["role", GUARD_PROBE_ROLE], write, False))
    if not session:
        return calls
    # The `session` entry: a window that holds no seat passes every kind of call, and the holder of the seat above
    # gets its role's rules (so the entry runs past the lookup into them).
    plain = dict(window, session_id=GUARD_PROBE_PLAIN)
    calls += [(["session"], dict(plain, tool_name=name, tool_input=data), True) for name, data in tools]
    calls.append((["session"], dict(plain, tool_name="Write", tool_input={"file_path": inside, "content": "x\n"}),
                  True))
    if seated:
        calls += [(["session"], call, True) for args, call, _ in list(calls) if args == ["role", seated[0]]]
    return calls


def run_guard_call(entry, args, call, probe, env, timeout=None):
    """The one convention for calling the guard as the hook does: the tool's interpreter, `-I <script> <args>`, the
    hook input on stdin, `probe` as the working folder, the time limit (GUARD_TIMEOUT unless given). Returns (exit
    code, stdout, stderr) as stripped text; a time-out raises subprocess.TimeoutExpired."""
    proc = subprocess.run([sys.executable, "-I", entry] + list(args), cwd=probe, env=env,
                          input=json.dumps(call).encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          timeout=GUARD_TIMEOUT if timeout is None else timeout)
    return (proc.returncode, proc.stdout.decode("utf-8", "replace").strip(),
            proc.stderr.decode("utf-8", "replace").strip())


def guard_answered(code, out, err, expected):
    """True when the guard answered as `expected`: True, an allowed call, is exit 0 with nothing on stdout (a deny
    decision is printed there) and nothing on stderr; False is exit 0, a well-formed deny and nothing on stderr; a
    text is such a deny whose reason holds that text."""
    if expected is True:
        return code == 0 and not out and not err
    if code != 0 or err or not _is_deny(out):  # a refusal must be a well-formed deny, not a crash
        return False
    return expected is False or expected in _deny_reason(out)


def check_guard_starts(scratch, config):
    """Prove that the merge result's guard starts and answers harmless calls (docs/architect-findings.md A9).

    The result's index is exported to a probe folder beside the worktree (with an empty `.git` folder, which the
    guard wants in a main checkout), and each guard script is run there as the hook runs it: the tool's interpreter,
    `-I <script> <entry>`, a PreToolUse call on stdin, CLAUDE_PROJECT_DIR set. The script is the one the result's
    `.claude/settings.json` hooks name, else GUARD_ENTRY. The calls are harmless: the guard only answers, and a
    probe Write names a file that is never created:
    - the main window (no `agent_type`, the hook fields a role window sends) to the `subagent` entry, one call per
      kind of tool (Bash, Write, Read, Agent, Edit, SendMessage): each must pass;
    - an unnamed sub-agent type, to `subagent`: a Bash `echo`, a Write outside the project and a Write to a docs-class
      path in it (the guard's class and record checks): each must pass;
    - a role of the config's `write_allowlist` that holds a seat, with a seat file in the probe: a Write outside the
      project and a Write to a path on the role's allowlist, so the role entry runs past the seat check, the class
      check and the allowlist match;
    - an unknown role: it must be denied with a well-formed decision and exit 0;
    - when a hook runs a script as `<script> session` (session_guards), that entry too: a window that holds no seat,
      one call per kind of tool and a Write to a docs-class path, must pass; the holder of the seat above, the role's
      two Writes, must pass; and with a seat file that is not JSON beside it, a Write of the window that holds no
      seat must be denied with a reason that names that file (the way back from a broken seat file).
    An allowed call is exit 0 with nothing on stdout (a deny decision is printed there) and nothing on stderr. A
    missing script, a crash, a deny where an allow is expected, noise or a time-out refuses the merge."""
    probe = os.path.join(scratch.root, "guard-probe")
    os.makedirs(probe)
    git(["checkout-index", "-a", "--prefix=" + probe.replace("\\", "/") + "/"], scratch.path)
    os.makedirs(os.path.join(probe, ".git"), exist_ok=True)
    plain_calls = guard_probe_calls(probe, scratch.root, config)
    session_calls = guard_probe_calls(probe, scratch.root, config, session=True)[len(plain_calls):]
    seated = _role_with_a_seat(config)
    # a seat file that cannot be read gives the refusal that names it, not a crash: the way back a lock-out needs.
    # Its seat is one the probe holds no file for.
    broken = [s for s in _SEATS if not seated or s != seated[1]][0]
    env = _env({"CLAUDE_PROJECT_DIR": probe})
    sessions = session_guards(probe)
    for script in guard_entries(probe):
        entry = os.path.join(probe, *script.split("/"))
        if not os.path.isfile(entry):
            raise Refusal("the merge result has no guard at %s: with the guard armed, every window in the project "
                          "would be locked (docs/architect-findings.md A9)" % script)
        for args, call, allowed in plain_calls + (session_calls if script in sessions else []):
            _probe_call(script, entry, args, call, allowed, probe, env)
        if script in sessions:
            seats = os.path.join(probe, ".claude", "atrio", "seats")
            os.makedirs(seats, exist_ok=True)
            path = os.path.join(seats, broken + ".json")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("{not json")
            try:
                write = [c for a, c, _ in session_calls if c["tool_name"] == "Write"][0]
                _probe_call(script, entry, ["session"], write, "seats/%s.json" % broken, probe, env)
            finally:
                os.remove(path)


def guard_call_label(args, call):
    """How a probe call is named in a refusal: who sends it, the tool, and the entry."""
    if args[0] == "session":
        who = "role-window" if call["session_id"] == GUARD_PROBE_SESSION else "main-window"
    else:
        who = ("main-window" if "agent_type" not in call and args[0] == "subagent" else
               "sub-agent" if args[0] == "subagent" else "role-window")
    return "%s %s call to the %s entry" % (who, call["tool_name"], args[0])


def _probe_call(script, entry, args, call, expected, probe, env):
    """Run one probe call: `expected` is True (allowed), False (a well-formed deny) or a text the deny's reason must
    hold (the session entry's refusal that names a broken seat file)."""
    label = guard_call_label(args, call) + (" with a broken seat file" if isinstance(expected, str) else "")
    try:
        code, out, err = run_guard_call(entry, args, call, probe, env)
    except subprocess.TimeoutExpired:
        raise Refusal("the merge result's guard (%s) did not answer a harmless %s within %d s"
                      % (script, label, GUARD_TIMEOUT)) from None
    if not guard_answered(code, out, err, expected):
        raise Refusal("the merge result's guard (%s) did not answer a harmless %s as expected (exit %d, "
                      "stdout %s, stderr %s): armed, it would lock every window in the project" % (
                          script, label, code, show(out[:300]), show(err[:300])))


def _is_deny(out):
    try:
        decision = json.loads(out)["hookSpecificOutput"]
        return decision["permissionDecision"] == "deny" and decision["hookEventName"] == "PreToolUse"
    except (ValueError, KeyError, TypeError):
        return False


def _deny_reason(out):
    try:
        reason = json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]
    except (ValueError, KeyError, TypeError):
        return ""
    return reason if isinstance(reason, str) else ""


def read_blobs(repo, shas):
    """Blob contents by sha through one `git cat-file --batch`; None for anything that is not a blob."""
    if not shas:
        return {}
    data = git(["cat-file", "--batch"], repo,
               input_bytes=("\n".join(shas) + "\n").encode("ascii")).stdout
    out, pos = {}, 0
    for sha in shas:
        nl = data.index(b"\n", pos)
        header = data[pos:nl].split()
        if len(header) == 3:  # `<sha> <type> <size>`: the contents follow, whatever the type
            size = int(header[2])
            out[sha] = data[nl + 1:nl + 1 + size] if header[1] == b"blob" else None
            pos = nl + 1 + size + 1
        else:  # `<name> missing`
            out[sha] = None
            pos = nl + 1
    return out


# ------------------------------------------------------------------------------------------ records


def parse_front_matter(text):
    """The one record grammar: front matter between two `---` lines, each line `key: value`.

    A value is a scalar or an inline list `[a, b]` (parsed to a list of strings). Nothing nested, no blank or
    continuation lines, no repeated key. Returns a dict, or None when the text is not a well-formed record."""
    if not isinstance(text, str):
        return None
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None
    fields = {}
    for line in lines[1:end]:
        match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*):(?: (.*))?", line)
        if not match or match.group(1) in fields:
            return None
        value = (match.group(2) or "").strip()
        if value.startswith("["):
            if not value.endswith("]"):
                return None
            items = [i.strip() for i in value[1:-1].split(",")]
            if items == [""]:
                items = []
            if any(not i or "[" in i or "]" in i for i in items):
                return None
            value = items
        elif "[" in value or "]" in value:
            return None
        fields[match.group(1)] = value
    return fields


def _scalar(rec, key, pattern=None):
    value = rec.get(key)
    if not isinstance(value, str) or not value:
        return None
    if pattern is not None and not re.fullmatch(pattern, value):
        return None
    return value


def _numbers(rec, key, required):
    value = rec.get(key)
    if value is None:
        return [] if not required else None
    if not isinstance(value, list) or not all(re.fullmatch(r"[0-9]+", v) for v in value):
        return None
    numbers = [int(v) for v in value]
    return None if len(set(numbers)) != len(numbers) else numbers


def read_verdict(rec):
    """A verdict dict, or None when the record does not count (malformed or inconsistent)."""
    if not isinstance(rec, dict):
        return None
    brief, branch = _scalar(rec, "brief", _BRIEF.pattern), _scalar(rec, "branch", _BRANCH.pattern)
    head, stage, verdict = _scalar(rec, "head", _SHA.pattern), _scalar(rec, "stage", "[12]"), _scalar(rec, "verdict")
    must_fix, ceo_only = _numbers(rec, "must_fix", True), _numbers(rec, "ceo_only", False)
    if None in (brief, branch, head, stage, must_fix, ceo_only) or verdict not in _VERDICTS:
        return None
    if not set(ceo_only) <= set(must_fix):
        return None
    if verdict != "FAIL" and must_fix:
        return None  # a PASS with a Must-fix
    if verdict == "FAIL" and stage == "2" and not must_fix:
        return None  # a stage-2 FAIL names at least one Must-fix
    return {"brief": brief, "branch": branch, "head": head, "stage": int(stage), "verdict": verdict,
            "must_fix": must_fix, "ceo_only": ceo_only}


def read_reader(rec):
    """The agent id in a record's line `reader:`: whose verdict it is, or, in a waiver, whose verdict it is for. None
    without the line, "" when the line holds no agent id. It is no part of read_verdict's answer, because
    tools/record_review.py compares that answer from before and after it adds the line."""
    if "reader" not in rec:
        return None
    reader = (_scalar(rec, "reader", _READER.pattern) or "").lower()
    while reader.startswith("agent-"):  # one reader has one name, however often a hand put the prefix
        reader = reader.removeprefix("agent-")
    return reader


def read_waiver(rec):
    if not isinstance(rec, dict) or rec.get("kind") != "waiver":
        return None
    brief, branch = _scalar(rec, "brief", _BRIEF.pattern), _scalar(rec, "branch", _BRANCH.pattern)
    head, finding = _scalar(rec, "head", _SHA.pattern), _scalar(rec, "finding", "[0-9]+")
    owner, reason = _scalar(rec, "owner"), _scalar(rec, "reason")
    if None in (brief, branch, head, finding, reason) or owner not in _OWNERS:
        return None
    return {"brief": brief, "branch": branch, "head": head, "finding": int(finding), "owner": owner}


def read_go(rec):
    """The CEO's go. One without `branch` and `head` does not count yet (consult 3, section 7)."""
    if not isinstance(rec, dict) or rec.get("kind") != "go":
        return None
    brief, branch = _scalar(rec, "brief", _BRIEF.pattern), _scalar(rec, "branch", _BRANCH.pattern)
    head, paths = _scalar(rec, "head", _SHA.pattern), rec.get("paths")
    if None in (brief, branch, head) or not isinstance(paths, list) or not paths:
        return None
    return {"brief": brief, "branch": branch, "head": head, "paths": paths}


def load_records(repo, commit, folder=atrio_paths.RECORDS_PATH_DEFAULT):
    """Every record file under `<folder>/reviews` and `<folder>/decisions` at `commit` (direct children, `.md`,
    regular blobs). Returns (verdicts, waivers, gos), each a list of (file path, record); a verdict and a waiver also
    hold `reader` (read_reader)."""
    reviews, decisions = folder + "/reviews", folder + "/decisions"
    tree = git(["ls-tree", "-r", "-z", commit, "--", reviews, decisions], repo).stdout
    wanted = []
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        meta, _, name = entry.partition(b"\t")
        try:
            mode, kind, sha = meta.decode("ascii").split()
            path = name.decode("utf-8")
        except (ValueError, UnicodeError):
            continue
        parent, _, leaf = path.rpartition("/")
        if mode in _REGULAR_MODES and kind == "blob" and leaf.endswith(".md") and parent in (reviews, decisions):
            wanted.append((path, sha))
    blobs = read_blobs(repo, [sha for _, sha in wanted])
    verdicts, waivers, gos = [], [], []
    for path, sha in wanted:
        try:
            rec = parse_front_matter((blobs[sha] or b"").decode("utf-8"))
        except UnicodeError:
            continue
        if rec is None:
            continue
        if path.startswith(reviews + "/"):
            verdict = read_verdict(rec)
            if verdict:
                verdicts.append((path, dict(verdict, reader=read_reader(rec))))
        else:
            waiver, go = read_waiver(rec), read_go(rec)
            if waiver:
                waivers.append((path, dict(waiver, reader=read_reader(rec))))
            if go:
                gos.append((path, go))
    return verdicts, waivers, gos


# ------------------------------------------------------------------------------------------ the lane's state line
# Brief atrio-20261216-2, Lane Records (backlog item 111): before a lane merges, the TL writes its state line in the
# brief's lane file, so the lane file tells the truth at the merge. The lane file's "## Lanes" list names each lane and its
# branch; its "## Lane states" bullets that start with a UTC time and "Lane <name>:" are the lane's state lines.

_LANE_ENTRY = re.compile(r"^\s*[-*]\s+\*\*Lane\s+(.+?)\*\*")
_LANE_STATE = re.compile(r"^\s*[-*]\s+(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}):(\d{2}))?(?:\s*UTC)?\s*:?\s+Lane\s+(.+?)\s*:")
_ISSUE_BRANCH = re.compile(r"issue/[A-Za-z0-9][A-Za-z0-9._-]*")


def _section(lines, name):
    """(the index of the line after the heading `## name`, the index of the next `## ` heading) or None. The heading
    is the name alone: `## Lanes (plan; ...)` of an older lane file is another section and not this one."""
    for at, entry in enumerate(lines):
        if entry.rstrip() == "## " + name:
            end = next((i for i in range(at + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
            return at + 1, end
    return None


def lane_list(text):
    """The lanes of a lane file's `## Lanes` list: [(name, branch or None, line number)], or None when the file has
    no such list (an older lane file keeps its plan in a table under another heading)."""
    lines = text.replace("\r\n", "\n").split("\n")
    span = _section(lines, "Lanes")
    if span is None:
        return None
    found = []
    for at in range(*span):
        match = _LANE_ENTRY.match(lines[at])
        if match:
            name = match.group(1).strip().rstrip(":").strip()
            tail = [lines[at]]
            for later in lines[at + 1:span[1]]:
                if _LANE_ENTRY.match(later) or re.match(r"\s*[-*]\s", later) or not later.strip():
                    break
                tail.append(later)
            branch = _ISSUE_BRANCH.search(" ".join(tail))
            found.append((name, branch.group(0) if branch else None, at + 1))
    return found or None


def lane_states(text):
    """The state lines of a lane file, as {lane name: [(UTC minute as a datetime, line number)]}. A bullet under
    `## Lane states` that starts with a date, an optional time, "UTC", then "Lane <name>:". A date with no time counts
    as that day's 00:00."""
    lines = text.replace("\r\n", "\n").split("\n")
    span = _section(lines, "Lane states")
    out = {}
    if span is None:
        return out
    for at in range(*span):
        match = _LANE_STATE.match(lines[at])
        if match:
            day, hour, minute, name = match.groups()
            try:
                when = datetime.datetime.fromisoformat(day).replace(
                    hour=int(hour or 0), minute=int(minute or 0), tzinfo=datetime.timezone.utc)
            except ValueError:
                continue
            out.setdefault(name.strip(), []).append((when, at + 1))
    return out


def check_lane_line(repo, commit, folder, branch, verdict_file, brief, place="the records' branch"):
    """Refuse a lane merge whose lane's newest state line is older than the verdict record it merges on. The lane file
    is `<folder>/briefs/<brief>/lanes.md` at `commit` (the commit the records were read from); the lane is the entry of
    its `## Lanes` list that names `branch`; the verdict's time is the time of the newest commit that touched the
    verdict file by its author time (a rebase rewrites the committer time, never the author time), to the minute (a
    state line has no seconds), and a state line one minute older than that still holds (a line and a verdict
    committed together). Nothing is refused, and nothing said, when the branch has no verdict file (a docs-only
    branch), when the brief has no lane file, or when the lane file has no `## Lanes` list that names a branch (an
    older form). A list that names branches, but not this one, is refused: the lane is to be added to it."""
    if verdict_file is None or not brief:
        return
    path = "%s/briefs/%s/lanes.md" % (folder, brief)
    blob = git(["cat-file", "blob", "%s:%s" % (commit, path)], repo, check=False)
    if blob.returncode != 0:
        return
    try:
        text = blob.stdout.decode("utf-8-sig")
    except UnicodeError:
        return
    lanes = lane_list(text)
    name = next((n for n, b, _ in lanes or [] if b == branch), None)
    if name is None:
        if any(b for _, b, _ in lanes or []):  # a new-form list that leaves this branch out
            raise Refusal("%s is in no entry of the \"## Lanes\" list of %s on %s: add its lane, with the branch in "
                          "backticks, and its state line under \"## Lane states\", and run again" % (
                              branch, path, place))
        return
    stamp = git_text(["log", "-1", "--format=%at", commit, "--", verdict_file], repo)
    if not stamp.isdigit():
        return
    recorded = datetime.datetime.fromtimestamp(int(stamp), datetime.timezone.utc).replace(second=0, microsecond=0)
    mine = lane_states(text).get(name)
    newest = max(w for w, _ in mine) if mine else None
    if newest is not None and newest >= recorded - datetime.timedelta(minutes=1):
        return
    shown = recorded.strftime("%Y-%m-%d %H:%M UTC")
    had = ("its newest state line there is %s" % newest.strftime("%Y-%m-%d %H:%M UTC")) if newest else (
        "it has no state line there")
    raise Refusal("Lane %s (%s): %s, older than its verdict %s (recorded %s). Write \"<yyyy-mm-dd hh:mm> UTC Lane %s: "
                  "merging on its verdict %s\" under \"## Lane states\" of %s on %s, and run again" % (
                      name, branch, had, verdict_file, shown, name, verdict_file, path, place))

# ------------------------------------------------------------------------------------------ checks


def main_only_patterns(config):
    """The built-in patterns, the config's `main_only` list, and the records' folder when the records are on the
    integration branch (`records`, atrio_paths.records_place). A malformed list or `records` key is a refusal."""
    extra = config.get("main_only", [])
    try:
        atrio_paths.check_patterns("main_only", extra)
        records_branch, folder = atrio_paths.records_place(config)
    except atrio_paths.ConfigError as exc:
        raise Refusal(str(exc)) from None
    patterns = list(MAIN_ONLY_DEFAULT) + [p for p in extra if p not in MAIN_ONLY_DEFAULT]
    if records_branch is None and folder + "/**" not in patterns:
        patterns.append(folder + "/**")  # a branch could otherwise carry a record that approves a later branch
    return patterns


def risky_patterns(config):
    """The config's list `risky`, or None without the key: then the tool knows no risky change, and refuses two
    readers on the very same commit. A malformed list is a refusal."""
    if "risky" not in config:
        return None
    try:
        atrio_paths.check_patterns("risky", config["risky"])
    except atrio_paths.ConfigError as exc:
        raise Refusal(str(exc)) from None
    return config["risky"]


def main_only_hit(name, config):
    """True when `name` (any ASCII case) matches a main-only pattern, or is the folder a `x/**` pattern names."""
    patterns = main_only_patterns(config)
    if atrio_paths.match_any(name, patterns, exact=False):
        return True
    return any(name.translate(_FOLD) == p[:-3].translate(_FOLD) for p in patterns if p.endswith("/**"))


def check_paths(entries, config, ignored):
    """The per-name refusals. `entries` is [(old_mode, new_mode, status, name_bytes)] from every diff the tool
    looked at. Returns (reasons, classes by name)."""
    reasons, classes = [], {}
    for old, new, _status, raw in entries:
        try:
            name = raw.decode("utf-8")
        except UnicodeError:
            reasons.append("a name is not valid UTF-8: %s" % show(raw))
            continue
        for mode in (old, new):
            if mode not in _REGULAR_MODES and mode != _ABSENT:
                reasons.append("%s has mode %s: only regular files (100644, 100755) merge through the tool"
                               % (show(name), mode))
                break
        try:
            klass = atrio_paths.classify(name, config)
        except atrio_paths.PathError as exc:
            reasons.append("%s: %s" % (show(name), exc))
            continue
        classes[name] = klass
        if klass == "governing":
            reasons.append("%s is a governing path (or a name outside the plain set): it changes only in an /atrio "
                           "window, never through the tool" % show(name))
        if main_only_hit(name, config):
            reasons.append("%s is main-only (board/** and the config's main_only patterns): the roles write it "
                           "directly on the integration branch (briefs, state, reviews, decisions), never through "
                           "an issue/ branch"
                           % show(name))
    for name in sorted(ignored):
        reasons.append("%s is covered by the base's ignore rules: git would overwrite a local file there without "
                       "a word" % show(name))
    return sorted(set(reasons)), classes


def last_touching(repo, base_sha, head, per_commit, wanted, names=()):
    """The last commit in base..head whose first-parent diff touches a class in `wanted`, or one of `names`.

    Returns (sha or None, reason or None). The last one is the single newest member: every other such commit is its
    ancestor. When several are unrelated there is no last one, and the answer is a reason."""
    order = git_text(["rev-list", "--topo-order", "%s..%s" % (base_sha, head)], repo).split()
    members = [c for c in order if any(k in wanted or n in names for n, k in per_commit[c].items())]
    if not members:
        return None, None
    last = members[0]  # topological order lists every commit before its parents, so no member is newer
    inside = set(git_text(["rev-list", "%s..%s" % (base_sha, last)], repo).split())
    if not all(m in inside for m in members):
        return None, "the branch's %s commits do not form one line, so there is no single last one to review" % (
            "/".join(sorted(wanted)))
    return last, None


def placed(verdicts, branch, since):
    """The verdicts of `branch` that count, each with the commit it counts at (`counts_at`) and the number of verdicts
    for its brief that failed at the commit it names (`fails_there`). `since` is the branch from its head back to the
    last commit that needs a verdict. Only docs came after that one, so whoever read a commit of `since` has read all of
    it, and the verdict counts there. Of one reader, for one brief, only the newest of these stays. A stage-1 pass is a
    reading that was begun: it goes where its reader said anything else. The head that a verdict names stays as it is:
    its waivers name it too."""
    age = {commit: number for number, commit in enumerate(since)}
    verdicts = [(p, v) for p, v in verdicts if v["branch"] == branch]
    late = [v for _, v in verdicts if v["head"] in age]

    def stays(verdict):
        theirs = [v for v in late if (v["brief"], v["reader"]) == (verdict["brief"], verdict["reader"])]
        said = [v for v in theirs if v["stage"] == 2 or v["verdict"] == "FAIL"] or theirs
        return verdict in said and age[verdict["head"]] == min(age[v["head"]] for v in said)

    def fails(verdict):  # counted before any goes: a waiver without a reader may have been meant for each of them
        return sum((v["verdict"], v["head"], v["brief"]) == ("FAIL", verdict["head"], verdict["brief"])
                   for _, v in verdicts)

    return [(p, dict(v, counts_at=since[-1] if v in late else v["head"], fails_there=fails(v)))
            for p, v in verdicts if v not in late or not v["reader"] or stays(v)]


def find_verdicts(verdicts, branch, last, brief, by_reader):
    """Every verdict of `branch` that counts at `last` (placed), as [(file, verdict)]. More than one is a refusal,
    unless each names a reader of its own. Without `by_reader` (the config has a list `risky`) two that name the very
    same commit are refused whoever they are from."""
    found = [(p, v) for p, v in verdicts if v["branch"] == branch and v["counts_at"] == last
             and (brief is None or v["brief"] == brief)]
    if len(found) < 2:
        return found
    for head in sorted({v["head"] for _, v in found}) if not by_reader else ():
        here = [p for p, v in found if v["head"] == head]
        if len(here) > 1:
            raise Refusal("more than one verdict file names %s at %s: %s" % (branch, head[:8], ", ".join(here)))
    reason = "more than one verdict file names %s at %s or a later docs commit: %s" % (
        branch, last[:8], ", ".join(p for p, _ in found))
    unnamed = [p for p, v in found if not v["reader"]]
    readers = [(v["brief"], v["reader"]) for _, v in found]
    twice = sorted({r for b, r in readers if r and readers.count((b, r)) > 1})
    if unnamed:
        reason += "; the header of %s lacks the line `reader: <the reader's agent id>`" % ", ".join(unnamed)
    if twice:
        reason += "; reader %s has more than one of them" % ", ".join(twice)
    if unnamed or twice:
        raise Refusal(reason + ". Several verdicts count only when each names its reader and no two of one reader name "
                               "the same commit")
    if len({v["brief"] for _, v in found}) > 1:
        raise Refusal(reason + "; they name different briefs, so say which one with --brief")
    return found


def open_faults(path, verdict, waivers, by_reader):
    """(why `verdict`, in the file `path`, does not pass; the waiver files it rests on). With `by_reader` a waiver that
    names a reader is for that reader's verdict alone, and one that names none counts only where a single verdict failed
    at the commit it names: a finding's number alone would fit both."""
    whose = " (reader %s)" % verdict["reader"] if by_reader and verdict["reader"] else ""
    if verdict["stage"] != 2:
        return ["the verdict %s at %s%s is a stage-1 result; a merge needs a stage-2 review" % (
            path, verdict["head"][:8], whose)], []
    if verdict["verdict"] != "FAIL":
        return [], []
    return unwaived(path, verdict, waivers, by_reader, whose)


def unwaived(path, verdict, waivers, by_reader, whose):
    """open_faults for a FAIL of either stage: each Must-fix without a waiver that fits, and the waivers that do."""
    several = by_reader and verdict["fails_there"] > 1

    def is_for_this(waiver):
        if not by_reader:
            return True
        return not several if waiver["reader"] is None else bool(waiver["reader"]) and (
            waiver["reader"] == verdict["reader"])

    problems, used = [], []
    for finding in verdict["must_fix"]:
        fitting = [(p, w) for p, w in waivers if (w["brief"], w["branch"], w["head"], w["finding"]) ==
                   (verdict["brief"], verdict["branch"], verdict["head"], finding)]
        mine = [(p, w) for p, w in fitting if is_for_this(w)]
        if not mine:
            reason = "Must-fix %d of %s is not waived at %s%s" % (finding, path, verdict["head"][:8], whose)
            if several:
                reason += ("; more than one verdict failed at that commit, so a waiver counts only with the line "
                           "`reader: <agent id>` of the verdict it is for")
            elif fitting:
                reason += "; %s names another reader" % ", ".join(p for p, _ in fitting)
            problems.append(reason)
        elif finding in verdict["ceo_only"] and not any(w["owner"] == "CEO" for _, w in mine):
            problems.append("Must-fix %d is marked ceo_only: only the CEO may waive it (%s at %s%s)" % (
                finding, path, verdict["head"][:8], whose))
        else:
            used.extend(p for p, _ in mine)
    return problems, used


def later_fails(after, verdicts, waivers, branch, reader, head, by_reader=True):
    """The FAILs that count at a commit in `after` (newest first), by anyone but `reader` (None: by anyone): (why each one
    still blocks, the verdict files and the waiver files that answer the rest). Either stage counts, and so does a verdict
    of another brief or without a reader: nothing shows that it is `reader`'s own. The answer is a pass of the same
    reader at a later commit, or a waiver of every Must-fix. `by_reader` is open_faults'."""
    problems, files, used = [], [], []
    passed = {}  # reader -> the file of his pass, at a commit later than the one at hand
    for commit in after:
        here = [(p, v) for p, v in verdicts if (v["branch"], v["counts_at"]) == (branch, commit)]
        passed_here = {}
        for path, verdict in here:
            who = verdict["reader"]
            if reader and who == reader:
                continue
            if verdict["verdict"] == "FAIL":
                faults, waived_by = unwaived(path, verdict, waivers, by_reader, "")
                if not verdict["must_fix"]:
                    faults = ["it names no Must-fix that could be waived"]
                elif who and sum((v["reader"], v["verdict"], v["brief"]) == (who, "FAIL", verdict["brief"])
                                 for _, v in here) > 1:
                    faults = ["the same reader failed it twice there, so a waiver would not say which one it is for"]
                if faults and who in passed:
                    files += [path, passed[who]]
                    continue
                if faults:
                    problems.append("%s failed it at %s (%s, stage %d) under brief %s, and that stands until %s passes "
                                    "a later commit up to %s, or each Must-fix is waived%s: %s" % (
                                        "reader " + who if who else "a reader whom the record does not name",
                                        verdict["head"], path, verdict["stage"], verdict["brief"],
                                        "the same reader" if who else "the record has the line `reader: <the reader's "
                                        "agent id>` and that reader", head,
                                        ", or a second reader passes %s too" % after[0] if reader else " under that brief",
                                        "; ".join(faults)))
                    continue
                files.append(path)
                used += waived_by
            if who and verdict["stage"] == 2:
                passed_here[who] = path
        passed.update(passed_here)
    return problems, files, used


def second_reader(repo, base_sha, head, path, verdict, records, need, per_commit, touched):
    """For a risky change with one verdict at the last head, `verdict`, which passed: the newest commit up to there that
    another reader passed and this one has a stage-2 verdict on too. What came later are the mends this reader asked
    for and saw, so no name of `touched` (the branch's names on the list) may be new after it, and no other reader's
    FAIL may stand from it on. An older such commit could only have more against it, so the newest one decides. Returns
    (the verdict files the merge rests on, the waiver files they rest on); `need` opens a refusal."""
    verdicts, waivers, _gos = records
    branch, last, reader = verdict["branch"], verdict["counts_at"], verdict["reader"]
    if not reader:
        raise Refusal("%s. The header of %s, the only verdict at %s, lacks the line `reader: <the reader's agent id>`, "
                      "so two readers cannot be told apart. Missing: that line, and a passing verdict of a second "
                      "reader at %s" % (need, path, last, last))
    order = git_text(["rev-list", "--topo-order", "%s..%s" % (base_sha, last)], repo).split()
    alone, unnamed = [], []
    for at, commit in enumerate(order):
        here = [(p, v) for p, v in verdicts if (v["branch"], v["counts_at"], v["brief"]) ==
                (branch, commit, verdict["brief"])]
        own = [p for p, v in here if v["reader"] == reader and v["stage"] == 2]
        for other_path, other in here:
            if not other["reader"] and own and not open_faults(other_path, other, waivers, True)[0]:
                unnamed.append(other_path)
            if not other["reader"] or other["reader"] == reader or sum(
                    v["reader"] == other["reader"] for _, v in here) > 1:
                continue
            problems, used = open_faults(other_path, other, waivers, True)
            if problems:
                continue
            if not own:
                alone.append("reader %s passed at %s (%s), where reader %s has no stage-2 verdict on record" % (
                    other["reader"], commit[:8], other_path, reader))
                unnamed += [p for p, v in here if not v["reader"] and v["stage"] == 2]
                continue
            both = "%s. Readers %s and %s both read %s" % (need, other["reader"], reader, commit)
            by_then = {name for earlier in order[at:] for name in per_commit[earlier]}
            new = [name for name in touched if name not in by_then]
            reasons = []
            if new:
                reasons.append("%s, but the branch touches %s, on the list `risky`, only after it. Missing: a passing "
                               "verdict of a second reader at %s" % (both, ", ".join(map(show, new)), last))
            fails, files, more = later_fails(order[:at + 1], verdicts, waivers, branch, reader, head)
            reasons += ["%s, but %s" % (both, fail) for fail in fails]
            if reasons:
                raise Refusal(*reasons)
            return sorted({other_path, *own, *files}), sorted({*used, *more})
    reason = ("%s. Only reader %s passed at the last head, %s (%s). Missing: a passing verdict of a second reader at "
              "%s" % (need, reader, last, path, last))
    if alone:
        reason += (". An earlier pass counts only at a commit that both have read: %s; so the earlier reader must read "
                   "again at %s" % ("; ".join(alone), last))
    if unnamed:
        reason += (". The header of %s lacks the line `reader: <the reader's agent id>`: where it is the other reader's "
                   "pass, or reader %s's own verdict there, that line may be all that is missing" % (
                       ", ".join(dict.fromkeys(unnamed)), reader))
    raise Refusal(reason)


def smallest_ticket(repo, base_sha, folder, verdict, verdicts):
    """(the ticket by which one reader's pass is enough at a place on the list `risky`, None), or (None, why it is not):
    the CEO's yes of 2027-01-01 for a task of 1 x 1 that nobody calls risky. The ticket is read at the base, in the
    records' `folder` there (None: the records have a branch of their own). `verdict` is the one at the last head.
    `verdicts` are all on record: a FAIL of anybody else under the task's number, at any commit and in either stage,
    asks for two whatever came after it, since the task is then no longer the plain case that the yes was for."""
    lead = "One reader is enough only for a task of 1 x 1 that nobody calls risky, and "
    if folder is None:
        return None, lead + "the records have a branch of their own, so no ticket is read"

    def number(branch):
        match = _TASK_BRANCH.match(branch)
        return match and match.group(1)

    tid = number(verdict["branch"])
    if tid is None:
        return None, lead + "%s names no task" % verdict["branch"]
    if verdict["brief"] != tid:
        return None, lead + "its verdict is for brief %s, and the branch for %s" % (verdict["brief"], tid)
    if not verdict["reader"]:
        return None, lead + "its verdict names no reader"
    if verdict["verdict"] == "FAIL":
        return None, lead + "its one reader failed it: a waiver is no pass"
    fails = [p for p, v in verdicts if v["verdict"] == "FAIL" and v["reader"] != verdict["reader"]
             and tid in (v["brief"], number(v["branch"]))]
    if fails:
        return None, lead + "another reader, or one whom the record does not name, failed it: %s" % ", ".join(fails)
    wanted = re.compile(re.escape(folder) + r"/tasks/[^/]+/" + re.escape(tid) + r"\.md\Z")
    found = []
    for entry in git(["ls-tree", "-r", "-z", base_sha, "--", folder + "/tasks"], repo).stdout.split(b"\0"):
        meta, _, name = entry.partition(b"\t")
        path = name.decode("utf-8", "replace")
        if wanted.match(path):
            found.append((path, meta.decode("ascii").split()))
    if not found:
        return None, lead + "the integration branch has no ticket %s.md" % tid
    if len(found) > 1:
        return None, lead + "%s has more than one ticket: %s" % (tid, ", ".join(show(p) for p, _ in found))
    path, (mode, _kind, sha) = found[0]
    try:
        header = parse_front_matter(read_blobs(repo, [sha])[sha].decode("utf-8")) if mode in _REGULAR_MODES else None
    except UnicodeError:
        header = None
    if header is None:
        return None, lead + "the header of %s cannot be read" % path
    for key, value in (("kind", "task"), ("tid", tid), ("state", "in work"), ("size", "1 x 1"), ("risky", "no")):
        if header.get(key) != value:  # what it says instead is not shown: only the place is
            return None, lead + "%s does not say `%s: %s`" % (path, key, value)
    return path, None


def check_conditions(repo, base_sha, head, branch, brief, per_commit, classes, records,
                     place=(atrio_paths.RECORDS_PATH_DEFAULT, "%s/%s" % (REMOTE, BASE)), risky=None, tickets=None):
    """The conditions of a merge, but for the required check, which runs on the merge. `place` is (the records'
    folder, the remote branch they were read from), for the reasons. `risky` is the config's list (risky_patterns):
    a branch with a commit that touches a name on it needs two readers, or a smallest task's ticket in `tickets`, the
    records' folder on the integration branch (None: they are elsewhere; smallest_ticket). Returns (brief, verdict file
    or None, other record files to name in the merge message)."""
    # by file name, so that the answer never hangs on the order the records came in
    records = verdicts, waivers, gos = [sorted(kind, key=lambda record: record[0]) for kind in records]
    by_reader = risky is not None
    touched = sorted(n for n in classes if by_reader and atrio_paths.match_any(n, risky, exact=False))
    need = "%s changes %s, on the list `risky` in .claude/atrio.json, so two different readers must pass it" % (
        branch, ", ".join(map(show, touched[:5])) + (" and %d more" % (len(touched) - 5) if touched[5:] else ""))
    named = []
    last, why = last_touching(repo, base_sha, head, per_commit, {"ceo_gated", "code"}, touched)
    if why:
        raise Refusal(why)
    verdict_file = None
    if last is None:
        if brief is None:
            raise Refusal("a docs-only branch has no verdict to name its brief: pass --brief")
    else:
        order = git_text(["rev-list", "--topo-order", "%s..%s" % (base_sha, head)], repo).split()
        since = order[:order.index(last) + 1]
        on_record = verdicts
        verdicts = placed(verdicts, branch, since)
        records = verdicts, waivers, gos
        found = find_verdicts(verdicts, branch, last, brief, by_reader)
        if not found:
            reason = ("no verdict names %s at %s, the last head that touched a %s path, or at a later commit (the "
                      "verdict must be in %s/reviews on %s, well formed and consistent)" % (
                          (branch, last, "non-docs or risky" if touched else "non-docs") + place))
            raise Refusal(*([reason, need] if touched else [reason]))
        problems = []
        for path, verdict in found:
            faults, used = open_faults(path, verdict, waivers, by_reader)
            problems += faults
            named += used
        if problems:
            raise Refusal(*problems)
        verdict_file, verdict = found[0]
        brief = verdict["brief"]
        # `brief` says whose passes carry the merge. A finding is about the code, which is the same under every brief, so
        # each FAIL from the last head on is asked about here, at the commit it names.
        everyone = [(p, dict(v, counts_at=v["head"])) for p, v in verdicts]
        fails, answered, used = later_fails(since, everyone, waivers, branch, None, head, by_reader)
        if fails:
            raise Refusal(*fails)
        named += used
        others = [p for p, _ in found[1:]]
        if touched and not others:
            try:
                others, used = second_reader(repo, base_sha, head, verdict_file, verdict, records, need, per_commit,
                                             touched)
            except Refusal as refusal:
                ticket, missing = smallest_ticket(repo, base_sha, tickets, verdict, on_record)
                if missing:
                    raise Refusal(*refusal.reasons, missing) from None
                others, used = [ticket], []
            named += used
        named = [p for p in dict.fromkeys(others + answered + named) if p != verdict_file]
    gated = sorted(n for n, k in classes.items() if k == "ceo_gated")
    if gated:
        last_gated, why = last_touching(repo, base_sha, head, per_commit, {"ceo_gated"})
        if why:
            raise Refusal(why)
        covering = [(p, g) for p, g in gos if g["branch"] == branch and g["head"] == last_gated
                    and g["brief"] == brief and set(gated) <= set(g["paths"])]
        if not covering:
            raise Refusal("CEO-gated %s need the CEO's recorded go in %s/decisions on %s: kind: go, brief %s, "
                          "branch %s, head %s (the last commit on a CEO-gated path), paths covering every one" % (
                              ", ".join(show(n) for n in gated), place[0], place[1], brief, branch, last_gated))
        named.append(covering[0][0])
    return brief, verdict_file, named


# ------------------------------------------------------------------------------------------ the run


def _force_rm(func, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


class Scratch:
    """A temporary folder that holds the scratch worktree; removed on exit, whatever happened. A rebuild's scratch
    sits inside the run's own (`inside`), so the run's line in the lock names one folder for everything."""

    def __init__(self, repo, inside=None):
        self.repo = repo
        self.root = tempfile.mkdtemp(prefix=SCRATCH_PREFIX, dir=inside)
        self.path = os.path.join(self.root, "wt")
        self.added = False

    def add(self, sha):
        git(["worktree", "add", "--detach", self.path, sha], self.repo)
        self.added = True

    def close(self):
        if self.added:
            git(["worktree", "remove", "--force", self.path], self.repo, check=False)
        try:  # a failed clean-up must never turn a pushed merge into "nothing pushed"
            if sys.version_info >= (3, 12):
                shutil.rmtree(self.root, onexc=_force_rm)
            else:
                shutil.rmtree(self.root, onerror=_force_rm)
        except OSError as exc:
            print("warning: could not remove the scratch folder %s: %s" % (self.root, exc), file=sys.stderr)


def say(text):
    print(text, flush=True)


# ------------------------------------------------------------------------------------------ the run lock


def _session_seat(repo):
    """The seat whose file in the main checkout names this session (CLAUDE_CODE_SESSION_ID), else "unknown". A label
    only: nothing is refused over it."""
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    folder = os.path.join(repo, ".claude", "atrio", "seats")
    try:
        names = sorted(n for n in os.listdir(folder) if n.endswith(".json")) if sid else []
    except OSError:
        return "unknown"
    for name in names:
        try:
            with open(os.path.join(folder, name), encoding="utf-8") as handle:
                record = json.load(handle)
        except (OSError, ValueError):
            continue
        if isinstance(record, dict) and record.get("session_id") == sid:
            return name[:-len(".json")]
    return "unknown"


# The errors that mean "another process holds the lock": msvcrt.locking gives EACCES (EDEADLOCK after its own
# retries), flock gives EAGAIN or EWOULDBLOCK. Any other error is a failure, not a busy lock.
_HELD = {errno.EACCES, errno.EAGAIN, errno.EWOULDBLOCK} | ({errno.EDEADLOCK} if sys.platform == "win32" else set())


class RunLock:
    """One merge run at a time per main checkout, held by the operating system (as the gauge's SeatLock is).

    The file is `atrio-merge.lock` in the main checkout's git folder: outside the working tree, never tracked, never
    deleted. The holder's line at its start (seat, start time, process id, branch, head, scratch folder) is a label:
    no rule reads it to decide who holds the lock; only the operating system says that. Python's handles are not
    inherited, so a child that outlives the run does not keep the lock: never pass close_fds=False in this tool."""

    def __init__(self, repo):
        self.path = os.path.join(repo, git_text(["rev-parse", "--git-common-dir"], repo), LOCK_FILE)
        self.fd = None

    @staticmethod
    def _lock(fd, unlock=False):
        if sys.platform == "win32":
            import msvcrt
            os.lseek(fd, LOCK_OFFSET, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK if unlock else msvcrt.LK_NBLCK, 1)
        else:  # untested on the reference machine (Windows), as in the gauge
            import fcntl
            fcntl.flock(fd, fcntl.LOCK_UN if unlock else fcntl.LOCK_EX | fcntl.LOCK_NB)

    @staticmethod
    def _label(fd):
        """The line at the start of the file, as a dict; None when there is none or it does not parse."""
        os.lseek(fd, 0, os.SEEK_SET)
        line = os.read(fd, 4096).split(b"\n", 1)[0].strip()
        if not line:
            return None
        try:
            label = json.loads(line.decode("utf-8"))
        except (UnicodeError, ValueError):
            return {"unreadable": line.decode("utf-8", "replace")}
        return label if isinstance(label, dict) else {"unreadable": str(label)}

    def acquire(self):
        """Take the lock or raise Busy at once. Returns the line a previous holder left: a run that ends clears its
        line, so a line found here means the last run died."""
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT | getattr(os, "O_BINARY", 0), 0o644)
        try:
            self._lock(fd)
        except OSError as exc:
            if exc.errno not in _HELD:  # not "another process holds it": a real failure, never read as busy
                os.close(fd)
                raise OSError("cannot take the merge tool's run lock on %s: %s" % (self.path, exc)) from None
            try:
                label = self._label(fd)
            finally:
                os.close(fd)
            raise Busy(label) from None
        self.fd = fd
        return self._label(fd)

    def write(self, label):
        os.lseek(self.fd, 0, os.SEEK_SET)
        os.ftruncate(self.fd, 0)
        os.write(self.fd, (json.dumps(label, sort_keys=True) + "\n").encode("utf-8"))

    def release(self):
        """Clear the line and let go. Closing the handle alone frees the lock; a failed clear leaves a line the next
        run reads as a dead run, which costs it a warning and nothing else."""
        if self.fd is None:
            return
        try:
            os.ftruncate(self.fd, 0)
            self._lock(self.fd, unlock=True)
        except OSError:
            pass
        os.close(self.fd)
        self.fd = None


def run_label(repo, branch, head, scratch_root):
    """The holder's line: seat, start time in UTC, process id, branch, head and scratch folder."""
    return {"seat": _session_seat(repo), "pid": os.getpid(), "branch": branch, "head": head, "scratch": scratch_root,
            "start": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}


def _plain(value):
    text = "unknown" if value in (None, "") else str(value)
    return text if re.fullmatch(r"[A-Za-z0-9:._+~/\\ -]{1,300}", text) else show(text)


def busy_message(label):
    if not label:
        return ("another merge run holds the lock (seat unknown, started at an unknown time: it has not written its "
                "line yet). Nothing was changed; run again when it ends")
    return "another merge run holds the lock (seat %s, started %s). Nothing was changed; run again when it ends" % (
        _plain(label.get("seat")), _plain(label.get("start")))


def clean_after_a_dead_run(repo, label, lock_path):
    """A line left in the lock file means the run that wrote it died. Warn, name its scratch folder, and remove what
    it left, only when that folder has this tool's shape (an `atrio-merge-` folder directly in the temp folder): the
    worktrees inside it, then the folder. Never fails: the clean-up is a courtesy, and the lock is already ours."""
    scratch = label.get("scratch") if isinstance(label, dict) else None
    print("warning: the last merge run (seat %s, started %s, process %s) ended without clearing its line in %s, so it "
          "died; its scratch folder was %s" % (_plain(label.get("seat")), _plain(label.get("start")),
                                               _plain(label.get("pid")), lock_path, _plain(scratch)
                                               if scratch else "not recorded"), file=sys.stderr)
    if not isinstance(scratch, str) or not scratch:
        return
    root = os.path.normcase(os.path.realpath(scratch))  # realpath on both sides: a short name or a link
    temp = os.path.normcase(os.path.realpath(tempfile.gettempdir()))
    if os.path.dirname(root) != temp or not os.path.basename(root).startswith(os.path.normcase(SCRATCH_PREFIX)):
        # only a folder of this tool's own shape: a line naming a wider folder must never remove others' worktrees
        print("warning: %s is not a scratch folder of this tool, so nothing in it is removed" % _plain(scratch),
              file=sys.stderr)
        return
    try:
        listing = git_text(["worktree", "list", "--porcelain"], repo)
        for line in listing.splitlines():
            if not line.startswith("worktree "):
                continue
            path = line[len("worktree "):]
            if os.path.normcase(os.path.realpath(path)).startswith(root + os.sep):
                proc = git(["worktree", "remove", "--force", path], repo, check=False)
                if proc.returncode != 0:
                    print("warning: could not remove the dead run's worktree %s: %s" % (path, proc.stderr.decode(
                        "utf-8", "replace").strip()), file=sys.stderr)
    except GitError as exc:
        print("warning: could not list the worktrees to clean up the dead run: %s" % exc, file=sys.stderr)
    shutil.rmtree(scratch, ignore_errors=True)
    if os.path.exists(scratch):
        print("warning: could not remove the dead run's scratch folder %s (its suite may still be running there)"
              % scratch, file=sys.stderr)


# ------------------------------------------------------------------------------------------ the run


def _ref(base):
    """The remote-tracking ref of origin's branch `base`."""
    return "refs/remotes/%s/%s" % (REMOTE, base)


def advance_main_checkout(repo, sha, base=BASE):
    """Fast-forward the main checkout to `sha`, only when it is on the integration branch `base`. Never resets,
    stashes or forces. Returns True when advanced."""
    head = git(["symbolic-ref", "--short", "-q", "HEAD"], repo, check=False)
    branch = head.stdout.decode("utf-8", "replace").strip()
    if branch != base:
        say("merged on origin; main checkout not advanced: it is on %s, not %s" % (branch or "a detached HEAD", base))
        return False
    proc = git(["merge", "--ff-only", "--no-overwrite-ignore", sha], repo, check=False)
    if proc.returncode != 0:
        say("merged on origin; main checkout not advanced: %s" % (
            (proc.stderr + proc.stdout).decode("utf-8", "replace").strip().replace("\n", " | ")))
        return False
    say("main checkout advanced to %s" % sha)
    return True


def finish_merged(repo, sha, base=BASE):
    return EXIT_OK if advance_main_checkout(repo, sha, base) else EXIT_NOT_ADVANCED


def _suite_call():
    """The suite's command and its environment."""
    return ([sys.executable] + DEFAULT_CHECK[1:], _env({"PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}))


def _pytest(scratch_path, extra):
    """Run the suite (with `extra` arguments) in the scratch worktree: (exit code, its non-blank lines)."""
    cmd, env = _suite_call()
    try:
        proc = subprocess.run(cmd + list(extra), cwd=scratch_path, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, timeout=SUITE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Refusal("the required check (%s) timed out after %d s" % (
            "the full suite" if not extra else "the tests marked %s" % extra[-1], SUITE_TIMEOUT)) from None
    out = proc.stdout.decode("utf-8", "replace")
    return proc.returncode, [ln.strip() for ln in out.splitlines() if ln.strip()]


def _passed(code, result):
    return code == 0 and _RESULT_LINE.match(result) and not _BAD_RESULT.search(result)


def _check_parts(scratch_path):
    """`check_parts.py` beside this tool, which runs the suite in parts and judges them, where the merge result has one
    too, which makes the cut. None without either: a project's copy of this tool has no such neighbour."""
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_parts.py")
    if not (os.path.isfile(beside) and os.path.isfile(os.path.join(scratch_path, "tools", "check_parts.py"))):
        return None
    import check_parts
    return check_parts


def parts_here():
    """How many parts run side by side: three fifths of the processors, so that the computer stays usable."""
    return min(MOST_PARTS, (os.cpu_count() or 1) * 3 // 5) or 1


def _suite_in_parts(check_parts, scratch_path, base):
    """The full suite in parts side by side. It passes when each part passes as one run must, and each test of the whole
    ran exactly once. Returns a result line in the form of one run's."""
    parts = parts_here()
    cmd, env = _suite_call()
    reports = os.path.join(os.path.dirname(scratch_path), "reports")  # outside the merge result, gone with the scratch
    try:
        ends, wrong, tests = check_parts.run_here(cmd, scratch_path, env, reports, parts, SUITE_TIMEOUT)
    except TimeoutError as exc:
        raise Refusal("the required check (the full suite, in %d parts) timed out after %d s. Not through: %s" % (
            parts, SUITE_TIMEOUT, exc)) from None
    total = collections.Counter()
    for name, code, lines in ends:
        result = lines[-1] if lines else ""
        if not _passed(code, result):
            red = [line for line in lines if line.startswith(("FAILED ", "ERROR "))]
            wrong.append("\n".join(["%s (exit %d): %s" % (name, code, result or "no output")] + (red or lines[-15:-1])))
        for count, word in re.findall(r"(\d+) (passed|skipped|xfailed|xpassed)\b", result):
            total[word] += int(count)
    if wrong:
        raise Refusal("the required check failed on the merge result, in %d parts; if the branch passes alone, rebase "
                      "it onto %s/%s and have it reviewed again\n%s" % (parts, REMOTE, base, "\n".join(wrong)))
    return "%s, in %d parts, each of %d tests once" % (
        ", ".join("%d %s" % (total[word], word) for word in ("passed", "skipped", "xfailed", "xpassed") if total[word]),
        parts, tests)


def run_required_check(scratch_path, command=None, base=BASE):
    """The required check on the merge result: `command` (the config's `required_check`), or the full suite when it
    is None or DEFAULT_CHECK, in parts side by side where that can be (_check_parts). The suite passes on exit 0 with a
    last line `N passed` and no failure or error; a project's own command passes on exit 0, its own judge of what
    passing means. Returns the literal result line, the last non-blank line of the output, or the parts' sum."""
    if command is None or command == DEFAULT_CHECK:
        check_parts = _check_parts(scratch_path)
        if check_parts:
            return _suite_in_parts(check_parts, scratch_path, base)
        code, lines = _pytest(scratch_path, [])
        result = lines[-1] if lines else ""
        ok = _passed(code, result)
    else:
        code, lines = _own_check(scratch_path, command)
        result = lines[-1] if lines else ""
        ok = code == 0
        if ok and not result:
            result = "exit 0, no output"
    if not ok:
        tail = "\n".join(lines[-15:])
        raise Refusal("the required check failed on the merge result (exit %d): %s; if the branch passes alone, "
                      "rebase it onto %s/%s and have it reviewed again\n%s" % (code, result or "no output", REMOTE,
                                                                                   base, tail))
    return result


def _own_check(scratch_path, command):
    """Run a project's own required check, its words as given and PYTHON_ARG as the tool's interpreter, with no
    shell: (exit code, its non-blank lines). Its environment is the tool's, with nothing added."""
    argv = [sys.executable if index == 0 and word == PYTHON_ARG else word for index, word in enumerate(command)]
    try:
        proc = subprocess.run(argv, cwd=scratch_path, env=_env(), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, timeout=SUITE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise Refusal("the required check (%s) timed out after %d s" % (show(" ".join(command)),
                                                                        SUITE_TIMEOUT)) from None
    except OSError as exc:
        raise Refusal("the required check (%s) could not start: %s" % (show(" ".join(command)), exc)) from None
    out = proc.stdout.decode("utf-8", "replace")
    return proc.returncode, [ln.strip() for ln in out.splitlines() if ln.strip()]


def run_marked_tests(scratch_path, base_sha, base=BASE):
    """The tests that list or walk the real checkout (marker CHECKOUT_MARKER), on a re-merge's new tree. Returns their
    result line. A run that selects no test (pytest's exit 5) passes: a project may mark none."""
    code, lines = _pytest(scratch_path, ["-m", CHECKOUT_MARKER])
    result = lines[-1] if lines else ""
    if code == 5:
        return "no test is marked %s (%s)" % (CHECKOUT_MARKER, result or "no output")
    if not _passed(code, result):
        tail = "\n".join(lines[-15:])
        raise Refusal("the tests marked %s failed on the merge result on the new base %s (exit %d): %s. They read "
                      "the board, which moved: if they fail on %s/%s alone, %s needs a fix first\n%s" % (
                          CHECKOUT_MARKER, base_sha[:8], code, result or "no output", REMOTE, base, base, tail))
    return result


def run_tests_github_skips(scratch_path):
    """The tests marked SKIPPED_THERE_MARKER, on the merge result, here. Returns their result line; a run that selects
    none (pytest's exit 5) passes."""
    code, lines = _pytest(scratch_path, ["-m", SKIPPED_THERE_MARKER])
    result = lines[-1] if lines else ""
    if code == 5:
        return "none is marked %s" % SKIPPED_THERE_MARKER
    if not _passed(code, result):
        how = "none passed here (a skipped one ran nowhere)" if code == 0 else "failed here"
        raise Refusal("the tests GitHub skips (marked %s): %s on the merge result (exit %d): %s\n%s" % (
            SKIPPED_THERE_MARKER, how, code, result or "no output", "\n".join(lines[-15:])))
    return result


def check_untouched(scratch_path, tree, what):
    """Refuse when `what` (a test run) changed a tracked file or the index of the scratch worktree: the merge result
    would no longer be the tested one."""
    if git(["diff", "--quiet"], scratch_path, check=False).returncode != 0:
        raise Refusal("%s changed tracked files in the scratch worktree; the merge result is not the tested one"
                      % what)
    if git_text(["write-tree"], scratch_path) != tree:
        raise Refusal("%s changed the index of the scratch worktree; the merge result is not the tested one" % what)


def merge_message(branch, head, built, result, moved=None, local=False):
    """The merge commit's message. `moved`, for a board-only re-merge: (tested base, new base, commits between them,
    the line on the tests that read the board, what did not run again on the new base)."""
    lines = ["Merge %s (brief %s)" % (branch, built.brief), "",
             "Brief: %s" % built.brief, "Branch: %s" % branch, "Head: %s" % head,
             "Verdict: %s" % (built.verdict_file or "none (docs-only branch)")]
    if local:
        lines += ["Branch taken from: this repository, not %s" % REMOTE]
    lines += ["Record: %s" % r for r in built.named]
    if built.records_at:  # records on another branch: the commit they were read at (ruling atrio-20261214-1/cto/3)
        lines += ["Records: %s/%s at %s" % (REMOTE, built.settings.records_branch, built.records_at)]
    lines += ["Required check: %s" % result]
    if moved:
        tested, new, count, marked, but = moved
        lines += ["Tested base: %s (the required check ran on the merge onto it)" % tested,
                  "Base: %s (moved on the board only, %d commit(s) after the tested base; every check but %s ran again "
                  "on it)" % (new, count, but), marked]
    lines += ["Merged by tools/merge.py"]
    return "\n".join(lines) + "\n"


# What the checks before the suite found on one base: the merge result's tree, what the message names, and what
# reading the records again needs (the config's settings, the branch's commits and classes, the records' commit).
# `private` is the private list (premerge.py).
Built = collections.namedtuple("Built", "base tree brief verdict_file named config settings per_commit classes "
                                        "records_at private", defaults=(None,))
# The three keys an adopting project sets (ruling atrio-20261214-1/cto/2): the integration branch, the required
# check's words, and the records' branch (None: the integration branch) and folder.
Settings = collections.namedtuple("Settings", "integration check records_branch records_path")


def merge_settings(config):
    """The three keys of the config the tool's shape comes from, each absent meaning this repository's value:
    `integration_branch` (main), `required_check` (DEFAULT_CHECK) and `records` (board, on the integration
    branch). A malformed key refuses every merge. Records on the integration branch must be docs-class (the roles
    write them on that branch, and a board-only move must stay one); records on another branch must not be on the
    integration branch or an issue/ branch."""
    integration = config.get("integration_branch", BASE)
    if not atrio_paths.branch_name_ok(integration) or integration.translate(_FOLD).startswith("issue/"):
        raise Refusal("atrio.json integration_branch must be a plain branch name outside issue/, not %s"
                      % show(integration))
    command = config.get("required_check", DEFAULT_CHECK)
    if (not isinstance(command, list) or not command or not all(isinstance(w, str) and w for w in command)
            or PYTHON_ARG in command[1:]):
        raise Refusal("atrio.json required_check must be a non-empty list of non-empty strings, the command's words "
                      "run with no shell; %s stands for the tool's own interpreter, as the first word only"
                      % PYTHON_ARG)
    risky_patterns(config)  # a malformed `risky` refuses here, for the setup check too
    try:
        records_branch, folder = atrio_paths.records_place(config)
    except atrio_paths.ConfigError as exc:
        raise Refusal(str(exc)) from None
    if records_branch is not None:
        if (records_branch.translate(_FOLD) == integration.translate(_FOLD)
                or records_branch.translate(_FOLD).startswith("issue/")):
            raise Refusal("atrio.json records.branch %s must be neither the integration branch nor an issue/ branch"
                          % show(records_branch))
    else:
        for sub in ("reviews", "decisions"):
            try:
                klass = atrio_paths.classify("%s/%s/record.md" % (folder, sub), config)
            except atrio_paths.PathError as exc:
                raise Refusal("atrio.json records.path: %s" % exc) from None
            if klass != "docs":
                raise Refusal("the records on the integration branch must be docs-class, and %s/%s/ classes as %s"
                              % (folder, sub, klass))
    return Settings(integration, list(command), records_branch, folder)


def local_integration_branch(repo):
    """The branch to fetch first: the `integration_branch` of the main checkout's own `.claude/atrio.json` (main
    when the file or the key is absent). It only says where to look; the config on origin's branch of that name must
    name that branch too (build), and nothing else is read from the working tree."""
    try:
        with open(os.path.join(repo, ".claude", "atrio.json"), encoding="utf-8-sig") as handle:
            config = json.load(handle)
    except FileNotFoundError:
        return BASE
    except (OSError, ValueError) as exc:
        raise Refusal("the main checkout's .claude/atrio.json cannot be read (%s), so the tool cannot tell which "
                      "branch to merge into" % exc) from None
    name = config.get("integration_branch", BASE) if isinstance(config, dict) else None
    if not atrio_paths.branch_name_ok(name) or name.translate(_FOLD).startswith("issue/"):
        raise Refusal("the main checkout's .claude/atrio.json names no plain integration branch: %s" % show(name))
    return name


def fetch_records(repo, records_branch):
    """Fetch origin's records branch and return the commit at its tip."""
    ref = _ref(records_branch)
    fetched = git(["fetch", "--quiet", "--no-write-fetch-head", REMOTE,
                   "+refs/heads/%s:%s" % (records_branch, ref)], repo, check=False)
    if fetched.returncode != 0:
        raise Refusal("cannot fetch the records branch %s from %s: %s" % (
            records_branch, REMOTE, fetched.stderr.decode("utf-8", "replace").strip()))
    return git_text(["rev-parse", "--verify", ref + "^{commit}"], repo)


def read_records(repo, base_sha, settings, base=BASE):
    """(records, place, records commit): from the base commit when the records are on the integration branch
    (records commit None), else from the tip of origin's records branch, fetched now."""
    if settings.records_branch is None:
        return (load_records(repo, base_sha, settings.records_path),
                (settings.records_path, "%s/%s" % (REMOTE, base)), None)
    sha = fetch_records(repo, settings.records_branch)
    return (load_records(repo, sha, settings.records_path),
            (settings.records_path, "%s/%s" % (REMOTE, settings.records_branch)), sha)


def records_before_push(repo, built, branch, head, brief):
    """Records on another branch: fetch them again just before the push and, when the branch moved, apply the
    conditions again to what it holds now (ruling atrio-20261214-1/cto/3). Returns the Built to push and name.
    A named limit: a record changed between this fetch and the push is not seen, because no push to the
    integration branch is tied to the records branch (docs/merge-tool.md). Records on the integration branch need
    none of this: they are read at the base, and a move of the base rejects the push."""
    if built.settings.records_branch is None:
        return built
    sha = fetch_records(repo, built.settings.records_branch)
    if sha == built.records_at:
        return built
    place = (built.settings.records_path, "%s/%s" % (REMOTE, built.settings.records_branch))
    records = load_records(repo, sha, built.settings.records_path)
    try:
        found, verdict_file, named = check_conditions(repo, built.base, head, branch, brief, built.per_commit,
                                                      built.classes, records, place,
                                                      risky_patterns(built.config))
        check_lane_line(repo, sha, built.settings.records_path, branch, verdict_file, found, place[1])
    except Refusal as refusal:
        raise Refusal("the records branch %s moved during the run, from %s to %s, and the records read again refuse "
                      "the merge:" % (built.settings.records_branch, built.records_at[:8], sha[:8]),
                      *refusal.reasons) from None
    say("the records branch %s moved during the run, from %s to %s; the records read again still hold" % (
        built.settings.records_branch, built.records_at[:8], sha[:8]))
    return built._replace(brief=found, verdict_file=verdict_file, named=named, records_at=sha)


def build(repo, base_sha, branch, head, brief, scratch, base=BASE):
    """Every check that happens before the suite, on one base, in one scratch worktree: the config, the branch's
    names and commits, the records and the conditions, the merge itself, the result's names, the instruction
    files, the allowed text and the guard probe. A board-only re-merge calls this again, by the same code, for the
    new base (the CTO's condition: every check that reads a main_only path runs again before the push), so a
    check added here is repeated without anyone remembering it. `base` is the integration branch's name."""
    cfg = git(["cat-file", "blob", "%s:.claude/atrio.json" % base_sha], repo, check=False)
    if cfg.returncode != 0:
        raise Refusal("%s/%s has no .claude/atrio.json: the path classes cannot be read" % (REMOTE, base))
    try:
        config = atrio_paths.parse_config(cfg.stdout.decode("utf-8-sig"))
    except (atrio_paths.ConfigError, UnicodeError) as exc:
        raise Refusal("the path classes on %s/%s are unreadable: %s" % (REMOTE, base, exc)) from None
    missing = [(klass, p) for klass, patterns in REQUIRED_PATTERNS.items() for p in patterns
               if p not in config["paths"][klass]]
    if missing:
        raise Refusal("the tool is not in use until the config on %s/%s lists %s (the CEO's ruling on nested "
                      "instruction and configuration files; lane D's patch)" % (REMOTE, base, ", ".join(
                          "%s as %s" % (p, k) for k, p in missing)))
    main_only_patterns(config)  # a malformed `main_only` refuses here, whatever the diff holds
    allowed_text(config)  # so does a malformed `allowed_text`
    settings = merge_settings(config)
    if settings.integration != base:
        raise Refusal("atrio.json on %s/%s names the integration branch %s, and the main checkout's config names %s: "
                      "the tool merges into neither" % (REMOTE, base, show(settings.integration), base))

    fork = git(["merge-base", base_sha, head], repo, check=False)
    if fork.returncode != 0:
        raise Refusal("%s shares no history with %s/%s" % (branch, REMOTE, base))
    fork_sha = fork.stdout.decode("ascii").strip()

    # What the branch changes: the net diff and every commit's own diff against its first parent.
    entries = list(raw_diff(repo, [fork_sha, head]))
    per_commit = {}
    listing = git_text(["rev-list", "--topo-order", "--parents", "%s..%s" % (base_sha, head)], repo)
    for line in listing.splitlines():
        commit, *parents = line.split()
        if not parents:
            raise Refusal("commit %s has no parent" % commit)
        if len(parents) > 1:
            raise Refusal("commit %s is a merge commit: a crafted merge can hide earlier commits from the "
                          "first-parent walk, so the branch must be linear (rebase it, and have it "
                          "reviewed again)" % commit)
        diff = raw_diff(repo, [parents[0], commit])
        entries.extend(diff)
        per_commit[commit] = {}
        for _old, _new, _status, raw in diff:
            try:
                per_commit[commit][raw.decode("utf-8")] = None
            except UnicodeError:
                pass  # check_paths refuses a name that is not UTF-8
    if not per_commit:
        raise Refusal("%s has no commits beyond %s/%s" % (branch, REMOTE, base))
    # before every check that prints a path's name
    private, said = _premerge().check_private(repo, branch, head, base_sha)
    say(said)

    scratch.add(base_sha)
    names = sorted({raw for _o, _n, _s, raw in entries})
    proc = git(["check-ignore", "--no-index", "-z", "--stdin"], scratch.path,
               input_bytes=b"".join(n + b"\0" for n in names), check=False)
    if proc.returncode not in (0, 1):
        raise GitError("git check-ignore failed: %s" % proc.stderr.decode("utf-8", "replace").strip())
    ignored = {n.decode("utf-8", "replace") for n in proc.stdout.split(b"\0") if n}
    reasons, classes = check_paths(entries, config, ignored)
    if reasons:
        raise Refusal(*reasons)
    for commit, found in per_commit.items():
        per_commit[commit] = {n: classes[n] for n in found}

    records, place, records_at = read_records(repo, base_sha, settings, base)
    brief, verdict_file, named = check_conditions(repo, base_sha, head, branch, brief, per_commit, classes, records,
                                                  place, risky_patterns(config),
                                                  None if settings.records_branch else settings.records_path)
    check_lane_line(repo, records_at or base_sha, settings.records_path, branch, verdict_file, brief, place[1])

    # The merge itself, then (in the caller) the required check on its result.
    proc = git(["merge", "--no-ff", "--no-commit", "--no-edit", head], scratch.path, check=False)
    if proc.returncode != 0:
        raise Refusal("the branch does not merge cleanly into %s/%s at %s (%s): rebase it onto %s/%s and have "
                      "it reviewed again" % (
                          REMOTE, base, base_sha[:8], (proc.stdout + proc.stderr).decode(
                              "utf-8", "replace").strip().replace("\n", " | "), REMOTE, base))
    result_entries = raw_diff(scratch.path, ["--cached", base_sha])
    again, _ = check_paths(result_entries, config, set())
    extra = [n.decode("utf-8", "replace") for _o, _n, _s, n in result_entries if n not in set(names)]
    if again or extra:
        raise Refusal(*(again + ["the merge result changes %s, which the branch's own diffs do not show"
                                 % show(n) for n in extra]))
    tree = git_text(["write-tree"], scratch.path)
    found = instruction_entries(scratch.path)
    problems = (check_instruction_imports(scratch.path, found)
                + check_instruction_attributes(scratch.path, found)
                + check_invisible_text(scratch.path, config, found))
    if problems:
        raise Refusal(*problems)
    check_guard_starts(scratch, config)
    return Built(base_sha, tree, brief, verdict_file, named, config, settings, per_commit, classes, records_at,
                 private)


def _premerge():
    """The checks of `premerge.py`. A copy of the tool without them refuses: a merge that skips them would look like one
    that passed them."""
    sys.modules.setdefault("merge", sys.modules[__name__])  # run as a program, it is imported there once more
    try:
        import premerge
    except ModuleNotFoundError as exc:
        if exc.name != "premerge":
            raise
        raise Refusal("the merge tool needs premerge.py beside it, and this copy has none") from None
    return premerge


def merge_commit(cwd, built, parent, head, message):
    """Make the merge commit of the tested tree, once its message is searched too."""
    if built.private and built.private.entries:
        _premerge().check_message(built.private, message)
    return git_text(["commit-tree", built.tree, "-p", parent, "-p", head, "-F", "-"], cwd,
                    input_bytes=message.encode("utf-8"))


def _push(scratch_path, merged, base=BASE):
    # --no-follow-tags: a `push.followTags` setting would publish a tag on the branch's commits even when the push of
    # the integration branch is rejected
    push = git(["push", "--quiet", "--no-follow-tags", REMOTE, "%s:refs/heads/%s" % (merged, base)], scratch_path,
               check=False)
    return push.returncode == 0, push.stderr.decode("utf-8", "replace").strip()


def _landed(repo, branch, merged, result, base=BASE):
    say("merged %s into %s on origin at %s" % (branch, base, merged))
    say("required check: %s" % result)
    git(["fetch", "--quiet", "--no-write-fetch-head", REMOTE,
         "+refs/heads/%s:%s" % (base, _ref(base))], repo, check=False)
    return finish_merged(repo, merged, base)


# ------------------------------------------------------------------------------------- the board-only re-merge


def not_a_board_change(old_mode, new_mode, raw, config):
    """Why one changed name of a base move is not a board change in the narrow sense, or None. It counts only when
    it is valid UTF-8, classifies without an error, is docs-class (never governing, CEO-gated or code: the suite's
    result cannot be carried over a code change), matches a main_only pattern, and is a regular file, or absent, on
    both sides. So board/CLAUDE.md, board/.gitattributes and anything under a board/**/.claude/ do not count."""
    try:
        name = raw.decode("utf-8")
    except UnicodeError:
        return "%s is not valid UTF-8" % show(raw)
    for mode in (old_mode, new_mode):
        if mode not in _REGULAR_MODES and mode != _ABSENT:
            return "%s has mode %s, not a regular file" % (show(name), mode)
    try:
        klass = atrio_paths.classify(name, config)
    except atrio_paths.PathError as exc:
        return "%s does not classify (%s)" % (show(name), exc)
    if klass != "docs":
        return "%s is %s" % (show(name), {"ceo_gated": "CEO-gated"}.get(klass, klass))
    if not main_only_hit(name, config):
        return "%s is not main-only" % show(name)
    return None


def board_only_move(repo, tested, new, config, base=BASE):
    """(number of commits, None) when every commit in tested..new changed board paths only, else (None, reason).
    Each commit is compared with each of its parents, merge commits included, so no shape of history is left out;
    the net move is checked too."""
    if not is_ancestor(repo, tested, new):
        return None, "the tested base %s is not an ancestor of the new one %s (history was rewritten)" % (
            tested[:8], new[:8])
    lines = git_text(["rev-list", "--parents", "%s..%s" % (tested, new)], repo).splitlines()
    for line in lines:
        commit, *parents = line.split()
        if not parents:
            return None, "commit %s has no parent" % commit[:8]
        for parent in parents:
            for old_mode, new_mode, _o, _n, _status, raw in tree_diff(repo, parent, commit):
                why = not_a_board_change(old_mode, new_mode, raw, config)
                if why:
                    return None, "commit %s changes more than the board: %s" % (commit[:8], why)
    for old_mode, new_mode, _o, _n, _status, raw in tree_diff(repo, tested, new):
        why = not_a_board_change(old_mode, new_mode, raw, config)
        if why:
            return None, "the move changes more than the board: %s" % why
    return len(lines), None


def compare_results(repo, tested_base, new_base, tested_tree, new_tree):
    """None when the new merge result differs from the tested one exactly as the new base differs from the tested
    base, entry for entry, with modes and object ids; else the reason. This is what carries the suite's result
    over."""
    results, bases = tree_diff(repo, tested_tree, new_tree), tree_diff(repo, tested_base, new_base)
    if sorted(results) == sorted(bases):
        return None
    differ = sorted({entry[-1] for entry in set(results) ^ set(bases)})
    return "the merge result on the new base differs from the tested one in more than the board's move: %s" % (
        ", ".join(show(n.decode("utf-8", "replace")) for n in differ[:5]))


def remerge(repo, branch, head, brief, tested, result, scratch, local=False):
    """After a rejected push: when the base moved on the board only, merge again on the new base, run every check
    but the required one again there (the same `build`), compare the two results exactly, run the marked tests on the
    new tree and push, naming both bases. When the board alone moves again after that, the marked tests keep their
    result and everything else is done again (the CEO's answer CEO-85), unless the base they ran on is gone from the
    branch's history: they take about a minute, and a board that is written all day would otherwise keep the change
    out. Any other move returns exit 3, and so does a push that was refused though the base did not move. A refusal on the
    new base (a verdict withdrawn, say) is a refusal (exit 2).
    With a project's own required check no test runs again: the marked tests are a pytest marker of the built-in
    suite, and the merge message says so."""
    base, onto = tested.settings.integration, tested.base  # onto: the base of the push that was refused last
    read_on = read = None  # the base the marked tests ran on, and their result line
    for attempt in range(1, REMERGE_LIMIT + 1):
        fetched = git(["fetch", "--quiet", "--no-write-fetch-head", REMOTE,
                       "+refs/heads/%s:%s" % (base, _ref(base))], repo, check=False)
        if fetched.returncode != 0:
            say("could not fetch %s/%s to see how it moved: %s. Re-run the same command." % (
                REMOTE, base, fetched.stderr.decode("utf-8", "replace").strip()))
            return EXIT_PUSH_REJECTED
        new_base = git_text(["rev-parse", "--verify", _ref(base) + "^{commit}"], repo)
        if new_base == onto:
            say("not merged: %s/%s did not move, so origin refused the push itself, and a re-run is refused too until "
                "the reason is gone. If this branch takes pull requests only, name another one in integration_branch "
                "(.claude/atrio.json); ATRIO's docs/merge-tool.md says how." % (REMOTE, base))
            return EXIT_PUSH_REJECTED
        onto = new_base
        count, why = board_only_move(repo, tested.base, new_base, tested.config, base)
        if why:
            say("not merged again on the new base: %s. Re-run the same command; it runs the full check." % why)
            return EXIT_PUSH_REJECTED
        say("the base moved on the board only (%d commit(s), %s to %s): merging again on the new base, rebuild %d "
            "of %d" % (count, tested.base[:8], new_base[:8], attempt, REMERGE_LIMIT))
        again = Scratch(repo, inside=scratch.root)
        try:
            try:
                rebuilt = build(repo, new_base, branch, head, brief, again, base)
            except Refusal as refusal:
                raise Refusal("the base moved on the board only, from %s to %s, and the checks run again on the "
                              "new base refuse the merge:" % (tested.base[:8], new_base[:8]),
                              *refusal.reasons) from None
            why = compare_results(repo, tested.base, new_base, tested.tree, rebuilt.tree)
            if why:
                say("not merged again on the new base: %s. Re-run the same command; it runs the full check." % why)
                return EXIT_PUSH_REJECTED
            but = "the required one"
            if tested.settings.check == DEFAULT_CHECK:
                if read_on is None or not is_ancestor(repo, read_on, new_base):
                    read = run_marked_tests(again.path, new_base, base)
                    check_untouched(again.path, rebuilt.tree, "the marked tests")
                    read_on = new_base
                marked = "Marked tests on the new base: %s" % read
                if read_on != new_base:
                    marked = "Marked tests on the base %s: %s (only the board moved after it)" % (read_on, read)
                    but += " and the marked tests"
            else:
                marked = "Tests that read the board: not run again (the project's own check has no mark for them)"
            rebuilt = records_before_push(repo, rebuilt, branch, head, brief)
            message = merge_message(branch, head, rebuilt, result, (tested.base, new_base, count, marked, but),
                                    local)
            merged = merge_commit(again.path, rebuilt, new_base, head, message)
            pushed, err = _push(again.path, merged, base)
            if pushed:
                say("tested base %s, merged onto %s. %s" % (tested.base, new_base, marked))
                return _landed(repo, branch, merged, result, base)
            say("push rejected again: %s" % err)
        finally:
            again.close()
    say("the base kept moving: %d rebuilds in this run, and the last push was rejected too. Nothing changed on "
        "origin; re-run the same command." % REMERGE_LIMIT)
    return EXIT_PUSH_REJECTED


# ------------------------------------------------------------------------------------------ the check on GitHub


def _github():
    try:
        import merge_github
    except ImportError:
        raise Refusal("--on-github needs merge_github.py beside the tool, and this copy has none") from None
    return merge_github


def github_origin(repo):
    """(owner, name) of origin on GitHub. Where it is fetched from and every place it is pushed to must be that one
    repository: the check is read from it, and the passing branch is pushed to it."""
    urls = [url for extra in ([], ["--push"])
            for url in git_text(["remote", "get-url", "--all"] + extra + [REMOTE], repo).splitlines()]
    found = [_github().github_repo(url) for url in urls]
    if not found or None in found or len({(owner.lower(), name.lower()) for owner, name in found}) != 1:
        # the URLs are not printed: one may hold a password
        raise Refusal("--on-github needs %s to be one repository on github.com, to fetch from and to push to" % REMOTE)
    return found[0]


def _passing_path(repo):
    return os.path.join(repo, git_text(["rev-parse", "--git-common-dir"], repo), PASSING_FILE)


def read_passing(repo):
    """[(branch, sha)]: the passing branches this checkout pushed and has not seen gone. Only entries of the tool's
    own shape count."""
    try:
        with open(_passing_path(repo), encoding="utf-8") as handle:
            data = json.load(handle)
        return [(name, sha) for name, sha in data
                if _BRANCH.fullmatch(name) and name.startswith(PASSING_PREFIX) and _SHA.fullmatch(sha)]
    except FileNotFoundError:
        return []
    except (OSError, ValueError, TypeError) as exc:
        print("warning: cannot read %s (%s): a passing branch left on %s is not taken away" % (
            _passing_path(repo), exc, REMOTE), file=sys.stderr)
        return []


def write_passing(repo, entries):
    path = _passing_path(repo)
    if not entries:
        if os.path.exists(path):
            os.remove(path)
        return
    with open(path + ".new", "w", encoding="utf-8") as handle:
        json.dump(entries, handle)
    os.replace(path + ".new", path)


def push_passing(repo, cwd, name, sha):
    """Push `sha` as the new branch `name`. The empty lease means: only when origin has no such branch, so nothing
    is ever overwritten. It is written down first, so that a run killed right after the push leaves its name."""
    write_passing(repo, read_passing(repo) + [(name, sha)])
    push = git(["push", "--quiet", "--no-follow-tags", "--force-with-lease=refs/heads/%s:" % name, REMOTE,
                "%s:refs/heads/%s" % (sha, name)], cwd, check=False)
    if push.returncode != 0:
        raise Refusal("could not push the passing branch %s to %s (%s): a branch of that name that this checkout did "
                      "not push is left alone, and nothing reached the integration branch; to merge without GitHub, "
                      "run the same command without --on-github, which runs the suite on this computer" % (
                          name, REMOTE, " | ".join(push.stderr.decode("utf-8", "replace").split())))


def drop_passing(repo, name, sha):
    """Delete the passing branch `name` from origin while it still holds `sha`. Never raises: after a push to the
    integration branch nothing may turn the run into a failure. A branch that could not be deleted stays written
    down, and the next run takes it away."""
    try:
        ref = "refs/heads/" + name
        push = git(["push", "--quiet", "--no-follow-tags", "--force-with-lease=%s:%s" % (ref, sha), REMOTE,
                    ":" + ref], repo, check=False)
        if push.returncode != 0:
            asked = git(["ls-remote", "--quiet", REMOTE, ref], repo, check=False)
            if asked.returncode != 0 or asked.stdout.decode("utf-8", "replace").split("\t")[0] == sha:
                print("warning: the passing branch %s is still on %s (%s); the next run takes it away" % (
                    name, REMOTE, " | ".join(push.stderr.decode("utf-8", "replace").split())), file=sys.stderr)
                return
            # gone already, or it holds another commit now and is not this tool's to delete
        write_passing(repo, [e for e in read_passing(repo) if e != (name, sha)])
    except (GitError, OSError) as exc:
        print("warning: could not take away the passing branch %s: %s" % (name, exc), file=sys.stderr)


def merge_on_github(repo, branch, head, brief, scratch, built, owner, name):
    """After every check before the suite: make the merge commit, have GitHub check exactly that commit on the passing
    branch, and push it to the integration branch only when the check is green."""
    github = _github()
    base = built.settings.integration
    passing = PASSING_PREFIX + branch.partition("/")[2]
    result = "GitHub's public check (%s), on the passing branch %s" % (github.WORKFLOW, passing)
    message = merge_message(branch, head, built, result)
    merged = merge_commit(scratch.path, built, built.base, head, message)
    try:
        push_passing(repo, scratch.path, passing, merged)
        say("pushed the merge commit %s as %s; waiting for GitHub's check" % (merged, passing))
        try:
            page = github.wait(owner, name, merged, passing, say)
        except github.NotGreen as exc:
            raise Refusal(str(exc)) from None
        except github.NoAnswer as exc:
            raise Refusal("%s: nothing reached %s, and to merge without GitHub, run the same command without "
                          "--on-github, which runs the suite on this computer" % (exc, base)) from None
        say("GitHub's check of %s is green: %s" % (merged, page))
        here = run_tests_github_skips(scratch.path)
        check_untouched(scratch.path, built.tree, "the tests run here")
        say("the tests GitHub skips, run here: %s" % here)
        again = records_before_push(repo, built, branch, head, brief)
        if (again.brief, again.verdict_file, again.named) != (built.brief, built.verdict_file, built.named):
            raise Refusal("the records changed during the wait, and the merge commit that was checked names the old "
                          "ones: run the same command again")
        pushed, err = _push(scratch.path, merged, base)
        if pushed:
            return _landed(repo, branch, merged, "%s: %s; here: %s" % (result, page, here), base)
        say("push rejected, so the base moved or origin refused it; nothing changed on %s." % base)
        say(err)
        return remerge(repo, branch, head, brief, again, "%s: %s, commit %s; here: %s" % (result, page, merged, here),
                       scratch)
    finally:
        drop_passing(repo, passing, merged)


def merge(repo, branch, head, brief, local=False, on_github=False):
    """One run, under the run lock from before the first fetch to after the fast-forward. Raises Busy when another
    run holds the lock."""
    lock = RunLock(repo)
    previous = lock.acquire()
    try:
        scratch = Scratch(repo)
        try:
            # this run's own line first, so a run refused during the clean-up below is told the right holder
            lock.write(run_label(repo, branch, head, scratch.root))
            if previous:
                clean_after_a_dead_run(repo, previous, lock.path)
            for name, sha in read_passing(repo):  # left by a run that was killed, or could not delete it
                drop_passing(repo, name, sha)
            return _merge(repo, branch, head, brief, scratch, local, on_github)
        finally:
            scratch.close()
    finally:
        lock.release()


def origin_has_branch(repo, branch):
    """(True or False, None), or (None, why) when origin cannot be asked. Origin itself is asked, because a
    remote-tracking ref may be stale or absent. Names compare without case: a case-insensitive filesystem finds a
    local ref under either."""
    asked = git(["ls-remote", "--quiet", REMOTE, "refs/heads/*"], repo, check=False)
    if asked.returncode != 0:
        return None, asked.stderr.decode("utf-8", "replace").strip()
    want = ("refs/heads/" + branch).translate(_FOLD)
    return any(line.partition("\t")[2].translate(_FOLD) == want
               for line in asked.stdout.decode("utf-8", "replace").splitlines()), None


def local_head(repo, branch):
    """The commit of this repository's own refs/heads/<branch>, or None."""
    found = git(["show-ref", "--verify", "--hash", "refs/heads/" + branch], repo, check=False)
    return found.stdout.decode("ascii").strip() if found.returncode == 0 else None


def local_branch_head(repo, branch):
    """The head of a `--local-branch` run: only for a branch origin does not have."""
    there, why = origin_has_branch(repo, branch)
    if there is None:
        raise Refusal("cannot ask %s whether it has %s, so --local-branch is refused: %s" % (REMOTE, branch, why))
    if there:
        raise Refusal("%s has a branch %s, so it is public already: run without --local-branch" % (REMOTE, branch))
    at = local_head(repo, branch)
    if at is None:
        raise Refusal("this repository has no local branch %s" % branch)
    return at


def fetched_branch_head(repo, branch):
    """The head of origin's branch, fetched now."""
    remote_ref = "refs/remotes/%s/%s" % (REMOTE, branch)
    fetched = git(["fetch", "--quiet", "--no-write-fetch-head", REMOTE,
                   "+refs/heads/%s:%s" % (branch, remote_ref)], repo, check=False)
    if fetched.returncode != 0:
        reason = "cannot fetch %s from %s: %s" % (branch, REMOTE, fetched.stderr.decode("utf-8", "replace").strip())
        if local_head(repo, branch) and origin_has_branch(repo, branch)[0] is False:
            reason += ". The branch is only in this repository: --local-branch reads it from there."
        raise Refusal(reason)
    return git_text(["rev-parse", "--verify", remote_ref + "^{commit}"], repo)


def _merge(repo, branch, head, brief, scratch, local=False, on_github=False):
    if local and on_github:
        raise Refusal("--on-github pushes the merge commit to a public branch before its check, so it does not go "
                      "with --local-branch")
    check_grafts(repo)
    base = local_integration_branch(repo)
    git(["fetch", "--quiet", "--no-write-fetch-head", REMOTE, "+refs/heads/%s:%s" % (base, _ref(base))], repo)
    base_sha = git_text(["rev-parse", "--verify", _ref(base) + "^{commit}"], repo)
    if is_ancestor(repo, head, base_sha):
        say("already merged: %s is in %s/%s at %s" % (head, REMOTE, base, base_sha))
        return finish_merged(repo, base_sha, base)
    # the branch's name first, since the refusals below print it
    _premerge().check_private(repo, branch)

    at = local_branch_head(repo, branch) if local else fetched_branch_head(repo, branch)
    if at != head:
        where = "the local branch %s" % branch if local else "%s/%s" % (REMOTE, branch)
        raise Refusal("%s is at %s, not at the head you named (%s)" % (where, at, head))
    on = github_origin(repo) if on_github else None

    built = build(repo, base_sha, branch, head, brief, scratch, base)
    if on:
        if built.settings.check != DEFAULT_CHECK:
            raise Refusal("--on-github waits for this repository's suite on GitHub, and this project names its own "
                          "required_check: run without --on-github")
        return merge_on_github(repo, branch, head, brief, scratch, built, *on)
    result = run_required_check(scratch.path, built.settings.check, base)
    check_untouched(scratch.path, built.tree, "the suite")
    built = records_before_push(repo, built, branch, head, brief)
    message = merge_message(branch, head, built, result, local=local)
    merged = merge_commit(scratch.path, built, base_sha, head, message)
    pushed, err = _push(scratch.path, merged, base)
    if pushed:
        return _landed(repo, branch, merged, result, base)
    say("push rejected, so the base moved or origin refused it; nothing changed on origin.")
    say(err)
    return remerge(repo, branch, head, brief, built, result, scratch, local)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):  # a name the console cannot encode must never fail a pushed merge
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(prog="merge.py",
                                     description="Merge an issue branch on the standard's conditions of a merge.",
                                     epilog=__doc__[__doc__.index("Exit codes"):__doc__.index("\n\nEverything")],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("branch", help="issue/<slug>")
    parser.add_argument("head", help="the branch's full 40-character head sha")
    parser.add_argument("--brief", help="the brief id; required for a docs-only branch")
    parser.add_argument("--repo", help="the main checkout (default: found from the current folder)")
    parser.add_argument("--local-branch", action="store_true",
                        help="read the branch from this repository, for one that %s does not have" % REMOTE)
    parser.add_argument("--on-github", action="store_true",
                        help="wait for GitHub's public check of the merge commit in place of running the suite here")
    args = parser.parse_args(argv)
    try:
        if not _BRANCH.fullmatch(args.branch) or ".." in args.branch or args.branch.endswith((".", ".lock")):
            raise Refusal("the branch must be issue/<slug>, got %s" % show(args.branch))
        if not _SHA.fullmatch(args.head):
            raise Refusal("the head must be the full 40-character lower-case sha, got %s" % show(args.head))
        if args.brief is not None and not _BRIEF.fullmatch(args.brief):
            raise Refusal("the brief id is malformed: %s" % show(args.brief))
        repo = os.path.abspath(args.repo) if args.repo else default_repo(os.getcwd())
        return merge(repo, args.branch, args.head, args.brief, args.local_branch, args.on_github)
    except Busy as busy:
        print("BUSY: %s" % busy_message(busy.label), file=sys.stderr)
        return EXIT_BUSY
    except Refusal as refusal:
        for reason in refusal.reasons:
            print("REFUSED: %s" % reason, file=sys.stderr)
        return EXIT_REFUSED
    except (GitError, OSError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())
