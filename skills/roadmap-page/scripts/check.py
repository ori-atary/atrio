#!/usr/bin/env python3
"""roadmap-page: check a filled page before it is shown.

    python check.py <page.html> [--today YYYY-MM-DD]

Reads the page's plan (the roadmap-data block), checks it against the schema in references/data.md, checks that the
page asks for nothing from the network, and prints what each stage shows by the dates on --today (default: today).
The page's own drawing code also holds these rules in JavaScript (the roadmap-core block); this file is its Python
twin, and its tests pin the two to the same numbers. Standard library only.
Exit 0 = no errors (warnings may still print), 1 = errors, 2 = the file cannot be read or the usage is wrong.
"""
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

DATA_RE = re.compile(r'<script type="application/json" id="roadmap-data">([\s\S]*?)</script>')
CORE_RE = re.compile(r'<script id="roadmap-core">([\s\S]*?)</script>')
DAY_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
ID_RE = re.compile(r"^[A-Za-z0-9_\-.~:@+]{1,80}$")
STATES = ["off", "mid", "ok", "now", "next", "later"]
KINDS = ["scoped", "estimate", "owner", "window", "done"]
STATION_STATES = ["shipped", "current", "future", "later"]
SPEND_KINDS = ["granted", "forecast"]
REACH = ["piece", "part", "project", "outside"]
UNDO = ["easy", "costly", "no"]
ASK_TYPES = ["decision", "input", "action"]
PRIVATE_KEYS = {"id", "private", "letters"}
ASK_ID_RE = re.compile(r"CEO-[1-9][0-9]*\Z")
LETTER_RE = re.compile(r"[A-Z]\Z")
READ_AT_RE = re.compile(r"(\d{4}-\d{2}-\d{2})T([01]\d|2[0-3]):[0-5]\d:[0-5]\d[+-]\d{2}:\d{2}\Z")
SHORT_PARTS = {"project", "readAt", "where", "today", "asks"}
TODAY_PARTS = ("finished", "inWork", "stuck")
PROJECT_RE = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")  # as the asks' program takes it


# ---- the page's core rules, ported from its JavaScript. A day is a proleptic-Gregorian ordinal. ----

def parse_day(s):
    m = DAY_RE.match(s) if isinstance(s, str) else None
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3))).toordinal()
    except ValueError:
        return None


def weekday(day):
    """0 = Sunday .. 6 = Saturday, as the plan's workweek counts."""
    return (date.fromordinal(day).weekday() + 1) % 7


def workdays(a, b, week):
    return sum(1 for d in range(a, b + 1) if weekday(d) in week)


def date_pct(start, end, today, week):
    """The share of a stage done by the dates: on the Nth working day of an M-working-day stage (today counted) it
    is N/M; 0 before the stage starts, 100 once it has ended."""
    if today < start:
        return 0
    if today > end:
        return 100
    m = workdays(start, end, week)
    if not m:
        return 100 if today >= end else 0
    # JavaScript rounds halves up; Python's round() goes to even. The page's rule wins.
    return int(workdays(start, today, week) / m * 100 + 0.5)


def valid_id(s):
    return isinstance(s, str) and bool(ID_RE.match(s)) and s not in (".", "..")


def fmt(day, style="dmy", short=False):
    d = date.fromordinal(day)
    if style == "iso":
        return "%02d-%02d" % (d.month, d.day) if short else d.isoformat()
    if style == "mdy":
        return "%02d/%02d" % (d.month, d.day) if short else "%02d/%02d/%04d" % (d.month, d.day, d.year)
    return "%02d/%02d" % (d.day, d.month) if short else "%02d/%02d/%04d" % (d.day, d.month, d.year)


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


# ---- what each value of a status plan must be ----
# The page states what it reads, so a value of the wrong kind is a false statement on it. `str` is a text, `bool` true
# or false, `int` a whole number, `float` any number; a dict is an object with these keys; a one-item list is a list
# of that. A key left out or null is absent (which keys must be there is judged further down); other keys are not read.
# No text is only blanks, and no list holds an empty one: the page would draw either as if it said something.

def texts(*keys):
    return dict.fromkeys(keys, str)


def part(name, item, **more):
    stale = texts("asOf", "olderThan")
    return dict({"notRecorded": bool, "stale": stale}, **more, **({name: [item]} if name else {}))


ASK_SHAPE = dict(texts("id", "type", "question", "why", "waits", "goesOn", "reach", "undo", "age"), rev=int, blocks=bool,
                 private=bool, recommended=texts("letter", "why"),
                 options=[texts("letter", "text", "for", "against", "means", "costs")])
STATUS_PLAN = dict(
    texts("title", "asOf", "dateFormat", "lead", "note", "shape"), live=bool,
    status=dict(texts("project", "since", "readAt"),
                where=part("remains", str, text=str,
                           lines=[dict(texts("label", "text", "age", "after"), folded=[str], open=[str])]),
                today=dict({"period": str}, **{name: {"items": [texts("text", "age")], "notKnown": [str], "age": str}
                                               for name in TODAY_PARTS}),
                happened=part("facts", texts("text", "source"), all=[str]),
                assumptions=part("items", texts("take", "ifWrong", "checked")),
                matters=part("items", texts("text", "why")),
                risks=part("items", texts("risk", "ifComes", "weDo")),
                road=part(None, None),
                asks=part("items", ASK_SHAPE, none=bool, unread=[str]),
                short=part("sentences", str)),
    timeline=dict(
        title=str, legend=texts("scoped", "estimate", "owner", "window", "done", "progress", "milestone"),
        axis=dict(texts("mode", "unitLabel", "nowLabel", "from", "to"), max=float, tickEvery=float, now=float),
        lanes=[{"name": str, "rows": [dict(texts("id", "label", "sub", "kind"), milestone=bool, key=bool)]}]))
KIND_WORDS = {str: "a text", bool: "true or false", int: "a whole number", float: "a number"}


def wrong_values(value, shape, path, err):
    if isinstance(shape, dict):
        if not isinstance(value, dict):
            err("%s must be an object" % path)
            return
        if shape is ASK_SHAPE and value.get("private") not in (None, False):
            shape = {"private": bool}  # what else it holds is judged by private_extras, which tells no text of it
        ident = value.get("id")
        if shape is not STATUS_PLAN and isinstance(ident, str) and ASK_ID_RE.match(ident):
            err = (lambda say, name: lambda message: say("ask %s: %s" % (name, message)))(err, ident)
        for key, inner in shape.items():
            if value.get(key) is not None:
                wrong_values(value[key], inner, "%s.%s" % (path, key) if path else key, err)
    elif isinstance(shape, list):
        if not isinstance(value, list):
            err("%s must be a list" % path)
            return
        for i, item in enumerate(value):
            wrong_values(item, shape[0], "%s[%d]" % (path, i), err)
    else:
        fits = is_number(value) if shape in (int, float) else isinstance(value, shape)
        if not fits or (shape is int and not isinstance(value, int)):
            err("%s must be %s" % (path, KIND_WORDS[shape]))
        elif shape is str and not value.strip() and (value or path.endswith("]")):
            err("%s is a blank text" % path)


# ---- the check ----

def network_references(page):
    """What in the page, outside its plan, would fetch from another host when it is opened."""
    body = DATA_RE.sub("", page)
    remote = r"(?:https?:)?//"
    # quoted or unquoted: src, href, data, poster, action
    found = re.findall(r"""(?<![\w-])(?:src|href|data|poster|action)\s*=\s*["']?\s*%s[^"'\s>]*""" % remote, body, re.I)
    # srcset holds a list: any remote URL in its value
    for m in re.finditer(r"""(?<![\w-])srcset\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", body, re.I):
        if re.search(r"(?:^|[\s,\"'])%s" % remote, m.group(1)):
            found.append(m.group(0))
    # <meta http-equiv=refresh content="0;url=https://...">
    for m in re.finditer(r"<meta\b[^>]*>", body, re.I):
        tag = m.group(0)
        if re.search(r"http-equiv\s*=\s*[\"']?\s*refresh", tag, re.I) and re.search(r"url\s*=\s*[\"']?\s*%s" % remote, tag, re.I):
            found.append(tag)
    found += re.findall(r"""@import[^;]*(?:https?:)?//[^;]*""", body, re.I)
    found += re.findall(r"""url\(\s*["']?\s*(?:https?:)?//[^)]*""", body, re.I)
    return found


def check_page(page, today):
    """(report lines, warnings, errors) for the filled page `page` read on the day `today` (an ordinal)."""
    lines, errors, warnings = [], [], []
    err, warn = errors.append, warnings.append

    m = DATA_RE.search(page)
    if not m:
        err("no roadmap-data block found")
    if not CORE_RE.search(page):
        err("no roadmap-core block found")
    if not m:
        return lines, warnings, errors
    data_text = m.group(1)
    if "<!--" in data_text:
        err('the plan holds "<!--", which changes how the page reads its script (fill.py escapes every "<")')
    try:
        D = json.loads(data_text)
    except ValueError as e:
        err("the plan is not valid JSON: %s" % e)
        return lines, warnings, errors
    if not isinstance(D, dict):
        err("the plan must be a JSON object")
        return lines, warnings, errors
    if D.get("shape") == "status":
        had = len(errors)
        wrong_values(D, STATUS_PLAN, "", err)
        if len(errors) > had:  # the rules below read these values: mend them first
            return lines, warnings, errors

    tm = re.search(r"<title>([^<]*)</title>", page[:8192])
    if not tm:
        err("no <title> in the first 8 KB")
    else:
        title = tm.group(1)
        if re.match(r"^(Example Roadmap|Roadmap|Untitled)$", title.strip(), re.I):
            err('the <title> is still the template\'s: "%s"' % title)
        if D.get("title") and D["title"].strip() != title.strip() and "&" not in title:
            warn('<title> "%s" and the plan\'s title "%s" differ' % (title, D["title"]))
        if re.search(r"[:\u2013\u2014-]\s", title):
            warn("the <title> looks like a name plus an explanation; keep it to the name")
    if re.search(r"EXAMPLE CONTENT|lorem ipsum", data_text, re.I):
        err("the plan still holds the template's example text")
    if re.search(r"</script", data_text, re.I):
        err('the plan holds "</script", which ends the block early')
    for ref in network_references(page):
        err("the page would load from the network when opened: %s" % ref.strip()[:80])
    if not D.get("title"):
        err("the plan has no title")
    if not D.get("lead") and D.get("shape") != "status":
        warn("no lead: the page has no bottom line")
    if D.get("asOf") and parse_day(D["asOf"]) is None:
        err("asOf is not a YYYY-MM-DD date: %s" % D["asOf"])
    if D.get("dateFormat") and D["dateFormat"] not in ("dmy", "mdy", "iso"):
        err("dateFormat must be dmy, mdy or iso")
    if D.get("shape") not in ("timeline", "train", "status"):
        err('shape must be "timeline", "train" or "status"')

    for i, f in enumerate(D.get("today") or []):
        if not f.get("title"):
            err("today[%d] has no title" % i)
        if f.get("state") and f["state"] not in STATES:
            err("today[%d].state must be one of %s" % (i, ", ".join(STATES)))

    ids = set()

    def check_id(id_, where, ids=ids):
        if not id_:
            err("%s has no id" % where)
            return
        if not valid_id(id_):
            err('%s id "%s" may use only letters, digits and _ - . ~ : @ + (it is a store path segment)' % (where, id_))
        if id_ in ids:
            err('the id "%s" is used twice' % id_)
        ids.add(id_)

    if D.get("shape") == "timeline":
        check_timeline(D, today, lines, err, warn, check_id)
    if D.get("shape") == "train":
        check_train(D, lines, err, warn, check_id)
    if D.get("shape") == "status":
        check_status(D, today, lines, err, warn, check_id)
    check_spend(D, err, warn)
    for i, s in enumerate(D.get("stops") or []):
        if not s.get("title"):
            err("stops[%d] has no title" % i)
    return lines, warnings, errors


# ---- shape "status": the page of a status meeting ----

def private_extras(plan):
    """[(id, [keys])] of the private asks that hold more than their number and their letters. The page is a file that
    can be passed on, so fill.py refuses to write such a one; only key names are ever told."""
    status = plan.get("status")
    asks = status.get("asks") if isinstance(status, dict) else None
    items = asks.get("items") if isinstance(asks, dict) else None
    out = []
    for i, a in enumerate(items if isinstance(items, list) else []):
        if isinstance(a, dict) and a.get("private") not in (None, False):
            extra = sorted(set(a) - PRIVATE_KEYS)
            letters = a.get("letters", [])
            if not (isinstance(letters, list) and all(isinstance(x, str) and LETTER_RE.match(x) for x in letters)):
                extra.append("letters")
            ident = a.get("id")
            if not (isinstance(ident, str) and ASK_ID_RE.match(ident)):  # it may be a text of his: never told
                extra.append("id (it is CEO-<n>)")
                ident = "status.asks.items[%d]" % i
            if extra:
                out.append((ident, extra))
    return out


def check_status(D, today, lines, err, warn, check_id):
    if not D.get("asOf"):
        err("a status page needs asOf (YYYY-MM-DD): the day it was written, to which its progress is counted")
    written = parse_day(D.get("asOf"))
    if written is not None and written > today:
        warn("asOf %s is after today: the page counts progress to that day" % D["asOf"])
    P = D.get("status")
    if not isinstance(P, dict):
        err('shape "status" needs a status object')
        return
    if not (isinstance(P.get("project"), str) and PROJECT_RE.match(P["project"])):
        err("status.project is the project's name in its role commands (atrio from /atrio-cto)")
    if P.get("since") and parse_day(P["since"]) is None:
        err("status.since is not a YYYY-MM-DD date: %s" % P["since"])
    if D.get("live"):
        err("a status page is not live: it asks no store for anything")
    for key in ("today", "built", "stops", "checklist", "notes", "spend"):
        if D.get(key):
            warn('shape "status" does not draw %s' % key)

    T = D.get("timeline") if isinstance(D.get("timeline"), dict) else {}
    road = any(isinstance(lane, dict) and lane.get("rows") for lane in T.get("lanes") or [])

    def section(key, names):
        """The section's object. An empty one must say so, and a filled one must not."""
        o = P.get(key) or {}
        filled = road if key == "road" else any(o.get(name) for name in names)
        says = o.get("notRecorded") is True or (key == "asks" and o.get("none") is True)
        if not filled and not says:
            err('status.%s is empty and does not say so: "notRecorded": true' % key
                + (' (or "none": true)' if key == "asks" else ""))
        if filled and says:
            err("status.%s says it is empty and is not" % key)
        s = o.get("stale")
        if s is not None:
            if not (parse_day(s.get("asOf")) is not None and s.get("olderThan")):
                err("status.%s.stale needs asOf (YYYY-MM-DD) and olderThan" % key)
        return o

    def entries(key, needed, others, most=None):
        o = section(key, ("facts", "all") if key == "happened" else ("items",))
        name = "facts" if key == "happened" else "items"
        items = o.get(name) or []
        if most and len(items) > most:
            err("status.%s.%s holds %d, at most %d" % (key, name, len(items), most))
        for i, x in enumerate(items):
            if not (isinstance(x, dict) and x.get(needed)):
                err("status.%s.%s[%d] has no %s" % (key, name, i, needed))
                continue
            for other in others:
                if not x.get(other):
                    warn('status.%s.%s[%d] has no %s: the page says "not said"' % (key, name, i, other))

    if P.get("today") is not None:
        check_short(D, err)
        check_asks(D, P.get("asks") or {}, lines, err, warn, check_id)
        return
    for path, there in (("readAt", P.get("readAt")), ("where.lines", (P.get("where") or {}).get("lines")),
                        ("asks.unread", (P.get("asks") or {}).get("unread"))):
        if there is not None:
            err("status.%s is drawn only beside status.today" % path)
    where = section("where", ("text", "remains"))
    if where.get("remains") and not where.get("text"):
        warn('status.where has no text: the page says "not said"')
    entries("happened", "text", ("source",), most=7)
    entries("assumptions", "take", ("ifWrong", "checked"), most=5)
    entries("matters", "text", ("why",))
    entries("risks", "risk", ("ifComes", "weDo"), most=5)
    section("road", ())
    if road:
        day = parse_day(D.get("asOf"))  # as the page counts it
        check_timeline(D, today if day is None else day, lines, err, warn, check_id,
                       "today" if day is None else "as of")
    short = section("short", ("sentences",))
    if short.get("sentences") and not 3 <= len(short["sentences"]) <= 5:
        warn("In short is three to five sentences")

    check_asks(D, section("asks", ("items",)), lines, err, warn, check_id)


def check_short(D, err):
    """The short form: its three parts are all there, and everything in them says how old it is."""
    P = D["status"]
    for key in sorted(k for k in P if k not in SHORT_PARTS and P[k] is not None):
        err("status.%s is not drawn beside status.today" % key)
    for part_, drawn in (("where", {"lines"}), ("asks", {"items", "none", "unread"})):
        for key in sorted(k for k, v in (P.get(part_) or {}).items() if k not in drawn and v is not None):
            err("status.%s.%s is not drawn beside status.today" % (part_, key))
    if D.get("timeline") is not None:
        err("timeline is not drawn beside status.today")
    read = READ_AT_RE.match(P.get("readAt") or "")
    if not read or read.group(1) != D.get("asOf"):
        err("status.readAt is the time of reading with its zone (2026-04-14T18:30:00+02:00), on the day asOf")
    lines = (P.get("where") or {}).get("lines") or []
    if len(lines) != 3:
        err("status.where.lines holds %d, not the three lines of the big picture" % len(lines))
    aged = [("where.lines[%d]" % i, x, ("label", "text", "age")) for i, x in enumerate(lines)]
    if not P["today"].get("period"):
        err("status.today has no period")
    for name in TODAY_PARTS:
        if P["today"].get(name) is None:
            err('status.today.%s is absent: an empty one holds its age alone' % name)
            continue
        aged.append(("today." + name, P["today"][name], ("age",)))
        aged += [("today.%s.items[%d]" % (name, i), x, ("text",))
                 for i, x in enumerate(P["today"][name].get("items") or [])]
    asks = P.get("asks") or {}
    if not (asks.get("items") or asks.get("unread")) and asks.get("none") is not True:
        err('status.asks is empty and does not say so: "none": true')
    if (asks.get("items") or asks.get("unread")) and asks.get("none"):
        err("status.asks says it is empty and is not")
    aged += [("asks.items[%d]" % i, x, ("age",)) for i, x in enumerate(asks.get("items") or []) if not x.get("private")]
    for where, item, keys in aged:
        for key in keys:
            if not item.get(key):
                err("status.%s has no %s" % (where, key))


def check_asks(D, asks, lines, err, warn, check_id):
    items = asks.get("items") or []
    big = private = 0
    ask_ids = set()  # the page keeps an ask and a timeline row of one id apart
    for i, a in enumerate(items):
        ident = a.get("id")
        is_id = isinstance(ident, str) and bool(ASK_ID_RE.match(ident))
        where = "ask %s" % (ident if ident and (is_id or not a.get("private")) else "status.asks.items[%d]" % i)
        if a.get("private"):
            private += 1
            if is_id:  # what else it may hold, a wrong id among it, is judged by private_extras
                check_id(ident, where, ask_ids)
            continue
        check_id(ident, where, ask_ids)
        if ident and not is_id:
            err("%s: its id is CEO-<n>" % where)
        big += check_ask(a, where, err, warn)
    for ident, extra in private_extras(D):
        err("ask %s is private and may hold its number and letters only, not: %s" % (ident, ", ".join(extra)))
    lines.append("Status: %d asks, %d big, %d private" % (len(items), big, private))


def check_ask(a, where, err, warn):
    """One ask that is not private; 1 when it is big."""
    kind = a.get("type")
    if kind not in ASK_TYPES:
        err("%s: type must be one of %s" % (where, ", ".join(ASK_TYPES)))
    if (a.get("rev") or 0) < 1:
        err("%s: rev must be a whole number from 1" % where)
    if not a.get("question"):
        err("%s has no question" % where)
    if a.get("blocks") is None:
        err("%s has no blocks: true when work waits for it, else false" % where)
    for key in ("why", "waits", "goesOn"):
        if not a.get(key):
            warn('%s has no %s: the page says "not said"' % (where, key))
    reach, undo = a.get("reach"), a.get("undo")
    for key, value, allowed in (("reach", reach, REACH), ("undo", undo, UNDO)):
        if value is None:
            warn('%s has no %s: the page says "not said"' % (where, key))
        elif value not in allowed:
            err("%s: %s must be one of %s" % (where, key, ", ".join(allowed)))
    big = reach in ("project", "outside") or undo == "no"
    options = a.get("options") or []
    letters = [str(o.get("letter")) for o in options]
    if kind == "input" and options:
        err("%s: an input has no options" % where)
    if kind == "decision" and not options:
        err("%s: a decision has options" % where)
    if kind == "action" and letters != ["A"]:
        err("%s: an action has the one option A" % where)
    if len(set(letters)) != len(letters) or not all(LETTER_RE.match(x) for x in letters):
        err("%s: each option has one capital letter of its own" % where)
    for o in options:
        if not o.get("text"):
            err("%s: option %s has no text" % (where, o.get("letter")))
        lacking = [k for k in ("for", "against", "means", "costs") if not o.get(k)]
        if big and lacking:
            err("%s is big: option %s lacks %s (the options in full)" % (where, o.get("letter"), ", ".join(lacking)))
    rec = a.get("recommended") or {}
    lacking = [name for name, value in (("letter", rec.get("letter") if options else True), ("why", rec.get("why")))
               if not value]
    if lacking:
        warn('%s has no recommended %s: the page says "not said"' % (where, " and ".join(lacking)))
    if rec.get("letter") and rec["letter"] not in letters:
        err("%s: recommended %s is no option" % (where, rec["letter"]))
    return int(big)


def check_timeline(D, today, lines, err, warn, check_id, day_word="today"):
    T = D.get("timeline") or {}
    A = T.get("axis") or {}
    mode = A.get("mode") if A.get("mode") in ("dates", "units") else None
    if not mode:
        err('timeline.axis.mode must be "dates" or "units"')
    frm = to = 0
    week = A.get("workweek", [1, 2, 3, 4, 5])
    if (not isinstance(week, list) or not week
            or any(not isinstance(d, int) or isinstance(d, bool) or d < 0 or d > 6 for d in week)):
        err("axis.workweek is a list of weekday numbers, 0 = Sunday .. 6 = Saturday")
        week = [1, 2, 3, 4, 5]
    if mode == "dates":
        frm, to = parse_day(A.get("from")), parse_day(A.get("to"))
        if frm is None or to is None:
            err("axis.from and axis.to must be YYYY-MM-DD dates")
        elif to < frm:
            err("axis.to is before axis.from")
    elif mode == "units":
        to = A.get("max")
        if not (is_number(to) and to > 0):
            err("axis.max must be a positive number of units")
            to = 0
        if not A.get("unitLabel"):
            warn("axis.unitLabel is empty: say what one unit is (hours of running work, weeks)")
    lanes = T.get("lanes") or []
    if not lanes:
        err("the timeline has no lanes")
    table = []
    for li, lane in enumerate(lanes):
        for ri, r in enumerate(lane.get("rows") or []):
            where = "lanes[%d].rows[%d] (%s)" % (li, ri, r.get("label") or "?")
            check_id(r.get("id"), where)
            if not r.get("label"):
                err("%s has no label" % where)
            if r.get("milestone"):
                if mode == "dates":
                    d = parse_day(r.get("at"))
                    if d is None:
                        err("%s: a milestone needs at: YYYY-MM-DD" % where)
                    elif frm is not None and to is not None and (d < frm or d > to):
                        err("%s: its date is outside the axis" % where)
                elif not (is_number(r.get("at")) and 0 <= r["at"] <= to):
                    err("%s: a milestone needs at: a number on the axis (0..%s)" % (where, to))
                table.append((r.get("id") or "?", "milestone", str(r.get("at")), ""))
                continue
            if r.get("kind") and r["kind"] not in KINDS:
                err("%s: kind must be one of %s" % (where, ", ".join(KINDS)))
            kind = r.get("kind") or "scoped"
            if mode == "dates":
                s, e = parse_day(r.get("start")), parse_day(r.get("end"))
                if s is None or e is None:
                    err("%s: start and end must be YYYY-MM-DD dates" % where)
                    continue
                if e < s:
                    err("%s: ends before it starts" % where)
                if frm is not None and to is not None and (s < frm or e > to):
                    err("%s: runs outside the axis" % where)
                if not workdays(s, e, week):
                    warn("%s: holds no working day of axis.workweek" % where)
                if kind == "done":
                    pct = 100
                else:
                    pct = date_pct(s, e, today, week)
                table.append((r.get("id") or "?", kind, "%s..%s" % (r["start"], r["end"]), "%d%% by the dates" % pct))
            elif mode == "units":
                s = r.get("start")
                length = r.get("length") if r.get("length") is not None else (
                    r["end"] - s if is_number(r.get("end")) and is_number(s) else None)
                if not (is_number(s) and is_number(length) and s >= 0 and length > 0):
                    err("%s: needs start >= 0 and a length (or end) > start" % where)
                elif s + length > to + 1e-9:
                    err("%s: runs past axis.max" % where)
                table.append((r.get("id") or "?", kind, "%s+%s" % (s, length), "no date-based progress (units axis)"))
    if D.get("live") and mode == "units":
        warn("live: true on a units axis: nothing moves with the date")
    lines.append("Timeline, %s axis%s" % (mode or "?", ", %s %s" % (day_word, fmt(today, "iso")) if mode == "dates" else ""))
    for r in table:
        lines.append("  %-16s %-9s %-24s %s" % r)


def check_train(D, lines, err, warn, check_id):
    stations = (D.get("train") or {}).get("stations") or []
    if not stations:
        err("the train has no stations")
    current = 0
    for i, s in enumerate(stations):
        where = "stations[%d] (%s)" % (i, s.get("title") or "?")
        check_id(s.get("id"), where)
        if not s.get("title"):
            err("%s has no title" % where)
        if s.get("state") not in STATION_STATES:
            err("%s: state must be one of %s" % (where, ", ".join(STATION_STATES)))
        if s.get("state") == "current":
            current += 1
        if (i > 0 and s.get("state") in STATION_STATES and stations[i - 1].get("state") in STATION_STATES
                and STATION_STATES.index(s["state"]) < STATION_STATES.index(stations[i - 1]["state"])):
            warn("%s: a %s station after a %s one -- the rail reads oldest first"
                 % (where, s["state"], stations[i - 1]["state"]))
    if current > 1:
        warn('%d stations are "current": the rail marks one place as now' % current)
    lines.append("Train: " + "  ".join("%s=%s" % (s.get("code") or s.get("id"), s.get("state")) for s in stations))


def check_spend(D, err, warn):
    P = D.get("spend")
    if P is None:
        return
    rows = P.get("rows") if isinstance(P, dict) else None
    if not rows:
        err("spend has no rows")
        return
    if not P.get("unit"):
        err("spend.unit is empty: name the installation's own unit (for example tokens)")
    for i, r in enumerate(rows):
        where = "spend.rows[%d] (%s)" % (i, r.get("label") or "?")
        if not r.get("label"):
            err("%s has no label" % where)
        kind = r.get("kind", "granted")
        if kind not in SPEND_KINDS:
            err("%s: kind must be one of %s" % (where, ", ".join(SPEND_KINDS)))
        if not (is_number(r.get("amount")) and r["amount"] >= 0):
            err("%s: amount must be a number, zero or more" % where)
            continue
        if r.get("spent") is not None and not (is_number(r["spent"]) and r["spent"] >= 0):
            err("%s: spent must be a number, zero or more" % where)
        if r.get("ceiling") is not None and not (is_number(r["ceiling"]) and r["ceiling"] >= r["amount"]):
            err("%s: ceiling must be a number, not below the amount" % where)
        if kind == "forecast" and (r.get("spent") or r.get("ceiling")):
            err("%s: a forecast is not granted, so it has no spent and no ceiling" % where)
        if kind == "granted" and is_number(r.get("spent")) and r["spent"] > r["amount"]:
            warn("%s: spent is above the granted amount" % where)


def main(argv):
    args = list(argv)
    today = None
    if "--today" in args:
        i = args.index("--today")
        if i + 1 >= len(args):
            print("usage: check.py <page.html> [--today YYYY-MM-DD]", file=sys.stderr)
            return 2
        today = parse_day(args[i + 1])
        if today is None:
            print("ERROR --today is not a YYYY-MM-DD date")
            return 2
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print("usage: check.py <page.html> [--today YYYY-MM-DD]", file=sys.stderr)
        return 2
    try:
        page = Path(args[0]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print("cannot read %s: %s" % (args[0], e), file=sys.stderr)
        return 2
    if today is None:
        today = datetime.now().date().toordinal()
    lines, warnings, errors = check_page(page, today)
    for line in lines:
        print(line)
    for w in warnings:
        print("WARN  " + w)
    for e in errors:
        print("ERROR " + e)
    if errors:
        print("ROADMAP CHECK: %d error(s)" % len(errors))
        return 1
    print("ROADMAP CHECK: OK" + (" (%d warning(s))" % len(warnings) if warnings else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
