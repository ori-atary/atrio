"""One log of every decision: one line for each decision file and each closed ask that has no decision file of its
own. A program writes it, so nobody keeps it by hand.

    atrio_log.py find [WORDS] [--request N] [--touches WORD] [--since DATE] [--standing]
    atrio_log.py write      write <records>/decisions/log/<year>-<month>.md anew from the files
    atrio_log.py check      a month that differs from the files, a wrong value of a key, `supersedes` naming no file

Every command takes --project DIR (default: the git root above the current folder).

Only what git tracks or holds staged is written: a decision file may be private on purpose, so of any other one not
even the name goes into the log. `write` names what it left out to the one who runs it, and `find` shows it, marked
"only on this machine". `find` reads the files, never the written log, so a log that is behind misleads nobody.

The keys a decision file may hold, one line each, all optional: `summary` (what was decided), `why` (why it was asked),
`request` ([182, 183]), `touches` ([status, panel]), `reach`, `undo`, `ask` (the ID of the ask it answers) and
`supersedes` (a file name, with `(in part)` where that is so). What the program had to work out from an older file
stands in [brackets]; what it did not find is a dash. Standard library only. Exit 0 done; 1 refused or a fault found;
2 a wrong command line.
"""
import argparse
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import atrio_asks  # noqa: E402 - the one reader of asks, and of where the records stand
import atrio_paths  # noqa: E402

REACH, UNDO = atrio_asks.REACH, atrio_asks.UNDO
NONE = "-"
SHOWN = 20
CUT = 240
GIT_TIMEOUT = 30
NOT_TRACKED = "[not tracked]"
MARK = "<!-- Written by atrio_log.py from the decision files. Do not edit: run `atrio_log.py write`. -->"
COLUMNS = ("| Date | Decision | Kind | Request | Touches | Reach | Undo | Stands |\n"
           "|---|---|---|---|---|---|---|---|")
_MONTH_FILE = re.compile(r"(\d{4}-\d{2}|undated)\.md\Z")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_RULING_ID = re.compile(r"(?:[A-Za-z0-9-]+)?/cto/\d+")
# the bold labels (and headings) under which older files say what was decided, and why
_DECIDED = re.compile(r"\*\*(?:What (?:it (?:decides|covers|sets|means|allows|adds)|is (?:decided|approved)|follows"
                      r"|the go covers|he said yes to)|The (?:ruling|raise|grant|rule|decision|new order))"
                      r"[^*\n]*\*\*[:.]?")
_WHY = re.compile(r"\*\*(?:Why|What (?:he was told|was asked|the CTO proposed)|The outcome asked|The request)\b[^*\n]*\*\*[:.]?")
_WORDS = re.compile(r"\*\*The CEO(?:'s words|,)[^*\n]*\*\*[:.,]?")
# when and where it was said: the Date column holds the day already
_WHEN = re.compile(r"\A\(\s*(?:\d{4}-\d{2}-\d{2})(?:[^()]|\([^()]*\))*\)[:,]?\s*")
# a lead that only says where he said it tells nothing of why
_WHERE = re.compile(r"\b(?:in|at) (?:the|his) [\w'/`]+ window\b|\b(?:typed|spoken|written)\b")

Stop = atrio_asks.Stop


class Entry:
    def __init__(self, name, path):
        self.name, self.path = name, path  # path: from the records' decisions folder, "x.md" or "asks/CEO-1.md"
        self.date = self.kind = self.request = self.touches = self.reach = self.undo = NONE
        self.title = self.decided = self.why = NONE
        self.text, self.tracked, self.stands, self.faults = "", False, "stands", []
        self.numbers, self.words, self.supersedes = [], [], ""


def _flat(text):
    """One line of plain text for a table cell: no links, no emphasis, no column mark."""
    text = re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", text)
    text = re.sub(r"(?m)^\s*(?:>|[-*]\s|\d+\.\s)\s*", "", text)
    text = " ".join(text.replace("**", "").replace("`", "").replace("|", "/").replace("<!--", "").split())
    return text if len(text) <= CUT else text[:CUT].rsplit(" ", 1)[0] + " ..."


def _split(text):
    """(the header's keys, the lines after it)."""
    lines = text.lstrip("\ufeff").replace("\r\n", "\n").split("\n")
    if lines[:1] == ["---"] and "---" in lines[1:]:
        end = lines.index("---", 1)
        keys = {}
        for line in lines[1:end]:
            key, colon, value = line.partition(":")
            if colon and re.fullmatch(r"[a-z_]+", key):
                keys[key] = value.strip()
        return keys, lines[end + 1:]
    return {}, lines


def _paragraphs(lines):
    out = [[]]
    for line in lines:
        if line.strip():
            out[-1].append(line)
        elif out[-1]:
            out.append([])
    return ["\n".join(p) for p in out if p]


def _after(label, paragraphs):
    """What follows `label`: the rest of its paragraph, else the next paragraph."""
    for at, paragraph in enumerate(paragraphs):
        match = label.search(paragraph)
        if match:
            rest = paragraph[match.end():].strip(" :,\n")
            return rest or "".join(paragraphs[at + 1:at + 2])
    return ""


def _list(value):
    return [v.strip().strip("\"'") for v in value.strip().strip("[]").split(",") if v.strip().strip("\"'")]


def _guess(text):
    text = _flat(text)
    return "[%s]" % text if text else NONE


def _old_words(body):
    """(what was decided, why it was asked) as an older file's own words have them; "" where it has none."""
    lines = []
    for line in body:
        if line.startswith("##"):
            lines += ["", "**%s**" % line.lstrip("# "), ""]
        elif not line.startswith("#"):
            lines.append(line)
    paragraphs = [p for p in _paragraphs(lines) if not p.startswith("|")]
    labelled = _after(_DECIDED, paragraphs)
    words = _WHEN.sub("", _after(_WORDS, paragraphs))
    plain = next((p for p in paragraphs if not p.startswith(("**", ">", "-", "1."))), "")
    # "asked whether ...: "Yes"." : what he was asked is the why, what he said the decision
    asked, quote = "", words
    at = re.search(r'[:,]\s*(?=["\u201c>])', words)
    if at:
        before = _WHERE.sub("", words[:at.start()]).strip(" ,;:.()\n")
        if len(before.split()) >= 3:
            asked, quote = before, words[at.end():]
    other = next((p for p in paragraphs if p.startswith(("**", "1.")) and not _WORDS.match(p)
                  and not _WHY.match(p) and not p.endswith("**")), "")
    decided = labelled or quote or other
    why = _after(_WHY, paragraphs) or asked or plain or (words if labelled else "")
    return decided, why


def _decision(name, path, text, briefs):
    keys, body = _split(text)
    entry = Entry(name, path)
    entry.text = text
    title = next((e for e in body if e.startswith("# ")), "")
    entry.title = _flat(title[2:]) if title else _guess(name[:-3].replace("-", " "))
    date = keys.get("date", "")
    found = _DATE.match(name)
    if _DATE.fullmatch(date):
        entry.date = date
    elif found:
        entry.date = found.group()
    entry.kind = _flat(keys.get("kind", "")) or NONE

    decided, why = _old_words(body)
    entry.decided = _flat(keys.get("summary", "")) or _guess(decided)
    entry.why = _flat(keys.get("why", "")) or _guess(why)

    numbers = _list(keys.get("request", ""))
    if numbers:
        entry.numbers, entry.request = numbers, _flat(", ".join(numbers))
    else:
        numbers = _list(keys.get("item", "")) or briefs.get(keys.get("brief", ""), [])
        entry.numbers = numbers
        entry.request = _guess(", ".join(numbers))
    words = _list(keys.get("touches", ""))
    if words:
        entry.words, entry.touches = words, _flat(", ".join(words))
    else:
        entry.words = _list(keys.get("paths", ""))
        entry.touches = _guess(", ".join(entry.words))
    for key, allowed in (("reach", REACH), ("undo", UNDO)):
        value = keys.get(key, "")
        if value:
            setattr(entry, key, _flat(value))
            if value not in allowed:
                entry.faults.append("%s: %s is not one of %s" % (key, _flat(value), ", ".join(allowed)))
    entry.supersedes = keys.get("supersedes", "")
    return entry


def _ask(n, ask, path):
    entry = Entry("CEO-%d" % n, path)
    keys = ask.keys
    entry.kind = "ask, %s" % keys.get("state", "closed")
    entry.date = (_DATE.match(keys.get("closed", "")) or _DATE.match(keys.get("asked", "")) or [NONE])[0]
    entry.title = _flat("CEO-%d: %s" % (n, ask.title))
    answer = [e for e in ask.parts.get("Answer", "").split("\n") if e.strip()]
    entry.decided = _flat("\n".join(answer)) or NONE
    entry.why = _flat(ask.parts.get("Why it matters", "")) or NONE
    request = keys.get("request", "none")
    if request != "none":
        entry.numbers, entry.request = [request], _flat(request)
    entry.words = _list(keys.get("touches", ""))
    entry.touches = _flat(", ".join(entry.words)) or NONE
    entry.reach, entry.undo = _flat(keys.get("reach", "")) or NONE, _flat(keys.get("undo", "")) or NONE
    return entry


def _tracked(project, rel):
    """The paths under `rel` that git tracks or holds staged; None when git does not say."""
    try:
        done = atrio_paths.run_git(["ls-files", "-z", "--", rel], cwd=project, capture_output=True,
                                   timeout=GIT_TIMEOUT)
    except Exception:  # noqa: BLE001 - no git, or a slow one: nothing is known to be public
        return None
    if done.returncode:
        return None
    return {p for p in done.stdout.decode("utf-8", "surrogateescape").split("\0") if p}


def _md(folder):
    try:
        names = os.listdir(folder)
    except OSError:
        return []
    return sorted(n for n in names if n.endswith(".md") and os.path.isfile(os.path.join(folder, n)))


def _text(path):
    with open(path, encoding="utf-8-sig", errors="replace") as handle:
        return handle.read().replace("\r\n", "\n")


def load(project):
    """(every entry, whether git answered). An entry's `tracked` is False wherever git did not say so."""
    records = atrio_asks.records_folder(project)
    base = os.path.join(project, *records.split("/"))
    tracked = _tracked(project, records)
    known = tracked or set()
    briefs = {}  # a brief's id -> its items, from tracked briefs only
    for name in _md(os.path.join(base, "briefs")):
        if "%s/briefs/%s" % (records, name) in known:
            keys, _ = _split(_text(os.path.join(base, "briefs", name)))
            briefs[keys.get("id", name[:-3])] = _list(keys.get("items", ""))
    entries = []
    for name in _md(os.path.join(base, "decisions")):
        entry = _decision(name, name, _text(os.path.join(base, "decisions", name)), briefs)
        entry.tracked = "%s/decisions/%s" % (records, name) in known
        entries.append(entry)
    for n, ask in sorted(atrio_asks.load_asks(project).items()):
        if ask.is_open():
            continue
        ident = re.compile(r"(?<![A-Za-z0-9])CEO-%d(?![0-9])" % n, re.I)
        rel = "%s/decisions/asks/CEO-%d.md" % (records, n)
        # a decision file of its own names it: by its `ask:` key, its name or its title. A private one does not
        # take the place of a public ask.
        if any((e.tracked or rel not in known) and (
                ident.search(e.name) or ident.search(e.title) or "CEO-%d" % n in _list(_split(e.text)[0].get("ask", "")))
               for e in entries):
            continue
        entry = _ask(n, ask, "asks/CEO-%d.md" % n)
        entry.text = _text(os.path.join(base, "decisions", "asks", "CEO-%d.md" % n))
        entry.tracked = rel in known
        entries.append(entry)
    return entries, tracked is not None


def _replaced(entries):
    """Set `stands` from the `supersedes` of these entries alone, so no other file's name can show."""
    by_name = {e.name: e for e in entries}
    for entry in sorted(entries, key=lambda e: (e.date, e.name)):
        for part in _list(entry.supersedes):
            name = re.sub(r"\s*\(in part\)\s*\Z", "", part)
            old = by_name.get(name)
            if old is not None and old is not entry:
                old.stands = "replaced %sby %s" % ("in part " if part != name else "", entry.name)


def public(entries):
    """The entries that may be written, newest last, with the other files' names taken out of their words."""
    out = [e for e in entries if e.tracked]
    hidden = {e.name[:-3] if e.name.endswith(".md") else e.name for e in entries if not e.tracked and e.path == e.name}
    hidden -= {e.name[:-3] for e in out}
    _replaced(out)
    if hidden:
        names = re.compile("(?:%s)(?:\\.md)?" % "|".join(map(re.escape, sorted(hidden, key=len, reverse=True))), re.I)
        for entry in out:
            for field in ("title", "decided", "why", "kind", "request", "touches", "reach", "undo"):
                setattr(entry, field, names.sub(NOT_TRACKED, getattr(entry, field)))
    return sorted(out, key=lambda e: (e.date, e.name))


def months(entries):
    """{file name: text} of the log, from the entries that may be written."""
    grouped = {}
    for entry in public(entries):
        month = entry.date[:7] if _DATE.fullmatch(entry.date) else "undated"
        grouped.setdefault(month, []).append(entry)
    out = {}
    for month, lines in grouped.items():
        rows = []
        for e in lines:
            cell = "[%s](../%s). Decided: %s Why asked: %s" % (e.title.replace("[", "(").replace("]", ")"), e.path,
                                                              _stop(e.decided), _stop(e.why))
            rows.append("| %s |" % " | ".join((e.date, cell, e.kind, e.request, e.touches, e.reach, e.undo, e.stands)))
        out[month + ".md"] = "\n".join(["# Decisions, %s" % month, "", MARK, "",
                                        "In [brackets]: worked out by the program. A dash: not found.", "",
                                        COLUMNS] + rows) + "\n"
    return out


def _stop(text):
    return text if text.endswith((".", "?", "!")) else text + "."


def _log_folder(project):
    return os.path.join(project, *atrio_asks.records_folder(project).split("/"), "decisions", "log")


def _stale(project, wanted):
    """[(file name, new text or None to remove it)] that would bring the log up to the files."""
    folder = _log_folder(project)
    out = []
    for name in sorted(set(wanted) | {n for n in _md(folder) if _MONTH_FILE.match(n)}):
        path = os.path.join(folder, name)
        now = _text(path) if os.path.isfile(path) else None
        if name in wanted:
            if now != wanted[name]:
                out.append((name, wanted[name]))
        elif MARK in now:
            out.append((name, None))
    return out


def check_faults(project):
    """[(file, message)]; empty where there is no decisions folder. It names only files that git tracks."""
    records = atrio_asks.records_folder(project)
    if not os.path.isdir(os.path.join(project, *records.split("/"), "decisions")):
        return []
    entries, answered = load(project)
    if not answered:  # a project that never wrote a log has nothing to be told
        return [(records + "/decisions", "git did not answer, so the log could not be compared")] \
            if os.path.isdir(_log_folder(project)) else []
    rel = records + "/decisions"
    out = []
    names = {e.name for e in entries}
    for entry in public(entries):
        out += [("%s/%s" % (rel, entry.path), fault) for fault in entry.faults]
        for part in _list(entry.supersedes):
            name = re.sub(r"\s*\(in part\)\s*\Z", "", part)
            # older files say it in free words: only a value that is a file name is held to a file
            if re.fullmatch(r"[\w.-]+\.md", name) and name not in names:
                out.append(("%s/%s" % (rel, entry.path), "supersedes names no decision file: %s" % name))
    # a project that never wrote a log has none to be behind
    if os.path.isdir(_log_folder(project)):
        out += [("%s/log/%s" % (rel, name), "behind its files: run atrio_log.py write")
                for name, _ in _stale(project, months(entries))]
    return out


def cmd_write(project, _args):
    entries, answered = load(project)
    if not answered:
        raise Stop("git did not answer, so no file is known to be public: nothing was written")
    folder = _log_folder(project)
    rel = atrio_asks.records_folder(project) + "/decisions"
    before = set()
    for entry in entries:
        if entry.tracked:
            continue
        print("left out, git does not track it: %s/%s" % (rel, entry.path))
    for name in _md(folder):
        if _MONTH_FILE.match(name):
            for line in _text(os.path.join(folder, name)).split("\n"):
                cells = line.split(" | ")
                if len(cells) == 8 and line != COLUMNS.split("\n")[0]:
                    before.update(w for w in cells[4].split(", ") if w != NONE and not w.startswith("["))
    for name, text in _stale(project, months(entries)):
        path = os.path.join(folder, name)
        if text is None:
            os.remove(path)
            print("removed %s/log/%s" % (rel, name))
        else:
            atrio_asks._write(path, text)
            print("written %s/log/%s" % (rel, name))
    now = {w for e in entries if e.tracked and not e.touches.startswith("[") and e.touches != NONE for w in e.words}
    if before and now - before:
        print("new in touches: %s (already in use: %s)" % (", ".join(sorted(now - before)), ", ".join(sorted(before))))
    print("%d decisions in the log" % sum(e.tracked for e in entries))
    return 0


def cmd_find(project, args):
    entries, answered = load(project)
    if not answered:
        print("note: git did not answer, so every line is marked as only on this machine")
    _replaced(entries)
    words = [w.lower() for w in args.words]
    found = []
    for e in entries:
        hay = " ".join((e.date, e.path, e.title, e.decided, e.why, e.text)).lower()
        if all(w in hay for w in words) \
                and (not args.request or args.request in e.numbers) \
                and (not args.touches or any(args.touches.lower() in w.lower() for w in e.words)) \
                and (not args.since or (_DATE.fullmatch(e.date) and e.date >= args.since)) \
                and (not args.standing or e.stands == "stands"):
            found.append(e)
    found.sort(key=lambda e: (e.date, e.name), reverse=True)
    rel = atrio_asks.records_folder(project) + "/decisions"
    for e in found[:SHOWN]:
        notes = ([] if e.stands == "stands" else [e.stands]) + ([] if e.tracked else ["only on this machine"])
        print("%s  %s %s  (%s/%s)%s" % (e.date, _stop(e.title), e.decided, rel, e.path,
                                       "  {%s}" % "; ".join(notes) if notes else ""))
    if len(found) > SHOWN:
        print("and %d more: add a word, --request, --since or --touches" % (len(found) - SHOWN))
    if not found:
        print("no decision found")
    if words:
        _say_rulings(project, words)
    return 0


def _rulings(text):
    """[(id, the ruling's own block)] of a brief or lane file: it starts at a heading or bullet that names a message
    of the CTO and calls it a ruling, and ends at the next heading or bullet of the outer level."""
    out, block = [], None
    for line in text.split("\n"):
        if re.match(r"#{1,6} |[-*] ", line):
            found = _RULING_ID.search(line)
            block = None
            if found and re.search(r"\bruling\b", line, re.I):
                block = [found.group(), []]
                out.append(block)
        if block:
            block[1].append(line)
    return [(ident, "\n".join(lines)) for ident, lines in out]


def _say_rulings(project, words):
    """The CTO's rulings in briefs that hold the words: not the CEO's decisions, but they answer "was this settled?"."""
    records = atrio_asks.records_folder(project)
    base = os.path.join(project, *records.split("/"), "briefs")
    tracked = _tracked(project, records) or set()
    paths = []
    for folder, _, names in os.walk(base):
        paths += [os.path.join(folder, n) for n in names if n.endswith(".md")]
    found = []
    for path in sorted(paths, reverse=True):
        rel = os.path.relpath(path, project).replace(os.sep, "/")
        for ident, block in _rulings(_text(path)):
            if all(w in block.lower() for w in words):
                found.append("%s  (%s)%s" % (ident, rel, "" if rel in tracked else "  {only on this machine}"))
    if found:
        print("\nThe CTO's rulings in briefs that hold the words (not the CEO's decisions):")
        for line in found[:SHOWN]:
            print(line)
        if len(found) > SHOWN:
            print("and %d more" % (len(found) - SHOWN))


def cmd_check(project, _args):
    faults = check_faults(project)
    for rel, message in faults:
        print("WARN  %s: %s" % (rel, message))
    print("WARN  log: %d to mend" % len(faults) if faults else "ok    log: nothing to mend")
    return 1 if faults else 0


def main(argv):
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", help="the project root (default: the git root above the current folder)")
    parser = argparse.ArgumentParser(prog="atrio_log.py", description="One log of every decision.")
    subs = parser.add_subparsers(dest="command", required=True)
    for name, fn, text in (("find", cmd_find, "find decisions"), ("write", cmd_write, "write the log anew"),
                           ("check", cmd_check, "say what is wrong or behind")):
        one = subs.add_parser(name, parents=[common], help=text, description=text)
        one.set_defaults(fn=fn)
        if name == "find":
            one.add_argument("words", nargs="*", help="each must stand in the decision's file, name or date")
            one.add_argument("--request", help="a backlog number")
            one.add_argument("--touches")
            one.add_argument("--since", help="yyyy-mm-dd")
            one.add_argument("--standing", action="store_true", help="only what no later decision replaced")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    project = os.path.abspath(args.project) if args.project else atrio_asks._find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        print("atrio_log: no project folder found", file=sys.stderr)
        return 2
    try:
        return args.fn(project, args)
    except Stop as why:
        print("atrio_log: %s" % why, file=sys.stderr)
        return 1
    except OSError as exc:
        print("atrio_log: a file could not be read or written (%s)" % type(exc).__name__, file=sys.stderr)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
