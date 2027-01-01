"""A project with roles of its own comes to 2.10 (ticket T-42; design docs/consults/T-42.md).

    python -I <this skill's folder>/atrio_bring.py start --branch NAME [--project DIR]
    python -I <this skill's folder>/atrio_bring.py in    [--project DIR]
    python -I <this skill's folder>/atrio_bring.py back  [--project DIR]

The new state is built and checked in a git working copy of its own, beside the project, on the branch `atrio-move`.
This program does what must not go wrong; the window sorts with the CEO what no program can judge.

  start  changes no file of the project. It goes on only for a project "with roles of its own" (`atrio_adopt.py
         drift`), clean, on the branch NAME that ATRIO will work on, with no move open. It saves what git does not hold
         under `.claude/` in `atrio/moves/<project>-<date>/` of the config folder, makes the working copy, and writes
         `move.json` there: one entry for each old page, each hook line of the settings files and each other settings
         file that git does not hold, all without an answer. The window writes each answer: "goes", "stays", or
         "stays, no gauge" for a page or a hook that the CEO has opened and found to be no gauge. A role page always
         goes. A settings file gets "looked through, no secret", which is the CEO's word before it may be committed.
  in     takes the working copy's one commit into the project (`merge --ff-only`), removes the old pages that git does
         not hold, and replaces `.claude/settings.local.json` whole, in this order: the old gauge goes before ATRIO's
         comes. It stops, with nothing changed, at anything that does not fit.
  back   gives the old state again, before use and after: the local settings, one commit that undoes the move, the
         saved files, and our seat files go. Under `.claude/` the old state wins; a board that was used stays whole,
         and so does a new page of docs that was changed, or a `BOARD.md` at the root that was used. It names each
         file whose later change goes, and each text that it kept aside and did not put back, such as what a clean
         filter hides from git.

A `STOP` line with no `NOTE` under it changed no file of the project.

Broken off, `in` or `back` finishes when the same line is run again, also where git stopped in the middle of writing: a
path that holds what the move writes or what was there is put right first. A path that holds anything else stops the
command, and is named. git's `index.lock` is never removed here: a git that still runs may own it.

`in` and `back` are typed in a terminal with every session of the project closed: a session with half the state would
refuse its own calls. No value of a settings file, of a hook or of a page is printed: names, numbers and places only.

Exit codes: 0 done, 1 stopped, 2 usage error. Standard library only.
"""
import argparse
import collections
import contextlib
import datetime
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.realpath(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import atrio_adopt as ad  # noqa: E402

Stop = ad.Stop
MOVE_BRANCH = "atrio-move"
LOCAL = ".claude/settings.local.json"
SEATS = ".claude/atrio/seats"
GAUGE = os.path.join(os.path.dirname(HERE), "compaction-roleopt", "roleopt_gauge.py")
ANSWERS = ("goes", "stays", "stays, no gauge")
LOOKED = "looked through, no secret"  # the one answer of a settings file that git did not hold
TRACKABLE = (".claude/settings.json", ".claude/atrio.json", ".claude/roleopt.json")
PROGRAMS = (".py", ".sh", ".ps1", ".js", ".cjs", ".mjs", ".ts", ".bat", ".cmd")
SETTINGS = (".claude/settings.json", LOCAL, ".claude/atrio.json", ".claude/roleopt.json")
# the programs of ATRIO that a project may have compiled, from before they stopped doing so
COMPILED = tuple(name[:-3] for name in ad.UNIT if name != "merge.py") + (
    "roleopt_gauge", "atrio_adopt", "atrio_bring", "atrio_startload")
UNDO_MESSAGE = "Take back the move to ATRIO 2.10"


# ------------------------------------------------------------------------------------------------ files and git

def _git(where, *args, data=None):
    done = ad._paths().run_git(list(args), cwd=where, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode:
        name = next(arg for arg in args if arg[0] != "-" and arg.replace("-", "").isalpha())  # behind the options
        raise Stop("git %s failed in %s: %s" % (name, where, done.stderr.decode("utf-8", "replace").strip()[:600]))
    return done.stdout


def _line(where, *args):
    return _git(where, *args).decode("utf-8", "replace").strip()


def _holds(where, *args):
    """git's answer to a question that it gives by its exit code."""
    return ad._paths().run_git(list(args), cwd=where, stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode == 0


def _tree(where, commit):
    """{path: (mode, object id)} of a commit."""
    found = {}
    for entry in _git(where, "ls-tree", "-r", "-z", "--full-tree", commit).split(b"\0"):
        meta, _, raw = entry.partition(b"\t")
        if raw:
            mode, _kind, sha = meta.decode("ascii").split()
            found[raw.decode("utf-8", "surrogateescape")] = (mode, sha)
    return found


def _listed(rels):
    """Paths as git reads them from its input."""
    return b"".join(rel.encode("utf-8", "surrogateescape") + b"\0" for rel in rels)


def _at(root, rel):
    return os.path.join(root, *rel.split("/"))


def _read(path):
    """The file's bytes, or None where there is no file."""
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except (FileNotFoundError, NotADirectoryError):
        return None


def _write(path, data, secret=False):
    """`secret`: a new file is its owner's alone, since a settings file or a saved file may hold secrets."""
    ad._unit("atrio_asks")._write(path, data, secret=secret)


def _sha(data):
    return None if data is None else hashlib.sha256(data).hexdigest()


def _dirty(project):
    """The paths that git calls changed or new."""
    listed = _git(project, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all")
    return [entry[3:].decode("utf-8", "surrogateescape") for entry in listed.split(b"\0") if entry]


def _tracked(project):
    """Stops where git cannot say: "nothing is held" would let every file be taken for one to remove."""
    return {name.decode("utf-8", "surrogateescape") for name in _git(project, "ls-files", "-z").split(b"\0") if name}


def _prune(project, rel, keep=1):
    """Take away the folders above `rel` that are empty now, up to the first `keep`: `.claude` itself stays."""
    parts = rel.split("/")[:-1]
    while len(parts) > keep:
        try:
            os.rmdir(os.path.join(project, *parts))
        except OSError:
            return
        parts.pop()


def _folders(rels):
    """Every folder above one of `rels`."""
    return {rel[:at] for rel in rels for at in range(len(rel)) if rel[at] == "/"}


def _in_the_way(project, rels, held):
    """The files that git does not hold and that a commit with `rels` would write over without a word: at such a path,
    at a folder above it, or in a folder where it puts a file."""
    found = set()
    for rel in rels:
        parts = rel.split("/")
        for depth in range(1, len(parts) + 1):
            path = "/".join(parts[:depth])
            if os.path.isfile(_at(project, path)):
                found.add(path)
        if rel not in held:
            for base, _folders, names in os.walk(_at(project, rel)):
                here = os.path.relpath(base, project).replace(os.sep, "/")
                found.update(here + "/" + name for name in names)
    return sorted(found - set(held))


def _changed(a, b):
    """The paths that differ between two trees."""
    return sorted(rel for rel in set(a) | set(b) if a.get(rel) != b.get(rel))


def _no_links(project, rels, held):
    """Stops at a link that git does not hold, at one of `rels` or at a folder above it: git replaces it, or writes
    through it, without a word. A folder that git holds files in is git's, linked or not."""
    known, found = set(held) | _folders(held), set()
    for rel in rels:
        parts = rel.split("/")
        for depth in range(1, len(parts) + 1):
            path = "/".join(parts[:depth])
            if _behind_a_link(project, path):  # the first that is: this one is the link
                if path not in known:
                    found.add(path)
                break
    if found:
        raise Stop("a link that git does not hold lies where the move writes: %s. Move each out of the project and "
                   "keep it, then run the same line again" % ", ".join(sorted(found)))


def _under_claude(project):
    """Every file under `.claude/`, but other working copies, compiled files and the seat files."""
    for base, folders, names in os.walk(os.path.join(project, ".claude")):
        here = os.path.relpath(base, project).replace(os.sep, "/")
        folders[:] = [f for f in folders if f not in ("worktrees", "__pycache__") and here + "/" + f != SEATS
                      and not os.path.exists(os.path.join(base, f, ".git"))]
        for name in names:
            yield here + "/" + name


# ------------------------------------------------------------------------------------------------- the move's record

def _moves():
    return os.path.join(ad.config_dir(), "atrio", "moves")


def _same_place(a, b):
    return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def open_move(project):
    """The record of this project's move that is not closed, or None."""
    found = []
    for name in sorted(os.listdir(_moves())) if os.path.isdir(_moves()) else []:
        folder = os.path.join(_moves(), name)
        state = ad._read_json(os.path.join(folder, "move.json"))
        if isinstance(state, dict) and state.get("state") != "closed" and _same_place(state["project"], project):
            found.append(dict(state, folder=folder))
        elif state is None and os.path.lexists(os.path.join(folder, "move.json")):
            raise Stop("%s cannot be read: mend it by hand" % os.path.join(folder, "move.json"))
    return max(found, key=lambda s: s["made"]) if found else None


def save(state):
    data = {key: value for key, value in state.items() if key != "folder"}
    _write(os.path.join(state["folder"], "move.json"), (json.dumps(data, indent=2) + "\n").encode("utf-8"))


def _saved_path(state, rel):
    return os.path.join(state["folder"], "files", *rel.split("/"))


def _keep_aside(state, rel, data):
    """Save a present file before it is written over; an earlier one of its name stays. Returns where it lies."""
    number = 1
    while os.path.lexists(os.path.join(state["folder"], "later", str(number), *rel.split("/"))):
        number += 1
    path = os.path.join(state["folder"], "later", str(number), *rel.split("/"))
    _write(path, data, secret=True)
    return path


def _save_file(state, rel):
    path = _at(state["project"], rel)
    data = _read(path)
    _write(_saved_path(state, rel), data, secret=True)
    state["saved"].append({"path": rel, "sha256": _sha(data), "mode": stat.S_IMODE(os.stat(path).st_mode)})


def _give_back(state, saved, data, now):
    """The saved file as it was, with its mode: a hook's script that may not run any more is a broken hook."""
    path = _at(state["project"], saved["path"])
    if now != data:
        _write(path, data, secret=True)
    os.chmod(path, saved["mode"])


# ------------------------------------------------------------------------------------------------------------ start

def _hook_hash(hook):
    return hashlib.sha256(json.dumps(hook["whole"], sort_keys=True).encode("utf-8")).hexdigest()


def _without_copy(project, copy, force="", branch="-d"):
    """The two commands that take the working copy away, from any folder."""
    here = 'git -C "%s"' % project
    return '%s worktree remove %s"%s", then %s branch %s %s' % (here, force, copy, here, branch, MOVE_BRANCH)


def _sorted_pages(project):
    """{page: the lines with `hooks:`, None where it cannot be read} of every page that needs an answer."""
    pages = {}
    own = set(ad.page_files(project))
    for rel in sorted(own | set(ad._files(project, ".claude/skills", "*/SKILL.md"))):
        text = ad._page_text(project, rel)
        lines = None if text is None else ad.hooks_word_lines(text)
        if rel in own or lines is None or lines:
            pages[rel] = lines
    return pages


def _entries(project):
    entries = []
    roles = set(ad.role_page_files(project) + ad.handover_pages(project))
    for rel, lines in _sorted_pages(project).items():
        entries.append({"kind": "page", "file": rel, "role": rel in roles, "hooks": lines,
                        "sha256": _sha(_read(_at(project, rel)))})
    hooks = ad.settings_hooks(project)
    gauges = {hook["number"] for hook in ad.own_gauges(hooks)}
    for hook in hooks:
        entries.append({"kind": "hook", "file": hook["file"], "place": hook["place"], "whose": hook["whose"],
                        "gauge": hook["number"] in gauges, "hash": _hook_hash(hook)})
    tracked = _tracked(project)
    for rel in TRACKABLE:
        data = _read(_at(project, rel))
        if data is not None and rel not in tracked:
            entries.append({"kind": "settings", "file": rel, "role": False, "sha256": _sha(data)})
    return [dict(entry, id=number, answer=None) for number, entry in enumerate(entries, 1)]


def _to_save(project):
    """The files under `.claude/` that git does not hold and that the move may take: pages, agents, commands, programs
    and settings."""
    tracked, found = _tracked(project), set(ad.page_files(project))
    commands = [hook["text"].replace("\\", "/") for hook in ad.settings_hooks(project)]
    for rel in _under_claude(project):
        if (rel.split("/")[1] in ("skills", "agents", "commands") or rel.lower().endswith(PROGRAMS)
                or rel in SETTINGS or any(rel in command for command in commands)):
            found.add(rel)
    return sorted(rel for rel in found - tracked if os.path.isfile(_at(project, rel)))


def _compiled(project):
    """The compiled files of ATRIO's programs that git holds: each holds a path of the machine it was made on. A
    `merge` is ATRIO's only beside another of them: a project may well have a program of that name."""
    found, merges = [], []
    for rel in sorted(_tracked(project)):
        folder, _, name = rel.rpartition("/")
        if "__pycache__" in folder.split("/") and name.endswith(".pyc"):
            if name.split(".")[0] in COMPILED or rel.startswith(".claude/atrio/"):
                found.append(rel)
            elif name.split(".")[0] == "merge":
                merges.append(rel)
    beside = {rel.rpartition("/")[0] for rel in found}
    return sorted(found + [rel for rel in merges if rel.rpartition("/")[0] in beside])


def _entry_line(entry):
    if entry["kind"] == "settings":
        return "  %d. settings file %s: git does not hold it; the CEO looks through it for secrets" % (entry["id"],
                                                                                                 entry["file"])
    if entry["kind"] == "page":
        line = "  %d. page %s" % (entry["id"], entry["file"])
        if entry["role"]:
            line += " (a role page: it goes)"
        if entry["hooks"] is None:
            return line + ": not UTF-8, open it"
        return line + (": `hooks:` on %s" % ad._numbers(entry["hooks"]) if entry["hooks"] else "")
    line = "  %d. hook in %s, %s" % (entry["id"], entry["file"], entry["place"])
    if entry["whose"]:
        return line + ": the %s's of ATRIO" % entry["whose"]
    return line + (": may be a gauge" if entry["gauge"] else "")


def start(project, branch, out=print):
    project = os.path.realpath(project)
    kind, why = ad.project_kind(project)
    if kind != "with roles of its own":
        raise Stop("this project is %s (%s); this command brings over one with roles of its own only" % (kind, why))
    state = open_move(project)
    if state and state["state"] != "in":
        raise Stop("a move is open for this project (%s): `in` finishes it, `back` ends it" % state["folder"])
    head = _line(project, "rev-parse", "HEAD")
    here = _line(project, "rev-parse", "--abbrev-ref", "HEAD")
    if here != branch:
        raise Stop("the project stands on %s, not on %s, the branch ATRIO is to work on; check that one out" % (
            here, branch))
    dirty = _dirty(project)
    if dirty:
        raise Stop("the checkout is not clean: %s; commit or remove these first" % ", ".join(dirty))
    copy = "%s-%s" % (project, MOVE_BRANCH)
    if os.path.lexists(copy) or _holds(project, "rev-parse", "--verify", "-q", "refs/heads/" + MOVE_BRANCH):
        raise Stop("the folder %s or the branch %s is there already, from an earlier move: look at it, then remove "
                   "what is there: %s" % (copy, MOVE_BRANCH, _without_copy(project, copy, branch="-D")))
    unread = ad._hooks_unread(project)[0]
    if unread:
        raise Stop("the hooks of %s cannot be read, so none of them could be asked for" % ", ".join(unread))
    compiled = _compiled(project)
    if compiled:
        out("git holds compiled files of ATRIO's programs, each with a path of the machine it was made on; take them "
            "out in the working copy: %s" % ", ".join(compiled))

    today = datetime.date.today().isoformat()
    name = "%s-%s" % (os.path.basename(project), today)
    folder, number = os.path.join(_moves(), name), 1
    while os.path.lexists(folder):
        number += 1
        folder = os.path.join(_moves(), "%s-%d" % (name, number))
    os.makedirs(folder)
    state = {"folder": folder, "project": project, "copy": copy, "branch": branch, "old": head, "state": "open",
             "made": datetime.datetime.now().isoformat(),
             "had_seats": os.path.isdir(_at(project, SEATS)), "had": sorted(_under_claude(project)),
             "saved": [], "kept": []}
    for rel in _to_save(project):
        _save_file(state, rel)
    _git(project, "worktree", "add", "-q", "-b", MOVE_BRANCH, copy, "HEAD")
    # `arm` adds to the project's own settings, and `in` replaces the local file whole
    tracked = _tracked(project)
    for rel in ad._SETTINGS_FILES:
        data = _read(_at(project, rel))
        if data is not None and rel not in tracked:
            _write(_at(copy, rel), data, secret=True)
    state["entries"] = _entries(project)
    save(state)
    out("saved      %d files that git does not hold, in %s (it may hold secrets: only the CEO deletes it)"
        % (len(state["saved"]), folder))
    out("made       the working copy %s, on the branch %s" % (copy, MOVE_BRANCH))
    out('each entry gets its "answer" in %s: "goes", "stays", or "stays, no gauge" for one that may be a gauge and '
        "was opened and found to be none" % os.path.join(folder, "move.json"))
    if any(entry["kind"] == "settings" for entry in state["entries"]):
        out('a settings file that git does not hold gets "%s": the CEO looks through it first, and a secret moves to %s'
            % (LOOKED, LOCAL))
    for entry in state["entries"]:
        out(_entry_line(entry))


# --------------------------------------------------------------------------------------------------------------- in

def _in_a_session(command, project):
    if not os.environ.get("CLAUDECODE"):
        return
    line = '"%s" -I "%s" %s --project "%s"' % (sys.executable, os.path.join(HERE, "atrio_bring.py"), command, project)
    raise Stop("`%s` does not run inside a session: a session with half of the new state would refuse its own calls. "
               "Close every window of this project, then type this in a terminal%s:\n  %s"
               % (command, " (in PowerShell with `& ` before it)" if os.name == "nt" else "", line))


def _on_its_branch(project, state):
    branch, here = state["branch"], 'git -C "%s" checkout' % project
    if _line(project, "rev-parse", "--abbrev-ref", "HEAD") == branch:
        return
    if _holds(project, "rev-parse", "--verify", "-q", "refs/heads/" + branch):
        way = "`%s %s`" % (here, branch)
    else:
        way = ("that branch is gone. After a pull request stand on the branch that took its work in, pulled first; then "
               "make it anew with `%s -b %s`" % (here, branch))
    raise Stop("the project does not stand on %s: %s, then run the same line again" % (branch, way))


def _gone(entry):
    return entry["answer"] == "goes"


def _check_answers(state, new_tree):
    for entry in state["entries"]:
        line, answer = _entry_line(entry).strip(), entry["answer"]
        if entry["kind"] == "settings":
            if entry["file"] in new_tree and answer != LOOKED:
                raise Stop('the new commit holds %s, which git did not hold. It needs the answer "%s", after the CEO has '
                           "looked through it" % (entry["file"], LOOKED))
            continue
        if answer not in ANSWERS:
            raise Stop("this entry has no answer: %s" % line)
        if entry["kind"] == "page" and entry["role"] and answer != "goes":
            raise Stop("a role page always goes: %s" % line)
        flagged = entry["hooks"] != [] if entry["kind"] == "page" else entry["gauge"]
        if answer == "stays" and flagged:
            raise Stop('%s. It stays only as "stays, no gauge", after the CEO has opened it%s' % (
                line, "" if entry["kind"] == "page" else " in the file"))


def _check_saved(state):
    for saved in state["saved"]:
        now, kept = _read(_at(state["project"], saved["path"])), _read(_saved_path(state, saved["path"]))
        if _sha(now) != saved["sha256"] or _sha(kept) != saved["sha256"]:
            raise Stop("%s changed since it was saved: `back` ends this move, then start anew" % saved["path"])


def _check_entries(state):
    """What the project holds now is what the answers were given for."""
    project = state["project"]
    known = {e["file"]: e["sha256"] for e in state["entries"] if e["kind"] == "page"}
    for rel in _sorted_pages(project):
        if rel not in known:
            raise Stop("%s has no entry: it came after `start`; `back` ends this move, then start anew" % rel)
    for rel, sha in known.items():
        if _sha(_read(_at(project, rel))) != sha:
            raise Stop("%s changed since `start`; `back` ends this move, then start anew" % rel)
    then = collections.Counter((e["file"], e["hash"]) for e in state["entries"] if e["kind"] == "hook")
    if then != collections.Counter((h["file"], _hook_hash(h)) for h in ad.settings_hooks(project)):
        raise Stop("the hooks of the settings files are not those that `start` saw; `back` ends this move, then start "
                   "anew")


def _check_hooks(state, hooks):
    """The copy's hook lines follow the answers, by each whole entry and how often it stands there."""
    there = collections.Counter((h["file"], _hook_hash(h)) for h in hooks)
    stays = collections.Counter((e["file"], e["hash"]) for e in state["entries"]
                                if e["kind"] == "hook" and not _gone(e))
    for entry in state["entries"]:
        if entry["kind"] != "hook":
            continue
        key, line = (entry["file"], entry["hash"]), _entry_line(entry).strip()
        if there[key] < stays[key]:
            raise Stop("a hook line is gone, and was not answered `goes`: %s" % line)
        if there[key] > stays[key] and not entry["whose"]:  # ATRIO's own may be written anew as it was
            raise Stop("a hook line that was answered `goes` is still there in the working copy: %s" % line)
    allowed = {(e["file"], e["hash"]) for e in state["entries"] if e["kind"] == "hook" and e["answer"] == "stays, no gauge"}
    for hook in ad.own_gauges(hooks):
        if (hook["file"], _hook_hash(hook)) not in allowed:
            raise Stop("an old gauge is still there in the working copy: %s, %s; two must never run side by side"
                       % (hook["file"], hook["place"]))


def _behind_a_link(project, rel):
    """`project` is a real path: where the page's real place is another one, a link or a junction lies on the way."""
    path = os.path.normpath(_at(project, rel))
    return os.path.normcase(os.path.realpath(path)) != os.path.normcase(path)


def _same_text(project, entry, rel):
    now = _read(_at(project, rel))
    return now is not None and _git(project, "cat-file", "blob", entry[1]).replace(b"\r\n", b"\n") == now.replace(
        b"\r\n", b"\n")


def _check_pages(state, head_tree, new_tree):
    project = state["project"]
    for entry in state["entries"]:
        if entry["kind"] != "page":
            continue
        rel = entry["file"]
        if not _gone(entry):
            if rel in head_tree and rel not in new_tree:
                raise Stop("%s was answered `%s` and the new commit does not hold it" % (rel, entry["answer"]))
            if rel not in head_tree and rel in new_tree and not _same_text(project, new_tree[rel], rel):
                raise Stop("%s was answered `%s`, git ignores it, and the new commit writes another text there"
                           % (rel, entry["answer"]))
        elif rel in new_tree:
            if _same_text(project, new_tree[rel], rel):
                raise Stop("%s was answered `goes` and is still there in the working copy" % rel)
        elif _behind_a_link(project, rel):
            raise Stop("%s goes and lies behind a link, so removing it would reach outside the project: move it by "
                       "hand, then start anew" % rel)


def _check_gauge(copy, hooks):
    misplaced = [h for h in hooks if h["whose"] == "gauge" and h["file"] != LOCAL]
    if misplaced:
        raise Stop("the gauge's entries stand in %s only, and one is in %s" % (LOCAL, misplaced[0]["file"]))
    done = subprocess.run([sys.executable, "-I", GAUGE, "hooks", copy], stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=ad.CHECK_TIMEOUT)
    if done.returncode:
        raise Stop("the gauge's eight hook entries are not all there in the working copy: run /compaction-roleopt for "
                   "it\n%s" % done.stdout.decode("utf-8", "replace").strip())


def _check_setup(copy):
    local = ad._read_json(_at(copy, LOCAL))
    block = local.get("env") if isinstance(local, dict) else None
    interpreter = (block or {}).get("ATRIO_PY") or os.environ.get("ATRIO_PY")
    if not interpreter:
        raise Stop("neither %s of the working copy nor this terminal sets ATRIO_PY: every hook of the guard would "
                   "fail, and each window would be locked out" % LOCAL)
    lines = []
    code = ad._check(copy, out=lines.append, env=dict(os.environ, ATRIO_PY=interpreter))[0]
    if code:
        failed = [line for line in "\n".join(lines).split("\n") if line.startswith("FAIL")]
        raise Stop("the setup check fails in the working copy:\n%s" % "\n".join(failed))


def _check_board(state, head_tree, copy):
    try:
        values = ad.role_values(copy)
    except Stop as stop:
        raise Stop(getattr(stop, "named", None) or str(stop))
    if values["integration_branch"] != state["branch"]:
        raise Stop("the values of the working copy name another branch than %s, which the project stands on"
                   % state["branch"])
    board = ad._paths().records_place({"records": {"path": values["board"]}})[1]
    if any(rel == board or rel.startswith(board + "/") for rel in head_tree) or os.path.lexists(
            _at(state["project"], board)):
        raise Stop("%s is there already: the new board gets a folder of its own, else old files and new ones mix"
                   % board)


def _ignored(where, rels):
    """Those of `rels` that git ignores by the rules of `where`."""
    done = ad._paths().run_git(["check-ignore", "--no-index", "--stdin", "-z"], cwd=where, input=_listed(rels),
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode not in (0, 1):  # 1: none is ignored
        raise Stop("git check-ignore failed in %s: %s" % (where, done.stderr.decode("utf-8", "replace").strip()[:600]))
    return [field.decode("utf-8", "surrogateescape") for field in done.stdout.split(b"\0")[:-1]]


def _listed_ignored(project, *args):
    listed = _git(project, "--literal-pathspecs", "ls-files", "-z", "--others", "--ignored", "--exclude-standard",
                  *args)
    return [name.decode("utf-8", "surrogateescape") for name in listed.split(b"\0") if name]


def _uncovered(state, new_tree):
    """The files that git ignores in the project today, would not ignore with the copy's rules, and that the new commit
    does not hold: each would stand as a new file afterwards, ready to be committed, and in the way of `back`."""
    project, copy = state["project"], state["copy"]
    # a folder that is ignored as a whole is asked as one, so a large package folder costs one question
    top = _listed_ignored(project, "--directory")
    shown = set(top) - set(_ignored(copy, top))
    folders = sorted(rel for rel in shown if rel.endswith("/"))
    files = shown - set(folders)
    for at in range(0, len(folders), 50):  # no command line grows past what the system takes
        files.update(_listed_ignored(project, "--", *folders[at:at + 50]))
    if os.path.isfile(_at(copy, LOCAL)):
        files.add(LOCAL)  # `in` writes it into the project
    removed = {e["file"] for e in state["entries"] if e["kind"] == "page" and _gone(e)}
    files -= set(new_tree) | removed | _folders(new_tree)
    # a .gitignore below the root that git does not hold goes on ignoring in the project: the copy has it for the question
    tracked, lent = _tracked(project), []
    try:
        for rel in sorted(folder + "/.gitignore" for folder in _folders(files)):
            if rel not in new_tree and rel not in tracked and os.path.isfile(_at(project, rel)) and not os.path.lexists(
                    _at(copy, rel)):
                lent.append(rel)
                _write(_at(copy, rel), _read(_at(project, rel)))
        return sorted(files - set(_ignored(copy, sorted(files))))
    finally:
        for rel in lent:
            if os.path.isfile(_at(copy, rel)):
                os.remove(_at(copy, rel))
                _prune(copy, rel, 0)


def _checked(state):
    """(the project's head, the copy's commit), or Stop with nothing changed."""
    project, copy = state["project"], state["copy"]
    dirty = _dirty(project)
    if dirty:
        raise Stop("the checkout is not clean: %s" % ", ".join(dirty))
    if not os.path.isdir(copy) or _line(copy, "rev-parse", "--abbrev-ref", "HEAD") != MOVE_BRANCH:
        raise Stop("the working copy %s is not there on the branch %s" % (copy, MOVE_BRANCH))
    if _dirty(copy):
        raise Stop("the working copy is not clean: %s" % ", ".join(_dirty(copy)))
    head, new = _line(project, "rev-parse", "HEAD"), _line(copy, "rev-parse", "HEAD")
    if _line(project, "rev-list", "--parents", "-n", "1", new).split()[1:] != [head]:
        raise Stop("the working copy is not exactly one commit on top of the project's head; bring it there first")
    head_tree, new_tree = _tree(project, head), _tree(project, new)
    # held by git it would come back after the old gauge on the way back, and carry this machine's paths to others
    if LOCAL in new_tree:
        raise Stop("the new commit holds %s, which may hold secrets. In the working copy narrow the ignore rule so "
                   "that git still ignores that file, take it out with `git rm --cached %s`, and amend" % (LOCAL, LOCAL))
    _check_answers(state, new_tree)
    _check_saved(state)
    _check_entries(state)
    saved = {s["path"] for s in state["saved"]}
    if LOCAL not in head_tree and LOCAL not in saved and os.path.lexists(_at(project, LOCAL)):
        raise Stop("%s came after `start`; `back` ends this move, then start anew" % LOCAL)
    asked = {e["file"] for e in state["entries"] if e["kind"] == "settings"}
    for rel in TRACKABLE:
        if rel in new_tree and rel not in head_tree and rel not in asked and os.path.lexists(_at(project, rel)):
            raise Stop("%s came after `start`; `back` ends this move, then start anew" % rel)
    if ".claude/settings.json" not in new_tree:
        raise Stop("the new commit does not hold .claude/settings.json, where the guard's hook stands: let git hold it "
                   "in the working copy, and amend")
    hooks = ad.settings_hooks(copy)
    _check_hooks(state, hooks)
    _check_pages(state, head_tree, new_tree)
    _check_gauge(copy, hooks)
    refused = ad._refused_files(copy)
    if refused:
        raise Stop("the merge tool would stop every merge at this:\n%s" % "\n".join(refused))
    _check_board(state, head_tree, copy)
    uncovered = _uncovered(state, new_tree)
    if uncovered:
        raise Stop("git ignores these today and would not be any more, and the new commit does not hold them: %s. In "
                   "the working copy keep an ignore line for each, or commit it, and amend" % ", ".join(uncovered))
    _no_links(project, _changed(head_tree, new_tree) + [LOCAL], head_tree)  # `in` writes the local settings itself
    _no_hidden(state, head, new)
    _check_setup(copy)
    return head, new


def _lock(project):
    path = os.path.join(project, _line(project, "rev-parse", "--git-path", "index.lock"))
    if os.path.lexists(path):
        raise Stop("git's lock %s is there: a git may still run. Close every program that works on this project; if "
                   "none runs, delete that file yourself and run the same line again" % os.path.normpath(path))


@contextlib.contextmanager
def _scratch(state, name, commit):
    """A working copy of git's with nothing checked out, in the move's folder: its index is not the project's."""
    project, scratch = state["project"], os.path.join(state["folder"], name)
    if os.path.lexists(scratch):
        shutil.rmtree(scratch)
    _git(project, "worktree", "prune")
    _git(project, "worktree", "add", "-q", "--detach", "--no-checkout", scratch, commit)
    try:
        yield scratch
    finally:
        _git(project, "worktree", "remove", "--force", scratch)


def _same_file(one, other):
    """Two regular files with the same bytes and the same right to run, or two links to one target."""
    if os.path.islink(one) or os.path.islink(other):
        return os.path.islink(one) and os.path.islink(other) and os.readlink(one) == os.readlink(other)
    if not (os.path.isfile(one) and os.path.isfile(other)):
        return False
    return _read(one) == _read(other) and not (os.stat(one).st_mode ^ os.stat(other).st_mode) & 0o100


def _judge(state, commits, rels):
    """(for each commit, those of `rels` that it holds and that the project's folder does not have as it holds them;
    those that lie there with bytes that git writes for none of the commits, line ends aside).

    Git judges, through a fresh index of the commit: it alone knows how it holds a file's line ends. A file that git
    calls changed is as the commit has it all the same where its bytes are those that git writes for it: a merge writes
    them by the commit's own `.gitattributes`, and those in the folder may be others by then, or may not fit what git
    holds.

    Known limit: a file that git holds with CRLF under a plain `text` attribute counts as changed for git itself once it
    was touched. Where a merge broke off in one, git may want it committed first, and then only `back` goes on."""
    project = state["project"]
    there, found = "--work-tree=" + project, []
    own = {rel for rel in rels if os.path.isfile(_at(project, rel))}
    with _scratch(state, "judge", commits[0]) as scratch:
        for number, commit in enumerate(commits):
            _git(scratch, "read-tree", commit)
            # an exit code above 0 only says that something differs
            ad._paths().run_git([there, "update-index", "-q", "--refresh"], cwd=scratch, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE)
            listed = _git(scratch, there, "diff-files", "--name-only", "-z")
            names = {name.decode("utf-8", "surrogateescape") for name in listed.split(b"\0") if name} & set(rels)
            held = _tree(project, commit)
            lie = [rel for rel in rels if rel in held and os.path.lexists(_at(project, rel))]
            written = "written-%d" % number  # beside the root, where a `.gitattributes` would rule the next commit
            if lie:
                _git(scratch, "checkout-index", "-f", "-z", "--stdin", "--prefix=%s/" % written, data=_listed(lie))
            for rel in lie:
                mine, gits = _at(project, rel), _at(os.path.join(scratch, written), rel)
                if _same_file(mine, gits):
                    names.discard(rel)
                    own.discard(rel)
                elif rel in own and (_read(gits) or b"").replace(b"\r\n", b"\n") == _read(mine).replace(b"\r\n", b"\n"):
                    own.discard(rel)
            found.append(names)
    return found, own


def _no_hidden(state, head, after):
    """Stops at a file of the step that lies there and that git was told not to look at: `git status` is silent on a
    change in it, git refuses the merge in the middle of the move as soon as it was touched, and the mark goes."""
    project = state["project"]
    step = set(_changed(_tree(project, head), _tree(project, after)))
    hidden = sorted(rel for rel in (entry[2:].decode("utf-8", "surrogateescape")
                                    for entry in _git(project, "ls-files", "-v", "-z").split(b"\0")
                                    if entry and (entry[:1].islower() or entry[:1] == b"S"))
                    if rel in step and os.path.lexists(_at(project, rel)))
    if hidden:
        raise Stop("git was told not to look at these, and the move changes them: %s. Take the mark off (`git "
                   "update-index --no-assume-unchanged -- <path>`, then the same with `--no-skip-worktree`), and commit "
                   "or remove what `git status` shows then" % ", ".join(hidden))


def _keep_first(state, rels, out):
    """Git is about to write over these, or they go, and it could not write them again as they lie there: a clean filter
    may have taken something out of a file before git held it."""
    for rel in sorted(rels):
        out("kept       %s: git does not hold all that stood in it. As it was, it lies in %s" % (
            rel, _keep_aside(state, rel, _read(_at(state["project"], rel)))))


def _settle(state, first, second, out=print):
    """Git writes a merge file by file, and may stop in the middle. Bring each path of the step from `first` to `second`
    back to what HEAD, which is one of the two, holds: in git's index and in the folder. A path that holds anything else
    stops this, and is not written over. Where nothing is half done, nothing is written.

    Git's own one command puts its index and the folder right together: a file that is written and not noted in the
    index would count as changed ever after."""
    project = state["project"]
    _lock(project)
    ends = _tree(project, first), _tree(project, second)
    rels = _changed(*ends)
    if not rels:
        return
    at = 0 if _line(project, "rev-parse", "HEAD") == first else 1
    held = ends[at]
    # a link that the step itself writes may be there already: git judges it like a file
    _no_links(project, rels, list(held) + [rel for end in ends for rel in end if end[rel][0] == "120000"])
    saved = {s["path"]: s["sha256"] for s in state["saved"]}
    (differs, own_text), index = _judge(state, (first, second), rels), {}
    changed = set(_dirty(project))  # in git's own eyes, by which it would refuse to merge
    ours = _read(os.path.join(state["folder"], "new-settings.local.json"))
    for entry in _git(project, "ls-files", "-s", "-z").split(b"\0"):
        meta, _, raw = entry.partition(b"\t")
        if raw:
            index[raw.decode("utf-8", "surrogateescape")] = meta.decode("ascii").split()[1]
    neither, half, gone, put_back = [], [], [], []
    for rel in rels:
        path = _at(project, rel)
        empty = not os.path.isfile(path) and not os.path.islink(path)  # a folder there is judged by what is in it
        # the project's own file, which git did not hold
        own = rel not in held and rel in saved
        untouched = own and os.path.isfile(path) and _sha(_read(path)) == saved[rel]
        # the local settings that `in` wrote, in a project whose git held that file before
        untouched = untouched or rel == LOCAL and rel not in held and ours is not None and _read(path) == ours
        as_head = untouched or (rel not in differs[at] if rel in held else empty)
        if not as_head or index.get(rel) != (held[rel][1] if rel in held else None) or (rel in held and rel in changed):
            half.append(rel)
        if untouched:
            continue
        # an empty place loses nothing; else git must call it as one of the two has it
        fits = empty or any(rel in end and rel not in differ for end, differ in zip(ends, differs))
        # git would empty a folder that lies where it writes a file, with whatever is in it
        full = rel in held and held[rel][0] != "160000" and os.path.isdir(path) and set(
            _in_the_way(project, [rel], ())) - set(rels)
        if full or not fits or index.get(rel) not in {None} | {end[rel][1] for end in ends if rel in end}:
            neither.append(rel)
        elif own:
            put_back.append(rel)
        elif rel not in held:
            gone.append(rel)
    # a file that git does not hold, on a folder that the step makes or takes away
    for rel in _in_the_way(project, [r for r in rels if r not in held], held):
        if rel not in rels and saved.get(rel) != _sha(_read(_at(project, rel))):
            neither.append(rel)
    if neither:
        raise Stop("neither as before the move nor as after it: %s. Move each out of the project and keep it (for one "
                   "that `git add` put into the index: `git reset -- <path>`), then run the same line again"
                   % ", ".join(sorted(neither)))
    if not half:
        return
    _keep_first(state, own_text & set(half), out)
    for rel in gone:
        if os.path.isfile(_at(project, rel)) or os.path.islink(_at(project, rel)):
            os.remove(_at(project, rel))
        _prune(project, rel, 0)
    unheld, wrong = [rel for rel in half if rel not in held], [rel for rel in half if rel in held]
    if unheld:  # out of the index too
        _git(project, "--literal-pathspecs", "reset", "-q", "HEAD", "--pathspec-from-file=-", "--pathspec-file-nul",
             data=_listed(unheld))
    if wrong:  # never with an empty list: git would then write over the whole project
        # not the project's own hook for a checkout, which a merge would not run either; nothing inside a submodule;
        # and also where only a part of the project is checked out
        try:
            _git(project, "-c", "core.hooksPath=" + os.devnull, "-c", "submodule.recurse=false", "--literal-pathspecs",
                 "checkout", "-q", "-f", "--ignore-skip-worktree-bits", "HEAD", "--pathspec-from-file=-",
                 "--pathspec-file-nul", data=_listed(wrong))
        except Stop as stop:
            raise Stop("%s\nClose what holds a file open, and run the same line again" % stop)
    # a saved file comes back where HEAD has neither a file nor a folder
    for rel in put_back + sorted(rel for rel in _folders(rels) & set(saved) - set(held) - _folders(held)
                                 if not os.path.isfile(_at(project, rel))):
        _write(_at(project, rel), _read(_saved_path(state, rel)), secret=rel in SETTINGS)


def take_commit(state, before, after, broken_off=False, out=print):
    """Bring the project's branch from `before` to `after`; git does the files. `broken_off`: an earlier run began
    this step, so what it left half done is put right first."""
    project = state["project"]
    _lock(project)
    if broken_off:
        _settle(state, before, after, out)
    if _line(project, "rev-parse", "HEAD") == before != after:
        held = _tree(project, before)
        rels = [rel for rel in _changed(held, _tree(project, after)) if rel in held]
        _keep_first(state, _judge(state, (before, after), rels)[1], out)
        try:
            _git(project, "merge", "--ff-only", "--quiet", after)
        except Stop as stop:
            raise Stop("%s\nClose what holds a file open, or do what git names there, and run the same line again. Had "
                       "git something committed first, `back` goes on, and `in` does not" % stop)
        _settle(state, before, after, out)  # git may only warn where it cannot remove a file


def drop_old_pages(state):
    """The old pages that git did not hold and that the new commit does not write over."""
    project = state["project"]
    held = _tree(project, state["new"])
    saved = {s["path"]: s["sha256"] for s in state["saved"]}
    for entry in state["entries"]:
        rel = entry["file"]
        if entry["kind"] != "page" or not _gone(entry) or rel in held or rel not in saved:
            continue
        data = _read(_at(project, rel))
        if data is None:
            continue
        if _sha(data) != saved[rel]:
            _keep_aside(state, rel, data)
        os.remove(_at(project, rel))
        _prune(project, rel)


def replace_local(state):
    project = state["project"]
    new, now = _read(os.path.join(state["folder"], "new-settings.local.json")), _read(_at(project, LOCAL))
    if new is None or now == new:
        return
    if _sha(now) not in [s["sha256"] for s in state["saved"] if s["path"] == LOCAL] + [None]:
        raise Stop("%s changed since it was saved, so it is not replaced: `back` gives the old state" % LOCAL)
    _write(_at(project, LOCAL), new, secret=True)


def bring_in(project, out=print):
    project = os.path.realpath(project)
    _in_a_session("in", project)
    state = open_move(project)
    if not state:
        raise Stop("no move is open for this project: `start` comes first")
    if state["state"] == "backing" or state.get("room"):
        raise Stop("the way back is under way: `back` finishes it")
    if state["state"] == "in":
        out("this move is in already; `back` gives the old state")
        return
    _on_its_branch(project, state)
    broken_off = state["state"] == "moving"
    if state["state"] == "open":
        head, new = _checked(state)
        out("what goes:")
        for entry in filter(_gone, state["entries"]):
            out(_entry_line(entry))
        stays = [e for e in state["entries"] if e["kind"] == "hook" and e["answer"] == "stays" and not e["whose"]]
        if stays:
            out("stays:")
            for entry in stays:
                out(_entry_line(entry))
        no_gauge = [entry for entry in state["entries"] if entry["answer"] == "stays, no gauge"]
        if no_gauge:
            out("stays, no gauge:")
            for entry in no_gauge:
                out(_entry_line(entry))
        local = _read(_at(state["copy"], LOCAL))
        if local is not None:
            _write(os.path.join(state["folder"], "new-settings.local.json"), local, secret=True)
        # git writes over an ignored file without a word, wherever it lies
        saved = {s["path"] for s in state["saved"]}
        for rel in _in_the_way(project, _tree(project, new), _tracked(project)):
            if rel not in saved:
                _save_file(state, rel)
        state.update(old=head, new=new, state="moving")
        save(state)
    elif _line(project, "rev-parse", "HEAD") not in (state["old"], state["new"]):
        raise Stop("the project moved on in the middle of the move: `back` gives the old state")
    out("No program can see whether another window of this project is open: close each one.")
    out("If the machine stops while git merges: run the same line again. It names what it cannot put right itself, "
        "such as a lock file of git.")
    take_commit(state, state["old"], state["new"], broken_off, out)
    drop_old_pages(state)
    replace_local(state)
    copy_local = _at(state["copy"], LOCAL)
    if os.path.isfile(copy_local):
        os.remove(copy_local)  # the same secrets need not lie twice
    state["state"] = "in"  # after the last thing that can fail, or a stop there would say that nothing changed
    save(state)
    out("in         the project is on 2.10, as one commit; nothing is pushed")
    out("the working copy is not needed now: %s" % _without_copy(project, state["copy"]))


# ------------------------------------------------------------------------------------------------------------- back

def _joined(state, base, ours, theirs):
    """git's join of one file's three states, as (mode, object id), or None where it cannot."""
    if not (base and ours and theirs):
        return None
    project, files = state["project"], []
    for name, entry in (("ours", ours), ("base", base), ("theirs", theirs)):
        path = os.path.join(state["folder"], "join", name)
        _write(path, _git(project, "cat-file", "blob", entry[1]))
        files.append(path)
    done = ad._paths().run_git(["merge-file", "-p", "--quiet"] + files, cwd=project, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE)
    shutil.rmtree(os.path.join(state["folder"], "join"))
    if done.returncode:
        return None
    return theirs[0], _git(project, "hash-object", "-w", "--stdin", data=done.stdout).decode("ascii").strip()


def _holds_the_move(state, head):
    """Is the move in `head`: as its commit, or, where a pull request was squashed, as what it wrote?"""
    project = state["project"]
    if _holds(project, "merge-base", "--is-ancestor", state["new"], head):
        return True
    old, new, now = (_tree(project, c) for c in (state["old"], state["new"], head))
    return any(rel in new and now.get(rel) == new[rel] for rel in _changed(old, new))


def _undo_plan(state, head):
    """({path: its entry after the undo, None for gone}, the paths that stay as they are now, the paths under
    `.claude/` whose later change goes)."""
    project = state["project"]
    old, new, now = (_tree(project, c) for c in (state["old"], state["new"], head))
    values = json.loads(_git(project, "show", state["new"] + ":" + ad.VALUES_FILE).decode("utf-8-sig"))
    board = ad._paths().records_place({"records": {"path": values["board"]}})[1] + "/"
    used = any(new.get(rel) != now.get(rel) for rel in set(new) | set(now) if rel.startswith(board))
    plan, kept, lost, stuck = {}, [board] if used else [], [], []
    for rel in sorted(rel for rel in set(old) | set(new) if old.get(rel) != new.get(rel)):
        was, made, here = old.get(rel), new.get(rel), now.get(rel)
        if ".claude" in rel.split("/"):
            want = was  # the old state wins; a later change stays in git's history, and is named
            if here not in (None, made, was):
                lost.append(rel)
        elif was is None:
            if used and rel.startswith(board):
                continue
            if here != made:
                kept += [rel] if here else []
                continue
            want = None
        elif here in (made, was):
            want = was
        else:
            want = _joined(state, made, here, was)
            if want is None:
                # the CEO's page at the root lives on like the board: a used one stays, or `back` would stop for good
                (kept if rel == ad.ROOT_PAGE and here else stuck).append(rel)
                continue
        if want != here:
            plan[rel] = want
    if stuck:
        raise Stop("changed since the move in a way that git cannot join with the old state: %s; nothing was changed. "
                   "Put these back as the move made them, commit, and run `back` again" % ", ".join(stuck))
    return plan, kept, lost


def _undo_commit(state, head, plan):
    """A commit on `head` with the plan in it, made in an index of its own: no file of the project is touched."""
    with _scratch(state, "undo", head) as scratch:
        _git(scratch, "read-tree", head)
        # what goes is taken out first: where a file and a folder change places, the other cannot be added before
        for rel, want in sorted(plan.items(), key=lambda item: item[1] is not None):
            if want is None:
                _git(scratch, "update-index", "--force-remove", "--", rel)
            else:
                _git(scratch, "update-index", "--add", "--cacheinfo", "%s,%s,%s" % (want[0], want[1], rel))
        tree = _line(scratch, "write-tree")
        return _line(scratch, "commit-tree", tree, "-p", head, "-m", UNDO_MESSAGE)


def restore_local(state):
    """The local settings first: our gauge's entries go before an old one can come back."""
    project = state["project"]
    if LOCAL in _tree(project, state["old"]):
        return
    saved = next((s for s in state["saved"] if s["path"] == LOCAL), None)
    old, now = _read(_saved_path(state, LOCAL)) if saved else None, _read(_at(project, LOCAL))
    if now is not None and now != old:
        _keep_aside(state, LOCAL, now)
    if old is not None:
        _give_back(state, saved, old, now)
    elif now is not None:
        os.remove(_at(project, LOCAL))


def restore_files(state):
    project, tracked = state["project"], _tracked(state["project"])
    for saved in state["saved"]:
        rel = saved["path"]
        if rel == LOCAL:
            continue
        if rel in tracked:
            continue
        if os.path.isdir(_at(project, rel)):  # asked first: a folder cannot be read
            raise Stop("a folder lies where the file %s was: move it out of there (where git holds a file in it, commit "
                       "that too), then run the same line again" % rel)
        data, now = _read(_saved_path(state, rel)), _read(_at(project, rel))
        if now is not None and now != data:
            _keep_aside(state, rel, now)
        _give_back(state, saved, data, now)


def drop_seats(state):
    """Our seat files and compiled files, which git does not hold."""
    project, tracked = state["project"], _tracked(state["project"])
    if not state["had_seats"]:
        shutil.rmtree(_at(project, SEATS), ignore_errors=True)
    compiled = ".claude/atrio/tools/__pycache__"
    if os.path.isdir(_at(project, compiled)):
        for name in os.listdir(_at(project, compiled)):
            if compiled + "/" + name not in tracked and os.path.isfile(_at(project, compiled + "/" + name)):
                os.remove(_at(project, compiled + "/" + name))
    for rel in (compiled, ".claude/atrio/tools", ".claude/atrio"):
        try:
            os.rmdir(_at(project, rel))
        except OSError:  # not there, or something of the project's lies in it
            pass


def _still_aside(state):
    """(path, where it lies) of each file that was kept aside and that the project does not hold again as it was. The
    local settings that the move itself wrote are no loss."""
    top, seen = os.path.join(state["folder"], "later"), set()
    ours = _read(os.path.join(state["folder"], "new-settings.local.json"))
    for base, _dirs, names in sorted(os.walk(top)):
        for name in sorted(names):
            path = os.path.join(base, name)
            rel, data = os.path.relpath(path, top).replace(os.sep, "/").split("/", 1)[1], _read(path)
            there = _at(state["project"], rel)  # a folder may lie there now, and cannot be read
            again = os.path.isfile(there) and _read(there) == data
            if not again and (rel, data) not in seen and (rel, data) != (LOCAL, ours):
                seen.add((rel, data))
                yield rel, path


def back(project, out=print):
    project = os.path.realpath(project)
    _in_a_session("back", project)
    state = open_move(project)
    if not state:
        raise Stop("no move is open or done for this project")
    if state["state"] == "open":
        in_copy = _tracked(state["copy"]) if os.path.isdir(state["copy"]) else set()
        for rel in ad._SETTINGS_FILES:  # what `start` put there need not lie twice
            if os.path.isfile(_at(state["copy"], rel)) and rel not in in_copy | _tracked(project):
                os.remove(_at(state["copy"], rel))
        state["state"] = "closed"
        save(state)
        out("closed     the move was never in; no file of the project was changed")
        out("the working copy stays: %s" % _without_copy(project, state["copy"], "--force ", "-D"))
        return
    _on_its_branch(project, state)
    _lock(project)
    now = _line(project, "rev-parse", "HEAD")
    if state["state"] == "moving" and now in (state["old"], state["new"]):
        _settle(state, state["old"], state["new"], out)
    elif state["state"] == "backing" and state.get("from") != state.get("undo") and now in (state["from"],
                                                                                          state["undo"]):
        _settle(state, state["from"], state["undo"], out)
    # what `in` or `back` left half done is not the CEO's change: saved files as they were, and our seats
    saved = {s["path"]: s["sha256"] for s in state["saved"]}
    dirty = [rel for rel in _dirty(project) if not rel.startswith((SEATS + "/", ".claude/atrio/tools/__pycache__/"))
             and (rel not in saved or _sha(_read(_at(project, rel))) != saved[rel])]
    if dirty:
        raise Stop("the checkout is not clean: %s; commit or remove these first (`git add -u` where git shows no "
                   "difference)" % ", ".join(dirty))
    head = _line(project, "rev-parse", "HEAD")
    undone = state.get("undo") and _holds(project, "merge-base", "--is-ancestor", state["undo"], head)
    before = after = head
    if not undone and _holds_the_move(state, head):
        plan, kept, lost = _undo_plan(state, head)
        if plan:
            after = _undo_commit(state, head, plan)
        state.update({"from": head, "undo": after, "kept": kept, "lost": lost})
        _no_links(project, _changed(_tree(project, head), _tree(project, after)), _tree(project, head))
    out("No program can see whether another window of this project is open: close each one.")
    if after != before:
        _no_hidden(state, before, after)
        saved = {s["path"]: s["sha256"] for s in state["saved"]}
        # git writes over an ignored file without a word: it is kept, then it makes room. Before the
        # record says that the way back began: a run broken off here finds nothing that it does not know
        for rel in _in_the_way(project, _tree(project, after), _tracked(project)):
            if not state.get("room"):
                state["room"] = True  # from here on a stop has changed the project
                save(state)
            data = _read(_at(project, rel))
            if saved.get(rel) != _sha(data):
                _keep_aside(state, rel, data)
            os.remove(_at(project, rel))
    state["state"] = "backing"
    save(state)
    restore_local(state)
    take_commit(state, before, after, False, out)
    restore_files(state)
    drop_seats(state)
    before_move = set(state["had"]) | set(_tree(project, state["old"]))
    lines = ["stays      %s: it was used or changed after the move" % rel for rel in state["kept"]]
    lines += ["goes       %s: it was changed after the move, and the old state wins; that text is in git, at %s" % (
        rel, state["from"]) for rel in state.get("lost", [])]
    lines += ["stays      %s: it came after the move" % rel for rel in sorted(set(_under_claude(project)) - before_move)]
    lines += ["aside      %s: a text of it that `back` did not put back lies in %s" % found
              for found in _still_aside(state)]
    state["state"] = "closed"  # after the last thing that can fail
    save(state)
    out("back       the old state is there again; nothing is pushed")
    for line in lines:
        out(line)
    out("what was there before each step lies in %s" % state["folder"])


# --------------------------------------------------------------------------------------------------------- command

def _stands(project):
    """What a stop leaves, where it came in the middle of a move. Without this line a stop changed nothing."""
    try:
        state = open_move(project) or {}
        step = "backing" if state.get("room") else state.get("state")
    except Exception:  # that was the stop
        return "the record of a move cannot be read: whether this project stands between two states is not known"
    return {"moving": "the move is begun and not finished: the project may stand between its old state and the new one",
            "backing": "the way back is begun and not finished: the project may stand between the new state and its old "
                       "one"}.get(step)


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description="Bring a project with roles of its own to ATRIO 2.10, and back.")
    parser.add_argument("command", choices=("start", "in", "back"))
    parser.add_argument("--project", help="the project root (default: the git root above the current folder)")
    parser.add_argument("--branch", help="start: the branch ATRIO is to work on, where the project must stand")
    try:
        args = parser.parse_args(argv)
        if (args.command == "start") != bool(args.branch):
            parser.error("start needs --branch, and no other command takes it")
    except SystemExit:
        return 2
    project = os.path.abspath(args.project) if args.project else ad.find_project(os.getcwd())
    if not project or not os.path.exists(os.path.join(project, ".git")):
        sys.stderr.write("atrio_bring: no git project found\n")
        return 2
    try:
        if args.command == "start":
            start(project, args.branch)
        else:
            (bring_in if args.command == "in" else back)(project)
        return 0
    except Stop as stop:
        print("STOP  %s" % stop)
    except OSError as exc:  # names a file, never its contents
        print("STOP  %s. The same command finishes what was begun" % exc)
    except Exception as exc:  # its message could quote a value of a file, so only its kind is shown
        line = exc.__traceback__
        while line.tb_next:
            line = line.tb_next
        print("STOP  the program failed (%s, line %d). `back` gives the old state" % (type(exc).__name__,
                                                                                      line.tb_lineno))
    note = _stands(project)
    if note:
        print("NOTE  %s" % note)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
