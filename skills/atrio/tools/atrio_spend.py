"""Spend and context measures from a project's Claude Code transcripts (backlog item 122, brief atrio-20261216-2).

A reporting tool: nothing runs it as a hook. One reader of the transcript folder, four views.

Usage (the project is the working directory, or --project PATH; the transcript folder is found from it)
  spend    atrio_spend.py spend  --since 2026-12-16 [--json] [--also-config-dir DIR]... [--also-folder DIR]...
           The four usage fields (input, output, cache creation, cache read) summed over every session of the
           folder, split by seat (cto, architect, tl: each seat's holder and the sessions it replaced), their
           sub-agents, and other sessions. Both forms say what the total does not hold.
  agents   atrio_spend.py agents --since 2026-12-18T13:00:00Z [--parent tl|<session id prefix>] [--json]
           One row per sub-agent transcript: total, first and last time, first prompt line cut to 80 characters.
  measures atrio_spend.py measures [--cutoff ISO] [--json]
           The role windows' boot load, hand-over cost, step sizes, growth per request, spend per request and a
           cost model against the hand-over line (consult docs/consults/atrio-20261218-3.md section 2). It reads
           whole role windows, so it takes no --since; --cutoff is read as a time like --since.
  compacted atrio_spend.py compacted <agent id> [<agent id> ...] [--path]
           One line per id: how often that sub-agent was compacted. The exit code is the worst among the ids:
           0 never compacted, 1 compacted at least once, 2 not known (no id, no transcript, more than one that
           fits, or a folder or file that cannot be read to its end). It reads the file as it is now, so an agent
           that still runs can be compacted later. It searches every project's sub-agent transcripts, unless
           --project or --folder narrows it. It prints no transcript content, and a path only with --path.

Rules (the two on skipped lines and odd fields are for spend, agents and measures; `compacted` calls a transcript
with a line it cannot read not known)
  - A message counts once. A message streams in several records with the same id; each of the four fields takes
    the largest value seen. The count is over the whole folder: an id met again in another file (a resumed or
    forked session) is not added twice; it stays with the first file that held it (each session in name order,
    followed by its own sub-agents; the project's folder first, then the added ones in the order named). A record
    with no message id counts by its record uuid; with neither it is not counted.
  - `since` filters records by their own timestamp (a date, or a time; no zone means UTC). A record with no
    readable timestamp is left out when `since` is given.
  - A malformed line, or a line that is not a JSON object, is skipped. A field of the wrong type in a valid line
    reads as absent: a `message`, `usage`, `input` or `compactMetadata` that is not an object is empty, `content`
    that is not a list or a string holds nothing, a usage value that is not a positive integer below 2**63 is 0
    (a string "5" too), in spend and agents a message id that is not a string gives way to the record uuid, and
    a timestamp that is not a string (or names a time out of range) is unreadable. A character the output cannot
    encode is printed escaped. One odd record never stops a run.
  - The transcript folder is named from the project path the way Claude Code names it: every character that is
    not a letter or a digit becomes "-" (see project_folder). It lies under <config folder>/projects, where the
    config folder is --config-dir, else CLAUDE_CONFIG_DIR, else ~/.claude.
  - Only the project's transcript folder is read. Left out: a session started in another directory (a worktree, or
    the fixture of a signing run, which keeps the launcher's config folder: tools/signing/sign_fixture.py) and a
    session started with a config folder of its own. Nothing searches for them. `spend` takes them by name, both
    options repeatable: --also-folder DIR is one project's transcript folder, wherever it lies; --also-config-dir DIR
    is another config folder, every project folder under DIR/projects. Each DIR is a line "also N" in the order
    named, part of the total, in no seat. A transcript file is read once, known by the file itself and not by the
    folder or spelling that leads to it; a DIR that brings nothing new is said to.
    A DIR with no transcripts stops the run, and so does, for --also-config-dir, the reader's own config folder,
    ~/.claude, or a folder whose projects/ is one of theirs: it would add every project on the machine.
  - Seats come from <project>/.claude/atrio/seats/<seat>.json (`session_id` the holder, `replaced` the sessions
    it replaced; the gauge keeps at most 16). That is the reliable source and wins. The gauge's per-session state
    files (<state folder>/<session>.json, field `seat`, or `role` "atrio-<seat>") add sessions older than the 16;
    a session found only there is marked as such in the JSON. The state folder is found as the gauge finds it:
    --state-dir, else ROLEOPT_STATE_DIR, else <config folder>/roleopt-state. The state folder is shared by every
    project on the machine, so only state files of sessions in this transcript folder are read. A session in
    neither is "other". A seat window that was never recorded by either is counted as other: the text says how
    many sessions each source named, so a reader can see when it is thin.
  - Tokens: text shows M with one decimal, JSON exact integers. Never money.
  - What may go into a tracked file: only the `spend` text view, which holds no session id and no prompt text.
    `spend --json` lists full session ids, and `agents` prints a session prefix and each sub-agent's first prompt
    line; keep those out of tracked files (the repository is public).
"""
import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone

FIELDS = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
SHORT = {"input_tokens": "input", "output_tokens": "output",
         "cache_creation_input_tokens": "cache_creation", "cache_read_input_tokens": "cache_read"}
DEFAULT_SEATS = ("cto", "architect", "tl")
PROMPT_WIDTH = 80

# The cost model's weights, relative to a fresh input token: a cached read a tenth, a cache write two, an output
# token five. An ASSUMPTION from published price ratios, named in docs/consults/atrio-20261218-3.md section 2;
# a change of price ratios changes only these three.
W_READ, W_WRITE, W_OUT = 0.1, 2.0, 5.0
# The compaction's own output in the cost model, in tokens: an ASSUMPTION of the same consult, not a measure.
COMPACT_OUT_TOKENS = 23_000


# ---------------------------------------------------------------- finding the folder

def folder_name(path):
    """The name Claude Code gives a project's transcript folder: each non-alphanumeric character becomes "-"."""
    return re.sub(r"[^A-Za-z0-9]", "-", str(path))


def config_dir(given=None, env=None):
    env = os.environ if env is None else env
    return given or env.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")


def project_folder(project, cfg=None):
    """The transcript folder of a project path, or None when none exists. The drive letter's case differs between
    tools, so both cases are tried; on a case-blind disk they are the same folder."""
    root = os.path.join(config_dir(cfg), "projects")
    name = folder_name(os.path.abspath(project))
    cands = [name]
    if name[:1].isalpha():
        cands += [name[:1].upper() + name[1:], name[:1].lower() + name[1:]]
    for c in cands:
        p = os.path.join(root, c)
        if os.path.isdir(p):
            return p
    return None


# ---------------------------------------------------------------- the one reader

def read_records(path, skip_sidechain=False, strict=False):
    """Yield (line number, record) for each JSON object line of a transcript; malformed lines are skipped. With
    `strict`, nothing is skipped in silence: a file that cannot be opened or decoded, or a line that is not a JSON
    object, raises OSError or ValueError."""
    try:
        fh = open(path, encoding="utf-8", errors="strict" if strict else "replace")
    except OSError:
        if strict:
            raise
        return
    with fh:
        for n, line in enumerate(fh, 1):
            if skip_sidechain and '"isSidechain":true' in line:
                continue
            try:
                rec = json.loads(line)
            except (ValueError, RecursionError):     # a line nested too deep to decode is malformed too
                if strict and line.strip():
                    raise ValueError("line %d" % n)
                continue
            if isinstance(rec, dict):
                yield n, rec
            elif strict:
                raise ValueError("line %d" % n)


def is_compaction(rec):
    """True for the record Claude Code writes where it compacted the context."""
    return rec.get("type") == "system" and rec.get("subtype") == "compact_boundary"


def parse_time(s):
    """A datetime in UTC from an ISO date or time (a trailing Z, or no zone, is UTC); None if unreadable."""
    if not isinstance(s, str) or not s.strip():
        return None
    s = s.strip()
    if s.endswith(("Z", "z")):
        s = s[:-1] + "+00:00"
    try:
        d = datetime.fromisoformat(s)
        return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d.astimezone(timezone.utc)
    except (ValueError, OverflowError):      # a zone that moves the time past year 1 or 9999 is unreadable too
        return None


def _obj(x):
    """x if it is a JSON object, else an empty one: a field of the wrong type reads as absent (rule 3)."""
    return x if isinstance(x, dict) else {}


def _count(x):
    """A usage value: a positive integer below 2**63, else 0 (a string, a float, a bool, a negative, a missing or an
    impossibly large value)."""
    return x if isinstance(x, int) and not isinstance(x, bool) and 0 < x < 2 ** 63 else 0


def _stamp(x):
    """A record's timestamp as given if it is a string, else None (an unreadable time)."""
    return x if isinstance(x, str) else None


def _prompt_line(rec):
    c = _obj(rec.get("message")).get("content")
    if isinstance(c, list):
        c = "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and isinstance(x.get("text"), str))
    if not isinstance(c, str):
        return None
    for ln in c.splitlines():
        ln = " ".join(ln.split())
        if ln:
            return ln[:PROMPT_WIDTH]
    return None


def _file_key(path):
    """What tells one file from another, however its path is spelled: its identity on the disk, else its real path."""
    try:
        st = os.stat(path)
        if st.st_ino:
            return (st.st_dev, st.st_ino)
    except OSError:
        pass
    return os.path.normcase(os.path.realpath(path))


def _read_once(path, since, seen, read):
    """scan_file, unless this file was read already: then an empty row marked "again"."""
    key = _file_key(path)
    if key in read:
        return {"tokens": {f: 0 for f in FIELDS}, "messages": 0, "first": None, "last": None, "prompt": None,
                "again": True}
    read.add(key)
    return scan_file(path, since, seen)


def scan_file(path, since, seen):
    """One transcript: its message usage not already in `seen` (a dict message key -> {field: value}, shared across
    the folder), the first and last time of the counted records and the first prompt line.
    Returns {"tokens", "messages", "first", "last", "prompt"}; `tokens` holds the four fields."""
    mine = {}            # key -> usage fields this file holds the first or a larger value for
    again = False        # a message of this file was counted from an earlier one
    first = last = prompt = None
    for n, rec in read_records(path):
        if prompt is None and rec.get("type") == "user":
            prompt = _prompt_line(rec)
        ts = parse_time(rec.get("timestamp"))
        if since is not None and (ts is None or ts < since):
            continue
        msg = rec.get("message")
        usage = msg.get("usage") if isinstance(msg, dict) else None
        if not isinstance(usage, dict):
            continue
        mid = msg.get("id")
        key = (mid if isinstance(mid, str) else None) or rec.get("uuid")
        if not isinstance(key, str) or not key:
            continue
        vals = {f: _count(usage.get(f)) for f in FIELDS}
        if key in seen and key not in mine:
            owner = seen[key]
            if owner["path"] != path:
                for f in FIELDS:        # an id met in an earlier file: keep one count, the largest value
                    owner["vals"][f] = max(owner["vals"][f], vals[f])
                again = True
                continue
        cur = seen.setdefault(key, {"path": path, "vals": {f: 0 for f in FIELDS}})
        for f in FIELDS:
            cur["vals"][f] = max(cur["vals"][f], vals[f])
        mine[key] = cur
        if ts is not None:
            first = ts if first is None or ts < first else first
            last = ts if last is None or ts > last else last
    tokens = {f: 0 for f in FIELDS}
    for cur in mine.values():
        for f in FIELDS:
            tokens[f] += cur["vals"][f]
    return {"tokens": tokens, "messages": len(mine), "first": first, "last": last, "prompt": prompt, "again": again}


def _glob_in(folder, *pattern):
    """The paths below a folder that match a pattern, the folder joined in front. The folder is no part of the
    pattern: its name may hold "[", and a pattern is compared letter by letter also on a disk that does not tell
    the cases apart."""
    return [os.path.join(folder, m) for m in glob.glob(os.path.join(*pattern), root_dir=folder)]


def _session_ids(folder):
    sids = {os.path.basename(p)[:-len(".jsonl")] for p in _glob_in(folder, "*.jsonl")}
    return sids | {os.path.basename(os.path.dirname(p)) for p in
                   _glob_in(folder, "*", "subagents")}                      # a session folder whose main file is gone


def extra_folders(cfg):
    """The transcript folders under a config folder's projects/ that hold at least one session."""
    root = os.path.join(cfg, "projects")
    try:
        names = sorted(os.listdir(root))
    except OSError:
        return []
    return [p for p in (os.path.join(root, n) for n in names) if _session_ids(p)]


def _same(path):
    return os.path.normcase(os.path.realpath(path))


def scan_folder(folder, since=None, also=()):
    """Every session of the folder: a list of rows {session, kind ("main" or "sub"), agent, tokens, ...}, mains
    first (in name order), each followed by its sub-agents. `also` is a list of lists of further folders; their rows
    carry "also", the 1-based place of their list (None for the folder's own). A file is read once."""
    seen, rows, read = {}, [], set()
    for n, group in enumerate([[folder]] + list(also)):
        for f in group:
            _scan_into(f, since, seen, read, rows, n or None)
    # a later file may have raised an earlier file's count of a shared id: totals come from `seen` per owner path
    owner_sum = {}
    for cur in seen.values():
        t = owner_sum.setdefault(cur["path"], {f: 0 for f in FIELDS})
        for f in FIELDS:
            t[f] += cur["vals"][f]
    for r in rows:
        r["tokens"] = owner_sum.get(r["path"], {f: 0 for f in FIELDS}) if r["messages"] else {f: 0 for f in FIELDS}
    return rows


def _scan_into(folder, since, seen, read, rows, also):
    for sid in sorted(_session_ids(folder)):
        path = os.path.join(folder, sid + ".jsonl")
        r = _read_once(path, since, seen, read)                        # a missing file reads as empty
        r.update(session=sid, kind="main", agent=None, path=path, also=also)
        rows.append(r)
        for sp in sorted(_glob_in(os.path.join(folder, sid), "subagents", "*.jsonl")):
            ag = os.path.basename(sp)[:-len(".jsonl")]
            ag = ag[len("agent-"):] if ag.startswith("agent-") else ag
            s = _read_once(sp, since, seen, read)
            s.update(session=sid, kind="sub", agent=ag, path=sp, also=also)
            rows.append(s)


def total(tokens):
    return sum(tokens.values())


# ---------------------------------------------------------------- seats

def _strings(x):
    return [s for s in x if isinstance(s, str) and s] if isinstance(x, list) else []


def state_folder(given=None, cfg=None, env=None):
    """The gauge's state folder, found as the gauge finds it: the given folder, else ROLEOPT_STATE_DIR, else
    roleopt-state under the config folder."""
    env = os.environ if env is None else env
    return given or env.get("ROLEOPT_STATE_DIR") or os.path.join(config_dir(cfg, env), "roleopt-state")


def load_seats(seats_dir, state_dir=None, sessions=None):
    """(map session id -> {"seat", "source"}, counts per source). Seat files win over the state folder. When
    `sessions` is given, a state file is read only for a session in it: the state folder is shared by every project
    on the machine, and another project's sessions are not this one's."""
    m, counts = {}, {"seat_files": 0, "state_files": 0}
    names = []
    if seats_dir and os.path.isdir(seats_dir):
        for p in sorted(_glob_in(seats_dir, "*.json")):
            seat = os.path.basename(p)[:-len(".json")]
            try:
                with open(p, encoding="utf-8") as fh:
                    d = json.load(fh)
            except (OSError, ValueError, RecursionError):
                continue
            if not isinstance(d, dict):
                continue
            names.append(seat)
            for sid in ([d["session_id"]] if isinstance(d.get("session_id"), str) else []) + _strings(d.get("replaced")):
                if sid not in m:
                    m[sid] = {"seat": seat, "source": "seat_file"}
                    counts["seat_files"] += 1
    known = set(names) or set(DEFAULT_SEATS)
    if state_dir and os.path.isdir(state_dir):
        for p in sorted(_glob_in(state_dir, "*.json")):
            sid = os.path.basename(p)[:-len(".json")]
            if sid in m or (sessions is not None and sid not in sessions):
                continue
            try:
                with open(p, encoding="utf-8") as fh:
                    d = json.load(fh)
            except (OSError, ValueError, RecursionError):
                continue
            if not isinstance(d, dict):
                continue
            seat = d.get("seat") if isinstance(d.get("seat"), str) else None
            role = d.get("role") if isinstance(d.get("role"), str) else None
            if seat is None and role and role.startswith("atrio-"):
                seat = role[len("atrio-"):]
            if seat in known:
                m[sid] = {"seat": seat, "source": "state_file"}
                counts["state_files"] += 1
    return m, counts


# ---------------------------------------------------------------- views

def spend_report(rows, seat_map, seat_names, also=0):
    """Group the rows. Seats listed first, then "other", then "also 1" to "also <also>" for the rows of further
    folders. A sub-agent goes with its parent session."""
    groups = {n: {"main": {f: 0 for f in FIELDS}, "sub": {f: 0 for f in FIELDS}, "sessions": [], "subagents": 0}
              for n in list(seat_names) + ["other"] + ["also %d" % (i + 1) for i in range(also)]}
    for r in rows:
        info = None if r.get("also") else seat_map.get(r["session"])
        if r.get("also"):
            g = groups["also %d" % r["also"]]
        else:
            g = groups[info["seat"] if info and info["seat"] in groups else "other"]
        k = r["kind"]
        for f in FIELDS:
            g[k][f] += r["tokens"][f]
        if k == "sub":
            if r["messages"]:
                g["subagents"] += 1
        elif r["messages"]:
            g["sessions"].append({"session": r["session"], "tokens": total(r["tokens"]),
                                  "source": info["source"] if info else None})
    grand = {f: 0 for f in FIELDS}
    for g in groups.values():
        for k in ("main", "sub"):
            for f in FIELDS:
                grand[f] += g[k][f]
    for i in range(also):
        mine = [r for r in rows if r.get("also") == i + 1]
        groups["also %d" % (i + 1)]["nothing_new"] = (not any(r["messages"] for r in mine)
                                                       and any(r.get("again") for r in mine))
    return groups, grand


def M(x):
    return "%.1fM" % (x / 1e6)


def not_counted(also=0):
    """What the total does not hold, in words with no path: for the text view and the JSON alike."""
    return ("NOT in this total: any transcript outside this project's transcript folder%s, such as a session started "
            "in another directory (a worktree or a signing run too) or with a config folder of its own. Add one "
            "project's transcript folder with --also-folder, a whole other config folder with --also-config-dir."
            % (" and the %d named" % also if also else ""))


def spend_text(since, groups, grand, counts, also=0):
    out = ["Spend since %s (tokens; each message once)" % (since or "the start"),
           "%-10s %9s %11s %9s  %s" % ("seat", "main", "sub-agents", "total", "sessions / sub-agents")]
    for name, g in groups.items():
        out.append("%-10s %9s %11s %9s  %d / %d" % (name, M(total(g["main"])), M(total(g["sub"])),
                                                   M(total(g["main"]) + total(g["sub"])), len(g["sessions"]),
                                                   g["subagents"]))
    out.append("%-10s %9s %11s %9s" % ("TOTAL", M(sum(total(g["main"]) for g in groups.values())),
                                      M(sum(total(g["sub"]) for g in groups.values())), M(total(grand))))
    out.append("seats named by: %d session(s) in seat files, %d more in the gauge's state files" %
               (counts["seat_files"], counts["state_files"]))
    if also:
        out.append('"also N": the Nth folder named with --also-folder or --also-config-dir')
    for name, g in groups.items():
        if g.get("nothing_new"):
            out.append("%s: nothing new, what it holds was read already" % name)
    out.append(not_counted(also))
    return "\n".join(out)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else None


def agents_rows(rows, seat_map, parent=None):
    out = []
    for r in rows:
        if r["kind"] != "sub" or not r["messages"]:
            continue
        info = seat_map.get(r["session"])
        if parent and not (r["session"].startswith(parent) or (info and info["seat"] == parent)):
            continue
        out.append({"parent": r["session"], "seat": info["seat"] if info else None, "agent": r["agent"],
                    "tokens": r["tokens"], "total": total(r["tokens"]), "messages": r["messages"],
                    "first": iso(r["first"]), "last": iso(r["last"]), "prompt": r["prompt"] or ""})
    out.sort(key=lambda x: (x["first"] or "", x["agent"]))
    return out


def agents_text(since, rows):
    out = ["Sub-agents since %s (tokens; each message once)" % (since or "the start")]
    for r in rows:
        out.append("%s %-14s %8s %s %s  %s" % (r["parent"][:8], r["agent"][:14], M(r["total"]),
                                              (r["first"] or "")[11:16], (r["last"] or "")[11:16], r["prompt"]))
    out.append("total %s over %d sub-agent(s)" % (M(sum(r["total"] for r in rows)), len(rows)))
    return "\n".join(out)


# ---------------------------------------------------------------- measures (the Architect's script)

CMD = re.compile(r'<command-name>/([a-z0-9-]+?)-(cto|architect|tl)(-oldtonew)?</command-name>')
GIT = re.compile(r'\bgit\b[^|;&\n]*\b(commit|push)\b')


def pct(xs, p):
    xs = sorted(xs)
    if not xs:
        return 0
    return xs[max(0, min(len(xs) - 1, -(-len(xs) * p // 100) - 1))]


def mean(xs):
    return sum(xs) / len(xs) if xs else 0


def k(x):
    return "%.1fk" % (x / 1000)


def load_events(path):
    """A role window's main transcript as events: ("compact", meta, ts), ("cmd", role, is_oldtonew, ts) and
    ("req", request) for each assistant message (one per message id, the largest output seen)."""
    ev, cur_id, cur = [], None, None
    for _, e in read_records(path, skip_sidechain=True):
        if e.get("isSidechain"):
            continue
        t = e.get("type")
        if t == "system":
            if is_compaction(e):
                ev.append(("compact", _obj(e.get("compactMetadata")), _stamp(e.get("timestamp"))))
        elif t == "user":
            c = _obj(e.get("message")).get("content")
            texts = []
            if isinstance(c, str):
                texts = [c]
            elif isinstance(c, list):
                texts = [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
            for s in texts:
                m = CMD.search(s) if isinstance(s, str) else None
                if m:
                    ev.append(("cmd", m.group(2), bool(m.group(3)), _stamp(e.get("timestamp"))))
        elif t == "assistant":
            m = _obj(e.get("message"))
            u = _obj(m.get("usage"))
            i, cr, cc = (_count(u.get("input_tokens")), _count(u.get("cache_read_input_tokens")),
                         _count(u.get("cache_creation_input_tokens")))
            if not (i + cr + cc):
                continue
            mid = m.get("id")
            if mid != cur_id or cur is None:
                cur = {"ctx": i + cr + cc, "in": i, "cr": cr, "cc": cc, "out": _count(u.get("output_tokens")),
                       "tools": [], "ts": _stamp(e.get("timestamp"))}
                ev.append(("req", cur))
                cur_id = mid
            else:
                cur["out"] = max(cur["out"], _count(u.get("output_tokens")))
            blocks = m.get("content")
            for b in blocks if isinstance(blocks, list) else []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    nm, inp = b.get("name"), _obj(b.get("input"))
                    if nm == "Skill":
                        cur["tools"].append(("skill", str(inp.get("skill", ""))))
                    elif nm in ("Bash", "PowerShell"):
                        cmd = str(inp.get("command", ""))
                        if "handed-off" in cmd and "roleopt" in cmd:
                            cur["tools"].append(("handed", ""))
                        if GIT.search(cmd):
                            cur["tools"].append(("record", ""))
                    elif nm == "SendMessage":
                        cur["tools"].append(("msg", ""))
    return ev


def raw(r):
    return r["in"] + r["cr"] + r["cc"] + r["out"]


def wt(r):
    return r["in"] + W_READ * r["cr"] + W_WRITE * r["cc"] + W_OUT * r["out"]


def collect_measures(folder, cutoff=None):
    """Per role (and over all): the lists the report is made of. A role is found by its role command in the
    transcript; sidechain lines are skipped. `cutoff` is an ISO date or time (or a datetime) read like --since; a
    step whose request has no readable time counts as before it; an unreadable cutoff raises ValueError. A role's
    first and last time are the earliest and latest readable request times, whatever the file order."""
    R = {}
    cut = parse_time(cutoff) if isinstance(cutoff, str) else cutoff
    if isinstance(cutoff, str) and cutoff.strip() and cut is None:
        raise ValueError("unreadable cutoff: %s" % cutoff)
    if cut is not None and cut.tzinfo is None:
        cut = cut.replace(tzinfo=timezone.utc)          # a datetime with no zone is UTC, as a string is

    def bucket(role):
        return R.setdefault(role, {"sessions": 0, "reqs": 0, "first": None, "last": None, "first_t": None,
                                   "last_t": None, "cycles": [], "compacts": [], "boots": [], "hos": [],
                                   "handed_no_start": 0, "steps": [], "steps_cut": [], "work": [], "grow": []})
    for path in sorted(_glob_in(folder, "*.jsonl")):
        ev = load_events(path)
        role, seg, last_rec, boot, ho, prev = None, [], None, None, None, None
        b = None
        for x in ev:
            if x[0] == "cmd":
                if x[2]:
                    if role and ho is None:
                        ho = {"start": prev, "reqs": []}
                elif role is None:
                    role = x[1]
                    b = bucket(role)
                    b["sessions"] += 1
                    boot = {"kind": "new", "reqs": []}
                continue
            if role is None:
                continue
            if x[0] == "compact":
                meta = x[1]
                b["compacts"].append({"idle": bool(meta.get("precomputed")), "pre": _count(meta.get("preTokens")),
                                      "trigger": meta.get("trigger"), "ts": x[2], "handed": bool(seg and seg[-1][1])})
                if seg:
                    b["cycles"].append((seg[0][0], seg[-1][0], len(seg)))
                seg, last_rec, ho, prev = [], None, None, None
                boot = {"kind": "compact", "reqs": []}
                continue
            r = x[1]
            ctx, tools = r["ctx"], [t[0] for t in r["tools"]]
            b["reqs"] += 1
            when = parse_time(r["ts"])
            if when is not None:
                if b["first_t"] is None or when < b["first_t"]:
                    b["first"], b["first_t"] = r["ts"], when
                if b["last_t"] is None or when > b["last_t"]:
                    b["last"], b["last_t"] = r["ts"], when
            handed_before = bool(seg and seg[-1][1])
            seg.append((ctx, handed_before or "handed" in tools))
            in_boot, in_ho = boot is not None, ho is not None
            if boot is not None:
                boot["reqs"].append(r)
                if "msg" in tools:
                    q = boot["reqs"]
                    b["boots"].append({"kind": boot["kind"], "start": q[0]["ctx"], "load": ctx + r["out"], "n": len(q),
                                       "raw": sum(raw(z) for z in q), "wt": sum(wt(z) for z in q), "ts": r["ts"]})
                    boot = None
                elif len(boot["reqs"]) > 80:
                    boot = None
            if ho is not None:
                ho["reqs"].append(r)
                if "handed" in tools:
                    q = ho["reqs"]
                    start = ho["start"] if ho["start"] is not None else q[0]["ctx"]
                    b["hos"].append({"start": start, "growth": ctx + r["out"] - start, "n": len(q),
                                     "raw": sum(raw(z) for z in q), "wt": sum(wt(z) for z in q), "ts": r["ts"]})
                    ho = None
            else:
                if any(t[0] == "skill" and "oldtonew" in t[1] for t in r["tools"]):
                    ho = {"start": ctx, "reqs": [r]}
                elif "handed" in tools:
                    b["handed_no_start"] += 1
            if last_rec is None:
                last_rec = seg[0][0]
            if "record" in tools or "msg" in tools:
                if ctx >= last_rec:
                    b["steps"].append(ctx - last_rec)
                    if cut is not None and (when is None or when < cut):
                        b["steps_cut"].append(ctx - last_rec)
                last_rec = ctx
            if not in_boot and not in_ho:
                b["work"].append((ctx, raw(r), wt(r)))
            if prev is not None and ctx > prev:
                b["grow"].append(ctx - prev)
            prev = ctx
        if role and seg:
            b["cycles"].append((seg[0][0], seg[-1][0], len(seg)))
    return R


def measures_text(R):
    out = []
    allb = {"grow": [], "steps": [], "steps_cut": [], "boots": [], "hos": [], "work": [], "cycles": [], "compacts": []}
    for role in sorted(R):
        b = R[role]
        for key in allb:
            allb[key] += b[key]
        out.append("== %s: %d sessions, %d requests, %s .. %s" % (role, b["sessions"], b["reqs"],
                                                               (b["first"] or "")[:16], (b["last"] or "")[:16]))
        report(b, out)
        for h in b["hos"]:
            out.append("   hand-over %s start %s growth %s requests %d" % ((h["ts"] or "")[:16], k(h["start"]),
                                                                           k(h["growth"]), h["n"]))
        out.append("   handed-off with no start seen: %d" % b["handed_no_start"])
    out.append("== all roles")
    report(allb, out)
    model(allb, out)
    return "\n".join(out)


def report(b, out):
    gr = b.get("grow") or []
    if gr:
        out.append("   growth of one request n %d mean %s median %s p90 %s p99 %s p99.9 %s max %s" % (
            len(gr), k(mean(gr)), k(pct(gr, 50)), k(pct(gr, 90)), k(pct(gr, 99)),
            k(sorted(gr)[int(len(gr) * 0.999)]), k(max(gr))))
    st = b["steps"]
    out.append("   steps n %d mean %s median %s p90 %s p99 %s max %s | 1.3 x mean %s" % (
        len(st), k(mean(st)), k(pct(st, 50)), k(pct(st, 90)), k(pct(st, 99)), k(max(st or [0])), k(1.3 * mean(st))))
    sc = b["steps_cut"]
    if sc:
        out.append("   steps before the cutoff n %d mean %s p99 %s max %s" % (len(sc), k(mean(sc)), k(pct(sc, 99)),
                                                                             k(max(sc))))
    for kind in ("new", "compact"):
        bo = [x for x in b["boots"] if x["kind"] == kind]
        if bo:
            ld, s0 = [x["load"] for x in bo], [x["start"] for x in bo]
            out.append("   boots (%s) n %d | first request mean %s min %s max %s | load at the check-in mean %s "
                       "median %s max %s | 1.3 x mean %s | requests mean %.1f | spend mean raw %s weighted %s" % (
                           kind, len(bo), k(mean(s0)), k(min(s0)), k(max(s0)), k(mean(ld)), k(pct(ld, 50)),
                           k(max(ld)), k(1.3 * mean(ld)), mean([x["n"] for x in bo]),
                           k(mean([x["raw"] for x in bo])), k(mean([x["wt"] for x in bo]))))
    ho = b["hos"]
    if ho:
        g = [x["growth"] for x in ho]
        out.append("   hand-overs n %d | growth mean %s median %s max %s | 1.3 x mean %s | requests mean %.1f "
                   "max %d | spend mean raw %s weighted %s" % (
                       len(ho), k(mean(g)), k(pct(g, 50)), k(max(g)), k(1.3 * mean(g)), mean([x["n"] for x in ho]),
                       max(x["n"] for x in ho), k(mean([x["raw"] for x in ho])), k(mean([x["wt"] for x in ho]))))
    cy = [c for c in b["cycles"] if c[2] > 1]
    if cy:
        grow = sum(c[1] - c[0] for c in cy) / max(1, sum(c[2] - 1 for c in cy))
        out.append("   cycles n %d | growth per request %s | end of cycle mean %s max %s" % (
            len(cy), k(grow), k(mean([c[1] for c in cy])), k(max(c[1] for c in cy))))
    w = b["work"]
    if w:
        out.append("   working requests n %d | context mean %s | spend per request raw %s weighted %s" % (
            len(w), k(mean([x[0] for x in w])), k(mean([x[1] for x in w])), k(mean([x[2] for x in w]))))
    co = b["compacts"]
    if co:
        idle = [c for c in co if c["idle"]]
        line = [c for c in co if not c["idle"]]
        out.append("   compactions n %d | idle %d (size mean %s) | in a turn %d (sizes %s) | after a handed-off %d" % (
            len(co), len(idle), k(mean([c["pre"] for c in idle])), len(line),
            " ".join(k(c["pre"]) for c in line), sum(1 for c in co if c["handed"])))


def model(b, out):
    cy = [c for c in b["cycles"] if c[2] > 1]
    w, ho = b["work"], b["hos"]
    bo = [x for x in b["boots"] if x["kind"] == "compact"]
    if not (cy and w and ho and bo):
        out.append("model: not enough data")
        return
    g = sum(c[1] - c[0] for c in cy) / max(1, sum(c[2] - 1 for c in cy))
    if g <= 0:                      # a context that never grows never reaches a line: nothing to model
        out.append("model: the context does not grow (growth per request %s)" % k(g))
        return
    mctx = mean([x[0] for x in w])
    a_raw = mean([x[1] for x in w]) - mctx
    a_wt = mean([x[2] for x in w]) - W_READ * mctx
    B = mean([x["load"] for x in bo])
    cb_raw, cb_wt = mean([x["raw"] for x in bo]), mean([x["wt"] for x in bo])
    nh, h = mean([x["n"] for x in ho]), mean([x["growth"] for x in ho])
    out.append("== model: growth per request %s, boot load %s, boot spend raw %s weighted %s, hand-over %.1f requests "
               "growing %s; per working request raw = context + %s, weighted = %.1f x context + %s" % (
                   k(g), k(B), k(cb_raw), k(cb_wt), nh, k(h), k(a_raw), W_READ, k(a_wt)))
    best = {}
    for H in range(150_000, 925_000, 25_000):
        room = H - B
        if room <= 0:
            continue
        n = room / g
        work_raw = n * ((B + H) / 2 + a_raw)
        work_wt = n * (W_READ * (B + H) / 2 + a_wt)
        ho_raw, ho_wt = nh * (H + h / 2 + a_raw), nh * (W_READ * (H + h / 2) + a_wt)
        co_raw, co_wt = H + h + COMPACT_OUT_TOKENS, W_READ * (H + h) + W_OUT * COMPACT_OUT_TOKENS
        u_raw = (work_raw + ho_raw + co_raw + cb_raw) / room
        u_wt = (work_wt + ho_wt + co_wt + cb_wt) / room
        fixed = (ho_raw + co_raw + cb_raw) / (work_raw + ho_raw + co_raw + cb_raw)
        out.append("   line %4dk  room %4dk  spend per token of work: raw %6.1f  weighted %5.2f  "
                   "(cycle overhead %2.0f %% of raw)" % (H // 1000, room // 1000, u_raw, u_wt, 100 * fixed))
        for key, u in (("raw", u_raw), ("weighted", u_wt)):
            if key not in best or u < best[key][1]:
                best[key] = (H, u)
    if best:
        out.append("   lowest: raw at %dk, weighted at %dk" % (best["raw"][0] // 1000, best["weighted"][0] // 1000))


def measures_json(R):
    """The per-role lists as plain numbers (exact integers where the source has them)."""
    out = {}
    for role, b in sorted(R.items()):
        out[role] = {"sessions": b["sessions"], "requests": b["reqs"], "first": b["first"], "last": b["last"],
                     "growth_per_request": b["grow"], "steps": b["steps"], "steps_before_cutoff": b["steps_cut"],
                     "boots": b["boots"], "hand_overs": b["hos"], "handed_off_no_start": b["handed_no_start"],
                     "cycles": [list(c) for c in b["cycles"]], "compactions": b["compacts"],
                     "working_requests": [list(x) for x in b["work"]]}
    return {"weights": {"read": W_READ, "write": W_WRITE, "output": W_OUT}, "roles": out}


# ---------------------------------------------------------------- was an agent compacted

NEVER, COMPACTED, UNKNOWN = 0, 1, 2      # exit codes, worst last


def agent_transcripts(root):
    """({agent id: [paths]}, complete) for the sub-agent transcripts under `root`; `complete` is False when a
    folder could not be listed, since it may hold the transcript asked for, or a second one."""
    found, errors = {}, []
    for d, _, names in os.walk(root, onerror=errors.append):
        if "subagents" not in os.path.normpath(d).split(os.sep):
            continue
        for name in names:
            if name.startswith("agent-") and name.endswith(".jsonl"):
                found.setdefault(name[len("agent-"):-len(".jsonl")], []).append(os.path.join(d, name))
    return found, not errors


def compactions(path):
    """(number of compactions, None), or (None, why the whole file could not be read)."""
    records = count = 0
    try:
        for _, rec in read_records(path, strict=True):
            records += 1
            count += is_compaction(rec)
    except OSError:
        return None, "its transcript cannot be read"
    except (ValueError, MemoryError):
        return None, "its transcript cannot be read to its end (a damaged or unfinished line)"
    if not records:
        return None, "its transcript is empty"
    return count, None


def compacted_line(agent, found, complete, show_path=False):
    """(exit code, the line) for one id."""
    agent = agent[len("agent-"):] if agent.startswith("agent-") else agent
    paths = sorted(found.get(agent, ()))
    count = None
    if not complete:
        why = "a transcript folder could not be listed"
    elif not paths:
        why = "no transcript found"
    elif len(paths) > 1:
        why = "%d transcripts fit this id (--path lists them, --project or --folder narrows)" % len(paths)
    else:
        count, why = compactions(paths[0])
    if count is None:
        code, text = UNKNOWN, "not known, %s" % why
    elif count:
        code, text = COMPACTED, "compacted %d time%s" % (count, "" if count == 1 else "s")
    else:
        code, text = NEVER, "never compacted"
    if show_path and paths:
        text += " [%s]" % ", ".join(paths)
    # repr: an id with a line break or a control character must not forge a second line
    return code, "%s: %s" % (agent if agent.isprintable() else repr(agent), text)


def run_compacted(a):
    if not a.ids:
        print("compacted: name at least one agent id", file=sys.stderr)
        return UNKNOWN
    if a.folder:
        root = a.folder
    elif a.project:
        root = project_folder(a.project, a.config_dir)
    else:
        root = os.path.join(config_dir(a.config_dir), "projects")
    found, complete = {}, True
    if root and os.path.isdir(root):          # no folder at all: every id has no transcript
        found, complete = agent_transcripts(root)
    worst = NEVER
    for agent in a.ids:
        code, line = compacted_line(agent, found, complete, a.path)
        worst = max(worst, code)
        _emit(line)
    return worst


# ---------------------------------------------------------------- command line

def build_parser():
    p = argparse.ArgumentParser(prog="atrio_spend", description="Spend and context measures of a project's "
                                "Claude Code transcripts (see the module docstring).")
    p.add_argument("view", choices=("spend", "agents", "measures", "compacted"))
    p.add_argument("ids", nargs="*", metavar="agent-id", help="compacted: the sub-agents to look at")
    p.add_argument("--path", action="store_true", help="compacted: also print the transcript's path")
    p.add_argument("--project", help="the project path (default: the working directory; compacted: every project)")
    p.add_argument("--folder", help="the transcript folder itself, instead of finding it from the project")
    p.add_argument("--config-dir", help="Claude Code's config folder (default: CLAUDE_CONFIG_DIR, else ~/.claude)")
    p.add_argument("--also-config-dir", dest="also", action="append", default=[], metavar="DIR",
                   type=lambda d: ("--also-config-dir", d), help="spend: also count the transcripts of every project "
                   "under this other config folder (repeatable)")
    p.add_argument("--also-folder", dest="also", action="append", metavar="DIR", type=lambda d: ("--also-folder", d),
                   help="spend: also count this one project's transcript folder (repeatable)")
    p.add_argument("--seats-dir", help="the seat files (default: <project>/.claude/atrio/seats)")
    p.add_argument("--state-dir", help="the gauge's per-session state files (default: ROLEOPT_STATE_DIR, else "
                   "<config folder>/roleopt-state)")
    p.add_argument("--since", help="spend and agents: an ISO date or time; no zone means UTC")
    p.add_argument("--parent", help="agents: only sub-agents of this seat or of a session id starting so")
    p.add_argument("--cutoff", help="measures: an ISO date or time (no zone means UTC); steps before it are also "
                   "counted apart")
    p.add_argument("--json", action="store_true", help="exact integers as JSON")
    return p


def _emit(text):
    """Print a view. A character the output cannot encode (a lone surrogate in a transcript, or Hebrew in a prompt
    on a Windows code page) is written escaped instead of stopping the run."""
    enc = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        text.encode(enc)
    except UnicodeEncodeError:
        text = text.encode(enc, "backslashreplace").decode(enc)
    except LookupError:
        text = text.encode("ascii", "backslashreplace").decode("ascii")
    print(text)


def main(argv=None):
    parser = build_parser()
    a = parser.parse_intermixed_args(argv)          # options may stand between the ids
    if a.view == "compacted":
        if a.since:
            parser.error("--since does not apply to compacted, which reads whole transcripts")
        return run_compacted(a)
    if a.ids or a.path:
        parser.error("agent ids and --path belong to compacted only")
    a.project = a.project or os.getcwd()
    folder = a.folder or project_folder(a.project, a.config_dir)
    if not folder or not os.path.isdir(folder):
        print("no transcript folder found for %s" % a.project, file=sys.stderr)
        return 2
    since = None
    if a.since:
        since = parse_time(a.since)
        if since is None:
            print("unreadable --since: %s" % a.since, file=sys.stderr)
            return 2
    if a.also and a.view != "spend":
        print("%s applies to spend only" % a.also[0][0], file=sys.stderr)
        return 2
    if a.view == "measures":
        if a.since:
            print("--since does not apply to measures, which reads whole role windows; use --cutoff",
                  file=sys.stderr)
            return 2
        try:
            R = collect_measures(folder, a.cutoff)
        except ValueError:
            print("unreadable --cutoff: %s" % a.cutoff, file=sys.stderr)
            return 2
        _emit(json.dumps(measures_json(R), indent=1) if a.json else measures_text(R))
        return 0
    own = (config_dir(a.config_dir), config_dir(), os.path.join(os.path.expanduser("~"), ".claude"))
    own_dirs, own_projects = {_same(c) for c in own}, {_same(os.path.join(c, "projects")) for c in own}
    also = []
    for option, d in a.also:
        if option == "--also-folder":
            if os.path.isdir(os.path.join(d, "projects")):
                why = "is a config folder: name one project's folder under projects, or use --also-config-dir"
            else:
                why = "holds no transcripts"
                if _session_ids(d):
                    also.append([d])
                    continue
        elif _same(d) in own_dirs or _same(os.path.join(d, "projects")) in own_projects:
            why = ("is your own config folder or shares its projects: it would add every project on the machine "
                   "(--also-folder takes one of them)")
        else:
            why = "has no transcripts under its projects folder (name the config folder itself)"
            found = extra_folders(d)
            if found:
                also.append(found)
                continue
        print("%s %s %s" % (option, d, why), file=sys.stderr)
        return 2
    rows = scan_folder(folder, since, also)
    seats_dir = a.seats_dir or os.path.join(a.project, ".claude", "atrio", "seats")
    seat_map, counts = load_seats(seats_dir, state_folder(a.state_dir, a.config_dir),
                                  {r["session"] for r in rows if not r["also"]})
    names = sorted({v["seat"] for v in seat_map.values()} | set(
        os.path.basename(p)[:-5] for p in _glob_in(seats_dir, "*.json"))) or list(DEFAULT_SEATS)
    since_label = iso(since) if since else None
    if a.view == "spend":
        n = len(also)
        groups, grand = spend_report(rows, seat_map, names, n)
        if a.json:
            added = [groups.pop("also %d" % (i + 1)) for i in range(n)]
            _emit(json.dumps({"since": since_label, "total": grand, "total_tokens": total(grand), "seats": groups,
                              "also": added, "not_counted": not_counted(n), "seat_sources": counts}, indent=1))
        else:
            _emit(spend_text(since_label, groups, grand, counts, n))
    else:
        ar = agents_rows(rows, seat_map, a.parent)
        _emit(json.dumps({"since": since_label, "agents": ar}, indent=1) if a.json else agents_text(since_label, ar))
    return 0


if __name__ == "__main__":
    sys.exit(main())
