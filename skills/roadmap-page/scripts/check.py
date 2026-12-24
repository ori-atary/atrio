#!/usr/bin/env python3
"""roadmap-page: check a filled page before it is shown.

    python check.py <page.html> [--today YYYY-MM-DD]

Reads the page's plan (the roadmap-data block), checks it against the schema in references/data.md, checks that the
page asks for nothing from the network, and prints what each stage shows by the dates on --today (default: today).
The page's own drawing code also holds these rules in JavaScript (the roadmap-core block); this file is its Python
twin, and its tests pin the two to the same numbers. Standard library only.
Exit 0 = no errors (warnings may still print), 1 = errors, 2 = the file cannot be read or the usage is wrong.
"""
import html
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
    """A number the page can draw: no true/false, nothing infinite or beyond what a float holds."""
    return isinstance(v, (int, float)) and not isinstance(v, bool) and abs(v) <= sys.float_info.max


def drawn_number(v):
    """The number the page's `+value` makes of an axis setting (a number, or a string holding one), or None."""
    if isinstance(v, str) and re.match(r"^\s*[+-]?(\d+(\.\d*)?|\.\d+)([eE][+-]?\d+)?\s*$", v):
        v = float(v)
    return v if is_number(v) else None


# ---- the plan's shape: a part that cannot be read is named, never a traceback ----

def as_object(value, where, err):
    """`value` if it is an object. A missing or empty one reads as {}; anything else is an error, and reads as {}."""
    if isinstance(value, dict):
        return value
    if value:
        err("%s must be an object" % where)
    return {}


def objects(value, where, err):
    """[(index, item)] for the objects in the list `value`. A missing or empty list gives none; a value that is no
    list, and each item that is no object, is an error."""
    if not value:
        return []
    if not isinstance(value, list):
        err("%s must be a list" % where)
        return []
    found = []
    for i, item in enumerate(value):
        if isinstance(item, dict):
            found.append((i, item))
        else:
            err("%s[%d] must be an object" % (where, i))
    return found


# Each field the page's script prints: absent, null and false print nothing. A title is text; any other text may be a
# number. A list or an object would show as "[object Object]" or stop the script.
def texts(part, where, names, err):
    for name in names:
        v = part.get(name)
        if v is None or v is False or isinstance(v, str):
            continue
        if not name.lower().endswith("title") and is_number(v):
            continue
        err("%s%s must be text" % (where and where + ".", name))


def text_list(value, where, err):
    if value and not isinstance(value, list):
        err("%s must be a list" % where)
    for i, v in enumerate(value if isinstance(value, list) else []):
        if not (isinstance(v, str) or is_number(v)):
            err("%s[%d] must be text" % (where, i))


def no_box(part, where, names, err):
    """A word from a fixed set, or a flag: a list or an object is true to the page's script and empty to Python."""
    for name in names:
        if isinstance(part.get(name), (list, dict)):
            err("%s%s must be a single value" % (where and where + ".", name))


def not_json(constant):
    raise ValueError("%s is not a number the page can read" % constant)


def finite(text):
    v = float(text)
    return v if is_number(v) else not_json(text)


# ---- the check ----

def network_references(page):
    """What in the page, outside its plan, would fetch from another host when it is opened."""
    body = DATA_RE.sub("", page)
    remote = r"(?:https?:)?//"
    # quoted or unquoted: src, href, data, poster, action, background
    found = re.findall(r"""(?<![\w-])(?:src|href|data|poster|action|background)\s*=\s*["']?\s*%s[^"'\s>]*""" % remote, body, re.I)
    # srcset and imagesrcset hold a list: any remote URL in the value
    for m in re.finditer(r"""(?<![\w-])(?:image)?srcset\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", body, re.I):
        if re.search(r"(?:^|[\s,\"'])%s" % remote, m.group(1)):
            found.append(m.group(0))
    # <meta http-equiv=refresh content="0;url=https://...">
    for m in re.finditer(r"<meta\b[^>]*>", body, re.I):
        tag = m.group(0)
        if re.search(r"http-equiv\s*=\s*[\"']?\s*refresh", tag, re.I) and re.search(r"url\s*=\s*[\"']?\s*%s" % remote, tag, re.I):
            found.append(tag)
    found += re.findall(r"""@import[^;]*(?:https?:)?//[^;]*""", body, re.I)
    # CSS, in the page and in each style attribute that holds an entity such as &quot;
    found += css_references(body)
    for m in re.finditer(r"""(?<![\w-])style\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", body, re.I):
        if "&" in m.group(1):
            value = m.group(1)[1:-1] if m.group(1)[0] in "\"'" else m.group(1)
            found += css_references(html.unescape(value))
    return found


# a comment, a string (with its escapes; it ends at the line's end at the latest) or a parenthesis
CSS_TOKEN = re.compile(r"""/\*.*?(?:\*/|\Z)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?|[()]""", re.S)


def css_references(css):
    """The remote images that `css` names by url() or image-set()."""
    remote = r"(?:https?:)?//"
    found = re.findall(r"""url\(\s*%s[^)]*""" % remote, css, re.I)
    # a quoted name: read to the closing parenthesis as CSS does, over comments, strings and inner parentheses
    for m in re.finditer(r"(?:url|image-set)\(", css, re.I):
        depth = 1
        for t in CSS_TOKEN.finditer(css, m.end()):
            token = t.group(0)
            if token == "(":
                depth += 1
            elif token == ")":
                depth -= 1
                if not depth:
                    break
            elif token[0] in "\"'" and re.match(r"""["']\s*%s""" % remote, token):
                found.append(css[m.start():t.end()])
                break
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
        D = json.loads(data_text, parse_constant=not_json, parse_float=finite)
    except ValueError as e:
        err("the plan is not valid JSON: %s" % e)
        return lines, warnings, errors
    if not isinstance(D, dict):
        err("the plan must be a JSON object")
        return lines, warnings, errors

    tm = re.search(r"<title>([^<]*)</title>", page[:8192])
    if not tm:
        err("no <title> in the first 8 KB")
    else:
        title = tm.group(1)
        if re.match(r"^(Example Roadmap|Roadmap|Untitled)$", title.strip(), re.I):
            err('the <title> is still the template\'s: "%s"' % title)
        if isinstance(D.get("title"), str) and D["title"] and D["title"].strip() != title.strip() and "&" not in title:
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
    elif not isinstance(D["title"], str):
        err("title must be text")
    if not D.get("lead"):
        warn("no lead: the page has no bottom line")
    texts(D, "", ["lead", "note", "todayTitle", "built", "stopsTitle", "youWord"], err)
    no_box(D, "", ["asOf", "dateFormat"], err)
    if D.get("asOf") and parse_day(D["asOf"]) is None:
        err("asOf is not a YYYY-MM-DD date: %s" % D["asOf"])
    if D.get("dateFormat") and D["dateFormat"] not in ("dmy", "mdy", "iso"):
        err("dateFormat must be dmy, mdy or iso")
    if D.get("shape") not in ("timeline", "train"):
        err('shape must be "timeline" or "train"')

    for i, f in objects(D.get("today"), "today", err):
        if not f.get("title"):
            err("today[%d] has no title" % i)
        texts(f, "today[%d]" % i, ["title", "chip", "text"], err)
        no_box(f, "today[%d]" % i, ["state"], err)
        if f.get("state") and f["state"] not in STATES:
            err("today[%d].state must be one of %s" % (i, ", ".join(STATES)))

    ids = set()

    def check_id(id_, where):
        if not id_:
            err("%s has no id" % where)
            return
        if not valid_id(id_):
            err('%s id "%s" may use only letters, digits and _ - . ~ : @ +' % (where, id_))
        if not isinstance(id_, str):
            return
        if id_ in ids:
            err('the id "%s" is used twice' % id_)
        ids.add(id_)

    if D.get("shape") == "timeline":
        check_timeline(D, today, lines, err, warn, check_id)
    if D.get("shape") == "train":
        check_train(D, lines, err, warn, check_id)
    check_spend(D, err, warn)
    for i, s in objects(D.get("stops"), "stops", err):
        if not s.get("title"):
            err("stops[%d] has no title" % i)
        texts(s, "stops[%d]" % i, ["title", "sub", "see", "needs"], err)
        no_box(s, "stops[%d]" % i, ["mark"], err)
    checklist = as_object(D.get("checklist"), "checklist", err)
    texts(checklist, "checklist", ["title", "note"], err)
    text_list(checklist.get("items"), "checklist.items", err)
    for i, n in objects(D.get("notes"), "notes", err):
        texts(n, "notes[%d]" % i, ["bold", "text"], err)
    return lines, warnings, errors


def check_timeline(D, today, lines, err, warn, check_id):
    T = as_object(D.get("timeline"), "timeline", err)
    A = as_object(T.get("axis"), "timeline.axis", err)
    texts(T, "timeline", ["title"], err)
    legend = as_object(T.get("legend"), "timeline.legend", err)
    texts(legend, "timeline.legend", ["scoped", "estimate", "owner", "window", "done", "progress", "milestone"], err)
    texts(A, "timeline.axis", ["unitLabel", "nowLabel"], err)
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
        # the page reads these two as `+(value || default)`, and draws one tick per step
        if A.get("tickEvery"):
            step = drawn_number(A["tickEvery"])
            if step is None or step <= 0:
                err("timeline.axis.tickEvery must be a positive number")
            elif to / step > 1000:
                err("timeline.axis.tickEvery gives more than 1000 ticks")
        if A.get("now") and drawn_number(A["now"]) is None:
            err("timeline.axis.now must be a number")
        if not A.get("unitLabel"):
            warn("axis.unitLabel is empty: say what one unit is (hours of running work, weeks)")
    if not T.get("lanes"):
        err("the timeline has no lanes")
    table = []
    for li, lane in objects(T.get("lanes"), "timeline.lanes", err):
        texts(lane, "timeline.lanes[%d]" % li, ["name"], err)
        for ri, r in objects(lane.get("rows"), "timeline.lanes[%d].rows" % li, err):
            where = "lanes[%d].rows[%d] (%s)" % (li, ri, r.get("label") or "?")
            check_id(r.get("id"), where)
            path = "timeline.lanes[%d].rows[%d]" % (li, ri)
            texts(r, path, ["label", "sub"], err)
            no_box(r, path, ["kind", "milestone", "key"], err)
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
    lines.append("Timeline, %s axis%s" % (mode or "?", ", today " + fmt(today, "iso") if mode == "dates" else ""))
    for r in table:
        lines.append("  %-16s %-9s %-24s %s" % r)


def check_train(D, lines, err, warn, check_id):
    train = as_object(D.get("train"), "train", err)
    texts(train, "train", ["title"], err)
    value = train.get("stations")
    if not value:
        err("the train has no stations")
    found = objects(value, "train.stations", err)
    stations = [s for _, s in found]
    current, before = 0, None
    for i, s in found:
        where = "stations[%d] (%s)" % (i, s.get("title") or "?")
        check_id(s.get("id"), where)
        path = "train.stations[%d]" % i
        texts(s, path, ["title", "code", "when", "chip", "lead", "text", "you"], err)
        text_list(s.get("items"), path + ".items", err)
        if not s.get("title"):
            err("%s has no title" % where)
        if s.get("state") not in STATION_STATES:
            err("%s: state must be one of %s" % (where, ", ".join(STATION_STATES)))
        if s.get("state") == "current":
            current += 1
        if (before is not None and s.get("state") in STATION_STATES and before.get("state") in STATION_STATES
                and STATION_STATES.index(s["state"]) < STATION_STATES.index(before["state"])):
            warn("%s: a %s station after a %s one -- the rail reads oldest first"
                 % (where, s["state"], before["state"]))
        before = s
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
    texts(P, "spend", ["title", "unit", "note", "grantedTitle", "forecastTitle"], err)
    if not P.get("unit"):
        err("spend.unit is empty: name the installation's own unit (for example tokens)")
    for i, r in objects(rows, "spend.rows", err):
        where = "spend.rows[%d] (%s)" % (i, r.get("label") or "?")
        if not r.get("label"):
            err("%s has no label" % where)
        texts(r, "spend.rows[%d]" % i, ["label"], err)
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
