"""One log of every decision: one line for each decision file and each closed ask that has no decision file of its
own. A program writes it, so nobody keeps it by hand.

    atrio_log.py find [WORDS] [--request N] [--touches WORD] [--since DATE] [--standing]
    atrio_log.py write      write <records>/decisions/log/<year>-<month>.md anew from the files; run it on the
                            integration branch, since the merge tool refuses a branch that brings records
    atrio_log.py check      a month that differs from the files, a wrong value of a key, `supersedes` naming no file

Every command takes --project DIR (default: the git root above the current folder).

Only what git tracks or holds staged is written: a decision file may be private on purpose, so of any other one not
even the name goes into the log, and where a public decision names it, [not tracked] stands there instead.
`write` names what it left out to the one who runs it, and `find` shows it, marked "only on this machine". `find` reads
the files, never the written log, so a log that is behind misleads nobody.

The keys a decision file may hold, one line each, all optional: `summary` (what was decided), `why` (why it was asked),
`request` ([182, 183]), `touches` ([status, panel]), `reach`, `undo`, `ask` (the ID of the ask it answers) and
`supersedes` (a file name, with `(in part)` where that is so). What the program had to work out from an older file
stands in [brackets]; what it did not find, or what is in doubt, is a dash. Standard library only. Exit 0 done;
1 refused or a fault found; 2 a wrong command line.
"""
import argparse
import datetime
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
HAND_KEPT = "not written by atrio_log.py, so it is left as it is: move it out of this folder, then run write"
COLUMNS = ("| Date | Decision | Kind | Request | Touches | Reach | Undo | Stands |\n"
           "|---|---|---|---|---|---|---|---|")
_MONTH_FILE = re.compile(r"(\d{4}-\d{2}|undated)\.md\Z")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_RULING_ID = re.compile(r"(?:[A-Za-z0-9-]+)?/cto/\d+")
_MESSAGE = re.compile(r"\*\*(?:[A-Z][\w ]*,? `[^`\n]*/|Accepted\b|ACCEPTED\b|Forward line\b|Messages\b)")
# The names (bold at the start of a paragraph, or a heading) under which an older file says what was decided. The
# second row says it less directly, so the log shows the name as well.
_DECIDES = re.compile(r"What it (?:decides|settles|sets)\b|What is (?:decided|approved)\b|What he (?:said yes to|accepted)\b"
                      r"|What each yes answers\Z|.*\bso what is approved\Z"
                      r"|The (?:ruling|decision|rule|raise|grant|new order|change approved|order he (?:set|gives))\Z")
_COVERS = re.compile(r"What (?:it|the go) covers\Z|What it (?:means|allows|adds|changes|grants|asks)\b|What follows\b"
                     r"|The outcome asked\Z")
# Only these names say why it was asked. "Why it covers this head" is another matter, and his answer is never a reason.
_WHY = re.compile(r"Why(?: (?:it came up|it was asked|he (?:was )?asked|now))?\Z|(?:The )?(?:\w+ )?questions?\Z"
                  r"|The question (?:he|his)\b|What (?:he|the CEO) was (?:asked|answering)\Z"
                  r"|(?:The )?(?:background|request|reason)\Z", re.I)
_WORDS = re.compile(r"The CEO's (?:words?|answer|direction)\b")
# in the paragraph of his words, what stands before a question that was put to him, not one of his own
_PUT = re.compile(r"\b(?:CTO's|TL's|Lead's|two|three|first|second|third) (?:[\w-]+ )?questions?\b[^\"]*\Z"
                  r"|(?<!he )(?<!CEO )\basked\Z")
_ITEM = re.compile(r"(?:[-*]|\d+\.)\s+")
# when and where it was said: the Date column holds the day already
_WHEN = re.compile(r"\A\(\s*(?:\d{4}-\d{2}-\d{2})(?:[^()]|\([^()]*\))*\)[:,]?\s*")
# a file's name in a decision's words: any `x.md`, or a dated name without its ending
_FILE = re.compile(r"(?<![\w-])(?:[\w-][\w.-]*\.md\b|\d{4}-\d{2}-\d{2}-[A-Za-z][\w-]*\w)", re.I)

Stop = atrio_asks.Stop


class Entry:
    def __init__(self, name, path):
        self.name, self.path = name, path  # path: from the records' decisions folder, "x.md" or "asks/CEO-1.md"
        self.day = NONE  # the date as it is shown: in brackets where it is only the file name's
        self.date = self.kind = self.request = self.touches = self.reach = self.undo = NONE
        self.title = self.decided = self.why = NONE
        self.text, self.tracked, self.stands, self.faults = "", False, "stands", []
        self.numbers, self.words, self.supersedes, self.guessed = [], [], "", False


def _is_date(text):
    try:
        return bool(_DATE.fullmatch(text) and datetime.date.fromisoformat(text))
    except ValueError:
        return False


def _flat(text, cut=CUT):
    """One line of plain text for a table cell: no links, no emphasis, no column mark."""
    text = re.sub(r"\[([^\]\n]*)\]\([^)\n]*\)", r"\1", text)
    text = re.sub(r"(?m)^\s*(?:>|[-*]\s|\d+\.\s)\s*", "", text)
    text = " ".join(text.replace("**", "").replace("`", "").replace("|", "/").replace("<!--", "").split())
    return text if len(text) <= cut else text[:cut].rsplit(" ", 1)[0] + " ..."


def _loose(text):
    """Text to search in: one line, in small letters, so a phrase is found where the file breaks it over two."""
    return " ".join(re.sub(r"(?m)^\s*>+", "", text).lower().split())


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


def _list(value):
    return [v.strip().strip("\"'") for v in value.strip().strip("[]").split(",") if v.strip().strip("\"'")]


def _guess(text):
    text = _flat(text)
    return "[%s]" % text if text else NONE


def _sections(body):
    """[[name, its paragraphs]] of an older file: a name is a heading, or the bold words that open a paragraph."""
    out, new = [["", []]], True
    for line in body:
        if line.startswith("# ") or line.startswith("|") or not line.strip():
            new = True
            continue
        if line.startswith("##"):
            out.append([line.strip("# "), []])
            new = True
            continue
        if line.startswith("**") and (new or line.startswith("**The CEO's word")):
            out.append([None, []])
            new = True
        if new:
            out[-1][1].append(line)
        else:
            out[-1][1][-1] += "\n" + line
        new = False
    for section in out:
        if section[0] is None:
            bold = re.match(r"\*\*([^*]+)\*\*", section[1][0])
            section[0] = " ".join(bold.group(1).split()) if bold else ""
            section[1][0] = section[1][0][bold.end() if bold else 0:].strip()
        section[0] = section[0].strip(" .:,")
        section[1] = [_WHEN.sub("", p.lstrip(" :.,\n")).strip(" \n") for p in section[1]]
        section[1] = [p for p in section[1] if p]
    return out


def _first(paragraphs):
    """The first thing these paragraphs say; of a list its first point, and how many there are."""
    if not paragraphs:
        return ""
    lead, points = [], []
    for at, paragraph in enumerate(paragraphs):
        if at and not _ITEM.match(paragraph) and not (at == 1 and lead and lead[-1].endswith(":")):
            break
        for line in paragraph.split("\n"):
            if _ITEM.match(line):
                points.append(_ITEM.sub("", line, count=1))
            elif points:
                points[-1] += "\n" + line
            else:
                lead.append(line)
    text = "\n".join(lead)
    if not points:  # "(1) this; (2) that"
        marks = re.findall(r"\((\d)\)\s", text)
        if len(marks) > 1 and marks == [str(n + 1) for n in range(len(marks))]:
            lead, _, rest = text.partition("(1)")
            points, text = [rest.split("(2)")[0].rstrip(" ;,\n")] + marks[1:], lead
    if len(points) < 2:
        return " ".join([text] + points).strip()
    return ("The first of %d points: %s %s" % (len(points), _flat(text, 110), _flat(points[0]))).replace("  ", " ")


def _spoken(paragraphs):
    """(the CEO's own words, the question put to him) of the paragraphs that hold his words. A question counts only
    where the text calls it one."""
    if not paragraphs or _ITEM.match(paragraphs[0]):  # a list of several answers: which one decides is in doubt
        return "", ""
    parts = re.sub("[\u201c\u201d]", '"', " ".join(paragraphs[0].split())).split('"')
    at = 1
    while at + 2 < len(parts):  # `"run "x" tonight"`: a mark after a space opens a quote inside the quote
        if parts[at].endswith(" "):
            parts[at:at + 3] = ['%s"%s"%s' % tuple(parts[at:at + 3])]
        else:
            at += 2
    words, questions = "", []
    for at in range(1, len(parts), 2):
        said, before = parts[at].strip(), parts[at - 1].rstrip()
        if "?" in said and _PUT.search(before):
            questions.append(said)
        elif not words and (at == 1 and not before or before.endswith((":", ",", "chose", "said"))) \
                and not said.endswith("?") and "I recommend" not in said \
                and not re.search(r"\bquestion\b[^:]*\b(?:was|is|reads):\Z", before):
            words, more = said, 1
            while at + 2 * more < len(parts) and not parts[at + 2 * more - 1].strip():
                more += 1  # `"one thing" "another"`: he said several things in a row
            if more > 1:
                words = "the first of %d: %s" % (more, said)
    if not words:
        words = next((p for p in paragraphs[:2] if p.startswith(">")), "")
    if words.rstrip().endswith("?"):  # a question is no decision
        words = ""
    if len(questions) > 1:
        questions[0] = "The first of %d questions: %s" % (len(questions), questions[0])
    return words, "".join(questions[:1])


def _old_words(body, kind=""):
    """(what was decided, why it was asked) as an older file's own words have them; "" where that is in doubt."""
    sections = _sections(body)
    decided = why = words = asked = ""
    for name, paragraphs in sections:
        if _WHY.match(name):
            why = why or _first(paragraphs)
        elif _WORDS.match(name) and not words:
            words, asked = _spoken(paragraphs)
    for names in (_DECIDES, _COVERS):
        for name, paragraphs in sections:
            if decided or not names.match(name) or (re.match("The (?:grant|raise)", name) and kind != "grant"):
                continue  # in a file of another kind, the grant is a matter beside the decision
            text = _first(paragraphs)
            if text and not text.endswith("?"):
                decided = text if names is _DECIDES else "%s: %s" % (name, text)
    if not decided:  # a list in which each point holds his words
        listed = [p for _, paragraphs in sections for p in paragraphs if p.startswith("1.")]
        if listed and "The CEO's words" in _flat(listed[0]):
            paragraphs = next(ps for _, ps in sections if listed[0] in ps)
            decided = _first([p for p in paragraphs if _ITEM.match(p)])
    if not decided and words:
        decided = "His words%s%s" % (", " if words.startswith("the first of ") else ": ", _flat(words))
    return decided, why or asked


def _decision(name, path, text, briefs):
    keys, body = _split(text)
    entry = Entry(name, path)
    entry.text = text
    title = next((e for e in body if e.startswith("# ")), "")
    entry.guessed = not title
    entry.title = _flat(title[2:]) if title else _guess(name[:-3].replace("-", " "))
    if _is_date(keys.get("date", "")):
        entry.date = entry.day = keys["date"]
    elif _is_date(name[:10]):
        entry.date, entry.day = name[:10], "[%s]" % name[:10]
    entry.kind = _flat(keys.get("kind", "")) or NONE

    decided, why = _old_words(body, entry.kind)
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
    entry.date = entry.day = next((keys[k][:10] for k in ("closed", "asked") if _is_date(keys.get(k, "")[:10])), NONE)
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
    """(every entry, the names of all files git tracks; None where git did not answer). An entry's `tracked` is False
    wherever git did not say so."""
    records = atrio_asks.records_folder(project)
    base = os.path.join(project, *records.split("/"))
    tracked = _tracked(project, ".")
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
        rel = "%s/decisions/asks/CEO-%d.md" % (records, n)
        # A decision file is its answer where it says so: by its `ask:` key, or by his answer in the asks' own form
        # (`CEO-1 r1: A`). A mention is none, and a private file does not take the place of a public ask.
        answer = re.compile(r"(?m)(?:^[>\s*-]*|[\"\u201c])CEO-%d r\d+:" % n)
        if any((e.tracked or rel not in known) and (
                "CEO-%d" % n in _list(_split(e.text)[0].get("ask", "")) or answer.search(e.text)) for e in entries):
            continue
        entry = _ask(n, ask, "asks/CEO-%d.md" % n)
        entry.text = _text(os.path.join(base, "decisions", "asks", "CEO-%d.md" % n))
        entry.tracked = rel in known
        entries.append(entry)
    return entries, None if tracked is None else {p.rsplit("/", 1)[-1].lower() for p in tracked}


def _target(part, entries):
    """(the entry that one value of `supersedes` names, or None; whether the value names a file at all). It may be
    written with its path or without `.md`; older files also say it in free words."""
    name = re.sub(r"\s*\(in part\)\s*\Z", "", part).strip("`").replace("\\", "/")
    folder, _, base = name.rpartition("/")
    if not re.fullmatch(r"[\w./-]+", name):
        return None, False
    if folder.rsplit("/", 1)[-1] in ("", ".", "decisions", "asks"):
        for entry in entries:
            if base in (entry.name, entry.name + ".md", entry.name[:-3]):
                return entry, True
    return None, bool(folder or base.endswith(".md") or _DATE.match(base))


def _replaced(entries):
    """Set `stands` from the `supersedes` of these entries alone, so no other file's name can show."""
    full, parts = {}, {}
    for entry in sorted(entries, key=lambda e: (e.date, e.name)):
        for part in _list(entry.supersedes):
            old, _ = _target(part, entries)
            if old is None or old is entry:
                continue
            if re.search(r"\(in part\)\s*\Z", part):
                parts.setdefault(old.path, []).append(entry.name)
            else:
                full[old.path] = entry.name
    for entry in entries:  # replaced in full stays so, whatever a later file replaces in part
        if entry.path in full:
            entry.stands = "replaced by " + full[entry.path]
        elif entry.path in parts:
            entry.stands = "replaced in part by " + " and ".join(parts[entry.path])


def public(entries, files):
    """The entries that may be written, oldest first. A file name in their words that is not among `files`, the
    names git tracks, is taken out: by the words alone, so that every machine writes the same log."""
    out = [e for e in entries if e.tracked]
    _replaced(out)

    def told(match):
        name = match.group().lower()
        known = name in files or name + ".md" in files or _MONTH_FILE.match(name)
        path = re.search(r"[\w./-]*\Z", match.string[:match.start()]).group()
        # a file in another folder, or a general name in capitals (another tool's instruction file), is no decision
        other = "/" in path or re.fullmatch(r"[A-Z_]+(?:\.[a-z]+)?\.md", match.group())
        return match.group() if known or (other and "decisions/" not in path) else NOT_TRACKED
    for entry in out:
        for field in ("title", "decided", "why", "kind", "request", "touches", "reach", "undo"):
            setattr(entry, field, _FILE.sub(told, getattr(entry, field)))
    return sorted(out, key=lambda e: (e.date, e.name))


def months(entries, files):
    """{file name: text} of the log, from the entries that may be written."""
    grouped = {}
    for entry in public(entries, files):
        month = entry.date[:7] if entry.date != NONE else "undated"
        grouped.setdefault(month, []).append(entry)
    out = {}
    for month, lines in grouped.items():
        rows = []
        for e in lines:
            title = e.title[1:-1] if e.guessed else e.title
            title = title.replace("[", "(").replace("]", ")")
            cell = "[%s](../%s). Decided: %s Why asked: %s" % ("[%s]" % title if e.guessed else title, e.path,
                                                              _stop(e.decided), _stop(e.why))
            rows.append("| %s |" % " | ".join((e.day, cell, e.kind, e.request, e.touches, e.reach, e.undo, e.stands)))
        out[month + ".md"] = "\n".join(["# Decisions, %s" % month, "", MARK, "",
                                        "In [brackets]: worked out by the program. A dash: not found.", "",
                                        COLUMNS] + rows) + "\n"
    return out


def _stop(text):
    return text if text.endswith((".", "?", "!")) else text + "."


def _log_folder(project):
    return os.path.join(project, *atrio_asks.records_folder(project).split("/"), "decisions", "log")


def _stale(project, wanted):
    """[(file name, new text or None to remove it, whether a page without the program's mark stands there)]."""
    folder = _log_folder(project)
    out = []
    for name in sorted(set(wanted) | {n for n in _md(folder) if _MONTH_FILE.match(n)}):
        path = os.path.join(folder, name)
        now = _text(path) if os.path.isfile(path) else None
        if name in wanted:
            if now != wanted[name]:
                out.append((name, wanted[name], now is not None and MARK not in now))
        elif MARK in now:
            out.append((name, None, False))
    return out


def _covered(part, files):
    """Whether `supersedes` names an ask that has no line because a decision file is its answer."""
    name = re.search(r"(?:\A|/)(CEO-\d+)(?:\.md)?(?:\s*\(in part\))?\s*\Z", part)
    return bool(name) and name.group(1).lower() + ".md" in files


def check_faults(project):
    """[(file, message)]; empty where there is no decisions folder. It names only files that git tracks."""
    records = atrio_asks.records_folder(project)
    if not os.path.isdir(os.path.join(project, *records.split("/"), "decisions")):
        return []
    entries, files = load(project)
    if files is None:  # a project that never wrote a log has nothing to be told
        return [(records + "/decisions", "git did not answer, so the log could not be compared")] \
            if os.path.isdir(_log_folder(project)) else []
    rel = records + "/decisions"
    out = []
    shown = public(entries, files)
    for entry in shown:
        out += [("%s/%s" % (rel, entry.path), fault) for fault in entry.faults]
        for part in _list(entry.supersedes):
            old, named = _target(part, shown)
            # the same words on every machine: whether the file lies here untracked, and its name, are not told
            if named and old is None and not _covered(part, files):
                out.append(("%s/%s" % (rel, entry.path), "supersedes names no decision file that git tracks"))
    # a project that never wrote a log has none to be behind
    if os.path.isdir(_log_folder(project)):
        out += [("%s/log/%s" % (rel, name), HAND_KEPT if by_hand else "behind its files: run atrio_log.py write")
                for name, _, by_hand in _stale(project, months(entries, files))]
    return out


def cmd_write(project, _args):
    entries, files = load(project)
    if files is None:
        raise Stop("git did not answer, so no file is known to be public: nothing was written")
    folder = _log_folder(project)
    rel = atrio_asks.records_folder(project) + "/decisions"
    stale = _stale(project, months(entries, files))
    for name, _, by_hand in stale:
        if by_hand:
            raise Stop("%s/log/%s: %s. Nothing was written" % (rel, name, HAND_KEPT))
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
    for name, text, _ in stale:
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
    entries, files = load(project)
    if files is None:
        print("note: git did not answer, so every line is marked as only on this machine")
    _replaced(entries)
    words = [w for w in map(_loose, args.words) if w]
    # one full date and nothing else asks for a whole day, so no line of it is held back
    shown = None if len(words) == 1 and _is_date(words[0]) else SHOWN
    found = []
    for e in entries:
        hay = _loose("\n".join((e.date, e.path, e.title, e.decided, e.why, e.text)))
        if all(w in hay for w in words) \
                and (not args.request or args.request in e.numbers) \
                and (not args.touches or any(args.touches.lower() in w.lower() for w in e.words)) \
                and (not args.since or (e.date != NONE and e.date >= args.since)) \
                and (not args.standing or e.stands == "stands"):
            found.append(e)
    found.sort(key=lambda e: (e.date, e.name), reverse=True)
    rel = atrio_asks.records_folder(project) + "/decisions"
    for e in found[:shown]:
        notes = ([] if e.stands == "stands" else [e.stands]) + ([] if e.tracked else ["only on this machine"])
        print("%s  %s %s  (%s/%s)%s" % (e.day, _stop(e.title), e.decided, rel, e.path,
                                       "  {%s}" % "; ".join(notes) if notes else ""))
    if len(found) > len(found[:shown]):
        print("and %d more: add a word, --request, --since or --touches" % (len(found) - SHOWN))
    if not found:
        print("no decision found")
    if words:
        _say_rulings(project, words, shown)
    return 0


def _rulings(text):
    """[(id, the ruling's own block)] of a brief or lane file. A ruling is a heading or bullet that names a message of
    the CTO and calls it a ruling, or a paragraph that opens with "**Ruling `<id>`". It ends at the next heading; a
    bullet also at the next bullet, a paragraph at the next one that opens with a message."""
    out, block, kind, fresh = [], None, "", True
    for line in text.split("\n"):
        opens = re.match(r"(#{1,6} |[-*] )|\*\*Ruling (?=`)", line)
        if opens and (opens.group(1) or fresh):
            mark = (opens.group(1) or "*")[0]
            found = _RULING_ID.search(line)
            if found and re.search(r"\bruling\b", line, re.I):
                block, kind = [found.group(), []], mark
                out.append(block)
            elif mark == "#" or kind == "-":
                block = None
        elif block and fresh and _MESSAGE.match(line):
            block = None
        if block:
            block[1].append(line)
        fresh = not line.strip()
    return [(ident, "\n".join(lines)) for ident, lines in out]


def _say_rulings(project, words, shown):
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
            if all(w in _loose(block) for w in words):
                found.append("%s  (%s)%s" % (ident, rel, "" if rel in tracked else "  {only on this machine}"))
    if found:
        print("\nThe CTO's rulings in briefs that hold the words (not the CEO's decisions):")
        for line in found[:shown]:
            print(line)
        if len(found) > len(found[:shown]):
            print("and %d more" % (len(found) - SHOWN))


def cmd_check(project, _args):
    faults = check_faults(project)
    for rel, message in faults:
        print("WARN  %s: %s" % (rel, message))
    print("WARN  log: %d to mend" % len(faults) if faults else "ok    log: nothing to mend")
    return 1 if faults else 0


def _day(text):
    if not _is_date(text):
        raise argparse.ArgumentTypeError("%r is no date: write yyyy-mm-dd" % text)
    return text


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
            one.add_argument("--since", type=_day, help="yyyy-mm-dd")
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
