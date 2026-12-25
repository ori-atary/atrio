"""Task tickets: make one, check them all, show where an epic stands.

    atrio_tasks.py new epic "<title>" [--approved FILE]   the next TE number and a form to fill in (CTO only)
    atrio_tasks.py new task "<title>" [--in TE-n]         the next T number; with --in at the end of the epic's tasks
    atrio_tasks.py check                                  what is wrong in the tickets; exit 1 on a fault
    atrio_tasks.py show [T-n | TE-n]                      one ticket, one epic, or all epics in order

Every command takes --project DIR (default: the git root above the current folder) and --folder DIR, the tickets'
folder (default: board/tasks, under the project). The folder holds BACKLOG.md (the order), <epic>/<epic>.md,
<epic>/<task>.md and single/<task>.md. docs/tasks.md says the form.

The program commits nothing and sends nothing. It writes only for `new`: one new file, never over an existing one, and
with --in the epic's `tasks:` line, both or neither. A number is one higher than every number of its kind in the
folder's files and in the git history of every ticket and BACKLOG.md wherever it lay, so without that history `new`
refuses. While `new` runs it holds a lock file in the repository's git folder.
"""
import argparse
import contextlib
import datetime
import os
import re
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import atrio_asks  # noqa: E402 - the whole-file write that never replaces, and the records folder
import atrio_paths  # noqa: E402

Stop = atrio_asks.Stop

FOLDER = "board/tasks"  # the one place that names the tickets' folder
BACKLOG = "BACKLOG.md"
SINGLE = "single"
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
         "waits", "went", "was", "seat") + TASK_ONLY  # the fourth line's last four: a later program writes them
MUST_PARTS = ("Objective", "Key results", "Definition of done")
FULL_PARTS = ("Today", "Proof", "Out of scope")
FULL_FIELDS = ("area", "not")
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
# every control character but the tab, and what turns the text's direction or breaks a line as one would
_CONTROL = re.compile(r"[\x00-\x08\x0a-\x1f\x7f-\x9f\u061c\u200e\u200f\u2028-\u202e\u2066-\u2069]")
_ITEM = re.compile(r"\s*[0-9]+[.)]\s+(.*)\Z")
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
        self.faults, self.broken = [], None
        try:
            with open(path, "rb") as handle:
                text = handle.read().decode("utf-8-sig")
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
            elif match.group(1) in self.head:
                self.faults.append((match.group(1), "stands twice in the header"))
            else:
                self.head[match.group(1)] = (match.group(2) or "").strip()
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

    def needs(self):
        return read_list(self.head.get("needs", "")) or []

    def tasks(self):
        return read_list(self.head.get("tasks", "")) or []


class Board:
    """All tickets of one folder, and the order."""

    def __init__(self, folder):
        if not os.path.isdir(folder):
            raise Stop("there is no folder %s: make it, or name another with --folder" % folder)
        self.folder = folder
        self.tickets, self.notes = [], []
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
                elif where != BACKLOG:
                    self.notes.append("note: %s: not a ticket by its name, so it is not read" % where)
        self.tickets.sort(key=lambda t: (not t.epic, number(t.tid), t.where))
        self.by_id = {}
        for ticket in self.tickets:
            self.by_id.setdefault(ticket.tid, ticket)
        self.backlog, self.backlog_fault = None, None
        path = os.path.join(folder, BACKLOG)
        if os.path.lexists(path):
            self.backlog = []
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
    elif int(match.group(1)) * int(match.group(2)) >= 6 and ticket.state != "dropped":
        out.append(("size", "%s is %d: split it" % (size, int(match.group(1)) * int(match.group(2)))))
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


def _approval_faults(project, ticket):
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
            for field, what in _approval_faults(project, ticket):
                add(name, field, what)
            for tid in ticket.tasks():
                state = _state(board, tid)
                if state not in tasks_may:
                    add(name, "state", "is %s, and %s is %s" % (ticket.state, tid, _said(state)))
            continue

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
            elif state is None and not listed and need not in (board.backlog or []):
                add(name, "needs", "%r is no ticket and is in no list" % need)
            elif state not in needs_may:
                add(name, "needs", "%s is %s, and this task is %s" % (need, _said(state), ticket.state))

    where = {}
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


def _row(board, ticket, say_state=False):
    helps = _HELPS.match(ticket.head.get("helps", ""))
    words = [ticket.tid, ticket.title.replace("|", "\\x7c") or "(no title)",  # a bar parts the columns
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
    full = all(ticket.private or ticket.filled(p) for p in FULL_PARTS) and all(k in ticket.head for k in FULL_FIELDS)
    out.append("form: %s" % ("full" if full else "must-haves only"))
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


def show(board, tid=None):
    if tid:
        ticket = board.by_id.get(tid)
        if ticket is None:
            listed = [e.tid for e in board.epics() if tid in e.tasks()]
            raise Stop("%s has no ticket%s" % (tid, "; %s lists it" % ", ".join(listed) if listed else ""))
        return show_epic(board, ticket) if ticket.epic else show_task(board, ticket)
    order = list(board.backlog or [])
    order += [t.tid for t in board.epics() if t.tid not in order]
    listed = {t for epic in board.epics() for t in epic.tasks()}
    order += [t.tid for t in board.tickets if not t.epic and t.tid not in order and t.tid not in listed]
    out = []
    for entry in order:
        ticket = board.by_id.get(entry)
        if ticket is None:
            out += ["", "%s: no ticket" % entry]
        elif ticket.epic:
            out += [""] + show_epic(board, ticket)
        else:
            out += ["", "Task without an epic (%s):" % (ticket.state or "no state"), _row(board, ticket)]
    return out[1:] or ["no tickets"]


# --------------------------------------------------------------------------------------------------------- new

def may_write(project):
    """Raise Stop unless this shell may make a ticket: the CTO's window, told by the seat files as the asks do."""
    own, common = (os.path.normcase(os.path.realpath(os.path.join(project, line)))
                   for line in _git(project, "rev-parse", "--git-dir", "--git-common-dir").splitlines())
    if own != common:
        raise Stop("this is a worktree: tickets are made in the main checkout (--project)")
    try:
        import atrio_guard  # the one reader of seat files
        seats = atrio_guard.read_seats(project)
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
        raise Stop("git failed (%s), so the used numbers are not known" % type(exc).__name__) from None
    if done.returncode:
        raise Stop("git %s failed, so the used numbers are not known: %s" % (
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


def _form(tid, title, epic, today, approved=None, objective=None, results=None):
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
def _one_run(project):
    """One `new` at a time, so that two never take one number or lose each other's line in an epic."""
    path = os.path.normpath(os.path.join(project, _git(project, "rev-parse", "--git-common-dir").strip(), LOCK))
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
    except FileExistsError:
        raise Stop("another `new` runs, or one was cut off; if none runs, delete %s" % path) from None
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
    may_write(project)
    if not os.path.isdir(folder):  # else a mistyped or not yet moved folder would start at 1 again
        raise Stop("there is no folder %s: make it, or name another with --folder" % folder)
    name = text = None
    if approved:
        name, text = _find_approval(project, approved)
    home = None
    if epic:
        if not is_epic_id(epic):
            raise Stop("--in takes an epic's number TE-<n>")
        home = os.path.join(folder, epic, epic + ".md")
        if not os.path.isfile(home):
            raise Stop("there is no ticket %s/%s.md" % (epic, epic))
    prefix = "TE" if kind == "epic" else "T"
    with _one_run(project):
        tid = "%s-%d" % (prefix, next_number(project, folder, prefix))
        where = "%s/%s.md" % (tid if kind == "epic" else epic or SINGLE, tid)
        path = os.path.join(folder, *where.split("/"))
        listed = _with_task(home, tid) if home else None  # refused before anything is written
        objective = results = None
        if text is not None:
            objective, results = approved_text(text, tid)
            if _CONTROL.search("".join([objective or ""] + (results or []))):
                raise Stop("the approval file's text holds a control character; nothing was written")
        today = datetime.date.today().isoformat()
        try:
            atrio_asks._write(path, _form(tid, title, epic, today, name, objective, results), new=True)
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
    common.add_argument("--folder", default=FOLDER, help="the tickets' folder (default: %s)" % FOLDER)
    parser = argparse.ArgumentParser(prog="atrio_tasks.py", description="Task tickets: make, check, show.")
    subs = parser.add_subparsers(dest="command", required=True)
    one = subs.add_parser("new", parents=[common], help="make the next ticket")
    one.add_argument("kind", choices=("epic", "task"))
    one.add_argument("title")
    one.add_argument("--in", dest="epic", metavar="TE-n", help="the epic the task belongs to")
    one.add_argument("--approved", metavar="FILE", help="the decision file that approves the epic")
    subs.add_parser("check", parents=[common], help="say what is wrong in the tickets")
    one = subs.add_parser("show", parents=[common], help="show a ticket, an epic, or all")
    one.add_argument("tid", nargs="?")
    return parser


def main(argv):
    try:
        args = _parser().parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    project = os.path.abspath(args.project) if args.project else atrio_asks._find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        print("atrio_tasks: no project folder found", file=sys.stderr)
        return 2
    folder = os.path.normpath(os.path.join(project, args.folder))
    try:
        if args.command == "new":
            print("\n".join(new(project, folder, args.kind, args.title, args.epic, args.approved)))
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
        print("atrio_tasks: %s" % why, file=sys.stderr)
        return 1
    except OSError as exc:
        print("atrio_tasks: a file could not be read or written (%s)" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
