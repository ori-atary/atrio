"""The setup check: what a project holds of the guards, as one line each (briefs ceo-trio-20261211-2 and
atrio-20261214-1).

    python -I <copy>/atrio_check.py [--project DIR] [--before-arming | --print-hooks | --caps | --record FILE]

`<copy>` is the folder that holds the guard, its paths module, the merge tool and this check as one unit:
`.claude/atrio/tools/` in an adopting project, `tools/` in the ATRIO repository.

The hooks are checked by equality, never read for meaning (option B of consult ceo-trio-20261211-2-29, ruled by
board/decisions/2026-12-12-guard-delivery-road.md): the settings file's PreToolUse hooks and each role skill's
frontmatter must be exactly the canonical text this file holds, which `--print-hooks` prints and `/atrio` writes.
Anything else is "a hook this check did not write: read it yourself". The canonical hook names the guard in this
check's own folder.

  (no option)       after arming: the hooks must be the canonical ones, and every probe line ok.
  --before-arming   the gate before any hook is written: no PreToolUse hook in the settings file and none in any
                    role skill yet, and every probe line ok. Exit 0 is the only go to write the hooks.
  --print-hooks     print the canonical hooks for the project's roles, as JSON, and exit 0.
  --caps            the size caps of the standard (brief atrio-20261214-8, lane W2), see CAPS below: one line per
                    file, a warning and never a failure; it always exits 0. The boot line that runs it comes with /atrio's
                    SKILL.md (lane W2's sibling, W1); this file only offers the mode.
  --record FILE     the form of one record (brief atrio-20261214-11, lane R; consult atrio-20261214-12), see
                    FORMS below. The form is picked from the record's own header or title: a review record, a
                    consult's answer, a request for a consult, a decision file (a go or a waiver the way the merge
                    tool reads it), an ask to the CEO (its rules are atrio_asks.py's) and the file of a request. A
                    brief, a lane file and a charter are named as forms no longer known (GONE).
                    It judges, and shows form and never truth: one line per fault, then one line that says the
                    record holds its form or does not. Exit 0 the record holds its form (a WARN line is not a
                    fault), 1 it does not, or its form is not recognised, or the file is not UTF-8 text, 2 usage
                    (no such file, or a wrong command line).

  --board           the board's own records, kept by their owners (brief atrio-20261216-2, Lane Records, backlog
                    item 111): BOARD.md's refresh time (its `Refreshed:` line, else the first dated line under
                    `## Refresh time`) against the newest decision, go or grant in <board>/decisions/ (dated by its
                    `date:` line, else its file name; on the page's own day, against the latest git time of every
                    decision dated that day, so a later commit of the page is no refresh). Where the asks' folder
                    `<board>/decisions/asks/` exists and atrio_asks.py is beside this check, each fault of the asks
                    is stale too, and one line `asks  <the reminder>` gives the open asks. Where atrio_log.py is
                    beside it, what the log of decisions finds is a WARN line. One `STALE` line per fault: file,
                    line, what is stale, and its owner, then the WARN lines. A refresh time is local time; a zone
                    after it (`Z`, `UTC`, `+02:00`), other text after the date that is not a clock, or a clock out of
                    range cannot be read and is a STALE line. Exit 0 nothing is stale, 1 a record is stale. The
                    gauge's boot line and prompt hook run it and print what it finds.

The modes that print their own lines and stand beside the hook checks sit in one table, `SIDE_MODES`: flag name ->
(the flag's argparse keywords, a function(project, value) returning the exit code). A later mode, one that takes an
argument too, is one function and one entry there.

It reads the project and writes nothing into it. It runs the guard script in a scratch folder, the way a hook would,
with the merge tool's probe (`merge.guard_probe_calls`, `merge.run_guard_call`). It never starts `claude` and never
uses the network. `docs/atrio-check.md` says what each line shows and what none of them claims.

Its words are only: present, absent, starts, answers as configured, refused the probe (and their opposites). It
runs the script itself: the harness is not in the loop, so no line says a hook fires. A pass is "installed" and
never "verified": a live observation in a session of the project does that.

Exit codes: 0 every check passed, 1 one or more failed, 2 usage error. (`--caps` exits 0 whatever it finds;
`--record` exits 1 for a record that does not hold its form, and 2 for a file that is not there.)
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import atrio_paths  # noqa: E402
try:
    import merge  # noqa: E402
except ImportError:  # the check runs the probe through the merge tool's functions
    merge = None
try:
    import atrio_asks  # noqa: E402 - the one home of an ask's rules
except Exception:  # noqa: BLE001 - absent or broken: the check says nothing of the asks and goes on
    atrio_asks = None
try:
    import atrio_log  # noqa: E402 - the one home of the decision log's rules
except Exception:  # noqa: BLE001 - absent or broken: the check says nothing of the log and goes on
    atrio_log = None

PRESENT, ABSENT = "present", "absent"
STARTS, NOT_STARTS = "starts", "does not start"
ANSWERS, NOT_ANSWERS = "answers as configured", "did not answer as configured"
REFUSED, NOT_REFUSED = "refused the probe", "did not refuse the probe"
WORDS = (PRESENT, ABSENT, STARTS, NOT_STARTS, ANSWERS, NOT_ANSWERS, REFUSED, NOT_REFUSED)
BANNED = re.compile(r"\b(verified|enforced|active|protected|secure)\b", re.IGNORECASE)
NOT_CHECKED = ("Not checked: that the harness runs any hook; that a role skill's hook fires; that ATRIO_PY reaches "
               "a hook; that any window is guarded; hooks from outside the project's tracked files (user or managed "
               "settings, personal skills, plugins, a --settings flag); branch protection; any platform but this one.")
NOT_CANON = "a hook this check did not write: read it yourself"
UNREAD = "%s cannot be read: save it as UTF-8, with plain `---` lines around its header"
COPY_DIR = ".claude/atrio/tools"  # where /atrio puts the copy in an adopting project
GUARD = "atrio_guard.py"
UNIT = ("atrio_guard.py", "atrio_paths.py", "merge.py", "premerge.py", "atrio_check.py", "atrio_asks.py",
        "atrio_log.py", "atrio_tasks.py", "record_review.py", "atrio_spend.py", "atrio_meeting.py")
RECORD, STANDARD = "upstream.json", "STANDARD.md"  # /atrio's record beside the copy; the standard, one folder above
ROLE_MATCHER = "Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|Agent|Task|SendMessage"
HOOK = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/%s" %s || exit 2'
ROLE_HOOKS = ("hooks:\n"
              "  PreToolUse:\n"
              "    - matcher: \"" + ROLE_MATCHER + "\"\n"
              "      hooks:\n"
              "        - type: command\n"
              "          command: '%s'\n"
              "          shell: bash\n"
              "          onFailure: block")
GIT_TIMEOUT = 30
WORKER_MARK = ("no_write",)  # a worker's entry is found by its fields, never by its name
REVIEWER_MARK = ("write_only_outside_repo", "no_commit_or_push")
REVIEWER_FIELDS = ("no_merge", "write_only_outside_repo", "no_commit_or_push")
PROBE_SESSION = "atrio-check-probe"


class Report:
    def __init__(self):
        self.lines = []
        self.failed = False

    def add(self, what, word, ok, detail="", names=(), extra=""):
        """One line. `what`, `word` and `detail` are the check's own fixed text, and only they are tested for the
        banned words; `names` (filled into `what`'s %s) and `extra` come from the project and are never tested."""
        if word not in WORDS or BANNED.search(what) or BANNED.search(detail) or what.count("%s") != len(names):
            raise ValueError("a check line that claims more than the check shows: %r" % what)
        self.lines.append("%s  %s: %s%s%s" % ("ok  " if ok else "FAIL", what % tuple(names), word,
                                             " (%s)" % detail if detail else "", " [%s]" % extra if extra else ""))
        self.failed = self.failed or not ok

    def add_flag(self, what, ok, yes, no, detail="", names=(), extra=""):
        self.add(what, yes if ok else no, ok, detail, names, extra)


# -------------------------------------------------------------------------------------------- the canonical text

def guard_rel(project):
    """The guard the canonical hook names: the one beside this check when the check is inside `project`, else the
    copy's place, COPY_DIR."""
    here = os.path.relpath(HERE, project) if os.path.splitdrive(HERE)[0].lower() == os.path.splitdrive(
        os.path.abspath(project))[0].lower() else None
    if not here or here == "." or here.startswith("..") or os.path.isabs(here):
        return COPY_DIR + "/" + GUARD
    return here.replace(os.sep, "/") + "/" + GUARD


def settings_entry(rel):
    """The one PreToolUse entry of the canonical settings file: every call, the guard's `session` entry."""
    return {"matcher": "*", "hooks": [{"type": "command", "command": HOOK % (rel, "session"), "shell": "bash",
                                       "onFailure": "block"}]}


def role_hooks(rel, role):
    """The canonical `hooks` block of a role skill's frontmatter, without a final newline."""
    return ROLE_HOOKS % (HOOK % (rel, "role " + role))


def canonical(project, roles):
    """What --print-hooks prints: the settings file's `hooks` value and each role's frontmatter block."""
    rel = guard_rel(project)
    return {"guard": rel, "settings_hooks": {"PreToolUse": [settings_entry(rel)]},
            "role_skill_hooks": {role: role_hooks(rel, role) for role in roles}}


# ------------------------------------------------------------------------------------------------ reading files

class _Repeated(ValueError):
    pass


def _no_repeats(pairs):
    keys = [k for k, _v in pairs]
    if len(keys) != len(set(keys)):
        raise _Repeated("a repeated key")
    return dict(pairs)


def _read_json(path, strict=False):
    """The file as JSON; None when it is absent or does not parse, and, with `strict`, when a key repeats."""
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return json.load(handle, object_pairs_hook=_no_repeats if strict else None)
    except (OSError, ValueError):
        return None


def _frontmatter(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            text = handle.read()
    except (OSError, UnicodeError):
        return None
    text = text.replace("\r\n", "\n")
    parts = text.split("\n---\n", 1)
    return parts[0][len("---\n"):] if text.startswith("---\n") and len(parts) == 2 else None


def _header(path):
    """(the page's header, or None; whether it has one that `_frontmatter` cannot read). Claude Code reads headers that
    `_frontmatter` does not (docs/harness-facts.md), so the check names such a page and never calls it clean."""
    front = _frontmatter(path)
    if front is not None:
        return front, False
    try:
        with open(path, "rb") as handle:
            return None, bool(re.match(rb"(?ms)(?:\xef\xbb\xbf)?---[ \t]*\r?\n.*?^---[ \t]*\r?$", handle.read()))
    except OSError:
        return None, True


def _role_front(front, role):
    """(the frontmatter's `name` and folded `description` are the canonical ones, the rest of it)."""
    lines = front.split("\n")
    if len(lines) < 3 or lines[0] != "name: " + role or lines[1] != "description: >":
        return False, None
    end = 2
    while end < len(lines) and lines[end].startswith("  ") and lines[end].strip():
        end += 1
    return end > 2, "\n".join(lines[end:])


def _has_hooks(front):
    return bool(re.search("\\bhooks[\"']?\\s*:", front))  # also a quoted key: "hooks": or 'hooks':


def header_pages(project):
    """Each page whose header can bring a hook, from the project's root with /: the skills, and every .md below
    `agents` and `commands`, since both are read with their sub-folders. The one list for this check and for what
    /atrio says of a project (atrio_adopt.py)."""
    place = os.path.join(project, ".claude")
    skills = os.path.join(place, "skills")
    found = [os.path.join(skills, name, "SKILL.md") for name in (os.listdir(skills) if os.path.isdir(skills) else [])]
    seen = set()
    for folder in ("agents", "commands"):
        for top, folders, names in os.walk(os.path.join(place, folder), followlinks=True):
            real = os.path.realpath(top)
            if real in seen:  # a link that leads back into what was read
                folders.clear()
                continue
            seen.add(real)
            found += [os.path.join(top, name) for name in names if name.lower().endswith(".md")]
    return sorted(os.path.relpath(path, project).replace(os.sep, "/") for path in found if os.path.isfile(path))


_KEY = re.compile(r"""(?:(\w[\w-]*)|"(\w[\w-]*)"|'(\w[\w-]*)')[ \t]*:(?:[ \t]+(.*))?$""")
_PLAIN = re.compile(r"""(?:"([^"\\]*)"|'([^']*)'|(\w.*?))[ \t]*(?:[ \t]#.*)?$""")


def _name_of(front):
    """(the `name` in a page's header, or None; whether the header is plain enough to say so). YAML has many ways to
    write one name, so no list of them is kept here: each line at the left edge must be a plain key, a list item or a
    comment, and `name` must stand there once at most, with its value on the same line."""
    keys, names = [], []
    for line in front.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in " \t":  # it belongs to the key above it
            if not keys or keys[-1] == "name":
                return None, False
            continue
        if keys and re.match(r"-(?:[ \t]|$)", line):
            continue
        key = _KEY.match(line)
        if not key:
            return None, False
        keys.append(key.group(1) or key.group(2) or key.group(3))
        if keys[-1] == "name":
            value = _PLAIN.match(key.group(4) or "")
            if names or not value:
                return None, False
            names.append(next(text for text in value.groups() if text is not None))
    return (names[0] if names else None), True


def _find_agent(agents, marks, suffix=""):
    """The name of the sub_agents entry that holds one of the `marks` fields; None when none does. A helper (an entry
    with a `tools` list) is never the one: it carries the reviewer's fields too, and would otherwise stand in for the
    reviewer. An entry whose name ends in `suffix` comes first; else the first by name."""
    found = [n for n in sorted(agents) if isinstance(agents[n], dict) and "tools" not in agents[n]
             and any(mark in agents[n] for mark in marks)]
    return next((n for n in found if suffix and n.endswith(suffix)), found[0] if found else None)


def _concrete(patterns, klass, config):
    """A repository path the config puts in `klass`, built from one of its patterns; None when it has none."""
    for pattern in patterns:
        path = pattern if not any(c in pattern for c in "*?[") else pattern.replace("**", "x").replace("*", "x")
        try:
            if atrio_paths.classify(path, config) == klass:
                return path
        except atrio_paths.PathError:
            continue
    return None


def _build_probe(project, scratch, rel):
    """A scratch copy of what the guard reads: its own folder's scripts, the config and an empty `.git` folder."""
    probe = os.path.join(scratch, "probe")
    os.makedirs(os.path.join(probe, ".git"))
    source = os.path.dirname(os.path.join(project, *rel.split("/")))
    target = os.path.join(probe, *os.path.dirname(rel).split("/"))
    os.makedirs(target, exist_ok=True)
    for name in os.listdir(source):
        if name.endswith(".py") and not name.startswith("test_"):
            shutil.copy2(os.path.join(source, name), target)
    os.makedirs(os.path.join(probe, ".claude"), exist_ok=True)
    shutil.copy2(os.path.join(project, ".claude", "atrio.json"), os.path.join(probe, ".claude", "atrio.json"))
    return probe


def _ask(entry, args, call, probe, allowed):
    """True when the guard answered `call` as configured (allowed or refused); a time-out or a crash is False."""
    env = merge._env({"CLAUDE_PROJECT_DIR": probe})
    try:
        code, out, err = merge.run_guard_call(entry, args, call, probe, env)
    except subprocess.TimeoutExpired:
        return False
    if not merge.guard_answered(code, out, err, allowed):
        return False
    if allowed:
        return True
    try:  # a refusal counts only when the guard wrote its own reason
        reason = json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]
    except (ValueError, KeyError, TypeError):
        return False
    return isinstance(reason, str) and reason.startswith("atrio guard:")


# ------------------------------------------------------------------------------------------------------ the check

def _hook_lines(rep, project, rel, roles, before):
    """The lines on the hooks themselves: equal to the canon after arming, absent before it."""
    claude = os.path.join(project, ".claude")
    settings_path = os.path.join(claude, "settings.json")
    settings = _read_json(settings_path, strict=True)
    readable = settings is not None or not os.path.exists(settings_path)
    if not isinstance(settings, dict):
        settings = {}
    hooks = settings.get("hooks") if isinstance(settings.get("hooks"), dict) else {}
    pre = hooks.get("PreToolUse")
    what = ".claude/settings.json PreToolUse hook"
    if not readable:
        rep.add(what, ABSENT, False, "the file is not JSON, or repeats a key")
    elif before:
        rep.add_flag(what + " before arming", not pre, ABSENT, PRESENT, "" if not pre else NOT_CANON)
    else:
        same = pre == [settings_entry(rel)]
        rep.add_flag(what + " naming %s session", same, PRESENT, ABSENT, "" if same else NOT_CANON, names=(rel,))
    for role in roles:
        front = _frontmatter(os.path.join(claude, "skills", role, "SKILL.md"))
        named, rest = _role_front(front, role) if front is not None else (False, None)
        if before:
            ok = named and rest == ""
            rep.add_flag(".claude/skills/%s/SKILL.md with its name and description and no hook yet", ok, PRESENT,
                         ABSENT, "" if ok else NOT_CANON, names=(role,))
        else:
            ok = named and rest == role_hooks(rel, role)
            rep.add_flag(".claude/skills/%s/SKILL.md with the canonical hook", ok, PRESENT, ABSENT,
                         "" if ok else NOT_CANON, names=(role,))
    # a hook in any other skill, agent or command runs in a role window too, and can lock it
    mine = {".claude/skills/%s/SKILL.md" % role for role in roles}
    others = []
    for page in header_pages(project):
        front, unread = _header(os.path.join(project, *page.split("/")))
        if page not in mine and (unread or _has_hooks(front or "")):
            others.append((UNREAD if unread else "%s") % page[len(".claude/"):].removesuffix("/SKILL.md"))
    rep.add_flag("a hook in any other skill, agent or command under .claude/", not others, ABSENT, PRESENT,
                 "" if not others else NOT_CANON, extra=", ".join(others))
    disabled = [n for n in ("settings.json", "settings.local.json")
                if (_read_json(os.path.join(claude, n)) or {}).get("disableAllHooks") is True]
    rep.add_flag("disableAllHooks in the project's settings files", not disabled, ABSENT, PRESENT,
                 extra=", ".join(disabled))


def agent_faults(project, agents):
    """(the pages that could stand in for one of `agents`, those of `agents` without a page that can be read). One page
    of two with the same name is loaded, and nothing says which, so a second one could take the reader's place; and a
    page whose name cannot be read may be that second one. A page without a header or a name is no agent."""
    pages, faults = {}, []
    for page in header_pages(project):
        if page.startswith(".claude/agents/"):
            front, unread = _header(os.path.join(project, *page.split("/")))
            name, plain = _name_of(front or "")
            if unread:
                faults.append(UNREAD % page)
            elif not plain:
                faults.append("%s: its name cannot be read; write each key plainly at the left edge, and "
                              "`name: <name>` once, on one line" % page)
            elif name is not None:
                pages.setdefault(name, []).append(page)
    faults += ["%s: %s" % (name, " and ".join(pages[name])) for name in sorted(agents) if len(pages.get(name, [])) > 1]
    return faults, [name for name in sorted(agents) if name not in pages]


def _agents_line(rep, project, agents):
    faults, without = agent_faults(project, agents)
    said = faults + (["no page in this project for " + ", ".join(without)] if without else [])
    rep.add_flag("a second page for an agent that .claude/atrio.json names", not faults, ABSENT, PRESENT,
                 extra="; ".join(said))


def _standard_line(rep, project, folder):
    """The project's own standard against the copy's record. No line where no such record lies beside the guard."""
    record = _read_json(os.path.join(project, *folder.split("/"), RECORD))
    if not isinstance(record, dict):
        return
    what = "the project's own copy of the standard"
    path = os.path.join(project, *folder.split("/")[:-1], STANDARD)
    rules = record.get("rules")
    if not isinstance(rules, dict) or STANDARD not in rules:
        rep.add(what, PRESENT if os.path.isfile(path) else ABSENT, True,
                "not in the record: the project was set up before the standard was copied into it")
        return
    try:
        with open(path, "rb") as handle:
            same = hashlib.sha256(handle.read().replace(b"\r\n", b"\n")).hexdigest() == rules[STANDARD]
    except OSError:
        rep.add(what, ABSENT, False)
        return
    rep.add(what, PRESENT, same, "equals its record" if same else "differs from its record")


def check(project, scratch, before=False):
    """Run every check on `project`; return a Report. Writes only under `scratch`."""
    rep = Report()
    claude = os.path.join(project, ".claude")
    interpreter = os.environ.get("ATRIO_PY")
    if not interpreter:
        rep.add("interpreter variable ATRIO_PY in this environment", ABSENT, False)
    else:
        same = os.path.exists(interpreter) and os.path.exists(sys.executable) and os.path.samefile(
            interpreter, sys.executable)
        rep.add("interpreter variable ATRIO_PY in this environment", PRESENT, True,
                "the interpreter running this check" if same else "another file than the interpreter running this check")

    # -- the config
    config_path = os.path.join(claude, "atrio.json")
    config = None
    try:
        config = atrio_paths.load_config(config_path)
    except atrio_paths.ConfigError:
        rep.add(".claude/atrio.json", ABSENT, False, "cannot be read" if os.path.isfile(config_path) else "")
    else:
        rep.add(".claude/atrio.json", PRESENT, True)
    roles = sorted(config["write_allowlist"]) if config and isinstance(config.get("write_allowlist"), dict) else []

    # -- the copy: its files as one unit, beside the guard the canonical hook names
    rel = guard_rel(project)
    folder = rel.rsplit("/", 1)[0]
    for name in UNIT:
        rep.add_flag("%s", os.path.isfile(os.path.join(project, *folder.split("/"), name)), PRESENT, ABSENT,
                     names=(folder + "/" + name,))
    _standard_line(rep, project, folder)
    _hook_lines(rep, project, rel, roles, before)

    # -- the probe: the guard script is run in a scratch folder, as a hook runs it
    agents = config.get("sub_agents") if config and isinstance(config.get("sub_agents"), dict) else {}
    _agents_line(rep, project, agents)
    probed = config is not None and all(os.path.isfile(os.path.join(project, *folder.split("/"), n))
                                        for n in ("atrio_guard.py", "atrio_paths.py"))
    if probed:
        probe = _build_probe(project, scratch, rel)
        entry = os.path.join(probe, *rel.split("/"))
        window = {"session_id": PROBE_SESSION, "transcript_path": os.path.join(probe, "transcript.jsonl"),
                  "cwd": probe, "permission_mode": "default", "hook_event_name": "PreToolUse",
                  "tool_use_id": "toolu_atrio_check"}

        def ask(args, tool, data, allowed, agent=None, session=None):
            call = dict(window, tool_name=tool, tool_input=data)
            if agent:
                call["agent_type"] = agent
            if session:
                call["session_id"] = session
            return _ask(entry, args, call, probe, allowed)

        harmless = ask(["session"], "Bash", {"command": "echo atrio check"}, True)
        rep.add_flag("guard script", harmless, STARTS, NOT_STARTS, "one harmless call answered" if harmless else "")
        calls = merge.guard_probe_calls(probe, scratch, config, session=True)
        for kind in ("session", "subagent", "role"):
            mine = [(a, c, ok) for a, c, ok in calls if a[0] == kind]
            good = bool(mine) and all(_ask(entry, a, c, probe, ok) for a, c, ok in mine)
            rep.add_flag("%s entry: the merge tool's probe calls", good, ANSWERS, NOT_ANSWERS, "%d calls" % len(mine),
                         names=(kind,))
        # what a sub-agent must be refused, by the config's own entries, through the entry the canonical hook runs
        governing = _concrete(config["paths"].get("governing", []), "governing", config)
        gated = _concrete(config["paths"].get("ceo_gated", []), "ceo_gated", config)
        inside = lambda path: os.path.join(probe, *path.split("/"))  # noqa: E731
        worker, reviewer = _find_agent(agents, WORKER_MARK), _find_agent(agents, REVIEWER_MARK, "-reviewer")
        probes = [("sub-agent %s: a governing write", worker, governing, "the config has no entry with no_write"),
                  ("sub-agent %s: a write inside the repository", reviewer, "atrio-check-probe.md",
                   "the config has no entry with the reviewer's fields"),
                  ("sub-agent %s: a CEO-gated write", "of an unnamed type", gated, "the config has no path of that class")]
        for what, agent, path, why in probes:
            if agent and path:
                refused = ask(["session"], "Write", {"file_path": inside(path), "content": "x\n"}, False,
                              agent="unnamed-agent-type" if agent == "of an unnamed type" else agent)
                rep.add_flag(what, refused, REFUSED, NOT_REFUSED, names=(agent,))
            else:
                rep.add(what, ABSENT, False, why, names=(agent or "of the named type",))
        # the role guard: the probe seat, then an allowlisted write and a governing write
        seats = os.path.join(probe, ".claude", "atrio", "seats")
        os.makedirs(seats, exist_ok=True)
        for role in roles:
            seat = role.rsplit("-", 1)[-1]
            with open(os.path.join(seats, seat + ".json"), "w", encoding="utf-8") as handle:
                json.dump({"session_id": PROBE_SESSION}, handle)
            listed = merge._allowlisted_path(config, role)
            if listed:
                ok = ask(["role", role], "Write", {"file_path": inside(listed), "content": "x\n"}, True)
                rep.add_flag("role %s: an allowlisted write", ok, ANSWERS, NOT_ANSWERS, names=(role,))
            if governing:
                ok = ask(["role", role], "Write", {"file_path": inside(governing), "content": "x\n"}, False)
                rep.add_flag("role %s: a governing write", ok, REFUSED, NOT_REFUSED, names=(role,))
        first = merge._allowlisted_path(config, roles[0]) if roles else None
        if first:  # a write the role may make, so only the seat can refuse it
            other = ask(["role", roles[0]], "Write", {"file_path": inside(first), "content": "x\n"}, False,
                        session="atrio-check-other-window")
            rep.add_flag("seat: a call from a session that does not hold the probe seat", other, REFUSED, NOT_REFUSED)
    else:
        rep.add("guard probe calls", NOT_ANSWERS, False, "needs a readable config and the guard script with its paths module")

    # -- seats and the gauge
    local = _read_json(os.path.join(claude, "settings.local.json"))
    prompt = isinstance(local, dict) and isinstance(local.get("hooks"), dict) and bool(
        local["hooks"].get("UserPromptSubmit"))
    rep.add_flag(".claude/settings.local.json prompt hook of the gauge", prompt, PRESENT, ABSENT)
    roleopt = _read_json(os.path.join(claude, "roleopt.json"))
    listed = roleopt.get("roles") if isinstance(roleopt, dict) and isinstance(roleopt.get("roles"), dict) else {}
    rep.add_flag(".claude/roleopt.json names the config's roles", bool(roles) and set(roles) <= set(listed), PRESENT,
                 ABSENT)
    try:
        ignored = atrio_paths.run_git(["check-ignore", "-q", ".claude/atrio/seats/probe.json"], cwd=project,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                      timeout=GIT_TIMEOUT).returncode == 0
    except (subprocess.TimeoutExpired, OSError):
        ignored = False
    rep.add_flag("ignore rule for .claude/atrio/seats/", ignored, PRESENT, ABSENT)

    # -- the config entries the merge tool and the reviewer rest on
    if config is not None:
        paths = config.get("paths", {})
        missing = [p for klass, pats in merge.REQUIRED_PATTERNS.items() for p in pats if p not in paths.get(klass, [])]
        rep.add_flag("config: the seven path patterns the merge tool needs", not missing, PRESENT, ABSENT,
                     extra=", ".join(missing))
        try:
            merge.main_only_patterns(config)
            merge.allowed_text(config)
            settings = merge.merge_settings(config)
        except merge.Refusal as refusal:
            settings, why = None, "; ".join(refusal.reasons)
        else:
            why = ""
        rep.add_flag("config: main_only, allowed_text and the merge tool's three keys parse", settings is not None,
                     PRESENT, ABSENT, extra=why)
        entry = agents.get(_find_agent(agents, REVIEWER_MARK, "-reviewer"))
        full = isinstance(entry, dict) and all(entry.get(k) is True for k in REVIEWER_FIELDS)
        rep.add_flag("config: the reviewer's entry with its three fields", full, PRESENT, ABSENT)
        if settings is not None and settings.records_branch is not None:
            # the guard keeps a worker's push off the branches its no_push_to names; the records branch is one
            worker = agents.get(_find_agent(agents, WORKER_MARK))
            pushes = worker.get("no_push_to") if isinstance(worker, dict) else None
            held = isinstance(pushes, list) and settings.records_branch in pushes
            rep.add_flag("config: the records branch %s in the worker's no_push_to", held, PRESENT, ABSENT,
                         names=(settings.records_branch,))
    return rep


# ------------------------------------------------------------------------------------------------- --caps mode

# The caps the rules fix, and no other: a role's state file, "at most about 150 lines" (the hand-over); the CEO's
# page, "about 60 lines" (the board). A project holds a cap by a check at each role's boot. Nothing else is numbered: a
# role skill's size and `/atrio`'s own "about 80 lines" are no cap of a project file, so they are not checked.
STATE_CAP = 150
PAGE_CAP = 60
BOARD_DEFAULT = atrio_paths.RECORDS_PATH_DEFAULT  # "board"
PAGE_NAME = "BOARD.md"  # the CEO's page inside the board folder (board/decisions/2026-12-11-board-kit-shape.md)


def board_folder(project):
    """The board's folder, relative to the project: the folder the config's `records` key names (the same place the
    merge tool and the guard read), else `board`. A config that is absent or unreadable gives the default."""
    try:
        config = atrio_paths.load_config(os.path.join(project, ".claude", "atrio.json"))
        return atrio_paths.records_place(config)[1]
    except atrio_paths.ConfigError:
        return BOARD_DEFAULT


def _roles_of(project):
    try:
        config = atrio_paths.load_config(os.path.join(project, ".claude", "atrio.json"))
    except atrio_paths.ConfigError:
        return []
    allow = config.get("write_allowlist")
    return sorted(role.rsplit("-", 1)[-1] for role in allow) if isinstance(allow, dict) else []


def _count_lines(path):
    """The number of lines in the file: its newline bytes, plus one for a last line with no newline. Counted in
    chunks on bytes, so a form feed or another odd character never splits a line. None when it cannot be read."""
    count, last = 0, b"\n"
    try:
        with open(path, "rb") as handle:
            for chunk in iter(lambda: handle.read(65536), b""):
                count += chunk.count(b"\n")
                last = chunk[-1:]
    except OSError:
        return None
    return count + (0 if last == b"\n" else 1)


def caps_lines(project):
    """One line per file the caps cover. A file over its cap is a WARN line; none of them is a failure."""
    board = board_folder(project)
    base = os.path.join(project, *board.split("/"))
    if not os.path.isdir(base):
        return ["--    %s: no board folder here, so no cap to check" % board]
    state = os.path.join(base, "state")
    names = set(_roles_of(project))
    try:
        names |= {n[:-3] for n in os.listdir(state) if n.endswith(".md") and os.path.isfile(os.path.join(state, n))}
    except OSError:
        pass  # no state folder, or one that cannot be listed: only the configured roles are looked for
    targets = [("%s/state/%s.md" % (board, n), os.path.join(state, n + ".md"), STATE_CAP) for n in sorted(names)]
    page = os.path.join(base, PAGE_NAME)
    if not os.path.isfile(page) and os.path.isfile(os.path.join(project, PAGE_NAME)):
        # a project that keeps its front page at the root (the setup leaves it there): the same cap holds it
        targets.append((PAGE_NAME, os.path.join(project, PAGE_NAME), PAGE_CAP))
    else:
        targets.append(("%s/%s" % (board, PAGE_NAME), page, PAGE_CAP))
    out = []
    for rel, path, cap in targets:
        size = _count_lines(path)
        if size is None:
            out.append("--    %s: not found (cap about %d lines)" % (rel, cap))
        elif size > cap:
            out.append("WARN  %s: %d lines, over the cap of about %d" % (rel, size, cap))
        else:
            out.append("ok    %s: %d lines, cap about %d" % (rel, size, cap))
    return out


def _say(line):
    """Print `line` so the stream's encoding can always write it: a character it cannot encode (a file name's) is
    shown as its backslash escape, which keeps two different names different. The stream itself is left as it is."""
    enc = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        line = line.encode(enc, "backslashreplace").decode(enc)
    except (LookupError, UnicodeError):  # an encoding python does not know: fall back to plain ASCII escapes
        line = line.encode("ascii", "backslashreplace").decode("ascii")
    print(line)


def run_caps(project, _value=True):
    """--caps: print one line per file; it warns and never blocks, so the exit code is always 0, and any failure
    inside it, the printing too, is one line and not a traceback."""
    try:
        for entry in caps_lines(project):
            _say(entry)
    except Exception as exc:  # noqa: BLE001 - a warning mode must never stop a role's boot
        try:
            print("--    caps: could not be checked (%s)" % type(exc).__name__)
        except Exception:  # noqa: BLE001 - not even that line can be written: still exit 0
            pass
    return 0


# ----------------------------------------------------------------------------------------------- --record mode

# One mode for a record's form (brief atrio-20261214-11, lane R; consult atrio-20261214-12, section 2, the column "A
# check can hold"). It picks the form from the record itself and checks that the record holds it: its parts are
# there and say something, and what the merge tool reads, it reads the way the merge tool does. It judges: a record
# that does not hold its form exits 1. It shows form and never truth. A new form is one checker function and one
# entry in FORMS, and its tests; it is never a new mode. The headings of a review are those of `templates/review.md`; a
# test holds the template to them.
REVIEW_HEADINGS = ("Must fix", "Should fix", "Nice to have", "Evidence")
RECORD_NOT_CHECKED = ("Not checked: that anything the record says is true, that a mark is honest, that its advice or "
                      "findings are sound, and where it is filed.")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
# A template's angle-bracket placeholder: `<` then a non-space, text without `<` or `>` (it may wrap over lines), then
# `>` after a non-space that is not `-` or `=` (so `->`, `<=` and "a < b" are not one). The rule that decides which
# of these is a placeholder is in _placeholders.
_PLACEHOLDER = re.compile(r"<(?![\s=])[^<>]{1,800}?(?<![\s=-])>")
_BOLD_START = re.compile(r"^(?:[-*]\s+)?\*\*([^*\n]+)\*\*")
_HEADING_START = re.compile(r"^#{1,6}\s")
# The bold labels that open a part of a record. A line that starts with other bold text (a fact, a decision) is inside
# the part it sits in, not the start of the next one. The labels of the brief and the lane file, which are no forms any
# more, stay: an older review is read by this list, and a shorter one would read it otherwise.
PART_NAMES = frozenset((
    "What this change does", "Read", "Not checked", "Messages", "Challenge",
    "Status and authority", "Grounding", "The short version", "Definition of Done", "Out of scope",
    "Decisions for the CEO", "Definitions", "Findings to fix first", "Hard lines", "Operations and privacy",
    "Weak spots", "Reused", "Method and architecture", "Contracts between lanes", "Testing", "Phases and estimate",
    "Merged", "Cost", "Docs made untrue", "Findings outside the lanes", "Not done", "Met", "Limits accepted", "Spend",
    "Findings filed"))


def _part_end(line):
    if _HEADING_START.match(line):
        return True
    bold = _BOLD_START.match(line)
    if not bold:
        return False
    name = re.sub(r"\s*[.:]\s*$", "", bold.group(1).strip())
    return name in PART_NAMES or name.startswith(("Stage 1", "Verdict"))


def _split_front(text):
    """(the front matter's raw lines or None, the lines after it). Tolerant: a line that is not `key: value` stays in
    the raw lines; the strict reading is the merge tool's, used where the merge tool reads the record."""
    lines = text.split("\n")
    if lines and lines[0] == "---" and "---" in lines[1:]:
        end = lines.index("---", 1)
        return lines[1:end], lines[end + 1:]
    return None, lines


def _keys(front):
    out = {}
    for entry in front or []:
        match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*):(?: (.*))?", entry)
        if match:
            out.setdefault(match.group(1), (match.group(2) or "").strip())
    return out


def _label_re(label):
    return re.compile(r"^\s*(?:[-*]\s+)?\*\*" + re.escape(label) + r"\s*[.:]?\s*\*\*")


def _part(lines, label):
    """The text of the part `**label.**` (or `**label:**`): the rest of its line and the lines after it, up to the next
    bold part at the line start or the next heading. None when the part is absent."""
    pattern = _label_re(label)
    for at, entry in enumerate(lines):
        match = pattern.match(entry)
        if match:
            body = [entry[match.end():]]
            for later in lines[at + 1:]:
                if _part_end(later):
                    break
                body.append(later)
            return "\n".join(body).strip()
    return None


def _heading(lines, name, level=2):
    """The text under the heading `## name` up to the next heading of its level or above; None when absent."""
    mark = "#" * level
    start = re.compile(r"^%s\s+%s\b" % (mark, re.escape(name)))
    for at, entry in enumerate(lines):
        if start.match(entry):
            body = []
            for later in lines[at + 1:]:
                if re.match(r"^#{1,%d}\s" % level, later) or re.match(r"\*\*(?:Not checked|Verdict)\b", later):
                    break
                body.append(later)
            return "\n".join(body).strip()
    return None


def _without_code(text):
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    return re.sub(r"`[^`\n]*`", "", text)


def _placeholders(faults, text, what="the record", front=False):
    """A template line left in angle brackets. Outside code, a span `<...>` is a left-over placeholder when it holds
    a space or a line break (a sentence of the template, wrapped or not, whatever its first character), or when it is
    one word on a heading line or in the front matter (`<id>`, `<yyyy-mm-dd>`). One word in prose, such as `<file>`,
    is the project's own text and is not flagged. A link `<https://...>` is not a placeholder. A limit, by design:
    nothing inside a code span or block is read, since records quote commands and template lines there
    (`git diff <recorded HEAD>`), so a placeholder written inside code is not caught; the record templates put
    none there (a test holds them to it)."""
    text = _without_code(text)
    for match in _PLACEHOLDER.finditer(text):
        span = match.group(0)
        if re.match(r"<https?:", span):
            continue
        line = text[text.rfind("\n", 0, match.start()) + 1:match.start()]
        if re.search(r"\s", span) or front or line.startswith("#"):
            faults.append(("FAIL", "%s still holds a template line in angle brackets: %s" % (
                what, " ".join(span.split())[:50])))
            return


def _need(faults, found, what):
    """A part must be there and say something."""
    if found is None:
        faults.append(("FAIL", "%s: absent" % what))
    elif not found.strip():
        faults.append(("FAIL", "%s: empty" % what))
    return found


_ID_SHAPE = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*-\d{8}-\d+")


def _named_by(ident, name):
    """True when a file's or folder's `name` is the id, or the id and a dash and a suffix that does not go on like an
    id: `B-7` in `B-7-export` holds, `B` in `B-7-export` and `t-20261201` in `t-20261201-1` do not. A name that begins
    in the id's own shape (letters, an 8-digit date, a number) is compared in that part exactly."""
    if name == ident:
        return True
    shaped = _ID_SHAPE.match(name)
    if shaped and shaped.group(0) != ident and not ident.startswith(shaped.group(0) + "-"):
        return False
    return name.startswith(ident + "-") and not name[len(ident) + 1:len(ident) + 2].isdigit()


def _bad_date(value):
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return True
    return not _DATE.match(value)


# -- the request for a consult

def check_consult_request(text, path):
    """A request with `kind: consult` is short: only its header and its title are checked, and no line of the
    template left before the first `## ` part. The answer, in docs/consults/, is checked as a consult."""
    faults = []
    front, rest = _split_front(text)
    keys = _keys(front)
    for key in ("id", "from", "to", "date"):
        if not keys.get(key):
            faults.append(("FAIL", "front matter: %s: absent" % key))
    stem = os.path.splitext(os.path.basename(path))[0]
    if keys.get("id") and not _named_by(keys["id"], stem):
        # a project's own legacy request keeps its own name (B-7-export.md): the id, then a dash and more, is its name
        faults.append(("FAIL", "front matter: id %s is not the file's name %s (a name may add to the id a dash and a "
                               "suffix that does not begin with a digit and does not make it another id)"
                               % (keys["id"], stem)))
    if keys.get("date") and _bad_date(keys["date"]):
        faults.append(("FAIL", "front matter: date is not yyyy-mm-dd"))
    _placeholders(faults, "\n".join(front), "the front matter", front=True)
    title = next((e for e in rest if e.strip()), "")
    if not re.match(r"# Consult %s(?=[: ]|$)" % (re.escape(keys["id"]) if keys.get("id") else r"\S+"), title):
        faults.append(("FAIL", "the title is not \"# Consult <id>: ...\" with the front matter's id"))
    cut = next((at for at, e in enumerate(rest) if e.startswith("## ")), len(rest))
    _placeholders(faults, "\n".join(rest[:cut]))
    return faults


# -- the consult's answer

def check_consult(text, path):
    faults = []
    lines = text.split("\n")
    title = next((e for e in lines if e.strip()), "")
    match = re.match(r"# Consult `?([A-Za-z0-9][A-Za-z0-9._-]*)`?:\s*\S", title)
    if not match:
        return [("FAIL", "the title is not \"# Consult <id>: <the question>\"")]
    stem = os.path.splitext(os.path.basename(path))[0]
    # a consult is named by its id; another name is the project's own layout, and the title's id stands, unless the
    # name is itself another consult's id (the same shape as the id: letters, a date, a number)
    cid = match.group(1)
    if stem.startswith("consult-") and _named_by(cid, stem[len("consult-"):]):
        stem = stem[len("consult-"):]  # a project that names its answers consult-<id>.md
    if not _named_by(cid, stem) and _ID_SHAPE.match(stem):
        faults.append(("FAIL", "the title's id %s is not the file's name %s" % (cid, stem)))
    asked = re.search(r"^Asked by\b.*?(?:\n\n|\Z)", text, re.M | re.S)
    if not asked or not re.search(r"\d{4}-\d{2}-\d{2}", asked.group(0)) or "STANDARD" not in asked.group(0):
        faults.append(("FAIL", "\"Asked by ... on <date> under STANDARD ...\": absent, or without its date or its "
                               "section"))
    bold = re.search(r"^\*\*The answer[^*\n]*\*\*(.*?)(?:\n\n|\Z)", text, re.M | re.S)
    under = re.search(r"^#{2,3} The answer[^\n]*\n(.*?)(?=^#{1,3} |\Z)", text, re.M | re.S)
    answer = (bold or under).group(1).strip() if (bold or under) else None
    _need(faults, answer, "The answer")
    if not re.search(r"^\*\*Read for it[^*\n]*\*\*\s*[^\s#]", text, re.M) and not re.search(
            r"^#{2,3} Read for it[^\n]*\n\s*\S", text, re.M):
        faults.append(("FAIL", "Read for it: absent or empty"))
    if not re.search(r"\*\*Not read[^*\n]*\*\*[ \t]*[^\s]", text):
        faults.append(("FAIL", "Not read: absent, or with no words after it"))
    if not re.search(r"^\*\*Who decides what[^*\n]*\*\*\s*\S", text, re.M) and not re.search(
            r"^#{2,3} Who decides what[^\n]*\n\s*[^#\s]", text, re.M):
        faults.append(("FAIL", "Who decides what: absent or empty"))
    own = ("The answer", "Read for it", "Who decides what", "Not answered here", "Forward lines")
    questions = [h for h in re.findall(r"^## (.+?)\s*$", text, re.M) if not h.startswith(own)]
    if questions and not re.search(r"^\*\*Not answered here[^*\n]*\*\*|^#{2,3} Not answered here", text, re.M):
        faults.append(("FAIL", "Not answered here: absent (a consult with question sections holds it; the one-question "
                               "short form may leave it out)"))
    # a departure from a standing rule: known by the word, and in older consults by the section's sign
    if asked and re.search(r"(?i)\bdeparture\b|\u00a7\s?2\b", asked.group(0)) and answer:
        if not re.search(r"(?i)rule is changed|exception is recorded|(?:^|\W)no\b", answer):
            faults.append(("FAIL", "a departure from a standing rule states none of: the rule changed, an "
                                   "exception recorded, no"))
    _placeholders(faults, text)
    return faults


# -- the review record

def check_review(text, path):
    if merge is None:
        return [("FAIL", "merge tool beside the check: absent (a review's header is read the way the merge tool "
                         "reads it)")]
    faults = []
    lines = text.replace("\r\n", "\n").split("\n")
    rec = merge.parse_front_matter(text)
    if rec is None:
        return [("FAIL", "the header does not parse the way the merge tool reads it (front matter between two "
                         "--- lines, each line key: value, no repeated key, lists as [a, b])")]
    for key, pattern in (("brief", merge._BRIEF.pattern), ("branch", merge._BRANCH.pattern),
                         ("head", merge._SHA.pattern), ("stage", "[12]")):
        value = rec.get(key)
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            faults.append(("FAIL", "header: %s is absent or not in the merge tool's form" % key))
    if rec.get("verdict") not in merge._VERDICTS:
        faults.append(("FAIL", "header: verdict is not one of %s" % ", ".join(merge._VERDICTS)))
    if not isinstance(rec.get("must_fix"), list):
        faults.append(("FAIL", "header: must_fix is absent or not a list"))
    if not faults and merge.read_verdict(rec) is None:
        faults.append(("FAIL", "header: the merge tool does not count it (a PASS with a Must-fix, a stage-2 FAIL "
                               "with none, ceo_only outside must_fix, or a number repeated)"))
    if faults:
        return faults
    body = lines[lines.index("---", 1) + 1:]
    title = next((e for e in body if e.strip()), "")
    shown = re.fullmatch(r"# Review: (\S+) at ([0-9a-f]{8})\s*", title)
    if not shown or shown.group(1) != rec["branch"] or shown.group(2) != rec["head"][:8]:
        faults.append(("FAIL", "the title is not \"# Review: <branch> at <head8>\" with the header's branch and head"))
    for name in ("What this change does", "Read"):
        _need(faults, _part(body, name), name)
    stage = re.search(r"^\*\*Stage 1[^*\n]*\*\*\s*(\w+)", "\n".join(body), re.M)
    word = stage.group(1).lower() if stage else None
    if word not in ("pass", "fail"):
        faults.append(("FAIL", "Stage 1: absent, or its answer does not open with Pass or Fail"))
    else:
        if word == "fail" and rec["verdict"] != "FAIL":
            faults.append(("FAIL", "Stage 1 failed in the body, and the header's verdict is %s" % rec["verdict"]))
        if rec["stage"] == "1" and word != "fail":
            faults.append(("FAIL", "the header says stage 1, and the body's stage 1 does not say Fail"))
    for name in REVIEW_HEADINGS:
        found = _heading(body, name)
        if found is None:
            faults.append(("FAIL", "## %s: the heading is absent" % name))
        elif name in ("Must fix", "Evidence") and not found.strip():
            faults.append(("FAIL", "## %s: empty (write \"None\" when there is nothing)" % name))
    _need(faults, _part(body, "Not checked"), "Not checked")
    verdict = re.search(r"^\*\*Verdict:\*\*\s*([A-Z-]+)[,.]?\s*(?:at\s+`?([0-9a-f]{40})`?)?", "\n".join(body), re.M)
    if not verdict:
        faults.append(("FAIL", "Verdict: the closing line is absent"))
    else:
        if verdict.group(1) != rec["verdict"]:
            faults.append(("FAIL", "the verdict is %s in the header and %s in the body" % (
                rec["verdict"], verdict.group(1))))
        if verdict.group(2) != rec["head"]:
            faults.append(("FAIL", "the closing verdict line does not carry the header's full head"))
    must = _heading(body, "Must fix")
    if must is not None:
        numbers = sorted({int(n) for n in re.findall(r"^\s{0,3}(?:\*\*)?(\d+)[.)]", must, re.M)})
        if numbers != sorted(int(n) for n in rec["must_fix"]):
            faults.append(("FAIL", "the Must-fix numbers are %s in the header and %s in the body" % (
                rec["must_fix"], [str(n) for n in numbers])))
    _placeholders(faults, "\n".join(body))
    return faults


# -- the CEO's decision file

def check_decision(text, path):
    faults = []
    lines = text.replace("\r\n", "\n").split("\n")
    front, rest = _split_front(text.replace("\r\n", "\n"))
    keys = _keys(front)
    kind = keys.get("kind")
    if front is None or not kind:
        return [("FAIL", "front matter with a kind: absent")]
    if kind in ("go", "waiver"):  # the merge tool's own reading
        if merge is None:
            return [("FAIL", "merge tool beside the check: absent (a %s is read the way the merge tool reads it)" % kind)]
        rec = merge.parse_front_matter(text)
        counted = (merge.read_go if kind == "go" else merge.read_waiver)(rec) if rec is not None else None
        if rec is None:
            faults.append(("FAIL", "the header does not parse the way the merge tool reads it"))
        elif counted is None:
            faults.append(("FAIL", "the merge tool does not count this %s (a go needs brief, branch, head and "
                                   "paths; a waiver, brief, branch, head, finding, owner and reason)" % kind))
    elif merge is not None and merge.parse_front_matter(text) is None:
        faults.append(("FAIL", "the header does not parse the way the merge tool reads it"))
    if not keys.get("date") or _bad_date(keys["date"]):
        faults.append(("FAIL", "front matter: date absent or not yyyy-mm-dd"))
    quoted = re.search(r"^>\s*\S|\"[^\"]*\S[^\"]*\"|\u201c[^\u201d]*\S[^\u201d]*\u201d", "\n".join(rest), re.M)
    if not quoted:
        faults.append(("FAIL", "the CEO's words are not quoted (a > line, or text in quotation marks, on one line or several)"))
    del lines
    if atrio_log is not None:  # the log's keys: optional, and judged only where the file has them
        for key, allowed in (("reach", atrio_log.REACH), ("undo", atrio_log.UNDO)):
            if keys.get(key) and keys[key] not in allowed:
                faults.append(("WARN", "front matter: %s: is not one of %s" % (key, ", ".join(allowed))))
    return faults


# -- an ask to the CEO, and the file of a request

REQUEST_STATES = ("waiting", "in work", "done", "dropped")
REQUEST_PARTS = ("What was asked", "Why", "Done when", "Result")


def check_ask(text, path):
    if atrio_asks is None:
        return [("FAIL", "atrio_asks.py beside the check: absent (an ask's rules are its own)")]
    return atrio_asks.form_faults(text, path)


def check_request(text, path):
    faults = []
    front, rest = _split_front(text)
    keys = _keys(front)
    number = keys.get("request", "")
    if not re.fullmatch(r"[1-9]\d*", number):
        faults.append(("FAIL", "front matter: request: is not a backlog number"))
    elif os.path.basename(path) != number + ".md":
        faults.append(("FAIL", "the file's name is not its request's number, %s.md" % number))
    if keys.get("state") not in REQUEST_STATES:
        faults.append(("FAIL", "front matter: state: is not one of %s" % ", ".join(REQUEST_STATES)))
    if not keys.get("asked") or _bad_date(keys["asked"]):
        faults.append(("FAIL", "front matter: asked: absent or not yyyy-mm-dd"))
    if not re.fullmatch(r"\[[^\[\]]*\]", keys.get("briefs", "")):
        faults.append(("FAIL", "front matter: briefs: is not a list like [atrio-20261222-22]"))
    if keys.get("private") not in ("yes", "no"):
        faults.append(("FAIL", "front matter: private: is neither yes nor no"))
    if not any(re.match(r"# \S", e) for e in rest):
        faults.append(("FAIL", "the title is absent"))
    for name in REQUEST_PARTS:
        _need(faults, _heading(rest, name), "## " + name)
    _placeholders(faults, text)
    return faults


FORMS = {"ask": ("an ask to the CEO", check_ask), "request": ("a request's file", check_request),
         "review": ("a review record", check_review), "consult": ("a consult's answer", check_consult),
         "consult request": ("a request for a consult", check_consult_request),
         "decision": ("a decision file", check_decision)}
# The forms before 2.10 that nobody writes any more. Such a record is still told apart, so that the line says what it
# is, and a brief's header (kind: and date:) is not judged as a decision file.
GONE = {"brief": "a brief", "lanes": "a lane file", "charter": "a charter"}


def record_form(text):
    """The form a record's own header or title names (a key of FORMS or of GONE), or None."""
    front, rest = _split_front(text.replace("\r\n", "\n"))
    keys = _keys(front)
    title = next((e for e in rest if e.strip()), "")
    if any(k in keys for k in ("verdict", "stage", "must_fix")) or title.startswith("# Review:"):
        return "review"
    # by their own keys: a decision file may say `kind: request` too, and keeps its form
    if keys.get("kind") == "ask" and keys.get("id", "").startswith("CEO-"):
        return "ask"
    if keys.get("kind") == "request" and "request" in keys:
        return "request"
    if keys.get("kind") in ("go", "waiver"):
        return "decision"
    if "id" in keys or title.startswith("# Brief "):
        return "consult request" if keys.get("kind") == "consult" else "brief"
    if "kind" in keys and "date" in keys:
        return "decision"
    if title.startswith("# Lanes of brief"):
        return "lanes"
    if title.startswith("# Consult "):
        return "consult"
    if title.startswith("# Charter:"):  # last, so a record with id:, kind: or verdict: keeps its own form
        return "charter"
    return None


def run_record(project, value):
    """--record FILE: pick the form from the record, check it holds it. 0 when it does, 1 when not (an unknown form
    included, or a file that cannot be read as text), 2 for a file that is not there. A warning never fails it."""
    _say_name = value
    if not os.path.isfile(value):
        _say("atrio_check: --record: no such file: %s" % _say_name)
        return 2
    try:
        with open(value, encoding="utf-8") as handle:  # strict, as merge.load_records decodes a record
            text = handle.read().replace("\r\n", "\n")
    except (OSError, UnicodeError):
        _say("FAIL  %s: cannot be read as UTF-8 text" % value)
        return 1
    bom = text.startswith("\ufeff")  # the merge tool decodes without dropping it, and then finds no header
    text = text[1:] if bom else text
    form = record_form(text)
    if form is None:
        _say("FAIL  %s: no form recognised (its header or title names none of: %s)" % (
            value, ", ".join(sorted(FORMS))))
        return 1
    if form in GONE:
        _say("FAIL  %s: %s, a form this check no longer knows: it is not judged, and may stay as it is" % (
            value, GONE[form]))
        return 1
    label, checker = FORMS[form]
    try:
        faults = checker(text, value)
        if bom:
            faults.insert(0, ("FAIL", "begins with a byte order mark: the merge tool reads no header from it"))
    except Exception as exc:  # noqa: BLE001 - a record that breaks a checker is one line, not a traceback
        _say("FAIL  %s: could not be checked as %s (%s)" % (value, label, type(exc).__name__))
        return 1
    failed = [m for level, m in faults if level == "FAIL"]
    for level, message in faults:
        _say("%s  %s: %s" % (level if level == "FAIL" else "WARN", value, message))
    if failed:
        _say("FAIL  %s: does not hold the form of %s (%d fault%s)" % (value, label, len(failed),
                                                                     "" if len(failed) == 1 else "s"))
    else:
        _say("ok    %s: holds the form of %s" % (value, label))
    _say(RECORD_NOT_CHECKED)
    return 1 if failed else 0


# ----------------------------------------------------------------------------------------------- --board mode

# the clock is hh:mm or hh:mm:ss, directly after the date and one space (or `T`) from it; what follows the clock is
# read word by word (_zone_in): a word made only of punctuation ends the time, and the next word is judged
CLOCK = r"\d{2}:\d{2}(?::\d{2})?"
REFRESHED = re.compile(r"^\s*Refreshed:\s*(\d{4}-\d{2}-\d{2})(.*)$")
READABLE = re.compile(r"[ T](" + CLOCK + r")(.*)$")
LOCAL_WORD = re.compile(r"^\(?local(?![\w+\-:])", re.I)
PUNCT_WORD = re.compile(r"^[.,;:]+$")
ZONE_WORD = re.compile(r"^\(?(?:z|ut|utc|gmt|[ecmp][sd]t|cest|eest|bst|ist|jst|[+\-]\d.*|(?:utc|gmt)[+\-].*)"
                       r"\)?[.,;:]*$", re.I)
REFRESH_HEADING = re.compile(r"^##\s+Refresh time\s*$", re.I)
DATED = re.compile(r"(\d{4}-\d{2}-\d{2})(.*)$")
# Markdown around a refresh line: list and quote marks before it, and bold, italic or code marks in it
MARK_LEAD = re.compile(r"^\s*(?:[-*+>]\s+)*")
MARK_INLINE = re.compile(r"\*+|`+|(?<![\w])_+|_+(?![\w])")
CODED_LABEL = re.compile(r"^[\s>*+\-_]*`[^`]*Refreshed:")
MAX_STALE_SHOWN = 50
OWNER_CTO = "owner: CTO"  # every record --board reads is the CTO's


def _stamp(project, rel):
    """When a file last changed, as seconds: the time of its newest commit, or its own modified time when it holds
    changes git has not committed yet. None when git cannot say (not a repository, no git, an untracked file's
    commit)."""
    try:
        out = atrio_paths.run_git(["status", "--porcelain", "--", rel], cwd=project, capture_output=True,
                                  timeout=GIT_TIMEOUT)
        if out.returncode != 0:
            return None
        if out.stdout.strip():
            return int(os.path.getmtime(os.path.join(project, *rel.split("/"))))
        out = atrio_paths.run_git(["log", "-1", "--format=%ct", "--", rel], cwd=project, capture_output=True,
                                  timeout=GIT_TIMEOUT)
        text = out.stdout.decode("ascii", "replace").strip()
        return int(text) if out.returncode == 0 and text.isdigit() else None
    except (OSError, subprocess.SubprocessError):
        return None


def _zone_in(tail):
    """What follows a date or its clock, read as words: None when it is nothing or `local` (alone, with punctuation
    or a parenthesis, or before other words that are no zone). A word made only of punctuation ends the time, and
    the next word is judged the same way. Anything else is returned as the zone as written: `Z`, `UTC`, `+02:00`,
    `at`, and a zone word after a bare `local` (`local UTC`, `local, UTC`, `local time UTC`)."""
    words = tail.split()
    skip = 0
    while skip < len(words) and PUNCT_WORD.match(words[skip]):
        skip += 1
    if skip == len(words):
        return None
    word = words[skip]
    if LOCAL_WORD.match(word):
        if word.rstrip(".,;:").lower() == "local":
            nxt = skip + 1  # `local, UTC` and `local time UTC` carry the zone after the punctuation or `time`
            if nxt < len(words) and words[nxt].rstrip(".,;:").lower() == "time":
                nxt += 1
            if nxt < len(words) and _is_zone(words[nxt]):
                return " " + words[nxt]
        return None
    return (tail[:len(tail) - len(tail.lstrip())] if skip == 0 else " ") + word


def _read_tail(day, rest):
    """(clock or None, zone or None, the fault text or None) for what follows a date. Nothing after the date is the
    date alone. Text that is not `<one space or T>hh:mm[:ss]` is unreadable, and so is a clock out of range."""
    match = READABLE.match(rest)
    if not match and _zone_in(rest) is None:
        return None, None, None  # nothing after the date, or only `local` (`<date> local.`, as pages before 2.10 have it)
    if not match:
        return None, None, ('the refresh time "%s" cannot be read; write yyyy-mm-dd hh:mm local time'
                            % (day + rest.rstrip()))
    clock = match.group(1)
    seconds = int(clock[6:8]) if len(clock) > 5 else 0
    if int(clock[:2]) > 23 or int(clock[3:5]) > 59 or seconds > 59:
        return clock, None, ('the refresh time "%s %s" cannot be read; write local time (hh:mm, or hh:mm:ss: hours '
                             'up to 23, minutes and seconds up to 59)' % (day, clock))
    return clock, _zone_in(match.group(2)), None


def _plain(line):
    """A page line without its Markdown: `- **Refreshed:** 2026-12-18 `08:30`` reads `Refreshed: 2026-12-18 08:30`.
    An underscore inside a word stays."""
    return MARK_INLINE.sub("", MARK_LEAD.sub("", line, count=1))


# zone abbreviations ZONE_WORD does not hold, matched in upper case only (`west`, `eat` or `AM` is no zone)
MORE_ZONES = frozenset(("WET", "WEST", "CET", "EET", "IDT", "MSK", "WAT", "CAT", "EAT", "SAST", "PKT", "SGT", "HKT",
                        "KST", "AEST", "AEDT", "ACST", "AWST", "NZST", "NZDT", "HST", "AKST", "AKDT", "ET", "CT", "MT",
                        "PT"))


def _is_zone(word):
    """True when a word names a time zone: ZONE_WORD's forms (`UTC`, `Z`, `+02:00`, `(GMT)`), or an upper-case
    abbreviation from MORE_ZONES (`CET`, `(IDT)`)."""
    return bool(ZONE_WORD.match(word.strip())) or word.strip().strip("()[].,;:") in MORE_ZONES


def _not_local(word):
    """The reason text for a word after the clock that is not `local`: a zone when it is one (`UTC`, `Z`, `+02:00`,
    `CET`), else the word as written, which names no zone (`AM`, `(after`)."""
    if _is_zone(word):
        return "names a zone"
    return 'has "%s" after the time' % word.strip()


def _refresh_of(page):
    """(line number, date, time or None, the zone as written or None, the fault text or None) of the page's refresh
    time: its first `Refreshed: <date> [<time> [local]]` line, else the first line under the heading of pages from
    before 2.10, `## Refresh time`, that begins with a date; None when it has neither. A plain line of either form is
    looked for first; only a page with none is read with its Markdown stripped, so a marked-up line (a quote, an
    example) never hides a plain one. The zone is the word after the time when it is anything but `local` (`Z`,
    `UTC`, `+02:00`, ...): only the machine's local clock can be read."""
    lines = page.split("\n")
    found = _refresh_line(lines, lambda line: line, lambda line: re.sub(r"^\s*(?:[-*]\s+)?", "", line))
    if found is None:
        # a `Refreshed:` label inside code is an example or a quote, not the page's refresh time
        found = _refresh_line(lines, lambda line: "" if CODED_LABEL.match(line) else _plain(line), _plain)
    if found is None:
        return None
    at, pattern = found
    match = pattern.match(_plain(lines[at]))  # the chosen line's marks never count against its time
    return (at + 1, match.group(1)) + _read_tail(match.group(1), match.group(2))


def _refresh_line(lines, labelled, dated):
    """(index, the pattern that matched) of the refresh line, or None. `labelled` and `dated` give the text of a line
    that is judged as a `Refreshed:` line and as a line under the heading."""
    for at, entry in enumerate(lines):
        if REFRESHED.match(labelled(entry)):
            return at, REFRESHED
    for at, entry in enumerate(lines):
        if REFRESH_HEADING.match(entry):
            for later in range(at + 1, len(lines)):
                if lines[later].startswith("## "):
                    break
                match = DATED.match(dated(lines[later]))
                if match and not _bad_date(match.group(1)):
                    return later, DATED
            break
    return None


def _local_minute(stamp, seconds=False):
    """The page's own clock for a commit time: the machine's local time, as "yyyy-mm-dd hh:mm" (with ":ss" when
    the page's time has seconds)."""
    return datetime.datetime.fromtimestamp(stamp).strftime("%Y-%m-%d %H:%M" + (":%S" if seconds else ""))


def _read_text(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return handle.read().replace("\r\n", "\n")
    except (OSError, UnicodeError):
        return None


def _decision_date(name, text):
    """The date a decision, go or grant file carries: its `date:` line, else the date its name starts with."""
    front, _ = _split_front(text or "")
    value = _keys(front).get("date", "")
    if _DATE.match(value) and not _bad_date(value):
        return value
    match = re.match(r"\d{4}-\d{2}-\d{2}", name)
    return match.group(0) if match and not _bad_date(match.group(0)) else None


def board_faults(project):
    """[(file, line, message, owner, level)]: one per stale record, level "STALE" or "WARN". Every fault stands before
    every warning, so the cap, which cuts from the end, takes a warning first: the page and the asks give the faults
    and come first, the log only warns. Every record is read from the project's own files."""
    board = board_folder(project)
    base = os.path.join(project, *board.split("/"))
    out = []
    if not os.path.isdir(base):
        return out
    # the CEO's page against the newest decision, go or grant
    page_rel = "%s/%s" % (board, PAGE_NAME)
    if not os.path.isfile(os.path.join(project, *page_rel.split("/"))) and os.path.isfile(
            os.path.join(project, PAGE_NAME)):
        page_rel = PAGE_NAME  # the front page left at the root, as --caps reads it
    page = _read_text(os.path.join(project, *page_rel.split("/")))
    dated = []  # (date, name) of every decision, go or grant
    folder = os.path.join(base, "decisions")
    try:
        names = sorted(n for n in os.listdir(folder) if n.endswith(".md") and os.path.isfile(os.path.join(folder, n)))
    except OSError:
        names = []
    for name in names:
        date = _decision_date(name, _read_text(os.path.join(folder, name)))
        if date:
            dated.append((date, name))
    if page is not None and dated:
        newest = max(dated)
        refreshed = _refresh_of(page)
        if refreshed is None:
            out.append((page_rel, 1, 'no "Refreshed: <yyyy-mm-dd> <hh:mm>" line (or dated line under "## Refresh '
                                     'time"), so it cannot be told whether it is current', OWNER_CTO, "STALE"))
        else:
            at, day, clock, zone, unreadable = refreshed
            shown = day + (" " + clock if clock else "")
            culprit = None
            if unreadable:
                out.append((page_rel, at, unreadable, OWNER_CTO, "STALE"))
            elif zone:
                # a tab or more spaces before the word is shown as one space
                written = shown + (" " + zone.strip() if zone[:1].isspace() else zone)
                out.append((page_rel, at, 'the refresh time "%s" %s; write local time (yyyy-mm-dd hh:mm, or '
                                          'hh:mm:ss, with nothing after it or "local")' % (written, _not_local(zone)),
                            OWNER_CTO, "STALE"))
            elif day < newest[0]:
                culprit = newest
            elif day == newest[0]:
                # the page's day: every decision dated that day, by its latest git stamp, against the page's own
                # refresh time (a later commit of the page is no refresh); a page with no time is dated by git
                page_at = None if clock else _stamp(project, page_rel)
                latest = None
                for date, name in dated:
                    if date != day:
                        continue
                    stamp = _stamp(project, "%s/decisions/%s" % (board, name))
                    if stamp is None:
                        continue
                    late = (_local_minute(stamp, len(clock) > 5) > shown) if clock \
                        else (page_at is not None and stamp > page_at)
                    if late and (latest is None or stamp > latest[0]):
                        latest = (stamp, date, name)
                if latest:
                    culprit = (latest[1], latest[2])
            if culprit:
                out.append((page_rel, at, "refreshed %s, older than %s/decisions/%s (dated %s), a decision, go or "
                                          "grant newer than it" % (shown, board, culprit[1], culprit[0]), OWNER_CTO,
                            "STALE"))
    if atrio_asks is not None:
        try:
            out += [fault + (OWNER_CTO, "STALE") for fault in atrio_asks.check_faults(project)]
        except Exception as exc:  # noqa: BLE001 - the asks never stop the board's check
            out.append((board + "/decisions/asks", 1, "the asks could not be checked (%s)" % type(exc).__name__,
                        OWNER_CTO, "WARN"))
    if atrio_log is not None:  # the log of decisions warns and never stops
        try:
            out += [(rel, 1, message, OWNER_CTO, "WARN") for rel, message in atrio_log.check_faults(project)]
        except Exception as exc:  # noqa: BLE001
            out.append((board + "/decisions/log", 1, "the log could not be checked (%s)" % type(exc).__name__,
                        OWNER_CTO, "WARN"))
    return out


def board_lines(project):
    """The `STALE` lines of --board, then its `WARN` lines, owner last in each, as printed; the count of faults and
    the count of warnings."""
    faults = board_faults(project)
    lines = ["%s  %s:%d: %s (%s)" % (level, f, at, message, owner)
             for f, at, message, owner, level in faults[:MAX_STALE_SHOWN]]
    if len(faults) > MAX_STALE_SHOWN:
        lines.append("%s  and %d more" % (faults[MAX_STALE_SHOWN][4], len(faults) - MAX_STALE_SHOWN))
    return lines, sum(1 for fault in faults if fault[4] == "STALE"), sum(1 for fault in faults if fault[4] == "WARN")


def _say_asks(project):
    """The line `asks  <the reminder>` where the asks' folder exists. In UTF-8, as the gauge reads it. Nothing where
    the program is absent, and a failure of it is silence: it never fails the board check."""
    try:
        if atrio_asks is None or not atrio_asks.has_asks(project):
            return
        line = "asks  " + atrio_asks.reminder(project)
        raw = getattr(sys.stdout, "buffer", None)
        if raw is None:
            _say(line)
            return
        sys.stdout.flush()
        raw.write((line + os.linesep).encode("utf-8", "backslashreplace"))
        raw.flush()
    except Exception:  # noqa: BLE001
        pass


def run_board(project, _value=True):
    """--board: print the asks' line where there is one, one line per stale record, the warnings, a closing line. Exit 0 nothing is stale (a
    WARN line is not a fault), 1 a record is stale. A fault inside it is one line and exit 1, never a traceback."""
    try:
        lines, count, warned = board_lines(project)
    except Exception as exc:  # noqa: BLE001 - a record check must never stop a role's boot
        _say("FAIL  board records: could not be checked (%s)" % type(exc).__name__)
        return 1
    _say_asks(project)
    for entry in lines:
        _say(entry)
    extra = " (%d warning%s)" % (warned, "s"[:warned != 1]) if warned else ""
    if count:
        _say("FAIL  board records: %d stale%s" % (count, extra))
    else:
        _say("ok    board records: none stale" + extra)
    return 1 if count else 0


# A mode that prints its own lines and does not touch the hooks: flag name -> (the flag's argparse keywords,
# function(project, value) -> exit code). `value` is what the flag parsed to: True for a switch, the text for a flag
# that takes an argument (`--record`). A later mode is one function and one entry here.
SIDE_MODES = {"caps": ({"action": "store_true",
                        "help": "warn when a role's state file or the CEO's page is over its size cap; "
                                "always exit 0"},
                       run_caps),
              "record": ({"metavar": "FILE", "help": "check that one record holds its form (review record, consult, "
                                                     "request for a consult, decision, ask, request); exit 1 when it "
                                                     "does not"},
                         run_record),
              "board": ({"action": "store_true",
                         "help": "report the board's stale records and each one's owner: BOARD.md's refresh time "
                                 "against the newest decision, go or grant, the asks, and what the log of decisions "
                                 "finds (a warning); exit 1 when one is stale"},
                        run_board)}


def find_project(start):
    here = os.path.abspath(start)
    while True:
        if os.path.exists(os.path.join(here, ".git")):
            return here
        parent = os.path.dirname(here)
        if parent == here:
            return None
        here = parent


def main(argv):
    parser = argparse.ArgumentParser(description="Show what a project holds of the ATRIO guards. It writes nothing.")
    parser.add_argument("--project", help="the project root (default: the git root above the current folder)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--before-arming", action="store_true",
                      help="the gate before the hooks are written: no hook yet, and every probe line ok")
    mode.add_argument("--print-hooks", action="store_true", help="print the canonical hooks as JSON")
    for name, (keywords, _fn) in SIDE_MODES.items():
        mode.add_argument("--" + name, **keywords)
    try:
        args = parser.parse_args(argv)
    except SystemExit:
        return 2
    project = os.path.abspath(args.project) if args.project else find_project(os.getcwd())
    if not project or not os.path.isdir(project):
        sys.stderr.write("atrio_check: no project folder found\n")
        return 2
    for name, (_keywords, fn) in SIDE_MODES.items():
        value = getattr(args, name.replace("-", "_"))
        if value not in (None, False):
            return fn(project, value)
    if args.print_hooks:
        try:
            config = atrio_paths.load_config(os.path.join(project, ".claude", "atrio.json"))
        except atrio_paths.ConfigError as exc:
            sys.stderr.write("atrio_check: %s\n" % exc)
            return 2
        roles = sorted(config["write_allowlist"]) if isinstance(config.get("write_allowlist"), dict) else []
        print(json.dumps(canonical(project, roles), indent=2))
        return 0
    if merge is None:  # the check runs the probe through the merge tool's functions
        print("FAIL  merge tool beside the check: absent (the check cannot run the probe without it)")
        print(NOT_CHECKED)
        return 1
    scratch = tempfile.mkdtemp(prefix="atrio-check-")
    try:
        rep = check(project, scratch, before=args.before_arming)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    for line in rep.lines:
        _say(line)
    print(NOT_CHECKED)
    return 1 if rep.failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
