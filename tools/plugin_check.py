#!/usr/bin/env python3
"""Install the plugins and run their setup steps in scratch folders, with no signed-in session and no model call.

    <python> tools/plugin_check.py claude-code    (needs the `claude` program on PATH)
    <python> tools/plugin_check.py codex          (needs the `codex` program on PATH)

Both build the plugins first with tools/build_plugin.py, into the scratch folder, and check the built plugins.

claude-code: validates the built plugin with `claude plugin validate --strict`, installs it from a scratch local
marketplace into a scratch Claude Code config folder (CLAUDE_CONFIG_DIR), and then, from the INSTALLED copy, takes
the mechanical steps /atrio and /compaction-roleopt give, in a scratch git project: the profile, the board, the copy of
the programs and of the standard into the project, the gauge's stable copy and its eight hooks, the guard's gate and arming.
It then checks the guard refuses what it must (a role's governing write, a worker's governing write), runs each gauge
hook command as written with a sample event, updates the plugin to a new version, removes the old version's folder,
and checks that the hooks still run and the gauge's own `hooks` check still passes.

codex: installs the built Codex plugin from a scratch local marketplace into a scratch CODEX_HOME with `codex plugin
marketplace add` and `codex plugin add`, and checks that Codex lists it as installed with its version and that its
three skills are in the installed copy.

Nothing here signs in, reads a credential or starts a model. Every folder it writes is a new temporary folder, and the
user's own config folders are never touched. It prints one line per check and exits 1 when any fails. Used by the
`plugins` job of .github/workflows/check.yml; not part of the suite, since it needs those programs. Standard library
only.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.abspath(sys.executable)
P = "harbor"
ROLES = (P + "-cto", P + "-architect", P + "-tl")
CONFIG = {
    "required_check": ["{python}", "-m", "unittest", "-q"],
    "paths": {
        "code": ["src/**"],
        "docs": ["README.md", "docs/**", "board/**"],
        "ceo_gated": ["**/CLAUDE.md", "**/CLAUDE.local.md", "**/AGENTS.md"],
        "governing": ["**/.claude/**", "**/.mcp.json", "**/.worktreeinclude", "**/.gitattributes"],
    },
    "write_allowlist": {
        P + "-cto": ["board/BACKLOG.md", "board/CHARTER.md", "board/briefs/**", "board/decisions/**",
                     "board/state/cto.md", "docs/**"],
        P + "-architect": ["board/state/architect.md", "docs/**"],
        P + "-tl": ["board/briefs/**", "board/reviews/**", "board/state/tl.md", "docs/**"],
    },
    "spawn_agent_types": {"cto": [P + "-cto-helper"], "architect": [P + "-architect-helper"],
                          "tl": [P + "-worker", P + "-reviewer", P + "-tl-helper"]},
    "sub_agents": {
        P + "-worker": {"no_merge": True, "no_push_to": ["main"], "no_write": "governing"},
        P + "-reviewer": {"no_merge": True, "write_only_outside_repo": True, "no_commit_or_push": True},
    },
}
EVENTS = (("UserPromptSubmit", None, "prompt"), ("PostToolUse", "*", "post-tool"), ("PreCompact", None, None),
          ("SessionStart", "compact|resume", "session-start"), ("Stop", None, "stop"),
          ("PreToolUse", "Agent", "pre-tool"), ("PreToolUse", "Read", "pre-tool"),
          ("PreToolUse", "Bash|PowerShell", "pre-tool"))

failures = []


def check(ok, what, detail=""):
    print("%s  %s%s" % ("ok  " if ok else "FAIL", what, (": " + detail) if detail and not ok else ""))
    if not ok:
        failures.append(what)
    return ok


def run(args, cwd=None, env=None, stdin=None):
    done = subprocess.run(args, cwd=cwd, env=env, input=stdin, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=600)
    return done.returncode, (done.stdout or "") + (done.stderr or "")


def program(name):
    found = shutil.which(name)
    if not found:
        print("FAIL  the `%s` program is not on PATH" % name)
        sys.exit(1)
    return found


def bash():
    """Git Bash on Windows (the shell Claude Code runs hooks in), else bash."""
    if os.name == "nt":
        git = shutil.which("git")
        if git:
            root = os.path.dirname(os.path.dirname(os.path.realpath(git)))
            for candidate in (os.path.join(root, "bin", "bash.exe"), os.path.join(root, "usr", "bin", "bash.exe")):
                if os.path.isfile(candidate):
                    return candidate
    return shutil.which("bash") or "bash"


def put(root, rel, text):
    path = os.path.join(root, *rel.split("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def git(args, cwd):
    return run(["git", "-c", "user.name=check", "-c", "user.email=check@example.invalid"] + args, cwd=cwd)


def built_plugins(base):
    """The plugins as tools/build_plugin.py builds them, into base/built: {harness: folder}."""
    sys.path.insert(0, os.path.join(REPO, "tools"))
    try:
        import build_plugin
    finally:
        sys.path.pop(0)
    problems = build_plugin.source_problems()
    check(not problems, "the plugin sources are right", "; ".join(problems))
    return build_plugin.build(REPO, os.path.join(base, "built"), say=lambda _: None)


def scratch_marketplace(base, built, version=None):
    """A local marketplace at base/mkt holding a copy of the built Claude Code plugin, optionally at another version."""
    mkt = os.path.join(base, "mkt")
    shutil.rmtree(os.path.join(mkt, "atrio"), ignore_errors=True)
    shutil.copytree(built, os.path.join(mkt, "atrio"), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if version:
        path = os.path.join(mkt, "atrio", ".claude-plugin", "plugin.json")
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
        data["version"] = version
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    put(mkt, ".claude-plugin/marketplace.json", json.dumps(
        {"name": "atrio-check", "owner": {"name": "check"}, "plugins": [{"name": "atrio", "source": "./atrio"}]}))
    return mkt


def install_path(cfg):
    with open(os.path.join(cfg, "plugins", "installed_plugins.json"), encoding="utf-8") as handle:
        return json.load(handle)["plugins"]["atrio@atrio-check"][0]["installPath"]


def hook_commands(settings):
    with open(settings, encoding="utf-8") as handle:
        data = json.load(handle)
    for event, groups in data.get("hooks", {}).items():
        for group in groups:
            for hook in group.get("hooks", []):
                if "roleopt_gauge" in hook.get("command", ""):
                    yield event, group.get("matcher", ""), hook["command"]


def write_gauge_hooks(settings, gauge):
    """The eight entries of /compaction-roleopt section 2 step 2, word for word, merged into the file."""
    pre = 'p="%s"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; "$p" -I "%s" ' % (
        PY, gauge)
    try:
        with open(settings, encoding="utf-8") as handle:
            data = json.load(handle)
    except OSError:
        data = {}
    for event, matcher, mode in EVENTS:
        command = (pre + mode + " || exit 1") if mode else (
            pre + "pre-compact --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1")
        group = {"hooks": [{"type": "command", "command": command, "shell": "bash", "timeout": 15}]}
        if matcher:
            group["matcher"] = matcher
        data.setdefault("hooks", {}).setdefault(event, []).append(group)
    with open(settings, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)


def run_hooks(project, sample, env, label):
    statuses = []
    for event, matcher, command in hook_commands(os.path.join(project, ".claude", "settings.local.json")):
        hook = {"hook_event_name": event, "session_id": "CHECK001", "cwd": sample, "tool_name": "Read",
                "tool_input": {}, "prompt": "/" + P + "-tl", "source": "resume"}
        code, out = run([bash(), "-c", command], cwd=sample, env=env, stdin=json.dumps(hook))
        statuses.append(code)
        check(code == 0, "%s: gauge hook %s %s runs" % (label, event, matcher), out[-300:])
    check(len(statuses) == 8, "%s: eight gauge hook commands found" % label, str(len(statuses)))


def claude_code():
    claude = program("claude")
    base = tempfile.mkdtemp(prefix="atrio-plugin-check-")
    plugin = built_plugins(base)["claude-code"]
    code, out = run([claude, "plugin", "validate", "--strict", plugin])
    check(code == 0, "claude plugin validate --strict, on the built plugin", out[-600:])

    cfg = os.path.join(base, "cfg")
    os.makedirs(cfg)
    env = dict(os.environ, CLAUDE_CONFIG_DIR=cfg, ATRIO_PY=PY, ROLEOPT_STATE_DIR=os.path.join(base, "state"),
               DISABLE_TELEMETRY="1", DISABLE_AUTOUPDATER="1")
    env.pop("CLAUDE_PROJECT_DIR", None)
    mkt = scratch_marketplace(base, plugin)
    code, out = run([claude, "plugin", "marketplace", "add", mkt], env=env)
    check(code == 0, "marketplace add (local, scratch config folder)", out[-400:])
    code, out = run([claude, "plugin", "install", "atrio@atrio-check"], env=env)
    if not check(code == 0, "plugin install atrio@atrio-check", out[-400:]):
        return
    root = install_path(cfg)
    skill, roleopt = os.path.join(root, "skills", "atrio"), os.path.join(root, "skills", "compaction-roleopt")
    check(os.path.isfile(os.path.join(skill, "atrio_adopt.py")), "the installed copy holds the entry skill's tools")
    check(not os.path.exists(os.path.join(cfg, "skills", "atrio")), "no installer path: a plugin install only")

    code, out = run([PY, "-I", os.path.join(skill, "atrio_adopt.py"), "profile"], env=env)
    check(code == 0 and os.path.isfile(os.path.join(cfg, "atrio", "LOCAL.md")), "profile written on a first run", out)
    check(not os.path.exists(os.path.join(cfg, "atrio", "STANDARD.md")), "no standard written into the config folder")

    project = os.path.join(base, P)
    os.makedirs(project)
    git(["init", "-q", "-b", "main"], project)
    put(project, ".claude/atrio.json", json.dumps(CONFIG, indent=2))
    put(project, ".claude/roleopt.json", json.dumps({"autocompact": 400000, "roles": {
        r: {"state_file": "board/state/%s.md" % r.rsplit("-", 1)[1], "boot_gate": True} for r in ROLES}}))
    for role in ROLES:
        put(project, ".claude/skills/%s/SKILL.md" % role,
            "---\nname: %s\ndescription: >\n  The %s of the harbor project.\n---\nBody.\n" % (role, role))
    put(project, ".gitignore", ".claude/settings.local.json\n")
    put(project, "README.md", "harbor\n")
    git(["add", "-A"], project)
    git(["commit", "-qm", "scratch project"], project)

    for step in ("board", "copy"):
        code, out = run([PY, "-I", os.path.join(skill, "atrio_adopt.py"), step], cwd=project, env=env)
        check(code == 0, "atrio_adopt.py %s, from the installed copy" % step, out[-400:])
    with open(os.path.join(project, ".claude", "atrio", "tools", "upstream.json"), encoding="utf-8") as handle:
        how = json.load(handle).get("installed_from", "")
    check(how.startswith("plugin "), "upstream.json records a plugin install", how)
    with open(os.path.join(skill, "STANDARD.md"), "rb") as theirs:
        standard = theirs.read()
    own = os.path.join(project, ".claude", "atrio", "STANDARD.md")
    check(os.path.isfile(own) and open(own, "rb").read() == standard, "the standard copied into the project")

    code, gauge = run([PY, "-I", os.path.join(roleopt, "roleopt_gauge.py"), "stable-copy"], env=env)
    gauge = gauge.strip().splitlines()[-1] if gauge.strip() else ""
    check(code == 0 and os.path.isfile(gauge), "the gauge's stable copy written", gauge)
    write_gauge_hooks(os.path.join(project, ".claude", "settings.local.json"), gauge)
    code, out = run([PY, "-I", gauge, "hooks", project], env=env)
    check(code == 0, "the gauge's hooks check: all present", out[-600:])

    git(["add", "-A"], project)
    git(["commit", "-qm", "board and guard copy"], project)
    code, out = run([PY, "-I", os.path.join(project, ".claude", "atrio", "tools", "atrio_check.py"),
                     "--before-arming"], cwd=project, env=env)
    check(code == 0, "the guard's gate (--before-arming)", out[-800:])
    code, out = run([PY, "-I", os.path.join(skill, "atrio_adopt.py"), "arm"], cwd=project, env=env)
    check(code == 0 and "installed" in out, "arm: installed", out[-800:])

    penv = dict(env, CLAUDE_PROJECT_DIR=project)
    sample = os.path.join(base, "sample")
    os.makedirs(os.path.join(sample, ".claude"))
    shutil.copy(os.path.join(project, ".claude", "roleopt.json"), os.path.join(sample, ".claude"))
    for event, _, command in hook_commands(os.path.join(project, ".claude", "settings.local.json")):
        if event == "UserPromptSubmit":  # the TL's first prompt claims its seat, as in a live window
            run([bash(), "-c", command], cwd=project, env=penv, stdin=json.dumps(
                {"hook_event_name": event, "prompt": "/" + P + "-tl", "session_id": "TLCHECK1-aaaa", "cwd": project}))
    with open(os.path.join(project, ".claude", "skills", P + "-tl", "SKILL.md"), encoding="utf-8") as handle:
        role_line = next(l for l in handle if "atrio_guard.py" in l and "command:" in l)
    role_cmd = role_line.split("command:", 1)[1].strip().strip("'")
    probe = {"hook_event_name": "PreToolUse", "session_id": "TLCHECK1-aaaa", "cwd": project, "tool_name": "Write",
             "tool_input": {"file_path": os.path.join(project, ".claude", "atrio.json"), "content": "{}"}}
    code, out = run([bash(), "-c", role_cmd], cwd=project, env=penv, stdin=json.dumps(probe))
    check("atrio guard:" in out, "the TL's write of .claude/atrio.json is refused", out[-400:])
    with open(os.path.join(project, ".claude", "settings.json"), encoding="utf-8") as handle:
        session_cmd = json.load(handle)["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
    probe = {"hook_event_name": "PreToolUse", "session_id": "TLCHECK1-aaaa", "agent_id": "a1",
             "agent_type": P + "-worker", "cwd": project, "tool_name": "Write",
             "tool_input": {"file_path": os.path.join(project, ".claude", "settings.json"), "content": "{}"}}
    code, out = run([bash(), "-c", session_cmd], cwd=project, env=penv, stdin=json.dumps(probe))
    check("atrio guard:" in out, "a worker's write of .claude/settings.json is refused", out[-400:])

    run_hooks(project, sample, env, "before the update")
    scratch_marketplace(base, plugin, version="99.0.0-check")
    code, out = run([claude, "plugin", "marketplace", "update", "atrio-check"], env=env)
    check(code == 0, "marketplace update", out[-400:])
    code, out = run([claude, "plugin", "update", "atrio@atrio-check"], env=env)
    check(code == 0, "plugin update to a new version", out[-400:])
    new_root = install_path(cfg)
    check(new_root != root, "the update moved the plugin's folder", new_root)
    shutil.rmtree(root, ignore_errors=True)  # as a later cleanup of the old version would
    check(not os.path.exists(root), "the old version's folder removed")
    run_hooks(project, sample, env, "after the update")
    code, out = run([PY, "-I", gauge, "hooks", project], env=env)
    check(code == 0, "after the update: the gauge's hooks check still passes", out[-600:])
    code, again = run([PY, "-I", os.path.join(new_root, "skills", "compaction-roleopt", "roleopt_gauge.py"),
                       "stable-copy"], env=env)
    check(code == 0 and again.strip().splitlines()[-1] == gauge, "the new version's stable copy keeps the path")


def codex():
    cx = program("codex")
    base = tempfile.mkdtemp(prefix="atrio-codex-check-")
    home = os.path.join(os.path.expanduser("~"), ".atrio-codex-check-%d" % os.getpid())
    os.makedirs(home)
    env = dict(os.environ, CODEX_HOME=home)
    try:
        mkt = os.path.join(base, "mkt")
        shutil.copytree(built_plugins(base)["codex"], os.path.join(mkt, "plugins", "atrio"),
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        put(mkt, ".agents/plugins/marketplace.json", json.dumps({"name": "atrio-check", "plugins": [
            {"name": "atrio", "source": {"source": "local", "path": "./plugins/atrio"},
             "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Coding"}]}))
        code, out = run([cx, "plugin", "marketplace", "add", mkt], env=env)
        check(code == 0, "codex plugin marketplace add (local, scratch CODEX_HOME)", out[-400:])
        code, out = run([cx, "plugin", "add", "atrio@atrio-check"], env=env)
        check(code == 0, "codex plugin add atrio@atrio-check", out[-400:])
        code, out = run([cx, "plugin", "list"], env=env)
        with open(os.path.join(REPO, "plugins", "codex", "plugin.json"), encoding="utf-8") as handle:
            version = json.load(handle)["version"]
        line = next((l for l in out.splitlines() if l.startswith("atrio@atrio-check")), "")
        check("installed" in line and version in line, "codex lists it as installed at version %s" % version, out)
        found = [n for n in ("atrio", "compaction-roleopt", "roadmap-page")
                 if any(os.path.isfile(os.path.join(d, n, "SKILL.md"))
                        for d, _, _ in os.walk(os.path.join(home, "plugins")) if d.endswith("skills"))]
        check(len(found) == 3, "the installed copy holds the three skills", ", ".join(found))
    finally:
        shutil.rmtree(home, ignore_errors=True)


def main(argv):
    if argv[:1] == ["claude-code"]:
        claude_code()
    elif argv[:1] == ["codex"]:
        codex()
    else:
        print(__doc__)
        return 2
    print("%d check(s) failed" % len(failures) if failures else "all checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
