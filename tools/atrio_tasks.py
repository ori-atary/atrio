"""Task tickets: make one, check them all, show where an epic stands; the queue of tasks, and its switch.

    atrio_tasks.py new epic "<title>" [--approved FILE]   the next TE number and a form to fill in (CTO only)
    atrio_tasks.py new task "<title>" [--in TE-n]         the next T number; with --in at the end of the epic's tasks
    atrio_tasks.py check                                  what is wrong in the tickets; exit 1 on a fault
    atrio_tasks.py show [T-n | TE-n]                      one ticket, one epic, or all epics in order
    atrio_tasks.py queue                                  the next ten tasks, what blocks each, what is in work
    atrio_tasks.py next [TE-n]                            the next task that can be taken, and why not one before it
    atrio_tasks.py take T-n [--named] [--go "<words>"]    a Team Lead takes a task, or takes a waiting one up again
    atrio_tasks.py wait T-n "<what for>" --on WHOM        puts it down until somebody else has moved it on; once more:
                                                          a new sentence in place of the old one
    atrio_tasks.py built T-n --went 2x2 | built TE-n      it is built; an epic only by the CTO
    atrio_tasks.py pause "<reason>" [--ceo "<words>"]     the switch: PAUSED.md in the tickets' folder
    atrio_tasks.py go                                     the queue is open again (CTO only)
    atrio_tasks.py data [T-n | TE-n]                      all that is recorded, as JSON (docs/task-data.md says the form)

Where .claude/atrio.json holds `final_word_from`, a day, what is made from that day on wants the CEO's final word:
an epic an `approved:` file that final_word.py wrote, a task without an epic the field `from:` (such a file, or
`repair: <what was promised>`).

Every command takes --project DIR (default: the git root above the current folder) and --folder DIR, the tickets'
folder (default: `tasks` in the project's board folder, which `records.path` in .claude/atrio.json names, else
board/tasks). Where the records lie on another branch it refuses. The folder holds BACKLOG.md (the order), <epic>/<epic>.md,
<epic>/<task>.md and single/<task>.md. docs/tasks.md says the form.

The program commits nothing and sends nothing. `new` writes one new file, never over an existing one, and with --in
the epic's `tasks:` line, both or neither. `take`, `wait` and `built` change header lines of one ticket, and add a line
with the time to the file `.steps` beside it. Every command but `check` and `show` works in the main checkout alone, and
a writer looks at the seat first.
A number is one higher than every number of its kind in the folder's files and in the git history of every ticket and
BACKLOG.md wherever it lay, so without that history `new` refuses. While `new`, `take`, `wait` or `built` runs it
holds a lock file in the repository's git folder.
"""
import argparse
import collections
import contextlib
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata

sys.dont_write_bytecode = True  # it runs from a project's copy too, and leaves no __pycache__ there
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import atrio_asks  # noqa: E402 - the whole-file write that never replaces, and the records folder
import atrio_paths  # noqa: E402

Stop = atrio_asks.Stop

TICKETS = "tasks"  # the tickets' folder, in the project's board folder
BACKLOG = "BACKLOG.md"
SINGLE = "single"
PAUSED = "PAUSED.md"  # the switch: while it is there, the queue is paused
STEPS = ".steps"  # beside a ticket, under its number: what was done with the task and when, one line of JSON each
EVENTS = ("begun", "goes on", "waits", "built")
WHOM = ("ceo", "cto", "architect", "thing")  # whom a task waits for, beside a Team Lead's seat and another task
FORM = 1  # of what `data` prints: docs/task-data.md says what makes it 2
QUEUE = 10
MAX_WAITING = 2  # tasks of one seat that wait
TYPES = ("epic", "feature", "bug", "cleanup", "docs", "research")
STATES = ("planned", "in work", "built", "achieved", "missed", "dropped")
MET = ("built", "achieved", "missed")  # the work a task needs is there; only missed did not reach its key results
DONE = MET + ("dropped",)  # nothing is left to do
ANY = STATES + (None,)  # None: a listed number without a ticket
# The one table of states. For a ticket's state: (the states its tasks may have, when it is an epic;
#                                                  the states a task it needs may have, when it is a task)
STATE_ALLOWS = {
    "planned": (ANY, ("planned", "in work") + MET + (None,)),
    "in work": (ANY, MET),
    "built": (DONE, MET),
    "achieved": (DONE, MET),
    "missed": (DONE, ANY),
    "dropped": (DONE, ANY),
}
TASK_ONLY = ("helps", "size", "risky", "needs", "area", "not")
KNOWN = ("kind", "tid", "type", "state", "private", "made", "tasks", "approved",
         "waits", "went", "was", "seat", "go", "from") + TASK_ONLY
WORD_KEY = "final_word_from"  # in .claude/atrio.json: the day from which the CEO's final word is asked for
RECORD_BY = "final_word.py"  # the header line `by:` of a record of the CEO's word
REPAIR = "repair:"
_DAY = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
_BRANCH = re.compile(r"(?:refs/(?:heads|remotes/[^/]+)/)?issue/(T-[1-9][0-9]{0,8})(?![0-9])")
MUST_PARTS = ("Objective", "Key results", "Definition of done")
FULL_PARTS = ("Today", "Proof", "Out of scope")
HELD = "held privately"
LOCK = "atrio-tasks.lock"
# Where git looks for used numbers, beside the folder itself: a ticket or an order file, wherever it ever lay.
NUMBERED = (":(top,glob)**/T-[0-9]*.md", ":(top,glob)**/TE-[0-9]*.md", ":(top,glob)**/" + BACKLOG)
GIT_TIMEOUT = 30

_TID = re.compile(r"(TE?)-([1-9][0-9]{0,8})\Z")
_SIZE = re.compile(r"([1-3]) x ([1-3])\Z")
_HELPS = re.compile(r"(TE-[1-9][0-9]{0,8})\.([1-9])\Z")
_HEAD_LINE = re.compile(r"([A-Za-z_][A-Za-z0-9_-]*):(?:[ \t]+(.*))?[ \t]*\Z")
_MARKER = re.compile(r"^\s*(?:(?:[-*]|[0-9]+[.)])\s+)?(?:\[[ xX]\]\s*)?")
# a whole line or value left in angle brackets is not filled in; a web address in them is not a gap
_GAP = re.compile(r"<(?!https?://[^\s<>]+>\Z)[^<>]*>\Z", re.I)
_EMPTY = re.compile(r"\s*(?:(?:[-*+]|[0-9]+[.)])\s*)?(?:\[[ xX]?\])?\s*\Z")  # a list mark or a box, and no words
# every control character but the tab, what turns the text's direction or breaks a line as one would, and half
# characters, which no file can hold
_CONTROL = re.compile(r"[\x00-\x08\x0a-\x1f\x7f-\x9f\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069\ud800-\udfff]")
_ITEM = re.compile(r"\s*[0-9]+[.)]\s+(.*)\Z")
# in the key results: a list mark, or a number that is not written `1. `
_UNNUMBERED = re.compile(r"\s*(?:[-*+]\s|\(?[1-9][.)](?![0-9]))")
_STOPPED = re.compile(r"\W*stopped\b", re.I)
# in `area`: what is no plain path, or what a person may mean as two paths
# (Windows drops a dot at a name's end, and `~1` is its short form of another name)
_NO_PATH = re.compile(r"""[\s"'`\\<>{}|:;#!~]|\A/|(?:\A|/)\.\.(?:/|\Z)|[^/]\.(?:/|\Z)""")
_LISTED = re.compile(r"\s*(?:(?:[-*]|[0-9]+[.)])\s+)?(?:\[[ xX]\]\s*)?[*`\[]*(TE?-[1-9][0-9]{0,8})(?![0-9A-Za-z_])")


def number(tid):
    return int(_TID.match(tid).group(2))


def is_epic_id(tid):
    return bool(_TID.match(tid)) and tid.startswith("TE-")


def is_task_id(tid):
    return bool(_TID.match(tid)) and tid.startswith("T-")


def read_list(value):
    """The entries of `[a, b]`; None when the value is no list."""
    value = value.strip()
    if not (value.startswith("[") and value.endswith("]")):
        return None
    return [v.strip() for v in value[1:-1].split(",") if v.strip()]


def is_gap(line):
    return bool(_GAP.match(_MARKER.sub("", line).strip()))


def is_ticket_name(name):
    return name.endswith(".md") and bool(_TID.match(name[:-len(".md")]))


def task_of(branch):
    """The task a branch or a ref belongs to, by its name `issue/<number>`; None for any other."""
    match = _BRANCH.match(branch)
    return match and match.group(1)


def visible(line):
    """The line with its control characters written out, so that none acts on the terminal."""
    return _CONTROL.sub(lambda m: ("\\x%02x" if ord(m.group()) < 256 else "\\u%04x") % ord(m.group()), line)


# ------------------------------------------------------------------------------------------------------ reading

class Ticket:
    """One ticket file as it stands. `broken` says why its header cannot be read; then no field is judged."""

    def __init__(self, path, where):
        self.path, self.where = path, where  # where: the path inside the tickets' folder, with "/"
        self.stem = where.rsplit("/", 1)[-1][:-len(".md")]
        self.folder = where.rsplit("/", 1)[0] if "/" in where else ""
        self.head, self.parts, self.title, self.heading = {}, {}, "", ""
        self.faults, self.broken, self.raw = [], None, b""
        self.two_states = False  # whether a line that is not read may name another state
        try:
            with open(path, "rb") as handle:
                self.raw = handle.read()
            text = self.raw.decode("utf-8-sig")
        except UnicodeError:
            self.broken = "the file is not UTF-8 text"
        except OSError as exc:
            self.broken = "the file cannot be read (%s)" % type(exc).__name__
        else:
            self._parse(text.replace("\r\n", "\n"))
        tid = self.head.get("tid", "")
        self.tid = tid if _TID.match(tid) else self.stem

    def _parse(self, text):
        lines = text.split("\n")
        if not text.strip():
            self.broken = "the file is empty"
        elif lines[0].rstrip() != "---":
            self.broken = "there is no header (the first line is not ---)"
        elif "---" not in [line.rstrip() for line in lines[1:]]:
            self.broken = "the header has no end (no second ---)"
        if self.broken:
            return
        end = [line.rstrip() for line in lines].index("---", 1)
        for at, line in enumerate(lines[1:end], 2):
            match = _HEAD_LINE.match(line)
            if not line.strip():
                continue
            if not match:
                self.faults.append(("header", "line %d is not `key: value`" % at))
                self.two_states = self.two_states or "state" in line.lower()
            elif match.group(1) in self.head:
                self.faults.append((match.group(1), "stands twice in the header"))
            elif match.group(1) not in KNOWN and match.group(1).lower() in KNOWN:  # else `Waits:` would stop nothing
                self.faults.append((match.group(1), "is written `%s:`" % match.group(1).lower()))
            else:
                self.head[match.group(1)] = (match.group(2) or "").strip()
        self.two_states = self.two_states or any(key.lower() == "state" for key, _ in self.faults)
        part = None
        for line in lines[end + 1:]:
            if line.startswith("## "):
                part = line[3:].strip()
                self.parts.setdefault(part, [])
            elif line.startswith("# ") and not self.title and part is None:
                self.heading, found, self.title = line[2:].strip().partition(":")
                self.title = self.title.strip() if found else ""
            elif part is not None and line.strip():
                self.parts[part].append(line.rstrip())

    @property
    def epic(self):
        return is_epic_id(self.tid)

    @property
    def private(self):
        return self.head.get("private") == "yes"

    @property
    def state(self):
        return self.head.get("state", "")

    def filled(self, part):
        lines = self.parts.get(part, [])
        return not self.blank(part) and not any(is_gap(line) for line in lines)

    def blank(self, part):
        """Whether the part is absent or holds no words."""
        return all(_EMPTY.match(line) for line in self.parts.get(part, []))

    def items(self):
        """The numbered key results, each with its further lines joined."""
        out = []
        for line in self.parts.get("Key results", []):
            match = _ITEM.match(line)
            if match:
                out.append(match.group(1).strip())
            elif out:
                out[-1] += " " + line.strip()
        return out

    def unnumbered(self):
        """The lines among the key results that look like one and are not counted as one."""
        out, begun = [], False
        for line in self.parts.get("Key results", []):
            if _ITEM.match(line):
                begun = True
            elif not begun or _UNNUMBERED.match(line):
                out.append(line.strip())
        return out

    def needs(self):
        return read_list(self.head.get("needs", "")) or []

    def tasks(self):
        return self.listed() or []

    def listed(self):
        """An epic's tasks as its header lists them; None when that list cannot be read."""
        if self.broken or any(key == "tasks" for key, _ in self.faults):
            return None
        return read_list(self.head.get("tasks", ""))


class Board:
    """All tickets of one folder, and the order."""

    def __init__(self, folder):
        if not os.path.isdir(folder):
            raise Stop("there is no folder %s: make it, or name another with --folder" % folder)
        self.folder = folder
        self.tickets, self.notes = [], []
        self.unproven = {}  # epic -> what its approval lacks, where the CEO's word is asked of it (faults)
        for here, folders, files in os.walk(folder):
            folders.sort()
            for name in sorted(folders + files):
                path = os.path.join(here, name)
                where = os.path.relpath(path, folder).replace(os.sep, "/")
                if name in folders:
                    if is_ticket_name(name):
                        self.notes.append("note: %s: is a folder, not a ticket" % where)
                elif is_ticket_name(name):
                    self.tickets.append(Ticket(path, where))
                elif where not in (BACKLOG, PAUSED) and not (
                        name.endswith(STEPS) and is_ticket_name(name[:-len(STEPS)] + ".md")
                        and name[:-len(STEPS)] + ".md" in files):
                    self.notes.append("note: %s: not a ticket by its name, so it is not read" % where)
        self.tickets.sort(key=lambda t: (not t.epic, number(t.tid), t.where))
        self.by_id = {}
        for ticket in self.tickets:
            self.by_id.setdefault(ticket.tid, ticket)
        self.backlog, self.backlog_fault = None, None
        path = os.path.join(folder, BACKLOG)
        if os.path.lexists(path):
            try:
                with open(path, "rb") as handle:
                    text = handle.read().decode("utf-8-sig")
            except (OSError, UnicodeError) as exc:
                self.backlog_fault = "cannot be read as UTF-8 text (%s)" % type(exc).__name__
            else:
                self.backlog = [m.group(1) for m in map(_LISTED.match, text.split("\n")) if m]

    def epics(self):
        return [t for t in self.tickets if t.epic]


# ------------------------------------------------------------------------------------------------------- check

def _field_faults(ticket):
    """What one ticket lacks or holds in the wrong form, as (field, what is wrong)."""
    if ticket.broken:
        return [("header", ticket.broken)]
    head, out = ticket.head, list(ticket.faults)

    def one_of(key, values):
        got = head.get(key, "")
        if not got or _GAP.match(got):
            out.append((key, "is missing"))
        elif got not in values:
            out.append((key, "is %r, not one of: %s" % (got, ", ".join(values))))

    one_of("kind", ("task",))
    tid = head.get("tid", "")
    if not tid:
        out.append(("tid", "is missing"))
    elif not _TID.match(tid):
        out.append(("tid", "is %r, not T-<n> or TE-<n>" % tid))
    elif tid != ticket.stem:
        out.append(("tid", "is %s, and the file is named %s.md" % (tid, ticket.stem)))
    one_of("type", TYPES)
    if head.get("type") in TYPES and (head["type"] == "epic") != ticket.epic:
        out.append(("type", "is %s, and the number is %s: an epic is TE-<n>" % (head["type"], ticket.tid)))
    one_of("state", STATES)
    if "private" in head:
        one_of("private", ("yes", "no"))
    if not ticket.title or _GAP.match(ticket.title):
        out.append(("title", "is missing (the line `# %s: <title>`)" % ticket.tid))
    elif ticket.heading != ticket.tid:
        out.append(("title", "stands under %r, not under %s" % (ticket.heading, ticket.tid)))

    if not ticket.private:
        for part in MUST_PARTS:
            if not ticket.filled(part):
                out.append((part, "is missing" if ticket.blank(part) else "still holds a gap <...>"))
        low, high = (2, 4) if ticket.epic else (1, 3)
        if ticket.filled("Key results") and not low <= len(ticket.items()) <= high:
            out.append(("Key results", "%d numbered, and %s has %d to %d" % (
                len(ticket.items()), "an epic" if ticket.epic else "a task", low, high)))
        if ticket.filled("Key results") and ticket.items():
            out += [("Key results", "%r is not numbered: each starts with `1. `, `2. `" % line)
                    for line in ticket.unnumbered()]

    if ticket.epic:
        for key in TASK_ONLY:
            if key in head:
                out.append((key, "an epic has none: it is worked out from its tasks"))
        tasks = read_list(head.get("tasks", ""))
        if "tasks" not in head:
            out.append(("tasks", "is missing"))
        elif tasks is None:
            out.append(("tasks", "is not a list [T-1, T-2]"))
        elif not tasks:
            out.append(("tasks", "is empty"))
        else:
            out += [("tasks", "%r is no task number T-<n>" % t) for t in tasks if not is_task_id(t)]
        if not _approved_names(ticket):
            out.append(("approved", "is missing"))
        return out

    for key in ("tasks", "approved"):
        if key in head:
            out.append((key, "only an epic has it"))
    helps = head.get("helps", "")
    if not helps or _GAP.match(helps):
        out.append(("helps", "is missing"))
    elif helps != "none" and not _HELPS.match(helps):
        out.append(("helps", "is %r, not TE-<n>.<key result> or none" % helps))
    size = head.get("size", "")
    match = _SIZE.match(size)
    if not size or _GAP.match(size):
        out.append(("size", "is missing"))
    elif not match:
        out.append(("size", "is %r, not <1 to 3> x <1 to 3>" % size))
    one_of("risky", ("yes", "no"))
    needs = head.get("needs", "")
    if "needs" not in head or _GAP.match(needs):
        out.append(("needs", "is missing"))
    elif read_list(needs) is None:
        out.append(("needs", "is not a list [T-1, T-2]"))
    return out


def _squeeze(text):
    return " ".join(text.split())


def _stands_in(words, text):
    """Whether `words` stand in `text` word for word and whole: from the start of a line, a sentence or a label, to
    the end of a sentence or a line, however the lines between are wrapped. A part cut out of a sentence does not."""
    start = r"(?:^[ \t]*(?:[-*>][ \t]+)?|[.:?!)*]\s+)"
    end = r"(?=\s|$)" if words.rstrip().endswith((".", "?", "!")) else r"(?=[ \t]*$)"
    return bool(re.search(start + r"\s+".join(map(re.escape, words.split())) + end, text.replace("\r\n", "\n"), re.M))


def _approval_paths(project, name):
    records = atrio_asks.records_folder(project)
    return [os.path.join(project, *records.split("/"), "decisions", name), os.path.join(project, name)]


def _approved_names(ticket):
    """The entries of `approved:`, one file or a list, without the empty ones; none at all when each is a gap."""
    value = ticket.head.get("approved", "")
    names = read_list(value) if value.startswith("[") else None
    names = [n for n in ([value] if names is None else names) if n]
    return [] if all(_GAP.match(n) for n in names) else names


def record_hash(body):
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def read_record(text):
    """(header fields, text below the header) of a record of the CEO's word, or (None, why it is none). The hash
    shows a text that was changed since; it cannot show a file that was made up whole."""
    text = text.lstrip("\ufeff").replace("\r\n", "\n")
    head, found, body = text[4:].partition("\n---\n")
    fields = dict(line.split(": ", 1) for line in head.split("\n") if ": " in line)
    if not text.startswith("---\n") or not found or fields.get("by") != RECORD_BY:
        return None, "is not written by %s" % RECORD_BY
    if fields.get("sha256") != record_hash(body):
        return None, "was changed since %s wrote it: its hash is not that of its text" % RECORD_BY
    return fields, body


def record_of(project, name, directive=False):
    """(the text of the record `name`, None), or (None, why it is no record of the CEO's word). A record lies in the
    records' decisions folder: that is where the guard lets nobody write one by hand. With `directive` only the final
    word on a summary counts: the question of an answer is the role's own text."""
    path = next((p for p in _approval_paths(project, name) if os.path.isfile(p)), None)
    if path is None:
        return None, "there is no file %s" % name
    records = atrio_asks.records_folder(project)
    decisions = os.path.realpath(os.path.join(project, *records.split("/"), "decisions"))
    if os.path.normcase(os.path.dirname(os.path.realpath(path))) != os.path.normcase(decisions):
        return None, "%s is not in %s/decisions" % (name, records)
    try:
        with open(path, "rb") as handle:
            text = handle.read().decode("utf-8-sig")
    except (OSError, UnicodeError) as exc:
        return None, "%s cannot be read as UTF-8 text (%s)" % (name, type(exc).__name__)
    fields, body = read_record(text)
    if fields is not None and directive and fields.get("kind") != "directive":
        return None, "%s records an answer, not the final word on a summary" % name
    return (None, "%s %s" % (name, body)) if fields is None else (body, None)


def word_day(project):
    """The day from which the proof of the CEO's word is asked, or None where the project does not ask it."""
    import atrio_guard  # the one reader of the key
    try:
        return atrio_guard.final_word_day(atrio_asks._config(project))
    except atrio_guard.Refuse as why:
        raise Stop(str(why)) from None


def _asked(day, ticket):
    """Whether the proof is asked of this ticket: all but what says that it was made before the day."""
    made = ticket.head.get("made", "")
    return day is not None and not (_DAY.match(made) and made < day)


def _from_faults(project, ticket):
    """What is wrong with `from:`, of a task that no epic covers."""
    said = ticket.head.get("from", "")
    if not said or _GAP.match(said):
        return ["is missing: name the file that %s wrote, or `%s <what was promised>`" % (RECORD_BY, REPAIR)]
    if said.startswith(REPAIR):
        words = said[len(REPAIR):].strip()
        return [] if words and not _GAP.match(words) else ["says no repair: name what was promised"]
    why = record_of(project, said)[1]
    return [why] if why else []


def _approval_faults(project, ticket, day=None):
    names = _approved_names(ticket)
    if not names:
        return []  # _field_faults names it as missing
    out, texts = [], []
    for name in names:
        path = next((p for p in _approval_paths(project, name) if os.path.isfile(p)), None)
        if path is None:
            out.append(("approved", "there is no file %s" % name))
            continue
        try:
            with open(path, "rb") as handle:
                texts.append(handle.read().decode("utf-8-sig"))
        except (OSError, UnicodeError) as exc:
            out.append(("approved", "%s cannot be read as UTF-8 text (%s)" % (name, type(exc).__name__)))
    if not out and _asked(day, ticket):
        texts = [body for body, _ in (record_of(project, name) for name in names) if body is not None]
        records = [record_of(project, name, directive=True) for name in names]  # an answer may change one, never bring it
        if all(body is None for body, _ in records):
            out.append(("approved", "no file there is a record of the CEO's final word (%s writes one): %s"
                        % (RECORD_BY, "; ".join(why for _, why in records))))
    if out or ticket.private:
        return out
    said = [("Objective", _squeeze(" ".join(ticket.parts.get("Objective", []))))] if ticket.filled("Objective") else []
    if ticket.filled("Key results"):
        said += [("key result %d" % n, words) for n, words in enumerate(ticket.items(), 1)]
    return [(what, "does not stand word for word in %s" % " or ".join(names))
            for what, words in said if not any(_stands_in(words, text) for text in texts)]


def _circles(board):
    """Each group of tasks that wait for each other, once."""
    def reached(start):
        seen, todo = set(), list(board.by_id[start].needs())
        while todo:
            tid = todo.pop()
            if tid not in seen:
                seen.add(tid)
                if tid in board.by_id:
                    todo += board.by_id[tid].needs()
        return seen

    after = {tid: reached(tid) for tid in board.by_id}
    groups = []
    for tid in sorted(after, key=number):
        if tid in after[tid] and not any(tid in group for group in groups):
            groups.append([tid] + sorted((o for o in after[tid] if o != tid and tid in after.get(o, ())), key=number))
    return groups


def _state(board, tid):
    """The state of `tid`'s ticket; None when it has none."""
    ticket = board.by_id.get(tid)
    return None if ticket is None else ticket.state


def _said(state):
    return "without a ticket" if state is None else state or "without a state"


def faults(board, project):
    """(the faults, the plain notes), one line each."""
    out, notes = [], list(board.notes)
    day = word_day(project)
    board.unproven = {}
    unread = board.backlog_fault or any(epic.listed() is None for epic in board.epics())

    def add(tid, field, what):
        line = "%s: %s: %s" % (tid, field, what)
        if line not in out:
            out.append(line)

    for ticket in board.tickets:
        name = ticket.tid
        for field, what in _field_faults(ticket):
            add(name, field, what)
        notes += ["note: %s: unknown field `%s`" % (name, key) for key in ticket.head if key not in KNOWN]
        other = board.by_id[ticket.tid]
        if other is not ticket:
            add(name, "tid", "two tickets have it: %s and %s" % (other.where, ticket.where))

        parts = ticket.where.split("/")
        if ticket.epic:
            if parts != [ticket.tid, ticket.tid + ".md"]:
                add(name, "place", "an epic's ticket is %s/%s.md, not %s" % (ticket.tid, ticket.tid, ticket.where))
        elif len(parts) != 2 or not (parts[0] == SINGLE or is_epic_id(parts[0])):
            add(name, "place", "a task's ticket is in an epic's folder or in %s/, not %s" % (SINGLE, ticket.where))
        if ticket.broken:
            continue
        tasks_may, needs_may = STATE_ALLOWS.get(ticket.state, (ANY, ANY))  # a wrong state is a fault already
        if ticket.epic:
            for field, what in _approval_faults(project, ticket, day):
                add(name, field, what)
                if _asked(day, ticket):
                    board.unproven.setdefault(name, []).append("%s: %s" % (field, what))
            for tid in ticket.tasks():
                state = _state(board, tid)
                if state not in tasks_may:
                    add(name, "state", "is %s, and %s is %s" % (ticket.state, tid, _said(state)))
            continue

        if _asked(day, ticket) and not is_epic_id(ticket.folder) and ticket.state != "dropped":
            for what in _from_faults(project, ticket):
                add(name, "from", what)
        helps = ticket.head.get("helps", "")
        match = _HELPS.match(helps)
        if ticket.folder == SINGLE and match:
            add(name, "helps", "is %s, and the ticket lies in %s/, outside any epic" % (helps, SINGLE))
        elif is_epic_id(ticket.folder):
            if ticket.folder not in board.by_id:
                add(name, "place", "its folder says %s, and there is no ticket %s" % (ticket.folder, ticket.folder))
            if helps == "none" or (match and match.group(1) != ticket.folder):
                add(name, "helps", "is %s, and its folder says %s" % (helps, ticket.folder))
        if match and match.group(1) == ticket.folder:
            epic = board.by_id.get(ticket.folder)
            if epic is not None and epic.items() and int(match.group(2)) > len(epic.items()):
                add(name, "helps", "%s names no key result: %s has %d" % (helps, epic.tid, len(epic.items())))
        for need in ticket.needs():
            listed = any(need in epic.tasks() for epic in board.epics())
            state = _state(board, need)
            if need == ticket.tid:
                add(name, "needs", "names itself")
            elif is_epic_id(need):
                add(name, "needs", "%s is an epic: name the task of that epic that must be built" % need)
            elif state is None and not listed and not unread and need not in (board.backlog or []):
                add(name, "needs", "%r is no ticket and is in no list" % need)
            elif state not in needs_may:
                add(name, "needs", "%s is %s, and this task is %s" % (need, _said(state), ticket.state))

    where = {}  # a list that cannot be read is a fault of its own, and nothing is said of what it may hold
    for epic in board.epics():
        for tid in epic.tasks():
            where.setdefault(tid, []).append("%s's tasks" % epic.tid)
            ticket = board.by_id.get(tid)
            if ticket is not None and not ticket.epic and ticket.folder != epic.tid:
                add(tid, "place", "is in %s's tasks, and its ticket is %s" % (epic.tid, ticket.where))
    for tid in board.backlog or []:
        where.setdefault(tid, []).append(BACKLOG)
        if is_epic_id(tid) and tid not in board.by_id:
            add(tid, BACKLOG, "names an epic that has no ticket")
    for tid, places in where.items():
        if len(places) > 1:
            add(tid, "order", "is listed twice: in %s" % " and in ".join(places))
    for ticket in board.tickets:
        if ticket.tid in where:
            continue
        if is_epic_id(ticket.folder) and not ticket.epic:
            if ticket.folder in board.by_id and board.by_id[ticket.folder].listed() is None:
                continue
            add(ticket.tid, "order", "is in no list: add it to %s's tasks" % ticket.folder)
        elif board.backlog is not None:
            add(ticket.tid, "order", "is in no list: add it to %s" % BACKLOG)

    sequences = [epic.tasks() for epic in board.epics()]
    if board.backlog is not None:
        sequences.append([t for tid in board.backlog for t in (
            board.by_id[tid].tasks() if is_epic_id(tid) and tid in board.by_id else [tid])])
    elif not board.backlog_fault:
        notes.append("note: there is no %s beside the tickets, so the order between epics is not checked" % BACKLOG)
    if board.backlog_fault:
        add(BACKLOG, "file", board.backlog_fault)
    for sequence in sequences:
        for at, tid in enumerate(sequence):
            ticket = board.by_id.get(tid)
            if ticket is None or ticket.state == "dropped":
                continue
            for need in ticket.needs():
                if need in sequence[at + 1:]:
                    add(tid, "needs", "%s comes after it in the order" % need)
    for group in _circles(board):
        if len(group) > 1:
            add(group[0], "needs", "a circle: %s wait for each other" % ", ".join(group))
    # no fault: every role runs `check` before a push, and only these two seats can settle it
    working = [t for t in board.tickets if not t.epic and t.state == "in work" and _seat_of(t) and _waiting(t) is None]
    for at, one in enumerate(working):
        for two in working[at + 1:]:
            path = _seat_of(one) != _seat_of(two) and _shared(_area(one)[0] or [], _area(two)[0] or [])
            if path:
                notes.append("warning: %s (%s) and %s (%s) are both in work with %s, and neither waits: settle who "
                             "goes first" % (one.tid, _seat_of(one), two.tid, _seat_of(two), path))
    return out, notes


# -------------------------------------------------------------------------------------------------------- show

def _waits(board, ticket):
    out = []
    for need in ticket.needs():
        other = board.by_id.get(need)
        state = "no ticket" if other is None else other.state or "no state"
        if state not in MET:
            out.append("%s (%s)" % (need, state))
    return ", ".join(out)


def _cell(ticket):
    return ticket.title.replace("|", "\\x7c") or "(no title)"  # a bar parts the columns


def _named(ticket):
    """The title, and what a repair names, so that the CEO sees what came in without their word."""
    said = ticket.head.get("from", "")
    return _cell(ticket) + (" (%s)" % said.replace("|", "\\x7c") if said.startswith(REPAIR) else "")


def _row(board, ticket, say_state=False):
    helps = _HELPS.match(ticket.head.get("helps", ""))
    words = [ticket.tid, _cell(ticket),
             "size %s" % (ticket.head.get("size") or "not said")]
    if ticket.head.get("risky") != "no":
        words.append("risky" if ticket.head.get("risky") == "yes" else "risk not said")
    if helps:
        words.append("helps key result %s" % helps.group(2))
    if say_state:
        words.append(ticket.state)
    waits = _waits(board, ticket)
    if waits and ticket.state not in DONE:
        words.append("WAITS FOR %s" % waits)
    return "  " + " | ".join(words)


def show_epic(board, epic):
    out = ["%s: %s" % (epic.tid, epic.title or "(no title)")]
    if epic.broken:
        return out + ["the ticket cannot be read: %s" % epic.broken]
    listed = epic.tasks()
    have = [board.by_id[t] for t in listed if t in board.by_id]
    bare = [t for t in listed if t not in board.by_id]
    live = [t for t in have if t.state != "dropped"]
    total, unsized = 0, []
    for ticket in live:
        match = _SIZE.match(ticket.head.get("size", ""))
        if match:
            total += int(match.group(1)) * int(match.group(2))
        else:
            unsized.append(ticket.tid)
    size = "%d, the sum over %d tasks" % (total, len(live) - len(unsized))
    if bare:
        size += "; it leaves out %d listed without a ticket" % len(bare)
    if unsized:
        size += "; it leaves out %s, whose size is not said" % ", ".join(unsized)
    risky = [t.tid for t in live if t.head.get("risky") == "yes"]
    unsaid = [t.tid for t in live if t.head.get("risky") not in ("yes", "no")]
    risk = "yes (%s)" % ", ".join(risky) if risky else "no"
    if not risky and (bare or unsaid):
        risk = "none marked; %d tasks have no ticket or no mark" % (len(bare) + len(unsaid))
    out += ["state: %s" % (epic.state or "not said"), "size: %s" % size, "risky: %s" % risk, ""]
    if epic.private:
        out.append("Objective and key results: %s" % HELD)
    else:
        out.append("Objective: %s" % _squeeze(" ".join(epic.parts.get("Objective", ["(missing)"]))))
        out.append("Key results:")
        out += ["  %d. %s" % (n, words) for n, words in enumerate(epic.items(), 1)] or ["  (missing)"]

    groups = (("Done", DONE), ("In work", ("in work",)), ("Next, in this order", ("planned",)))
    rows = {name: [t for t in have if t.state in states] for name, states in groups}
    odd = [t for t in have if t.state not in STATES]
    out.append("")
    out.append("Progress: %d of %d tasks done, %d in work, %d planned, %d without a ticket" % (
        len(rows["Done"]), len(listed), len(rows["In work"]), len(rows["Next, in this order"]), len(bare)))
    out.append('"Done" means built, achieved, missed or dropped.')
    for name, _ in groups:
        out += ["", name + ":"] + ([_row(board, t, name == "Done") for t in rows[name]] or ["  nothing"])
    if odd:
        out += ["", "State not readable:"] + [_row(board, t) for t in odd]
    if bare:
        out += ["", "Listed without a ticket (size, risk and what they wait for are not known):",
                "  " + ", ".join(bare)]
    return out


def show_task(board, ticket):
    out = ["%s: %s" % (ticket.tid, ticket.title or "(no title)")]
    if ticket.broken:
        return out + ["the ticket cannot be read: %s" % ticket.broken]
    out += ["%s: %s" % (key, value) for key, value in ticket.head.items() if key not in ("kind", "tid")]
    out.append("form: %s" % ("must-haves only" if _lacks(ticket) else "full"))
    waits = _waits(board, ticket)
    out.append("waits for: %s" % (waits or "nothing"))
    for part in MUST_PARTS + FULL_PARTS:
        if ticket.private and not ticket.filled(part):
            out += ["", "%s: %s" % (part, HELD)]
        elif part in ticket.parts:
            out += ["", part + ":"] + ticket.parts[part]
    others = [p for p in ticket.parts if p not in MUST_PARTS + FULL_PARTS]
    if others:
        out += ["", "not printed here, read %s: %s" % (ticket.where, ", ".join(others))]
    return out


def _entries(board):
    """The order's entries: the backlog, then the epics and the tasks that no list names."""
    order = list(board.backlog or [])
    order += [t.tid for t in board.epics() if t.tid not in order]
    listed = {t for epic in board.epics() for t in epic.tasks()}
    return order + [t.tid for t in board.tickets if not t.epic and t.tid not in order and t.tid not in listed]


def show(board, tid=None):
    if tid:
        ticket = _one(board, tid)
        return show_epic(board, ticket) if ticket.epic else show_task(board, ticket)
    out = []
    for entry in _entries(board):
        ticket = board.by_id.get(entry)
        if ticket is None:
            out += ["", "%s: no ticket" % entry]
        elif ticket.epic:
            out += [""] + show_epic(board, ticket)
        else:
            out += ["", "Task without an epic (%s):" % (ticket.state or "no state"), _row(board, ticket)]
    return out[1:] or ["no tickets"]


# ------------------------------------------------------------------------------------------- the queue: what is next

def _area(ticket):
    """(the files a ticket owns, None), or (None, why its `area` cannot be read). An entry that a person and this
    program could read as two things is refused, not guessed at."""
    entries = read_list(ticket.head.get("area", ""))
    if not entries:
        return None, "`area`: missing or no list"
    for entry in entries:
        if (_NO_PATH.search(entry) or _CONTROL.search(entry)
                or any(unicodedata.category(c) == "Cf" for c in entry)):  # characters that nobody sees
            return None, "`area` holds %r, which is no plain path from the project's root" % entry
    return entries, None


def _owned(entry):
    """The path as its parts, to compare; a wildcard stands for the whole folder before it."""
    parts = [p for p in unicodedata.normalize("NFC", entry).casefold().split("/") if p not in ("", ".")]
    return parts[:next((at for at, part in enumerate(parts) if re.search(r"[*?\[]", part)), len(parts))]


def _shared(ours, theirs):
    """The first entry of `ours` that is, holds or lies in an entry of `theirs`."""
    for entry in ours:
        for other in theirs:
            one, two = _owned(entry), _owned(other)
            if one[:len(two)] == two[:len(one)]:
                return entry
    return None


def _lacks(ticket):
    """What a ticket with the must-haves lacks to be full, ready to build."""
    out = [p for p in FULL_PARTS if not ticket.private and not ticket.filled(p)]
    why = _area(ticket)[1]
    if why:
        out.append(why)
    if read_list(ticket.head.get("not", "")) is None:
        out.append("`not`: missing or no list")
    return out


def _seat_of(ticket):
    """The Team Lead's seat a ticket names, or None."""
    import atrio_guard
    seat = ticket.head.get("seat")
    return seat if atrio_guard.seat_kind(seat) == "tl" else None


def _waiting(ticket):
    """What the ticket waits for by its `waits:` line; None without the line."""
    said = ticket.head.get("waits")
    if said is None:
        return None
    if len(said) > 1 and said[0] == said[-1] == '"':
        said = said[1:-1]
    return said or "(it does not say)"


def _unsure(board):
    """Why nothing at all can be taken: a task of which it is not known whether it is in work, whose it is or which
    files it holds."""
    out = []
    for ticket in board.tickets:
        if board.by_id[ticket.tid] is not ticket:
            out.append("two tickets are %s: %s and %s" % (ticket.tid, board.by_id[ticket.tid].where, ticket.where))
        if ticket.epic:
            continue
        if ticket.broken or ticket.two_states or ticket.state not in STATES:
            out.append("%s: its header cannot be read for certain, so it may be in work: run check" % ticket.tid)
        elif ticket.state == "in work" and ticket.faults:
            out.append("%s: its header cannot be read for certain, and it is in work: run check" % ticket.tid)
        elif ticket.state == "in work":
            if _seat_of(ticket) is None:
                out.append("%s is in work, and no line `seat: tl` or `seat: tl-<name>` says whose it is: "
                           "whoever works on it writes the line" % ticket.tid)
            if _area(ticket)[1]:
                out.append("%s is in work, and its files are not known: %s" % (ticket.tid, _area(ticket)[1]))
    return out


def _held(board, seat):
    """(the seat's task in work or None, its tasks that wait)."""
    mine = [t for t in board.tickets if not t.epic and seat and t.state == "in work" and _seat_of(t) == seat]
    return next((t for t in mine if _waiting(t) is None), None), [t for t in mine if _waiting(t) is not None]


def _blocks(board, ticket, seat, found):
    """Why `take` refuses this one ticket for this seat: the faults that `check` names, and what a full ticket needs."""
    start = ticket.tid + ": "
    out = [line[len(start):] for line in found if line.startswith(start)]
    if ticket.broken:
        return out
    lacks = _lacks(ticket)
    if lacks:
        out.append("not full: %s" % ", ".join(lacks))
    epic = board.by_id.get(ticket.folder)
    if epic is not None and epic.listed() is None:
        out.append("the tasks of %s cannot be read, so its place in the order is not known" % epic.tid)
    elif epic is not None and epic.state in DONE:
        out.append("its epic %s is %s" % (epic.tid, epic.state))
    if epic is not None and epic.tid in board.unproven:
        out.append("its epic %s: %s" % (epic.tid, "; ".join(board.unproven[epic.tid])))
    waits = _waits(board, ticket)
    if waits:
        out.append("needs %s" % waits)
    size = _SIZE.match(ticket.head.get("size", ""))
    if (ticket.head.get("risky") == "yes" or (size and size.group(1) == "3")) and not ticket.filled("Design"):
        out.append("%s, and no design is named under `## Design`" % (
            "risky" if ticket.head.get("risky") == "yes" else "its complexity is 3"))
    if ticket.state != "in work":
        out += ["it is %s and has a line `%s:`, which only `take` and `wait` write: take the line out"
                % (ticket.state, key) for key in ("seat", "waits") if key in ticket.head]
    for other in board.tickets if ticket.state != "in work" else ():  # the files of a task that waits stay its own
        if not other.epic and other is not ticket and other.state == "in work" and _seat_of(other) != seat:
            path = _shared(_area(ticket)[0] or [], _area(other)[0] or [])
            if path:
                out.append("its %s belongs to %s, in work at %s" % (path, other.tid, _seat_of(other) or "no named seat"))
    return out


def _paused(folder):
    """What the switch's file says, on one line; None when the queue is open. Any PAUSED.md pauses it."""
    path = os.path.join(folder, PAUSED)
    if not os.path.lexists(path):
        return None
    try:
        with open(path, "rb") as handle:
            lines = handle.read().decode("utf-8-sig", "replace").splitlines()
    except OSError as exc:
        return "%s cannot be read (%s)" % (PAUSED, type(exc).__name__)
    return "; ".join(line.strip() for line in lines if line.strip() and not line.startswith("#")) or "no reason given"


def _in_order(board, epic=None):
    """Every task in the queue's order, as (number, ticket or None); then those that no list names."""
    if board.backlog_fault:
        raise Stop("%s %s, so the order is not known" % (BACKLOG, board.backlog_fault))
    if epic:
        ids = epic.tasks()
    else:
        ids = []
        for entry in _entries(board):
            ticket = board.by_id.get(entry)
            ids += ticket.tasks() if ticket is not None and ticket.epic else [entry]
        ids += [t.tid for t in board.tickets if not t.epic]
    return [(tid, board.by_id.get(tid)) for tid in dict.fromkeys(ids)
            if is_task_id(tid) or tid not in board.by_id]


def queue(board, seat, found):
    paused = _paused(board.folder)
    out = ["The queue is PAUSED: %s" % paused if paused else "The queue is open."]
    unsure = _unsure(board)
    if unsure:
        out += ["", "Nothing can be taken until this is mended:"] + ["  " + line for line in unsure]
    tasks = [t for t in board.tickets if not t.epic]
    working = [t for t in tasks if t.state == "in work"]

    def rows(name, tickets, more):
        return ["", name + ":"] + (["  %s | %s | %s" % (t.tid, _named(t), more(t)) for t in tickets] or ["  nothing"])

    out += rows("In work", [t for t in working if _waiting(t) is None], lambda t: _seat_of(t) or "no seat named")
    out += rows("Waits", [t for t in working if _waiting(t) is not None],
                lambda t: "%s | waits for: %s | %s%s" % (
                    _seat_of(t) or "no seat named", _waiting(t), _on_whom(t),
                    " | over: %s, so `take %s` can take it up" % (_over(board, t), t.tid) if _over(board, t) else ""))
    out += rows("Built, not yet accepted", [t for t in board.tickets if t.state == "built"],
                lambda t: "went %s" % t.head["went"] if "went" in t.head else "no size written down")
    ahead = [(tid, t) for tid, t in _in_order(board) if t is None or t.state not in DONE + ("in work",)]
    clear = "nothing else blocks it" if paused or unsure else "nothing blocks it"  # the first lines name the rest
    out += ["", "Next, in this order:"]
    for at, (tid, ticket) in enumerate(ahead[:QUEUE], 1):
        if ticket is None:
            out.append("  %d. %s | BLOCKED: it has no ticket" % (at, tid))
            continue
        why = _blocks(board, ticket, seat, found)
        out.append("  %d. %s | %s | size %s | %s" % (at, tid, _named(ticket), ticket.head.get("size") or "not said",
                                                    "BLOCKED: " + "; ".join(why) if why else clear))
    if not ahead:
        out.append("  nothing")
    elif len(ahead) > QUEUE:
        out.append("  and %d more" % (len(ahead) - QUEUE))
    return out


def next_task(board, seat, found, tid=None):
    epic = _one(board, tid) if tid else None
    if epic and not epic.epic:
        raise Stop("next takes an epic's number TE-<n>")
    if epic and epic.listed() is None:
        raise Stop("the tasks of %s cannot be read: run check" % tid)
    paused = _paused(board.folder)
    if paused:
        raise Stop("the queue is paused: %s" % paused)
    why = _unsure(board)
    running = _held(board, seat)[0]
    if running:
        why.append("this seat has %s in work already: end it with `built`, or put it down with `wait`" % running.tid)
    if why:
        raise Stop("\n  ".join(["nothing can be taken:"] + why))
    passed = []
    for tid, ticket in _in_order(board, epic):
        if ticket is None:
            passed.append("%s: it has no ticket" % tid)
        elif ticket.state == "in work":
            waits = _waiting(ticket)
            passed.append("%s: in work at %s%s" % (tid, _seat_of(ticket),
                                                   "" if waits is None else ", waits for: %s" % waits))
        elif ticket.state not in DONE:
            why = _blocks(board, ticket, seat, found)
            if not why:
                return ["%s: %s" % (tid, ticket.title), "size %s, risky: %s, the ticket: %s" % (
                    ticket.head["size"], ticket.head["risky"], ticket.where)] + (
                        ["", "Passed over:"] + ["  " + line for line in passed] if passed else [])
            passed.append("%s: %s" % (tid, "; ".join(why)))
    raise Stop("\n  ".join(["no task can be taken now"] + passed))


# ------------------------------------------------------------------------------- take, wait, built, and the switch

def _seat_here(top):
    """The seat this window holds, or None."""
    try:
        import atrio_guard  # the one reader of seat files
        how, name = atrio_guard.seat_lookup(os.environ.get("CLAUDE_CODE_SESSION_ID"), top)
    except Exception as exc:  # noqa: BLE001 - a seat that cannot be judged is nobody's
        raise Stop("the seat files cannot be judged (%s)" % (exc or type(exc).__name__)) from None
    return name if how == "holder" else None


def _seat_if_known(top):
    try:
        return _seat_here(top)
    except Stop:
        return None


def _need_seat(top, kind, what):
    import atrio_guard
    seat = _seat_here(top)
    if atrio_guard.seat_kind(seat) != kind:
        raise Stop("%s is %s, and this window holds %s" % (
            what, {"tl": "a Team Lead's", "cto": "the CTO's"}[kind], "the seat %s" % seat if seat else "no seat"))
    return seat


def _words(text, what):
    text = text.strip()
    if not text or _CONTROL.search(text) or _GAP.match(text):
        raise Stop("%s is one line of words, without control characters" % what)
    return text


def _one(board, tid):
    """The one ticket of this number, with a header that can be read, or Stop."""
    ticket = board.by_id.get(tid)
    if ticket is None:
        listed = [e.tid for e in board.epics() if tid in e.tasks()]
        raise Stop("%s has no ticket%s" % (tid, "; %s lists it" % ", ".join(listed) if listed else ""))
    return ticket


def _of_seat(board, tid, seat, waiting=False):
    """The task `tid`, in work at this seat, or Stop; one that waits only where `waiting` allows it."""
    ticket = _one(board, tid)
    if [t.tid for t in board.tickets].count(tid) > 1 or ticket.broken or ticket.faults:
        raise Stop("%s cannot be read for certain: run check" % tid)
    if ticket.epic or ticket.state != "in work" or _seat_of(ticket) != seat:
        raise Stop("%s is no task in work at this seat (%s): its state is %s, its seat %s" % (
            tid, seat, ticket.state or "not said", ticket.head.get("seat") or "not said"))
    if _waiting(ticket) is not None and not waiting:
        raise Stop("%s waits for: %s; take it up first with `take`" % (tid, _waiting(ticket)))
    return ticket


def _with_head(ticket, **change):
    """The ticket's text with these header lines set, or taken out (None); every other byte as it was."""
    lines = ticket.raw.decode("utf-8").split("\n")
    end = next(at for at in range(1, len(lines)) if lines[at].rstrip() == "---")

    def place(key):
        return next((at for at in range(1, end) if re.match(key + r":(?:\s|\Z)", lines[at])), None)

    for key, value in change.items():
        at = place(key)
        if value is None:
            if at is not None:
                del lines[at]
                end -= 1
            continue
        if at is None:  # a new line stands under `state:`, with its line end
            at = place("state") + 1
            lines.insert(at, "\r" if lines[at - 1].endswith("\r") else "")
            end += 1
        lines[at] = "%s: %s%s" % (key, value, "\r" if lines[at].endswith("\r") else "")
    return "\n".join(lines)


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _add_step(place, ticket, what, seat, **more):
    """Add the event to the task's steps, after its ticket is written. Returns the lines to print: the files to commit,
    and why there is no step where it could not be written, which undoes nothing."""
    out, paths = [], [ticket.path]
    if not hidden(ticket):
        line = json.dumps(dict({"at": _now(), "what": what, "seat": seat}, **more), ensure_ascii=False)
        path = ticket.path[:-len(".md")] + STEPS
        try:
            with open(path, "ab+") as handle:
                cut = handle.seek(0, os.SEEK_END) and handle.seek(-1, os.SEEK_END) is not None and handle.read(1) != b"\n"
                handle.write((("\n" if cut else "") + line + "\n").encode("utf-8"))
        except OSError as exc:
            out.append("the time of it is not recorded: %s%s cannot be written (%s)" % (
                ticket.tid, STEPS, type(exc).__name__))
        else:
            paths.append(path)
    return out + ["to commit: %s" % " ".join(_inside(place.project, path) for path in paths)]


def _inside(project, path):
    """The path as seen from the project; the bare name where it lies on another drive."""
    try:
        return os.path.relpath(path, project).replace(os.sep, "/")
    except ValueError:
        return os.path.basename(path)


def take(place, tid, named=False, go=None):
    seat = _need_seat(place.top, "tl", "take")
    go = None if go is None else _words(go, "--go")
    with _one_run(place.common):
        paused = _paused(place.folder)
        if paused and not named:
            raise Stop("the queue is paused: %s\n  (--named takes a task that the CEO named)" % paused)
        board = Board(place.folder)
        ticket = _one(board, tid)
        if ticket.epic:
            raise Stop("%s is an epic: take one of its tasks (next %s)" % (tid, tid))
        if ticket.state in DONE:
            raise Stop("%s is %s already" % (tid, ticket.state))
        waits = _waiting(ticket) if ticket.state == "in work" else None
        why = _unsure(board)
        if ticket.state == "in work" and _seat_of(ticket) != seat:
            why.append("%s is in work at %s" % (tid, _seat_of(ticket) or "a seat it does not name"))
        elif ticket.state == "in work" and waits is None:
            why.append("%s is in work at this seat already: go on with it" % tid)
        running = _held(board, seat)[0]
        if running and running is not ticket:
            why.append("this seat has %s in work already: end it with `built`, or put it down with `wait`" % running.tid)
        why += _blocks(board, ticket, seat, faults(board, place.project)[0])
        stopped = bool(waits and _STOPPED.match(waits))
        if stopped and go is None:
            why.append('it waits for: %s; a stopped task needs --go "<who said go on, and their words>"' % waits)
        if go is not None and not stopped:
            why.append("--go is for a stopped task, and this one is not stopped")
        if why:
            raise Stop("\n  ".join(["%s (%s) cannot be taken:" % (tid, ticket.where)] + why))
        change = {"state": "in work", "seat": seat, "waits": None}
        if stopped:
            change["go"] = '"%s"' % go
        _replace(ticket.path, _with_head(ticket, **change))
        written = _add_step(place, ticket, "begun" if waits is None else "goes on", seat)
    out = ["%s is in work at %s: read %s" % (tid, seat, ticket.where)]
    if waits is not None:
        out.append("it waited for: %s" % waits)
    if paused:
        out.append("the queue is paused; --named says that the CEO named this task")
    return out + written


def _whom(board, tid, on, what):
    """`on` as it is recorded: who moves the task on; or Stop, with the whole command."""
    import atrio_guard
    if on in WHOM or atrio_guard.seat_kind(on) == "tl" or (on and is_task_id(on) and on != tid and on in board.by_id):
        return on
    raise Stop('%s\n  wait %s "%s" --on <%s, a seat tl or tl-<name>, or another task T-<n>>\n'
               '  (thing: the computer, a login, a service)' % (
                   "--on says whose turn it is:" if on is None else "--on %s names nobody here:" % on, tid, what,
                   ", ".join(WHOM)))


def wait(place, tid, what, on=None):
    seat = _need_seat(place.top, "tl", "wait")
    what = _words(what, "what it waits for")
    with _one_run(place.common):
        board = Board(place.folder)
        ticket = _of_seat(board, tid, seat, waiting=True)
        before = _waiting(ticket)
        if before is not None and _STOPPED.match(before):  # a new sentence would take the stop away without a go
            raise Stop('%s waits for: %s; a stop stays as it is written until `take %s --go "<who said go on, and '
                       'their words>"`' % (tid, before, tid))
        on = _whom(board, tid, on, what)
        waiting = _held(board, seat)[1]
        if before is None and len(waiting) >= MAX_WAITING:
            raise Stop("%s wait at this seat already, and %d is the most" % (
                " and ".join(t.tid for t in waiting), MAX_WAITING))
        _replace(ticket.path, _with_head(ticket, waits='"%s"' % what))
        written = _add_step(place, ticket, "waits", seat, **{"for": what, "on": on})
    return ["%s waits for: %s" % (tid, what)] + (
        [] if before is None else ["before, it waited for: %s" % before]) + [
        "its files stay its own; `take %s` takes it up again" % tid] + written


def built(place, tid, went=None):
    if is_epic_id(tid):
        seat = _need_seat(place.top, "cto", "built for an epic")
        if went is not None:
            raise Stop("--went is for a task: an epic's size is worked out from its tasks")
    else:
        seat = _need_seat(place.top, "tl", "built for a task")
        size = re.fullmatch(r"([1-3]) ?x ?([1-3])", went or "")
        if not size:
            raise Stop("--went says how large it really was: complexity x extensiveness, each 1 to 3, as in 2x2")
    with _one_run(place.common):
        board = Board(place.folder)
        if is_epic_id(tid):
            ticket = _one(board, tid)
            if ticket.state in DONE:
                raise Stop("%s is %s already" % (tid, ticket.state))
            wrong = [line for line in faults(board, place.project)[0] if line.startswith(tid + ": ")]
            if wrong:  # among them a list of tasks that cannot be read
                raise Stop("\n  ".join(["%s has faults:" % tid] + wrong))
            tasks = dict.fromkeys(ticket.tasks() + [t.tid for t in board.tickets if t.folder == tid and not t.epic])
            left = ["%s (%s)" % (t, _said(_state(board, t))) for t in tasks if _state(board, t) not in DONE]
            if left:
                raise Stop("%s is not built: %s" % (tid, ", ".join(left)))
            change = {"state": "built"}
        else:
            ticket = _of_seat(board, tid, seat)
            change = {"state": "built", "went": "%s x %s" % size.groups()}
        _replace(ticket.path, _with_head(ticket, **change))
        written = _add_step(place, ticket, "built", seat, **({"went": change["went"]} if "went" in change else {}))
    return ["%s is built" % tid] + written


def pause(place, why, ceo=None):
    if ceo is None:
        by = _seat_here(place.top)
        if by != "cto":
            raise Stop('the switch is the CTO\'s and the CEO\'s, and this window holds %s: '
                       'say that the CEO asked for it with --ceo "<the CEO\'s words>"'
                       % ("the seat %s" % by if by else "no seat"))
    else:  # a broken seat file does not stand in the CEO's way
        ceo, by = _words(ceo, "--ceo"), _seat_if_known(place.top) or "a window without a known seat"
    lines = ["# The queue is paused", "", "when: %s" % datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
             "by: %s" % by, "why: %s" % _words(why, "the reason")]
    if ceo is not None:
        lines.append("the CEO's words: %s" % ceo)
    try:
        atrio_asks._write(os.path.join(place.folder, PAUSED), "\n".join(lines) + "\n", new=True)
    except FileExistsError:
        raise Stop("the queue is paused already, and this changed nothing: %s" % _paused(place.folder)) from None
    return ["the queue is paused; what is in work goes on"]


def go_on(place):
    _need_seat(place.top, "cto", "go")
    paused = _paused(place.folder)
    if paused is None:
        raise Stop("the queue is not paused")
    os.remove(os.path.join(place.folder, PAUSED))
    return ["the queue is open again; it was paused: %s" % paused]


# -------------------------------------------------------------------------------------------- data: what is recorded
# docs/task-data.md is the form of what comes out here, and says for each step when it is true.

UNKNOWN = {"recorded": False}
HIDDEN = {"recorded": False, "private": True}


def _fact(value, source):
    return {"recorded": True, "value": value, "source": source}


def hidden(ticket):
    """Whether only the number, the title and the header of this ticket may be handed out: it is private, or its header
    leaves open whether it is."""
    return ticket.head.get("private", "no") != "no" or bool(ticket.broken) or any(
        key.lower() in ("private", "header") for key, _ in ticket.faults)


def _of_the_header(board, lines):
    """The faults without those that name the words of a hidden ticket: of such a one only its header is judged."""
    secret = {ticket.tid for ticket in board.tickets if hidden(ticket)}
    return [line for line in lines if line.split(": ", 1)[0] not in secret
            or not line.split(": ", 2)[1].startswith(MUST_PARTS + ("key result ",))]


def steps(ticket):
    """([(line number, event)], how many lines cannot be read) of what `take`, `wait` and `built` wrote."""
    try:
        with open(ticket.path[:-len(".md")] + STEPS, "rb") as handle:
            lines = handle.read().split(b"\n")
    except FileNotFoundError:
        return [], 0
    except OSError:
        return [], 1
    out, unread = [], 0
    for at, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line.decode("utf-8"))
            moment = _moment(event["at"])
            if event["what"] not in EVENTS or moment is None or not all(
                    isinstance(event.get(key, ""), str) for key in ("seat", "for", "on", "went")):
                raise ValueError
            event["at"] = _utc(moment)
        except (ValueError, KeyError, TypeError, RecursionError):
            unread += 1
        else:
            out.append((at, event))
    return out, unread


def _moment(text):
    """A time of a record as a moment, or None."""
    import atrio_spend
    return atrio_spend.parse_time(text)


def _utc(moment):
    return None if moment is None else moment.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _since_when(ticket):
    """(whom the task waits for, since when, the line in its steps): each None where the last `waits` among the steps is
    not of the sentence in the header, which somebody then wrote by hand."""
    last = next(((at, event) for at, event in reversed(steps(ticket)[0]) if event["what"] == "waits"), None)
    if last is None or last[1].get("for") != _waiting(ticket):
        return None, None, None
    return last[1].get("on"), last[1]["at"], last[0]


def _over(board, ticket):
    """Why the wait is over, where the task waits for another one that is done by its ticket; else None. A stop is never
    over by itself."""
    on = None if _STOPPED.match(_waiting(ticket)) else _since_when(ticket)[0]
    return "%s is %s" % (on, _state(board, on)) if on and is_task_id(on) and _state(board, on) in DONE else None


def _on_whom(ticket):
    on, since, _ = _since_when(ticket)
    return "whose turn it is, is not recorded" if on is None else "on: %s, since %s" % (on, since)


def _line_of(ticket, key):
    """The line of the header that holds `key`."""
    for at, line in enumerate(ticket.raw.decode("utf-8", "replace").split("\n"), 1):
        if line.startswith(key + ":"):
            return at
    return 1


def sections(ticket):
    """Every part of the ticket whole, in its order, as it stands; what stands before the first has no heading."""
    lines = ticket.raw.decode("utf-8-sig", "replace").replace("\r\n", "\n").split("\n")
    start = [line.rstrip() for line in lines].index("---", 1) + 1
    out = [[None, start + 1, []]]
    for at, line in enumerate(lines[start:], start + 1):
        if line.startswith("## "):
            out.append([line[3:].strip(), at, []])
        elif len(out) > 1 or out[0][2]:
            out[-1][2].append(line)
        elif line.strip() and not line.startswith("# "):  # the title is handed out by itself
            out[0][1:] = [at, [line]]
    return [{"heading": heading, "line": at, "text": "\n".join(text).strip("\n")} for heading, at, text in out
            if heading is not None or "".join(text).strip()]


class Seen:
    """What git, the merge tool's lock, the reviews and the readers' transcripts say about the tasks `wanted`, looked at
    once. Nothing is written and no lock of the tickets is taken."""

    def __init__(self, place, board, wanted):
        import merge
        import record_review
        self.merge, self.review = merge, record_review
        self.place, self.board, self.faults = place, board, []
        self.config = atrio_asks._config(place.project) or {}
        self.base = _inside(place.project, board.folder)
        self.records = atrio_asks.records_folder(place.project)
        try:
            self.risky = merge.risky_patterns(self.config) or []
        except merge.Refusal as why:
            raise Stop(str(why)) from None
        wanted = {ticket.tid for ticket in wanted if not ticket.epic}
        self._ask_git(wanted)
        self.running = self._merge_that_runs()
        self._read_reviews(wanted)
        self._find_readers(wanted)

    # git
    def _ask_git(self, wanted):
        """The merges of all tasks on the main line, and what the branches of the wanted ones hold beyond it."""
        line = self.config.get("integration_branch", self.merge.BASE)
        if not atrio_paths.branch_name_ok(line) or line.translate(self.merge._FOLD).startswith("issue/"):
            raise Stop("atrio.json integration_branch is not a plain branch name outside issue/")
        refs = dict(row.split(" ", 1) for row in _git(
            self.place.project, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads",
            "refs/remotes").splitlines())
        self.main = [ref for ref in ("refs/heads/%s" % line, "refs/remotes/%s/%s" % (self.merge.REMOTE, line))
                     if ref in refs]
        if not self.main:
            self._dark("what is merged", "the main line %s is no branch here or on %s" % (line, self.merge.REMOTE))
        self.merges, self.tips, self.commits = {}, {}, {}
        for commit in self.log("--basic-regexp", "--grep=^Merge issue/T-", *self.main) if self.main else ():
            tid = commit["subject"].startswith("Merge ") and task_of(commit["subject"][len("Merge "):])
            if tid:
                self.merges.setdefault(tid, []).append(commit)  # the newest first
        for ref, sha in refs.items():
            if task_of(ref) in wanted:  # {the branch's name: its heads here and on a remote}
                self.tips.setdefault(task_of(ref), {}).setdefault(ref[ref.index("issue/"):], []).append(sha)
        if self.tips:
            # the names come as the merge tool asks for them: a merge counts by what it brings to its first parent
            found = self.log("--name-only", "--no-renames", "--diff-merges=first-parent",
                             *[ref for ref in refs if task_of(ref) in self.tips],
                             *(["--not"] + self.main if self.main else []))
            self.commits = {commit["sha"]: commit for commit in found}

    def log(self, *args):
        """The commits that `git log` names, newest first, with the paths where --name-only asks for them."""
        out = []
        text = _git(self.place.project, "log", "-z", "--no-show-signature", "--format=%x01%H%x1f%cI%x1f%P%x1f%s",
                    *args, "--")
        for piece in text.split("\0"):
            piece = piece.lstrip("\n")
            if piece.startswith("\x01"):
                head, _, name = piece[1:].partition("\n")
                sha, at, parents, subject = head.split("\x1f", 3)
                out.append({"sha": sha, "at": datetime.datetime.fromisoformat(at), "parents": parents.split(),
                            "subject": subject, "paths": [name] if name else []})
            elif piece:
                out[-1]["paths"].append(piece)
        return out

    def behind(self, shas):
        """The commits beyond the main line that `shas` hold, themselves among them."""
        found, todo = {}, list(shas)
        while todo:
            sha = todo.pop()
            if sha in self.commits and sha not in found:
                found[sha] = self.commits[sha]
                todo += found[sha]["parents"]
        return found

    def held(self, tid, branches=()):
        """The commits of these branches of a task beyond the main line; of all it has where none of them is there."""
        tips = self.tips.get(tid, {})
        return self.behind(sha for name in ([b for b in branches if b in tips] or tips) for sha in tips[name])

    def to_read(self, commits):
        return [commit for commit in commits.values() if self.asks_for_a_reading(commit)]

    def asks_for_a_reading(self, commit):
        """By the merge tool's rule: it touches a path that is not docs, or one on the list `risky`."""
        for path in commit["paths"]:
            try:
                if (atrio_paths.match_any(path, self.risky, exact=False)
                        or atrio_paths.classify(path, self.config) != "docs"):
                    return True
            except (atrio_paths.PathError, KeyError):  # KeyError: a project without lists of paths
                return True
        return False

    # the merge that runs
    def _merge_that_runs(self):
        """The line in the merge tool's lock while a run holds it, else None. The lock is tried only where a line stands
        in it, which a run that died leaves behind, and let go at once; the file is never written to."""
        lock = self.merge.RunLock
        try:
            handle = os.open(os.path.join(self.place.common, self.merge.LOCK_FILE), os.O_RDWR | getattr(os, "O_BINARY", 0))
        except FileNotFoundError:
            return None
        except OSError as exc:
            return self._dark("whether a merge runs", exc)
        try:
            label = lock._label(handle)
            if label is None:
                return None
            try:
                lock._lock(handle)
            except OSError as exc:
                return label if exc.errno in self.merge._HELD else self._dark("whether a merge runs", exc)
            lock._lock(handle, unlock=True)
            return None
        except OSError as exc:
            return self._dark("whether a merge runs", exc)
        finally:
            os.close(handle)

    def _dark(self, what, why):
        self.faults.append("%s is not known: %s" % (
            what, type(why).__name__ if isinstance(why, OSError) else why))

    def merging(self):
        """(the task whose branch goes in now or None, the Team Lead's seat or None, since when or None)."""
        import atrio_guard
        seat, branch = self.running.get("seat"), self.running.get("branch")
        return (task_of(branch) if isinstance(branch, str) else None,
                seat if atrio_guard.seat_kind(seat) else None, _moment(self.running.get("start")))

    # the reviews
    def _read_reviews(self, wanted):
        self.reviews = {tid: [] for tid in wanted}
        self.reviewed = set()  # every reader with a record of a wanted task
        where = self.records + "/reviews"
        folder = os.path.join(self.place.project, *where.split("/"))
        try:
            names = sorted(os.listdir(folder))
        except FileNotFoundError:
            return
        except OSError as exc:
            self._dark("what the readers said", exc)
            return
        for name in names:
            if not name.endswith(".md") or task_of(name.replace("issue-", "issue/", 1)) not in wanted:
                continue
            try:
                with open(os.path.join(folder, name), "rb") as handle:
                    text = handle.read().decode("utf-8")
            except (OSError, UnicodeError) as exc:
                self._dark("what %s/%s says" % (where, name), OSError() if isinstance(exc, OSError) else "no UTF-8 text")
                continue
            fields = self.merge.parse_front_matter(text)
            verdict = self.merge.read_verdict(fields)
            if not verdict:
                self.faults.append("%s/%s does not count: its header is not one of a review" % (where, name))
            elif task_of(verdict["branch"]) in wanted:
                reader = self.merge.read_reader(fields) or None
                self.reviewed.add(reader)
                self.reviews[task_of(verdict["branch"])].append(dict(
                    verdict, file="%s/%s" % (where, name), text=text.replace("\r\n", "\n"), reader=reader,
                    fields=fields, began=_moment(fields.get("began")), ended=_moment(fields.get("ended"))))

    # the readers
    def _find_readers(self, wanted):
        """The readers of the wanted tasks, by their transcripts on this computer, and how many at work are nobody's."""
        import atrio_spend
        self.readers, self.not_placed = {tid: [] for tid in wanted}, 0
        self.windows = atrio_spend.project_folder(self.place.top)
        if self.windows is None:
            self._dark("whether a reader is at work", "this computer has no transcripts of this project")
            return
        self.transcripts, complete = atrio_spend.agent_transcripts(self.windows)
        if not complete:
            self._dark("whether a reader is at work", "a folder of transcripts cannot be listed")
        try:
            kinds = self.review.reader_types(self.config)
        except self.review.Refusal as why:
            self._dark("whether a reader is at work", why)
            return
        begun = [next((_moment(event["at"]) for _, event in steps(self.board.by_id[tid])[0]
                       if event["what"] == "begun"), None) for tid in wanted]
        since = min(begun).timestamp() if begun and None not in begun else 0
        for agent, paths in self.transcripts.items() if wanted else ():
            try:
                if len(paths) != 1 or os.stat(paths[0]).st_mtime < since:
                    continue
                with open(paths[0][:-len(".jsonl")] + ".meta.json", encoding="utf-8") as handle:
                    if json.load(handle).get("agentType") not in kinds:
                        continue
            except (OSError, ValueError, AttributeError):
                continue  # not known to be a reader
            first = next((rec for _, rec in atrio_spend.read_records(paths[0])), {})
            words = json.dumps(first.get("message"))
            branches = {name.rstrip("./") for name in re.findall(r"issue/T-[0-9]+[\w./-]*", words)}
            named = {number for number in map(task_of, branches) if number}
            if len(named) != 1:
                self.not_placed += since > 0 and agent not in self.reviewed
            elif named <= wanted:
                self.readers[named.pop()].append((agent, branches))
        self.told = {agent: self.review.told(self.transcripts[agent][0])
                     for agent in {a for some in self.readers.values() for a, _ in some} | self.reviewed
                     if len(self.transcripts.get(agent, ())) == 1}
        for records in self.reviews.values():
            for record in records:
                if record["ended"] is None and record["reader"] in self.told:  # from before the line `ended`
                    record["ended"] = self.review.ended_of(record["fields"], self.told[record["reader"]])
                    record["told"] = True

    def answers(self, tid):
        """The reviews that answer: a pass of stage 1 is a reading that was only begun."""
        return [r for r in self.reviews[tid] if r["stage"] == 2 or r["verdict"] == "FAIL"]

    def at_work(self, tid):
        """[(reader, since when, last sign, the branches it was told)] of each reader who was asked something that no
        record answers yet."""
        out = []
        for agent, branches in self.readers.get(tid, ()):  # an epic has none
            told = self.told[agent]
            began = self.review.began_after(told, [r["ended"] for r in self.reviews[tid] if r["reader"] == agent])
            # of a head a reader gives one answer: a word after it, such as thanks, begins no reading
            held = self.held(tid, branches).keys()
            if began and not any(r["reader"] == agent and held <= self.behind([r["head"]]).keys()
                                 for r in self.answers(tid)):
                out.append((agent, began, told.last, branches))
        return sorted(out, key=lambda reader: reader[1])


def _short(reader):
    return reader and reader[:8]


def _step(ticket, seen):
    """The step a task in work is in: the first row of the table in docs/task-data.md that is true."""
    tid, source = ticket.tid, "%s/%s" % (seen.base, ticket.where)
    beside = source[:-len(".md")] + STEPS

    def step(name, since, source, **more):
        return _fact(dict({"step": name, "since": _utc(since)}, **more), source)

    # what a program sees happening now comes before what somebody wrote down
    merging, _, started = seen.merging() if seen.running else (None, None, None)
    if merging == tid:
        return step("going in", started, "merge lock")
    waits, merged, down = _waiting(ticket), seen.merges.get(tid, [None])[0], None
    if waits is not None:
        _, since, at = _since_when(ticket)
        down = _moment(since)
        waiting = step("waiting", down, "%s:%d" % ((beside, at) if at else (source, _line_of(ticket, "waits"))))
        if _STOPPED.match(waits):  # a reader who was sent home would seem to read for ever
            return waiting
    ends = [end for end in (merged and merged["at"], down) if end]
    readers = [(agent, began, sign) for agent, began, sign, branches in seen.at_work(tid)
               if all(sign > end for end in ends + [c["at"] for c in seen.to_read(seen.held(tid, branches))])]
    if readers:
        return step("being read", readers[0][1], "reader", readers=[
            {"reader": _short(agent), "began": _utc(began), "last_sign": _utc(sign)} for agent, began, sign in readers])
    if waits is not None:
        return waiting
    if merged and all(commit["at"] <= merged["at"] for commit in seen.held(tid).values()):
        return step("in", merged["at"], "commit " + merged["sha"])
    def when(record):  # without a time, which an old record lacks where its transcript is not, by what was read
        at = record["ended"] or seen.commits.get(record["head"], {}).get("at")
        return at.timestamp() if at else 0

    records = seen.answers(tid)
    if records:
        # what was read last says which branch counts: a task may have others, for a trial or from before
        branch = max(records, key=when)["branch"]
        own = seen.held(tid, [branch])
        wants = seen.to_read(own)
        newest = list({record["reader"] or record["file"]: record for record in sorted(records, key=when)
                       if record["branch"] == branch}.values())  # each reader's own
        passed = [record for record in newest if record["verdict"] != "FAIL"]

        def answered(fail):
            """Whether as many as the task needs have passed a later change: its own reader may be gone. Where the
            branch was made anew without the commit that failed, every pass it still holds is a later one."""
            later = [commit["sha"] for commit in wants if commit["sha"] not in seen.behind([fail["head"]])]
            heads = [seen.behind([record["head"]]) for record in passed if record["head"] in own]
            return sum(fail["head"] not in own or fail["head"] in held and any(sha in held for sha in later)
                       for held in heads) >= (2 if ticket.head.get("risky") == "yes" else 1)

        late = max(newest, key=when)
        if not all(answered(record) for record in newest if record["verdict"] == "FAIL"):
            return step("being fixed", late["ended"], late["file"])
        late = max(passed, key=when)
        read = seen.behind([late["head"]])
        after = [commit for commit in wants if commit["sha"] not in read]
        if after:
            first = min(after, key=lambda commit: commit["at"])
            return step("changed after reading", first["at"], "commit " + first["sha"])
        if ticket.head.get("risky") == "yes" and len(passed) == 1:
            return step("read once", late["ended"], late["file"])
        if seen.running:
            return step("waiting for its turn", max(filter(None, (late["ended"], started)), default=None), "merge lock")
        return step("read", late["ended"], late["file"])
    begun = next(((at, event) for at, event in reversed(steps(ticket)[0]) if event["what"] in ("begun", "goes on")), None)
    if begun is None:
        return step("being built", None, "%s:%d" % (source, _line_of(ticket, "state")))
    return step("being built", _moment(begun[1]["at"]), "%s:%d" % (beside, begun[0]))


def _what_for(ticket, seen, step):
    """What a task waits for, on whom and since when, as a fact."""
    source = "%s/%s" % (seen.base, ticket.where)
    if ticket.state == "in work" and _waiting(ticket) is not None:
        on, since, at = _since_when(ticket)
        value, over = {"for": _waiting(ticket), "on": on, "since": since}, _over(seen.board, ticket)
        return _fact(dict(value, over=over) if over else value, "%s:%d" % (
            (source[:-len(".md")] + STEPS, at) if at else (source, _line_of(ticket, "waits"))))
    if step["recorded"] and step["value"]["step"] == "waiting for its turn":
        tid, seat, _ = seen.merging()
        return _fact({"for": "%s is running, and only one merge runs at a time" % (
            "The merge of %s" % tid if tid else "Another merge"), "on": seat, "since": step["value"]["since"]}, "merge lock")
    needs = _waits(seen.board, ticket) if ticket.state == "planned" else ""
    if needs:
        return _fact({"for": "It needs %s" % needs, "on": needs.split(" ", 1)[0], "since": None},
                     "%s:%d" % (source, _line_of(ticket, "needs")))
    return UNKNOWN


def _about(ticket, seen):
    """One ticket, as both forms of `data` give it."""
    out = {"tid": ticket.tid, "epic": ticket.folder if not ticket.epic and is_epic_id(ticket.folder) else None,
           "title": ticket.title, "state": ticket.state or None, "private": hidden(ticket)}
    if hidden(ticket):
        return dict(out, seat=HIDDEN, step=HIDDEN, waiting=HIDDEN)
    source = "%s/%s" % (seen.base, ticket.where)
    working = ticket.state == "in work" and not ticket.epic
    seat = _seat_of(ticket) if not ticket.epic else None
    step = _step(ticket, seen) if working else UNKNOWN
    return dict(out, seat=_fact(seat, "%s:%d" % (source, _line_of(ticket, "seat"))) if seat else UNKNOWN, step=step,
                waiting=_what_for(ticket, seen, step) if not ticket.epic else UNKNOWN)


def _seats(board, seen):
    """Every Team Lead's seat that has a file or a task in work, with all it has in work, and its window's last sign."""
    import atrio_guard
    try:
        found = atrio_guard.read_seats(seen.place.top)
    except atrio_guard.Refuse as why:
        seen._dark("who is on duty", "the seat files cannot be listed")
        found = []
    tasks = {name: [] for name, _, _ in found if atrio_guard.seat_kind(name) == "tl"}
    for _, ticket in _in_order(board):
        if ticket is not None and ticket.state == "in work" and _seat_of(ticket):
            tasks.setdefault(_seat_of(ticket), []).append(ticket.tid)
    windows = {name: record["session_id"] for name, record, _ in found if record is not None}
    out = []
    for name in sorted(tasks):
        sign = UNKNOWN
        if seen.windows and re.fullmatch(r"[A-Za-z0-9-]+", windows.get(name, "")):
            try:
                sign = _fact(_utc(datetime.datetime.fromtimestamp(
                    os.stat(os.path.join(seen.windows, windows[name] + ".jsonl")).st_mtime, datetime.timezone.utc)), "session")
            except OSError:
                pass
        out.append({"seat": name, "last_sign": sign, "tasks": tasks[name]})
    return out


def _planned(board):
    """The planned tasks in the queue's order."""
    return [ticket for _, ticket in _in_order(board) if ticket is not None and ticket.state == "planned"]


def data(place, tid=None):
    """All that is recorded about the project's tasks, or about one ticket."""
    board = Board(place.folder)
    found = faults(board, place.project)[0]
    one = _one(board, tid) if tid else None
    working = [t for t in board.tickets if not t.epic and t.state == "in work"]
    seen = Seen(place, board, [t for t in ([one] if one else working) if not hidden(t)])
    for ticket in [one] if one else board.tickets:
        unread = 0 if hidden(ticket) else steps(ticket)[1]
        if unread:
            seen.faults.append("%s: %d line%s of its steps cannot be read" % (ticket.tid, unread, "s" * (unread > 1)))
    try:
        project = atrio_asks.project_name(place.project)
    except Stop:
        project = os.path.basename(place.top)
    out = {"form": FORM, "at": _now(), "project": project}
    told = _of_the_header(board, found)
    if one:
        return dict(out, **_one_task(one, board, seen, found), faults=told + seen.faults)
    paused, running = _paused(place.folder), None
    if seen.running:
        task, seat, since = seen.merging()
        branch = seen.running.get("branch")
        secret = task in board.by_id and hidden(board.by_id[task])
        running = {"branch": branch if isinstance(branch, str) and not secret else None, "task": task, "seat": seat,
                   "since": _utc(since)}
    order = [board.by_id[t] for t in dict.fromkeys(
        [t for entry in _entries(board) for t in [entry] + (
            board.by_id[entry].tasks() if entry in board.by_id and board.by_id[entry].epic else [])]
        + [t.tid for t in board.tickets]) if t in board.by_id]
    return dict(out, queue={
        "paused": UNKNOWN if paused is None else _fact(paused, "%s/%s" % (seen.base, PAUSED)),
        "next": [t.tid for t in _planned(board)]}, merge=running, seats=_seats(board, seen),
        tasks=[_about(t, seen) for t in order], readers_not_placed=seen.not_placed, faults=told + seen.faults)


def _named_tickets(board, tids):
    return [{"tid": t, "title": board.by_id[t].title if t in board.by_id else None,
             "state": (board.by_id[t].state or None) if t in board.by_id else None} for t in tids]


def _one_task(ticket, board, seen, found):
    out = dict(_about(ticket, seen), header=dict(ticket.head))
    if ticket.epic:
        out["tasks"] = [] if hidden(ticket) else _named_tickets(board, ticket.tasks())
    if hidden(ticket):
        return dict(out, parts=[], place=HIDDEN, needs=[], timeline=[], readings=[], commits=[], merge=HIDDEN, designs=[],
                    result=HIDDEN, acceptance=HIDDEN, ceo_answer=HIDDEN)
    parts, source = sections(ticket), "%s/%s" % (seen.base, ticket.where)
    planned = [t.tid for t in _planned(board)]
    merges = seen.merges.get(ticket.tid, [])
    commits = seen.held(ticket.tid)
    for merged in merges:
        commits[merged["sha"]] = merged
        if len(merged["parents"]) > 1:
            commits.update((c["sha"], c) for c in seen.log("%s..%s" % tuple(merged["parents"][:2])))

    def part(heading):
        text = [p for p in parts if p["heading"] == heading]
        return _fact("\n\n".join(p["text"] for p in text), "%s:%d" % (source, text[0]["line"])) if text else UNKNOWN

    accepted = part("Acceptance")
    answers = _ceo_lines(accepted["value"]) if accepted["recorded"] else ""
    return dict(
        out, parts=parts, needs=_named_tickets(board, ticket.needs()),
        place=_fact({"number": planned.index(ticket.tid) + 1, "of": len(planned),
                     "blocked_by": _blocks(board, ticket, None, found)}, "queue")
        if ticket.tid in planned else UNKNOWN,
        timeline=_timeline(ticket, seen),
        readings=[{"reader": _short(r["reader"]), "head": r["head"], "stage": r["stage"], "verdict": r["verdict"],
                   "must_fix": r["must_fix"], "began": _utc(r["began"]), "ended": _utc(r["ended"]), "file": r["file"],
                   "text": r["text"]} for r in seen.reviews.get(ticket.tid, ())],
        commits=[{"sha": c["sha"], "at": _utc(c["at"]), "subject": c["subject"]}
                 for c in sorted(commits.values(), key=lambda c: c["at"])],
        merge=_fact({"commit": merges[0]["sha"], "at": _utc(merges[0]["at"])}, "commit " + merges[0]["sha"])
        if merges else UNKNOWN,
        designs=_designs(seen, [p["text"] for p in parts if p["heading"] == "Design"]),
        result=part("Result"), acceptance=accepted,
        ceo_answer=_fact(answers, accepted["source"]) if answers else UNKNOWN)


def _ceo_lines(text):
    """The entries of `Acceptance` that begin with the CEO, each with its further lines."""
    out, inside = [], False
    for line in text.split("\n"):
        if re.match(r"[-*+ ]*\**(?:The CEO\b|Is it what the CEO meant)", line):
            inside = True
        elif not line.startswith((" ", "\t")) or not line.strip():
            inside = False
        if inside:
            out.append(line)
    return "\n".join(out)


def _designs(seen, texts):
    """Each page under docs/ that the part `Design` names and that is there."""
    project = seen.place.project
    out, docs = [], os.path.realpath(os.path.join(project, "docs"))
    for name in dict.fromkeys(re.findall(r"(?<![\w./-])docs/[\w./-]+\.md(?!\w)", "\n".join(texts))):
        path = os.path.realpath(os.path.join(project, *name.split("/")))
        if os.path.normcase(path).startswith(os.path.normcase(docs) + os.sep) and os.path.isfile(path):
            try:
                out.append({"file": name, "text": atrio_asks._plain(atrio_asks._read(path))})
            except Stop:  # its words name the whole path
                seen._dark("what %s says" % name, "it cannot be read as UTF-8 text")
    return out


def _state_changes(ticket, seen):
    """What git still knows of the line `state:`, oldest first: [(moment, event, commit)]. The time is the commit's."""
    text = _git(seen.place.project, "log", "--reverse", "--full-history", "--no-show-signature", "-p", "-U0",
                "--no-renames", "--no-color", "--no-ext-diff", "--no-textconv", "--format=%x01%H %cI", "-G^state:", "HEAD",
                "--", ":(top,glob)%s/**/%s.md" % (_inside(seen.place.top, seen.board.folder), ticket.tid))
    out, last, commit = [], None, None
    for line in text.split("\n"):
        if line.startswith("\x01"):
            commit = line[1:].split(" ", 1)
        match = re.match(r"\+state:[ \t]*(.*?)\s*\Z", line)
        if match and match.group(1) in STATES and match.group(1) != last:
            moment = datetime.datetime.fromisoformat(commit[1])
            if last is None:
                out.append((moment, "made", commit[0]))
            last = match.group(1)
            if last != "planned":
                out.append((moment, "begun" if last == "in work" else last, commit[0]))
    return out


def _timeline(ticket, seen):
    """What happened to the task and when, oldest first. Where the steps and git both know an event, the steps count."""
    rows = []

    def add(moment, what, by, exact, source, **more):
        if moment is not None:
            rows.append((moment, dict({"at": _utc(moment), "what": what, "by": by, "exact": exact, "source": source}, **more)))

    source = "%s/%s" % (seen.base, ticket.where)
    known = []
    for at, event in steps(ticket)[0]:
        known.append((_moment(event["at"]), event["what"]))
        add(known[-1][0], event["what"], event.get("seat"), True, "%s:%d" % (source[:-len(".md")] + STEPS, at),
            **{key: event[key] for key in ("for", "on", "went") if key in event})
    for moment, what, sha in _state_changes(ticket, seen):
        same = next((k for k in known if k[1] == what and k[0] <= moment), None)  # the commit follows the step
        if same:
            known.remove(same)
        else:
            add(moment, what, None, False, "commit " + sha)
    records = seen.reviews.get(ticket.tid, ())
    added = {}
    if any(record["ended"] is None for record in records):  # from before the line `ended`, and no transcript here
        for commit in seen.log("--diff-filter=A", "--name-only", "--no-renames", "HEAD", "--", seen.records + "/reviews"):
            added.update((path, commit) for path in commit["paths"])
    for record in records:
        more = {"reader": _short(record["reader"]), "head": record["head"]}
        add(record["began"], "reading began", None, True, record["file"], **more)
        commit = added.get(record["file"])
        origin = "commit " + commit["sha"] if commit else ""
        if record["ended"]:
            origin = "reader" if record.get("told") else record["file"]
        add(record["ended"] or (commit and commit["at"]), "reading ended", None, record["ended"] is not None, origin,
            verdict=record["verdict"], **more)
    for agent, began, _, _ in seen.at_work(ticket.tid) if ticket.state == "in work" else ():
        add(began, "reading began", None, True, "reader", reader=_short(agent))
    for merged in seen.merges.get(ticket.tid, ()):
        add(merged["at"], "in", None, True, "commit " + merged["sha"])
    return [row for _, row in sorted(rows, key=lambda row: row[0])]


# --------------------------------------------------------------------------------------------------------- new

# top: the top folder of the repository, where the seat files are; common: git's own folder, which holds the lock
Place = collections.namedtuple("Place", "project folder top common")


def main_checkout(project, folder):
    """The Place of a command. Raise Stop in a linked worktree, and for a folder of tickets in another checkout: the
    queue, its switch and the seats are those of the main checkout."""
    own, common, top = _git(project, "rev-parse", "--git-dir", "--git-common-dir", "--show-toplevel").splitlines()
    own, common = (os.path.normcase(os.path.realpath(os.path.join(project, path))) for path in (own, common))
    if own != common:
        raise Stop("this is a worktree: the tickets are made, queued and taken in the main checkout (--project)")
    if not os.path.isdir(folder):  # else a mistyped or not yet moved folder would start at 1 again
        raise Stop("there is no folder %s: make it, or name another with --folder" % folder)
    if not os.path.samefile(top, atrio_asks._find_project(os.path.realpath(folder)) or os.sep):
        raise Stop("%s lies in another checkout than the project: name that one with --project" % folder)
    return Place(project, folder, top, common)


def may_make(top):
    """Raise Stop unless this shell may make a ticket: the CTO's window, told by the seat files as the asks do."""
    try:
        import atrio_guard  # the one reader of seat files
        seats = atrio_guard.read_seats(top)
    except Exception as exc:  # noqa: BLE001 - a seat that cannot be judged is not the CTO's
        raise Stop("the seat files cannot be judged (%s)" % type(exc).__name__) from None
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    for name, record, problem in seats:
        if name == "cto":
            if problem:
                raise Stop("the CTO's seat file %s: type the CTO's role command in its window"
                           % atrio_guard.UNREADABLE[problem])
            if not session or record["session_id"] != session:
                raise Stop("the CTO's seat file names another session than this one: only the CTO makes tickets")
        elif session and record is not None and record["session_id"] == session:
            raise Stop("this window holds the seat %s: only the CTO makes tickets" % name)


def _git(project, *args):
    try:
        done = atrio_paths.run_git(args, cwd=project, capture_output=True, timeout=GIT_TIMEOUT)
    except (OSError, subprocess.SubprocessError) as exc:
        raise Stop("git failed (%s), so nothing was done" % type(exc).__name__) from None
    if done.returncode:
        raise Stop("git %s failed, so nothing was done: %s" % (
            args[0], " ".join(done.stderr.decode("utf-8", "replace").split())[:200] or "exit %d" % done.returncode))
    return done.stdout.decode("utf-8", "replace")


def next_number(project, folder, prefix):
    """One more than every `<prefix>-<n>` in the folder's names and texts now, and in any commit of any branch that
    holds the folder, a ticket or a BACKLOG.md, under whatever path."""
    if _git(project, "rev-parse", "--is-shallow-repository").strip() != "false":
        raise Stop("this is a shallow clone: the used numbers are not all in its history")
    _git(project, "rev-parse", "--verify", "HEAD")
    history = _git(project, "-c", "core.quotePath=false", "log", "--all", "--full-history", "-m", "-p",
                   "--no-renames", "--no-color", "--no-ext-diff", "--no-textconv", "--text", "--no-relative",
                   "--format=", "--",
                   os.path.realpath(folder), *NUMBERED)
    seen = [re.sub(r"(?m)^[+-]", " ", history)]
    for here, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(here, name)
            seen.append(name)
            try:
                with open(path, "rb") as handle:
                    seen.append(handle.read().decode("utf-8", "replace"))
            except OSError as exc:
                raise Stop("cannot read %s (%s), so its numbers are not known" % (path, type(exc).__name__)) from None
    used = re.findall(r"(?<![A-Za-z0-9_-])%s-([0-9]{1,9})(?![A-Za-z0-9_])" % prefix, "\n".join(seen))
    return max(map(int, used), default=0) + 1


def approved_text(text, epic):
    """(objective or None, key results or None): only what stands once and in a known form. Nothing is made up."""
    lines = text.replace("\r\n", "\n").split("\n")

    def places(label):
        found, heading = [], ""
        for at, line in enumerate(lines):
            bold = re.match(r"\*\*%s:\*\*[ \t]*(.*)\Z" % label, line)
            if bold or line.strip() == "## " + label:
                block = [bold.group(1)] if bold else []
                for more in lines[at + 1:]:
                    if more.startswith("#") or more.startswith("**"):
                        break
                    if more.strip():
                        block.append(more)
                    elif any(b.strip() for b in block):
                        break
                found.append((heading, [b.strip() for b in block if b.strip()]))
            if line.startswith("#") and line.strip() != "## " + label:
                heading = line
        if len(found) != 1 or set(re.findall(r"TE-[0-9]+", found[0][0])) - {epic}:
            return []
        return found[0][1]

    aim, results = places("Objective"), places("Key results")
    objective = _squeeze(" ".join(aim)) or None
    items = []
    if results and results[0].startswith("(1)"):
        pieces = re.split(r"(?:\A|\s)\(([1-9])\)\s+", _squeeze(" ".join(results)))[1:]
        if pieces[0::2] == [str(n) for n in range(1, len(pieces) // 2 + 1)]:
            items = pieces[1::2]
    else:
        for line in results:
            match = _ITEM.match(line)
            if match:
                items.append(match.group(1))
            elif items:
                items[-1] += " " + line
    return objective, [_squeeze(i) for i in items] if 2 <= len(items) <= 4 else None


def _find_approval(project, given):
    """(the name the ticket holds, the file's text) for --approved."""
    for path in [os.path.abspath(given)] + _approval_paths(project, given):
        if os.path.isfile(path):
            break
    else:
        raise Stop("there is no file %s" % given)
    path = os.path.realpath(path)
    decisions = os.path.realpath(os.path.join(project, *atrio_asks.records_folder(project).split("/"), "decisions"))
    if os.path.normcase(os.path.dirname(path)) == os.path.normcase(decisions):
        name = os.path.basename(path)
    else:
        try:
            name = os.path.relpath(path, os.path.realpath(project)).replace(os.sep, "/")
        except ValueError:  # another drive
            name = ".."
        if name == ".." or name.startswith("../"):
            raise Stop("the approval file is outside the project")
    if any(c in name for c in ",[]<>\t") or _CONTROL.search(name):
        raise Stop("the approval file's name holds a character that the header cannot")
    return name, atrio_asks._read(path)


def _form(tid, title, epic, today, approved=None, objective=None, results=None, asked=False):
    head = ["---", "kind: task", "tid: %s" % tid]
    if tid.startswith("TE-"):
        head += ["type: epic", "state: planned",
                 "approved: %s" % (approved or "<the decision file that approves it>"), "tasks: []"]
        aim = objective or "<what we want to achieve, one sentence>"
        rows = results or ["<first key result, checked with yes or no>", "<second key result>"]
        done = "<what must be finished>"
    else:
        head += ["type: <feature, bug, cleanup, docs or research>", "state: planned",
                 "helps: %s" % ("<%s.n: the key result it helps>" % epic if epic else "none"),
                 "size: <complexity 1-3 x extensiveness 1-3>", "risky: <yes or no>",
                 "needs: <[] or the tasks it waits for>"]
        if asked and not epic:
            head.append("from: <the file that %s wrote, or %s what was promised>" % (RECORD_BY, REPAIR))
        aim = "<what we want to achieve, one sentence>"
        rows = ["<a key result, checked with yes or no>"]
        done = ("The common list (tests green, review passed, merged, docs true, cleaned up), and:\n"
                "- [ ] <what is special to this task; take the line out if nothing is>")
    head += ["private: no", "made: %s" % today, "---", "# %s: %s" % (tid, title), "",
             "## Objective", aim, "", "## Key results"]
    head += ["%d. %s" % (n, row) for n, row in enumerate(rows, 1)]
    return "\n".join(head + ["", "## Definition of done", done]) + "\n"


def _with_task(path, tid):
    """The epic's text with `tid` at the end of its `tasks:` list; every other byte as it was."""
    text = atrio_asks._read(path)
    lines = text.split("\n")
    end = next((at for at in range(1, len(lines)) if lines[at].rstrip() == "---"), 0)
    for at in range(1, end):
        match = re.match(r"(tasks:[ \t]*\[)([^\[\]]*)(\][ \t\r]*)\Z", lines[at])
        if match:
            inside = match.group(2).rstrip().rstrip(",")
            lines[at] = match.group(1) + (inside + ", " if inside.strip() else "") + tid + match.group(3)
            return "\n".join(lines)
    raise Stop("%s has no line `tasks: [...]` in its header; nothing was written" % path)


@contextlib.contextmanager
def _one_run(common):
    """One writer at a time, so that two never take one number or one task, or lose each other's line in a ticket."""
    path = os.path.join(common, LOCK)
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        raise Stop("another `new`, `take`, `wait` or `built` runs: try again; if none runs, one was cut off: "
                   "delete %s" % path) from None
    try:
        yield
    finally:
        os.remove(path)


def _replace(path, text):
    """The file that is there holds `text`, or stays as it was; no temporary file is left (atrio_asks' writer leaves
    one on Windows when the file is read-only)."""
    path = os.path.realpath(path)
    mode = os.stat(path).st_mode & 0o777
    handle, temp = tempfile.mkstemp(prefix=".tasks-", suffix=".tmp", dir=os.path.dirname(path))
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(text.encode("utf-8"))
            out.flush()
            os.fsync(out.fileno())
        os.chmod(temp, mode)
        for attempt in range(20):  # Windows refuses the rename while a reader holds the file open
            try:
                os.replace(temp, path)
                break
            except PermissionError:
                if attempt == 19:
                    raise
                time.sleep(0.05)
    finally:
        if os.path.lexists(temp):
            os.chmod(temp, 0o600)  # Windows removes no read-only file
            os.remove(temp)


def new(project, folder, kind, title, epic=None, approved=None):
    """Make one ticket; the lines to print."""
    title = title.strip()
    if not title or "\t" in title or _CONTROL.search(title) or _GAP.match(title):
        raise Stop("the title is one line of words, without control characters")
    if kind == "epic" and epic:
        raise Stop("an epic is in no epic: --in is for a task")
    if kind == "task" and approved:
        raise Stop("--approved is for an epic")
    place = main_checkout(project, folder)
    may_make(place.top)
    name = text = None
    day = word_day(project)
    today = datetime.date.today().isoformat()
    asked = day is not None and today >= day
    if approved:
        name, text = _find_approval(project, approved)
        if asked:
            body, why = record_of(project, name, directive=True)
            if body is None:
                raise Stop("an epic enters only on the CEO's final word: %s; nothing was written" % why)
            text = body
    home = None
    if epic:
        if not is_epic_id(epic):
            raise Stop("--in takes an epic's number TE-<n>")
        home = os.path.join(folder, epic, epic + ".md")
        if not os.path.isfile(home):
            raise Stop("there is no ticket %s/%s.md" % (epic, epic))
    prefix = "TE" if kind == "epic" else "T"
    with _one_run(place.common):
        tid = "%s-%d" % (prefix, next_number(project, folder, prefix))
        where = "%s/%s.md" % (tid if kind == "epic" else epic or SINGLE, tid)
        path = os.path.join(folder, *where.split("/"))
        listed = _with_task(home, tid) if home else None  # refused before anything is written
        objective = results = None
        if text is not None:
            objective, results = approved_text(text, tid)
            if _CONTROL.search("".join([objective or ""] + (results or []))):
                raise Stop("the approval file's text holds a control character; nothing was written")
        try:
            atrio_asks._write(path, _form(tid, title, epic, today, name, objective, results, asked), new=True)
        except FileExistsError:
            raise Stop("%s is there already; nothing was written" % where) from None
        if listed is not None:
            try:
                _replace(home, listed)
            except BaseException as exc:  # an interrupt takes the ticket back too
                why = "%s/%s.md could not be written (%s)" % (epic, epic, type(exc).__name__)
                try:
                    os.remove(path)
                except OSError as again:
                    raise Stop("%s, and the new ticket could not be taken back (%s): %s is written and %s is not in "
                               "%s's tasks; delete the file or add the number to the `tasks:` line by hand"
                               % (why, type(again).__name__, where, tid, epic)) from None
                raise Stop("%s, so the new ticket was taken back; nothing was written" % why) from None
    out = ["written %s: fill in the gaps <...>, then run check" % where]
    if listed is not None:
        out.append("added %s at the end of %s's tasks" % (tid, epic))
    elif os.path.exists(os.path.join(folder, BACKLOG)):
        out.append("add %s to %s, in its place in the order" % (tid, BACKLOG))
    if text is not None:
        for what, got in (("the objective", objective), ("the key results", results)):
            out.append("%s: %s" % (what, "copied word for word from %s" % name if got else
                                   "not found for certain in %s; the gap is left" % name))
    return out


# -------------------------------------------------------------------------------------------------------- main

def _parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", help="the project root (default: the git root above the current folder)")
    common.add_argument("--folder", help="the tickets' folder (default: %s in the project's board folder)" % TICKETS)
    parser = argparse.ArgumentParser(prog="atrio_tasks.py", description="Task tickets and their queue.")
    subs = parser.add_subparsers(dest="command", required=True)
    one = subs.add_parser("new", parents=[common], help="make the next ticket")
    one.add_argument("kind", choices=("epic", "task"))
    one.add_argument("title")
    one.add_argument("--in", dest="epic", metavar="TE-n", help="the epic the task belongs to")
    one.add_argument("--approved", metavar="FILE", help="the decision file that approves the epic")
    subs.add_parser("check", parents=[common], help="say what is wrong in the tickets")
    one = subs.add_parser("show", parents=[common], help="show a ticket, an epic, or all")
    one.add_argument("tid", nargs="?")
    subs.add_parser("queue", parents=[common], help="the next ten tasks and what blocks each")
    one = subs.add_parser("next", parents=[common], help="the next task that can be taken")
    one.add_argument("tid", nargs="?", metavar="TE-n")
    one = subs.add_parser("take", parents=[common], help="take a task (Team Lead)")
    one.add_argument("tid", metavar="T-n")
    one.add_argument("--named", action="store_true", help="the CEO named this task: take it in a pause")
    one.add_argument("--go", metavar="WORDS", help="for a stopped task: who said go on, and their words")
    one = subs.add_parser("wait", parents=[common], help="put a task down that only somebody else can move on")
    one.add_argument("tid", metavar="T-n")
    one.add_argument("what", help="what it waits for; begin with `stopped:` when it was stopped")
    one.add_argument("--on", metavar="WHOM", help="whose turn it is: %s, a Team Lead's seat, or T-n" % ", ".join(WHOM))
    one = subs.add_parser("built", parents=[common], help="a task is built (Team Lead), or an epic (CTO)")
    one.add_argument("tid", metavar="T-n|TE-n")
    one.add_argument("--went", metavar="2x2", help="how large the task really was")
    one = subs.add_parser("pause", parents=[common], help="pause the queue (CTO)")
    one.add_argument("reason")
    one.add_argument("--ceo", metavar="WORDS", help="the CEO's words, when another role pauses it for the CEO")
    subs.add_parser("go", parents=[common], help="end the pause (CTO)")
    one = subs.add_parser("data", parents=[common], help="all that is recorded, as JSON")
    one.add_argument("tid", nargs="?", metavar="T-n|TE-n")
    return parser


def tickets_folder(project):
    """The tickets' folder under the project, from the place of its records."""
    folder = atrio_asks.records_folder(project)  # refuses a config that cannot be read
    branch = atrio_paths.records_place(atrio_asks._config(project))[0]
    if branch is not None:
        raise Stop("this project keeps its records on the branch %s, and tickets are read and written in the checkout "
                   "only: keep the records on the integration branch to use this program" % branch)
    return folder + "/" + TICKETS


def _run(args, project, folder):
    """The lines of one command that needs the main checkout."""
    place = main_checkout(project, folder)
    if args.command == "take":
        return take(place, args.tid, args.named, args.go)
    if args.command == "wait":
        return wait(place, args.tid, args.what, args.on)
    if args.command == "built":
        return built(place, args.tid, args.went)
    if args.command == "pause":
        return pause(place, args.reason, args.ceo)
    if args.command == "go":
        return go_on(place)
    board = Board(folder)
    found = faults(board, project)[0]
    seat = _seat_if_known(place.top)  # reading is for all
    out = queue(board, seat, found) if args.command == "queue" else next_task(board, seat, found, args.tid)
    return out + (["", "faults in the tickets: %d, so this may be wrong: run check" % len(found)] if found else [])


def main(argv):
    try:
        args = _parser().parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    project = os.path.abspath(args.project) if args.project else atrio_asks._find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        print("atrio_tasks: no project folder found", file=sys.stderr)
        return 2
    try:
        place = tickets_folder(project)
        folder = os.path.normpath(os.path.join(project, args.folder or place))
        if args.command == "new":
            print("\n".join(new(project, folder, args.kind, args.title, args.epic, args.approved)))
            return 0
        if args.command == "data":
            found = data(main_checkout(project, folder), args.tid)
            print(_CONTROL.sub(lambda m: "\\u%04x" % ord(m.group()), json.dumps(found, ensure_ascii=False)))
            return 0
        if args.command not in ("check", "show"):
            print("\n".join(map(visible, _run(args, project, folder))))
            return 0
        board = Board(folder)
        found, notes = faults(board, project)
        if args.command == "check":
            print("\n".join(list(map(visible, found + notes)) + ["%d tickets, %s" % (
                len(board.tickets), "%d fault%s" % (len(found), "s" * (len(found) > 1)) if found else "no fault")]))
            return 1 if found else 0
        print("\n".join(map(visible, show(board, args.tid))))
        if found:
            print("\nfaults in the tickets: %d, so this may be wrong: run check" % len(found))
        return 0
    except Stop as why:
        print("atrio_tasks: %s" % "\n".join(map(visible, str(why).split("\n"))), file=sys.stderr)
        return 1
    except OSError as exc:
        print("atrio_tasks: a file could not be read or written (%s)" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
