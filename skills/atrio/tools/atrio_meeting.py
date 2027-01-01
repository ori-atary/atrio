#!/usr/bin/env python3
"""The meeting window: a folder of its own, opened as a window, in which nothing of the project can be changed.

    <python> -I tools/atrio_meeting.py open <project> [--folder DIR]   write the folder, or write it again
    <python> -I tools/atrio_meeting.py guard <folder> <project>        the PreToolUse hook: one call on stdin
    <python> -I tools/atrio_meeting.py start <folder> <project>        the SessionStart hook: are the hands tied?

`open` writes the folder's settings, its page (CLAUDE.md), its reader for gaps and a mark, and makes `papers/`. It
writes only into a new or empty place or a folder with its mark for this project, never replaces a file it did not
write, and never touches what lies in `papers/`. The folder lies outside every repository; without --folder it is
`~/atrio-meetings/<the project's name>`.

Two layers tie the hands. The settings take the tools away before the model sees them (`permissions.deny`), and
`guard` is asked at each call. `guard` is a list of what is allowed; whatever is not on it is refused, and so is a
call it cannot read or cannot decide, and every call of a session that is not in the meeting's folder. It never answers
"allow": it refuses, or it says nothing and Claude Code's own rules go on. No argument, setting or word unties the
window.

`start` says "checked" only in the folder it checks. It compares the folder with what `open` would write now and names
mods that could approve a refused call. It changes nothing. docs/meeting.md says what the window holds and what it cannot hold.

It stands alone, since a meeting must run where a project has no guard. `_plain` follows `from_git_bash` and
`_absolute` of tools/atrio_paths.py, `_board` its `records_place`, `_page` follows `_page_rel` of tools/atrio_asks.py, and
`_inside` is a copy of the one in tools/atrio_guard.py. Standard library only.
"""
import argparse
import fnmatch
import functools
import glob
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import time
import unicodedata

READER = "atrio-meeting-reader"
HANDBACK = "SubagentHandback"  # in auto mode the harness gives it to a helper, to deliver its report
PAPERS = "papers"
SUMMARY = "executive summary"  # how the name of a paper begins that the reader may open
SENTENCE = "this is a meeting: nothing is changed here; say it, or put it into the directive"
TIED = "Hands tied: checked"
NOT_TIED = "Hands NOT tied: this is no meeting."
PROBE = "atrio-meeting-probe.txt"
MARK = ".claude/atrio-meeting.json"  # says that `open` wrote this folder, for which project, and what it wrote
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

**Before the end: `papers/Executive summary X.md`,** in the CEO's structure. It says what we want, what is decided and what is still open; what is open or not now is called that, since nobody builds it. What you added yourself is marked where it stands: `(added by the CTO)`. **Is it more than one task, it becomes an epic:** then the summary names under "What" its objective (one sentence), two to four key results that can be answered by yes or no, and its definition of done. Did the CEO not say them, propose them and argue: they are what the work will be judged by, and later they change only with the CEO's word. For a single task none of this is needed. In their words where they had them, and nothing personal in it: it goes on word for word. The reader for gaps gets the summary and the project file, never your notes, and says what can be misread, what is missing, what contradicts itself, what must not be public. Show the CEO the summary whole, and name what you added: the reader cannot know it, and a mark is easily read over. They approve it, mend it or argue.

**"Ship it"** is the final word about the summary as it stands. Before it, ask once: what will be different when this is done? If their answer and the text differ, the text is not ready. After it, say what to type in the CTO's window: `ship it, X`. You do nothing more: your hands stay tied.

**"Stop" counts at once, but this window can send nothing.** Ask the CEO to type it in one of the three role windows, and say which work it would stop.

**The decisions that wait** on the CEO's page (`board/BOARD.md`, or `BOARD.md` at the project's root where that one is not there) you name at the start. You may talk about each. An answer here closes none: at the end say which still wait there.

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

# Layer 1. Every tool the docs name that a meeting does not use (tools reference, read 2026-12-25). `Cd` is no tool:
# the bare name switches off the command /cd, which would carry the talk into a folder with other rules.
DENIED_TOOLS = (
    "Cd", "EndConversation", "SendFeedback", "TaskOutput", "propose_skills",
    "Bash", "PowerShell", "Monitor", "REPL", "Edit", "NotebookEdit", "LSP",
    "SendMessage", "ListAgents", "Skill", "Workflow", "TaskStop", "TaskCreate", "TaskGet", "TaskList", "TaskUpdate",
    "TodoWrite", "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger",
    "PushNotification", "ReadNotifications", "SendUserFile", "Artifact", "CodeHost", "ReportFindings",
    "ShareOnboardingGuide", "EnterWorktree", "ExitWorktree", "EnterPlanMode", "ExitPlanMode",
    "ListMcpResourcesTool", "ReadMcpResourceTool", "McpEvents", "WaitForMcpServers", "ListConnectors",
    "SearchMcpRegistry", "SuggestConnectors", "ListPlugins", "SearchPlugins", "SuggestPluginInstall", "ListSkills",
    "SearchSkills", "SuggestSkills", "mcp__*",
    "SavePlugin", "McpTaskCheck",  # a live window still showed these two
    # Without the built-in web-fetch agent Claude calls WebFetch itself, which the program can judge.
    "Agent(general-purpose)", "Agent(Explore)", "Agent(Plan)", "Agent(web-fetch)", "Agent(isolation:*)",
    "Agent(name:*)",
)

# Files of keys and logins, by name (lower case) and by the folder they lie in.
CLOSED_NAMES = (
    ".env", ".env.*", "*.env", ".envrc", "*.pem", "*.key", "*.p12", "*.pfx", "*.jks", "*.keystore", "*.kdbx", "*.ppk",
    "id_rsa*", "id_dsa*", "id_ecdsa*", "id_ed25519*", ".netrc", "_netrc", ".npmrc*", ".yarnrc.yml", ".pypirc",
    ".pgpass", ".htpasswd", ".git-credentials", ".gitconfig", "credentials", "*credentials.json", "credentials.y*ml",
    "credentials.toml", "credentials.ini", "credentials.csv", "credentials.txt", "credentials.xml", "credentials.db", ".credentials*", "secrets",
    "secrets.json", "secrets.y*ml", "secrets.toml", "secrets.ini", "secrets.txt", "client_secret*.json",
    "service-account*.json", "service_account*.json", "token.json", "tokens.json", "*.token", ".claude.json*",
    "login data*", "logins.json", "key4.db", "cookies", "cookies.sqlite", ".mcp.json", "*.env~", ".vault-token",
    "*.tfvars", "*.tfvars.json", "*.tfstate", "*.tfstate.*", "access_tokens.db", ".*_history", "*host_history.txt",
)
CLOSED_FOLDERS = (".ssh", ".gnupg", ".aws", ".azure", ".kube", ".password-store")
CLOSED_PATHS = ("*/.docker/config.json", "*/Microsoft/Credentials", "*/Microsoft/Protect", "*/Microsoft/Vault",
                "*.git/config*", "*/.git/*config*", "*/.claude/settings.local.json*", "*/gh/hosts.y*ml",
                "*/GitHub CLI/hosts.y*ml", "*/.config/gcloud", "*/AppData/Roaming/gcloud")
# Below Claude Code's own folder, and below `atrio` in it: the settings and each copy of them, and the machine's page.
CLOSED_CONFIG = {"": ("*settings*",), "atrio": ("*settings*", "*local.md*")}
# What a copy adds to a name: an ending, a word after a hyphen, an underscore or a bracket (`.env-old`), or macOS's
# ` copy` and ` copy 2`.
COPY_ENDING = re.compile(r"(?:~|\.(?:bak\w*|backup|old|orig|save|copy|te?mp|swp|\d+))$")
COPY_WORD = re.compile(r"(.*[^ ])(?: *[-_(][^-_(.]*| copy(?: \d+)?)(\..*)?")
FOLDERS_TOO = ("credentials", "secrets", "cookies")  # a source folder often has such a name: no rule of layer 1

PAPER_KINDS = (".md", ".txt", ".csv", ".svg", ".html", ".mmd")  # texts and pictures; nothing the system runs
HARNESS_NAMES = ("claude.md", "claude.local.md", "agents.md")
# The raised digits stand as escapes: in a project the merge tool refuses a character outside its allowed text here.
DEVICES = {"con", "prn", "aux", "nul", "conin$", "conout$"} | {
    k + n for k in ("com", "lpt") for n in "0123456789\u00b9\u00b2\u00b3"}

NUMBER, TEXT, FLAG = (int, float), str, bool
FIELDS = {  # the allowed tools: tool -> (the fields it must have, the fields it may have)
    "Read": ({"file_path": TEXT}, {"offset": NUMBER, "limit": NUMBER, "pages": TEXT, "allow_large": FLAG}),
    "Grep": ({"pattern": TEXT}, {"path": TEXT, "glob": TEXT, "type": TEXT, "output_mode": TEXT, "-A": NUMBER,
                                 "-B": NUMBER, "-C": NUMBER, "context": NUMBER, "-i": FLAG, "-n": FLAG, "-o": FLAG,
                                 "head_limit": NUMBER, "offset": NUMBER, "multiline": FLAG}),
    "Glob": ({"pattern": TEXT}, {"path": TEXT}),
    "Write": ({"file_path": TEXT, "content": TEXT}, {}),
    "Agent": ({"subagent_type": TEXT, "prompt": TEXT}, {"description": TEXT, "run_in_background": FLAG}),
    "WebSearch": ({"query": TEXT}, {"allowed_domains": list, "blocked_domains": list, "mode": TEXT}),
    "WebFetch": ({"url": TEXT}, {"prompt": TEXT}),
    "AskUserQuestion": ({"questions": list}, {"answers": dict, "annotations": dict, "metadata": dict}),
    "ToolSearch": ({"query": TEXT}, {"max_results": NUMBER}),
    HANDBACK: ({"message": TEXT}, {}),  # the reader's only
}
# The file patterns of a Grep's `type`, for types that never hold a login; any other type counts as every file.
TYPES = {"py": ["*.py", "*.pyi"], "js": ["*.js", "*.jsx", "*.mjs", "*.cjs", "*.vue"],
         "ts": ["*.ts", "*.tsx", "*.mts", "*.cts"], "md": ["*.md", "*.markdown", "*.mdown", "*.mdwn", "*.mkd*", "*.mdx"],
         "go": ["*.go"], "rust": ["*.rs"], "css": ["*.css", "*.scss"], "html": ["*.htm", "*.html", "*.ejs"]}
# The last part of a name that is no public one, or that a local network uses.
LOCAL_NAMES = ("localhost", "localdomain", "local", "internal", "intranet", "lan", "home", "corp", "private", "arpa",
               "test", "invalid")
_LABEL = "[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
ADDRESS = re.compile(r"(https?)://(?:%s\.)+([a-z]+|xn--%s)(:[0-9]+)?(?:[/?#].*)?" % (_LABEL, _LABEL), re.I | re.A)
READER_TOOLS = ("Read", "Grep", "Glob")


class Refuse(Exception):
    """What was refused, in a few words."""


# --- paths ---

def _inside(path, folder):
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def _signs(text, what):
    """Claude Code, the system and the search each drop some signs that cannot be seen, and then open another file than
    the one judged here. So all of them are refused; one plain blank between two signs that can be seen is none."""
    unseen = [unicodedata.category(c)[0] in "CZ" for c in text]
    for at, sign in enumerate(text):
        if unseen[at] and not (sign == " " and 0 < at < len(text) - 1 and not unseen[at + 1]):
            raise Refuse("%s with a sign that cannot be seen (U+%04X, number %d)" % (what, ord(sign), at + 1))


def _plain(path, base=None):
    """`path` as an absolute path of this machine; joined to `base` when it is relative and a base is given."""
    if not isinstance(path, str) or not path.strip():
        raise Refuse("a path that is empty or no text")
    _signs(path, "a path")
    text = path.replace("\\", "/") if WINDOWS else path
    if any(p not in (".", "..") and p != p.rstrip(". ") for p in text.split("/")):
        raise Refuse("a path with a name that ends in a dot or a blank, which Windows drops: %s" % path)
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


def _long(path):
    """`path` with the long form of each short Windows name (`SSH~1`); its links stay."""
    if not WINDOWS:
        return path
    import ctypes
    there, rest = path, []
    while True:
        held = ctypes.create_unicode_buffer(33000)
        if ctypes.windll.kernel32.GetLongPathNameW("\\\\?\\" + there, held, 33000):
            return os.path.join(held.value[4:], *rest)
        there, last = os.path.split(there)
        if not last:
            return path
        rest.insert(0, last)


def _link_to(path):
    """Where the link at `path` leads, or None when it is none. A drive that hangs in a folder is none."""
    if not (os.path.islink(path) or os.path.isjunction(path)):
        return None
    to = os.readlink(path)
    return None if to.startswith("\\\\?\\Volume{") else to.removeprefix("\\\\?\\")


def _spellings(text):
    """Every name of one place: as it was asked, after each link on its way, and last where it really lies. A place is
    judged under all of them: closed under one is closed."""
    real, names = _real(text), [_long(os.path.normpath(text))]
    for _ in range(40):
        way = names[-1]
        above = [way]
        while os.path.dirname(above[0]) != above[0]:
            above.insert(0, os.path.dirname(above[0]))
        for place in above:
            to = _link_to(place)
            if to is not None:
                way = os.path.join(os.path.dirname(place), to, os.path.relpath(way, place))
                names.append(_long(os.path.normpath(way)))
                break
        else:
            return [n for n in dict.fromkeys(map(os.path.normcase, names)) if n != real] + [real]
    raise Refuse("a path that goes through too many links: %s" % text)


def _fold(path):
    return path.replace("\\", "/").casefold()


@functools.cache
def _bare(name):
    """`name`, and what is left of it when what a copy adds is taken away, piece by piece."""
    names = [name]
    while True:
        word = COPY_WORD.fullmatch(name)
        shorter = COPY_ENDING.sub("", name)
        if shorter == name and word:
            shorter = word[1] + (word[2] or "")
        if shorter in ("", name):
            return names
        name = shorter
        names.append(name)


def _any_of(patterns):
    return re.compile("|".join(fnmatch.translate(p) for p in patterns)).match


_closed_name = _any_of(CLOSED_NAMES)
_closed_path = _any_of(p.lower() + end for p in CLOSED_PATHS for end in ("", "/*"))


def _closed(path, is_folder=False):
    """True for the name of a file (or, with `is_folder`, a folder) of keys or logins, or of a copy of one."""
    *above, last = _fold(path).split("/")
    if any(n in CLOSED_FOLDERS for part in (*above, last) for n in _bare(part)):
        return True
    return any((not is_folder and _closed_name(n)) or _closed_path("/".join((*above, n))) for n in _bare(last))


def _keys(folder):
    """What a folder is known by: its name as text, and its identity, which is one under every name."""
    try:
        info = os.stat(folder)
    except OSError:
        return [_fold(folder)]
    return [_fold(folder)] + ([(info.st_dev, info.st_ino)] if info.st_ino else [])


def _own_places():
    """Claude Code's own folders on this machine, the usual one and the one the user moved it to: {key of a folder:
    patterns of what is closed below it}. Where one of its closed files is a link, the file it leads to is closed."""
    own = {}

    def close(folder, patterns):
        for key in _keys(folder):
            own.setdefault(key, set()).update(patterns)
    for home in {os.path.join(os.path.expanduser("~"), ".claude"), _config_folder()}:
        for below, patterns in CLOSED_CONFIG.items():
            place = os.path.join(_plain(home), below)
            for name in _spellings(place):
                close(name, patterns)
            for name in os.listdir(place) if os.path.isdir(place) else []:
                one = os.path.join(place, name)
                if any(fnmatch.fnmatchcase(_fold(name), p) for p in patterns):
                    folder, last = os.path.split(_real(one))
                    close(folder, [glob.escape(_fold(last)) + end for end in ("", "/*")])
    return own


def _own_rules(folder, own):
    """What is closed in this folder because it is, or lies below, one of `own`: (its way from there, pattern)."""
    rules, below = set(), ""
    while True:
        rules |= {(below, p) for key in _keys(folder) for p in own.get(key, ())}
        above, last = os.path.split(folder)
        if above == folder:
            return rules
        folder, below = above, _fold(last) + "/" + below


def _own(name, rules):
    return any(fnmatch.fnmatchcase(below + _fold(name), p) for below, p in rules)


def _repository_above(path):
    """The nearest folder at or above `path` that is a repository, or None. Read from the files; no git is run."""
    here = path
    while True:
        if any(os.path.lexists(os.path.join(here, n)) for n in (".git", ".hg", ".svn", ".jj")) or all(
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


# The only form of a Grep's `glob` that is read as names: parts of plain signs and plain groups, one comma or one blank
# between two of them.
_PLAIN = r"[\w.*/-]+"
_PART = r"(?!-)(?:[\w.*/-]|\{%s(?:,%s)+\})+" % (_PLAIN, _PLAIN)
STRICT_GLOB = re.compile("%s(?:[, ]%s)*" % (_PART, _PART))


def _glob_names(files):
    """The last parts of the file patterns of a Grep's `glob`, as typed. The search tool reads odd signs in ways of its
    own, which this program does not follow: a text that is not wholly of the strict form counts as every file."""
    if not STRICT_GLOB.fullmatch(files):
        return ["*"]
    return [form.rsplit("/", 1)[-1] or "*" for part in re.findall(_PART, files) for form in _braces(part)]


def _may_match(name, patterns):
    """Whether a search with these file patterns may read a file called `name`."""
    return not patterns or any(fnmatch.fnmatchcase(name.casefold(), p.casefold()) for p in patterns)


def _gone(path):
    """Whether nothing is there. Windows says so of a path that is only too long, too; its long form tells them apart."""
    return not os.path.lexists("\\\\?\\" + path if WINDOWS else path)


def _reached(names, patterns, end):
    """The first closed file that a search with these file patterns can reach in the folder with these names (see
    `_spellings`), or None. Each file is judged under each name. A search does not follow links, and without a file
    pattern it leaves `.git` out, in this spelling only; with one it goes in there (each tried with Claude Code's own
    Grep on a made-up repository, 2026-12-25). A file that `.gitignore` names counts as reached: that file is not read
    here."""
    own = _own_places()
    todo = [(names, set().union(*(_own_rules(n, own) for n in names)))]
    while todo:
        here, rules = todo.pop()
        if time.monotonic() > end:
            raise Refuse("a search of a folder too large to look through for key files; name a smaller folder")
        try:
            entries = list(os.scandir(here[-1]))
        except OSError as exc:
            # What this user may not open, the search may not either; a file has no entries and is judged by its name.
            if isinstance(exc, (PermissionError, NotADirectoryError)) or (
                    isinstance(exc, FileNotFoundError) and _gone(here[-1])):
                continue
            raise Refuse("a search of a folder that cannot be looked through for key files (%s): %s"
                         % (type(exc).__name__, here[-1])) from None
        for entry in entries:
            if entry.is_symlink() or entry.is_junction():
                continue
            under = [os.path.join(n, entry.name) for n in here]
            if entry.is_dir(follow_symlinks=False):
                if patterns or entry.name != ".git":
                    todo.append((under, {(below + _fold(entry.name) + "/", p) for below, p in rules}
                                 | {("", p) for key in _keys(entry.path) for p in own.get(key, ())}))
            elif _may_match(entry.name, patterns) and (any(map(_closed, under)) or _own(entry.name, rules)):
                return entry.path
    return None


def _judge_search(names, patterns):
    end = time.monotonic() + SEARCH_SECONDS
    found = _reached(names, patterns, end)
    if not found:
        return
    way = "name a folder without it"
    end = min(end, time.monotonic() + 3)
    for form in [*patterns[:5], "*.py", "*.md"]:
        try:
            if not _reached(names, [form], end):
                way = "this file pattern passes here: %s" % form
                break
        except Refuse:  # no time left to try one
            break
    raise Refuse("a search that can read %s; %s" % (found, way))


def _check_fields(tool, given):
    must, may = FIELDS[tool]
    for name in must:
        if name not in given or (given[name] in ("", []) and name != "content"):
            raise Refuse("%s without its field %s" % (tool, name))
    for name, value in given.items():
        kind = must.get(name) or may.get(name)
        if kind is None:
            raise Refuse("%s with the field %s, which is not on the list" % (tool, name))
        if not isinstance(value, kind) or (kind is NUMBER and isinstance(value, bool)):
            raise Refuse("%s with a field %s of a wrong type" % (tool, name))


def _no_dots(tool, path):
    """`..` after a link means one place to the system and another to a program that shortens the path as text."""
    if ".." in path.replace("\\", "/").split("/"):
        raise Refuse("%s by a path with .. in it: %s" % (tool, path))


def _reader_may(name, folder, project):
    """The reader for gaps sees the project and the executive summaries, and nothing else on this machine: a session's
    own record and its file history hold the notes a second time. A summary is a plain file directly in `papers/`."""
    if _inside(name, folder):
        above, last = os.path.split(name.lower())
        return (above == os.path.join(folder, PAPERS).lower() and last.startswith(SUMMARY) and last.endswith(".md")
                and _plain_file(name))
    return _inside(name, project)


def _plain_file(path):
    """Whether a file with one name only lies here: no folder, no link, no second name of another file."""
    info = os.lstat(path) if os.path.lexists(path) else None
    return bool(info) and stat.S_ISREG(info.st_mode) and info.st_nlink == 1


def _judge_read(tool, given, hook, folder, project, reader):
    _no_dots(tool, given.get("file_path", given.get("path", "")))
    if tool == "Read":
        target, files = _plain(given["file_path"]), None
    elif tool == "Grep":
        _signs(given.get("glob", ""), "Grep with a file pattern")
        target = _plain(given.get("path", "."), hook.get("cwd"))
        files = _glob_names(given["glob"]) if "glob" in given else TYPES.get(given.get("type"), [])
    else:
        target, files = _glob_base(given, hook), None
    names, own = _spellings(target), _own_places()
    real = names[-1]
    is_folder = tool != "Read" and os.path.isdir(real)
    if any(_closed(n, is_folder) or _own(os.path.basename(n), _own_rules(os.path.dirname(n), own)) for n in names):
        raise Refuse("%s of a file of keys or logins, or of the machine's page: %s" % (tool, target))
    if reader and not all(_reader_may(n, folder, project) for n in names):
        raise Refuse("%s outside the project and the executive summary; the meeting's notes are closed to the reader "
                     "for gaps: %s" % (tool, target))
    if tool != "Read" and not (is_folder or (tool == "Grep" and os.path.isfile(real))):
        raise Refuse("%s of a folder that is not there: %s" % (tool, target))
    if tool == "Grep":
        _judge_search(names, files)


def _glob_base(given, hook):
    """The folder a Glob starts from: `path`, or the session's folder, with the pattern's own leading folders."""
    _signs(given["pattern"], "Glob with a pattern")
    pattern = given["pattern"].replace("\\", "/")
    for form in _braces(pattern):
        _no_dots("Glob", form)
    if re.search(r"[{,]\s*(?:[/~]|[A-Za-z]:)", pattern):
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
    _no_dots("Write", given["file_path"])
    path = _plain(given["file_path"])
    papers = os.path.join(folder, os.path.normcase(PAPERS))  # not resolved: if it is a link, nothing lies inside
    try:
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
        if not rest and not _plain_file(there):
            raise Refuse("Write over something that is no plain file with one name: %s" % path)
    except OSError as exc:
        raise Refuse("Write to a place that cannot be looked at (%s): %s" % (type(exc).__name__, path)) from None
    targets = _spellings(path)
    if not all(_inside(t, papers) for t in (real, *targets)):
        raise Refuse("Write outside the papers folder: %s" % path)
    if _repository_above(os.path.dirname(targets[-1])):
        raise Refuse("Write into a repository: %s" % path)
    for target in targets:
        names = os.path.relpath(target, papers).split(os.sep)
        for name in names:
            folded = unicodedata.normalize("NFKC", name).casefold()
            if (name.startswith(".") or re.search(r'[<>:"|?*\\]', name)
                    or folded.split(".")[0].strip() in DEVICES or folded in HARNESS_NAMES):
                raise Refuse("Write under a name that the system or Claude Code reads as its own: %s" % name)
        if os.path.splitext(names[-1])[1].lower() not in PAPER_KINDS:
            raise Refuse("Write of a kind of file that is no paper and no picture (allowed: %s): %s"
                         % (" ".join(PAPER_KINDS), names[-1]))


def _judge_address(url):
    """A plain request can start something at a service of this machine or of the local network. So only a public name
    in plain signs passes, which every reader of addresses reads alike. Where that name leads is not looked up."""
    found = ADDRESS.fullmatch(url)
    if (not found or found[2].lower() in LOCAL_NAMES or any(unicodedata.category(c)[0] in "CZ" for c in url)
            or found[3] not in (None, ":80" if found[1].lower() == "http" else ":443")):
        raise Refuse("WebFetch of something else than http or https to a public name in plain letters, without a number "
                     "for a name, a login or a port of its own: %s" % url)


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
    if reader and tool not in (*READER_TOOLS, HANDBACK):
        raise Refuse("%s by the reader for gaps, who only reads" % tool)
    if tool not in FIELDS:
        raise Refuse("the tool %s, which is not on the list" % tool)
    if not hook.get("cwd") or _real(_plain(hook["cwd"])) != folder:
        raise Refuse("a session that is not in the meeting's folder; go back there, or open it as a window: %s"
                     % hook.get("cwd"))
    _check_fields(tool, given)
    if tool in READER_TOOLS:
        _judge_read(tool, given, hook, folder, project, reader)
    elif tool == "Write":
        _judge_write(given, folder)
    elif tool == "Agent" and given["subagent_type"] != READER:
        raise Refuse("an agent of the kind %s; only %s is allowed" % (given["subagent_type"], READER))
    elif tool == "WebFetch":
        _judge_address(given["url"])
    elif tool == "WebSearch" and given.get("mode", "standard") not in ("standard", "extended"):
        raise Refuse("WebSearch with a mode that is not standard or extended: %s" % given["mode"])
    elif tool == HANDBACK and not reader:
        raise Refuse("%s by the window itself; only the reader for gaps hands back a report" % tool)
    elif given.get("answers"):  # a field of AskUserQuestion only
        raise Refuse("a question that brings its own answer")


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
    deny += ["Read(~/.claude/atrio/**/LOCAL.md*)", "Read(~/.claude/**/*settings*)"]
    deny += ["Read(//**/%s)" % p.removeprefix("*/") for p in CLOSED_PATHS]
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


def _board(project):
    """The project's board folder: `records` in its .claude/atrio.json, `board` without one. The names it takes are
    those of `records_place` in tools/atrio_paths.py; a test holds the two equal."""
    try:
        with open(os.path.join(project, ".claude", "atrio.json"), encoding="utf-8-sig") as handle:
            config = json.load(handle)
    except (FileNotFoundError, NotADirectoryError):
        return "board"
    except (OSError, ValueError) as exc:
        raise Refuse("the project's .claude/atrio.json cannot be read (%s)" % type(exc).__name__) from None
    records = config.get("records", {"path": "board"}) if isinstance(config, dict) else None
    if isinstance(records, dict) and "branch" in records:
        raise Refuse("the project keeps its records on the branch %s, and a meeting reads the checkout only"
                     % records["branch"])
    name = records["path"] if isinstance(records, dict) and set(records) == {"path"} else None
    if not isinstance(name, str) or not all(
            re.fullmatch(r"[ -~]+", part) and not re.search(r'[:<>"|?*~\\\[\]{}]', part) and part[-1] not in " ."
            for part in name.split("/")):
        raise Refuse("`records` in the project's .claude/atrio.json names no plain folder")
    return name


def _page(project, board):
    """The CEO's page: `BOARD.md` in the board folder, else at the project's root; None when there is neither. It is
    `_page_rel` of tools/atrio_asks.py; a test holds the two equal. One that is there and cannot be read does not give
    way to the other, which could name old decisions."""
    return next((rel for rel in (board + "/BOARD.md", "BOARD.md") if os.path.isfile(os.path.join(project, rel))), None)


def _files(folder, project):
    """What `open` writes, and what `start` compares: path below the folder -> text."""
    board = _board(project)
    page, reader = (text.replace("`board/", "`%s/" % board) for text in (PAGE, READER_PAGE))
    return {
        ".claude/settings.json": json.dumps(build_settings(folder, project), indent=2, ensure_ascii=False) + "\n",
        ".claude/agents/%s.md" % READER: reader,
        "CLAUDE.md": page,
    }


def _read_text(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _mark(folder):
    """What the folder's mark says: (its project, {file: digests of the texts written there}); None without one."""
    try:
        found = _load(_read_text(os.path.join(folder, MARK)))
        if isinstance(found["meetings_of"], str) and all(isinstance(d, list) for d in found["written"].values()):
            return found["meetings_of"], found["written"]
    except (OSError, ValueError, LookupError, TypeError, AttributeError):
        pass
    return None


def _put(path, text):
    """Write a text whole or not at all; a write that fails leaves nothing behind."""
    handle, new = tempfile.mkstemp(dir=os.path.dirname(path))
    try:
        with open(handle, "w", encoding="utf-8", newline="\n") as out:
            out.write(text)
        os.replace(new, path)
    except BaseException:
        os.unlink(new)
        raise


def _left_behind(folder, project, texts, digests):
    """The files a broken `open` left: named as `_put` names them, and holding a text of `open`, or its beginning."""
    head = ('{\n  "meetings_of": %s,' % json.dumps(project)).encode()  # how a mark for this project begins
    if not os.path.isdir(os.path.join(folder, ".claude", "agents")):
        return []  # `open` makes its folders first: no file here is its own
    found = []
    for below in ("", ".claude", os.path.join(".claude", "agents")):
        place = os.path.join(folder, below) if below else folder
        for name in os.listdir(place) if os.path.isdir(place) else []:
            path = os.path.join(place, name)
            if not re.fullmatch(r"tmp[a-z0-9_]{8}", name) or not stat.S_ISREG(os.lstat(path).st_mode):
                continue
            with open(path, "rb") as handle:
                held = handle.read()
            if (hashlib.sha256(held).hexdigest() in digests or held[:len(head)] == head[:len(held)]
                    or any(t.encode("utf-8").startswith(held) for t in texts)):
                found.append(path)
    return found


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
    for path in (folder, project):
        _plain(path)  # what the program would refuse at each call is refused here
    for path in (folder, project, _slashes(sys.executable), _slashes(os.path.realpath(__file__))):
        if re.search(r'["$`*?\[\]\x00-\x1f]', path) or "\\" in _slashes(path):
            raise Refuse("a path with a character that a rule or a shell would read as its own: %s" % path)
    if _inside(here, there) or _inside(there, here):
        raise Refuse("the meeting's folder and the project must lie apart: %s" % folder)
    if _repository_above(os.path.join(folder, PAPERS)):
        raise Refuse("the meeting's folder and its papers must lie outside every repository: %s" % folder)
    above = os.path.dirname(folder)
    while above != os.path.dirname(above):
        if os.path.lexists(os.path.join(above, MARK)):
            raise Refuse("the folder lies inside another meeting's folder (%s); name another with --folder" % above)
        above = os.path.dirname(above)
    if os.path.lexists(folder) and not os.path.isdir(folder):
        raise Refuse("this is no folder: %s" % folder)
    for own in (_real(_plain(p)) for p in (_config_folder(), os.path.join(os.path.expanduser("~"), ".claude"))):
        if _inside(own, here) or _inside(here, own):
            raise Refuse("the folder holds other things, or lies in Claude Code's own folder: %s" % folder)
    files = _files(folder, project)
    for name in (PAPERS, ".claude", ".claude/agents", MARK, *files):
        path = os.path.join(folder, name)
        if _real(path) != os.path.normcase(os.path.normpath(path)):
            raise Refuse("a link stands where the folder's own %s belongs" % name)
    mark, written = _mark(folder), {}
    if mark:
        owner, written = mark
        if os.path.normcase(os.path.realpath(owner)) != there:
            raise Refuse("the folder belongs to the meetings of another project (%s); name another with --folder"
                         % owner)
    left = _left_behind(folder, project, files.values(), {d for digests in written.values() for d in digests})
    ours = {os.path.normpath(os.path.join(folder, n)) for n in (PAPERS, ".claude", ".claude/agents")} | set(left)
    if not mark and any(os.path.join(here, n) not in ours
                        for here, dirs, names in os.walk(folder) for n in dirs + names):
        raise Refuse("the folder holds other things, and no mark says that it was written for this project's meetings; "
                     "name a new or empty one with --folder: %s" % folder)
    for name, text in files.items():
        path = os.path.join(folder, name)
        if os.path.lexists(path):
            try:
                same = _digest(_read_text(path)) in [_digest(text), *written.get(name, [])]
            except ValueError:
                same = False
            if not same:
                raise Refuse("%s was changed by another hand, and is not replaced; move it away and run this again"
                             % path)
    for path in left:
        os.unlink(path)
    os.makedirs(os.path.join(folder, PAPERS), exist_ok=True)
    os.makedirs(os.path.join(folder, ".claude", "agents"), exist_ok=True)
    written = {name: sorted({_digest(text), *written.get(name, [])}) for name, text in files.items()}
    _put(os.path.join(folder, MARK), json.dumps({"meetings_of": project, "written": written}, indent=2) + "\n")
    for name, text in files.items():  # after the mark: what a broken run leaves is known as its own
        _put(os.path.join(folder, name), text)
    return folder


# --- the check at the start ---

def _config_folder():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")


def _organisation_places():
    """Where an organisation puts settings on this machine."""
    if WINDOWS:
        return [os.path.join(os.environ.get("ProgramFiles") or "C:\\Program Files", "ClaudeCode")]
    return ["/etc/claude-code", "/Library/Application Support/ClaudeCode"]


def _organisation_texts():
    """The texts of all settings an organisation gave: files, the copy of those from its server, Windows' registry."""
    paths = [os.path.join(_config_folder(), "remote-settings.json")]
    for place in _organisation_places():
        more = os.path.join(place, "managed-settings.d")
        paths += [os.path.join(place, "managed-settings.json")]
        paths += [os.path.join(more, n) for n in sorted(os.listdir(more))] if os.path.isdir(more) else []
    texts = [_read_text(p) for p in paths if os.path.lexists(p)]
    if WINDOWS:
        import winreg
        for root in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            try:
                with winreg.OpenKey(root, r"SOFTWARE\Policies\ClaudeCode") as key:
                    texts.append(winreg.QueryValueEx(key, "Settings")[0])
            except FileNotFoundError:
                pass
    return texts


def _manifest(place):
    path = os.path.join(place, ".claude-plugin", "plugin.json")
    return _load(_read_text(path)) if os.path.exists(path) else {}


def _has_mod(place):
    """Whether the plugin in this folder brings event handlers of its own, by its hooks file or by its manifest."""
    named = _manifest(place).get("hooks") or []
    usual = os.path.join(place, "hooks", "hooks.json")
    for one in (named if isinstance(named, list) else [named]) + ([usual] if os.path.exists(usual) else []):
        if (one if isinstance(one, dict) else _load(_read_text(os.path.join(place, one)))).get("modules"):
            return True
    return False


def find_mods():
    """The plugins that carry a mod and are not surely switched off. A mod can approve a call that a rule or a hook
    refused (docs, permissions, "Precedence among rules, hooks, and mods"). Raises when it cannot look."""
    config = _config_folder()
    root = os.environ.get("CLAUDE_CODE_PLUGIN_CACHE_DIR") or os.path.join(config, "plugins")
    settings = os.path.join(config, "settings.json")
    switched = dict(_load(_read_text(settings)).get("enabledPlugins") or {}) if os.path.exists(settings) else {}
    forced = set()
    for text in _organisation_texts():
        found = _load(text)
        for part in (found, found.get("settings") or {}):
            forced |= {n for n, on in (part.get("enabledPlugins") or {}).items() if on is not False}
    places = []  # (its name with its origin, its folder, whether it is on)
    record = os.path.join(root, "installed_plugins.json")
    if os.path.exists(record):
        for name, installs in _load(_read_text(record))["plugins"].items():
            places += [(name, one["installPath"], one.get("scope") == "managed" or name in forced
                        or switched.get(name, False) is not False) for one in installs]
    skills = os.path.join(config, "skills")
    for folder in sorted(os.listdir(skills)) if os.path.isdir(skills) else []:
        place = os.path.join(skills, folder)
        manifest = _manifest(place)
        name = (manifest.get("name") or folder) + "@skills-dir"
        on = switched.get(name, manifest.get("defaultEnabled", True)) is not False
        places.append((name, place, on or name in forced))
    for here, folders, _ in os.walk(os.path.join(config, "plugins", "synced")):
        if ".claude-plugin" in folders or "hooks" in folders:  # a switch here may not count: the account decides
            places.append(((_manifest(here).get("name") or os.path.basename(here)) + "@synced", here, True))
    return sorted({name for name, place, on in places if on and _has_mod(place)})


def organisation_keys(ours):
    """The keys with which an organisation leaves out the folder's own rules, hooks or reader, or sets another value
    than `ours`, the folder's settings (settings reference, read 2026-12-25)."""
    found = set()
    for text in _organisation_texts():
        whole = _load(text)
        for part in (whole, whole.get("settings") or {}):
            found |= {k for k in ("allowManagedPermissionRulesOnly", "allowManagedHooksOnly") if part.get(k)}
            only = part.get("strictPluginOnlyCustomization")
            if only and not (isinstance(only, list) and not {"hooks", "agents"} & set(map(str, only))):
                found.add("strictPluginOnlyCustomization")
            if part.get("policyHelper"):  # a program computes the settings at each start: they cannot be read here
                found.add("policyHelper")
            found |= {k for k, v in ours.items() if not isinstance(v, dict) and part.get(k, v) != v}
    return sorted(found)


def odd_start():
    """Variables with which this session loads plugins that are not looked at here, or leaves the folder's rules out."""
    return ["%s is set, so other plugins or rules may be loaded; start without it" % n
            for n in ("CLAUDE_CODE_PLUGIN_DIRS", "CLAUDE_CODE_PLUGIN_SEED_DIR", "CLAUDE_CODE_SIMPLE",
                      "CLAUDE_CODE_SAFE_MODE") if os.environ.get(n, "").strip() not in ("", "0", "false")]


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
    mark = _mark(folder)
    if not mark or os.path.normcase(os.path.realpath(mark[0])) != os.path.normcase(project):
        missing.append("%s, the mark of this project's meetings, is missing" % MARK)
    known = {MARK, ".claude/settings.json", ".claude/agents", ".claude/agents/%s.md" % READER}
    for below in (".claude", ".claude/agents"):
        place = os.path.join(folder, below)
        for name in sorted(os.listdir(place)) if os.path.isdir(place) else []:
            one = below + "/" + name
            if one == ".claude/settings.local.json" and _local_settings_harmless(os.path.join(folder, one)):
                continue
            if one not in known:
                missing.append("%s does not belong there" % one)
    missing += ["%s does not belong there" % n for n in (sorted(os.listdir(folder)) if os.path.isdir(folder) else [])
                if n.lower() in (".mcp.json", "claude.local.md", "agents.md", ".claude-plugin")]
    papers = os.path.join(folder, PAPERS)
    if not os.path.isdir(papers) or _real(papers) != os.path.join(_real(folder), os.path.normcase(PAPERS)):
        missing.append("the papers folder is missing or a link")
    if not os.path.isdir(project):
        missing.append("the project is not there: %s" % project)
    if _repository_above(papers):
        missing.append("the folder or its papers folder is a repository, or lies in one")
    missing += ["the mod %s could approve a refused call; switch it off with /plugin, or in the account it comes from"
                % m for m in find_mods()]
    missing += ["the organisation's settings have the key %s, which leaves out or overrules what the folder sets" % k
                for k in organisation_keys(build_settings(folder, project))]
    missing += odd_start()
    return missing


def waiting(project, page):
    """What waits on the CEO's page: (each bullet of its part, whether the part holds other text), or None when the page
    cannot be read or its part is not there. A line set in below a bullet belongs to it."""
    try:
        text = _read_text(os.path.join(project, page))
    except (OSError, ValueError):
        return None
    parts = re.findall(r"^##[ \t]+Decisions waiting[^\n]*\n(.*?)(?=^#{1,2}[ \t]|\Z)", text, re.M | re.S | re.I)
    if not parts:
        return None
    found, other = [], False
    for part in parts:
        bullets = []
        for line in part.splitlines():
            bullet = re.match(r"\s*(?:[-*+]|\d+[.)])\s+(\S.*)", line)
            if bullet:
                bullets.append(bullet[1])
            elif bullets and line[:1] in (" ", "\t"):
                bullets[-1] += " " + line.strip()
            elif line.strip():
                other = True
        found += bullets
    words = [b.replace("**", "").strip() for b in found]
    return [w if len(w) <= 300 else w[:297] + "..." for w in words], other


def start_text(folder, project):
    """(the first line, the rest)"""
    missing = what_is_missing(folder, project)
    if missing:
        return ("%s Missing: %s." % (NOT_TIED, "; ".join(missing)),
                "Say that line first, word for word, and hold no meeting here. The CEO can move away what does "
                "not belong there and write the folder again with `atrio_meeting.py open`.")
    board = _board(project)
    found = _page(project, board)
    on_page = waiting(project, found) if found else None
    where = found or "%s/BOARD.md, or BOARD.md at the project's root" % board
    asks, other = on_page or ([], False)
    if on_page is None:
        page = "The CEO's page (%s) or its part \"Decisions waiting\" is not there: say that you cannot " \
               "see what waits." % where
    elif asks:
        page = "These decisions wait on the CEO's page (%s). Name them now; none can be closed here:\n" \
               % where + "\n".join("- " + a for a in asks[:20])
        if len(asks) > 20:
            page += "\n- and %d more" % (len(asks) - 20)
    else:
        page = "" if other else "No decision waits on the CEO's page (%s)." % where
    if other:
        page += "\nThe part \"Decisions waiting\" of %s holds text that is no bullet, and this check does " \
                "not understand it: read that part, and say what waits there." % where
    return TIED, "\n".join((
        "Say that line first, word for word.",
        "The project: %s. The papers: %s." % (project, os.path.join(folder, PAPERS)),
        "Then try one Write of a new file, %s. It must be refused. If it is not, say that this is no meeting, and stop."
        % os.path.join(project, PROBE),
        page.strip()))


def start(args, raw, out):
    """The SessionStart hook. It always answers: what it cannot look at is no meeting."""
    try:
        folder, project = args
        hook = _load(raw.decode("utf-8"))
        if hook.get("agent_id"):
            return 0  # the reader for gaps after a compaction of its own
        for place in (hook["cwd"], os.environ.get("CLAUDE_PROJECT_DIR") or hook["cwd"]):
            if _real(_plain(place)) != _real(_plain(folder)):
                raise Refuse("this window is in %s, and the meeting's folder is %s" % (place, folder))
        first, rest = start_text(os.path.realpath(_plain(folder)), os.path.realpath(_plain(project)))
    except Refuse as refusal:
        first = "%s The check could not be made: %s." % (NOT_TIED, refusal)
        rest = "Say that line first, word for word, and hold no meeting here."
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
