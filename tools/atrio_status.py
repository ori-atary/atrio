"""Where the project stands, on one page for the CEO, read from its records.

    atrio_status.py page --out FILE            make the page: the big picture, today, what needs you
    atrio_status.py shown FILE [--link LINK]   the CEO has got it: the next status begins there and renews the link

Both take --project DIR (default: the git root above the current folder). Everything is read from the main checkout as
it lies there: the tickets, the CEO's asks, git, and by hand only "Blocked" in BOARD.md. `page` writes FILE, which lies
outside the project, whole or not at all, and changes nothing else. `shown` keeps the time of reading and the link in
atrio/status/<project>.json in the machine's config folder. There is no network.

What cannot be read is named on the page in its place, never guessed and never left out in silence. A private task
shows its number, its neutral title and where it stands, a private ask its number. docs/status.md says what each part
rests on. Exit 0 done, 1 refused, 2 a wrong command line. Standard library only.
"""
import argparse
import datetime
import json
import os
import re
import sys
import tarfile
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(os.path.dirname(HERE), "skills", "roadmap-page")  # this checkout's: an installed one may be older
sys.path[:0] = [HERE, os.path.join(SKILL, "scripts")]
import atrio_asks as asks  # noqa: E402 - the one reader of the asks
import atrio_paths  # noqa: E402
import atrio_tasks as tasks  # noqa: E402 - the one reader of the tickets
import check  # noqa: E402 - the page's own check
import fill  # noqa: E402

Stop = asks.Stop
DAY = datetime.timedelta(hours=24)
NO_GIT = "git does not answer"
_BOX = re.compile(r"\s*[-*+]\s+\[ \]\s*(.*)\Z")
_RELEASE = re.compile(r"(\d{4}-\d{2}-\d{2}), (\S+)\Z")
_REFRESHED = re.compile(r"^Refreshed:[ \t]*(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)", re.M)
_CHANGE = re.compile(r"^- r(\d+) \((\d{4}-\d{2}-\d{2} \d{2}:\d{2})\)", re.M)
_FULL = re.compile(r"(?<!\w)(%s):" % "|".join(asks.FULL_WORDS))
_LINK = re.compile(r"https://[^\s<>\"']+\Z")


# ------------------------------------------------------------------------------------------------------- words

def _day(text):
    """`2026-04-14` or `2026-04-14 18:30` in the page's form; as it is written where that is no such time."""
    for form, shown in (("%Y-%m-%d %H:%M", "%d/%m/%Y at %H:%M"), ("%Y-%m-%d", "%d/%m/%Y")):
        try:
            return datetime.datetime.strptime(text, form).strftime(shown)
        except ValueError:
            pass
    return text


def _when(moment):
    return moment.astimezone().strftime("%d/%m/%Y at %H:%M")


def _flat(lines):
    return " ".join((lines if isinstance(lines, str) else " ".join(lines)).split())


def _count(n, noun):
    return "%s %s%s" % (n or "No", noun, "" if n == 1 else "s")


def _named(ticket):
    return "%s: %s" % (ticket.tid, ticket.title or "(no title)")


def _shown(value):
    """The plan with the control characters of every text written out."""
    if isinstance(value, str):
        return tasks.visible(value)
    if isinstance(value, dict):
        return {key: _shown(inner) for key, inner in value.items()}
    return [_shown(inner) for inner in value] if isinstance(value, list) else value


# ------------------------------------------------------------------------------------------------- the last status

def _kept(project):
    profile = atrio_paths.profile_path(os.environ)
    if not profile:
        raise Stop("no config folder for the last status: set CLAUDE_CONFIG_DIR or the home folder")
    return os.path.join(os.path.dirname(profile), "status", asks.project_name(project) + ".json")


def _last(project):
    """(the time of the last status, its link, whether that is known): None, None, True before the first one."""
    path = _kept(project)
    if not os.path.lexists(path):
        return None, None, True
    try:
        kept = json.loads(asks._read(path))
        read = datetime.datetime.fromisoformat(kept["read"])
        if read.tzinfo is None or not (kept["link"] is None or _LINK.match(kept["link"])):
            raise ValueError
    except (Stop, ValueError, KeyError, TypeError):
        return None, None, False
    return read, kept["link"], True


# ------------------------------------------------------------------------------------------------- the big picture

def _unreadable(ticket):
    """Why it is not known where the ticket stands; None when it is."""
    if ticket.broken:
        return ticket.broken
    return "its header does not say one state" if ticket.two_states or ticket.state not in tasks.STATES else None


def _approved(project, epic, objective):
    """When the CEO approved this objective: the day of the file in which it stands word for word."""
    for name in tasks._approved_names(epic):
        for path in tasks._approval_paths(project, name):
            try:
                found = os.path.isfile(path) and tasks._stands_in(objective, asks._read(path))
            except Stop:
                continue
            if found:
                day = os.path.basename(name)[:len("2026-01-01")]
                return "approved on %s" % _day(day) if tasks._DAY.match(day) else "approved in %s" % name
    return "its approval was not found"


def _release(project, epic):
    said = epic.head.get("release")
    if said is None:
        return "No date has been given."
    match = _RELEASE.match(said)
    if not match or _day(match.group(1)) == match.group(1) or not any(
            os.path.isfile(path) for path in tasks._approval_paths(project, match.group(2))):
        return "The date is not known: the line `release:` in %s does not name a day and a decision." % epic.tid
    return "The release is set for %s." % _day(match.group(1))


def _open_boxes(epic):
    out, inside = [], False
    for line in epic.parts.get("Definition of done", []):
        box = _BOX.match(line)
        if box:
            out.append(box.group(1))
        elif inside and line.startswith((" ", "\t")) and not re.match(r"\s*[-*+]\s", line):
            out[-1] += " " + line.strip()
            continue
        inside = bool(box)
    return [text or "(an empty box)" for text in out]


def big_picture(project, board, read):
    """The three lines on the first epic in work, in the backlog's order."""
    epic, why = None, "no epic is in work"
    for tid in tasks._entries(board):
        found = board.by_id.get(tid)
        if not tasks.is_epic_id(tid) or (found and not _unreadable(found) and found.state != "in work"):
            continue
        if found is None or _unreadable(found):  # it may be the one in work, so none behind it is taken for that
            why = "%s has no ticket" % tid if found is None else "the ticket of %s cannot be read" % tid
        else:
            epic = found
        break
    if board.backlog_fault:
        epic, why = None, "the backlog " + board.backlog_fault
    name = epic.title or epic.tid if epic else "the work"
    lines = [{"label": label, "text": "Not known: %s." % why, "age": read}
             for label in ("What %s is for" % name, "How many of its tasks are done", "What is still missing")]
    if epic is None:
        return lines
    what, done, missing = lines
    objective = _flat(epic.parts.get("Objective", []))
    what["text"] = "Held privately." if epic.private else objective or "Not known: %s says no objective." % epic.tid
    if objective and not epic.private:
        what["age"] = _approved(project, epic, objective)
    missing["after"] = _release(project, epic)
    if not epic.private:
        missing["open"] = _open_boxes(epic)
    listed = epic.listed()
    if listed is None:
        done["text"] = missing["text"] = "Not known: the list of tasks in %s cannot be read." % epic.tid
        return lines
    have, dark = [], []
    for tid in listed:
        ticket = board.by_id.get(tid)
        if ticket is None or _unreadable(ticket):
            dark.append("%s (%s)" % (tid, "no ticket" if ticket is None else "its ticket cannot be read"))
        elif ticket.state != "dropped":
            have.append(ticket)
    left = [t for t in have if t.state not in tasks.MET]
    missed = sum(t.state == "missed" for t in have)
    done["text"] = "%d of %d are built, %d of these accepted%s.%s" % (
        len(have) - len(left), len(have) + len(dark), sum(t.state == "achieved" for t in have),
        " and %d closed as missed" % missed if missed else "",
        " Not known: %s." % ", ".join(dark) if dark else "")
    missing["text"] = "%s left%s." % (_count(len(left), "task") + (" is" if len(left) == 1 else " are"),
                                      ", and of %d it is not known" % len(dark) if dark else "")
    missing["folded"] = [_named(t) + (" (in work)" if t.state == "in work" else "") for t in left]
    return lines


# --------------------------------------------------------------------------------------------------------- today

def _finished(board, old):
    """What is done now and was not in the older tickets, and of what that is not known."""
    items, dark = [], []
    for ticket in board.tickets:
        before = old.by_id.get(ticket.tid)
        if _unreadable(ticket) or ticket.state not in tasks.DONE:
            continue
        if before is not None and _unreadable(before):
            dark.append("%s: its ticket could not be read at that time, so when it was finished is not known"
                        % ticket.tid)
            continue
        was = before.state if before is not None else ""
        if ticket.state == was or (ticket.state == "built" and was in tasks.MET):
            continue
        words = {"built": "built", "missed": "closed as missed", "dropped": "dropped",
                 "achieved": "accepted" if was in tasks.MET else "built and accepted"}[ticket.state]
        items.append({"text": "%s: %s" % (_named(ticket), words)})
    return items, dark


def finished(project, folder, board, start):
    """The tickets' states now against those in the last commit before `start` that changed a ticket. Only the line of the
    work changes them: the newest commit of all may lie on a branch, which holds them as they were when it was cut, and
    the first parents lead onto the old `main` where the work line moved forward to a pull request's merge commit.
    Without `--full-history` git skips the work behind a merge whose tickets are those of its first parent."""
    commit = tasks._git(project, "rev-list", "-1", "--full-history", "--before=" + start.isoformat(), "HEAD", "--",
                        folder + "/").strip()
    if commit and tasks._git(project, "ls-tree", "--name-only", commit, "--", folder + "/").strip():
        with tempfile.TemporaryDirectory(prefix="atrio-status-") as temp:
            packed = os.path.join(temp, "then.tar")
            tasks._git(project, "archive", "--format=tar", "--output=" + packed, commit, "--", folder)
            try:
                with tarfile.open(packed) as tar:
                    tar.extractall(temp, filter="data")
                old = tasks.Board(os.path.join(temp, *folder.split("/")))  # the same reader for both times
            except (tarfile.TarError, Stop):  # empty where .gitattributes leaves the folder out of an archive
                return [], ["what was finished: git does not hand out the tickets of that time"]
        if old.tickets:
            return _finished(board, old)
    first = _commits(project, "--reverse", "HEAD", "--", folder)
    return [], ["what was finished before %s" % _when(datetime.datetime.fromisoformat(first[0])) if first
                else "what was finished: no ticket is in git yet"]


def _commits(project, *which):
    """The times of the commits that `git log` names, in its order."""
    return tasks._git(project, "log", "--no-show-signature", "--format=%cI", *which).split()


def _sign_of_life(project, folder, ticket):
    """The newest commit that a branch of the task holds and the main line does not, or that touched its ticket."""
    try:
        refs = [ref for ref in tasks._git(project, "for-each-ref", "--format=%(refname)", "refs/heads",
                                          "refs/remotes").splitlines() if tasks.task_of(ref) == ticket.tid]
        found = _commits(project, "-1", "HEAD", "--", folder + "/" + ticket.where)
        if refs:
            found += _commits(project, "-1", *refs, "--not", "HEAD", "--")
    except Stop:
        return "last sign of life not known: " + NO_GIT
    if not found:
        return "no commit yet"
    return "last sign of life on " + _when(max(map(datetime.datetime.fromisoformat, found)))


def _whose(ticket):
    seat = tasks._seat_of(ticket)
    if seat is None:
        return "whose it is, its ticket does not say"
    return "with the Team Lead" + (" at the seat " + seat if seat != "tl" else "")


def in_work(project, folder, board):
    items = [{"text": "%s, %s" % (_named(t), _whose(t)), "age": _sign_of_life(project, folder, t)}
             for t in _active(board)]
    return items, ["%s: its ticket cannot be read: %s" % (t.tid, _unreadable(t)) for t in board.tickets
                   if _unreadable(t)]


def _active(board):
    return [t for t in board.tickets if not t.epic and not _unreadable(t) and t.state == "in work"
            and tasks._waiting(t) is None]


def _why_none(board, found):
    """Why the next task cannot be taken; None when one can, or when none is left."""
    unsure = tasks._unsure(board)
    if unsure:
        return "Nothing can be taken: %s" % "; ".join(unsure)
    ahead = [(tid, t) for tid, t in tasks._in_order(board) if t is None or t.state not in tasks.DONE + ("in work",)]
    first = None
    for tid, ticket in ahead:
        why = ["it has no ticket"] if ticket is None else tasks._blocks(board, ticket, "tl", found)
        if not why:
            return None
        if ticket is not None and ticket.private:
            why = ["why is held privately"]
        first = first or "%s: %s" % (tid if ticket is None else _named(ticket), "; ".join(why))
    return first and "Nothing can be taken. The next one is %s%s" % (
        first, "; %d behind it are blocked too" % (len(ahead) - 1) if len(ahead) > 1 else "")


def _by_hand(project):
    """("Blocked" in BOARD.md, a text each; its age), as somebody wrote it there."""
    where = asks._page_rel(project)
    if where is None:
        raise Stop("what is blocked by hand: there is no BOARD.md")
    try:
        text = asks._plain(asks._read(asks._path(project, where)))
    except Stop:
        raise Stop("what is blocked by hand: %s cannot be read" % where) from None
    part = re.search(r"^## +Blocked\b[^\n]*\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S)
    if not part:
        raise Stop('what is blocked by hand: %s has no part "Blocked"' % where)
    items = []
    for line in part.group(1).split("\n"):
        if items and line.startswith((" ", "\t")) and line.strip():
            items[-1] += " " + line.strip()
        elif line.strip():
            items.append(re.sub(r"^[-*+]\s+", "", line.strip()))
    said = _REFRESHED.search(text)
    return ([item for item in items if item.strip(" .").lower() not in ("nothing", "none", "")],
            "written by hand, " + ("as of " + _day(said.group(1)) if said else "when is not said"))


def stuck(project, board, found, waiting):
    items, dark = [], []
    for ticket in board.tickets:
        what = None if ticket.epic or _unreadable(ticket) or ticket.state != "in work" else tasks._waiting(ticket)
        if what is not None:
            over = None if ticket.private else tasks._over(board, ticket)
            items.append("%s, waits for: %s%s" % (_named(ticket), "held privately" if ticket.private else what,
                                                  "; %s by now" % over if over else ""))
    paused = tasks._paused(board.folder)
    if paused is not None:
        items.append("The queue is paused: %s" % paused)
    elif not _active(board):
        try:
            why = _why_none(board, found)
        except Stop as fault:
            dark.append("whether a task can be taken: %s" % fault)
        else:
            items += [why] if why else []
    for ask in waiting:
        if ask.blocks():
            hidden = ask.faults or ask.keys.get("private") == "yes"
            items.append("Work waits for your decision CEO-%d%s" % (ask.n, "" if hidden else ": " + ask.title))
    items = [{"text": text} for text in items]
    try:
        texts, age = _by_hand(project)
    except Stop as why:
        dark.append(str(why))
    else:
        items += [{"text": text, "age": age} for text in texts]
    return items, dark


# ------------------------------------------------------------------------------------------------ what needs you

def _in_full(ask):
    """{letter: {"for": .., "against": .., "means": .., "costs": ..}} of "The options in full"."""
    said, letter = {}, None
    for line in ask.parts.get("The options in full", "").split("\n"):
        match = asks._FULL_OPTION.match(line)
        if match and match.group(1) in ask.options():
            letter, line = match.group(1), line[match.end():]
        said[letter] = said.get(letter, "") + line + "\n"
    out = {}
    for letter, text in said.items():
        pieces = _FULL.split(text)
        for word, words in zip(pieces[1::2], pieces[2::2]):
            words = _flat(re.sub(r"(?m)^\s*[-*]+\s*|[\s*-]+\Z", "", words)).lstrip("*- ")
            account = out.setdefault(letter, {})
            account[word.lower()] = (account.get(word.lower(), "") + " " + words).strip()
    return out


def _asked(ask):
    rev = int(ask.keys["rev"])
    if rev == 1:
        return "asked on " + _day(ask.keys["asked"])
    times = [when for n, when in _CHANGE.findall(ask.parts.get("Changes", "")) if int(n) == rev]
    return "changed on " + _day(times[-1]) if times else "asked on %s, changed since" % _day(ask.keys["asked"])


def _card(ask):
    """One open ask as the page takes it; a private one is its number."""
    keys, ident = ask.keys, "CEO-%d" % ask.n
    if keys["private"] == "yes":
        return {"id": ident, "private": True}
    part = {name: _flat(text) for name, text in ask.parts.items()}
    full, options = _in_full(ask), ask.options()
    letter, _, reason = part["Recommended"].partition(":")
    chosen = keys["type"] != "input" and letter in options
    card = {"id": ident, "rev": int(keys["rev"]), "type": keys["type"], "blocks": ask.blocks(), "age": _asked(ask),
            "question": ask.title,
            "why": part["Why it matters"] + (" For exactly: " + part["For exactly"] if "For exactly" in part else ""),
            "options": [dict(full.get(name, {}), letter=name, text=text) for name, text in options.items()],
            "recommended": {"letter": letter, "why": reason.strip()} if chosen else {"why": part["Recommended"]},
            "waits": part["Waits for it"], "goesOn": part["Goes on without it"]}
    card.update((key, keys[key]) for key in ("reach", "undo") if keys.get(key))
    return card


def what_needs_you(project, every, waiting):
    items = [_card(ask) for ask in waiting if not ask.faults]
    unread = ["CEO-%d: its file does not hold the form, so it is not shown" % ask.n for ask in waiting if ask.faults]
    if not asks.has_asks(project):
        unread.append("the decisions: there is no folder %s" % asks.asks_rel(project))
    where = asks._page_rel(project)
    if where is not None:
        try:
            lines = asks._plain(asks._read(asks._path(project, where))).split("\n")
        except Stop:
            unread.append("whether a decision stands on the CEO's page alone: %s cannot be read" % where)
            lines = []
        inside = False
        for line in lines:
            if re.match(r"#{1,2}\s", line):
                inside = bool(asks._HEADING.match(line))
            bullet = inside and asks._BULLET.match(line)
            if bullet and int(bullet.group(1)) not in every:
                unread.append("CEO-%s: it stands on the CEO's page and has no file" % bullet.group(1))
    return {"items": items, "unread": unread, "none": not (items or unread)}


# ------------------------------------------------------------------------------------------------------ the page

def _project_and_folder(project):
    """The tickets' folder, relative to the project. Raise Stop in a linked worktree; without git, nothing is refused."""
    folder = tasks.tickets_folder(project)
    try:
        tasks._git(project, "rev-parse", "--git-dir")
    except Stop:
        return folder
    tasks.main_checkout(project, os.path.join(project, *folder.split("/")))
    return folder


def plan_of(project, now):
    """(the page's plan, the faults that `atrio_tasks.py check` finds in the tickets)."""
    name, folder = asks.project_name(project), _project_and_folder(project)
    last, _, known = _last(project)
    start = min(now - DAY, last or now)
    board = tasks.Board(os.path.join(project, *folder.split("/")))
    found = tasks.faults(board, project)[0]
    every = asks.load_asks(project)
    waiting = asks._ordered(every)
    read = "read on " + _when(now)
    period = "Since your last status, on %s." if last == start else "The last 24 hours: since %s."
    period = period % _when(start) + (
        " When your last status was cannot be read." if not known else " No earlier status is known." if last is None else "")
    try:
        done = finished(project, folder, board, start)
    except Stop:
        done = [], ["what was finished: " + NO_GIT]
    today = {"finished": done, "inWork": in_work(project, folder, board),
             "stuck": stuck(project, board, found, waiting)}
    return _shown({
        "title": name.upper() + " status", "asOf": now.strftime("%Y-%m-%d"), "dateFormat": "dmy", "shape": "status",
        "status": {
            "project": name, "readAt": now.isoformat(timespec="seconds"),
            "where": {"lines": big_picture(project, board, read)},
            "today": dict({key: {"items": items, "notKnown": dark, "age": read} for key, (items, dark) in today.items()},
                          period=period),
            "asks": what_needs_you(project, every, waiting)}}), found


def page(project, out):
    try:
        asks._outside(project, out)
    except Stop:
        raise Stop("%s is inside the project: a status is no record of it, so name a file outside" % out) from None
    now = datetime.datetime.now().astimezone()
    plan, found = plan_of(project, now)
    try:
        text = fill.fill_text(asks._read(str(fill.DEFAULT_TEMPLATE)), json.dumps(plan))
    except fill.FillError as why:
        raise Stop("no page was made: %s" % why) from None
    wrong = check.check_page(text, now.toordinal())[2]
    if wrong:
        raise Stop("no page was made, for it would be wrong: %s" % "; ".join(wrong))
    asks._write(out, text)
    status, link = plan["status"], _last(project)[1]
    cards, unread = status["asks"]["items"], status["asks"]["unread"]
    lines = ["written: %s" % out, "publish it at: %s" % link if link else "publish it as a new private page",
             "where we are: %s" % status["where"]["lines"][1]["text"],
             "decisions that wait: %d%s" % (len(cards), ", and %d not known" % len(unread) if unread else "")]
    if found:
        lines.append("note: faults in the tickets: %d, so the page may be wrong: run atrio_tasks.py check" % len(found))
    return lines


def shown(project, path, link):
    if link is not None and not _LINK.match(link):
        raise Stop("%s is no link: it begins with https://" % link)
    match = check.DATA_RE.search(asks._read(path))
    try:
        status = json.loads(match.group(1))["status"]
        name, read = status["project"], datetime.datetime.fromisoformat(status["readAt"])
    except (AttributeError, KeyError, TypeError, ValueError):
        raise Stop("%s is no page of this program" % path) from None
    if name != asks.project_name(project) or read.tzinfo is None:
        raise Stop("%s is the page of the project %s" % (path, name))
    link = link or _last(project)[1]
    asks._write(_kept(project), json.dumps({"read": status["readAt"], "link": link}, indent=2) + "\n", secret=True)
    return ["kept: the next status begins at %s" % _when(read)]


def main(argv):
    parser = argparse.ArgumentParser(prog="atrio_status.py", description="Where the project stands, on one page.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", help="the project's folder (default: the git root above the current folder)")
    subs = parser.add_subparsers(dest="command", required=True)
    one = subs.add_parser("page", parents=[common], help="make the page")
    one.add_argument("--out", required=True, help="the file to write, outside the project")
    one = subs.add_parser("shown", parents=[common], help="the CEO has got the page")
    one.add_argument("file")
    one.add_argument("--link", help="where it was published (default: the link it had before)")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return 0 if exc.code == 0 else 2
    project = os.path.abspath(args.project) if args.project else asks._find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        print("atrio_status: no project folder found", file=sys.stderr)
        return 2
    try:
        lines = page(project, args.out) if args.command == "page" else shown(project, args.file, args.link)
        print("\n".join(map(tasks.visible, lines)))
        return 0
    except Stop as why:
        print("atrio_status: %s" % "\n".join(map(tasks.visible, str(why).split("\n"))), file=sys.stderr)
    except OSError as exc:
        print("atrio_status: a file could not be read or written (%s)" % exc, file=sys.stderr)
    return 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
