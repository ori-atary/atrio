"""The setup check: what a project holds of the guards, as one line each (briefs ceo-trio-20261211-2 and
atrio-20261214-1).

    python -I <copy>/atrio_check.py [--project DIR] [--before-arming | --print-hooks | --caps]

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

The modes that print their own lines and stand beside the hook checks sit in one table, `SIDE_MODES`: flag name ->
(the flag's argparse keywords, a function(project, value) returning the exit code). A later mode, one that takes an
argument too, is one function and one entry there.

It reads the project and writes nothing into it. It runs the guard script in a scratch folder, the way a hook would,
with the merge tool's probe (`merge.guard_probe_calls`, `merge.run_guard_call`). It never starts `claude` and never
uses the network. `docs/atrio-check.md` says what each line shows and what none of them claims.

Its words are only: present, absent, starts, answers as configured, refused the probe (and their opposites). It
runs the script itself: the harness is not in the loop, so no line says a hook fires. A pass is "installed" and
never "verified": a live observation in a session of the project does that.

Exit codes: 0 every check passed, 1 one or more failed, 2 usage error. (`--caps` exits 0 whatever it finds.)
"""
import argparse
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
COPY_DIR = ".claude/atrio/tools"  # where /atrio puts the copy in an adopting project
GUARD = "atrio_guard.py"
UNIT = ("atrio_guard.py", "atrio_paths.py", "merge.py", "atrio_check.py")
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


def _find_agent(agents, marks):
    """The name of the first sub_agents entry (sorted) that holds one of the `marks` fields; None when none does."""
    for name in sorted(agents):
        if isinstance(agents[name], dict) and any(mark in agents[name] for mark in marks):
            return name
    return None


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
    # a hook in any other skill or agent runs in a role window too, and can lock it
    others = []
    for folder, pattern in (("skills", "*/SKILL.md"), ("agents", "*.md")):
        base = os.path.join(claude, folder)
        for name in sorted(os.listdir(base)) if os.path.isdir(base) else []:
            path = os.path.join(base, name, "SKILL.md") if folder == "skills" else os.path.join(base, name)
            if folder == "skills" and name in roles or not os.path.isfile(path):
                continue
            front = _frontmatter(path)
            if front is not None and _has_hooks(front):
                others.append("%s/%s" % (folder, name))
    rep.add_flag("a hook in any other skill or agent under .claude/", not others, ABSENT, PRESENT,
                 "" if not others else NOT_CANON, extra=", ".join(others))
    disabled = [n for n in ("settings.json", "settings.local.json")
                if (_read_json(os.path.join(claude, n)) or {}).get("disableAllHooks") is True]
    rep.add_flag("disableAllHooks in the project's settings files", not disabled, ABSENT, PRESENT,
                 extra=", ".join(disabled))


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

    # -- the copy: the four files as one unit, beside the guard the canonical hook names
    rel = guard_rel(project)
    folder = rel.rsplit("/", 1)[0]
    for name in UNIT:
        rep.add_flag("%s", os.path.isfile(os.path.join(project, *folder.split("/"), name)), PRESENT, ABSENT,
                     names=(folder + "/" + name,))
    _hook_lines(rep, project, rel, roles, before)

    # -- the probe: the guard script is run in a scratch folder, as a hook runs it
    agents = config.get("sub_agents") if config and isinstance(config.get("sub_agents"), dict) else {}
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
        worker, reviewer = _find_agent(agents, WORKER_MARK), _find_agent(agents, REVIEWER_MARK)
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
        ignored = subprocess.run(["git", "check-ignore", "-q", ".claude/atrio/seats/probe.json"], cwd=project,
                                 env=merge._env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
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
        entry = agents.get(_find_agent(agents, REVIEWER_MARK))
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

# The caps the standard fixes, and no other: a role's state file, "at most about 150 lines" (STANDARD section 8,
# the hand-over, step 3); the CEO's page, "about 60 lines" (section 13, rule 6). Section 13 rule 7 says a project
# holds a cap by a check at each role's boot. The standard numbers nothing else: a role skill's size (section 11)
# and `/atrio`'s own "about 80 lines" are not in it as a cap of a project file, so they are not checked.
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
    targets.append(("%s/%s" % (board, PAGE_NAME), os.path.join(base, PAGE_NAME), PAGE_CAP))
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


# A mode that prints its own lines and does not touch the hooks: flag name -> (the flag's argparse keywords,
# function(project, value) -> exit code). `value` is what the flag parsed to: True for a switch, the text for a flag
# that takes an argument. A later `--record <file>` is one function and one entry here.
SIDE_MODES = {"caps": ({"action": "store_true",
                        "help": "warn when a role's state file or the CEO's page is over its size cap; always exit 0"},
                       run_caps)}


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
