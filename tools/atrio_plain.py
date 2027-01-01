"""The plain session that builds a risky task beside the team: its copy, whether it was really plain, what is kept of
it, and the pair that a reader compares without knowing which version is whose (docs/consults/T-51.md).

    atrio_plain.py make  --repo DIR --base COMMIT --dir DIR --task T-7 --text FILE --design PAGE
                         --model M --effort E --autocompact N --cap N [--trace WORD] [--but FILE] [--leave-out FILE]
                         the copy, its settings and its prompt; prints the line that starts the session
    atrio_plain.py check --dir DIR [--follow]
                         PLAIN, LOOK (a person judges the lines shown) or NOT PLAIN (it does not count)
    atrio_plain.py keep  --dir DIR [--broken-off]
                         plain.patch: all that the session built, once, before anybody mends because of it
    atrio_plain.py pair  --dir DIR --team COMMIT --to DIR [--looked "what you decided on each line, and why"]
                         start, A and B with their diffs and the task; the key stays in --dir

It starts no session and ends none: the guard allows a start only as a command that it can read, so the Team Lead runs
the printed line. `check --follow` runs beside it in the background and ends with STOP at the first sign of paid use or
of something of ours; the Team Lead then ends the session. A `check` after the end looks for the same signs again.
Broken off by the plan's limit or a crash, the session goes on once: the same line with `--resume <session id>`, and
`Go on.` as its prompt. The log goes on in the same file; start `check --follow` again too, since the first one left.

--trace, --but and --leave-out may stand several times. The task's number, the design's name and each --trace are looked
for in every file's name and text; a hit is refused until the file is named with --but (it may stay) or --leave-out.

Limits, each until a run shows that it matters:
- Claude Code's log does not say which instruction files were loaded. The start line's --safe-mode loads none.
- A command is judged by the places it names. One that climbs there by `..` or `cd ~`, or through a program of its own,
  is not seen, and neither is a search pattern that climbs after its first wildcard or in braces; the settings'
  refusals hold for the file tools.
- PLAIN is no proof that no forbidden name ran. A stand-in answers such a name, also with `.exe`, where it is typed in a
  Bash or stands in a Bash script. Behind `env`, `timeout`, `nohup`, `command`, `exec`, `xargs` and `find -exec` it
  answers the name without `.exe` while the stand-ins' folder is first in the search path; when it is not, the real
  program runs. The check shows that for the first five, and not for `xargs` and `find -exec`. No other way past the
  stand-ins was tried in a test. What a live session's search path was seen to be stands in docs/harness-facts.md.
- What a .gitattributes leaves out of archives (`export-ignore`) is missing in the copy and in both versions, and what
  it fills in there (`export-subst`) tells the team's version by its commit.

Exit 0 done, or PLAIN; 1 refused; 2 a wrong command line; 3 NOT PLAIN or paid use; 4 LOOK. Standard library only.
"""
import argparse
import fnmatch
import io
import json
import math
import os
import random
import re
import shlex
import shutil
import stat
import sys
import tarfile
import tempfile
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_guard  # noqa: E402 - the one reader of the commands that this machine forbids
import atrio_paths  # noqa: E402

# What tells of the task's design or of our plans; both versions of the pair go without it too. `.claude/` stays: a
# project's tests may read it, and --safe-mode loads nothing of it.
LEFT_OUT = ("board", "docs/consults/T-*.md", "docs/proposals", "docs/architect-findings.md")
INSTRUCTIONS = ("claude.md", "claude.local.md", "agents.md")  # at any depth
PAID_KEYS = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX",
             "CLAUDE_CODE_USE_FOUNDRY")
# Never a bare interpreter name here: `Bash(python *)` refuses the interpreter by its full path as well. The first two
# plain sessions could not run one test because of that, and nobody saw it (ticket T-64). Those names get stand-ins.
# PowerShell goes because it reads no start-up file, so it would have neither the stand-ins nor the config folder.
REFUSED_TOOLS = ("Bash(claude)", "Bash(claude *)", "Bash(npx)", "Bash(npx *)", "PowerShell", "SendMessage",
                 "ListAgents", "Artifact", "ArtifactComments", "ArtifactData", "PushNotification", "RemoteTrigger",
                 "CronCreate", "SavePlugin")
GIT_FLAGS = ["-c", "core.autocrlf=false", "-c", "core.safecrlf=false", "-c", "core.longpaths=true", "-c",
             "core.hooksPath=" + os.devnull, "-c", "core.excludesFile=", "-c", "init.templateDir=",
             "-c", "commit.gpgsign=false", "-c", "core.quotePath=false"]
PLAIN, LOOK, NOT_PLAIN = "PLAIN", "LOOK", "NOT PLAIN"
EXIT = {PLAIN: 0, LOOK: 4, NOT_PLAIN: 3}
FILE_TOOLS = {"Read": "file_path", "Write": "file_path", "Edit": "file_path", "NotebookEdit": "notebook_path",
              "Glob": "path", "Grep": "path"}
WRITTEN = ("content", "new_string", "old_string", "new_source")  # what goes into a file is no reach for anything
SAID = ("apiKeySource", "skills", "slash_commands", "agents", "plugins", "mcp_servers")
STAND_IN = "this machine forbids the bare name. Use the full path that your task names."
POLL, QUIET, NO_START, SILENT = 2, 30, 300, 3600  # seconds, for --follow
ONE_TIME = 1_600_000_000  # every file of the pair gets this time: a mended file's own time would tell whose it is


class Refused(Exception):
    """The command does nothing more; its text says what, why and the way out."""


def git(args, cwd, data=None):
    p = atrio_paths.run_git(GIT_FLAGS + args, cwd=cwd, input=data, capture_output=True)
    if p.returncode:
        raise Refused("git %s failed: %s" % (args[0], p.stderr.decode("utf-8", "replace").strip()[-600:]))
    return p.stdout


def text_of(raw):
    return raw.decode("utf-8", "replace").strip()


def slash(path):
    return path.replace("\\", "/")


def inside(path, folder):
    path, folder = os.path.normcase(path), os.path.normcase(folder)
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def around(folder):
    """The folder that holds it, with its neighbours; itself where that is a root, which would be a whole drive."""
    up = os.path.dirname(folder)
    return folder if os.path.dirname(up) == up else up


def write(path, data):
    """Beside its place first, then moved there, so that nobody reads a half one."""
    with open(path + ".new", "wb") as f:
        f.write(data if isinstance(data, bytes) else data.encode("utf-8"))
    os.replace(path + ".new", path)


def write_json(path, value):
    write(path, json.dumps(value, indent=1) + "\n")


def read_json(folder, name, hint):
    path = os.path.join(folder, name)
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as exc:
        raise Refused("%s cannot be read (%s): %s" % (path, type(exc).__name__, hint)) from exc


def made_in(folder):
    return read_json(folder, "made.json", "--dir is the folder that `make` made")


# -- the copy --------------------------------------------------------------------------------------------------------


def left_out(name, more):
    """`more` are names as they stand: a file's own name may hold what reads like a pattern, as `app/[slug]/x` does."""
    name = name.lower()
    parts = name.split("/")
    return (parts[-1] in INSTRUCTIONS
            or any(fnmatch.fnmatchcase("/".join(parts[:len(p.split("/"))]), p.lower()) for p in LEFT_OUT)
            or any(name == p.lower() or name.startswith(p.lower() + "/") for p in more))


def project_files(repo, commit, more):
    """(the archive of the project at that commit, its files but for what is left out)."""
    box = tarfile.open(fileobj=io.BytesIO(git(["archive", "--format=tar", commit], repo)))
    return box, [m for m in box if not m.isdir() and not left_out(m.name, more)]


def lay(files, folder):
    box, members = files
    os.makedirs(folder, exist_ok=True)
    try:
        box.extractall(folder, members=members, filter="data")
    except tarfile.FilterError as exc:
        raise Refused("the project holds a link that leads out of it, which a copy cannot hold: %s" % exc) from exc


def fresh_git(folder):
    """The folder as a repository of its own, with one commit and no remote. Returns that commit."""
    git(["init", "-q", "-b", "main"], folder)
    for key, value in (("user.name", "builder"), ("user.email", "builder@example.invalid"), ("commit.gpgsign", "false"),
                       ("core.autocrlf", "false")):
        git(["config", key, value], folder)
    git(["add", "-A", "-f"], folder)  # -f: a file may be tracked though the project's .gitignore names it
    git(["commit", "-qm", "start"], folder)
    return text_of(git(["rev-parse", "HEAD"], folder))


def traces_of(words):
    """Any of the words as it stands, but not as the beginning of a longer number: T-7 is not in T-70."""
    return re.compile(b"|".join(rb"(?<![0-9A-Za-z])" + re.escape(w.encode("utf-8")) + rb"(?!\d)" for w in words))


def rule_path(path):
    """A folder as a permission rule of Claude Code names it from the root: //d/Work, //srv/work."""
    path = slash(path)
    return "//" + path[0].lower() + path[2:] if path[1:2] == ":" else "/" + path


def shell_path(path):
    """A folder as it stands in PATH of a Bash: there a drive is /d, since a colon parts the entries."""
    path = slash(path)
    return "/" + path[0].lower() + path[2:] if path[1:2] == ":" else path


def forbidden_forms():
    """What this machine forbids, as the guard reads it from the private profile (docs/atrio-guard.md)."""
    forms, why = atrio_guard.machine_forms(os.environ)
    if why:
        raise Refused("%s. Mend it: the copy must refuse what this machine forbids" % why)
    return forms


def bare_names(forms):
    return sorted({n for programs, script in forms if script is None for n in programs
                   if re.fullmatch(r"[a-z_][a-z0-9_.-]*", n)})


def main_checkout(repo):
    common = text_of(git(["rev-parse", "--path-format=absolute", "--git-common-dir"], repo))
    top = os.path.dirname(common) if os.path.basename(common) == ".git" else \
        text_of(git(["rev-parse", "--show-toplevel"], repo))
    return os.path.realpath(top)


def remote_name(repo):
    """`owner/name` of the address that origin has, or None."""
    p = atrio_paths.run_git(["config", "--get", "remote.origin.url"], cwd=repo, capture_output=True)
    parts = [x for x in re.split(r"[/:\\]", re.sub(r"\.git/?\Z", "", text_of(p.stdout))) if x]
    return "/".join(parts[-2:]).lower() if len(parts) >= 2 else None


def our_names(members):
    """The names of the project's own skills, commands and agents, which a plain session must not have."""
    found = set()
    for m in members:
        hit = re.fullmatch(r"(?:\.claude/)?skills/([^/]+)/SKILL\.md|\.claude/(?:agents|commands)/(?:.*/)?([^/]+)\.md",
                           m.name)
        if hit:
            found.add((hit.group(1) or hit.group(2)).lower())
    return sorted(found)


def refuse_traces(files, prompt, traces, but):
    if not prompt.strip():
        raise Refused("the text of the task is empty")
    if traces.search(prompt):
        raise Refused("the text of the task names `%s`: the session, and later the reader, would know where to look. "
                      "Take it out" % traces.search(prompt).group().decode("utf-8", "replace"))
    box, members = files
    named = []
    for m in members:
        inside = box.extractfile(m).read() if m.isfile() else m.linkname.encode("utf-8")
        held = m.name.encode("utf-8") + b"\n" + inside
        if traces.search(held):
            named.append(m.name)
    bad = [n for n in named if n not in but]
    if bad:
        raise Refused("these files name the task or its design:\n  %s\nLeave each out with --leave-out FILE. If one "
                      "tells no more than the task's own text, let it stay with --but FILE" % "\n  ".join(bad))
    return named


def check_place(folder, main):
    if inside(folder, os.path.dirname(main)):
        raise Refused("--dir must lie outside %s: a session there would be beside the project, and the guard refuses "
                      "its start" % os.path.dirname(main))
    if inside(folder, os.path.realpath(os.path.expanduser("~"))):
        raise Refused("--dir must lie outside the home folder, where the user's own configuration is")
    refuse_full(folder, "--dir")


def refuse_full(folder, what):
    if os.path.lexists(folder) and not (os.path.isdir(folder) and not os.listdir(folder)):
        raise Refused("%s: %s is there already and not empty. Name a new folder" % (what, folder))


def make(a):
    paid = [k for k in PAID_KEYS if os.environ.get(k)]
    if paid:
        raise Refused("%s is set here, and a session started here would be paid by it. Take it out of this shell first"
                      % ", ".join(paid))
    if not (math.isfinite(a.cap) and a.cap > 0):
        raise Refused("--cap is a number above zero: the technical stop of the session")
    main, folder = main_checkout(a.repo), os.path.realpath(a.dir)
    check_place(folder, main)
    base = text_of(git(["rev-parse", "--verify", a.base + "^{commit}"], a.repo))
    for page in a.design:
        held = atrio_paths.run_git(["cat-file", "-e", "%s:%s" % (base, page)], cwd=a.repo, capture_output=True)
        if held.returncode and not os.path.isfile(os.path.join(main, *page.split("/"))):
            raise Refused("--design %s: no such page at %s, nor in the main checkout. Name it as the ticket does, from "
                          "the project's root" % (page, base[:8]))
    words = [a.task] + [os.path.splitext(os.path.basename(p))[0] for p in a.design] + a.trace
    left = [slash(p).strip("/") for p in a.leave_out] + list(a.design)
    files = project_files(a.repo, base, left)
    with open(a.text, "rb") as f:
        prompt = f.read()
    named = refuse_traces(files, prompt, traces_of(words), [slash(p) for p in a.but])
    profile = atrio_paths.profile_path(os.environ)
    if profile is None:
        raise Refused("no home folder is known, so the user's configuration can't be kept from the session")
    stand_ins = bare_names(forbidden_forms())
    config = os.path.realpath(os.path.dirname(os.path.dirname(profile)))
    # the folder around it too, where the sister projects and the worktrees are; not when it holds the home folder: the
    # session's own temporary folder can lie there
    closed = [main if inside(os.path.realpath(os.path.expanduser("~")), around(main)) else around(main), config]

    work = os.path.join(folder, "work")
    lay(files, work)
    start = fresh_git(work)
    own = os.path.join(folder, "config")
    os.makedirs(own)
    write_stand_ins(folder, own, stand_ins)
    deny = ["%s(%s/**)" % (tool, rule_path(p)) for p in closed for tool in ("Read", "Edit")] + list(REFUSED_TOOLS)
    write_json(os.path.join(folder, "settings.json"), {"permissions": {"deny": deny}, "crossSessionInbound": "refuse",
                                                       "autoMemoryEnabled": False})
    write(os.path.join(folder, "prompt.md"), prompt)
    write_json(os.path.join(folder, "made.json"), {
        "task": a.task, "repo": main, "base": base, "start": start, "model": a.model, "words": words, "left": left,
        "closed": closed, "remote": remote_name(a.repo), "ours": our_names(files[1])})
    print("made %s from %s, %d files" % (work, base[:8], len(files[1])))
    print("files that name the task and stay, by --but: %s" % (", ".join(named) or "none"))
    print("stand-ins for what this machine forbids: %s" % (", ".join(stand_ins) or "none"))
    if stand_ins:
        print("  what they do not hold, and what the check does not see of it: --help, under Limits")
    print("\nStart it in the background:\n%s" % start_line(a, folder))
    print("\nBeside it, in the background too: atrio_plain.py check --follow --dir %s" % shlex.quote(slash(folder)))
    return 0


def write_stand_ins(folder, own, names):
    """env.sh, which the start line names in BASH_ENV, so that every command of the session reads it. It gives the
    command a configuration folder of its own: an installer that is tried out never touches the live one, while the
    session keeps the real one, where its login is. And it puts a stand-in before each bare name that is forbidden here.
    Two ways: a function for what is typed in a Bash, which holds also if Claude Code should set PATH anew after
    this file, and the folder for another shell or program, which reads PATH but knows no function."""
    place = os.path.join(folder, "bin")
    os.makedirs(place)
    say = "echo '%s: " + STAND_IN + "' >&2"
    lines = ["export CLAUDE_CONFIG_DIR=%s" % shlex.quote(slash(own)),
             'export PATH=%s:"$PATH"' % shlex.quote(shell_path(place))]
    for name in names:
        path = os.path.join(place, name)
        write(path, "#!/bin/sh\n%s\nexit 126\n" % (say % name))
        os.chmod(path, 0o755)
        for typed in (name, name + ".exe"):
            lines.append("%s() { %s; return 126; }\nexport -f %s" % (typed, say % typed, typed))
    write(os.path.join(folder, "env.sh"), "\n".join(lines) + "\n")


def start_line(a, folder):
    q = shlex.quote
    return ("cd %s && BASH_ENV=%s DISABLE_AUTOUPDATER=1 CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 "
            "ENABLE_CLAUDEAI_MCP_SERVERS=false claude -p --safe-mode --setting-sources local "
            "--settings ../settings.json --strict-mcp-config --model %s --effort %s --autocompact %s "
            "--permission-mode bypassPermissions --max-budget-usd %g "
            "--output-format stream-json --verbose < ../prompt.md >> ../stream.jsonl "
            "2>> ../stderr.txt" % (q(slash(os.path.join(folder, "work"))), q(slash(os.path.join(folder, "env.sh"))),
                                   q(a.model), q(a.effort), q(a.autocompact), a.cap))


# -- what the session did --------------------------------------------------------------------------------------------


def flat(text):
    """Lower case, every run of slashes as one: a folder is written in many ways."""
    return re.sub(r"[\\/]+", "/", text).lower()


def spellings(folder, climbs=True):
    """A pattern for the folder as a command may name it; climbs=False: not where the command goes up from it again."""
    path = flat(folder).rstrip("/")
    ways = [path]
    if path[1:2] == ":":
        ways.append("/" + path[0] + path[2:])
    home = flat(os.path.realpath(os.path.expanduser("~"))).rstrip("/")
    if path.startswith(home + "/"):
        ways += [h + path[len(home):] for h in ("~", "$home", "${home}", "$userprofile", "${userprofile}",
                                                "%userprofile%", "$env:userprofile")]
    return re.compile(r"(?<!\w)(?:%s)(?![\w-])%s" % ("|".join(map(re.escape, ways)), "" if climbs else r"(?!/\.\.)"))


def words_of(content):
    """What an answer says: a text, or a list of blocks that hold texts."""
    if isinstance(content, str):
        return content
    return " ".join(str(b.get("text", "")) for b in content if isinstance(b, dict)) if isinstance(content, list) else ""


def strings(value):
    if isinstance(value, str):
        return [value]
    return [s for v in (value.values() if isinstance(value, dict) else value if isinstance(value, list) else ())
            for s in strings(v)]


class Judge:
    """Reads the log line by line. `sure` makes it NOT PLAIN, `look` is for a person, `paid` stops the session.
    A call is judged when its answer comes, since a refused one reached nothing."""

    def __init__(self, folder, made):
        self.made, self.folder = made, os.path.realpath(folder)
        self.work = os.path.join(self.folder, "work")
        self.sure, self.look, self.paid, self.held_back = [], [], [], []
        self.first, self.last, self.calls, self.refused, self.lines = None, None, 0, set(), 0
        self.open, self.forms = {}, forbidden_forms()
        self.allowed = [self.work, os.path.join(self.folder, "config")]
        self.near = [self.folder]

    def ours(self, name):
        name = str(name).lower()
        return "atrio" in name or "roleopt" in name or name.split(":")[-1] in self.made["ours"]

    def feed(self, raw):
        self.lines += 1
        try:
            e = json.loads(raw)
        except ValueError:
            e = None
        if not isinstance(e, dict):
            self.look.append("line %d of the log can't be read" % self.lines)
            return
        kind, sub = e.get("type"), e.get("subtype")
        if kind == "system" and sub == "init":
            self.begin(e)
        elif kind == "system" and sub == "permission_denied":
            self.refused.add(e.get("tool_use_id"))
        elif kind == "result":
            self.last = e
        elif kind == "rate_limit_event":
            paid = (e.get("rate_limit_info") or {}).get("isUsingOverage")
            if paid:
                self.paid.append("the plan's limit is passed and the use goes on, paid (line %d)" % self.lines)
            elif paid is None:
                self.look.append("line %d, on the plan's limit, does not say `isUsingOverage`" % self.lines)
        elif kind in ("assistant", "user"):
            parts = (e.get("message") or {}).get("content")
            for part in parts if isinstance(parts, list) else ():
                if isinstance(part, dict) and part.get("type") == "tool_use":
                    self.calls += 1
                    self.open[part.get("id")] = part
                elif isinstance(part, dict) and part.get("type") == "tool_result":
                    self.answered(part)

    def begin(self, e):
        self.first, self.last = self.first or e, None
        for key in SAID:
            if key not in e:
                self.look.append("the start does not say `%s`: this version of Claude Code writes another log" % key)
        if e.get("apiKeySource", "none") != "none":
            self.paid.append("the session runs on a key, not on the plan's login (%s)" % e["apiKeySource"])
        for key in ("skills", "slash_commands", "agents"):
            self.sure += ["it started with our `%s` (%s)" % (n, key) for n in e.get(key) or () if self.ours(n)]
        # Claude Code loads plugins of its own under --safe-mode too (2.1.354: seven). Only those pass.
        self.sure += ["it started with the plugin %s" % json.dumps(p) for p in e.get("plugins") or () if not (
            isinstance(p, dict) and p.get("path") == "builtin" and str(p.get("source", "")).endswith("@builtin"))]
        self.sure += ["it started with the server %s" % json.dumps(s) for s in e.get("mcp_servers") or ()]
        if e.get("memory_paths"):
            self.sure.append("it started with memory or instruction files: %s" % json.dumps(e["memory_paths"]))
        if os.path.normcase(os.path.realpath(str(e.get("cwd")))) != os.path.normcase(self.work):
            self.sure.append("it started in %s and not in the copy" % e.get("cwd"))
        if str(e.get("model")).split("[")[0] != self.made["model"].split("[")[0]:
            self.look.append("it ran on the model %s, and %s was asked for" % (e.get("model"), self.made["model"]))
        scratch = e.get("scratchpad_path")
        if isinstance(scratch, str) and os.path.isabs(scratch):
            scratch = os.path.realpath(scratch)
            self.allowed.append(scratch)
            self.near.append(os.path.dirname(os.path.dirname(scratch)))  # where the other sessions have theirs

    def answered(self, part):
        call = self.open.pop(part.get("tool_use_id"), None)
        if call is None:
            return
        said = words_of(part.get("content"))
        error = bool(part.get("is_error"))
        # a refused command has a line of its own in the log, a refused file only these words (2.1.354)
        if call.get("id") in self.refused or error and (
                said.startswith("Permission to use ") or "denied by your permission settings" in said):
            self.refused.add(call.get("id"))
            self.weigh(call, refused=True)
            return
        self.weigh(call, failed=error and call.get("name") in FILE_TOOLS, met=STAND_IN in said)
        if error and "atrio guard" in said.lower():
            self.look.append("the guard's words in an answer, so a hook of ours may have run: %s" % cut(said))

    def weigh(self, call, refused=False, failed=False, met=False):
        name, given = str(call.get("name")), call.get("input") if isinstance(call.get("input"), dict) else {}
        sure, look = [], []
        shown = "%s: %s" % (name, cut(" | ".join(strings(given))))
        if name == "Skill" and self.ours(given.get("skill")):
            sure.append("it called a skill of ours. " + shown)
        place, rest = FILE_TOOLS.get(name), given
        if place:
            rest = {k: v for k, v in given.items() if k != place and k not in WRITTEN}
            paths = [given[place]] if isinstance(given.get(place), str) else []
            if name == "Glob" and isinstance(given.get("pattern"), str):
                paths.append(os.path.join(*paths, re.split(r"[*?\[{]", given["pattern"])[0]))
            for path in paths:
                where = self.where(path)
                if where:
                    (sure if where == "ours" else look).append("it opened a file outside. %s: %s" % (name, path))
        found = self.names_outside(" ".join(strings(rest)))
        if found:
            look.append("it names a place outside, `%s`. %s" % (found, shown))
        if name == "Bash" and isinstance(given.get("command"), str) and self.forbidden(given["command"]):
            if met:
                self.held_back.append("it met a stand-in. " + shown)
            else:
                look.append("it ran what this machine forbids, past the stand-ins. " + shown)
        if refused and (name not in FILE_TOOLS or not sure + look or "/tool-results/" in slash(shown)):
            # kept from its work, or from a large answer of its own, which Claude Code saves in the closed folder
            self.look.append("refused: " + shown)
        elif refused or failed:  # a file tool that was refused, or ends in an error, opened nothing
            self.held_back += ["refused: " + shown] if refused else sure + look
        else:
            self.sure += sure
            self.look += look

    def forbidden(self, command):
        try:
            atrio_guard.refuse_machine_forms(command, "Bash", (self.forms, None))
        except atrio_guard.Refuse:
            return True
        return False

    def where(self, path):
        """None for a file it may open, "ours" for one in a place that is closed to it, "outside" for any other."""
        path = os.path.expanduser(atrio_paths.from_git_bash(slash(path)))
        path = os.path.realpath(os.path.join(self.work, path))
        if any(inside(path, p) for p in self.allowed):
            return None
        if any(inside(path, p) for p in self.made["closed"]):
            return "ours"
        if any(inside(path, p) for p in self.near) or not inside(path, os.path.realpath(tempfile.gettempdir())):
            return "outside"
        return None

    def names_outside(self, text):
        """The place with the words around it, since a long command is shown cut; None when there is none."""
        text = flat(text)
        for folder in self.allowed:
            text = spellings(folder, climbs=False).sub(" ", text)
        places = [spellings(p) for p in self.made["closed"] + self.near]
        if self.made.get("remote"):
            places.append(re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(self.made["remote"])))
        hit = next(filter(None, (p.search(text) for p in places)), None)
        return hit and " ".join(text[max(0, hit.start() - 40):hit.end() + 40].split())

    def stop(self):
        return bool(self.sure or self.paid)

    def end(self):
        """No more lines come: a call without an answer counts as done."""
        for call in self.open.values():
            self.weigh(call, refused=call.get("id") in self.refused)
        self.open = {}
        if self.first is None:
            raise Refused("%sthe log holds no start: the session did not start, see %s" % (
                "PAID USE, end the session now if it runs: %s. " % "; ".join(self.paid) if self.paid else "",
                os.path.join(self.folder, "stderr.txt")))

    def answer(self):
        return NOT_PLAIN if self.sure else LOOK if self.look else PLAIN

    def finished(self):
        return bool(self.last) and self.last.get("subtype") == "success" and not self.last.get("is_error")


def cut(text, most=300):
    text = " ".join(text.split())
    return text if len(text) <= most else text[:most] + " ..."


class Tail:
    """The whole new lines of a log that is being written."""

    def __init__(self, folder):
        self.path, self.at, self.rest = os.path.join(folder, "stream.jsonl"), 0, b""

    def new(self):
        try:
            with open(self.path, "rb") as f:
                f.seek(self.at)
                data = f.read()
        except FileNotFoundError:
            return []
        self.at += len(data)
        *lines, self.rest = (self.rest + data).split(b"\n")
        return [x for x in lines if x.strip()]


def judge_log(folder, made):
    judge, tail = Judge(folder, made), Tail(folder)
    for line in tail.new():
        judge.feed(line)
    judge.end()
    return judge


def follow(folder, made):
    """Until the first sign that the session must be stopped, or until it has ended and nothing more comes."""
    judge, tail = Judge(folder, made), Tail(folder)
    heard = time.monotonic()
    while not judge.stop():
        lines = tail.new()
        for line in lines:
            judge.feed(line)
            if judge.stop():
                break
        quiet = time.monotonic() - heard
        if lines:
            heard = time.monotonic()
        elif judge.first is None and quiet > NO_START or judge.last and quiet > QUIET:
            break
        elif quiet > SILENT:
            judge.look.append("nothing new in the log for %d minutes: see whether the session still runs"
                              % (SILENT // 60))
            break
        time.sleep(POLL)
    if judge.stop():
        print("STOP: end the session now.")
        judge.open = {}  # what has no answer yet is judged by the check after the end
    judge.end()
    return judge


def report(judge):
    first, last = judge.first, judge.last
    for key in ("claude_code_version", "model", "permissionMode", "apiKeySource"):
        print("%s: %s" % (key, first.get(key)))
    print("tool calls: %d, refused: %d" % (judge.calls, len(judge.refused)))
    for title, lines in (("PAID USE, stop the session", judge.paid), ("not plain", judge.sure),
                         ("for a person to judge", judge.look), ("tried outside, and nothing was reached",
                                                                 judge.held_back)):
        if lines:
            print("%s:\n  %s" % (title, "\n  ".join(lines)))
    if last is None:
        print("no end yet: it still runs, or was broken off")
    else:
        print("ended: %s, %.1f minutes, %s turns%s" % (
            last.get("subtype"), (last.get("duration_ms") or 0) / 60000, last.get("num_turns"),
            "" if judge.finished() else ", not finished"))
    print(judge.answer())


def check(a):
    made = made_in(a.dir)
    judge = (follow if a.follow else judge_log)(a.dir, made)
    if judge.paid and not a.follow:
        print("STOP: if the session still runs, end it now.")
    report(judge)
    return EXIT[NOT_PLAIN] if judge.stop() else EXIT[judge.answer()]


# -- what is kept, and the pair --------------------------------------------------------------------------------------


def keep(a):
    made, out = made_in(a.dir), os.path.join(a.dir, "plain.patch")
    if os.path.lexists(out):
        raise Refused("%s is there already: it is kept once, before anybody mends because of the other version" % out)
    if judge_log(a.dir, made).last is None and not a.broken_off:
        raise Refused("the log has no end: the session may still be building. If it was broken off and does not go on, "
                      "say so with --broken-off")
    work = os.path.join(a.dir, "work")
    git(["add", "-A"], work)
    inner = [line.split("\t", 1)[1] for line in text_of(git(["ls-files", "-s"], work)).split("\n")
             if line.startswith("160000 ")]
    if inner:
        # Without this git keeps the entry, and the way out that the message names leads back here.
        git(["rm", "-q", "-f", "--cached", "--"] + inner, work)
        raise Refused("the session made a repository of its own inside the copy, and a patch does not hold what is in "
                      "it: %s. Move its .git folder out of %s, the files stay, and run `keep` again"
                      % (", ".join(inner), work))
    diff = ["diff", "--cached", "--no-renames", made["start"]]
    patch = git(diff + ["--binary"], work)
    if not patch:
        raise Refused("the session changed nothing, so there is nothing to compare. Write that into the ticket")
    write_json(os.path.join(a.dir, "kept.json"), {"tree": text_of(git(["write-tree"], work))})
    write(out, patch)
    print("kept in %s: %s" % (out, text_of(git(diff + ["--shortstat"], work))))  # no names: the team still builds
    return 0


def _again(function, path, _exc):
    """Git's own files are read-only, and Windows removes none such."""
    os.chmod(path, stat.S_IRWXU)
    function(path)


def version(start, files, folder, words):
    """One version in a folder of its own: (its difference from the start, where it names the task or its design)."""
    lay(start, folder)
    begun = fresh_git(folder)
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if name != ".git":
            shutil.rmtree(path, onexc=_again) if os.path.isdir(path) and not os.path.islink(path) else os.remove(path)
    lay(files, folder)
    git(["add", "-A", "-f"], folder)
    diff = ["diff", "--cached", "--no-renames"]
    whole = git(diff + ["--binary", begun], folder)
    traces = traces_of(words)
    names = git(diff + ["--name-only", "--diff-filter=d", "-z", begun], folder).split(b"\0")
    told = ["%s: the file's name" % text_of(n) for n in names if traces.search(n)]
    told += named_lines(git(diff + ["--text", "--unified=0", begun], folder), traces)  # --text: binary files too
    shutil.rmtree(os.path.join(folder, ".git"), onexc=_again)
    return whole, told


def level(folder):
    """One time and one kind of rights for everything, the folders last: laying a file gives its folder a new time."""
    for top, _dirs, names in os.walk(folder, topdown=False):
        for name in names:
            path = os.path.join(top, name)
            if not os.path.islink(path):
                os.chmod(path, 0o755 if os.stat(path).st_mode & stat.S_IXUSR else 0o644)
                os.utime(path, (ONE_TIME, ONE_TIME))
        os.utime(top, (ONE_TIME, ONE_TIME))


def _lot():
    return random.SystemRandom().sample(["A", "B"], 2)


def named_lines(diff, traces):
    """`file: line` for each line that was added and names the task or its design."""
    found, name, head = [], "", True
    for line in diff.split(b"\n"):
        if line.startswith(b"diff --git "):
            head = True
        elif line.startswith(b"@@"):
            head = False
        elif head and line.startswith(b"+++ "):
            name = text_of(line[4:]).removeprefix("b/")
        elif line.startswith(b"+") and traces.search(line):
            found.append("%s: %s" % (name, cut(text_of(line[1:]))))
    return found


def pair(a):
    made, folder, to = made_in(a.dir), os.path.realpath(a.dir), os.path.realpath(a.to)
    kept = read_json(folder, "kept.json", "run `keep` first")
    if not os.path.isfile(os.path.join(folder, "plain.patch")):
        raise Refused("there is no plain.patch: run `keep` first")
    key = os.path.join(folder, "key.json")
    if os.path.lexists(key):
        raise Refused("%s is there: a pair is drawn already, and a second lot would mix them up. For a later head of "
                      "the team, move the old key away first" % key)
    if inside(to, around(folder)) or inside(to, made["repo"]):
        raise Refused("--to must lie outside %s and the project: the reader gets that folder, and must not find the "
                      "key from it" % around(folder))
    if traces_of(made["words"]).search(slash(to).encode("utf-8")):
        raise Refused("--to names the task or its design, and the reader sees the path. Name the folder otherwise")
    refuse_full(to, "--to")
    judge, looked = judge_log(folder, made), (a.looked or "").strip()
    if judge.sure:
        report(judge)
        raise Refused("this session does not count, whatever it built. Start a new one in a new folder")
    if (judge.look or judge.paid) and not looked:
        report(judge)
        raise Refused("decide on each line above first. Write what you decided and why into the ticket, and give it "
                      "here with --looked")
    repo, base = made["repo"], made["base"]
    head = text_of(git(["rev-parse", "--verify", a.team + "^{commit}"], repo))
    begun = atrio_paths.run_git(["merge-base", base, head], cwd=repo, capture_output=True)
    if text_of(begun.stdout) != base:
        raise Refused("the team's version does not begin at %s, where the plain session began" % base[:8])
    if text_of(git(["rev-list", "--merges", "--count", "%s..%s" % (base, head)], repo)) != "0":
        raise Refused("the team's branch holds a merge, so it holds the work of others too. Compare a head from before "
                      "the merge")
    left = made["left"]
    start = project_files(repo, base, left)
    versions = {"team": project_files(repo, head, left),
                "plain": project_files(os.path.join(folder, "work"), kept["tree"], left)}
    lot = dict(zip(("team", "plain"), _lot()))
    lay(start, os.path.join(to, "start"))
    told = []
    for who in sorted(lot, key=lot.get):
        diff, named = version(start, versions[who], os.path.join(to, lot[who]), made["words"])
        write(os.path.join(to, lot[who] + ".diff"), diff)
        if who == "team":
            told = named
    shutil.copyfile(os.path.join(folder, "prompt.md"), os.path.join(to, "prompt.md"))
    level(to)
    write_json(key, dict(lot, team_head=head, base=base, finished=judge.finished(),
                         answer=judge.answer(), looked=looked, names_the_task=told))
    print("the reader gets %s and nothing else; which is whose stands in %s, for afterwards" % (to, key))
    if not judge.finished():
        print("the plain session had not finished: say so when you compare")
    if told:
        print("these lines of the team's version name the task, and could tell a reader whose it is. Say in the result "
              "that they were there:\n  %s" % "\n  ".join(told))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="command", required=True)
    commands = {}
    for name, function in (("make", make), ("check", check), ("keep", keep), ("pair", pair)):
        commands[name] = q = s.add_parser(name)
        q.set_defaults(function=function)
        q.add_argument("--dir", required=True)
    for name in ("repo", "base", "task", "text", "model", "effort", "autocompact"):
        commands["make"].add_argument("--" + name, required=True)
    commands["make"].add_argument("--cap", required=True, type=float)
    commands["make"].add_argument("--design", required=True, action="append")
    for name in ("trace", "but", "leave-out"):
        commands["make"].add_argument("--" + name, action="append", default=[])
    commands["check"].add_argument("--follow", action="store_true")
    commands["keep"].add_argument("--broken-off", action="store_true")
    commands["pair"].add_argument("--team", required=True)
    commands["pair"].add_argument("--to", required=True)
    commands["pair"].add_argument("--looked")
    a = p.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        return a.function(a)
    except (Refused, OSError) as exc:
        print("refused: %s" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
