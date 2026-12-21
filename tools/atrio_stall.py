"""Which sub-agents have gone silent, for how long, and what each was last doing (backlog item 17).

A sub-agent that hangs mid-command still reads as "running" and blocks its lane without a sign. This tool reads the
sub-agents' transcripts and reports. It only reads: stopping or respawning an agent stays the TL's act.

Usage (the project is the working directory, or --project PATH; the transcript folder is found as atrio_spend.py does)
  atrio_stall.py [--minutes 20] [--hours 24] [--parent tl|<session id prefix>] [--json] [--folder F | --config-dir D]

Exit codes: 0 no silent sub-agent, 1 at least one, 2 the check could not look (no transcript folder or one that cannot
be read, no such parent, a usage error).

What it says of each sub-agent
  ended     its turn is over: its last reply carries a final stop reason, it was interrupted, or its parent's
            transcript holds the notice or the result that it ended, no earlier than its last entry (five seconds
            earlier at most, when that entry is a reply with no stop reason).
  working   not ended, and its last transcript entry is younger than --minutes.
  SILENT    not ended, and no entry for --minutes or more. 20 is the TL's own rule since 2026-12-11 (an open tool call
            and 20 minutes of no transcript activity). Shown with what it was doing: a tool call with no result, or
            waiting for the model.
  UNCLEAR   no entry for --minutes or more, but its last entry is a text reply with no stop reason. Claude Code does
            not always write the stop reason of a sub-agent's reply, so it may have finished, or it stalled right after
            the text. Or the file could not be read. Always listed, never exit 1 by itself.

What a transcript cannot tell
  - Silent is not proof of hung. A tool call writes nothing until it returns, so a slow command, a hung one and one
    waiting for a person to answer a permission prompt all look the same: an open call. What helps is the time: a
    foreground shell command normally comes back by its limit (2 minutes when it asks for none, 10 at most, unless
    the machine raises them; docs/harness-facts.md), so one open longer is rarely just slow. Look for a waiting
    prompt before you stop the agent.
  - An open Agent call is a sub-agent waiting for its own sub-agent: look at that one first.
  - An agent that ended its turn with a command still running in the background reads as ended. A hung foreground
    command can get there too: Claude Code may move it to the background at its limit, and the agent may then end its
    turn to wait for it.
  - A second notice in the same entry, behind one that carries a result, is not read, since a result may quote a notice:
    that agent then reads as silent or unclear. A linked folder below subagents/ is not followed.
  - An agent resumed before its parent was handed the notice of its earlier end can read as ended until it writes.
  - Closing a window ends its sub-agents. Assumed, not seen: nothing is then written in their transcripts, so they
    read as silent until they are older than --hours. --parent narrows the check to one window.

Rules
  - Any readable entry counts as activity, by its own timestamp; one stamped in the future is not believed. A file
    with no usable timestamp is judged by its modification time. A malformed line is skipped.
  - A sub-agent whose last entry is older than --hours is counted, not judged. The two reviews hung on 2026-12-11
    were found after about four and a half hours, so the default is a day.
  - --parent takes a seat (from <project>/.claude/atrio/seats/<seat>.json) or the start of a session id.
  - The output shows commands and task descriptions: keep it out of tracked files (the repository is public).
"""
import argparse
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_spend  # noqa: E402  (the transcript folder, its reader and the seat files have one home)

SILENT_MINUTES = 20
JUDGED_HOURS = 24
WIDTH = 160
SLACK = timedelta(seconds=5)     # a last reply can be stamped just after its parent's notice
AHEAD = timedelta(minutes=1)     # entries written while the check runs; a stamp further ahead is a wrong clock
BETWEEN = re.compile(r"(?<=</task-notification>)\s*(?=<task-notification>)")      # two notices in one entry
TASK_ID = re.compile(r"<task-id>\s*([^<\s]+)\s*</task-id>")
ENDED = re.compile(r"<status>\s*(completed|failed|killed|stopped)\s*</status>")
SHELLS = ("Bash", "PowerShell")
SPAWNS = ("Agent", "Task")


def obj(x):
    return x if isinstance(x, dict) else {}


def clean(x):
    """One printable line, cut to WIDTH."""
    s = " ".join("".join(c if c.isprintable() else " " for c in str(x)).split())
    return s if len(s) <= WIDTH else s[:WIDTH - 3] + "..."


def entries(path):
    """Each JSON object line of a transcript. atrio_spend.read_records reads a file it cannot open as an empty one;
    here that would call an agent silent for a false reason, so OSError goes to the caller."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except (ValueError, RecursionError):
                continue
            if isinstance(rec, dict):
                yield rec


def stamp(rec, now):
    """An entry's time, or None when it is unreadable or in the future."""
    try:
        ts = atrio_spend.parse_time(rec.get("timestamp"))
    except OverflowError:
        return None
    return ts if ts is None or ts <= now + AHEAD else None


def texts(rec):
    """The texts of a user entry, or of a queued message (an attachment, or a queue entry not yet delivered)."""
    if rec.get("type") == "attachment":
        a = obj(rec.get("attachment"))
        c = a.get("prompt") if a.get("type") == "queued_command" else None
    elif rec.get("type") == "queue-operation":
        c = rec.get("content")
    else:
        c = obj(rec.get("message")).get("content")
    if isinstance(c, str):
        return [c]
    return [b["text"] for b in c if isinstance(b, dict) and isinstance(b.get("text"), str)] \
        if isinstance(c, list) else []


def note_endings(rec, ts, ends):
    """Put into `ends` (agent id -> time) every sub-agent that this entry of a parent's transcript says has ended: a
    background agent's notice, or a foreground agent's result."""
    if ts is None or rec.get("type") not in ("user", "attachment", "queue-operation"):
        return
    found = []
    for t in texts(rec):
        if t.lstrip().startswith("<task-notification>"):     # a notice, not a text that quotes one
            for block in BETWEEN.split(t.split("<result>")[0]):       # after it, an agent's words: they may quote one
                who = TASK_ID.search(block)
                if who and ENDED.search(block):
                    found.append(who.group(1))
    res = obj(rec.get("toolUseResult"))
    if isinstance(res.get("agentId"), str) and res.get("status") == "completed":
        found.append(res["agentId"])
    for agent in found:
        ends[agent] = max(ts, ends.get(agent, ts))


def describe(block):
    """An open tool call: its name, what it was given in one line, and the limit it asked for."""
    inp = obj(block.get("input"))
    what = next((inp[k] for k in ("command", "description", "file_path", "pattern", "url", "query")
                 if isinstance(inp.get(k), str) and inp[k].strip()), "")
    limit = inp.get("timeout")
    ok = isinstance(limit, (int, float)) and not isinstance(limit, bool) and 0 < limit < 1e12
    return {"tool": clean(block.get("name") or "?"), "what": clean(what),
            "asked_minutes": limit / 60000 if ok else None}


def scan(path, ends, now):
    """One sub-agent's transcript: {"last": the time of its last entry or None, "over": its turn is over, "unsure": its
    last word is a reply with no stop reason, "calls": the calls with no result, "prompt"}. The endings of its own
    sub-agents go into `ends`."""
    last = prompt = msg_id = None
    calls, over, unsure = {}, False, False
    for rec in entries(path):
        ts = stamp(rec, now)
        if ts is not None and (last is None or ts > last):
            last = ts
        note_endings(rec, ts, ends)
        msg = obj(rec.get("message"))
        content = msg.get("content")
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        if rec.get("type") == "user":
            words = [t for t in texts(rec) if t.strip()]
            prompt = prompt or (clean(words[0].strip().splitlines()[0]) if words else None)
            results = [b.get("tool_use_id") for b in blocks if b.get("type") == "tool_result"]
            for r in results:
                calls.pop(r if isinstance(r, str) else None, None)
            if not results and not rec.get("isMeta"):
                calls = {}                                   # a new message: what was open before it is over
            over = any(t.lstrip().startswith("[Request interrupted by user") for t in words)
            unsure = False
        elif rec.get("type") == "assistant":
            if msg.get("id") is None or msg.get("id") != msg_id:      # one reply is written as several entries
                calls = {}
            msg_id = msg.get("id")
            for n, b in enumerate(blocks):
                if b.get("type") == "tool_use":
                    calls[b["id"] if isinstance(b.get("id"), str) else "%s/%d" % (rec.get("uuid"), n)] = \
                        dict(describe(b), since=ts)
            stop = msg.get("stop_reason")
            over = isinstance(stop, str) and stop not in ("", "tool_use", "pause_turn")
            unsure = not over and not stop and (isinstance(content, str) or
                                                bool(blocks) and blocks[-1].get("type") == "text")
        elif rec.get("type") == "attachment" and texts(rec):          # a message after its last reply: at work again
            over = unsure = False
    return {"last": last, "over": over and not calls, "unsure": unsure and not calls,
            "calls": list(calls.values()), "prompt": prompt}


def label(path, prompt):
    """The agent's type and task: from the .meta.json beside its transcript, else its first prompt line."""
    try:
        meta = obj(json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8", errors="replace")))
    except (OSError, ValueError, RecursionError):
        meta = {}
    kind, what = (meta.get(k) if isinstance(meta.get(k), str) else "" for k in ("agentType", "description"))
    return ": ".join(clean(x) for x in (kind, what or prompt) if x)


def parent_endings(path, ends, now):
    """The endings in a session's main transcript, when it can be read."""
    try:
        for rec in entries(path):
            note_endings(rec, stamp(rec, now), ends)
    except OSError:
        pass


def refuse(error):
    """os.walk's onerror: a folder that cannot be listed is "could not look", never all clear."""
    raise error


def check_session(folder, sid, now, silent, judged):
    """One row per sub-agent of a session: {"session", "agent", "state", "last", "minutes", "task", "calls", "why"}."""
    rows, ends, older = [], {}, []
    home = folder / sid / "subagents"
    try:
        if "subagents" not in os.listdir(folder / sid):
            return []
    except FileNotFoundError:                                         # a session that spawned none has no folder
        return []
    for path in sorted(Path(d) / f for d, _, names in os.walk(home, onerror=refuse) for f in names
                       if f.startswith("agent-") and f.endswith(".jsonl")):
        row = {"session": sid, "agent": path.stem[len("agent-"):], "why": None, "calls": []}
        try:
            changed = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
        except FileNotFoundError:
            continue                                                  # gone since it was listed
        row["last"] = changed
        if now - changed > judged:                                    # no entry is younger than its file
            older.append(dict(row, state="older", task=""))
            continue
        try:
            row.update(scan(path, ends, now))
        except OSError as e:
            row.update(over=False, unsure=True, prompt=None, why="its transcript could not be read (%s)" %
                       type(e).__name__)
        row["last"] = row["last"] or changed
        row["task"] = label(path, row.pop("prompt"))
        rows.append(row)
    if any(now - r["last"] >= silent and not r["over"] for r in rows):    # a main transcript is large: only if needed
        parent_endings(folder / (sid + ".jsonl"), ends, now)
    for r in rows:
        age, end = now - r["last"], ends.get(r["agent"])
        over, unsure = r.pop("over"), r.pop("unsure")
        told = end is not None and end + (SLACK if unsure else timedelta(0)) >= r["last"]
        r["state"] = ("ended" if over or told else "older" if age > judged else "working" if age < silent else
                      "unclear" if unsure else "silent")
        if r["state"] == "unclear":
            r["why"] = r["why"] or "its last entry is a reply with no stop reason: it may have finished"
        elif r["state"] == "silent" and not r["calls"]:
            r["why"] = "no tool call is open since its last message: most likely waiting for the model"
    for r in rows + older:
        r["minutes"] = max(0, int((now - r["last"]).total_seconds() // 60))
    return rows + older


def sessions(folder):
    return sorted({p.stem for p in folder.glob("*.jsonl")} | {p.name for p in folder.iterdir() if p.is_dir()})


def call_line(call, now):
    mins = None if call["since"] is None else max(0, int((now - call["since"]).total_seconds() // 60))
    out = "open call: %s, %s" % (call["tool"], "since an unknown time" if mins is None else "%d min" % mins)
    if call["tool"] in SHELLS:
        asked = call["asked_minutes"]
        out += ", asked for no time limit" if asked is None else ", asked for a limit of %g min" % round(asked, 1)
    elif call["tool"] in SPAWNS:
        out += ", waiting for its own sub-agent"
    return out + (": " + call["what"] if call["what"] else "")


def report(rows, seats, now, minutes, hours):
    n = {s: sum(r["state"] == s for r in rows) for s in ("silent", "unclear", "working", "ended", "older")}
    out = ["%d sub-agent(s) silent for %g min or more at %s" % (n["silent"], minutes, atrio_spend.iso(now))]
    shown = [r for r in rows if r["state"] in ("silent", "unclear")]
    for r in sorted(shown, key=lambda r: (r["state"] != "silent", r["last"], r["agent"])):
        seat = obj(seats.get(r["session"])).get("seat")
        out.append("%-7s  %s  %d min  under %s%s  %s" % (r["state"].upper(), r["agent"], r["minutes"],
                                                       seat + " " if seat else "", r["session"][:8], r["task"]))
        out += ["         " + call_line(c, now) for c in r["calls"]]
        if r["why"]:
            out.append("         " + r["why"])
    out.append("others: %d unclear, %d working, %d ended (a command of theirs may still run), "
               "%d older than %g h (not judged)" % (n["unclear"], n["working"], n["ended"], n["older"], hours))
    if n["silent"]:
        out.append("Silent is not proof of hung: the call may be slow, or a permission prompt may be waiting for an "
                   "answer. Look before you stop one.")
    return "\n".join(out)


def as_json(rows, seats, now, minutes, hours):
    def plain(r):
        calls = [dict(c, since=atrio_spend.iso(c["since"])) for c in r["calls"]]
        return dict(r, last=atrio_spend.iso(r["last"]), calls=calls, seat=obj(seats.get(r["session"])).get("seat"))
    return json.dumps({"at": atrio_spend.iso(now), "minutes": minutes, "hours": hours,
                       "sub_agents": [plain(r) for r in rows]}, indent=1)


def positive(text):
    x = float(text)
    if not (math.isfinite(x) and 0 < x <= 1e6):
        raise ValueError(text)
    return x


def main(argv=None, now=None):
    p = argparse.ArgumentParser(prog="atrio_stall", description="Which sub-agents have gone silent, for how long, and "
                                "what each was last doing. It only reports (see the module docstring).")
    p.add_argument("--project", default=os.getcwd(), help="the project path (default: the working directory)")
    p.add_argument("--folder", help="the transcript folder itself, instead of finding it from the project")
    p.add_argument("--config-dir", help="Claude Code's config folder (default: CLAUDE_CONFIG_DIR, else ~/.claude)")
    p.add_argument("--minutes", type=positive, default=SILENT_MINUTES, help="silent from this many minutes without a "
                   "transcript entry (default: %(default)s)")
    p.add_argument("--hours", type=positive, default=JUDGED_HOURS, help="judge only sub-agents with an entry in the "
                   "last so many hours (default: %(default)s)")
    p.add_argument("--parent", help="only sub-agents of this seat, or of a session whose id starts so")
    p.add_argument("--json", action="store_true", help="every sub-agent, as JSON")
    a = p.parse_args(argv)
    if a.minutes >= a.hours * 60:
        p.error("--minutes must be under --hours, or nothing could ever be silent")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")      # a prompt's letters a Windows code page lacks
    now = now or datetime.now(timezone.utc)
    folder = a.folder or atrio_spend.project_folder(a.project, a.config_dir)
    if not folder or not os.path.isdir(folder):
        print("no transcript folder found for %s" % (a.folder or a.project), file=sys.stderr)
        return 2
    try:
        return check(Path(folder), a, now)
    except OSError as e:
        print("could not look: %s" % e, file=sys.stderr)
        return 2


def check(folder, a, now):
    os.listdir(folder)                                   # glob passes over a folder it may not read; this raises
    seats, _ = atrio_spend.load_seats(os.path.join(a.project, ".claude", "atrio", "seats"))
    sids = sessions(folder)
    if a.parent:
        sids = [s for s in sids if s.startswith(a.parent) or obj(seats.get(s)).get("seat") == a.parent]
        if not sids:
            print("no session of %s in %s" % (a.parent, folder), file=sys.stderr)
            return 2
    rows = [r for s in sids for r in check_session(folder, s, now, timedelta(minutes=a.minutes),
                                                   timedelta(hours=a.hours))]
    print((as_json if a.json else report)(rows, seats, now, a.minutes, a.hours))
    return 1 if any(r["state"] == "silent" for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
