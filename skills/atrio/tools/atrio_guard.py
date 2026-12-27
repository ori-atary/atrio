"""The trio's guards: a role guard and a sub-agent guard, both called from PreToolUse hooks.

They stop drift and accidents, not a determined agent. `docs/atrio-guard.md` says, for each
rule, whether it is enforced (a file or Agent tool call is refused) or a drift guard (a command pattern).

Entry points (the hook command: `"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/tools/atrio_guard.py" <entry> <arg> || exit 2`)
  role <skill>   the main window of a role, `<skill>` as a key of `write_allowlist` (for example atrio-tl).
                 Held: I1, I2 (file writes only on the role's `write_allowlist`, and for a Team Lead's role that
                 `worktree_code` names also any other file inside a worktree, the records' folder excepted), I1 (a
                 role spawns only the types of its own list, `spawn_agent_types.<seat kind>`; where that key is
                 present it must be a table that holds exactly the three seat kinds, each with a list, or every
                 spawn is refused, null included; only where the key is missing do the CTO and the Architect read the
                 old `readonly_agent_types` list and the TL has no limit), I6 (no governing or CEO-gated path), I8
                 (the call's session id must be the seat file's).
  subagent       a sub-agent, keyed on the hook input's `agent_type`, read against `sub_agents` in the config.
                 A call with no `agent_type` (the main window) is not its business and passes. Every tool of a
                 sub-agent is judged, and a `sub_agents` that is present but not a table refuses every sub-agent
                 call. An entry with a `tools` list (a helper) is refused any tool off it, and any shell write the
                 scanner places in the repository: the root and a worktree folder included, a removal or a move
                 included; and a shell write to a name it cannot place, wherever that name points (I9). A helper
                 carries `no_commit_or_push` and `no_merge` whether or not its entry names them, so it never
                 commits, pushes, merges or runs the git forms that change a checkout (I9); an entry without a
                 `tools` list is judged by the keys it names. A connector (mcp__*) tool is refused unless the entry
                 lists it; the OUTWARD_TOOLS are refused to every sub-agent; a SendMessage goes only to the parent
                 (`to` is "main").
  session        every call of every window, from the project's settings file, so it holds whatever happens to a
                 skill's hooks (a compaction, a resume). A call with an `agent_type` gets the sub-agent rules, as
                 `subagent` gives them. Any other call of a kind the guard judges is placed by the seat lookup
                 (consult atrio-20261212-4-tl-2, section 2): the seat file that names the session as holder gives
                 that seat's rules, which are the role rules; a session in a seat file's `replaced` list is refused
                 as a non-holder (I8); a seat file that cannot be read gives a refusal that names it and the way
                 back; a session no seat file names passes.
  A refusal names its entry: "atrio guard: (session) ...", "atrio guard: (role atrio-tl) ...".

Behaviour
  - The hook input is JSON on stdin. The main checkout is `$CLAUDE_PROJECT_DIR`, never the session's cwd; the
    config is `<main checkout>/.claude/atrio.json`; the seat files are `<main checkout>/.claude/atrio/seats/`.
  - A seat file is `<seat>.json` with `<seat>` a seat name (seat_kind); any other name in that folder is ignored.
    The guard reads two fields of it: `session_id` (the holder) and `replaced` (absent means empty).
  - A refusal prints a PreToolUse `deny` decision on stdout and exits 0. Anything unexpected (a crash, bad input)
    prints to stderr and exits 2, which blocks the call too: the guard fails closed.
  - Config missing, invalid or lacking what the rule needs: refuse. Never a default config.
  - File paths go through atrio_paths.to_repo_relative and classify. A path it cannot place is refused ("give a
    full drive path"). A path outside the repository is not the guard's business for a role or a worker; for a
    reviewer it is the only place a write may go.
  - Below `.worktrees/`, a file that is not in a real worktree one level deep is refused to every role, and to every
    sub-agent whose entry has a `no_write`, whatever classes it lists (atrio_paths.unsure), by the file tools and
    the shell scan alike, a copy into a folder there included: the guard cannot tell which checkout the file is in,
    so not which rule holds for it. So is a file elsewhere in the main checkout below a folder with a `.git` that
    is not shown to be a submodule's or that of a repository of its own: a linked worktree.
  - Grants match with exact case (atrio_paths.match_any exact=True); protection folds ASCII case.
  - A command is what Bash, PowerShell or Monitor runs; a Monitor command is read as Bash's is.
  - Commands (Bash, PowerShell) are also scanned for the plain forms that write a file (a redirect, `tee`, `cp`,
    `mv`, `sed -i`, `Set-Content` and the like). A write to a `settings.local.json`, anywhere, is refused for every
    caller; a write to a governing or CEO-gated path is refused for a role and for a sub-agent whose `no_write`
    names that class, and so is removing or moving the repository root or a folder that holds it; a helper (an
    entry with a `tools` list) writes nothing in the repository. That too reads text only; docs/atrio-guard.md lists
    the forms and the limits.
  - Commands (Bash, PowerShell) are scanned for `git merge`, `git push` and the like. That is a drift guard: it
    reads the command text, and a determined agent gets past it.
  - Each line outside quotes is read as its own command, as the guard always read it. A command is also read as its
    shell reads it (_readings): its continued lines joined (a backslash before the newline in Bash, CR-LF too; in
    PowerShell a backtick that starts a token), its comments and here-document and here-string bodies taken out, a
    variable it assigns read as its value, and the commands it runs inside a substitution, a script block,
    `bash -c`, `powershell -Command`, `cmd /c`, `eval` or `iex`. Every rule judges every reading, and the call is
    refused when any reading refuses, so a further reading only adds refusals. A refusal that only the line-by-line
    reading of a continued command gives says to type it on one line.
  - Commands (Bash, PowerShell) of a role and of a sub-agent are also matched against the command forms the
    machine forbids: the `forbidden_commands` entry of the private installation profile's values block
    (atrio_paths.profile_path and profile_values; machine_forms here). No profile, no block or no entry: nothing is
    refused. A profile that cannot be read, a broken block, a malformed entry or a near miss (a heading, a fence or
    a key that looks meant for the guard but is not what it reads): every shell call is refused, with a reason that
    names the profile, which the CEO mends in any editor.

Importing: the hook runs this file with `-I`, so the file adds its own folder to sys.path before importing
atrio_paths. A test imports it as `import atrio_guard` after adding `tools/` to sys.path.
"""
import datetime
import difflib
import fnmatch
import json
import os
import re
import shlex
import sys

sys.dont_write_bytecode = True  # a hook must leave no __pycache__ in the checkout it guards
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_paths as tp  # noqa: E402

SEATS = ("cto", "architect", "tl")  # the seat kinds
# A seat name: a kind, or `tl-<name>` with the name a lower-case ASCII letter then up to 15 lower-case ASCII letters
# or digits. No character of it is special in a pattern, so `{seat}` replaced by it cannot widen a grant.
_SEAT_NAME = re.compile(r"(?:cto|architect|tl|tl-[a-z][a-z0-9]{0,15})")
SEAT_IN_PATTERN = "{seat}"  # in a write_allowlist pattern, the calling seat's name
ENTRIES = ("role", "subagent", "session")
FINAL_WORD_KEY = "final_word_from"  # config: the day from which work wants the CEO's final word (atrio_tasks.py)
# the name final_word.py gives a directive; told by the name, because the guard judges paths and not what a file says
_DIRECTIVE_NAME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-directive-.*\.md\Z")
WORKTREE_CODE_KEY = "worktree_code"  # config: a list of Team Lead roles that may write code, in a worktree only
SPAWN_KEY = "spawn_agent_types"  # config: a table, seat kind -> the sub-agent types that role may start
SPAWN_KEY_OLD = "readonly_agent_types"  # v2.6's one list, read for the CTO and the Architect when SPAWN_KEY is absent
SPAWN_OLD_ROLES = ("cto", "architect")  # the roles the old key ever limited
PARENT = "main"  # the `to` of a SendMessage to the sub-agent's parent
CONNECTOR_PREFIX = "mcp__"  # the name of every connector (MCP) tool
# Tools that reach someone outside the session, refused to EVERY sub-agent, a `tools` list that names one included
# (consult atrio-20261217-7, A1's table, the connectors' row; ruling atrio-20261216-2/cto/17 on top of
# atrio-20261217-7/cto/5, point 2: no sub-agent reaches anyone but its parent). A named limit: a new outward tool
# that Claude Code adds passes for a sub-agent with no `tools` list until it is named here; a helper's allowlist
# closes it for helpers.
OUTWARD_TOOLS = ("ListMcpResourcesTool", "ReadMcpResourceTool", "PushNotification", "SendUserFile", "RemoteTrigger")
FILE_TOOLS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
PATH_KEYS = ("file_path", "notebook_path")
COMMAND_TOOLS = ("Bash", "PowerShell")
# Claude Code's Monitor tool runs a shell command too (backlog item 149): the guard reads it as Bash (_shell). Its
# web-socket form has no `command` and runs none.
MONITOR = "Monitor"
AGENT_TOOLS = ("Agent", "Task")
MESSAGE_TOOLS = ("SendMessage",)
# A tool named in none of these lists is judged by the shape of its input (item 173): a path as a file tool, a
# `command` as a command tool. These only read, so their path is not judged.
READ_TOOLS = ("Read", "NotebookRead", "Grep", "Glob", "LS", "LSP")
REFUSED_TOOLS = ("apply_patch",)  # writes files that its input names in a text the guard does not read
# the git forms a reviewer and a helper may not run; "worktree remove --force" is the subcommand and its forcing
# option as _command_flags names them (it removes a worker's uncommitted work)
REVIEWER_GIT_REFUSED = ("commit", "push", "merge", "rebase", "cherry-pick", "am", "revert",
                        "checkout", "reset", "switch", "restore", "stash", "clean", "apply", "pull",
                        "worktree remove --force")
# A helper's git is an allow list, not the reviewer's deny list: a deny list misses `git rm`, `git mv`, `git add`,
# `git branch -f`, `git update-ref`, `git tag`, `git config` and every form git adds later. A helper runs only these
# read-only subcommands, each with any arguments (finding 10 of the v2.7.1 review):
HELPER_GIT_READ = ("status", "log", "show", "diff", "blame", "annotate", "grep", "ls-files", "ls-tree", "rev-parse",
                   "rev-list", "cat-file", "describe", "shortlog", "show-ref", "for-each-ref", "merge-base", "name-rev",
                   "whatchanged", "diff-tree", "diff-files", "diff-index", "range-diff", "cherry", "check-ignore",
                   "check-attr", "count-objects", "version")
# and these subcommands only in their read-only forms, named by their first argument (None: no argument at all)
HELPER_GIT_READ_FORMS = {"stash": ("list", "show"), "worktree": ("list",), "reflog": (None, "show", "exists"),
                         "remote": (None, "show", "get-url"), "branch": ()}  # branch: _branch_lists
# git's own options a helper may give before the subcommand; `-c`, `--config-env` and `--exec-path` are not among
# them: they set what git runs (a pager, a hook, an editor), a program the scanner never sees
HELPER_GIT_GLOBALS = ("-C", "--git-dir", "--work-tree", "--namespace")  # each takes a value
HELPER_GIT_GLOBAL_FLAGS = ("--no-pager", "-P", "-p", "--paginate", "--no-optional-locks", "--literal-pathspecs",
                           "--glob-pathspecs", "--noglob-pathspecs", "--icase-pathspecs", "--no-replace-objects",
                           "--bare", "--no-advice", "--version", "-v", "--help", "-h")
# arguments that make a read-only subcommand write a file or start a program: `git diff --output=f`, `git grep -O`.
# git takes a long option by any unique prefix (`--open=rm` is --open-files-in-pager) and short options in a cluster
# (`-nOrm` is -n, then -O with the program `rm`): every prefix from `--ou` and `--op` is refused, and for grep every
# short cluster that holds an O (finding 1 of the GuardFix review); _writing_arg reads them
HELPER_GIT_WRITING_LONG = ("output", "open-files-in-pager")
GREP_SHORT_PAGER = re.compile(r"^-[^-].*O")  # `git grep -nOrm`, `-iOecho`: a short cluster that holds -O
# environment settings git reads to choose a program it runs (GIT_PAGER, GIT_EXTERNAL_DIFF, GIT_SSH, PAGER, ...): the
# name anywhere in a helper's command that runs git, set there or not, since a shell has too many ways to set one
# (`=`, `+=`, `export`, `printf -v`, `read`, PowerShell's `$env:`, `Set-Item Env:/...`; finding 4 of the GuardFix
# review and should-fix 2 of its delta review). Upper case anywhere (`-vGIT_PAGER`); any case as a word of its own,
# since Windows reads an environment name in any case, but not after `-` or `.` (`--no-pager`, `core.pager`)
GIT_ENV_NAME = re.compile(r"GIT_[A-Z0-9_]+|PAGER(?![A-Za-z0-9_])|"
                          r"(?i:(?<![A-Za-z0-9_.-])(?:git_[a-z0-9_]+|pager)(?![a-z0-9_]))")
# `git branch` lists with these options only; a name is a pattern only after `--list` or `-l`
# (`--abbrev` takes its value only after `=`: `git branch --abbrev newb` makes a branch, finding 2 of the GuardFix
# review)
BRANCH_LIST_FLAGS = ("-a", "--all", "-r", "--remotes", "-v", "-vv", "--verbose", "-l", "--list", "--show-current",
                     "--no-color", "--color", "--no-column", "--column", "-i", "--ignore-case", "--omit-empty",
                     "--abbrev", "--no-abbrev")
BRANCH_LIST_VALUES = ("--contains", "--no-contains", "--merged", "--no-merged", "--points-at", "--sort", "--format")
# An agent_type that atrio.json does not name (general-purpose, a made-up type) gets the strictest rules: no
# governing or CEO-gated write, no record folders, no merge, no push to the integration branch, nor to the records
# branch when the config's `records` key names one.
UNNAMED_AGENT = {"no_write": ["governing", "ceo_gated"], "no_merge": True, "no_push_to": ["main"]}
SHELLS = ("bash", "sh", "zsh", "dash", "pwsh", "powershell", "cmd", "eval")
WRAPPERS = ("command", "env", "sudo", "nohup", "time", "exec", "if", "then", "do", "else", "elif", "while", "until",
            "{", "!")
GIT_OPTIONS_WITH_ARG = ("-C", "-c", "--git-dir", "--work-tree", "--namespace", "--exec-path", "--config-env")
SEAT_READ_TRIES = 5
INTERPRETERS = ("py", "pypy", "pythonw", "node", "bash", "sh", "zsh", "dash", "pwsh", "powershell")
_ENV_ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")


class Refuse(Exception):
    """The call is refused; the message is the reason the model sees."""


# -- config ------------------------------------------------------------------------------------------------

def _config(root):
    try:
        return tp.load_config(os.path.join(root, ".claude", "atrio.json"))
    except tp.ConfigError as exc:
        raise Refuse("the guard cannot read .claude/atrio.json in the main checkout (%s); every guarded call is "
                     "refused until it is fixed in an /atrio window" % exc) from None


def _patterns(config, section, key):
    table = config.get(section)
    if not isinstance(table, dict) or key not in table:
        raise Refuse("atrio.json has no %s.%s; the guard refuses" % (section, key))
    try:
        tp.check_patterns("%s.%s" % (section, key), table[key])
    except tp.ConfigError as exc:
        raise Refuse(str(exc)) from None
    return table[key]


def final_word_day(config):
    """The day of FINAL_WORD_KEY, or None without the key. A value that is no day refuses: read as absent, a slip in
    it would switch the proof off unseen."""
    if not config or FINAL_WORD_KEY not in config:
        return None
    value = config[FINAL_WORD_KEY]
    if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        try:
            datetime.date.fromisoformat(value)
            return value
        except ValueError:
            pass
    raise Refuse("atrio.json %s must be a day written YYYY-MM-DD (it is %s), so whether the CEO's final word is "
                 "asked for is not known; mend it in an /atrio window" % (FINAL_WORD_KEY, json.dumps(value)[:40]))


def _refuse_directive(config, rel):
    """Where the project asks for the CEO's final word, a directive is the program's to write (T-29): a role that
    could write one by hand could start work on words of its own."""
    if not config or FINAL_WORD_KEY not in config:
        return  # without the key nothing else is read: a wrong `records` entry refuses no more than before
    try:
        folder = tp.records_place(config)[1]
    except tp.ConfigError as exc:
        raise Refuse(str(exc)) from None
    parent, _, name = tp.fold(rel).rpartition("/")
    if parent != tp.fold(folder + "/decisions") or not _DIRECTIVE_NAME.match(name):
        return
    if final_word_day(config) is None:
        return
    raise Refuse("%s is a directive, which nobody writes by hand: after the CEO's final word run `<python> -I "
                 "tools/final_word.py directive <summary file>`, which writes it from what the CEO typed" % rel)


# -- file paths --------------------------------------------------------------------------------------------

def _rel(tool_input, root):
    """The repo-relative name a file tool call writes, or None when it is outside the repository."""
    return _place(tool_input, root)[0]


def _place(tool_input, root):
    """(name, slug, folder) of the file a file tool call writes, as atrio_paths.place gives them."""
    paths = [tool_input[k] for k in PATH_KEYS if k in tool_input]
    if len(paths) != 1:
        raise Refuse("the call names no single file path; give a full drive path in file_path")
    try:
        return tp.place(paths[0], root)
    except tp.PathError as exc:
        raise Refuse("cannot place %r in the repository (%s); give a full drive path" % (paths[0], exc)) from None


def _unsure_reason(rel):
    """Why a name of atrio_paths.unsure is refused, and the way that passes."""
    return ("%s is judged as a governing path, because the guard cannot tell which checkout this file is in; write it "
            "in a worktree one level deep, .worktrees/<slug>/, that git made and that exists already (make the "
            "worktree in a call of its own) (I6)" % rel)


def _class_of(rel, config):
    try:
        return tp.classify(rel, config)
    except tp.PathError as exc:
        raise Refuse("cannot class %r (%s)" % (rel, exc)) from None


# -- the seat (I8) -----------------------------------------------------------------------------------------

def seat_of(role):
    """The seat a role key holds: the part after its last '-', when that is one of SEATS (as in the gauge)."""
    seat = role.rsplit("-", 1)[-1] if "-" in role else ""
    return seat if seat in SEATS else None


def seat_kind(name):
    """The kind of a seat name, the part before its first '-' ('cto', 'architect' or 'tl'), or None when `name` is
    not a seat: `cto`, `architect`, `tl` or `tl-<name>` (_SEAT_NAME). Rules hang on the kind, never on the name."""
    if not isinstance(name, str) or not _SEAT_NAME.fullmatch(name):
        return None
    return name.split("-", 1)[0]


# Why a seat file cannot be read, as the refusals say it.
UNREADABLE = {"unreadable": "is not JSON or cannot be read", "locked": "stayed locked by a claim in progress",
              "not an object": "is not a JSON object", "no holder": "holds no session_id string",
              "bad replaced": "holds a replaced that is not a list of strings"}


def _read_seat(path):
    """(the record, None), or (None, why: a key of UNREADABLE, or "missing"). A file a claim's replace holds open
    is read again, SEAT_READ_TRIES times. Only `session_id` and `replaced` are read: the merge tool's guard probe
    writes a seat file that holds `session_id` alone."""
    if os.path.isdir(path):  # Windows opens a folder with PermissionError, which would read as "locked"
        return None, "unreadable"
    for attempt in range(SEAT_READ_TRIES):
        try:
            with open(path, encoding="utf-8") as handle:
                record = json.load(handle)
            break
        except (FileNotFoundError, NotADirectoryError):
            return None, "missing"
        except PermissionError:  # a claim's replace is in progress: wait and read again
            if attempt + 1 < SEAT_READ_TRIES:
                time.sleep(0.05)
        except (OSError, ValueError, RecursionError):  # RecursionError: a file of deeply nested brackets
            return None, "unreadable"
    else:
        return None, "locked"
    if not isinstance(record, dict):
        return None, "not an object"
    holder = record.get("session_id")
    if not isinstance(holder, str) or not holder:
        return None, "no holder"
    replaced = record.get("replaced", [])
    if not isinstance(replaced, list) or not all(isinstance(r, str) for r in replaced):
        return None, "bad replaced"
    return record, None


def read_seats(root):
    """Every seat file in the main checkout, by name: [(seat name, record or None, why it cannot be read or None)].
    A name that is not `<seat>.json` (a lock file, a temp file, .gitignore) is not a seat file and is not read."""
    folder = os.path.join(root, ".claude", "atrio", "seats")
    try:
        names = sorted(os.listdir(folder))
    except (FileNotFoundError, NotADirectoryError):
        return []
    except OSError as exc:
        raise Refuse("the guard cannot list the seat folder .claude/atrio/seats (%s), so it cannot tell which seat "
                     "this window holds" % exc) from None
    seats = []
    for entry in names:
        name = entry[:-len(".json")] if entry.endswith(".json") else None
        if seat_kind(name) is None:
            continue
        record, problem = _read_seat(os.path.join(folder, entry))
        if problem != "missing":  # gone since the listing (removed by hand): no seat
            seats.append((name, record, problem))
    return seats


def _held(seats, session_id):
    """The seats whose readable file names `session_id` as holder. A call with no session id holds none."""
    if not isinstance(session_id, str) or not session_id:
        return []
    return [name for name, record, _ in seats if record is not None and record["session_id"] == session_id]


def _refuse_two_holders(held):
    if len(held) > 1:
        raise Refuse("this session is the holder in %d seat files (%s), and a window holds one seat, so the guard "
                     "cannot tell whose rules apply: in the window that should hold one of those seats, type its "
                     "role command%s to take it there" % (
                         len(held), ", ".join(_seat_file(n) for n in held),
                         " (for a seat tl-<name>, the Team Lead's command followed by <name>)"
                         if any("-" in n for n in held) else ""))


def _seat_file(name):
    return ".claude/atrio/seats/%s.json" % name


def _role_command(role, name):
    """The command that claims seat `name` for the role key `role`: `/atrio-tl`, or `/atrio-tl backend`."""
    return "/%s%s" % (role, " " + name.split("-", 1)[1] if "-" in name else "")


def _typed_command(role, name):
    """`_role_command` as a refusal says it: for the bare `tl`, also the form a window with a named seat types."""
    command = _role_command(role, name)
    return "%s; a window with a named seat: %s <name>" % (command, command) if name == "tl" else command


def seat_lookup(session_id, root):
    """The seat lookup (consult atrio-20261212-4-tl-2, section 2, "The lookup"), in its order. Returns ("holder",
    seat name), ("replaced", seat name) or (None, None) when no seat file names this session; raises Refuse when the
    session is the holder in two seat files, and when it is the holder in none and a seat file cannot be read.

    Holder comes before replaced (a window whose old seat was taken may hold another seat) and before a broken file
    (a window proven to hold a sound seat keeps working under that seat's rules)."""
    seats = read_seats(root)
    if not seats:
        return None, None  # 1: no seats
    held = _held(seats, session_id)
    _refuse_two_holders(held)
    if held:
        return "holder", held[0]  # 2
    broken = [(name, problem) for name, _, problem in seats if problem]
    if broken:  # 3
        raise Refuse(_broken_reason(broken, root))
    replaced = [name for name, record, _ in seats if session_id in record.get("replaced", [])] \
        if isinstance(session_id, str) and session_id else []
    if replaced:  # 4: in two lists, take a seat that is not a TL's, whose rules on starting claude are the strictest
        return "replaced", min(replaced, key=lambda n: seat_kind(n) == "tl")
    return None, None  # 5


def _broken_reason(broken, root):
    """The named refusal for unreadable seat files: each file, why, and the way back, which needs no tool."""
    try:
        config = _config(root)
    except Refuse:
        config = None
    parts = []
    for name, problem in broken:
        try:
            how = "type %s there" % _role_command(_allowlist_key(config, seat_kind(name)), name) if config else None
        except Refuse:
            how = None
        if how is None and "-" in name:
            how = "type its role command followed by %s there" % name.split("-", 1)[1]
        parts.append("%s %s (the %s seat%s)" % (_seat_file(name), UNREADABLE[problem], name,
                                                 ": " + how if how else ""))
    return ("a seat file cannot be read, so the guard cannot tell which seat this window holds and refuses the call: "
            "%s. The way back needs no tool: in the window that holds that seat, type its role command, which "
            "rewrites the file; typed in another window, it would take the seat there" % "; ".join(parts))


def _allowlist_key(config, kind):
    """The one write_allowlist key whose last part is the seat kind `kind` (`atrio-tl` for `tl` and `tl-backend`).
    None or two such keys: refuse that holder."""
    table = config.get("write_allowlist")
    keys = sorted(k for k in table if seat_of(k) == kind) if isinstance(table, dict) else []
    if len(keys) != 1:
        raise Refuse("atrio.json's write_allowlist has %s for the %s seat kind (a key ending in -%s), so the guard "
                     "cannot tell that seat's rules and refuses" % (
                         "two keys, %s," % " and ".join(keys) if keys else "no key", kind, kind))
    return keys[0]


def _check_seat(role, session_id, root):
    """I8 for the skill's entry: the name of the seat of this role's kind that the session holds. A skill's hook
    cannot see a typed seat name, so it asks the lookup whether this session holds a seat of its kind. Otherwise
    it refuses with today's reasons, read from the kind's own seat file."""
    kind = seat_of(role)
    if kind is None:
        raise Refuse("role %r holds no seat (cto, architect or tl); the guard refuses" % role)
    seats = read_seats(root)
    # only seats of its kind: today's gauge lets one session hold the cto and the tl seat, and each skill's hook
    # lets it through today; the session entry is the one that refuses two holders
    held = [name for name in _held(seats, session_id) if seat_kind(name) == kind]
    _refuse_two_holders(held)
    if held:
        return held[0]
    type_it = "type your role command (%s) in this window to take the seat" % _typed_command(role, kind)
    own = [(record, problem) for name, record, problem in seats if name == kind]
    if not own:
        raise Refuse("no seat file for %s: %s" % (kind, type_it))
    problem = own[0][1]
    if problem == "locked":
        raise Refuse("the %s seat file stayed locked: try again, or %s" % (kind, type_it))
    if problem == "unreadable":
        raise Refuse("the %s seat file is unreadable: %s" % (kind, type_it))
    if problem:
        raise Refuse("the %s seat file is invalid: %s" % (kind, type_it))
    _refuse_not_holder(kind, role)


def _refuse_not_holder(name, role):
    raise Refuse("this window no longer holds the %s seat (a newer window claimed it, or this session was "
                 "cleared): type your role command (%s) in this window to take the seat"
                 % (name, _typed_command(role, name)))


# -- commands (a drift guard) --------------------------------------------------------------------------------

def _split_lines(command):
    """Replace newlines outside quotes with ';', so each line is its own command."""
    out, quote = [], None
    for ch in command:
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "\n":
            ch = " ; "
        out.append(ch)
    return "".join(out)


def _simple_commands(command, depth=0):
    """The simple commands in a command line, each as (program, args). Reads text only."""
    return _parse(command, depth)[0]


_DURATION = re.compile(r"^[0-9]+(\.[0-9]+)?[smhd]?$")


def _strip_wrapper(words):
    """The command a `timeout`, `stdbuf`, `nice` or `winpty` runs (its options and duration skipped), or None when
    `words` does not start with one of them."""
    name = os.path.basename(words[0].replace("\\", "/")).lower()
    if name.endswith(".exe"):
        name = name[:-4]
    takes_value = {"timeout": ("-s", "-k", "--signal", "--kill-after"), "stdbuf": ("-i", "-o", "-e"),
                   "nice": ("-n", "--adjustment"), "winpty": ()}.get(name)
    if takes_value is None:
        return None
    i = 1
    while i < len(words) and words[i].startswith("-") and len(words[i]) > 1:
        i += 2 if words[i] in takes_value else 1
    if name == "timeout" and i < len(words) and _DURATION.match(words[i]):
        i += 1
    return words[i:]


def _program_name(word):
    """A program word as the command rules read it: its file name, lower case, without `.exe`."""
    program = os.path.basename(word.replace("\\", "/")).lower()
    return program[:-4] if program.endswith(".exe") else program


def _parse(command, depth=0):
    """(the simple commands as (program, args), the files the line's redirects write). Reads text only."""
    simple, redirects = _parse_words(command, depth)
    return [(_program_name(words[0]), words[1:]) for words in simple], redirects


def _parse_words(command, depth=0):
    """(the simple commands as word lists, wrappers stripped and the program word as typed, the files the line's
    redirects write). Reads text only."""
    # a digit glued to a redirect operator (`2>&1`) is a descriptor: mark it, so `--max-budget-usd 1 < f` keeps its 1
    lex = shlex.shlex(re.sub(r"(?<![^\s;&|()])(\d+)(?=[<>])", "\x01\\1", _split_lines(command)), posix=True,
                      punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    lex.escape = ""  # keep a Windows path's backslashes in a token (an escaped quote is a named limit)
    try:
        tokens = list(lex)
    except ValueError:
        tokens = command.split()
    found, current, target, redirects = [], [], False, []
    for token in tokens + [";"]:
        if token[:1] == "\x01" and token[1:].isdigit():
            continue  # the descriptor of `2>&1`
        token = token.replace("\x01", "")
        separator = bool(token) and all(c in ";&|()" for c in token)
        if target and not separator:
            if target == "write" and not token.isdigit() and token != "-":
                redirects.append(token)  # `> f`, `>> f`, `&> f`, `1> f`, `>| f`: the file is written
            target = False  # the file a redirect names is not an argument
            continue
        target = False
        if separator:
            if current:
                found.append(current)
            current = []
        elif token and all(c in "<>&|" for c in token) and ("<" in token or ">" in token):
            target = "write" if ">" in token else "read"  # `2>&1`, `>>`, `&>`, `> out`: no argument of the command
        else:
            current.append(token)
    simple = []
    for words in found:
        while words:
            if _ENV_ASSIGNMENT.match(words[0]) or words[0].lower() in WRAPPERS:
                words = words[1:]
                continue
            inner = _strip_wrapper(words)
            if inner is None:
                break
            words = inner
        if not words:
            continue
        simple.append(words)
        if _program_name(words[0]) in SHELLS and depth < 3:  # `bash -c "git push origin main"`
            for arg in words[1:]:
                if " " in arg:
                    inner, inner_redirects = _parse_words(arg, depth + 1)
                    simple.extend(inner)
                    redirects.extend(inner_redirects)
    return simple, redirects


# -- shell writes to a protected path (a drift guard) -------------------------------------------------------

SETTINGS_LOCAL = "settings.local.json"  # outranks the committed settings; it can switch every guard off
SHELL_CLASSES = ("governing", "ceo_gated")
# Programs that change or remove every file they are given.
MOVES = ("mv", "move")  # the sources go away, the destination is written
WRITES_EVERY_ARG = ("tee", "rm", "rmdir", "rd", "del", "erase", "unlink", "touch", "truncate", "shred", "ren",
                    "rename")
# Programs that write only the destination, the last argument (or the one `-t` / `--target-directory` names).
WRITES_LAST_ARG = ("cp", "install", "ln", "copy", "xcopy", "rsync")
CMD_PROGRAMS = ("move", "del", "erase", "ren", "rename", "copy", "xcopy", "rd")  # `/Y`-style switches are not files
# PowerShell cmdlets and their aliases: (the slots they write). Slots are filled by name, then by position:
# slot 0 is -Path, slot 1 is -Destination.
PS_SLOTS_0 = ("tee-object", "set-content", "sc", "add-content", "ac", "out-file", "new-item", "ni", "remove-item", "ri",
              "clear-content", "clc", "rename-item", "rni")
PS_SLOTS_BOTH = ("move-item", "mi")  # both are written (the source goes away)
PS_SLOTS_DEST = ("copy-item", "cpi")  # only the destination is written
PS_PATH_PARAMS = ("-path", "-literalpath", "-filepath", "-pspath", "-lp")
PS_DEST_PARAMS = ("-destination",)
PS_NAME_PARAMS = ("-name",)  # New-Item's file name inside -Path
PS_VALUE_PARAMS = ("-value", "-itemtype", "-encoding", "-width", "-stream", "-filter", "-include", "-exclude",
                   "-newname", "-variable", "-inputobject", "-type", "-credential")
# switches of the same cmdlets, so that a prefix is taken for a parameter only when it names one (`-Dest`, but `-D`
# may be -Debug too)
PS_SWITCH_PARAMS = ("-recurse", "-force", "-passthru", "-container", "-confirm", "-whatif", "-append", "-nonewline",
                    "-noclobber", "-debug", "-verbose", "-erroraction", "-errorvariable")
PS_PARAMS = PS_PATH_PARAMS + PS_DEST_PARAMS + PS_NAME_PARAMS + PS_VALUE_PARAMS + PS_SWITCH_PARAMS
_SED_IN_PLACE = re.compile(r"^-[A-Za-z]*i")


def _options_split(args, with_value=()):
    """(the non-option arguments, the values of the options named in with_value). `--` ends the options."""
    plain, values, i, ended = [], [], 0, False
    while i < len(args):
        arg = args[i]
        if not ended and arg == "--":
            ended = True
        elif not ended and arg.startswith("-") and len(arg) > 1:
            name, _, inline = arg.partition("=")
            if name in with_value or arg in with_value:
                if inline:
                    values.append(inline)
                elif i + 1 < len(args):
                    values.append(args[i + 1])
                    i += 1
        else:
            plain.append(arg)
        i += 1
    return plain, values


def _powershell_targets(program, args):
    """(file, removed) for each file a PowerShell write cmdlet names: read as typed, and again with each
    abbreviated parameter written in full (PowerShell takes `-Dest` for -Destination), the names of both kept."""
    found = _powershell_slots(program, args)
    full = _ps_full_names(args)
    return found + [t for t in _powershell_slots(program, full) if t not in found] if full != args else found


def _ps_full_names(args):
    """The arguments with each parameter that is a prefix of exactly one known name (PS_PARAMS) written in full."""
    out = []
    for arg in args:
        if arg.startswith("-") and len(arg) > 1 and not arg[1].isdigit():
            name, colon, inline = arg.partition(":")
            hits = [known for known in PS_PARAMS if known.startswith(name.lower())]
            if len(hits) == 1:
                arg = hits[0] + colon + inline
        out.append(arg)
    return out


def _powershell_slots(program, args):
    named_path, named_dest, named_name, positional, i = [], [], [], [], 0
    while i < len(args):
        arg = args[i]
        if arg.startswith("-") and len(arg) > 1 and not arg[1].isdigit():
            name, colon, inline = arg.partition(":")
            name = name.lower()
            takes = (name in PS_PATH_PARAMS or name in PS_DEST_PARAMS or name in PS_VALUE_PARAMS
                     or name in PS_NAME_PARAMS)
            value = inline if colon else (args[i + 1] if takes and i + 1 < len(args) else None)
            if takes and not colon:
                i += 1
            if value is not None:
                if name in PS_PATH_PARAMS:
                    named_path.append(value)
                elif name in PS_DEST_PARAMS:
                    named_dest.append(value)
                elif name in PS_NAME_PARAMS:
                    named_name.append(value)
        else:
            positional.append(arg)
        i += 1
    path = named_path[:1] or positional[:1]
    rest = positional[1:] if not named_path else positional
    dest = named_dest[:1] or rest[:1]
    if program in ("new-item", "ni") and named_name:
        return [((path[0] if path else ".") + "/" + named_name[0], False)]  # `-Path . -Name X` is `./X`
    if program in PS_SLOTS_0:
        return [(n, program in ("remove-item", "ri", "rename-item", "rni")) for n in path]
    if program in PS_SLOTS_BOTH:
        return [(n, True) for n in path] + [(n, False) for n in dest]  # the source goes away
    return [(n, False) for n in dest]  # copy-item


def _sed_files(args):
    """The files a `sed -i` command line changes: its plain arguments, less the script (the first one, when no
    `-e` or `-f` gives it)."""
    kept, scripted, i = [], False, 0
    while i < len(args):
        arg = args[i]
        if re.fullmatch(r"-[A-Za-z]*[ef]", arg) or arg in ("--expression", "--file"):
            scripted, i = True, i + 2
        elif arg.startswith(("--expression=", "--file=")):
            scripted, i = True, i + 1
        else:
            kept.append(arg)
            i += 1
    plain = _options_split(kept)[0]
    return plain if scripted else plain[1:]


def _program_targets(program, args):
    """(file, removed) for each file one simple command writes: the text the command gave it, and whether the
    command removes or moves it away (a `mv` source, an `rm` argument; not a `mv` destination)."""
    if program in PS_SLOTS_0 or program in PS_SLOTS_BOTH or program in PS_SLOTS_DEST:
        return _powershell_targets(program, args)
    if program in CMD_PROGRAMS:
        args = [a for a in args if not re.match(r"^/[A-Za-z?]{1,2}$", a)]
    if program in MOVES:
        plain, values = _options_split(args, ("-t", "--target-directory"))
        if values:
            return [(n, True) for n in plain] + [(n, False) for n in values]
        return [(n, True) for n in plain[:-1]] + [(n, False) for n in plain[-1:]]
    if program in WRITES_EVERY_ARG:
        plain, values = _options_split(args, ("-t", "--target-directory"))
        return [(n, program in DESTRUCTIVE) for n in plain + values]
    if program in WRITES_LAST_ARG:
        plain, values = _options_split(args, ("-t", "--target-directory"))
        return [(n, False) for n in (values or plain[-1:])]
    if program == "sed":
        if any(a == "--in-place" or a.startswith("--in-place=") or _SED_IN_PLACE.match(a) for a in args):
            return [(n, False) for n in _sed_files(args)]
        return []
    if program == "dd":
        return [(a[3:], False) for a in args if a.startswith("of=")]
    return []


# `<<[-]WORD`, quoted or not, a leading backslash allowed (`<<\EOF`); a word that starts with a digit is not a
# delimiter (`$((1<<2))` is arithmetic)
_HEREDOC = re.compile(r"(?<!<)<<(-?)\s*(['\"]?)\\?([^\s'\"<>;&|()\\0-9][^\s'\"<>;&|()]*)\2")
# every argument is removed or renamed away (mv: the sources, see MOVES)
DESTRUCTIVE = ("rm", "del", "erase", "unlink", "rmdir", "rd", "ren", "rename")
CD_PROGRAMS = ("cd", "pushd", "chdir", "set-location", "sl", "push-location")


def _feeds_shell(line):
    """True when the here-document on this line is read by a shell: the command holding the `<<` is a shell, or a
    shell follows it in the same pipeline (`cat <<EOF | sh`). A shell elsewhere on the line does not count."""
    lex = shlex.shlex(line, posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    lex.escape = ""
    try:
        tokens = list(lex)
    except ValueError:
        return True  # a line the scanner cannot split: read the body, which is the cautious way
    commands, current = [], []  # (words, piped into the next command)
    for token in tokens + [";"]:
        if token and all(c in ";&|()" for c in token):
            if current:
                commands.append((current, token == "|"))
            current = []
        else:
            current.append(token)
    for i, (words, _) in enumerate(commands):
        if not any(w.startswith("<<") and all(c in "<>&" for c in w) for w in words):
            continue
        j = i
        while True:
            for prog, _args in _simple_commands(" ".join(commands[j][0])):
                if prog in SHELLS:
                    return True
            if not commands[j][1] or j + 1 >= len(commands):
                break
            j += 1
        return False
    return False


def _strip_heredocs(command, feeds_shell=None):
    """The command line without here-document bodies (`<<[-]'WORD'` up to the line that is only WORD): the body is
    data for the command, such as a note that quotes another command, not a command of this line. A body fed to
    a shell (`bash <<EOF`, `cat <<EOF | sh`) is kept: that shell runs it. `feeds_shell(line)` tells that; the
    default is _feeds_shell."""
    feeds_shell = feeds_shell or _feeds_shell
    out, end, strip_tabs = [], None, False
    for line in command.split("\n"):
        if end is not None:
            if (line.lstrip("\t") if strip_tabs else line).rstrip("\r") == end:
                end = None
            continue
        out.append(line)
        match = _HEREDOC.search(line)
        before = line[:match.start()] if match else ""
        if match and before.count("((") <= before.count("))") and not feeds_shell(line):
            end, strip_tabs = match.group(3), bool(match.group(1))
    return "\n".join(out)


def written_names(command):
    """(name, destructive) for every file a command line writes by one of the plain forms: the text the command
    gave it, and whether the command removes or moves it. Here-document bodies are skipped."""
    simple, redirects = _flat(command)
    names = [(n, False) for n in redirects]
    for program, args in simple:
        names.extend(_program_targets(program, args))
    return [(n, d) for n, d in names if isinstance(n, str) and n.strip()]


def _cd_targets(command):
    """The literal folders the line changes into, in order (`cd a && cd b`)."""
    found = []
    for program, args in _parse(_strip_heredocs(command))[0]:
        if program in CD_PROGRAMS:
            plain = [a for a in args if not a.startswith("-")]
            if len(plain) == 1 and not any(c in plain[0] for c in "$`*?%") and not plain[0].startswith("~"):
                found.append(plain[0])
    return found


def _names_settings_local(name):
    last = name.replace("\\", "/").rstrip("/").split("/")[-1].strip().rstrip(". ")
    return tp.fold(last) == SETTINGS_LOCAL


def _path_text(name, windows=None):
    """`name` with each backslash read as `/`, as Windows and PowerShell read it. On Linux and macOS a word of
    backslashes alone is no name: it is the mark of a continued line read on its own, and read as `/` it was the root
    of the file system (finding 4 of the v2.7.1 review: `rm -rf \\` then `.claude`, line by line); "" for it. Inside
    a longer name a backslash stays a separator on every OS, so `.worktrees\\w1` reads the same everywhere."""
    if windows is None:
        windows = os.name == "nt"
    if not windows and not name.strip("\\"):
        return ""
    return name.replace("\\", "/")


def _drop_continuation_words(command, powershell):
    """`command` without each backslash word that ends a line: in Bash the mark of a continued line, no name
    (must-fix 1 of the GuardFix delta review; a `\\` as a whole word elsewhere, as `rm -rf \\` or `bash -c 'rm -rf
    \\'`, is a name). In PowerShell a `\\` that ends a line outside quotes is a name (`Remove-Item -Recurse \\`), so
    there only one inside quotes goes: the text of a `bash -c '...'`."""
    out, quote = [], None
    for i, ch in enumerate(command):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        word = i == 0 or command[i - 1] in " \t;&|()'\""
        ends_line = command[i + 1:i + 2] == "\n" or command[i + 1:i + 3] == "\r\n"
        if ch == "\\" and word and ends_line and (quote or not powershell):
            continue
        out.append(ch)
    return "".join(out)


# a name Bash gives with an escape first: unquoted `\.claude` is `.claude`, and `"\\"` (or `\\`) is `\`; the scanner
# keeps backslashes in a word, so such a name is also read without its first backslash
_LEADING_ESCAPE = re.compile(r"^\\.", re.DOTALL)


def _drive_rooted(name, tool, windows=None):
    """True when, on Windows, the shell `tool` reads `name` from the root of the current drive. Every shell there
    reads one backslash first that way (`\\`, `\\Users`): PowerShell, Git Bash (`ls '\\'` lists the drive, `cygpath -w
    '\\'` gives it) and `cmd` (read with Bash's rules); two first (`\\\\server`) is a UNC name. A slash first is the
    drive's root to PowerShell only (finding 6 of the GuardFix review): to Git Bash `/` and `/tmp` are Git's own root
    (must-fix 1 of its delta review). On Linux and macOS no name is: a lone backslash is the mark of a continued line
    or an escape (finding 4 of the v2.7.1 review). A backslash that marks a continued line is no name on Windows
    either: refuse_shell_writes drops it before the names are read."""
    if windows is None:
        windows = os.name == "nt"
    lead = name[:2].replace("/", "\\") if tool == "PowerShell" else name[:2]
    return windows and lead[:1] == "\\" and lead[1:2] != "\\"


def _join(base, name, tool=None):
    """`name` as an absolute path text read against `base`, or None when it is not a literal the guard resolves.
    `tool` is the shell that reads it (Bash, PowerShell): on Windows a drive-rooted name is read on `base`'s drive."""
    if any(c in name for c in "$`*?%") or name.startswith("~"):
        return None  # a variable, a glob or a home folder: the guard does not resolve it (a named limit)
    text = _path_text(name)
    if not text:
        return None
    # a Git Bash drive path (`/c/x`) is read as one by Bash and the shells it starts; PowerShell reads its own `/w/x`
    # as `<drive>:\w\x` (should-fix 3 of the GuardFix delta review)
    if not os.path.isabs(text if tool == "PowerShell" else tp.from_git_bash(text)):
        if _drive_rooted(name, tool):
            drive = os.path.splitdrive(tp.from_git_bash(base.replace("\\", "/")))[0]
            return drive + text if drive else None  # `Remove-Item -Recurse \` removes the session's drive
        if text.startswith("/"):
            return None  # a POSIX path with no drive (`/tmp/x`) is outside the repository
        text = os.path.join(base, text)
    return text


_OUTSIDE = object()  # _base_rel: the name is outside the repository, or not a literal


def _base_rel(name, base, root, destructive, tool):
    """The repo-relative name `name` is when read against `base` (_write_rels), or _OUTSIDE."""
    text = _join(base, name, tool)
    if text is None:
        return _OUTSIDE
    try:
        rel = tp.to_repo_relative(text, root)
    except tp.PathError:
        return None
    if rel is None:
        if not (destructive and _inside(_real(root), _real(tp.from_git_bash(text)))):
            return _OUTSIDE
        rel = "."
    return rel


def _write_rels(name, bases, root, destructive=False, tool=None):
    """The repo-relative names a written file may be: one per base folder it could be read against (the hook's
    `cwd` and each `cd` target). Outside the repository, or not a literal: nothing. A name the path rules cannot
    place (outside the closed name set, such as `docs/a.`, which Windows writes as `docs/a`) gives None. A removed
    or moved folder that holds the repository gives ".": the root goes with it."""
    rels = []
    for base in bases:
        rel = _base_rel(name, base, root, destructive, tool)
        if rel is not _OUTSIDE and rel not in rels:
            rels.append(rel)
    return rels


def _into_rels(name, bases, root, tool=None):
    """The names (atrio_paths.place_into) of what a command puts into `name`, one per base folder where `name` is a
    folder that is there: `cp a docs/` writes `docs/a`."""
    rels = []
    for base in bases:
        text = _join(base, name, tool)
        try:
            rel = text and tp.place_into(text, root)
        except tp.PathError:
            continue
        if rel:
            rels.append(rel)
    return rels


def _leading_part(rel, patterns):
    """True when `rel` is a folder on the way to a protected pattern (`skills/atrio` for `skills/*/SKILL.md`), so
    removing or moving it takes protected files with it."""
    parts = tp.fold(rel).split("/")
    for pattern in patterns:
        segments = tp.fold(pattern).split("/")
        if len(parts) > len(segments):
            continue
        for part, segment in zip(parts, segments):
            if segment == "**":
                return True
            if not fnmatch.fnmatchcase(part, segment):
                break
        else:
            return True
    return False


def _read_as(name, bases, root, tool=None):
    """The folder a removed name that holds the repository is read as, named in the reason: on each OS its own root
    (`/` on Linux, the drive on Windows), never a name the shell would not read as a folder. It is read against the
    base that gave the root (`cd <parent>; rm -rf <repo>` names the repository, not `<repo>/<repo>`)."""
    texts = [_join(base, name, tool) for base in bases]
    for base, text in zip(bases, texts):
        if text is not None and _base_rel(name, base, root, True, tool) == ".":
            return os.path.normpath(tp.from_git_bash(text))
    for text in texts:
        if text is not None:
            return os.path.normpath(tp.from_git_bash(text))
    return name


def _is_relative(name):
    text = _path_text(name)
    return not os.path.isabs(tp.from_git_bash(text)) and not text.startswith("/") and not name.startswith("~")


# The one change of folder read on its own (item 172): the command begins `cd <full literal path> &&`. A bare path
# holds no backslash, because Bash would drop it, the `cd` would fail and a later `;` would run in the old folder.
_LEADING_CD = re.compile(r"""\s*cd[ \t]+(?:'([^'$`\n]*)'|"([^"$`\n]*)"|([^\s'"\\;&|()<>$`*?%{}\[\]#!]+))[ \t]*&&(?!&)""")
# A word anywhere in the rest that changes a folder, or may (a sourced script, `eval`, a program run elsewhere)
_OTHER_CD = re.compile(r"(?<![\w.\-/$])(?:%s|popd|pop-location|eval|source)(?![\w.\-/])|-(?:execdir|okdir)\b|--chdir\b|"
                       r"(?:^|[;&|(){}\n])[ \t]*\.[ \t]" % "|".join(CD_PROGRAMS), re.I)
# `env ... -C`: the first `env` word, and then a `-C` anywhere after it, searched apart so that a long text takes one
# pass of each
_ENV_WORD = re.compile(r"\benv(?=\s)", re.I)
_ENV_FOLDER = re.compile(r"\s-C", re.I)
_AMPERSAND = re.compile(r"(?<![&<>|])&(?![&>])")  # a lone `&`: what stands before it runs apart, `cd` and all


def _leading_folder(hook):
    """The one folder a Bash or Monitor command's relative names are read against, or None for the usual reading (the
    session folder and every `cd`). It is the folder of a command that begins `cd <full literal path> &&`, when that
    folder exists, the command changes folder nowhere else and holds no lone `&`. Read from the command as typed, so
    that every reading of the command gets the same answer; on any doubt it is None."""
    tool_input = hook.get("tool_input")
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if hook.get("tool_name") not in ("Bash", MONITOR) or not isinstance(command, str):
        return None
    command = command.replace("\\\r\n", "").replace("\\\n", "")  # a word split over two lines is read whole
    match = _LEADING_CD.match(command)
    if not match:
        return None
    path = next(g for g in match.groups() if g is not None)
    rest = command[match.end():]
    folder = tp.from_git_bash(path)
    env = _ENV_WORD.search(rest)
    if (env and _ENV_FOLDER.search(rest, env.end())) or (path.startswith(("//", "\\\\", "~")) or path.endswith("\\") or not os.path.isabs(folder)
            or (os.name == "nt" and not os.path.splitdrive(folder)[0])
            or _OTHER_CD.search(rest) or _AMPERSAND.search(rest) or not os.path.isdir(folder)):
        return None
    return os.path.normpath(folder)


def _writes_into_root(command, folder, root):
    """True when a move or a copy of the line names the main checkout, or a path in it, as a place it writes to, its
    relative names read against `folder`."""
    live = _real(root)
    for program, args in _flat(command)[0]:
        if program not in MOVES + WRITES_LAST_ARG + PS_SLOTS_BOTH + PS_SLOTS_DEST:
            continue
        for name, removed in _program_targets(program, args):
            text = None if removed else _join(folder, name, "Bash")
            if text is not None and _inside(_real(tp.from_git_bash(text)), live):
                return True
    return False


def refuse_shell_writes(command, hook, root, classes, whole_repo=None, tool=None, unsure=False):
    """Raise Refuse when a command line writes a settings.local.json (anywhere) or a path of one of `classes`. With
    `whole_repo` (the name of an agent), any path the scanner places inside the repository is refused too, the root
    and a worktree folder included, and so is a name the path rules cannot place. `tool` is the shell whose
    reading this is (the hook's tool when not given). A name of atrio_paths.unsure is refused with any of `classes`,
    and with none of them when `unsure` is set."""
    tool = tool or hook.get("tool_name")
    command = _drop_continuation_words(command, tool == "PowerShell")  # `rm -rf a \` + newline: no `\` name
    names = written_names(command)
    for name, _ in names:
        if _names_settings_local(name):
            raise Refuse("a shell command may not write %s: a settings.local.json is a governing file that can "
                         "switch every guard off, so the shell may not write one wherever it is (a file tool's "
                         "write is judged by the path rules alone); it changes only in an /atrio window the CEO "
                         "opens (I6)" % name)
    if not classes and not whole_repo and not unsure:
        return
    own = set()  # the names PowerShell itself gives, not a `bash -c` text inside it: only they are PowerShell's
    if tool == "PowerShell":
        simple, own_redirects = _parse_words(command, 3)
        own = set(own_redirects) | {n for words in simple
                                    for n, _ in _program_targets(_program_name(words[0]), words[1:])}
    cwd = hook.get("cwd")
    bases = [cwd if isinstance(cwd, str) and os.path.isabs(cwd) else root]
    home = _leading_folder(hook)
    if home and _writes_into_root(command, home, root):
        home = None  # the usual reading stays
    if home:
        bases = [home]  # the line runs there or not at all
    for target in () if home else _cd_targets(command):
        text = _join(bases[-1], target, tool)
        if text is not None:
            bases.append(text)
    config = None
    readings = []  # (name, destructive, the shell whose reading it is)
    for name, destructive in names:
        ntool = "Bash" if tool == "PowerShell" and name not in own else tool
        readings.append((name, destructive, ntool))
        if ntool != "PowerShell" and _LEADING_ESCAPE.match(name):
            readings.append((name[1:], destructive, ntool))  # Bash's unquoted `\.claude` is `.claude`
        if ntool == "PowerShell" and tp.from_git_bash(name) != name:
            # PowerShell's own `/c/x` is `<drive>:\c\x`, but a Git program it starts (`sed -i`, `touch`) reads it
            # as `C:\x`: both are read
            readings.append((name, destructive, "Bash"))
    for name, destructive, ntool in readings:
        note = ""
        if _is_relative(name):
            note = (" [the name is relative, so it was read against the folder %s that the command begins in]"
                    % home if home else
                    " [the name is relative, so it was read against the session folder %s and against any `cd` in "
                    "the line, because a `cd` may not run first; a full path outside the repository, such as in "
                    "scratch, passes, and so does a command that begins `cd <full path> &&` and changes folder "
                    "nowhere else]" % bases[0])
        if not destructive and not whole_repo:  # a whole-repository rule refuses the folder itself, below
            for rel in _into_rels(name, bases, root, ntool):
                if tp.unsure(rel):
                    raise Refuse("a shell command may not write into %r: %s%s" % (name, _unsure_reason(rel), note))
        for rel in _write_rels(name, bases, root, destructive, ntool):
            # The whole-repository rule comes first, so that neither the root's nor a worktree folder's branch below
            # can skip it (consult atrio-20261217-7, the TL's challenge on the guard lane's round 3).
            if whole_repo and rel is None:
                raise Refuse("%s writes nothing inside the repository, and the guard cannot place %r, which a shell "
                             "command writes (its name is outside the closed name set, or not a plain path): write by "
                             "a plain full path outside the repository, such as in scratch (I9)%s"
                             % (whole_repo, name, note))
            if rel is None:
                continue  # a role's or a worker's write the path rules cannot place: a named limit of this scan
            if whole_repo:
                raise Refuse("%s writes nothing inside the repository, and a shell command may not write, remove or "
                             "move %s (I9)%s"
                             % (whole_repo, "the repository root or a folder that holds it (%r, read as %s)"
                                % (name, _read_as(name, bases, root, ntool)) if rel == "."
                                else "%s (%r), which is inside it" % (rel, name), note))
            config = config or _config(root)
            if rel == ".":
                if destructive and classes:
                    raise Refuse("a shell command may not remove or move %r, read as %s: it is the repository root, or "
                                 "a folder that holds it, and the root holds governing and CEO-gated paths (I6)%s"
                                 % (name, _read_as(name, bases, root, ntool), note))
                continue
            if re.fullmatch(r"\.worktrees/[^/]+", tp.fold(rel)):
                continue  # a worktree folder: removed with rm, though `git worktree remove` is the clean way
            if tp.unsure(rel):
                raise Refuse("a shell command may not write %r: %s%s" % (name, _unsure_reason(rel), note))
            probes = [rel, rel + "/x"]  # the second reads a folder as the place a file would land
            for probe in probes:
                cls = _class_of(probe, config)
                if cls in classes:
                    what = ("a governing path: it changes only in an /atrio window the CEO opens (I6)"
                            if cls == "governing" else
                            "a CEO-gated path: it changes only on a branch with the CEO's recorded go (I6)")
                    raise Refuse("a shell command may not write %s (%r): it is %s%s" % (rel, name, what, note))
            if destructive:
                for cls in classes:
                    if _leading_part(rel, config["paths"][cls]):
                        raise Refuse("a shell command may not remove or move %s (%r): it holds %s paths (I6)%s"
                                     % (rel, name, "governing" if cls == "governing" else "CEO-gated", note))


# -- who may start claude (a drift guard) --------------------------------------------------------------------------

CLAUDE_SUFFIXES = (".exe", ".cmd", ".bat", ".ps1")
SHELL_COMMAND_FLAGS = ("/c", "/k", "-c", "-lc", "-ic", "-command", "-cmd")
# The detection runs on the raw command text, not on parsed words, so no form can hide a start from it: the
# lowercase word `claude` (with an optional .exe, .cmd, .bat or .ps1) that is not part of a longer name or a folder
# on the way to a file, and the package `@anthropic-ai/claude-code` as published. Lowercase only: the commit trailer
# "Co-Authored-By: Claude ..." and "Claude Code" in prose are not starts. Windows resolves program names without
# regard to case, so a deliberately capitalised `Claude -p` passes (a named limit, a crafted input).
# Since T-39 (2026-12-26) the text is searched a second time with its quotes and escape characters taken out, because
# the shell joins what they part: until then such a spelling was judged otherwise than the plain one.
_CLAUDE_RAW = re.compile(r"(?<![A-Za-z0-9_.\-])claude(?:\.exe|\.cmd|\.bat|\.ps1)?(?![A-Za-z0-9_.\-/\\])")
_CLAUDE_PACKAGE_RAW = re.compile(r"@anthropic-ai/claude-code")
_ESCAPES = r"[\\`^]*"  # Bash's, PowerShell's and cmd's escape characters
_QUOTE = re.compile(r"\$?['\"]")
_CLAUDE_SPLIT = re.compile(r"(?<![A-Za-z0-9_.\-])%s(?:%s)?(?![A-Za-z0-9_.\-/\\])" % (_ESCAPES.join("claude"), "|".join(
    _ESCAPES + _ESCAPES.join(map(re.escape, suffix)) for suffix in CLAUDE_SUFFIXES)))
_CLAUDE_PACKAGE_SPLIT = re.compile(_ESCAPES.join(map(re.escape, "@anthropic-ai/claude-code")))
CLAUDE_RULE = ("the CEO's ruling on Claude starts: workers and reviewers never start claude; the TL starts it only "
               "as `claude -p ... --max-budget-usd <number>` in a scratch fixture; the CTO and the Architect never "
               "start it. The word counts even in a command that only mentions it: use another word there, or the "
               "search tool, and never split the word or build it from parts. The .claude folder, typed plainly in a "
               "path, does not count")


def _is_claude_word(word):
    name = os.path.basename(word.replace("\\", "/")).lower()
    for suffix in CLAUDE_SUFFIXES:
        if name.endswith(suffix):
            name = name[:-len(suffix)]
    return name == "claude"


def _flat(command, depth=0):
    """(the simple commands of a line in order as (program, args), the files its redirects write): here-document
    bodies fed to a shell included, and a shell's `-c` / `/c` command read even when it is not one quoted word
    (`cmd /c claude -p`, `cmd /c ren a b`)."""
    simple, redirects = _flat_words(command, depth)
    return [(_program_name(words[0]), words[1:]) for words in simple], redirects


def _flat_words(command, depth=0, strip=True):
    """_flat with each simple command as its word list, the program word as typed. `strip=False`: the caller has
    already taken the here-document bodies out."""
    simple, redirects = _parse_words(_strip_heredocs(command) if depth == 0 and strip else command)
    out = []
    for words in simple:
        out.append(words)
        args = words[1:]
        if _program_name(words[0]) in SHELLS and depth < 3 and not any(" " in a for a in args):
            for i, arg in enumerate(args):
                if arg.lower() in SHELL_COMMAND_FLAGS:
                    inner, inner_redirects = _flat_words(" ".join(args[i + 1:]), depth + 1)
                    out.extend(inner)
                    redirects = redirects + inner_redirects
                    break
    return out, redirects


def _flat_commands(command, depth=0):
    return _flat(command, depth)[0]


def _claude_matches(command):
    """Every place the command text names claude, as (start, end) in the order they appear: as written, and as the
    shell reads it."""
    found = [m.span() for rule in (_CLAUDE_RAW, _CLAUDE_PACKAGE_RAW) for m in rule.finditer(command)]
    plain = _QUOTE.sub("", command)
    split = [m.span() for rule in (_CLAUDE_SPLIT, _CLAUDE_PACKAGE_SPLIT) for m in rule.finditer(plain)]
    if split:
        kept, last = [], 0  # the place in `command` of each character of `plain`
        for quote in _QUOTE.finditer(command):
            kept.extend(range(last, quote.start()))
            last = quote.end()
        kept.extend(range(last, len(command)))
        written = {i for start, end in found for i in range(start, end)}
        for start, end in split:
            start, end = kept[start], kept[end - 1] + 1
            if written.isdisjoint(range(start, end)):
                found.append((start, end))
    return sorted(found)


def _claude_refusal(why, command, matches):
    """The Refuse for a command that names claude. It shows the places, so that nobody takes another word of the
    command for the cause."""
    places = []
    for start, end in matches[:3]:
        a, b = max(0, start - 20), end + 20
        text = " ".join(command[a:b].split())
        places.append("`%s%s%s`" % ("..." if a else "", text, "..." if b < len(command) else ""))
    return Refuse("%s, here: %s: %s" % (why, ", ".join(places), CLAUDE_RULE))


def _claude_starts(command):
    """The starts the parser can place, in order, as (the arguments after the claude word, the folder moves before
    it). It only admits the TL's form: a simple command with a word that is claude, whatever wraps it (`timeout
    600`, `env X=1`)."""
    starts, moves = [], []
    for program, args in _flat_commands(command):
        if program in CD_PROGRAMS:
            plain = [a for a in args if not a.startswith("-")]
            moves.append(("cd", plain[0] if len(plain) == 1 else None))
            continue
        words = [program] + args
        for i, word in enumerate(words):
            if _is_claude_word(word):
                starts.append((words[i + 1:], list(moves)))
                break
    return starts


def _inside(path, folder):
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def _real(path):
    return os.path.normcase(tp.resolve(path))


def is_scratch(path, root):
    """True when `path` is a scratch fixture: a folder that is not the project's parent, not inside it (so not the
    project, nor anything in it, nor a sibling of it), and not above it (a folder that contains the project)."""
    folder = _real(path)
    parent = _real(os.path.dirname(_real(root)))
    return not (_inside(folder, parent) or _inside(parent, folder))


def _move_to(current, target):
    """The folder after a move to `target` (read against `current`), or None when it is not a literal folder."""
    if not isinstance(target, str):
        return None
    if current is None:  # an unknown folder is recovered only by a full path
        if any(c in target for c in "$`*?%") or target.startswith("~") or \
                not os.path.isabs(tp.from_git_bash(target.replace("\\", "/"))):
            return None
        return os.path.normpath(tp.from_git_bash(target.replace("\\", "/")))
    text = _join(current, target)
    return os.path.normpath(tp.from_git_bash(text)) if text is not None else None


def _option_values(args, name):
    """The values of a long option (`--name value` or `--name=value`); an option that takes several (`--add-dir a b`)
    has its following plain arguments counted."""
    values, i = [], 0
    while i < len(args):
        arg = args[i]
        if arg == name:
            i += 1
            while i < len(args) and not args[i].startswith("-"):
                values.append(args[i])
                i += 1
            continue
        if arg.startswith(name + "="):
            values.append(arg[len(name) + 1:])
        i += 1
    return values


def _capped(args):
    """True when the arguments are `-p` / `--print` with a positive, finite `--max-budget-usd <number>`."""
    if not any(a in ("-p", "--print") for a in args):
        return False
    for value in _option_values(args, "--max-budget-usd"):
        try:
            number = float(value)
        except ValueError:
            continue
        if 0 < number < float("inf"):
            return True
    return False


def refuse_claude_starts(command, hook, root, who):
    """Raise Refuse when `command` names claude where `who` may not start it. `who` is "subagent", or a role's seat
    (cto, architect, tl). Anyone but the TL is refused on any match (_claude_matches). The TL passes only when
    the parser finds exactly the one allowed form and that is the only match."""
    matches = _claude_matches(command)
    if not matches:
        return
    if who != "tl":
        raise _claude_refusal("a shell command may not name claude", command, matches)
    starts = _claude_starts(command)
    if len(starts) != 1 or len(matches) != 1:
        raise _claude_refusal(
            "the TL's command names claude %d time(s) and the scanner places %d start(s); the TL may start it only as "
            "one plain `claude -p ... --max-budget-usd <number>` and may name it nowhere else, not even in its prompt"
            % (len(matches), len(starts)), command, matches)
    args, moves = starts[0]
    cwd = hook.get("cwd")
    if not _capped(args):
        raise _claude_refusal("the TL starts claude only as `-p` with `--max-budget-usd <number>` (a positive number); "
                              "this start is not that form", command, matches)
    folder = os.path.normpath(cwd) if isinstance(cwd, str) and os.path.isabs(cwd) else None
    for _kind, target in moves:
        folder = _move_to(folder, target)
    if folder is None or not is_scratch(folder, root):
        raise _claude_refusal(
            "the TL starts claude only in a scratch fixture, a folder that is not the project's parent, not inside it "
            "and not above it; the working folder (the hook's cwd, then each literal cd) is %s"
            % (folder if folder else "not a literal folder"), command, matches)
    for value in _option_values(args, "--add-dir"):
        target = _move_to(folder, value)
        real_root = _real(root)
        if target is None or _inside(_real(target), real_root) or _inside(real_root, _real(target)):
            raise _claude_refusal("the TL's claude may not take --add-dir %s: it is not a literal folder, or it is "
                                  "the project, inside it or above it" % value, command, matches)


# -- the machine's forbidden command forms (a drift guard) ----------------------------------------------------------

# The forms are machine facts, so they live in the private installation profile's values block (atrio_paths reads
# it), under this key: a list of forms, each {"program": [program words], "script": optional word}. A program word is
# a bare name (`python`, matched only as typed bare, never as the last part of a path), a full path, or a variable
# (`$PY`, `${PY}`, `$env:PY`): the parser does not expand variables, so an interpreter started through one has the
# variable's text as its program word; a variable the same command assigns is also read as its value, in a reading
# of its own (_follow_assignments). `script` narrows the form to that word as the script argument.
FORMS_KEY = "forbidden_commands"
FORM_FIELDS = ("program", "script")
NO_PROFILE = ((), None)  # (the forms, why the profile cannot be read): a caller with no profile refuses nothing
_BRACED_VARIABLE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _form_word(word):
    """A program word as the forms compare it: `\\` as `/`, a Git Bash drive path as a drive path, repeated slashes
    after the first character as one, ASCII case folded, a trailing `.exe` dropped, `${NAME}` as `$NAME`."""
    braced = _BRACED_VARIABLE.fullmatch(word)
    if braced:
        word = "$" + braced.group(1)
    text = re.sub(r"(?<=[^/])/{2,}", "/", tp.from_git_bash(word.replace("\\", "/")))
    text = tp.fold(text)
    return text[:-4] if text.endswith(".exe") else text


def _forms_of(entry):
    """The forms of a well-formed entry as [(the program words compared, the script word or None)], or None."""
    if not isinstance(entry, list):
        return None
    forms = []
    for form in entry:
        if not isinstance(form, dict) or not form or set(form) - set(FORM_FIELDS):
            return None  # an unknown field (a typo of `script`) would widen the form to every run: refuse instead
        programs, script = form.get("program"), form.get("script")
        if (not isinstance(programs, list) or not programs
                or not all(isinstance(p, str) and p.strip() for p in programs)):
            return None
        if "script" in form and not (isinstance(script, str) and script):
            return None
        forms.append((frozenset(_form_word(p.strip()) for p in programs), script))
    return forms


def machine_forms(env):
    """(the forms the machine's installation profile forbids, None), or (None, the refusal's reason) when the
    profile is there but cannot be read, its values block is broken, or its entry is malformed: then every shell
    call is refused, because the guard cannot know that nothing is forbidden. No profile, no values block or no
    entry: ([], None), and nothing is refused."""
    path = tp.profile_path(env)
    if path is None:
        return [], None
    try:
        with open(path, "rb") as handle:
            text = handle.read().decode("utf-8")
    except (FileNotFoundError, NotADirectoryError):
        return [], None
    except (OSError, ValueError) as exc:
        return None, _broken_profile(path, "cannot be read (%s)" % type(exc).__name__)
    values, why = tp.profile_values(text)
    if why:
        return None, _broken_profile(path, "has a values block the guard cannot read: " + why)
    near = _near_miss(text, values)
    if near:
        return None, _broken_profile(path, "has %s: the guard reads only a heading \"%s\", a ```json fence under "
                                           "it and a \"%s\" key" % (near, tp.PROFILE_HEADING, FORMS_KEY))
    if values is None or FORMS_KEY not in values:
        return [], None
    forms = _forms_of(values[FORMS_KEY])
    if forms is None:
        return None, _broken_profile(path, "has a malformed %s entry (it must be a list of objects, each with "
                                           "\"program\", a list of program words, and optionally \"script\", one "
                                           "word)" % FORMS_KEY)
    return forms, None


def _letters(text):
    return re.sub(r"[^a-z]", "", text.lower())


def _near(text, meant):
    """True when `text` looks like a slip for `meant`: the same letters in another case or spacing, or a ratio of
    0.85 or more by difflib (a letter dropped, added or swapped)."""
    a, b = _letters(text), _letters(meant)
    return bool(a) and (a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.85)


def _near_miss(text, values):
    """What in the profile looks meant for the guard but is not what it reads (finding 19 of the v2.7.1 review), or
    None. Read as "nothing forbidden", such a slip would switch the forms off unseen, so the guard refuses instead:
    a heading near "Values the tools read" when there is no such heading; under that heading, a fence that is not
    "```json" but names json or opens on `{`; a key of the values block near "forbidden_commands"."""
    if isinstance(values, dict):
        keys = [k for k in values if k != FORMS_KEY and _near(k, FORMS_KEY)]
        return "a key %r in its values block, near %r" % (keys[0], FORMS_KEY) if keys else None
    lines = text.splitlines()
    headings = [(i, ln.strip().lstrip("#").strip()) for i, ln in enumerate(lines) if ln.lstrip().startswith("#")]
    exact = [i for i, title in headings if title == tp.PROFILE_HEADING]
    if not exact:
        near = [title for _, title in headings if _near(title, tp.PROFILE_HEADING)]
        return "a heading %r, near the values block's heading" % near[0] if near else None
    start = exact[0]
    level = len(lines[start].strip()) - len(lines[start].strip().lstrip("#"))
    for i in range(start + 1, len(lines)):
        t = lines[i].strip()
        if t.startswith("#") and len(t) - len(t.lstrip("#")) <= level:
            break
        if t.startswith(("```", "~~~")):
            after = lines[i + 1].strip() if i + 1 < len(lines) else ""
            if "json" in t.lower() or (t in ("```", "~~~") and after.startswith("{")):
                return "a fence %r under the values block's heading, which is not ```json" % t
    return None


def _broken_profile(path, what):
    return ("the machine's installation profile %s %s, so the guard refuses every shell call: it cannot tell which "
            "command forms this machine forbids. The CEO mends that file in any editor; it is outside every "
            "repository, so no guard stands in the way" % (path, what))


PY_INFO_OPTIONS = ("--version", "--help", "--help-env", "--help-xoptions", "--help-all")  # print and exit
NO_PROGRAM = object()  # _script_word's answer for an interpreter given no program: it reads stdin, as with `-`


def _script_word(args):
    """The script argument of a Python interpreter's command line: the first word after its options. NO_PROGRAM
    when it is given no program at all (no script, no `-c`, no `-m`, and no `-V`, `-h` or their long forms, which
    print and exit): then it reads its program from stdin, as with `-`. None when `-c` or `-m` ends the options
    (the code or the module is what runs) or an option prints and exits. `-X` and `-W` take a value (the next word,
    unless glued on), short options may be clustered (`-Ic`), and `--` ends the options."""
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "--":
            return args[i + 1] if i + 1 < len(args) else NO_PROGRAM
        if arg == "-" or not arg.startswith("-"):
            return arg
        if arg.startswith("--"):
            if arg in PY_INFO_OPTIONS:
                return None
            i += 2 if arg == "--check-hash-based-pycs" else 1
            continue
        for at, letter in enumerate(arg[1:], 1):
            if letter in "cmVh?":
                return None
            if letter in "XW":
                if at == len(arg) - 1:
                    i += 1  # the value is the next word
                break
        i += 1
    return NO_PROGRAM


def _feeds_shell_after_substitution(line):
    """_feeds_shell, for a here-document opened inside a `$(`: the line is read from the last `$(` before the `<<`,
    so the open quote of `git commit -m "$(cat <<'EOF'` does not keep the body (the message) as commands."""
    match = _HEREDOC.search(line)
    at = line.rfind("$(", 0, match.start() if match else len(line))
    return _feeds_shell(line[at + 2:] if at >= 0 else line)


def _strip_comments(text):
    """The text without its comments: a `#` that starts a word outside quotes, up to the end of its line."""
    out, quote, i = [], None, 0
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "#" and (i == 0 or text[i - 1] in " \t\r\n;&|()"):
            end = text.find("\n", i)
            i = len(text) if end < 0 else end
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _closing(text, start):
    """The index of the `)` that closes a `(` opened just before `start`, quotes inside respected; the end of the
    text when it is never closed."""
    depth, quote = 1, None
    for i in range(start, len(text)):
        ch = text[i]
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return i
    return len(text)


def _substitutions(text, bash):
    """The bodies of the line's command substitutions outside single quotes: `$(...)` (PowerShell's
    subexpression too), and in Bash a backtick pair. An escaped `$` or backtick is none: a backslash escapes in
    Bash, a backtick in PowerShell."""
    bodies, quote, i = [], None, 0
    while i < len(text):
        ch = text[i]
        if quote == "'":
            if ch == "'":
                quote = None
        elif ch == ("\\" if bash else "`"):
            i += 2
            continue
        elif ch == '"':
            quote = None if quote else '"'
        elif ch == "'" and not quote:
            quote = "'"
        elif ch == "$" and text.startswith("(", i + 1):
            end = _closing(text, i + 2)
            bodies.append(text[i + 2:end])
            i = end + 1
            continue
        elif bash and ch == "`":
            end = text.find("`", i + 1)
            end = len(text) if end < 0 else end
            bodies.append(text[i + 1:end])
            i = end + 1
            continue
        i += 1
    return bodies


# A PowerShell here-string: `@'` or `@"` ending its line, up to the first `'@` or `"@` at the start of a line; the
# body may be empty (`@'` on one line, `'@` on the next)
_HERE_STRING = re.compile(r"@(['\"])[ \t]*\r?\n(?:.*?\n)??\1@", re.S)
_PS_ASSIGNMENT = re.compile(r"^\$[A-Za-z_][A-Za-z0-9_:]*$")


def _strip_here_strings(text):
    """(the PowerShell text with each here-string's body taken out, an empty string in its place; the `$( )` bodies
    of the `@"` kind). The body is data, such as a commit message, as a here-document's body is in Bash; but
    PowerShell runs the subexpressions of an expandable here-string, so those are kept as commands."""
    runs = []

    def blank(match):
        if match.group(1) == '"':
            runs.extend(_subexpressions(match.group(0)))
        return "''"
    return _HERE_STRING.sub(blank, text), runs


def _subexpressions(body):
    """The `$( )` bodies in the text of an expandable here-string, where quotes are literal and a backtick escapes."""
    found, i = [], 0
    while i < len(body):
        if body[i] == "`":
            i += 2
            continue
        if body.startswith("$(", i):
            end = _closing(body, i + 2)
            found.append(body[i + 2:end])
            i = end + 1
            continue
        i += 1
    return found


def _unquote(word):
    return word[1:-1] if len(word) > 1 and word[0] == word[-1] and word[0] in "'\"" else word


def _brace_split(token):
    """A PowerShell token with its script-block braces split off (`{git` is `{`, `git`; `main}` is `main`, `}`).
    A token with a quote in it, or a braced variable (`${x}`), is kept whole; `@{` (a hashtable) stays one token."""
    if "'" in token or '"' in token or "${" in token:
        return [token]
    parts = [p for p in re.split(r"([{}])", token) if p]
    merged = []
    for part in parts:
        if part == "{" and merged and merged[-1].endswith("@"):
            merged[-1] += "{"
        else:
            merged.append(part)
    return merged


def _powershell_programs(text):
    """The commands PowerShell runs that the shell parse does not put first in a simple command: the one after a
    leading `$name =` (`$r = python x.py`), and the first one inside a script block `{ ... }` (`try { python x.py }`,
    `ForEach-Object { python x.py }`). A word in quotes there is a string, not a command (`$x = "python"`), so the
    text is read with its quotes kept; a word that starts with `$` is a value, and `@{` opens a hashtable."""
    lex = shlex.shlex(_split_lines(text), posix=False, punctuation_chars=True)
    lex.whitespace_split = True
    lex.commenters = ""
    try:
        tokens = [part for token in lex for part in _brace_split(token)]
    except ValueError:
        return []
    commands, current = [], []
    for token in tokens + [";"]:
        if token and all(c in ";&|()" for c in token):
            if current:
                commands.append(current)
            current = []
        else:
            current.append(token)
    found = []
    for words in commands:
        starts = [0] + [i + 1 for i, w in enumerate(words) if w == "{"]
        for start in starts:
            rest = words[start:]
            if rest and "=" in rest[0] and _PS_ASSIGNMENT.match(rest[0].split("=", 1)[0]):
                glued = rest[0].split("=", 1)[1]  # `$r=python`
                rest = ([glued] if glued else []) + rest[1:]
            elif len(rest) > 1 and _PS_ASSIGNMENT.match(rest[0]) and rest[1] == "=":
                rest = rest[2:]
            elif start == 0:
                continue  # the shell parse reads it
            if "}" in rest:
                rest = rest[:rest.index("}")]
            if rest and rest[0][:1] not in ("'", '"', "$", "@", "{"):
                found.append([_unquote(w) for w in rest])
    return found


def _form_commands(command, bash):
    """Every simple command of a line as a word list, the program word as typed, for the forms: here-document
    bodies, PowerShell here-string bodies and comments taken out, wrappers skipped (_parse_words), a shell's `-c`
    read (_flat_words), the bodies of command substitutions read as commands of their own, and in PowerShell the
    command after `$name =` and inside `{ ... }`."""
    text, runs = (command, []) if bash else _strip_here_strings(command)
    text = _strip_comments(_strip_heredocs(text, _feeds_shell_after_substitution))
    found, todo = [], [(text, 0)] + [(run, 1) for run in runs]
    while todo:
        part, depth = todo.pop()
        found.extend(_flat_words(part, strip=False)[0])
        if not bash:
            found.extend(_powershell_programs(part))
        if depth < 3:
            todo.extend((body, depth + 1) for body in _substitutions(part, bash))
    return found


def refuse_machine_forms(command, tool, profile):
    """Raise Refuse when the command runs a form the machine's installation profile forbids, or when the profile
    cannot be read (`profile` is machine_forms's answer). A form matches the program word of a simple command, and
    its script argument when the form names one; an argument elsewhere, or a word inside a path or a quoted
    string, is not a program word."""
    forms, problem = profile
    if problem:
        raise Refuse(problem)
    if not forms:
        return
    bash = tool == "Bash"
    for words in _form_commands(command, bash):
        program = _form_word(words[0])
        args = words[1:]
        if not bash and "}" in args:
            args = args[:args.index("}")]  # `try { & "<i>" } catch { }`: the block's end is not an argument
        for programs, script in forms:
            if program not in programs:
                continue
            if script is None:
                raise Refuse("this command runs %s, a program the machine's installation profile forbids (its %s "
                             "entry): run what the profile's machine rules name instead" % (words[0], FORMS_KEY))
            given = _script_word(args)
            if given == script or (script == "-" and given == NO_PROGRAM):
                hint = (": `-`, or no program at all, makes it read its program from stdin, which can hang a tool "
                        "shell; write the script to a file and run it by its path" if script == "-" else "")
                what = "with no program, so it reads stdin as with -" if given == NO_PROGRAM else \
                    "with %s as its script argument" % script
                raise Refuse("this command runs %s %s, a form the machine's installation profile forbids (its %s "
                             "entry)%s" % (words[0], what, FORMS_KEY, hint))


def _git(args):
    """(subcommand, its arguments) of a git command line, skipping git's own options (`-C <folder>` included)."""
    i = 0
    while i < len(args):
        if args[i] in GIT_OPTIONS_WITH_ARG:
            i += 2
        elif args[i].startswith("-"):
            i += 1
        else:
            return args[i].lower(), args[i + 1:]
    return None, []


def _branch_lists(rest):
    """True when `git branch <rest>` only lists branches (BRANCH_LIST_FLAGS, BRANCH_LIST_VALUES): no name to create,
    no -d, -m, -c, -f, -u or other form that changes one."""
    listing = any(a in ("-l", "--list") or re.fullmatch(r"-[arvi]*l[arvil]*", a) for a in rest)
    i = 0
    while i < len(rest):
        arg = rest[i]
        key = arg.split("=", 1)[0]
        if arg == "--":
            return listing
        if key in BRANCH_LIST_VALUES:
            i += 1 if "=" in arg else 2
            continue
        if key in BRANCH_LIST_FLAGS or re.fullmatch(r"-[arvil]+", arg):
            i += 1
            continue
        if arg.startswith("-") or not listing:
            return False  # an option that is not a listing one, or a name with no --list: it makes or changes one
        i += 1
    return True


def _writing_arg(sub, arg):
    """True when `arg` makes the read-only git subcommand `sub` write a file or start a program
    (HELPER_GIT_WRITING_LONG by any prefix from two letters, `-O`, and for grep a short cluster holding O)."""
    key = arg.split("=", 1)[0]
    if key.startswith("--") and len(key) >= 4 and any(name.startswith(key[2:]) for name in HELPER_GIT_WRITING_LONG):
        return True
    return arg.startswith("-O") or (sub == "grep" and bool(GREP_SHORT_PAGER.match(arg)))


def _helper_git_refused(args):
    """The label of a git command line (its words after `git`) that a helper may not run, or None when it is one of
    the read-only forms (HELPER_GIT_READ, HELPER_GIT_READ_FORMS). Fails closed: an unknown subcommand, an alias and
    an unknown option before the subcommand are refused."""
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in HELPER_GIT_GLOBALS:
            i += 2
        elif arg.split("=", 1)[0] in HELPER_GIT_GLOBALS[1:] or arg in HELPER_GIT_GLOBAL_FLAGS:
            i += 1
        elif arg.startswith("-"):
            return arg  # `-c core.pager=...`, `--exec-path=...`: it sets what git runs
        else:
            break
    else:
        return None  # `git --version`
    sub, rest = arg.lower(), args[i + 1:]
    if sub in HELPER_GIT_READ:
        writing = [a for a in rest if _writing_arg(sub, a)]
        return "%s %s" % (sub, writing[0]) if writing else None
    if sub == "branch":
        return None if _branch_lists(rest) else "branch " + " ".join(rest[:1])
    if sub in HELPER_GIT_READ_FORMS:
        first = rest[0].lower() if rest else None
        if sub in ("remote", "reflog") and first is not None and first.startswith("-"):
            plain = [a for a in rest if not a.startswith("-")]  # `git remote -v`, `git reflog -n 5`
            first = plain[0].lower() if sub == "remote" and plain else None
        return None if first in HELPER_GIT_READ_FORMS[sub] else ("%s %s" % (sub, first or "")).strip()
    return sub


def _runs_merge_tool(program, args):
    """True when the command runs merge.py: as the program, or as the script an interpreter is given.
    `cat tools/merge.py`, `git add tools/merge.py` and a commit message that names it do not run it."""
    if program == "merge.py":
        return True
    if not (program.startswith("python") or program in INTERPRETERS or program[:1] in "$%"):
        return False  # a variable such as "$PY" may hold any interpreter
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("-m", "-c"):
            return False
        if arg in ("-X", "-W", "-Q"):
            i += 2
        elif arg.startswith("-"):
            i += 1
        else:
            return os.path.basename(arg.replace("\\", "/")).lower() == "merge.py"
    return False


PLAIN_BRANCH = re.compile(r"^[A-Za-z0-9._/-]+$")


def _push_allowed(rest, protected):
    """A worker or an unnamed type pushes in one form only: `git push [-u|--set-upstream] origin <branch>`, the
    branch a literal plain name that is not a protected one, with `-q` or `--quiet` anywhere among them. Every other
    form is refused: it is not parsed."""
    rest = [a for a in rest if a not in ("-q", "--quiet")]
    if rest[:1] in (["-u"], ["--set-upstream"]):
        rest = rest[1:]
    if len(rest) != 2 or rest[0] != "origin":
        return False
    branch = rest[1]
    folded = tp.fold(branch)
    return (bool(PLAIN_BRANCH.match(branch)) and not branch.startswith(("-", "refs/")) and ".." not in branch
            and folded != "head"
            and folded not in [tp.fold(b) for b in protected])


PRINTERS = ("echo", "printf", "write-output", "write-host", "cat", "grep", "egrep", "rg", "man", "type",
            "select-string", "findstr")  # programs that print or search their words; `echo git push` is no push


def _command_flags(command):
    """What a command line does that the guards care about: {"merge": the line runs a merge or the merge tool,
    "pushes": [the arguments after each `git push`], "git": the set of git subcommands used, "not_read": the
    labels of the git command lines that are not a helper's read-only forms (_helper_git_refused)}."""
    merges, pushes, git_subs, not_read, runs_git = False, [], set(), set(), False
    git_env = sorted({m.group(0).upper() for m in GIT_ENV_NAME.finditer(command)})
    for program, args in _simple_commands(command):
        if _runs_merge_tool(program, args):
            merges = True
        if program == "git":
            runs_git = True
            sub, rest = _git(args)
            not_read.add(_helper_git_refused(args))
            if sub:
                git_subs.add(sub)
            if sub == "merge":
                merges = True
            if sub == "push":
                pushes.append(rest)
            if sub == "worktree" and rest[:1] == ["remove"] and any(
                    a == "--force" or re.fullmatch(r"-[A-Za-z]*f[A-Za-z]*", a) for a in rest[1:]):
                git_subs.add("worktree remove --force")
        elif program not in PRINTERS and "git" in [
                os.path.basename(a.replace("\\", "/")).lower().removesuffix(".exe") for a in args]:
            # `xargs git push`, `find -exec git status {} + -exec git add {} +`, a wrapper the scanner does not strip:
            # each git word, then its subcommand (finding 3 of the GuardFix review: not only the first)
            words = [os.path.basename(a.replace("\\", "/")).lower().removesuffix(".exe") for a in args]
            for at in [i for i, w in enumerate(words) if w == "git"]:
                runs_git = True
                sub, rest = _git(args[at + 1:])
                not_read.add(_helper_git_refused(args[at + 1:]))
                if sub == "push":
                    git_subs.add(sub)
                    pushes.append(rest)
        elif program == "gh":
            words = [a for a in args if not a.startswith("-")]
            if any(words[i:i + 2] == ["pr", "merge"] for i in range(len(words))):
                merges = True
    git_env = git_env if runs_git else []
    not_read.update("%s (an environment setting git reads, named in a command that runs git)" % name
                    for name in git_env)
    return {"merge": merges, "pushes": pushes, "git": git_subs, "not_read": not_read - {None}, "git_env": git_env}


def _command(tool_input):
    command = tool_input.get("command")
    if not isinstance(command, str):
        raise Refuse("the call has no command text; the guard refuses")
    return command


# -- the readings of a command (item 83) ---------------------------------------------------------------------------
#
# The command as typed is read as it always was, each line as its own command. The guard also reads it as the shell
# does: its continued lines joined, its comments, here-document and here-string bodies taken out, a variable it
# assigns read as its value, the commands it runs in a substitution, a script block or another shell. Since T-39
# (2026-12-26) also, in Bash, without the backslashes that Bash drops; the readings that keep them stay, because a
# Windows path in a command is judged by them. Each reading
# is judged by every rule, and the call is refused when any reading refuses: a further reading can only add a
# refusal, so nothing the typed reading refuses is let through (consult atrio-20261217-7, the forward line on the
# guard lane's third FAIL; ruling atrio-20261216-2/cto/26).

_BASH_WORD_START = " \t\r\n;&|()"  # a `#` after one of these, or at the start, opens a comment
# what means nothing to Bash, so that a backslash before it does nothing; before any other sign it is what makes that
# sign plain, and without it the text would say something else (T-39, 2026-12-27: `python\3` is `python3`)
_BASH_PLAIN = re.compile(r"[\w./:@%+-]")
_PS_TOKEN_START = " \t\r\n;&|(){}"
_PS_JOIN_AFTER = _PS_TOKEN_START + "'\""  # a backtick after one of these starts a token: a closed quote included
HINT = ("[the command continues a line (a backslash, or in PowerShell a backtick, before its newline): the guard "
        "reads it both joined, as the shell runs it, and line by line, and refuses what either reading refuses. "
        "Read line by line it is refused as above: type it on one line]")


def _last(out):
    """The last character a reading has written, "" at its start (which counts as the start of a word): read on the
    output, so that a word joined across a continuation is one word (`o.md\\<newline>#` is `o.md#`)."""
    return out[-1][-1:] if out else ""


def _line_break(text, i):
    """The width of the newline at `i`: 1 for LF, 2 for CR-LF, 0 for none."""
    return 1 if text.startswith("\n", i) else 2 if text.startswith("\r\n", i) else 0


def _bash_reading(text, join, depth=0, bare=False):
    """(the Bash text as the shell reads it, the continuations joined). Comments are taken out. A here-document's
    operator and body are taken out; a body fed to a shell is put back as that shell's commands, read the same way.
    A `<<` inside quotes is broken, so the line scanner does not take it for a here-document. With `join`, a
    backslash-newline outside single quotes is removed as Bash removes it, a backslash-CR-LF too (Git Bash does),
    and so is one in the body of a here-document whose delimiter is not quoted, before its end line is looked for.
    With `bare`, a backslash outside quotes before a character of _BASH_PLAIN is removed too, as Bash removes it."""
    out, joins, pending = [], 0, []
    stack = [["cmd", 0]]  # contexts: cmd (with its open parentheses), dq, sq, ansi ($'...'), bq (`...`), arith
    # an arith frame opens at depth 0 on `$(`: the second `(` is counted as an open parenthesis, so `))` closes the
    # frame; opened at 1, the frame outlived its `))` and a quote after it flipped the quoting of every later line
    i, n, line_out = 0, len(text), 0
    while i < n:
        ch, kind = text[i], stack[-1][0]
        if kind in ("sq", "ansi"):
            if kind == "ansi" and ch == "\\":
                out.append(text[i:i + 2])
                i += 2
                continue
            if ch == "'":
                stack.pop()
            out.append("< " if text.startswith("<<", i) else ch)
            i += 1
            continue
        if ch == "\\":
            width = _line_break(text, i + 1)
            if width and join:
                joins, i = joins + 1, i + 1 + width
            elif width:  # line by line: the backslash stays, the newline ends the line
                out.append(ch)
                i += 1
            else:
                drop = bare and kind != "dq" and _BASH_PLAIN.match(text, i + 1)
                out.append(text[i + 1 if drop else i:i + 2])
                i += 2
            continue
        if kind == "dq":
            if ch == '"':
                stack.pop()
            elif ch == "`":
                stack.append(["bq", 0])
            elif text.startswith("$(", i):
                stack.append(["arith", 0] if text.startswith("$((", i) else ["cmd", 0])
                out.append(text[i:i + 2])
                i += 2
                continue
            out.append("< " if text.startswith("<<", i) else ch)
            i += 1
            continue
        if kind == "bq" and ch == "`":
            stack.pop()
        elif ch == "'":
            stack.append(["ansi" if _last(out) == "$" else "sq", 0])
        elif ch == '"':
            stack.append(["dq", 0])
        elif ch == "`":
            stack.append(["bq", 0])
        elif text.startswith("$(", i):
            stack.append(["arith", 0] if text.startswith("$((", i) else ["cmd", 0])
            out.append(text[i:i + 2])
            i += 2
            continue
        elif ch == "(":
            stack[-1][1] += 1
        elif ch == ")":
            if stack[-1][1] > 0:
                stack[-1][1] -= 1
            elif len(stack) > 1:
                stack.pop()
        elif ch == "#" and kind != "arith" and _last(out) in _BASH_WORD_START:
            end = text.find("\n", i)
            i = n if end < 0 else end
            if i and text[i - 1] == "\r":
                i -= 1
            continue
        elif text.startswith("<<", i) and kind != "arith" and not text.startswith("<<<", i):
            match = _HEREDOC.match(text, i)
            before = "".join(out[line_out:])
            end = text.find("\n", i)
            line = before + text[i:n if end < 0 else end]
            if match and "\n" not in match.group(0) and before.count("((") <= before.count("))"):
                quoted = bool(match.group(2)) or "\\" in match.group(0)
                pending.append((match.group(3), bool(match.group(1)), quoted, _feeds_shell_after_substitution(line)))
                out.append(" ")
                i = match.end()
                continue
        elif ch == "\n" and kind == "cmd" and pending:
            out.append(ch)
            i += 1
            for word, strip_tabs, quoted, fed in pending:
                body, i, more = _heredoc_body(text, i, word, strip_tabs, join and not quoted)
                joins += more
                if fed:  # the shell it feeds reads the body as commands
                    inner, more = _bash_reading(body, join, depth + 1, bare) if depth < 3 else (body, 0)
                    out.append(inner + "\n")
                    joins += more
            pending = []
            line_out = len(out)
            continue
        elif ch == "\n" and kind == "cmd":
            line_out = len(out) + 1
        out.append(ch)
        i += 1
    return "".join(out), joins


def _heredoc_body(text, i, word, strip_tabs, join):
    """(the body of a here-document that starts at `i`, the index after its end line, the lines joined). With
    `join` (a delimiter that is not quoted), a line that ends in an odd number of backslashes takes the next line
    before the end line is looked for, as Bash reads it."""
    lines, joins, n = [], 0, len(text)
    while i < n:
        end = text.find("\n", i)
        line, i = (text[i:], n) if end < 0 else (text[i:end], end + 1)
        while join and i < n and (len(line.rstrip("\r")) - len(line.rstrip("\r").rstrip("\\"))) % 2 == 1:
            end = text.find("\n", i)
            line, i = line.rstrip("\r")[:-1] + (text[i:] if end < 0 else text[i:end]), (n if end < 0 else end + 1)
            joins += 1
        if (line.lstrip("\t") if strip_tabs else line).rstrip("\r") == word:
            break
        lines.append(line)
    return "\n".join(lines), i, joins


def _powershell_reading(text, join):
    """(the PowerShell text as the shell reads it, the continuations joined). Comments (`#` that starts a token, up
    to the line's end, and `<# ... #>`) and here-string bodies are taken out; the subexpressions of an `@"` one are
    kept, as commands after the text. A `<<` inside quotes is broken, as in Bash; outside them PowerShell cannot
    parse it and runs nothing, so it is left for the line scanner as it always read it. With `join`, a
    backtick that starts a token, before LF or CR-LF, joins its line to the next as PowerShell does; a backtick
    glued to a word does not (Windows PowerShell 5.1 runs the next line on its own, or makes it part of the word)."""
    out, runs, joins = [], [], 0
    stack = [["cmd", 0]]  # contexts: cmd (with its open parentheses), dq, sq
    i, n = 0, len(text)
    while i < n:
        ch, kind = text[i], stack[-1][0]
        if kind != "cmd" and text.startswith("<<", i):
            out.append("< ")
            i += 1
            continue
        if kind == "sq":
            if text.startswith("''", i):
                out.append("''")
                i += 2
                continue
            if ch == "'":
                stack.pop()
            out.append(ch)
            i += 1
            continue
        if kind == "dq":
            if ch == "`" or text.startswith('""', i):
                out.append(text[i:i + 2])
                i += 2
                continue
            if ch == '"':
                stack.pop()
            elif text.startswith("$(", i):
                stack.append(["cmd", 0])
                out.append("$(")
                i += 2
                continue
            out.append(ch)
            i += 1
            continue
        here = _HERE_STRING.match(text, i)
        if here:
            if here.group(1) == '"':
                runs.extend(_subexpressions(here.group(0)))
            out.append("''")
            i = here.end()
            continue
        if ch == "'":
            stack.append(["sq", 0])
        elif ch == '"':
            stack.append(["dq", 0])
        elif text.startswith("<#", i):
            end = text.find("#>", i + 2)
            out.append(" ")
            i = n if end < 0 else end + 2
            continue
        elif ch == "#" and _last(out) in _PS_TOKEN_START:
            end = text.find("\n", i)
            i = n if end < 0 else end
            if i and text[i - 1] == "\r":
                i -= 1
            continue
        elif ch == "`":
            width = _line_break(text, i + 1)
            if width and join and _last(out) in _PS_JOIN_AFTER:
                joins += 1
                out.append(" ")
                i += 1 + width
            elif width:  # line by line, or glued to a word: the newline ends the line
                out.append(ch)
                i += 1
            else:
                out.append(text[i:i + 2])
                i += 2
            continue
        elif text.startswith("$(", i):
            stack.append(["cmd", 0])
            out.append("$(")
            i += 2
            continue
        elif ch == "{" and _last(out) == "$":  # `${env:X}`: a braced variable name is one word
            end = text.find("}", i)
            end = n - 1 if end < 0 else end
            out.append(text[i:end + 1])
            i = end + 1
            continue
        elif ch in "{}":
            # a script block's brace is a token of its own, glued or not: `if ($?) {git push origin main}` runs
            # `git push origin main` (finding 11 of the v2.7.1 review, item 83); `@{` (a hashtable) stays one token
            out.append("{ " if ch == "{" and _last(out) == "@" else " %s " % ch)
            i += 1
            continue
        elif ch == "(":
            stack[-1][1] += 1
        elif ch == ")":
            if stack[-1][1] > 0:
                stack[-1][1] -= 1
            elif len(stack) > 1:
                stack.pop()
        out.append(ch)
        i += 1
    return "".join(out) + "".join("\n" + run for run in runs), joins


_VAR_NAME = r"[A-Za-z_][A-Za-z0-9_]*"
_BASH_ASSIGN = re.compile(r"(?:export[ \t]+)?(%s)=" % _VAR_NAME)
_BASH_VAR = re.compile(r"\$(?:(%s)|\{(%s)\})" % (_VAR_NAME, _VAR_NAME))
_PS_ASSIGN = re.compile(r"\$((?:env:)?%s)[ \t]*=(?!=)" % _VAR_NAME, re.I)
_PS_VAR = re.compile(r"\$(?:((?:env:)?%s)|\{((?:env:)?%s)\})" % (_VAR_NAME, _VAR_NAME), re.I)


def _word_end(text, i, stops):
    """The index where the word that starts at `i` ends: at an unquoted character of `stops`, or the text's end."""
    quote = None
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch in stops:
            return i
        i += 1
    return i


def _follow_assignments(text, bash):
    """The text with each variable that the same command assigns read as its value, after the assignment: Bash
    `NAME=value` and `export NAME=value`, PowerShell `$NAME = 'value'` (`$env:NAME` too; names without regard to
    case). So `PY=<path>` then `$PY -` reads as `<path> -` (ruling atrio-20261216-2/cto/27). A value the guard
    cannot read as one word (a command's output, a variable it does not know) makes the name unknown again."""
    assign, var = (_BASH_ASSIGN, _BASH_VAR) if bash else (_PS_ASSIGN, _PS_VAR)
    key = (lambda name: name) if bash else (lambda name: name.lower())
    values, out, quote, at_command, i = {}, [], None, True, 0
    while i < len(text):
        ch = text[i]
        if quote == "'":
            quote = None if ch == "'" else quote
            out.append(ch)
            i += 1
            continue
        if quote is None and at_command and (i == 0 or text[i - 1] in _PS_TOKEN_START):
            match = assign.match(text, i)
            if match:
                name = key(match.group(1))
                start = match.end()
                if not bash:
                    start += len(text[start:]) - len(text[start:].lstrip(" \t"))
                end = _word_end(text, start, " \t\r\n;&|()" + ("" if bash else "{}"))
                value = _follow_assignments_in(text[start:end], values, bash, key)
                rest = text[end:].lstrip(" \t")
                values.pop(name, None)
                one = _one_word(value, bash)
                if one is not None and (bash or not rest or rest[0] in "\r\n;|&)}"):
                    values[name] = one
                out.append(text[i:start] + value)
                i = end
                continue
        if ch == "\\" and bash:
            out.append(text[i:i + 2])
            i += 2
            continue
        if ch == "`" and not bash:
            out.append(text[i:i + 2])
            i += 2
            continue
        match = var.match(text, i) if ch == "$" else None
        if match and key(match.group(1) or match.group(2)) in values:
            value = values[key(match.group(1) or match.group(2))]
            if quote is None:
                out.append(" ".join(shlex.quote(w) for w in value.split()) if bash and value.split()
                           else shlex.quote(value))
            elif not any(c in value for c in '"$`' + ("\\" if bash else "")):  # it stays one word as it is
                out.append(value)
            else:
                out.append(match.group(0))
            at_command = False
            i = match.end()
            continue
        if quote == '"':
            quote = None if ch == '"' else quote
        elif ch in "'\"":
            quote = ch
            at_command = False
        elif ch in ";&|(){}\n":
            at_command = True
        elif ch not in " \t\r":
            at_command = False
        out.append(ch)
        i += 1
    return "".join(out)


def _follow_assignments_in(value, values, bash, key):
    """An assignment's value text with the variables already known read as their values."""
    var = _BASH_VAR if bash else _PS_VAR
    return var.sub(lambda m: values.get(key(m.group(1) or m.group(2)), m.group(0))
                   if "'" not in value else m.group(0), value)


def _one_word(value, bash):
    """The word an assignment's value text gives, quotes taken off, or None when it is not one plain word."""
    if not value or "$" in value or "`" in value or (not bash and value[:1] not in "'\"" and "(" in value):
        return None
    if not bash and len(value) > 1 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1].replace("''", "'") if value[0] == "'" else value[1:-1]
    if not bash:  # a bare PowerShell word keeps its backslashes (a Windows path)
        return None if any(c in value for c in " \t'\"") else value
    try:
        words = shlex.split(value)
    except ValueError:
        return None
    return words[0] if len(words) == 1 else None


POSIX_SHELLS = ("bash", "sh", "zsh", "dash")
PS_SHELLS = ("pwsh", "powershell")
INVOKE_EXPRESSION = ("iex", "invoke-expression")


def _ps_abbreviates(arg, name):
    """True when `arg` is `name` or a prefix of it that PowerShell takes for it (`-c`, `-Comm` for -Command)."""
    return len(arg) > 1 and name.startswith(arg.lower())


def _commands_reading(text, bash):
    """(a text of the commands the line scanner does not read as the first word of a simple command, one to a
    line, with the line's `cd` commands; [(a text another shell runs, that shell's tool)]). The first are the
    bodies of command substitutions and, in PowerShell, the command after `$name =` and inside `{ ... }`
    (_form_commands finds them for the forms). The second: `bash -c '...'`, `powershell -Command ...`,
    `cmd /c ...` (or `//c`, as Git Bash needs it), `eval ...` and `iex ...` (Invoke-Expression)."""
    found = _form_commands(text, bash)
    plain = {tuple(words) for words in _flat_words(text, strip=False)[0]}
    lines, inner, extra = [], [], False
    for words in found:
        program, args = _program_name(words[0]), words[1:]
        cd = program in CD_PROGRAMS
        if cd or tuple(words) not in plain:
            lines.append(" ".join(shlex.quote(w) for w in words))
            extra = extra or not cd
        lowered = [a.lower() for a in args]
        if program in POSIX_SHELLS:
            at = [i for i, a in enumerate(args) if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", a)]
            if at and at[0] + 1 < len(args):
                inner.append((args[at[0] + 1], "Bash"))
        elif program in PS_SHELLS:
            at = [i for i, a in enumerate(lowered) if _ps_abbreviates(a, "-command") or a == "-cmd"]
            if at:
                inner.append((" ".join(args[at[0] + 1:]), "PowerShell"))
        elif program == "cmd":
            at = [i for i, a in enumerate(lowered) if a in ("/c", "/k", "//c", "//k")]
            if at:
                inner.append((" ".join(args[at[0] + 1:]), "cmd"))
        elif program == "eval":
            inner.append((" ".join(args), "Bash"))
        elif program in INVOKE_EXPRESSION:
            rest = args[1:] if lowered[:1] and _ps_abbreviates(lowered[0], "-command") else args
            inner.append((" ".join(rest), "PowerShell"))
    return ("\n".join(lines) if extra else ""), [(t, tool) for t, tool in inner if t.strip()]


def _readings(command, tool):
    """[(text, the tool whose rules read it, joined, kind)], the joined readings first: kind "typed" is the
    command as typed, "normal" a reading of the whole command as its shell reads it (_bash_reading,
    _powershell_reading, _follow_assignments), "commands" and "inner" the commands found inside it
    (_commands_reading). When nothing is joined, there is one set of readings, the typed one first."""
    def walk(text, rtool, join, depth, found):
        if rtool == "cmd":  # cmd's own syntax is not read further: its text is judged as written
            found.append((text, "Bash", join, "inner"))
            return 0
        bash = rtool == "Bash"
        normal, joins = _bash_reading(text, join) if bash else _powershell_reading(text, join)
        plain = _bash_reading(text, join, bare=True)[0] if bash and "\\" in normal else normal
        for start in (normal,) if plain == normal else (normal, plain):
            assigned = _follow_assignments(start, bash)
            for reading in (start, assigned):
                found.append((reading, rtool, join, "inner" if depth else "normal"))
            commands, inner = _commands_reading(assigned, bash)
            if commands:
                found.append((commands, rtool, join, "commands"))
            if depth < 3:
                for text_, tool_ in inner:
                    joins += walk(text_, tool_, join, depth + 1, found)
        return joins

    joined = []
    readings = joined if walk(command, tool, True, 0, joined) else []
    readings.append((command, tool, False, "typed"))
    walk(command, tool, False, 0, readings)
    unique, seen = [], set()
    for reading in readings:
        if reading[:2] not in seen:
            seen.add(reading[:2])
            unique.append(reading)
    return unique


def _each_reading(command, tool, judge):
    """judge(text, tool, kind) for every reading of the command (_readings), the joined ones first; the results in
    a list. A refusal from a line-by-line reading of a command that continues a line says to type it on one line."""
    readings = _readings(command, tool)
    continued = any(joined for _, _, joined, _ in readings)
    results = []
    for text, rtool, joined, kind in readings:
        try:
            results.append(judge(text, rtool, kind))
        except Refuse as refusal:
            if continued and not joined:
                raise Refuse("%s %s" % (refusal, HINT)) from None
            raise
    return results


def _refuse_claude(reading, kind, command, hook, root, who):
    """The claude rule for one reading. A reading of the whole command gets the rule itself (refuse_claude_starts).
    A reading of the commands inside it is for the other rules: there the TL is refused only when the reading
    names claude more often than the typed text, as when a continuation splits the name."""
    if who != "tl" or kind in ("typed", "normal"):
        refuse_claude_starts(reading, hook, root, who)
    elif len(_claude_matches(reading)) > len(_claude_matches(command)):
        raise _claude_refusal("the command names claude in a form its typed text hides (a split word, or text another "
                              "shell runs)", reading, _claude_matches(reading))


# -- the role guard ------------------------------------------------------------------------------------------

def _shell(tool):
    """The shell whose rules read a command of `tool`: PowerShell's for PowerShell, Bash's for every other one."""
    return "PowerShell" if tool == "PowerShell" else "Bash"


def _tool_kinds(hook):
    """The kinds of call the guard judges this one as: () for none. A listed tool has one. A tool in no list has those
    its input's shape gives, "command" and "file", both when it carries both; "refused" is a tool refused by name."""
    tool, tool_input = hook.get("tool_name"), hook.get("tool_input")
    if tool == MONITOR:  # its web-socket form has no command
        return () if isinstance(tool_input, dict) and "command" not in tool_input else ("command",)
    for kind, names in (("file", FILE_TOOLS), ("agent", AGENT_TOOLS), ("message", MESSAGE_TOOLS),
                        ("command", COMMAND_TOOLS), ("refused", REFUSED_TOOLS)):
        if tool in names:
            return (kind,)
    if not isinstance(tool, str) or tool in READ_TOOLS or not isinstance(tool_input, dict):
        return ()
    return tuple(kind for kind, keys in (("command", ("command",)), ("file", PATH_KEYS))
                 if any(tool_input.get(key) is not None for key in keys))


def _role_kinds(hook):
    """_tool_kinds for a role's main window: a connector's tool is outside, its `path` often names nothing on this
    disk (a named limit)."""
    tool = hook.get("tool_name")
    return () if isinstance(tool, str) and tool.startswith(CONNECTOR_PREFIX) else _tool_kinds(hook)


def _refuse_by_name(hook):
    raise Refuse("%s is refused: the guard does not read which files it writes; write with Write or Edit"
                 % hook.get("tool_name"))


def role_decide(role, hook, root, profile=NO_PROFILE):
    """Raise Refuse unless the main window of `role` may make this call."""
    # `profile` is machine_forms's answer; the line above is a marker the merge tool's tests plant a crash after
    _role_rules(hook, root, seat_of(role), lambda config: role,
                lambda key: _check_seat(role, hook.get("session_id"), root), profile)


def _role_rules(hook, root, seatkind, key_of, check, profile=NO_PROFILE):
    """The rules of a role's main window (I1, I2, I6, I8), for both entries that give them. `seatkind` is the
    role's seat kind, or None; `key_of(config)` gives the role's key of write_allowlist; `check(key)` is the seat
    check (I8): it returns the name of the seat the window holds, or raises Refuse."""
    tool_input = hook.get("tool_input")
    kinds = _role_kinds(hook)
    if not kinds:
        return
    if "refused" in kinds:
        _refuse_by_name(hook)
    if not isinstance(tool_input, dict):
        raise Refuse("the call has no tool_input; the guard refuses")
    if "command" in kinds:
        command = _command(tool_input)

        def judge(text, tool, reading):
            refuse_shell_writes(text, hook, root, SHELL_CLASSES, tool=tool)
            _refuse_claude(text, reading, command, hook, root, seatkind or "unknown")
            refuse_machine_forms(text, tool, profile)
            return _command_flags(text)
        flags = _each_reading(command, _shell(hook.get("tool_name")), judge)
        if "file" not in kinds and not any(f["merge"] or f["pushes"] for f in flags):
            return  # a plain command: nothing for a role guard to read
    config = _config(root)
    role = key_of(config)
    if "file" in kinds:
        allow = _patterns(config, "write_allowlist", role)
    seat = check(role)
    if "file" in kinds:
        rel, slug, folder = _place(tool_input, root)
        if rel is None:
            return  # outside the repository (memory, scratch): not the repository's allowlist
        if tp.unsure(rel):
            raise Refuse(_unsure_reason(rel))
        cls = _class_of(rel, config)
        if cls == "governing":
            raise Refuse("%s is a governing path: it changes only in an /atrio window the CEO opens (I6)" % rel)
        if cls == "ceo_gated":
            raise Refuse("%s is a CEO-gated path: it changes only on a branch with the CEO's recorded go (I6)" % rel)
        _refuse_directive(config, rel)
        # after the pattern check: a seat name holds no pattern character, so it cannot widen a grant
        allow = [pattern.replace(SEAT_IN_PATTERN, seat) for pattern in allow]
        if not tp.match_any(rel, allow, exact=True):
            _off_the_allowlist(config, role, seatkind, allow, rel, cls, slug, folder)
    elif "agent" in kinds:
        found = _spawn_list(config, seatkind)
        if found is not None:
            label, allowed = found
            spawned = tool_input.get("subagent_type")
            if spawned not in allowed:
                raise Refuse("%s starts only the sub-agent types of its spawn list, atrio.json %s%s: type %r is not "
                             "one (allowed: %s) (I1)"
                             % (role, label, " (the read-only types)" if label == SPAWN_KEY_OLD else "", spawned,
                                ", ".join(allowed)))


def _worktree_coders(config):
    """The roles of `worktree_code`, or [] without the key. A key that is present and is not a list of roles that hold
    a Team Lead's seat refuses: read as empty, a slip in it would go unseen."""
    if WORKTREE_CODE_KEY not in config:
        return []
    roles = config[WORKTREE_CODE_KEY]
    if not isinstance(roles, list) or not all(isinstance(r, str) and r for r in roles):
        raise Refuse("atrio.json %s must be a list of role names (it is %s); the guard refuses"
                     % (WORKTREE_CODE_KEY, json.dumps(roles)[:40]))
    wrong = [r for r in roles if seat_of(r) != "tl" or r not in config["write_allowlist"]]
    if wrong:
        raise Refuse("atrio.json %s takes only a role of write_allowlist that holds a Team Lead's seat, and %s is not "
                     "one; the guard refuses" % (WORKTREE_CODE_KEY, ", ".join(wrong)))
    return roles


def _names_another_tree(slug, folder, rel):
    """A second hold beside place's own: True when `rel` may not be the name inside the worktree `folder`, because a
    folder of the name above the file holds a `.git`, or when a part of it, or the slug, is `.worktrees`, `.git` or
    `.claude`. True too when it cannot look."""
    parts = rel.split("/")
    if any(tp.fold(part) in (".worktrees", ".git", ".claude") for part in [slug] + parts):
        return True
    try:
        return any(tp.holds_git(os.path.join(folder, *parts[:depth])) for depth in range(1, len(parts)))
    except (OSError, ValueError):
        return True


def _off_the_allowlist(config, role, seatkind, allow, rel, cls, slug, tree):
    """A role's write to a code or docs file its allowlist does not pass: return when `worktree_code` passes it, else
    raise Refuse. The key is read only here, so a slip in it never stops a role's writes to its own state file."""
    coders = _worktree_coders(config)
    if not coders or (seatkind == "tl" and role not in coders):
        raise Refuse("%s is not on the write allowlist of %s (exact case); code goes through a worker (I1, I2)"
                     % (rel, role))
    try:
        folder = tp.records_place(config)[1]
    except tp.ConfigError as exc:
        raise Refuse(str(exc)) from None
    # the records are judged by the allowlist alone, in a worktree too; a list that protects folds case
    if tp.match_any(rel, [folder, folder + "/**"], exact=False):
        way = "that list holds for %s/ in a worktree too" % folder
    elif role in coders:
        if slug is not None and not _names_another_tree(slug, tree, rel):
            return
        what = "%s is %s" % (rel, "code" if cls == "code" else "not on the write list of %s" % role)
        if tree is None:
            raise Refuse("%s: write it in a worktree, .worktrees/<slug>/%s, never in the main checkout" % (what, rel))
        raise Refuse("%s: write it in a worktree one level deep, .worktrees/<slug>/, whose own folder holds git's .git "
                     "file, with no .git, .worktrees or .claude in the path below it" % what)
    else:
        way = "code is the Team Lead's" if cls == "code" else "the Team Lead writes it, in a worktree"
    raise Refuse("%s is not on the write list of %s (%s): %s" % (rel, role, ", ".join(allow), way))


def _spawn_list(config, seatkind):
    """(label, list) for the sub-agent types a role may start, or None when the role is not limited. Where
    `spawn_agent_types` exists it must hold exactly the seat kinds, each with a list: a kind it lacks or a key that
    is no seat kind refuses. Where it is absent (v2.6), the CTO and the Architect read `readonly_agent_types` and the
    TL has no limit. A key that is present but not a table (null included) refuses, as a malformed sub_agents does;
    only a missing key is absent. A list that is missing or malformed refuses."""
    present = SPAWN_KEY in config
    table = config.get(SPAWN_KEY)
    if present:
        if not isinstance(table, dict):
            raise Refuse("atrio.json %s is present but is not a table of seat kind to list (it is %s); the guard "
                         "refuses" % (SPAWN_KEY, json.dumps(table)[:40]))
        wrong = [k for k in table if k not in SEATS]
        if wrong or any(k not in table for k in SEATS):
            raise Refuse("atrio.json %s must hold one list for each of %s and no other key (it has %s); the guard "
                         "refuses" % (SPAWN_KEY, ", ".join(SEATS), ", ".join(sorted(map(str, table))) or "none"))
    if seatkind not in SEATS:
        return None
    if present:
        label, allowed = "%s.%s" % (SPAWN_KEY, seatkind), table[seatkind]
    elif seatkind in SPAWN_OLD_ROLES:
        label, allowed = SPAWN_KEY_OLD, config.get(SPAWN_KEY_OLD)
    else:
        return None
    try:
        tp.check_patterns(label, allowed)
    except tp.ConfigError as exc:
        raise Refuse(str(exc)) from None
    return label, allowed


# -- the sub-agent guard ---------------------------------------------------------------------------------------

def _entry(config, agent, lenient=False):
    """The sub_agents entry of `agent`, or None. An absent section refuses, except with `lenient` (a call that is
    not a file or a command, which no section ever judged): then it is no entry. A section that is present and not a
    table always refuses."""
    if "sub_agents" not in config:
        if lenient:
            return None
        raise Refuse("atrio.json has no sub_agents section; the guard refuses")
    table = config["sub_agents"]
    if not isinstance(table, dict):
        raise Refuse("atrio.json sub_agents is present but is not a table; the guard refuses every sub-agent call")
    # a key is matched case-folded (finding 19 of the v2.7.1 review): `Pj-Helper` written for `pj-helper` would
    # otherwise leave the type unnamed, judged by the unnamed rules and not by its own entry
    keys = [k for k in table if isinstance(k, str) and tp.fold(k) == tp.fold(agent)]
    if len(keys) > 1:
        raise Refuse("atrio.json sub_agents has %s, entries that differ only in letter case; the guard cannot tell "
                     "which judges %s, so it refuses" % (", ".join(sorted(keys)), agent))
    entry = table.get(keys[0]) if keys else None
    if entry is not None and not isinstance(entry, dict):
        raise Refuse("atrio.json sub_agents.%s is malformed; the guard refuses" % agent)
    return entry


def _name_list(entry, key, agent):
    value = entry.get(key)
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(v, str) for v in value):
        return value
    raise Refuse("atrio.json sub_agents.%s.%s is malformed; the guard refuses" % (agent, key))


def _tools_list(entry, agent):
    """The entry's `tools` list, or None when it has none. Null or empty is the empty list (everything refused); one
    string is a name, but a string with a comma is a list written wrong."""
    if entry is None or "tools" not in entry:
        return None
    value = entry["tools"]
    if isinstance(value, str) and "," in value:
        raise Refuse("atrio.json sub_agents.%s.tools is malformed: a string with commas, where a list of names "
                     "belongs; the guard refuses" % agent)
    return _name_list(entry, "tools", agent)


def subagent_decide(hook, root, profile=NO_PROFILE):
    """Raise Refuse unless the sub-agent named by the hook's agent_type may make this call. `profile` is
    machine_forms's answer."""
    agent = hook.get("agent_type")
    if not isinstance(agent, str) or not agent:
        return
    tool_input = hook.get("tool_input")
    tool = hook.get("tool_name")
    kinds = _tool_kinds(hook)
    config = _config(root)  # every tool of a sub-agent is judged, so the config is read for each
    entry = _entry(config, agent, lenient=not {"file", "command"} & set(kinds))
    listed = _tools_list(entry, agent)
    if listed is not None and tool not in listed:
        raise Refuse("%s holds only the tools its entry lists%s; %s is not one of them (I9)"
                     % (agent, "" if listed else " (its list is empty or null, so every tool is refused)", tool))
    if tool in OUTWARD_TOOLS:
        raise Refuse("%s uses no outward tool (a connector's resources, a notice, a file sent to the user, a "
                     "trigger); %s reaches beyond its parent, and a tools list does not open it (I9)" % (agent, tool))
    if isinstance(tool, str) and tool.startswith(CONNECTOR_PREFIX) and listed is None:
        raise Refuse("%s uses no connector (MCP) tool unless its entry lists it; %s is not listed (I9)"
                     % (agent, tool))
    if "refused" in kinds:
        _refuse_by_name(hook)
    if "message" in kinds:
        to = tool_input.get("to") if isinstance(tool_input, dict) else None
        if to != PARENT:
            raise Refuse("%s sends a message only to its parent (to: %r); %r is not that (I9)" % (agent, PARENT, to))
    if not {"file", "command"} & set(kinds):
        return
    if not isinstance(tool_input, dict):
        raise Refuse("the call has no tool_input; the guard refuses")
    if entry is None:
        entry = UNNAMED_AGENT  # a type the config does not name gets the most restrictive rules
    if "file" in kinds:
        rel = _rel(tool_input, root)
        if entry.get("write_only_outside_repo") is True and rel is not None:
            raise Refuse("%s writes only outside the repository, and %s is inside it (I4)" % (agent, rel))
        if rel is not None:
            _refuse_directive(config, rel)
        denied = _name_list(entry, "no_write", agent)
        if rel is not None and denied:
            if tp.unsure(rel):  # whatever classes it lists: which of them holds here is what is not known
                raise Refuse("%s may not write there: %s" % (agent, _unsure_reason(rel)))
            if _class_of(rel, config) in denied:
                raise Refuse("%s may not write the %s path %s (I3, I6)" % (agent, _class_of(rel, config), rel))
            try:  # the record folders follow the config's `records` key, as the conditions of a merge do
                records = entry.get("no_write_paths", tp.record_folders(config))
                tp.check_patterns("sub_agents.%s.no_write_paths" % agent, records)
            except tp.ConfigError as exc:
                raise Refuse(str(exc)) from None
            if tp.match_any(rel, records, exact=False):
                raise Refuse("%s may not write the record folders (%s): %s"
                             % (agent, ", ".join(p[:-3] if p.endswith("/**") else p for p in records), rel))
    if "command" in kinds:
        command = _command(tool_input)
        denied = _name_list(entry, "no_write", agent)
        classes = [c for c in denied if c in SHELL_CLASSES]
        if entry.get("write_only_outside_repo") is True:
            classes = list(SHELL_CLASSES)  # an agent that writes nowhere in the repository: no protected shell write
        whole_repo = agent if "tools" in entry else None

        def judge(text, tool, reading):
            refuse_shell_writes(text, hook, root, classes, whole_repo, tool, unsure=bool(denied))
            _refuse_claude(text, reading, command, hook, root, "subagent")
            refuse_machine_forms(text, tool, profile)
            _refuse_agent_git(agent, entry, config, _command_flags(text))
        _each_reading(command, _shell(hook.get("tool_name")), judge)


def _scratch_way(subs):
    """The way to do in one's own scratch what a refused `git worktree remove --force` or `git apply` does there.

    The two forms are refused by their text wherever they point, so a reviewer or a helper cleaning up its own
    scratch worktree, or checking an export in its own copy, is told the form that passes; nothing refused changes.
    """
    ways = []
    if "worktree remove --force" in subs:
        ways.append("for a scratch worktree of your own, delete its folder, then run `git worktree prune`")
    if "apply" in subs:
        ways.append("for an export in a scratch copy of your own, apply it with `patch -p1`")
    return ". The way: " + "; ".join(ways) if ways else ""


def _refuse_agent_git(agent, entry, config, flags):
    """The merge, commit and push rules of a sub-agent's command, read from its flags (_command_flags)."""
    # a helper (an entry with a `tools` list) carries no_merge and no_commit_or_push whether or not it names them:
    # I9's shell clause has no condition, so the guard fails closed on an entry that leaves them out; a reviewer
    # (an entry with no_commit_or_push) never merges either, by `gh` too, whether or not it names no_merge (I4)
    helper = "tools" in entry
    reviewer = not helper and entry.get("no_commit_or_push") is True
    if (helper or reviewer or entry.get("no_merge") is True) and flags["merge"]:
        raise Refuse("%s never merges (%s); the TL merges through the merge tool"
                     % (agent, "I9" if helper else "I4" if reviewer else "I3"))
    # the git rule before the push form, so a helper is told it pushes nothing rather than how a worker pushes
    if helper and flags["not_read"]:
        raise Refuse("%s makes no commit, push or change of the repository: no %s (I9); its git runs only the "
                     "read-only forms (status, log, show, diff, grep, ls-files, rev-parse, stash list and the others "
                     "docs/atrio-guard.md names)%s%s"
                     % (agent, ", ".join(sorted(flags["not_read"])), _scratch_way(flags["git"]),
                        ". A search that only mentions such a name passes as plain `grep` or `rg` instead of git, or "
                        "with the name left out of the git command (search for a part of it); otherwise ask the TL"
                        if flags["git_env"] else ""))
    if reviewer and flags["git"] & set(REVIEWER_GIT_REFUSED):
        named = ", ".join(sorted(flags["git"] & set(REVIEWER_GIT_REFUSED)))
        raise Refuse("%s changes nothing it reviews: no %s (I4)%s" % (agent, named, _scratch_way(flags["git"])))
    branches = _name_list(entry, "no_push_to", agent)
    if branches:
        integration = config.get("integration_branch", "main")
        extra = [integration] if isinstance(integration, str) else []
        if entry is UNNAMED_AGENT:  # a type the config does not name never pushes the records branch either
            try:
                extra += [b for b in [tp.records_place(config)[0]] if b]
            except tp.ConfigError as exc:
                raise Refuse(str(exc)) from None
        targets = list(dict.fromkeys(branches + extra))
        for rest in flags["pushes"]:
            if not _push_allowed(rest, targets):
                raise Refuse("%s pushes only as: git push [-u] origin <branch>, a plain branch name that is "
                             "not %s; %r is not that form (I3)"
                             % (agent, " or ".join(targets), "git push " + " ".join(rest)))


# -- the session guard (the settings file's entry) -------------------------------------------------------------------

def session_decide(hook, root, profile=NO_PROFILE):
    """Raise Refuse unless a window's call with no agent_type may be made: placed by the seat lookup, then judged by
    that seat's role rules. Only a call of a kind the guard judges (_role_kinds) reads the seat files."""
    if not _role_kinds(hook):
        return
    found, name = seat_lookup(hook.get("session_id"), root)
    if found is None:
        return  # no seat file names this session: not a role window
    _check_root(root)  # only a window it places: one opened in a worktree folder has no seats there, and passes
    kind = seat_kind(name)
    if found == "holder":
        check = lambda key: name  # noqa: E731
    else:  # a replaced holder: the decision the skill's hook gives a non-holder, through the same code (I8)
        check = lambda key: _refuse_not_holder(name, key)  # noqa: E731
    _role_rules(hook, root, kind, lambda config: _allowlist_key(config, kind), check, profile)


# -- entry ---------------------------------------------------------------------------------------------------------

def _deny(reason, entry):
    return json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                              "permissionDecisionReason": "atrio guard: (%s) %s" % (entry, reason)}})


def _check_root(root):
    try:
        # the root must be a main checkout: a `.git` folder, or a `.git` file pointing to a repository folder
        # that is not a linked worktree
        tp.to_repo_relative(root, root)
    except tp.PathError as exc:
        raise Refuse("CLAUDE_PROJECT_DIR %r is not the main checkout (%s)" % (root, exc)) from None


def main(argv, stdin_text, env, out, err):
    """Run one hook call; return the exit code. 0 allows or denies (a deny decision printed); 2 blocks."""
    try:
        if len(argv) < 1 or argv[0] not in ENTRIES or (argv[0] == "role") != (len(argv) == 2):
            raise ValueError("usage: atrio_guard.py role <skill> | atrio_guard.py subagent | atrio_guard.py session")
        entry = " ".join(argv)
        hook = json.loads(stdin_text)
        if not isinstance(hook, dict):
            raise ValueError("hook input is not a JSON object")
        if argv[0] == "subagent" and not hook.get("agent_type"):
            return 0  # the main window: not the sub-agent guard's business
        root = env.get("CLAUDE_PROJECT_DIR")
        if not root:
            raise Refuse("CLAUDE_PROJECT_DIR is not set, so the guard cannot find the main checkout")
        for key in ("tool_name", "session_id"):
            if not isinstance(hook.get(key), str) or not hook[key]:
                raise Refuse("the call has no %s; the guard refuses" % key)
        # the machine's forbidden forms, read only for a command: a file it cannot read refuses only the shell
        profile = machine_forms(env) if "command" in _tool_kinds(hook) else NO_PROFILE
        agent = hook.get("agent_type")
        if argv[0] == "session" and not (isinstance(agent, str) and agent):
            # no sub-agent name (a value that is not text included): placed by the lookup, so it gets one rule set
            if agent and not isinstance(agent, str):
                _check_root(root)  # a type that is not text: refused on a non-main root, as the `subagent` entry does
            session_decide(hook, root, profile)  # it checks the root once the lookup places the window
            return 0
        _check_root(root)
        if argv[0] == "role":
            role_decide(argv[1], hook, root, profile)
        else:
            subagent_decide(hook, root, profile)  # `session` with an agent_type: the sub-agent rules, as `subagent`
    except Refuse as refusal:
        out.write(_deny(str(refusal), entry) + "\n")
        return 0
    except Exception as exc:  # a crash must block, not pass
        err.write("atrio guard failed closed: %s: %s\n" % (type(exc).__name__, exc))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], sys.stdin.buffer.read().decode("utf-8", "replace"), os.environ, sys.stdout, sys.stderr))
