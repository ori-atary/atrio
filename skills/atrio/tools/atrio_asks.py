"""The CEO's asks as files: everything that needs the CEO, one file each, with an ID that is never used again.

    atrio_asks.py line                              the reminder: the open asks, from the files alone
    atrio_asks.py new decision|input|action "<short>"   the next ID and a file to fill in (short "private": a private one)
    atrio_asks.py take FILE [--write] [--private IDs] [--plain IDs] [--hold IDs] [--not-compared]
                                                    read the CEO's answers message; without --write nothing changes
    atrio_asks.py close ID answered|withdrawn|overtaken --from FILE [--private IDs] [--plain IDs]
                                                    [--not-compared]
    atrio_asks.py reopen ID --from FILE [--private IDs] [--plain IDs]
                                                    a closed ask is open again, with the reason in FILE
    atrio_asks.py check [--write]                   what is wrong in the asks; --write first writes the bullets anew

Every command takes --project DIR (default: the git root above the current folder). The records folder is the
`records.path` of `.claude/atrio.json`, else `board`. An ask is `<records>/decisions/asks/CEO-<n>.md`; the file
stays when the ask is closed. A command that writes also writes the CEO bullets under "Decisions waiting" in the
board's page anew, and prints the reminder as its last line. A bullet whose ID has no file is left as it is, and so
is the bullet of an ask whose file does not hold the form yet, so that asks written before the files are not lost.

The program commits nothing, starts nothing in the background and runs nothing it prints. Only what the CEO typed or
pasted in the CTO's window is his answer: the program cannot see where FILE came from. A command that writes refuses
when the CTO's seat file names another session than this shell's (CLAUDE_CODE_SESSION_ID). The CEO's words that must
not be public go to <config folder>/atrio/private/asks/<project>/CEO-<n>.md.

Two things stop an answer until the CTO has looked. Words that name a currency: --private keeps them out of the
project, --plain writes them. Named limit: an amount with no currency beside it ("up to 500", "5k", "5 grand") passes;
the CTO reads the words in the run without --write. And a git that does not answer, since an option may then have
changed unseen after he read it: --not-compared goes on without the comparison.

The rules of an ask stand here and in no second place: `atrio_check.py` calls `form_faults`, `check_faults` and
`reminder`. Standard library only. Exit 0 done; 1 refused, held or a fault found; 2 a wrong command line.
"""
import argparse
import datetime
import os
import re
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import atrio_paths  # noqa: E402

TYPES = ("decision", "input", "action")
CLOSED = ("answered", "withdrawn", "overtaken")
KEYS = ("kind", "id", "rev", "short", "type", "state", "request", "blocks", "private", "asked")
PARTS = ("Why it matters", "Options", "Recommended", "Waits for it", "Goes on without it")
EXTRA_PARTS = ("The options in full", "For exactly", "Changes", "Answer")  # only where needed, after the others, in this order
REACH = ("piece", "part", "project", "outside")  # how far a decision reaches, and whether it can be taken back
UNDO = ("easy", "costly", "no")
FULL_WORDS = ("For", "Against", "Means", "Costs")  # what "The options in full" says of each option
PRIVATE_TITLE = "A private question: see the CTO's window"
PRIVATE_WORDS = "His words stand in the private folder."
SHORT_WORDS = 6
GIT_TIMEOUT = 10
# what the CEO reads when they answer, besides the question: a change of any of these needs a new rev
SAID_PARTS = ("Why it matters", "Options", "Recommended", "Waits for it", "Goes on without it", "The options in full",
              "For exactly")
SAID_KEYS = ("reach", "undo")
SLIP = ("the question, why it matters, an option, the recommendation, what waits or goes on, the options in full, For "
        "exactly, reach or undo changed since the last commit and rev did not: raise rev or commit a slip of the pen")
BACK = ("it was closed in the last commit and is open again at the same rev, so it looks answered: put the file back "
        "as it was committed, then run reopen")
BROUGHT_BACK = "brought back:"  # fixed words: other programs tell by them "back" from "changed"
_TIME = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}\Z")
_CAME_BACK = re.compile(r"- r\d+ \((\d{4}-\d{2}-\d{2}) \d{2}:\d{2}\): " + BROUGHT_BACK)
_HAD_ANSWER = re.compile(r"[ \t]+It had ended: answered, (\d{4}-\d{2}-\d{2}) \d{2}:\d{2}\.\Z")
# before each line of what stood under Answer; an edit by hand may have indented it anew
_KEPT = re.compile(r"[ \t]+> ?")
_NAME = re.compile(r"CEO-([1-9][0-9]*)\.md\Z")
_ID = re.compile(r"CEO-([1-9][0-9]*)\Z")
# A used number: every `CEO-<n>` written out in full, in any case and whatever stands before it. Five digits, a letter
# or "-dd-dd" after it make it a name or a date ("atrio-ceo-2026-12-11"). Nothing after the number is read.
_USED = re.compile(r"CEO-([0-9]{1,4})(?![^\W_]|-[0-9]{2}-[0-9]{2})", re.I)
_NEXT = re.compile(r"\bnext\b[^.]{0,30}?\bis\W{1,9}" + _USED.pattern, re.I)
_OPTION = re.compile(r"- ([A-Z]): (.*)\Z")
_FULL_OPTION = re.compile(r"(?:#+\s+|[-*]\s+)?\**([A-Z])\b\**(?::\**|\s*\Z)")
_HEADER = re.compile(r"CEO answers \(([^()]+)\): ([0-9]+) of ([0-9]+) open\Z")
_ENTRY = re.compile(r"(CEO-[1-9][0-9]*) r([1-9][0-9]*): ([A-Z]|words)\Z")
_ENTRY_START = re.compile(r"(CEO-\d+)\b")
# A bullet is the ID, then at most a revision and a bracket, then a colon; any other line is a note of the page.
_BULLET = re.compile(r"[-*] (?:\*\*)?CEO-([0-9]+)(?:\*\*)?(?: r[0-9]+)?(?: \([^()]*\))?(?:\*\*)?:")
_HEADING = re.compile(r"##\s+Decisions waiting\b", re.I)
# A template line in angle brackets: `<`, words with a space in them, `>`. Text in backticks is left out first.
_UNFILLED = re.compile(r"<(?![\s=])[^<>\n]*\s[^<>\n]*(?<![\s=-])>")
# What names a currency, in any case. A number is not asked for: no list of the ways to write an amount ends, and an
# honest sentence costs one --plain. Three kinds:
# - A sign stops everywhere.
# - A word stops anywhere, also inside another word. Where that would catch common words ("percent", "bucket", "France",
#   "neuron", the Hebrew for "events") it stops as a word of its own, with digits, a size or a number word joined to it.
# - A code stops as a whole word, once a size before it and a plural s are taken off ("70 kUSD"). "mils", "baud" and
#   "Mrs" are such a size and a code too, so for those three codes the size counts only after a number. Five number words
#   may be joined to a code; "ten" may not ("tennis").
# Hebrew is written as escapes: the shipped copy stays inside the merge tool's allowed text.
_SIZE = "(?:k|mn?|bn?)"
_BIG = "(?:hundred|thousand|million|billion|grand)"
_NUMBER = ("(?:%s|(?:thir|four|fif|six|seven|eigh|nine)teen|(?:twen|thir|for|fif|six|seven|eigh|nine)ty"
           "|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|trillion)" % _BIG)
_MONEY = re.compile("|".join([
    "[$\u00a2-\u00a5\u20a0-\u20cf]",
    "dollar|shekel|shekalim|agorot|sterling|rupee|yuan|eurocent",
    "(?<![a-z])%s*%s?(?:(?:euro|pound|quid|buck|cent|franc|yen)s?|pence)%s*(?![a-z])" % (_NUMBER, _SIZE, _NUMBER),
    "(?<![a-z])%s*(?:%s?(?:usd|eur|gbp|nis|chf|cad|nzd|jpy|cny|inr|sek|nok|dkk|pln|sgd|hkd)s?|(?:ils|aud)s?|rs)(?![a-z])"
    % (_BIG, _SIZE),
    "\\d[\\W_]*%s(?:(?:ils|aud)s?|rs)(?![a-z])" % _SIZE,
    # Hebrew, anywhere: shekel, its short form with a mark, dollar, euro (not in "neuron"), agora and agorot
    "\u05e9\u05e7\u05dc|\u05e9[\"'\u05f3\u05f4\u2018-\u201d]{1,2}\u05d7|\u05d3\u05d5\u05dc\u05e8"
    "|(?<!\u05e0)\u05d9\u05d5\u05e8\u05d5|\u05d0\u05d2\u05d5\u05e8(?:\u05d4|\u05d5\u05ea)",
    # Hebrew, a word of its own after up to three prefix letters or a number word: the short forms of shekel, dollar and
    # agorot, the other spelling of euro, cent, and pound in three words and a short form
    "(?:(?<![\u05d0-\u05ea])[\u05d5\u05d4\u05d1\u05dc\u05db\u05de\u05e9]{0,3}|\u05de\u05d0\u05d4|\u05de\u05d0\u05d5\u05ea"
    "|\u05d0\u05dc\u05e3|\u05d0\u05dc\u05e4\u05d9\u05d9?\u05dd|\u05de\u05d9\u05dc\u05d9\u05d5\u05df"
    "|\u05de\u05d9\u05dc\u05d9\u05d0\u05e8\u05d3|\u05e2\u05e9\u05e8|\u05e2\u05e9\u05e8\u05d9\u05dd|\u05e9\u05dc\u05d5\u05e9\u05d9\u05dd"
    "|\u05d0\u05e8\u05d1\u05e2\u05d9\u05dd|\u05d7\u05de\u05d9\u05e9\u05d9\u05dd|\u05e9\u05d9\u05e9\u05d9\u05dd"
    "|\u05e9\u05d1\u05e2\u05d9\u05dd|\u05e9\u05de\u05d5\u05e0\u05d9\u05dd|\u05ea\u05e9\u05e2\u05d9\u05dd)"
    "(?:\u05e9[\"'.\u05f3\u05f4\u2018-\u201d]{0,2}\u05d7|\u05d3\u05d5\u05dc['\u05f3\u2019]|\u05d0\u05d2['\u05f3\u2019]"
    "|\u05d0\u05d9\u05e8\u05d5|\u05e1\u05e0\u05d8(?:\u05d9\u05dd)?|\u05e4\u05d0\u05d5\u05e0\u05d3(?:\u05d9\u05dd)?"
    "|\u05dc\u05d9\u05e8(?:\u05d4|\u05d5\u05ea)|\u05e9\u05d8\u05e8\u05dc\u05d9\u05e0\u05d2"
    "|\u05dc\u05d9\u05e9[\"\u05f4\u201d]\u05d8)(?![\u05d0-\u05ea])"]), re.I)


class Stop(Exception):
    """A refusal: one line that says why. Nothing was written."""


# ------------------------------------------------------------------------------------------------------ places

def _config(project):
    """The project's config; None when it has none. A config that cannot be read raises Stop."""
    path = os.path.join(project, ".claude", "atrio.json")
    if not os.path.exists(path):
        return None
    try:
        return atrio_paths.load_config(path)
    except atrio_paths.ConfigError as exc:
        raise Stop("%s" % exc) from None


def records_folder(project):
    config = _config(project)
    if config is None:
        return atrio_paths.RECORDS_PATH_DEFAULT
    try:
        return atrio_paths.records_place(config)[1]
    except atrio_paths.ConfigError as exc:
        raise Stop("%s" % exc) from None


def asks_rel(project):
    return records_folder(project) + "/decisions/asks"


def has_asks(project):
    return os.path.isdir(_path(project, asks_rel(project)))


def project_name(project):
    """The name in the project's role commands: `atrio` from the write_allowlist key `atrio-cto`."""
    allow = (_config(project) or {}).get("write_allowlist")
    names = [k[:-len("-cto")] for k in allow if k.endswith("-cto")] if isinstance(allow, dict) else []
    if len(names) != 1 or not re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9._-]*", names[0]):
        raise Stop("the project's name cannot be told: .claude/atrio.json's write_allowlist needs one key "
                   "<project>-cto")
    return names[0]


def private_file(project, n):
    profile = atrio_paths.profile_path(os.environ)
    if not profile:
        raise Stop("no config folder for the private words: set CLAUDE_CONFIG_DIR or the home folder")
    return os.path.join(os.path.dirname(profile), "private", "asks", project_name(project), "CEO-%d.md" % n)


def _path(project, rel):
    return os.path.join(project, *rel.split("/"))


def _page_rel(project):
    """The CEO's page: `BOARD.md` in the records folder, else at the project's root; None when there is neither."""
    return next((rel for rel in (records_folder(project) + "/BOARD.md", "BOARD.md")
                 if os.path.isfile(_path(project, rel))), None)


def _read(path):
    """The file's text exactly as it stands (a mark at its start and its line endings included)."""
    try:
        with open(path, "rb") as handle:
            return handle.read().decode("utf-8")
    except (OSError, UnicodeError) as exc:
        raise Stop("cannot read %s as UTF-8 text (%s)" % (path, type(exc).__name__)) from None


def _plain(text):
    return text.lstrip("\ufeff").replace("\r\n", "\n")


def _write(path, text, new=False, secret=False):
    """The file whole or not at all, from text or bytes: a temporary file beside it, then one rename. With `new`, a
    file that is there is never replaced. A `secret` file keeps the temporary file's mode, its owner's alone."""
    path = os.path.realpath(path)
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    handle, temp = tempfile.mkstemp(prefix=".asks-", suffix=".tmp", dir=folder)
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(text if isinstance(text, bytes) else text.encode("utf-8"))
            out.flush()
            os.fsync(out.fileno())
        if os.path.exists(path):
            os.chmod(temp, os.stat(path).st_mode & 0o777)
        elif not secret:
            mask = os.umask(0)
            os.umask(mask)
            os.chmod(temp, 0o666 & ~mask)
        if new:
            _publish(temp, path)
        else:
            for attempt in range(20):  # Windows refuses the rename while a reader holds the file open
                try:
                    os.replace(temp, path)
                    break
                except PermissionError:
                    if attempt == 19:
                        raise
                    time.sleep(0.05)
    finally:
        if os.path.exists(temp):
            os.remove(temp)


def _publish(temp, path):
    if os.name == "nt":
        os.rename(temp, path)  # on Windows it fails when `path` is there
        return
    try:
        os.link(temp, path)
    except FileExistsError:
        raise
    except OSError:  # a file system with no hard links
        if os.path.lexists(path):
            raise FileExistsError(path) from None
        os.replace(temp, path)


# ----------------------------------------------------------------------------------------------- the form of an ask

class Ask:
    """One ask as its text holds it. `faults` is [(line, message)]; empty when it holds the form."""

    def __init__(self, text, n=None):
        self.n, self.keys, self.title, self.parts, self.faults = n, {}, "", {}, []
        self._parse(_plain(text))

    def _fault(self, message, line=1):
        self.faults.append((line, message))

    def _parse(self, text):
        lines = text.split("\n")
        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            self._fault("no front matter between two --- lines")
            return
        end = lines.index("---", 1)
        for at, entry in enumerate(lines[1:end], 2):
            match = re.fullmatch(r"([a-z]+):(?: (.*))?", entry)
            if not match:
                self._fault("front matter: not a `key: value` line", at)
            elif match.group(1) in self.keys:
                self._fault("front matter: %s: twice" % match.group(1), at)
            else:
                self.keys[match.group(1)] = (match.group(2) or "").strip()
        order, name = [], None
        for at, entry in enumerate(lines[end + 1:], end + 2):
            if entry.startswith("## "):
                name = entry[3:].strip()
                order.append((name, at))
                if name in self.parts:
                    self._fault("## %s: twice" % name, at)
                self.parts[name] = []
            elif name is not None:
                self.parts[name].append(entry)
            elif entry.startswith("# ") and not self.title:
                self.title = entry[2:].strip()
        self.parts = {k: "\n".join(v).strip("\n") for k, v in self.parts.items()}
        self._judge(order, lines[end + 1:])

    def _judge(self, order, body):
        keys = self.keys
        if self.n and keys.get("id") and keys["id"] != "CEO-%d" % self.n:
            self._fault("the file's name is not its ID %s" % keys["id"])
        if keys.get("private") == "yes" and not self._shows_nothing():
            self._fault('a private ask shows nothing: the title "%s", short: private, "Private." in every part, and '
                        'letters alone in Options ("- A: Private.")' % PRIVATE_TITLE)
        if keys.get("state") in CLOSED:  # a closed ask is a record: it needs its end, and is judged no further
            self._judge_state()
            return
        if keys.get("private") == "yes" and (keys.get("reach") or keys.get("undo") or "The options in full" in self.parts):
            self._fault("a private ask has no reach:, no undo: and no options in full")
        elif self.is_big() and "The options in full" not in self.parts:
            self._fault("## The options in full: absent (a big decision: reach project or outside, or undo no)")
        for key in KEYS:
            if not keys.get(key):
                self._fault("front matter: %s: absent" % key)
        rules = (("kind", r"ask"), ("id", r"CEO-[1-9][0-9]*"), ("rev", r"[1-9][0-9]*"), ("type", "|".join(TYPES)),
                 ("state", "|".join(("open",) + CLOSED)), ("blocks", "yes|no"), ("private", "yes|no"),
                 ("asked", _TIME.pattern), ("closed", _TIME.pattern), ("request", r"[\w.-]+"), ("job", r"\S+/\d+"),
                 ("reach", "|".join(REACH)), ("undo", "|".join(UNDO)))
        for key, pattern in rules:
            if keys.get(key) and not re.fullmatch(pattern, keys[key]):
                self._fault("front matter: %s: %r is not a value of this key" % (key, keys[key]))
        if len(keys.get("short", "").split()) > SHORT_WORDS:
            self._fault("front matter: short: more than %d words" % SHORT_WORDS)
        if not self.title:
            self._fault("the title (the question, as one `# ` line) is absent")
        for name in PARTS:
            if name not in self.parts:
                self._fault("## %s: absent" % name)
        for name, at in order:
            if name not in PARTS + EXTRA_PARTS:
                self._fault("## %s: not a part of an ask" % name, at)
            elif not self.parts[name].strip():
                self._fault('## %s: empty (write "Nothing." where there is nothing)' % name, at)
        known = [n for n, _ in order if n in PARTS + EXTRA_PARTS]
        if known != [n for n in PARTS + EXTRA_PARTS if n in known]:
            self._fault("the parts are not in their order: %s" % ", ".join(PARTS + EXTRA_PARTS))
        # how an ask had ended stands word for word under Changes: his brackets are no template's
        changes = "\n".join(e for e in self.parts.get("Changes", "").split("\n") if not _KEPT.match(e))
        shown = "\n".join([self.title, changes] + [v for k, v in self.parts.items() if k not in ("Answer", "Changes")])
        if _UNFILLED.search(re.sub(r"`[^`\n]*`", "", shown)):
            self._fault("still holds a template line in angle brackets")
        self._judge_choice()
        self._judge_full()
        self._judge_state()

    def _judge_choice(self):
        kind, options = self.keys.get("type"), self.parts.get("Options", "").strip()
        letters = list(self.options())
        if options and kind == "input" and options != "Your own words.":
            self._fault('## Options: an input has the one line "Your own words."')
        elif options and kind in ("decision", "action"):
            entries = [e for e in options.split("\n") if e.strip() and not e.startswith((" ", "\t"))]
            if not all(_OPTION.match(e) for e in entries) or len(letters) != len(entries):
                self._fault("## Options: one bullet each, a capital letter used once, a colon, the words")
            elif kind == "action" and letters != ["A"]:
                self._fault('## Options: an action has the one option "- A: Done."')
            elif letters != [chr(ord("A") + i) for i in range(len(letters))]:
                self._fault("## Options: the letters are A, B, C and so on, in that order, with none left out")
        advice = self.parts.get("Recommended", "").strip()
        if advice and kind in ("decision", "action") and advice not in ("Nothing.", "Private.") \
                and advice.split(":", 1)[0] not in letters:
            self._fault("## Recommended: an option's letter, a colon, the reason")

    def _judge_full(self):
        """Each option by its letter, then the four words, each with something after it."""
        text = self.parts.get("The options in full", "")
        if not text.strip() or self.keys.get("private") == "yes":
            return
        said, letter = {}, None
        for entry in text.split("\n"):
            match = _FULL_OPTION.match(entry)
            if match and match.group(1) in self.options():
                letter, entry = match.group(1), entry[match.end():]
            said[letter] = said.get(letter, "") + entry + "\n"
        for letter in self.options():
            gone = [w for w in FULL_WORDS
                    if not re.search(r"(?<!\w)%s:[\s*-]*(?!(?:%s):)[^\s*-]" % (w, "|".join(FULL_WORDS)),
                                     said.get(letter, ""))]
            if gone:
                self._fault("## The options in full: option %s says nothing under %s" % (
                    letter, ", ".join(w + ":" for w in gone)))

    def _shows_nothing(self):
        if self.title != PRIVATE_TITLE or self.keys.get("short") != "private":
            return False
        for name, text in self.parts.items():
            lines = [e.strip() for e in text.split("\n") if e.strip()]
            if name == "Changes":
                if not all(e.endswith("Private.") for e in lines):
                    return False
            elif name == "Answer":
                if not all(e.startswith("Private.") for e in lines):
                    return False
            elif name != "Options" and lines != ["Private."]:
                return False
        return all(words == "Private." for words in self.options().values())

    def _judge_state(self):
        keys, state = self.keys, self.keys.get("state")
        if state in CLOSED:
            if not keys.get("closed"):
                self._fault("a closed ask without closed:")
            if not self.parts.get("Answer", "").strip():
                self._fault("a closed ask without its Answer part")
        elif state == "open":
            if keys.get("closed") or "Answer" in self.parts:
                self._fault("an open ask with closed: or an Answer part")
            rev = keys.get("rev", "")
            if rev.isdigit() and int(rev) > 1 and not re.search(r"^- r%s\b" % rev, self.parts.get("Changes", ""),
                                                                re.M):
                self._fault('## Changes: no bullet "- r%s (time): what changed"' % rev)

    def options(self):
        """{letter: words}, a bullet's indented lines folded in."""
        out, letter = {}, None
        for entry in self.parts.get("Options", "").split("\n"):
            match = _OPTION.match(entry)
            if match:
                letter = match.group(1)
                out[letter] = match.group(2).strip()
            elif letter and entry.startswith((" ", "\t")) and entry.strip():
                out[letter] += " " + entry.strip()
        return out

    def is_open(self):
        return self.keys.get("state") not in CLOSED  # an unreadable state is never taken for an answer

    def decided(self):
        """(the day, the words, the day the ask had come back before it, "" for never) of the CEO's answer that counts:
        the one it is closed with, else the last one that `reopen` kept under Changes. None where there is none."""
        back, kept = "", None
        lines = self.parts.get("Changes", "").split("\n")
        for at, entry in enumerate(lines):
            came, had = _CAME_BACK.match(entry), _HAD_ANSWER.match(entry)
            if came:
                before, back = back, came.group(1)
            elif had and back:
                rest = lines[at + 1:]
                end = next((i for i, e in enumerate(rest) if not _KEPT.match(e)), len(rest))
                kept = had.group(1), "\n".join(_KEPT.sub("", e, count=1) for e in rest[:end]), before
        if self.keys.get("state") == "answered":
            return self.keys.get("closed", "")[:10], self.parts.get("Answer", ""), back
        return kept

    def is_big(self):
        return self.keys.get("reach") in ("project", "outside") or self.keys.get("undo") == "no"

    def blocks(self):
        return self.keys.get("blocks") == "yes"


def form_faults(text, path):
    """For the record check: the faults of one ask file, as [(level, message)]."""
    match = _NAME.search(os.path.basename(path))
    ask = Ask(text, int(match.group(1)) if match else None)
    faults = [("FAIL", "line %d: %s" % (at, message)) for at, message in ask.faults]
    if not match:
        faults.append(("FAIL", "the file's name is not its ID (CEO-<n>.md)"))
    return faults


def load_asks(project):
    """{number: Ask} of the files CEO-<n>.md in the asks folder; empty when there is no folder."""
    folder = _path(project, asks_rel(project))
    asks = {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        match = _NAME.match(name)
        if match and os.path.isfile(os.path.join(folder, name)):
            n = int(match.group(1))
            try:
                asks[n] = Ask(_read(os.path.join(folder, name)), n)
            except Stop:
                asks[n] = Ask("", n)
    return asks


def _ordered(asks):
    return sorted((a for a in asks.values() if a.is_open()), key=lambda a: (not a.blocks(), a.n))


def _line(asks):
    items = ["CEO-%d %s%s" % (a.n, a.keys.get("short", "").rstrip(".") or "(cannot be read)",
                              " (blocks work)" if a.blocks() else "") for a in _ordered(asks)]
    return "Open asks: %s." % ("; ".join(items) or "none")


def _used_numbers(text):
    """The numbers that a text shows as used, anywhere in it."""
    return [int(n) for n in _USED.findall(text)]


def _filed_numbers(folder):
    """The numbers used in the asks folder: in every name and in every file's text, also one that is not UTF-8."""
    used = []
    for name in os.listdir(folder) if os.path.isdir(folder) else []:
        used += _used_numbers(name)
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            try:
                with open(path, "rb") as handle:
                    used += _used_numbers(handle.read().decode("utf-8", "replace"))
            except OSError as exc:
                raise Stop("cannot read %s (%s), so its numbers are not known" % (path, type(exc).__name__)) from None
    return used


def reminder(project):
    """The reminder line, from the files alone."""
    return _line(load_asks(project))


# ------------------------------------------------------------------------------------------------ the board's bullets

def _piece(text):
    """One option or one part of "So what": on one line, and no full stop, where panels before 0.8.0 cut."""
    flat = " ".join(text.split()).rstrip(" .;")
    return re.sub(r"\.(?=\s)", ",", flat)


def bullet(ask):
    keys = ask.keys
    request = keys.get("request", "none")
    head = "- CEO-%d r%s (%s):" % (ask.n, keys.get("rev", "1"),
                                   "no request" if request == "none" else "request " + request)
    title = ask.title if ask.title.endswith((".", "?", "!")) else ask.title + "."
    if keys.get("private") == "yes":
        return "%s %s. So what: private." % (head, ask.title)
    out = [head, title]
    options = ask.options()
    advice = ask.parts.get("Recommended", "").strip()
    letter, _, reason = advice.partition(":")
    if keys.get("type") == "decision":
        out.append("Options: %s." % ", ".join("(%s) %s" % (k, _piece(v)) for k, v in options.items()))
    if keys.get("type") != "input" and letter in options:
        out.append("Recommended: %s." % _piece(options[letter]))
    said = [ask.parts.get("Why it matters", ""), reason if keys.get("type") != "input" else "",
            ask.parts.get("Waits for it", ""), ask.parts.get("Goes on without it", "")]
    said = [_piece(s) for s in said if s.strip() and s.strip() != "Nothing."]
    if said:
        out.append("So what: %s." % "; ".join(said))
    return " ".join(out)


def sync_page(text, asks):
    """The page with its CEO bullets written from `asks`; None when it has no "Decisions waiting" heading. Every
    other line stays. Line endings are the page's own."""
    cr = "\r" if "\r\n" in text else ""
    lines = text.split("\n")
    start = next((i for i, e in enumerate(lines) if _HEADING.match(e.lstrip("\ufeff"))), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"#{1,2}\s", lines[i])), len(lines))
    kept, old, at, i = [], {}, None, start + 1
    while i < end:
        match = _BULLET.match(lines[i])
        if not match:
            kept.append(lines[i])
            i += 1
            continue
        at = len(kept) if at is None else at
        block = [lines[i]]
        i += 1
        while i < end and lines[i].startswith((" ", "\t")) and lines[i].strip():
            block.append(lines[i])
            i += 1
        old.setdefault(int(match.group(1)), []).extend(block)
        if i + 1 < end and not lines[i].strip() and _BULLET.match(lines[i + 1]):
            i += 1
    new = []
    numbers = set(old) | {a.n for a in asks.values() if a.is_open()}
    numbers -= {a.n for a in asks.values() if not a.is_open()}
    for n in sorted(numbers, key=lambda n: (not (n in asks and asks[n].blocks()), n)):
        ask = asks.get(n)
        if ask is not None and not ask.faults:
            new.append(bullet(ask))
        elif n in old:
            new.extend(e.rstrip("\r") for e in old[n])
        else:
            new.append("- CEO-%d r%s (no request): %s, not written yet. So what: not known yet." % (
                n, ask.keys.get("rev", "1"), ask.keys.get("short") or "an ask"))
    new = [e + cr for e in new]
    if at is None:
        if not new:
            return text
        kept = [e for e in kept if e.strip() != "None."]
        while kept and not kept[0].strip():
            kept.pop(0)
        kept = [cr] + new + [cr] + kept
    else:
        kept[at:at] = new
        if not new and at < len(kept) and not kept[at].strip() and (at == 0 or not kept[at - 1].strip()):
            del kept[at]
    return "\n".join(lines[:start + 1] + kept + lines[end:])


def _write_bullets(project):
    """Write the page's bullets anew and say what was done."""
    rel = _page_rel(project)
    if rel is None:
        print("note: there is no board page (BOARD.md), so no bullets were written")
        return
    text = _read(_path(project, rel))
    new = sync_page(text, load_asks(project))
    if new is None:
        print('note: %s has no "## Decisions waiting" heading, so no bullets were written' % rel)
    elif new != text:
        _write(_path(project, rel), new)
        print("written %s" % rel)


# ------------------------------------------------------------------------------------------------------- check

def _unrevised(project, asks):
    """{number: "same", "changed", "back" or "new"} of `asks` against the last commit; None where git did not answer
    (absent, slow, or an error). "changed": the question, a part in SAID_PARTS or a key in SAID_KEYS differs and `rev`
    does not. "back": it was closed there and is open now, at the same `rev`.
    "new": this revision was never committed, so there is nothing to compare it with."""
    if not asks:
        return {}

    def git(*args, **kwargs):
        return atrio_paths.run_git(args, cwd=project, capture_output=True, timeout=GIT_TIMEOUT, **kwargs)

    names = "".join("HEAD:./%s/CEO-%d.md\n" % (asks_rel(project), n) for n in asks)

    def said(ask):
        return [" ".join(text.split()) for text in [ask.title] + [ask.parts.get(n, "") for n in SAID_PARTS]
                + [ask.keys.get(k, "") for k in SAID_KEYS]]

    out = {}
    try:
        done = git("cat-file", "--batch", input=names.encode("utf-8"))
        if done.returncode:
            return None
        rest, missing = done.stdout, []
        for n, now in asks.items():  # a reply for each name, in order: "<name> missing", or "<id> blob <size>", the text
            head, _, rest = rest.partition(b"\n")
            out[n] = "new"
            if head.endswith(b" missing"):
                missing.append("./%s/CEO-%d.md" % (asks_rel(project), n))
                continue
            size = int(head.split()[2])
            was, rest = Ask(rest[:size].decode("utf-8", "replace"), n), rest[size + 1:]
            if was.title and not any("template line" in m for _, m in was.faults) \
                    and was.keys.get("rev") == now.keys.get("rev"):
                back = now.is_open() and not was.is_open()
                out[n] = "back" if back else "same" if said(was) == said(now) else "changed"
        if missing:  # git says "missing" of a damaged object too: only a commit without the path is "new"
            listed = git("ls-tree", "--name-only", "HEAD", "--", *missing)
            if listed.returncode:  # an error, unless the branch has no commit yet: it has a name and stands nowhere
                if git("symbolic-ref", "-q", "HEAD").returncode or git("rev-parse", "-q", "--verify", "HEAD").returncode != 1:
                    return None
            elif listed.stdout.strip():
                return None
    except Exception:  # noqa: BLE001 - no git, a slow one, or a reply that is not its form: no comparison was made
        return None
    return out


def _slipped(project, asks, write, go_on):
    """{number: what is wrong} of the `asks` that changed or came back with no new `rev`. It says where nothing could be
    compared; where git did not answer, a command that writes stops, unless the CTO goes on (`go_on`)."""
    found = _unrevised(project, asks)
    if found is None:
        why = "git did not answer, so an option may have changed since he read it"
        if write and not go_on:
            raise Stop("nothing was written: %s; read the asks, then add --not-compared to go on" % why)
        print("note: %s%s" % (why, "" if go_on else "; --write will ask for --not-compared"))
        return {}
    new = ["CEO-%d" % n for n in found if found[n] == "new"]
    if new:
        print("note: never committed at this revision, so nothing to compare with: %s" % ", ".join(new))
    return _wrong(found)


def _wrong(found):
    """{number: the fault} of what `_unrevised` found."""
    return {n: {"changed": SLIP, "back": BACK}[said] for n, said in found.items() if said in ("changed", "back")}


def check_faults(project):
    """[(file, line, message)] of the asks; empty where there is no asks folder."""
    if not has_asks(project):
        return []
    rel = asks_rel(project)
    asks = load_asks(project)
    out = []
    for name in sorted(os.listdir(_path(project, rel))):
        if name.endswith(".md") and not _NAME.match(name):
            out.append(("%s/%s" % (rel, name), 1, "the file's name is not an ID (CEO-<n>.md)"))
    for n in sorted(asks):
        out += [("%s/CEO-%d.md" % (rel, n), at, message) for at, message in asks[n].faults]
    wrong = _wrong(_unrevised(project, {n: a for n, a in asks.items() if a.is_open()}) or {})
    out += [("%s/CEO-%d.md" % (rel, n), 1, wrong[n]) for n in sorted(wrong)]
    page = _page_rel(project)
    if page is None:
        return out
    text = _read(_path(project, page))
    new = sync_page(text, asks)
    if new is None:
        if any(a.is_open() for a in asks.values()):
            out.append((page, 1, 'no "## Decisions waiting" heading for the open asks'))
        return out
    for at, entry in enumerate(text.split("\n"), 1):
        match = _BULLET.match(entry)
        if match and int(match.group(1)) not in asks:
            out.append((page, at, "the bullet CEO-%s has no file in %s" % (match.group(1), rel)))
    if new.replace("\r\n", "\n") != text.replace("\r\n", "\n"):
        out.append((page, 1, "the CEO bullets differ from the files: run atrio_asks.py check --write"))
    return out


# ---------------------------------------------------------------------------------------------------- writing

def may_write(project):
    """Raise Stop unless this shell may write: not a lane's worktree, and no CTO seat file naming another session."""
    if "/.worktrees/" in project.replace("\\", "/") + "/":
        raise Stop("this is a worktree: the asks are written in the main checkout (--project)")
    folder = os.path.join(project, ".claude", "atrio", "seats")
    if not os.path.lexists(os.path.join(folder, "cto.json")):
        return
    try:
        import atrio_guard  # the one reader of seat files
        seats = atrio_guard.read_seats(project)
    except Exception as exc:  # noqa: BLE001 - a seat that cannot be judged is not this window's
        raise Stop("the CTO's seat file cannot be judged (%s)" % type(exc).__name__) from None
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    for name, record, problem in seats:
        if name != "cto":
            continue
        if problem:
            raise Stop("the CTO's seat file %s: type the CTO's role command in its window" % atrio_guard.UNREADABLE[problem])
        if not session or record["session_id"] != session:
            raise Stop("the CTO's seat file names another session than this one: only the CTO's window writes asks")


def _now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def _skeleton(n, kind, short):
    private = short == "private"
    title = {"decision": "<the question, in one sentence>", "input": "Tell us <what he is asked to tell, one sentence>",
             "action": "<what to do, in one sentence>"}[kind]
    options = {"decision": "- A: <what the first choice does>\n- B: <what the second choice does>",
               "input": "Your own words.", "action": "- A: Done."}[kind]
    advice = {"decision": "<A or B>: <one sentence that says why>", "input": "Nothing.",
              "action": "A: <one sentence that says why>"}[kind]
    texts = {"Why it matters": "<what is at stake>", "Options": options, "Recommended": advice,
             "Waits for it": "<what stands still until he answers, or Nothing.>",
             "Goes on without it": "<what goes on meanwhile, or Nothing.>"}
    if private:
        title = PRIVATE_TITLE
        texts = dict.fromkeys(PARTS, "Private.")
        texts["Options"] = {"decision": "- A: Private.\n- B: Private.", "input": "Your own words.",
                            "action": "- A: Private."}[kind]
    head = ["---", "kind: ask", "id: CEO-%d" % n, "rev: 1", "short: %s" % short, "type: %s" % kind, "state: open",
            "request: none", "blocks: no", "private: %s" % ("yes" if private else "no"), "asked: %s" % _now(), "---",
            "# %s" % title]
    return "\n".join(head + ["\n## %s\n%s" % (name, texts[name]) for name in PARTS]) + "\n"


def cmd_new(project, args):
    short = args.short.strip()
    if short.lower() == "private":
        short = "private"
    if not short or len(short.split()) > SHORT_WORDS or "\n" in short or "\r" in short:
        raise Stop("the short name is one line of 1 to %d words" % SHORT_WORDS)
    may_write(project)
    rel = asks_rel(project)
    asks = load_asks(project)
    page = _page_rel(project)
    shown = _plain(_read(_path(project, page))) if page else ""
    n = max(_filed_numbers(_path(project, rel)) + _used_numbers(shown), default=0) + 1  # a number is never used twice
    hidden = private_file(project, n) if short == "private" else None
    path = _path(project, "%s/CEO-%d.md" % (rel, n))
    try:
        _write(path, _skeleton(n, args.type, short), new=True)
    except FileExistsError:
        raise Stop("%s/CEO-%d.md is there already; nothing was written" % (rel, n)) from None
    print("written %s/CEO-%d.md: fill in the parts and the keys request and blocks, then run check --write" % (rel, n))
    if hidden:
        print("its text belongs in %s" % hidden)
    if _NEXT.search(shown):
        print("note: this ask is CEO-%d; bring the page's line that names the next number up to date" % n)
    if page:
        unfiled = sorted({int(m.group(1)) for m in map(_BULLET.match, shown.split("\n")) if m} - set(asks))
        if unfiled:
            print("note: the board's bullets name %s with no file yet" % ", ".join("CEO-%d" % i for i in unfiled))
    _write_bullets(project)
    print(reminder(project))
    return 0


def _quoted(words):
    return ["> " + w for w in words]


def _close_text(text, state, answer, when):
    """The ask's text with its state, `closed` and the Answer part; every other byte stays."""
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.replace("\r\n", "\n").split("\n")
    end = lines.index("---", 1)
    front = [e for e in lines[1:end] if not e.startswith("closed:")]
    front = ["state: %s" % state if e.startswith("state:") else e for e in front]
    at = next((i for i, e in enumerate(front) if e.startswith("asked:")), len(front) - 1)
    front.insert(at + 1, "closed: %s" % when)
    body = lines[end:]
    while body and not body[-1].strip():
        body.pop()
    return eol.join(lines[:1] + front + body + ["", "## Answer"] + answer) + eol


def _closable(project, n):
    """The ask's own text, when it can be closed in place."""
    path = _path(project, "%s/CEO-%d.md" % (asks_rel(project), n))
    if not os.path.isfile(path):
        raise Stop("CEO-%d does not exist" % n)
    text = _read(path)
    lines = _plain(text).split("\n")
    ask = Ask(text, n)
    if not ask.is_open():
        raise Stop("CEO-%d is closed: %s %s: %s" % (n, ask.keys["state"], ask.keys.get("closed", ""),
                   " ".join(ask.parts.get("Answer", "").split())[:120]))
    if lines[:1] != ["---"] or "---" not in lines[1:] or ask.keys.get("state") != "open" or "Answer" in ask.parts:
        raise Stop("CEO-%d's file cannot be closed as it stands (front matter, state: open, no Answer part): mend it"
                   % n)
    return path, text, ask


def _money(ident, words):
    """Why these words wait for the CTO; None when they name no currency."""
    match = _MONEY.search("\n".join(words))
    return match and ('not written: the words hold "%s" and may name an amount of money; say --private %s, or --plain %s '
                      "where they are fit to be public" % (match.group(), ident, ident))


def _answer_of(ask, choice, words, private, when):
    """(the public Answer lines, the private lines or None). `choice` is a letter, "words" or None (close --from)."""
    said = [] if choice is None else ["r%s: %s" % (ask.keys.get("rev"), choice)]
    if ask.keys.get("private") == "yes":
        return ["Private. %s" % when[:10]], said + _quoted(words)
    head = []
    if choice == "words":
        head = ["Choice: his own words."]
    elif choice is not None:
        head = ["Choice: %s, %s" % (choice, ask.options()[choice])]
    if private and words:
        return head + [PRIVATE_WORDS], said + _quoted(words)
    return head + _quoted(words), None


def _changed(path, text):
    """True when the file no longer holds the text that was judged."""
    try:
        return _read(path) != text
    except Stop:
        return True


def _kept_words(project, ask):
    """(the ask's private file, what stands in it already), to write under it."""
    kept = private_file(project, ask.n)
    return kept, _plain(_read(kept)).rstrip("\n") + "\n\n" if os.path.exists(kept) else "# CEO-%d\n\n" % ask.n


def _store(project, records, when):
    """Record [(path, old text, ask, state, public lines, private lines, what to say)] and return the numbers that were
    written. A private file that cannot be read stops the whole before the first write. Of each ask the private words
    go first, so that a failure leaves it open and never closed with its words lost. Its file is read again before each
    write: where it changed since it was judged, it is left as it is."""
    for record in records:
        if record[5]:
            _kept_words(project, record[2])
    done = []
    for path, text, ask, state, public, lines, what in records:
        if lines and not _changed(path, text):
            kept, old = _kept_words(project, ask)
            _write(kept, old + "\n".join(["## Answer (%s)" % when] + lines) + "\n", secret=True)
            print("written %s (private)" % kept)
        if _changed(path, text):
            print("CEO-%d: not written: its file changed while this command ran; read it and run again" % ask.n)
            continue
        _write(path, _close_text(text, state, public, when))
        print("written %s/CEO-%d.md" % (asks_rel(project), ask.n))
        print("CEO-%d: %s" % (ask.n, what))
        done.append(ask.n)
    return done


def read_message(text):
    """(project, stated count, open seen, entries). An entry is {id, rev, choice, words, fault}. Raises Stop for a
    message of which nothing may be taken."""
    lines = _plain(text).split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    header = _HEADER.match(lines[0].rstrip()) if lines else None
    if not header:
        raise Stop('the first line is not "CEO answers (<project>): <n> of <m> open"')
    entries, gap = [], 0
    for at, line in enumerate(lines[1:], 2):
        line = line.rstrip("\r")
        start = _ENTRY_START.match(line)
        if line.startswith(">"):
            if not entries:
                raise Stop("words stand before the first entry")
            words = entries[-1]["words"]
            if words:
                words.extend([""] * gap)
            words.append(line[2:] if line.startswith("> ") else line[1:])
            gap = 0
        elif start:
            match = _ENTRY.match(line.rstrip())
            entries.append({"id": start.group(1), "words": [], "fault": None,
                            "rev": int(match.group(2)) if match else None,
                            "choice": match.group(3) if match else None})
            if not match:
                entries[-1]["fault"] = "its line is not \"%s r<n>: <letter or words>\": %s" % (start.group(1),
                                                                                          line[:60])
            gap = 0
        elif not line.strip():
            gap += 1
        elif not entries:
            raise Stop("a line before the first entry is no entry: %s" % line[:60])
        else:
            entries[-1]["fault"] = 'a line under it is no entry and does not begin with "> ": %s' % line[:60]
    if len(entries) != int(header.group(2)):
        raise Stop("the message says %s entries and holds %d: was it cut?" % (header.group(2), len(entries)))
    return header.group(1), int(header.group(2)), int(header.group(3)), entries


def _judge_entry(project, entry, twice):
    """(path, text, ask) of an entry that holds; raises Stop with the reason otherwise."""
    if twice:
        raise Stop("given twice: neither is taken")
    if entry["fault"]:
        raise Stop(entry["fault"])
    match = _ID.match(entry["id"])
    if not match:
        raise Stop("no such ask")
    path, text, ask = _closable(project, int(match.group(1)))
    if ask.faults:
        raise Stop("its file does not hold the form (%s): mend it, then take again" % ask.faults[0][1])
    rev = int(ask.keys["rev"])
    if entry["rev"] != rev:
        changes = [c.strip() for c in ask.parts.get("Changes", "").split("\n")
                   for m in [re.match(r"- r(\d+)\b", c)] if m and int(m.group(1)) > entry["rev"]]
        raise Stop("the ask is at r%d and the answer is for r%d%s" % (
            rev, entry["rev"], ": " + " / ".join(changes) if changes else ""))
    choice = entry["choice"]
    if choice == "words":
        if not any(w.strip() for w in entry["words"]):
            raise Stop('"words" with no line that begins with "> "')
    elif ask.keys["type"] == "input" or choice not in ask.options():
        raise Stop("%s is no option of this ask" % choice)
    return path, text, ask


def _outside(project, path):
    """Raise Stop for a file of his words that lies inside the project: what stands in the repository is never his
    answer, and it is one `git add` from being public."""
    root, real = (os.path.normcase(os.path.realpath(p)) for p in (project, path))
    if real == root or real.startswith(os.path.join(root, "")):
        raise Stop("%s is inside the project: save it outside, a file in the repository is never his answer" % path)


def cmd_take(project, args):
    _outside(project, args.file)
    text = _plain(_read(args.file))
    named, _, seen, entries = read_message(text)
    name = project_name(project)
    if named != name:
        raise Stop('the message is for the project "%s", this is "%s": nothing is taken' % (named, name))
    ids = [e["id"] for e in entries]
    flags = {f: set(getattr(args, f)) for f in ("private", "plain", "hold")}
    for flag, given in flags.items():
        if given - set(ids):
            raise Stop("--%s names %s, which the message does not hold" % (flag, ", ".join(sorted(given - set(ids)))))
    if flags["private"] & flags["plain"]:
        raise Stop("--private and --plain name the same ID")
    if args.write:
        may_write(project)
    when = _now()
    held, records, bad = [], [], 0
    open_now = len(_ordered(load_asks(project)))
    if open_now != seen:
        print("note: he saw %d open asks, there are %d now" % (seen, open_now))
    for entry in entries:
        try:
            held.append((entry,) + _judge_entry(project, entry, ids.count(entry["id"]) > 1))
        except Stop as why:
            print("%s: refused: %s" % (entry["id"], why))
            bad += 1
    slipped = _slipped(project, {ask.n: ask for _, _, _, ask in held}, args.write, args.not_compared)
    for entry, path, old, ask in held:
        ident = entry["id"]
        if ask.n in slipped:
            print("%s: refused: %s" % (ident, slipped[ask.n]))
            bad += 1
            continue
        for word in entry["words"]:
            print("  > " + word)
        if ident in flags["hold"]:
            print("%s: left open (--hold)" % ident)
            continue
        choice = entry["choice"]
        hidden = ask.keys["private"] == "yes" or ident in flags["private"]
        money = None if hidden or ident in flags["plain"] else _money(ident, entry["words"])
        if money:
            print("%s: %s" % (ident, money))
            bad += 1
            continue
        public, private = _answer_of(ask, choice, entry["words"], hidden, when)
        what = "answered: %s%s" % (
            "his own words" if choice == "words" else "%s (%s)" % (choice, ask.options()[choice]),
            "; his words go to the private folder" if private else "")
        records.append((path, old, ask, "answered", public, private, what))
        if not args.write:
            print("%s: would be %s" % (ident, what))
    if not args.write:
        print("nothing was written: run again with --write; an ask whose words go against its letter is named in "
              "--hold")
        return 1 if bad else 0
    done = _store(project, records, when)
    bad += len(records) - len(done)
    for _, _, ask, _, _, _, _ in records:
        if ask.n in done and ask.keys.get("job"):
            job, _, number = ask.keys["job"].rpartition("/")
            print("CEO-%d answers the engine's question; choose the word and run: atrio_engine.py start %s --answer "
                  "%s <word> --from <file>" % (ask.n, job, number))
    _write_bullets(project)
    print(reminder(project))
    return 1 if bad else 0


def _given(project, args, what):
    """(the ask's number, the lines of the file given with --from) of `close` and `reopen`."""
    match = _ID.match(args.id)
    if not match:
        raise Stop("%s is not an ID (CEO-<n>)" % args.id)
    for flag in ("private", "plain"):
        if set(getattr(args, flag)) - {args.id}:
            raise Stop("--%s names another ID than %s" % (flag, args.id))
    if args.private and args.plain:
        raise Stop("--private and --plain name the same ID")
    _outside(project, args.source)
    words = _plain(_read(args.source)).strip("\n").split("\n")
    if not any(w.strip() for w in words):
        raise Stop("%s is empty: the file holds %s" % (args.source, what))
    may_write(project)
    return int(match.group(1)), words


def _open_text(text, ask, reason, when):
    """The ask's text as an open one at the next `rev`: under Changes the reason and, word for word, how it had ended."""
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.replace("\r\n", "\n").split("\n")
    end, rev = lines.index("---", 1), int(ask.keys["rev"]) + 1
    front = [e for e in lines[1:end] if not e.startswith("closed:")]
    front = ["state: open" if e.startswith("state:") else "rev: %d" % rev if e.startswith("rev:") else e for e in front]
    body = lines[end:]
    answer = next(i for i, e in enumerate(body) if e.startswith("## ") and e[3:].strip() == "Answer")
    after = next((i for i in range(answer + 1, len(body)) if body[i].startswith("## ")), len(body))
    body = body[:answer] + body[after:]
    while body and not body[-1].strip():
        body.pop()
    if "Changes" not in ask.parts:
        body += ["", "## Changes"]
    body.append("- r%d (%s): %s %s" % (rev, when, BROUGHT_BACK, reason))
    if ask.keys.get("private") != "yes":
        body.append("  It had ended: %s, %s." % (ask.keys["state"], ask.keys["closed"]))
        body += ["  > " + e for e in ask.parts["Answer"].split("\n")]
    return eol.join(lines[:1] + front + body) + eol


def cmd_reopen(project, args):
    n, words = _given(project, args, "why it is brought back")
    path = _path(project, "%s/CEO-%d.md" % (asks_rel(project), n))
    if not os.path.isfile(path):
        raise Stop("CEO-%d does not exist" % n)
    old = _read(path)
    ask = Ask(old, n)
    if ask.is_open():
        raise Stop("CEO-%d is not closed: there is nothing to bring back" % n)
    gaps = [message for _, message in ask.faults]  # and what `check` does not ask of a closed one
    if not re.fullmatch(r"[1-9][0-9]*", ask.keys.get("rev", "")):
        gaps.append("rev: is not a number")
    if not _TIME.match(ask.keys.get("closed", "")):
        gaps.append("closed: is not a time, YYYY-MM-DD hh:mm")
    if gaps:
        raise Stop("CEO-%d's file cannot be opened as it stands (%s): mend it" % (n, gaps[0]))
    private = ask.keys.get("private") == "yes"
    reason, when = " ".join(" ".join(words).split()), _now()
    money = None if private or args.private or args.plain else _money(args.id, words)
    if money:
        raise Stop(money)
    said = "Private." if private else "The reason stands in the private folder." if args.private else reason
    new = _open_text(old, ask, said, when)
    faults = Ask(new, n).faults
    if faults:  # a closed ask is judged by its end alone, an open one by the whole form
        raise Stop("CEO-%d would not hold the form of an open ask (%s): nothing was written; mend the ask, or the reason "
                   "in %s" % (n, faults[0][1], args.source))
    changed = "CEO-%d: not written: its file changed while this command ran; read it and run again" % n
    if private or args.private:
        if _changed(path, old):
            raise Stop(changed)
        kept, before = _kept_words(project, ask)
        ended = ["It had ended: %s, %s." % (ask.keys["state"], ask.keys["closed"])]
        _write(kept, before + "\n".join(["## Brought back (%s)" % when] + words + ended) + "\n", secret=True)
        print("written %s (private)" % kept)
    if _changed(path, old):
        raise Stop(changed)
    _write(path, new)
    print("written %s/CEO-%d.md" % (asks_rel(project), n))
    print("CEO-%d: open again at r%d" % (n, int(ask.keys["rev"]) + 1))
    if ask.decided():
        print("CEO-%d: what he decided stands until he decides anew" % n)
    _write_bullets(project)
    print(reminder(project))
    return 0


def cmd_close(project, args):
    n, words = _given(project, args, "his words, or why it ended without him")
    path, old, ask = _closable(project, n)
    hidden = ask.keys.get("private") == "yes" or bool(args.private)
    money = None if hidden or args.plain else _money(args.id, words)
    if money:
        raise Stop(money)
    wrong = _slipped(project, {ask.n: ask}, True, args.not_compared) if args.state == "answered" else {}
    if wrong:
        raise Stop("%s: refused: %s" % (args.id, wrong[ask.n]))
    when = _now()
    if args.state == "answered":
        if all(w.startswith(">") for w in words if w.strip()):
            words = [w[2:] if w.startswith("> ") else w[1:] for w in words]
        public, private = _answer_of(ask, None, words, hidden, when)
    elif ask.keys.get("private") == "yes":
        public, private = ["Private. %s" % when[:10]], words
    elif hidden:
        public, private = ["The reason stands in the private folder."], words
    elif any(w.startswith("## ") for w in words):
        raise Stop('a line that begins with "## " cannot stand inside a part')
    else:
        public, private = words, None
    done = _store(project, [(path, old, ask, args.state, public, private, args.state)], when)
    _write_bullets(project)
    print(reminder(project))
    return 0 if done else 1


def cmd_check(project, args):
    if args.write:
        may_write(project)
        _write_bullets(project)
    faults = check_faults(project)
    for rel, at, message in faults:
        print("FAIL  %s:%d: %s" % (rel, at, message))
    asks = load_asks(project)
    # said here only, and only once a project uses the two keys: without them everything is as before
    used = any(one.keys.get("reach") or one.keys.get("undo") for one in asks.values())
    for n, one in sorted(asks.items()) if used else []:
        missing = " and no ".join(k for k in ("reach", "undo") if not one.keys.get(k))
        if missing and one.is_open() and one.keys.get("private") != "yes":
            print("WARN  %s/CEO-%d.md:1: no %s, so the CEO is not told how far it reaches or whether it can be "
                  "taken back" % (asks_rel(project), n, missing))
    print("FAIL  asks: %d fault%s" % (len(faults), "s"[:len(faults) != 1]) if faults else "ok    asks: no fault")
    if args.write:
        print(reminder(project))
    return 1 if faults else 0


def cmd_line(project, _args):
    print(reminder(project))
    return 0


# ------------------------------------------------------------------------------------------------------- main

def _find_project(start):
    here = os.path.abspath(start)
    while not os.path.exists(os.path.join(here, ".git")):
        parent = os.path.dirname(here)
        if parent == here:
            return None
        here = parent
    return here


class _Ids(argparse.Action):
    def __call__(self, parser, space, values, option_string=None):
        got = [v for value in values for v in value.split(",") if v]
        setattr(space, self.dest, getattr(space, self.dest) + got)


def _parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", help="the project root (default: the git root above the current folder)")
    parser = argparse.ArgumentParser(prog="atrio_asks.py", description="The CEO's asks as files.")
    subs = parser.add_subparsers(dest="command", required=True)

    def sub(name, fn, text):
        one = subs.add_parser(name, parents=[common], help=text, description=text)
        one.set_defaults(fn=fn)
        return one

    def ids(one, *names):
        for name in names:
            one.add_argument("--" + name, nargs="+", default=[], action=_Ids, metavar="ID")
        one.add_argument("--not-compared", action="store_true",
                         help="go on where git does not answer, so that a changed option cannot be seen")

    sub("line", cmd_line, "print the reminder line")
    one = sub("new", cmd_new, "make the next ask's file")
    one.add_argument("type", choices=TYPES)
    one.add_argument("short", help='what it is about, at most six words; "private" for a private ask')
    one = sub("take", cmd_take, "read the CEO's answers message")
    one.add_argument("file")
    one.add_argument("--write", action="store_true")
    ids(one, "private", "plain", "hold")
    one = sub("close", cmd_close, "close one ask")
    one.add_argument("id")
    one.add_argument("state", choices=CLOSED)
    one.add_argument("--from", dest="source", required=True, metavar="FILE",
                     help="his words (answered), or why it ended without him")
    ids(one, "private", "plain")
    one = sub("reopen", cmd_reopen, "bring a closed ask back")
    one.add_argument("id")
    one.add_argument("--from", dest="source", required=True, metavar="FILE", help="why it is brought back")
    for name in ("private", "plain"):
        one.add_argument("--" + name, nargs="+", default=[], action=_Ids, metavar="ID")
    one = sub("check", cmd_check, "say what is wrong in the asks")
    one.add_argument("--write", action="store_true", help="first write the board's bullets anew")
    return parser


def main(argv):
    try:
        args = _parser().parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    project = os.path.abspath(args.project) if args.project else _find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        print("atrio_asks: no project folder found", file=sys.stderr)
        return 2
    try:
        return args.fn(project, args)
    except Stop as why:
        print("atrio_asks: %s" % why, file=sys.stderr)
        return 1
    except OSError as exc:
        print("atrio_asks: a file could not be read or written (%s): run check" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
