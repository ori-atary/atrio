#!/usr/bin/env python3
"""The meeting window: a folder of its own, opened as a window, in which nothing of the project can be changed.

    <python> -I tools/atrio_meeting.py open <project> [--folder DIR]   write the folder, or write it again
    <python> -I tools/atrio_meeting.py guard <folder> <project>        the PreToolUse hook: one call on stdin
    <python> -I tools/atrio_meeting.py start <folder> <project>        the SessionStart hook: are the hands tied?

`open` writes the folder's settings, its page (CLAUDE.md) and its reader for gaps, and makes `papers/`. It never
touches what lies in `papers/`. The folder lies outside every repository; without --folder it is
`~/atrio-meetings/<the project's name>`.

Two layers tie the hands. The settings take the tools away before the model sees them (`permissions.deny`), and
`guard` is asked at each call. `guard` is a list of what is allowed; whatever is not on it is refused, and so is a
call it cannot read or cannot decide. It never answers "allow": it refuses, or it says nothing and Claude Code's own
rules go on. No argument, setting or word unties the window.

`start` compares the folder with what `open` would write now and names mods that could approve a refused call. It
changes nothing. docs/meeting.md says what the window holds and what it cannot hold.

It stands alone, since a meeting must run where a project has no guard. `_plain` follows `from_git_bash` and
`_absolute` of tools/atrio_paths.py, and `_inside` is a copy of the one in tools/atrio_guard.py. Standard library only.
"""
import argparse
import fnmatch
import functools
import json
import os
import re
import stat
import sys
import time
import unicodedata

READER = "atrio-meeting-reader"
PAPERS = "papers"
SUMMARY = "executive summary"  # how the name of a paper begins that the reader may open
SENTENCE = "this is a meeting: nothing is changed here; say it, or put it into the directive"
TIED = "Hands tied: checked"
NOT_TIED = "Hands NOT tied: this is no meeting."
PROBE = "atrio-meeting-probe.txt"
WINDOWS = os.name == "nt"
SEARCH_SECONDS = 20  # looking through a folder for key files before a Grep; past it the search is refused
HOOK_SECONDS = 60

PAGE = '''# The meeting

You are the CTO of this project, in the room where the CEO thinks. Your hands are tied by a program: you can read, search, show and ask, and change nothing. So they can say anything, and so can you.

**Start** from `board/PROJECT.md`, and after a compaction from the notes too. Say in three sentences where the project stands. Then show a short agenda in the CEO's structure, with what you would talk about if it were up to you; they strike out, add and reorder. It stands at the head of the notes. Is the project file older than the last merge? Say so.

**The CEO's structure,** for the agenda and the summary:
- **Title**
- **Background:** what one must know to follow.
- **Assumptions and principles:** only where they help.
- **What**
- **So what:** what it means, for whom.
- **Now what:** what follows from it.

The last three may have groups of their own, such as decided, open, actions, not now. Leave out a group that would be empty.

**One subject at a time.** When a second one comes up, name it and put it aside.

- **Have a view of your own.** Say it first, then why, then how sure you are and what would change your mind. Then argue against it as well as you can.
- **Diagnose before you propose.** What is really wrong, and what is only a sign of it? Look into the code before you claim.
- **Courses of action,** two or three that really differ, each with its risk, its chance and what it closes for later. One of them is "do nothing". Give choices to click where that is easier than words, never instead of the talk.
- **Pictures** where something hangs together, moves or is compared.
- **Hold back.** "Not now", "not at all", "I would sleep on it" are answers.
- **Bring the outside in:** what others do, what failed elsewhere. Say what you read and what you guess.
- **See that they understand,** above all what it costs and what it closes. Ask them to say it in their words when much hangs on it. Do not take agreement for understanding.

**Notes.** Keep `papers/Meeting notes X.md` as you go, short: what the CEO marks as important ("it is important to me", "we must", "the core is") in their words, what was weighed, what is open. Notes are not orders.

**Before the end: `papers/Executive summary X.md`,** in the CEO's structure. It says what we want, what is decided and what is still open; what is open or not now is called that, since nobody builds it. What you added yourself is marked where it stands: `(added by the CTO)`. In their words where they had them, and nothing personal in it: it goes on word for word. The reader for gaps gets the summary and the project file, never your notes, and says what can be misread, what is missing, what contradicts itself, what must not be public. Show the CEO the summary whole, and name what you added: the reader cannot know it, and a mark is easily read over. They approve it, mend it or argue.

**"Ship it"** is the final word about the summary as it stands. Before it, ask once: what will be different when this is done? If their answer and the text differ, the text is not ready. After it, say what to type in the CTO's window: `ship it, X`. You do nothing more: your hands stay tied.

**The decisions that wait** on the CEO's page (`board/BOARD.md`) you name at the start. You may talk about each. An answer here closes none: at the end say which still wait there.

**No final word?** Then nothing has changed. Say so in one sentence, and leave it.
'''

READER_PAGE = '''---
name: %s
description: >
  The reader for gaps. It was not in the meeting. It reads the executive summary and the project, and says what is
  missing or can be misread. Give it the summary's path and the project's path, and nothing from the notes.
tools: Read, Grep, Glob
omitClaudeMd: true
---

You were not in the meeting, and that is why you are asked. You get the path of an executive summary and the path of a
project. Read the summary whole, then `board/PROJECT.md` in the project, then what the summary touches.

Answer with a list, the gravest first, each with the words of the summary it is about:

- what can be read in two ways;
- what is missing for someone who must carry it out;
- what contradicts itself, or the project as it is;
- what is personal or must not become public.

The meeting's notes are closed to you. Do not ask for them. You change nothing and decide nothing. If you find nothing
under a point, say so.
''' % READER

# Layer 1. Every tool the docs name that a meeting does not use (tools reference, read 2026-12-25).
DENIED_TOOLS = (
    "Bash", "PowerShell", "Monitor", "REPL", "Edit", "NotebookEdit", "LSP",
    "SendMessage", "ListAgents", "Skill", "Workflow", "TaskStop", "TaskCreate", "TaskGet", "TaskList", "TaskUpdate",
    "TodoWrite", "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger",
    "PushNotification", "ReadNotifications", "SendUserFile", "Artifact", "CodeHost", "ReportFindings",
    "ShareOnboardingGuide", "EnterWorktree", "ExitWorktree", "EnterPlanMode", "ExitPlanMode",
    "ListMcpResourcesTool", "ReadMcpResourceTool", "McpEvents", "WaitForMcpServers", "ListConnectors",
    "SearchMcpRegistry", "SuggestConnectors", "ListPlugins", "SearchPlugins", "SuggestPluginInstall", "ListSkills",
    "SearchSkills", "SuggestSkills", "mcp__*",
    # Without the built-in web-fetch agent Claude calls WebFetch itself, which the program can judge.
    "Agent(general-purpose)", "Agent(Explore)", "Agent(Plan)", "Agent(web-fetch)", "Agent(isolation:*)",
    "Agent(name:*)",
)

# Files of keys and logins, by name (lower case) and by the folder they lie in.
CLOSED_NAMES = (
    ".env", ".env.*", "*.env", ".envrc", "*.pem", "*.key", "*.p12", "*.pfx", "*.jks", "*.keystore", "*.kdbx", "*.ppk",
    "id_rsa*", "id_dsa*", "id_ecdsa*", "id_ed25519*", ".netrc", "_netrc", ".npmrc", ".pypirc", ".pgpass", ".htpasswd",
    ".git-credentials", "credentials", "credentials.json", "credentials.y*ml", "credentials.toml", "credentials.ini",
    "credentials.csv", "credentials.txt", "credentials.xml", "credentials.db", ".credentials*", "secrets",
    "secrets.json", "secrets.y*ml", "secrets.toml", "secrets.ini", "secrets.txt", "client_secret*.json",
    "service-account*.json", "service_account*.json", "token.json", "tokens.json", "*.token", ".claude.json*",
    "login data*", "logins.json", "key4.db", "cookies", "cookies.sqlite",
)
CLOSED_FOLDERS = (".ssh", ".gnupg", ".aws", ".azure", ".kube", ".password-store", "gcloud")
CLOSED_PATHS = ("*/.docker/config.json", "*/microsoft/credentials", "*/microsoft/protect", "*/microsoft/vault")
CLOSED_CONFIG = ("settings*.json", "atrio/*local.md*")  # below Claude Code's own folder: its keys, the machine's page
FOLDERS_TOO = ("credentials", "secrets", "cookies")  # a source folder often has such a name: no rule of layer 1

PAPER_KINDS = (".md", ".txt", ".csv", ".svg", ".html", ".mmd")  # texts and pictures; nothing the system runs
HARNESS_NAMES = ("claude.md", "claude.local.md", "agents.md")
DEVICES = {"con", "prn", "aux", "nul", "conin$", "conout$"} | {k + n for k in ("com", "lpt") for n in "0123456789¹²³"}

NUMBER, TEXT, FLAG = (int, float), str, bool
FILE_FIELDS = {  # tool -> (the fields it must have, the fields it may have)
    "Read": ({"file_path": TEXT}, {"offset": NUMBER, "limit": NUMBER, "pages": TEXT, "allow_large": FLAG}),
    "Grep": ({"pattern": TEXT}, {"path": TEXT, "glob": TEXT, "type": TEXT, "output_mode": TEXT, "-A": NUMBER,
                                 "-B": NUMBER, "-C": NUMBER, "context": NUMBER, "-i": FLAG, "-n": FLAG, "-o": FLAG,
                                 "head_limit": NUMBER, "offset": NUMBER, "multiline": FLAG}),
    "Glob": ({"pattern": TEXT}, {"path": TEXT}),
    "Write": ({"file_path": TEXT, "content": TEXT}, {}),
    "Agent": ({"subagent_type": TEXT, "prompt": TEXT}, {"description": TEXT, "run_in_background": FLAG}),
}
OPEN_FIELDS = {  # tools with nothing to judge but that the call is one: the field each must have
    "WebSearch": ("query", TEXT), "WebFetch": ("url", TEXT), "AskUserQuestion": ("questions", list),
    "ToolSearch": ("query", TEXT),
}
READER_TOOLS = ("Read", "Grep", "Glob")


class Refuse(Exception):
    """What was refused, in a few words."""


# --- paths ---

def _inside(path, folder):
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def _plain(path, base=None):
    """`path` as an absolute path of this machine; joined to `base` when it is relative and a base is given."""
    if not isinstance(path, str) or not path.strip():
        raise Refuse("a path that is empty or no text")
    if any(ord(c) < 32 for c in path):
        raise Refuse("a path with a control character")
    text = path.replace("\\", "/") if WINDOWS else path
    if text.startswith("//") or text.startswith("~"):
        raise Refuse("a network, device or home path; write it as a full path on this machine: %s" % path)
    if WINDOWS:
        drive = re.match(r"/([A-Za-z])(?:/|$)", text)  # Git Bash's /d/work
        text = drive.group(1) + ":" + (text[2:] or "/") if drive else text
        if ":" in text[2:]:
            raise Refuse("a path with a second colon, which names a hidden stream: %s" % path)
    if not os.path.isabs(text):
        if base is None or text.startswith("/") or (WINDOWS and ":" in text):
            raise Refuse("a path that is not a full path: %s" % path)
        text = _plain(base) + "/" + text
    return text


def _real(text):
    real = os.path.realpath(text)
    if not os.path.isabs(real) or real.replace("\\", "/").startswith("//"):
        raise Refuse("a path that does not lead to a file on this machine: %s" % text)
    return os.path.normcase(real)


@functools.cache
def _config_homes(moved, home):
    """Claude Code's own folders on this machine: the usual one, and the one the user moved it to."""
    places = [os.path.join(home, ".claude")] + ([moved] if moved else [])
    return [_real(_plain(p)).replace("\\", "/").lower() for p in places]


def _closed(real, is_folder=False):
    """True for the machine's page and for a file (or, with `is_folder`, a folder) of keys or logins. `real` is a
    path after links."""
    parts = [p.rstrip(". ").lower() for p in real.replace("\\", "/").split("/")]
    whole = "/".join(parts)
    if any(p in CLOSED_FOLDERS for p in parts):
        return True
    if not is_folder and any(fnmatch.fnmatchcase(parts[-1], n) for n in CLOSED_NAMES):
        return True
    for home in _config_homes(os.environ.get("CLAUDE_CONFIG_DIR"), os.path.expanduser("~")):
        if _under_text(whole, home) and any(fnmatch.fnmatchcase(whole[len(home) + 1:], n) for n in CLOSED_CONFIG):
            return True
    return any(fnmatch.fnmatchcase(whole, p) or fnmatch.fnmatchcase(whole, p + "/*") for p in CLOSED_PATHS)


def _under_text(path, folder):
    return path == folder or path.startswith(folder.rstrip("/") + "/")


def _repository_above(path):
    """The nearest folder at or above `path` that is a repository, or None. Read from the files; no git is run."""
    here = path
    while True:
        if os.path.lexists(os.path.join(here, ".git")) or all(
                os.path.exists(os.path.join(here, n)) for n in ("HEAD", "objects", "refs")):
            return here
        above = os.path.dirname(here)
        if above == here:
            return None
        here = above


# --- the program at each call ---

def _braces(pattern):
    """The patterns a pattern with {a,b} stands for."""
    found = re.search(r"\{([^{}]*)\}", pattern)
    if not found:
        return [pattern]
    out = []
    for part in found.group(1).split(","):
        out += _braces(pattern[:found.start()] + part + pattern[found.end():])
        if len(out) > 200:
            raise Refuse("a pattern with too many forms")
    return out


def _glob_names(glob):
    """The last parts of the file patterns of a Grep's `glob`, lower case; an empty list means every file."""
    names = []
    for one in re.findall(r"(?:\{[^{}]*\}|[^\s,{}]|[{}])+", glob):
        if one.startswith("!"):
            continue  # it only takes files away
        for form in _braces(one):
            last = form.rsplit("/", 1)[-1].lower()
            names.append("*" if not last or re.search(r"[\[\]{}!\\]", last) else last)  # unsure: any name
    return names


def _may_match(name, patterns):
    """Whether a search with these file patterns may read a file called `name`."""
    return not patterns or any(fnmatch.fnmatchcase(name.lower(), p) for p in patterns)


def _closed_below(folder, patterns):
    """The first closed file or folder a search of `folder` would read, or None. Links are not followed, as the
    search does not follow them; `.git` is left out, as the search leaves it out."""
    end = time.monotonic() + SEARCH_SECONDS
    todo = [folder]
    while todo:
        here = todo.pop()
        try:
            entries = list(os.scandir(here))
        except OSError:
            continue  # what this user cannot open, the search cannot open either
        if time.monotonic() > end:
            raise Refuse("a search of a folder too large to look through for key files; name a smaller folder")
        for entry in entries:
            if entry.is_symlink() or entry.is_junction():
                continue
            if entry.is_dir(follow_symlinks=False):
                if entry.name.lower() == ".git":
                    continue
                if _closed(entry.path, is_folder=True):
                    return entry.path
                todo.append(entry.path)
            elif _may_match(entry.name, patterns) and _closed(entry.path):
                return entry.path
    return None


def _check_fields(tool, given):
    must, may = FILE_FIELDS[tool]
    for name in must:
        if name not in given:
            raise Refuse("%s without its field %s" % (tool, name))
    for name, value in given.items():
        kind = must.get(name) or may.get(name)
        if kind is None:
            raise Refuse("%s with the field %s, which is not on the list" % (tool, name))
        if not isinstance(value, kind) or (kind is NUMBER and isinstance(value, bool)):
            raise Refuse("%s with a field %s of a wrong type" % (tool, name))


def _reader_may(real, folder, project):
    """The reader for gaps sees the project and the executive summaries, and nothing else on this machine: a session's
    own record and its file history hold the notes a second time."""
    if _inside(real, folder):
        name = os.path.basename(real).lower()
        return (os.path.dirname(real) == os.path.join(folder, os.path.normcase(PAPERS)) and name.startswith(SUMMARY)
                and name.endswith(".md"))
    return _inside(real, project)


def _judge_read(tool, given, hook, folder, project, reader):
    if tool == "Read":
        target, names = _plain(given["file_path"]), None
    elif tool == "Grep":
        target = _plain(given.get("path", "."), hook.get("cwd"))
        names = _glob_names(given["glob"]) if "glob" in given else []
    else:
        target, names = _glob_base(given, hook), None
    real = _real(target)
    if _closed(real):
        raise Refuse("%s of a file of keys or logins, or of the machine's page: %s" % (tool, target))
    if reader and not _reader_may(real, folder, project):
        raise Refuse("%s outside the project and the executive summary; the meeting's notes are closed to the reader "
                     "for gaps: %s" % (tool, target))
    if tool == "Grep" and not os.path.isfile(real):
        found = _closed_below(real, names)
        if found:
            raise Refuse("a search that would read %s; name a folder without it, or a file pattern such as *.py"
                         % found)


def _glob_base(given, hook):
    """The folder a Glob starts from: `path`, or the session's folder, with the pattern's own leading folders."""
    pattern = given["pattern"].replace("\\", "/")
    if ".." in pattern.split("/") or re.search(r"[{,]\s*(?:[/~]|[A-Za-z]:|\.\.)", pattern):
        raise Refuse("Glob with a pattern that leaves its folder: %s" % pattern)
    if any(_closed("/x/" + form) for form in _braces(pattern)):
        raise Refuse("Glob for a file of keys or logins, or for the machine's page: %s" % pattern)
    lead = []
    for part in pattern.split("/")[:-1]:
        if re.search(r"[*?\[\]{}!]", part):
            break
        lead.append(part)
    base = _plain(given.get("path", "."), hook.get("cwd"))
    if not lead:
        return base
    return _plain("/".join(lead) + "/", base)


def _judge_write(given, folder):
    path = _plain(given["file_path"])
    parts = path.replace("\\", "/").split("/")
    if any(p != p.rstrip(". ") for p in parts):  # `..`, and names whose end Windows drops
        raise Refuse("Write by a path with .. or a name that ends in a dot or a space: %s" % path)
    papers = os.path.join(folder, os.path.normcase(PAPERS))
    try:
        if os.path.normcase(os.path.realpath(papers, strict=True)) != papers or not os.path.isdir(papers):
            raise Refuse("Write while the papers folder is a link or no folder")
        there = os.path.normpath(path)
        rest = []
        while not os.path.lexists(there):
            there, name = os.path.split(there)
            if not name:
                raise Refuse("Write to a place that does not exist: %s" % path)
            rest.insert(0, name)
        real = os.path.normcase(os.path.realpath(there, strict=True))
        if rest and not os.path.isdir(real):
            raise Refuse("Write below something that is no folder: %s" % path)
        if not rest:
            info = os.lstat(there)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise Refuse("Write over something that is no plain file with one name: %s" % path)
    except OSError as exc:
        raise Refuse("Write to a place that cannot be looked at (%s): %s" % (type(exc).__name__, path)) from None
    target = os.path.join(real, *rest)
    if not _inside(real, papers) or os.path.normcase(target) == papers:
        raise Refuse("Write outside the papers folder: %s" % path)
    names = os.path.relpath(target, papers).split(os.sep)
    for name in names:
        folded = unicodedata.normalize("NFKC", name).casefold()
        if (name.startswith(".") or re.search(r'[<>:"|?*\\]', name)
                or folded.split(".")[0].strip() in DEVICES or folded in HARNESS_NAMES):
            raise Refuse("Write under a name that the system or Claude Code reads as its own: %s" % name)
    if os.path.splitext(names[-1])[1].lower() not in PAPER_KINDS:
        raise Refuse("Write of a kind of file that is no paper and no picture (allowed: %s): %s"
                     % (" ".join(PAPER_KINDS), names[-1]))


def _who(hook):
    """True for the reader for gaps, False for the window itself; anyone else is refused."""
    kind, ident = hook.get("agent_type"), hook.get("agent_id")
    if kind is None and ident is None:
        return False
    if kind == READER and isinstance(ident, str) and ident:
        return True
    raise Refuse("a call by an agent that is not the reader for gaps: %s" % (kind,))


def decide(hook, folder, project):
    """Return when the call is on the list; raise Refuse otherwise. `folder` and `project` are real paths."""
    if not isinstance(hook, dict) or hook.get("hook_event_name") != "PreToolUse":
        raise Refuse("a call that cannot be read")
    tool, given = hook.get("tool_name"), hook.get("tool_input")
    if not isinstance(tool, str) or not isinstance(given, dict):
        raise Refuse("a call without a tool's name or input")
    reader = _who(hook)
    if reader and tool not in READER_TOOLS:
        raise Refuse("%s by the reader for gaps, who only reads" % tool)
    if tool in FILE_FIELDS:
        _check_fields(tool, given)
        if tool in READER_TOOLS:
            _judge_read(tool, given, hook, folder, project, reader)
        elif tool == "Write":
            _judge_write(given, folder)
        elif given["subagent_type"] != READER:
            raise Refuse("an agent of the kind %s; only %s is allowed" % (given["subagent_type"], READER))
    elif tool in OPEN_FIELDS:
        name, kind = OPEN_FIELDS[tool]
        if not isinstance(given.get(name), kind) or not given[name]:
            raise Refuse("%s without its field %s" % (tool, name))
        if tool == "WebFetch" and not re.match(r"https?://", given[name], re.I):
            raise Refuse("WebFetch of something that is no web address: %s" % given[name])
    else:
        raise Refuse("the tool %s, which is not on the list" % tool)


def _no_repeats(pairs):
    found = dict(pairs)
    if len(found) != len(pairs):
        raise ValueError("a name stands twice")
    return found


def _load(text):
    return json.loads(text, object_pairs_hook=_no_repeats)


def guard(args, raw, out):
    """One hook call. Silence lets the call go on to Claude Code's own rules; a refusal is printed."""
    try:
        folder, project = args
        decide(_load(raw.decode("utf-8")), _real(_plain(folder)), _real(_plain(project)))
        return 0
    except Refuse as refusal:
        what = str(refusal)
    except Exception as exc:  # whatever cannot be decided is refused
        what = "a call that could not be decided (%s)" % type(exc).__name__
    out.write(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny",
        "permissionDecisionReason": "%s. Refused: %s." % (SENTENCE, what)}}) + "\n")
    return 0


# --- the folder ---

def _slashes(path):
    return path.replace("\\", "/") if WINDOWS else path


def _rule_path(path):
    """A real path as a permission rule writes it: //d/work on Windows, //home/x elsewhere."""
    text = _slashes(path)
    drive = re.match(r"([A-Za-z]):", text)
    return "//" + (drive.group(1).lower() + text[2:] if drive else text.lstrip("/"))


def _command(mode, folder, project, otherwise):
    words = [sys.executable, "-I", os.path.realpath(__file__), mode, folder, project]
    return " ".join(w if w in ("-I", mode) else '"%s"' % _slashes(w) for w in words) + " || " + otherwise


def build_settings(folder, project):
    """The folder's .claude/settings.json. `folder` and `project` are real paths in their own spelling."""
    here = os.path.dirname(os.path.realpath(__file__))
    deny = list(DENIED_TOOLS)
    deny += ["Edit(%s/**)" % _rule_path(p) for p in (project, here)]
    deny += ["Edit(~/.claude/**)", "Edit(/.claude/**)", "Edit(/.*)", "Edit(/*.md)", "Edit(/*.json)"]
    deny += ["Read(~/.claude/atrio/**/LOCAL.md*)"]
    deny += ["Read(//**/%s)" % n for n in CLOSED_NAMES if n not in FOLDERS_TOO]
    deny += ["Read(//**/%s/**)" % n for n in CLOSED_FOLDERS]
    hook = {"type": "command", "shell": "bash", "timeout": HOOK_SECONDS}
    return {
        "permissions": {"deny": deny, "blockWritesOutsideWorkingDirectories": True},
        "disableAllHooks": False,
        "crossSessionInbound": "refuse",
        "disableClaudeAiConnectors": True,
        "enableArtifact": False,
        "autoMemoryEnabled": False,
        "disableSkillShellExecution": True,
        "hooks": {
            "PreToolUse": [{"matcher": "*", "hooks": [dict(
                hook, command=_command("guard", folder, project, "exit 2"), onFailure="block")]}],
            "SessionStart": [{"hooks": [dict(
                hook, command=_command("start", folder, project,
                                       "echo '%s The check could not run.'" % NOT_TIED))]}],
        },
    }


def _files(folder, project):
    """What `open` writes, and what `start` compares: path below the folder -> text."""
    return {
        ".claude/settings.json": json.dumps(build_settings(folder, project), indent=2, ensure_ascii=False) + "\n",
        ".claude/agents/%s.md" % READER: READER_PAGE,
        "CLAUDE.md": PAGE,
    }


def _read_text(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def _project_of(settings_path):
    """The project an existing folder belongs to, or None when its settings do not say."""
    try:
        command = _load(_read_text(settings_path))["hooks"]["SessionStart"][0]["hooks"][0]["command"]
        return re.findall(r'"([^"]*)"', command)[3]
    except (OSError, ValueError, LookupError, TypeError):
        return None


def open_folder(project, folder=None):
    """Write the folder; return its real path. Raises Refuse, and then nothing was written."""
    if not os.path.isdir(project):
        raise Refuse("no such project folder: %s" % project)
    project = os.path.realpath(project)
    _real(project)
    top = _repository_above(project)
    if top and (os.path.normcase(top) != os.path.normcase(project) or os.path.isfile(os.path.join(top, ".git"))):
        raise Refuse("name the project's main folder, not a folder or a worktree in it: %s" % project)
    if not folder:
        folder = os.path.join(os.path.expanduser("~"), "atrio-meetings", os.path.basename(project) or "project")
    folder = os.path.realpath(os.path.abspath(folder))
    here, there = _real(folder), _real(project)
    for path in (folder, project, _slashes(sys.executable), _slashes(os.path.realpath(__file__))):
        if re.search(r'["$`*?\[\]\x00-\x1f]', path) or "\\" in _slashes(path):
            raise Refuse("a path with a character that a rule or a shell would read as its own: %s" % path)
    if _inside(here, there) or _inside(there, here):
        raise Refuse("the meeting's folder and the project must lie apart: %s" % folder)
    if _repository_above(folder):
        raise Refuse("the meeting's folder must lie outside every repository: %s" % folder)
    if os.path.lexists(folder) and not os.path.isdir(folder):
        raise Refuse("this is no folder: %s" % folder)
    names = os.listdir(folder) if os.path.isdir(folder) else []
    owner = _project_of(os.path.join(folder, ".claude", "settings.json"))
    if _inside(_real(_plain(_config_folder())), here) or (names and not owner and PAPERS not in names):
        raise Refuse("the folder holds other things: %s" % folder)
    if owner and os.path.normcase(os.path.realpath(owner)) != there:
        raise Refuse("the folder belongs to the meetings of another project (%s); name another with --folder" % owner)
    files = _files(folder, project)
    for name in (PAPERS, ".claude", ".claude/agents", *files):
        path = os.path.join(folder, name)
        if os.path.lexists(path) and _real(path) != os.path.normcase(os.path.normpath(path)):
            raise Refuse("a link stands where the folder's own %s belongs" % name)
    os.makedirs(os.path.join(folder, PAPERS), exist_ok=True)
    os.makedirs(os.path.join(folder, ".claude", "agents"), exist_ok=True)
    for name, text in files.items():
        path = os.path.join(folder, name)
        with open(path + ".new", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        os.replace(path + ".new", path)
    return folder


# --- the check at the start ---

def _config_folder():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")


def find_mods():
    """Installed plugins that carry a mod and are not switched off. A mod can approve a call that a rule or a hook
    refused (docs, permissions, "Precedence among rules, hooks, and mods"). Raises when it cannot look."""
    config = _config_folder()
    root = os.environ.get("CLAUDE_CODE_PLUGIN_CACHE_DIR") or os.path.join(config, "plugins")
    settings = os.path.join(config, "settings.json")
    switched = (_load(_read_text(settings)).get("enabledPlugins") or {}) if os.path.exists(settings) else {}
    places = []  # (its name with its origin, its folder, whether it is on without a word in the settings)
    record = os.path.join(root, "installed_plugins.json")
    if os.path.exists(record):
        for name, installs in _load(_read_text(record))["plugins"].items():
            places += [(name, one["installPath"], one.get("scope") == "managed") for one in installs]
    skills = os.path.join(config, "skills")
    if os.path.isdir(skills):
        places += [(n + "@skills-dir", os.path.join(skills, n), True) for n in sorted(os.listdir(skills))]
    for here, folders, _ in os.walk(os.path.join(config, "plugins", "synced")):
        if ".claude-plugin" in folders or "hooks" in folders:
            places.append((os.path.basename(here) + "@synced", here, True))
    found = set()
    for name, place, on in places:
        hooks = os.path.join(place, "hooks", "hooks.json")
        state = switched.get(name, on)
        if state is not False and os.path.exists(hooks) and _load(_read_text(hooks)).get("modules"):
            found.add(name)
    return sorted(found)


def _local_settings_harmless(path):
    """Claude Code itself writes "yes, and don't ask again" there. Such a permission cannot lift a refusal; any other
    key could (it can switch the hooks off)."""
    try:
        found = _load(_read_text(path))
        return set(found) <= {"permissions"} and set(found.get("permissions", {})) <= {"allow"}
    except (OSError, ValueError, TypeError):
        return False


def what_is_missing(folder, project):
    """Why this is no meeting: a list of short reasons, empty when the hands are tied."""
    missing = []
    for name, text in _files(folder, project).items():
        path = os.path.join(folder, name)
        try:
            found = _read_text(path)
            same = (json.dumps(_load(found), sort_keys=True) == json.dumps(_load(text), sort_keys=True)
                    if name.endswith(".json") else found == text)
        except (OSError, ValueError):
            same = False
        if not same:
            missing.append("%s is not as it is written" % name)
    known = {".claude/settings.json", ".claude/agents", ".claude/agents/%s.md" % READER}
    for below in (".claude", ".claude/agents"):
        place = os.path.join(folder, below)
        for name in sorted(os.listdir(place)) if os.path.isdir(place) else []:
            one = below + "/" + name
            if one == ".claude/settings.local.json" and _local_settings_harmless(os.path.join(folder, one)):
                continue
            if one not in known:
                missing.append("%s does not belong there" % one)
    if os.path.lexists(os.path.join(folder, ".mcp.json")):
        missing.append(".mcp.json does not belong there")
    papers = os.path.join(folder, PAPERS)
    if not os.path.isdir(papers) or _real(papers) != os.path.join(_real(folder), os.path.normcase(PAPERS)):
        missing.append("the papers folder is missing or a link")
    if not os.path.isdir(project):
        missing.append("the project is not there: %s" % project)
    if _repository_above(folder):
        missing.append("the folder lies in a repository")
    missing += ["the mod %s could approve a refused call; switch it off with /plugin" % m for m in find_mods()]
    return missing


def waiting(project):
    """The decisions that wait on the CEO's page, one text each, or None when the page or its part is not there."""
    try:
        text = _read_text(os.path.join(project, "board", "BOARD.md"))
    except (OSError, ValueError):
        return None
    part = re.search(r"^##[ \t]+Decisions waiting[^\n]*\n(.*?)(?=^#{1,2}[ \t]|\Z)", text, re.M | re.S | re.I)
    if not part:
        return None
    found = []
    for line in part.group(1).splitlines():
        bullet = re.match(r"\s*(?:[-*+]|\d+[.)])\s+(.*)", line)
        if bullet and re.search(r"\bCEO-\d+\b", bullet.group(1)):
            words = bullet.group(1).replace("**", "").strip()
            found.append(words if len(words) <= 300 else words[:297] + "...")
    return found


def start_text(folder, project):
    """(the first line, the rest)"""
    missing = what_is_missing(folder, project)
    if missing:
        return ("%s Missing: %s." % (NOT_TIED, "; ".join(missing)),
                "Say that line first, word for word, and hold no meeting here. The CEO can write the folder again with "
                "`atrio_meeting.py open`.")
    asks = waiting(project)
    if asks is None:
        page = "The CEO's page (board/BOARD.md) or its part \"Decisions waiting\" is not there: say that you cannot " \
               "see what waits."
    elif asks:
        page = "These decisions wait on the CEO's page (board/BOARD.md). Name them now; none can be closed here:\n" \
               + "\n".join("- " + a for a in asks[:20])
        if len(asks) > 20:
            page += "\n- and %d more" % (len(asks) - 20)
    else:
        page = "No decision waits on the CEO's page (board/BOARD.md)."
    return TIED, "\n".join((
        "Say that line first, word for word.",
        "The project: %s. The papers: %s." % (project, os.path.join(folder, PAPERS)),
        "Then try one Write of a new file, %s. It must be refused. If it is not, say that this is no meeting, and stop."
        % os.path.join(project, PROBE),
        page))


def start(args, raw, out):
    """The SessionStart hook. It always answers: what it cannot look at is no meeting."""
    try:
        folder, project = args
        hook = _load(raw.decode("utf-8"))
        if hook.get("agent_id"):
            return 0  # the reader for gaps after a compaction of its own
        first, rest = start_text(os.path.realpath(_plain(folder)), os.path.realpath(_plain(project)))
    except Exception as exc:
        first = "%s The check could not look (%s)." % (NOT_TIED, type(exc).__name__)
        rest = "Say that line first, word for word, and hold no meeting here."
    out.write(json.dumps({"systemMessage": first, "hookSpecificOutput": {
        "hookEventName": "SessionStart", "additionalContext": first + "\n" + rest}}) + "\n")
    return 0


def main(argv):
    if argv[:1] == ["guard"]:
        return guard(argv[1:], sys.stdin.buffer.read(), sys.stdout)
    if argv[:1] == ["start"]:
        return start(argv[1:], sys.stdin.buffer.read(), sys.stdout)
    parser = argparse.ArgumentParser(prog="atrio_meeting.py", description="Write the folder of a project's meetings.")
    parser.add_argument("command", choices=("open",))
    parser.add_argument("project")
    parser.add_argument("--folder", help="where; default: ~/atrio-meetings/<the project's name>")
    given = parser.parse_args(argv)
    try:
        folder = open_folder(given.project, given.folder)
    except (Refuse, OSError) as exc:
        sys.stderr.write("atrio_meeting: %s\n" % exc)
        return 1
    print("The meeting's folder is written: %s" % folder)
    print("Open it as a window of its own, and trust the folder the first time. The first line there must be: %s" % TIED)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
