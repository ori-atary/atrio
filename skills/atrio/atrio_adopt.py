"""The mechanical part of /atrio's guard step: copy, record, compare, arm (brief atrio-20261214-1, lane 1b).

    python -I <this skill's folder>/atrio_adopt.py copy  [--project DIR] [--replace [--drop-own]]
    python -I <this skill's folder>/atrio_adopt.py keep  [--project DIR]
    python -I <this skill's folder>/atrio_adopt.py roles [--project DIR] [--replace]
    python -I <this skill's folder>/atrio_adopt.py drift [--project DIR]
    python -I <this skill's folder>/atrio_adopt.py own   [--project DIR]
    python -I <this skill's folder>/atrio_adopt.py arm   [--project DIR]
    python -I <this skill's folder>/atrio_adopt.py board [--project DIR] [--board DIR]
    python -I <this skill's folder>/atrio_adopt.py profile

  copy   puts the programs (the files of UNIT, in `tools/` beside this script) into the project's
         `.claude/atrio/tools/` and the standard, byte for byte, to `.claude/atrio/STANDARD.md`, and writes the
         upstream record beside the programs, `upstream.json`: the upstream repository, the release version, the commit
         where it can be read, the date, and a sha256 per file computed with CRLF folded to LF. Rules and programs
         move together or not at all: a write that fails puts every file back. A copy already there and equal is left
         as it is; one that differs is refused unless `--replace` (an upgrade, on the CEO's word). It refuses when git
         ignores any of them: the copy is tracked.
         A standard that is the project's own (`keep`) stays under `--replace` where the release changed no word of
         the rules, and the programs are renewed. Where the release's standard is another than the one it was made
         from, or the file was changed and nobody ran `keep`, `--replace` stops before anything is written;
         `--drop-own`, only with `--replace` and on the CEO's word, takes the release's standard.
  keep   records a change of the project's standard as its own, in `upstream.json`: the file's fingerprint, and under
         `own` the day and the fingerprint of the release's standard it was made from. A later change gets a new day;
         the release's text again takes `own` out. It writes that record and nothing else.
  roles  writes the six role pages, the five agents, `.claude/atrio.json` and `.claude/roleopt.json` from the
         templates in `templates/roles/` and the values in `.claude/atrio/roles.json`, which the window writes and
         which stays, so that a later release can fill the pages again; and the project's profile
         `.claude/atrio/PROFILE.md` from `templates/profile.md` and the same values (a profile that is there is never
         replaced). It comes after `copy`, whose files the pages name. All is written or nothing. A
         page that is there and differs stops it, unless `--replace`, which renews
         pages and agents and takes over their hook lines and a role page's part "This project" as they are. A
         settings file that is there is never changed; a key that it lacks, or holds with another value, is named. It
         refuses when git ignores a file. Where the project has a front page `BOARD.md` at its root and none in the
         board's folder, the pages and settings name that one as the CEO's page. The values, all ten keys, and one that may be left out; a value that goes
         into a settings file as it is means what the page named here says:
           name                what the commands begin with: lower-case letters, digits, single hyphens, at most 40
           title               the project's name as the pages write it, one line
           board               the board's folder, from the project's root
           integration_branch  a branch's name (docs/merge-tool.md)
           protected_branch    may be left out: the project's branch that takes pull requests only, its bare name
                               without origin/, where the roles work on another one; a worker may push to neither
                               (docs/merge-tool.md)
           required_check      a list of words (docs/merge-tool.md)
           risky               a list of patterns, may be empty (docs/merge-tool.md)
           paths               {class: [patterns]}, only what is added to the fixed lists; may be {}
                               (docs/path-classes.md)
           autocompact         the auto-compact setting, a whole number of tokens (docs/gauge-failures.md)
           models              {"worker": id, "reviewer": id, "helper": id}
           this_project        {"cto": [lines], "architect": [lines], "tl": [lines]}, for the part "This project" of
                               a page that is written anew; each may be left out
  drift  says first, in plain sentences for the CEO, whether ATRIO is here and as new as this machine's, or what is here
         in its place, and what is offered. Then a blank line, and two lines for the window: which kind the project is
         (on 2.10, on old ATRIO words, with roles of its own, a mix, or without a trio) and which words the machine has.
         Then it
         compares the project's copy with its record, and with this skill's own copy. Exit 0 only when every file
         equals the record. A file that the record does not name, because the project was set up before it was copied,
         is named and is no fail.
  own    shows what in the project is its own, in four lists, and judges nothing; it writes nothing. The pages: each
         role page, agent and command with its length, whether git holds it and where the word `hooks:` stands; on
         2.10 also the numbers of the lines that differ from the templates filled with the project's values. The ways
         of working: each other skill, each page of instructions and each check at GitHub, by its place. The
         settings: what atrio.json and roleopt.json hold beyond ATRIO's, all other settings, and each hook with a
         number, its place and whose it is. Of all this names and places only, never a value or a page's text, since a
         secret may stand there. What stands in the way of a move: a role page that git ignores; what the merge tool
         refuses at each merge (an atrio.json that it does not take, a sign it does not allow, a submodule in a
         governed place, an instruction file with an `@` that may be an import or with a `filter` or
         `working-tree-encoding` attribute); a hook or setting at which `arm` stops; a gauge of its own; records on
         another branch; other working copies. What it could not read or ask git, it says.
  arm    runs the copy's check `--before-arming` and goes on only on its exit 0; writes exactly what
         `--print-hooks` prints (the `PreToolUse` key into `.claude/settings.json`, the `hooks` block into each role
         skill's frontmatter), keeping every byte already in those files; then runs the check with no option and
         exits with its code: 0 means installed. It never rewrites a hook: one already there stops it at the gate.
  board  writes the pages that the roles read, from the templates in `templates/` beside this script, their gaps
         filled from `.claude/atrio/roles.json`; it comes after `roles`. On the board: the project file, the CEO's
         page, the list of finds, the order of the tasks (`tasks/BACKLOG.md`), one state file per role with the five
         parts of its hand-over, the form of a review record (in the board's `templates/` folder), and the folders
         for reviews and decisions. In `docs/`: the standing rules, the trust page, the glossary, the gauge's
         page, and the folders `notes/` and `consults/`. The board's folder is `--board`, else the `records` path in
         `.claude/atrio.json`, else `board`. A file already there is kept as it is, never replaced, so a project's own
         board is safe: a front page at the project root stays there and no second one is written. It stops, and
         writes nothing, where that folder is not the one in the values, and where `.claude/roleopt.json` has the
         words from before 2.10. It copies neither the form of a decision record nor the intake: the window reads
         those (see TEMPLATES below). It also appends the seat files' ignore rule to `.gitignore` when that is
         missing. It lists what it wrote and kept.
  profile writes the installation profile, `atrio/LOCAL.md` in the Claude Code config folder (CLAUDE_CONFIG_DIR, else
         ~/.claude), from `LOCAL.example.md` beside this script, with the interpreter that runs it filled in, as
         `install.py` does. It never edits a profile that exists (exit 0, says so), and stops when the interpreter is
         older than Python 3.13. A plugin install runs no installer, so /atrio runs this at the start of every run. It
         needs no project.

Exit codes: 0 done, 1 stopped (each reason printed), 2 usage error. Standard library only.
"""
import argparse
import collections
import datetime
import difflib
import hashlib
import importlib
import json
import os
import pathlib
import re
import subprocess
import sys
import unicodedata

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.realpath(os.path.abspath(__file__)))  # through the installer's link to the files
UNIT = ("atrio_guard.py", "atrio_paths.py", "merge.py", "premerge.py", "atrio_check.py", "atrio_asks.py",
        "atrio_log.py", "atrio_tasks.py", "record_review.py", "atrio_spend.py", "atrio_meeting.py")
COPY_DIR = (".claude", "atrio", "tools")
STANDARD = "STANDARD.md"  # beside this script; in the project one folder above the programs
RECORD = "upstream.json"
UPSTREAM = "https://github.com/ori-atary/atrio"
RELEASE_MARKER = ".atrio-release.json"  # the installer's, in the folder a release is extracted into
# a plugin's manifest, at the plugin's root two folders above this skill: Claude Code's, then OpenAI's portable one
PLUGIN_MANIFESTS = ((".claude-plugin", "plugin.json"), ("plugin.json",))
MIN_PYTHON = (3, 13)
PROFILE_HEADING = "## Values the tools read"
PLACEHOLDER = "<full path of the interpreter>"
TEMPLATES_DIR = "templates"
ROLES = ("cto", "architect", "tl")
# The templates, as a list: (file in templates/, where it goes, its path there, per role?). `where` is "board" (the
# board's folder), "project" (the project's root) or None (never copied by `board`: the window reads the file and
# writes from it). `intake.md` is read at the intake (brief atrio-20261216-2). A later template is one more entry.
# The form of a review record (brief atrio-20261214-11) sits in the board's `templates/` folder: the merge tool parses
# every .md file directly inside the reviews and decisions folders, so a template never goes in one of those.
TEMPLATES = (
    ("BACKLOG.md", "board", "BACKLOG.md", False),
    ("BOARD.md", "board", "BOARD.md", False),
    ("PROJECT.md", "board", "PROJECT.md", False),
    ("order.md", "board", "tasks/BACKLOG.md", False),
    ("state.md", "board", "state/{role}.md", True),
    ("architecture.md", "project", "docs/architecture.md", False),
    ("trust.md", "project", "docs/trust.md", False),
    ("glossary.md", "project", "docs/glossary.md", False),
    ("gauge.md", "project", "docs/gauge.md", False),
    ("decision.md", None, None, False),
    ("profile.md", None, None, False),  # written by `roles`, not by `board`
    ("review.md", "board", "templates/review.md", False),
    ("intake.md", None, None, False),
)
ROOT_PAGE = "BOARD.md"  # the CEO's page's name, at the root or in the board's folder
BOARD_FOLDERS = ("reviews", "decisions")
DOCS_FOLDERS = ("docs/notes", "docs/consults")  # the role pages name them
VALUES_FILE = ".claude/atrio/roles.json"
PROFILE_FILE = ".claude/atrio/PROFILE.md"
VALUE_KEYS = ("name", "title", "board", "integration_branch", "required_check", "autocompact", "models", "paths",
              "risky", "this_project")
OPTIONAL_KEYS = ("protected_branch",)  # the project's branch that takes pull requests only (docs/merge-tool.md)
MODELS = ("worker", "reviewer", "helper")
# (template in templates/roles/ without .md, its place in the project, a role page with a part "This project"?)
ROLE_PAGES = tuple((role + end, ".claude/skills/{name}-%s%s/SKILL.md" % (role, end), not end)
                   for role in ROLES for end in ("", "-oldtonew")) + tuple(
    (agent, ".claude/agents/{name}-%s.md" % agent, False)
    for agent in ("worker", "reviewer") + tuple(role + "-helper" for role in ROLES))
# under UPSTREAM: pages that a project's own pages name and that no project gets
UPSTREAM_PAGES = {"merge_tool_page": "docs/merge-tool.md", "gauge_failures_page": "docs/gauge-failures.md",
                  "seat_files_page": "docs/seat-files.md", "measured_page": "docs/consults/atrio-20261218-3.md"}
# The gauge's context plan, for the numbers on the project's docs/gauge.md: how far below the setting Claude Code
# compacts, the hand-over line below that, the short-step line below that. The gauge is another skill, which may lie
# elsewhere, so they stand here too; a test holds them equal to its `place_lines`.
PLAN_STEPS = (("compaction", 34_000), ("hand_over_line", 36_000), ("short_step_line", 50_000))
GIT_TIMEOUT = 30
CHECK_TIMEOUT = 600


class Stop(Exception):
    pass


def folded_sha256(path):
    """The sha256 of the file with CRLF folded to LF, so a Windows and a Unix checkout of one file agree."""
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read().replace(b"\r\n", b"\n")).hexdigest()


def _unit(name):
    """A module of the unit, from `tools/` beside this script. Imported when first needed, so a skill folder that
    lacks it still reaches copy's own message."""
    folder = os.path.join(HERE, "tools")
    sys.path.insert(0, folder)
    try:
        return importlib.import_module(name)
    finally:
        sys.path.remove(folder)


def _paths():
    """The unit's atrio_paths: it classes paths and runs git."""
    return _unit("atrio_paths")


def _git(args, cwd):
    try:
        done = _paths().run_git(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=GIT_TIMEOUT)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.decode("utf-8", "replace").strip() if done.returncode == 0 else None


def find_project(start):
    here = os.path.abspath(start)
    while not os.path.exists(os.path.join(here, ".git")):
        parent = os.path.dirname(here)
        if parent == here:
            return None
        here = parent
    return here


# ---------------------------------------------------------------------------------------------- where it came from

def installed_version(skill=HERE):
    """The `version:` line of RELEASE.md beside this script, or None."""
    try:
        with open(os.path.join(skill, "RELEASE.md"), encoding="utf-8") as handle:
            found = re.search(r"^version:[ \t]*(\S+)", handle.read(), re.M)
    except OSError:
        return None
    return found.group(1) if found else None


def origin(skill=HERE):
    """(how the skill was installed, the commit): from a release folder's marker, or from the checkout it is in."""
    marker = os.path.join(os.path.dirname(os.path.dirname(skill)), RELEASE_MARKER)
    try:
        with open(marker, encoding="utf-8") as handle:
            data = json.load(handle)
        return "release %s" % data.get("tag"), data.get("commit")
    except (OSError, ValueError, AttributeError):
        pass
    for parts in PLUGIN_MANIFESTS:
        try:
            with open(os.path.join(os.path.dirname(os.path.dirname(skill)), *parts), encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and data.get("name") == "atrio":
            return "plugin %s" % data.get("version"), None  # the plugin cache is no ATRIO checkout
    commit = _git(["rev-parse", "HEAD"], skill)
    if commit is None:
        return "unknown", None
    dirty = _git(["status", "--porcelain", "--", "."], os.path.join(skill, "tools"))
    return "checkout" + (" with uncommitted changes in skills/atrio/tools" if dirty else ""), commit


def record(skill=HERE, today=None):
    how, commit = origin(skill)
    return {"upstream": UPSTREAM, "version": installed_version(skill), "installed_from": how, "commit": commit,
            "date": (today or datetime.date.today()).isoformat(),
            "hash": "sha256 of each file with CRLF folded to LF",
            "files": {name: folded_sha256(os.path.join(skill, "tools", name)) for name in UNIT},
            # a key of its own: an older version of this script reads `files` as the programs
            "rules": {STANDARD: folded_sha256(os.path.join(skill, STANDARD))}}


# --------------------------------------------------------------------------------------------------- the profile

def config_dir():
    """The Claude Code config folder: CLAUDE_CONFIG_DIR, else ~/.claude (as install.py and the gauge resolve it)."""
    return os.path.abspath(os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude"))


def profile_values(text):
    """The parsed json block under PROFILE_HEADING, or None (the same reading as install.py's)."""
    i = text.find(PROFILE_HEADING)
    if i < 0:
        return None
    m = re.search(r"^```json[ \t]*\r?\n(.*?)^```", text[i:], re.S | re.M)
    if not m:
        return None
    try:
        v = json.loads(m.group(1))
    except ValueError:
        return None
    return v if isinstance(v, dict) else None


def render_profile(example_text, python_path):
    """The example with the interpreter filled in (the same output as install.py's render_profile)."""
    if example_text.count(PLACEHOLDER) != 1:
        raise Stop("the example profile must hold the interpreter placeholder exactly once")
    out = example_text.replace(PLACEHOLDER, json.dumps(python_path)[1:-1])
    v = profile_values(out)
    if v is None or v.get("python") != python_path:
        raise Stop("the example profile has no valid values block")
    return out


def profile(skill=HERE, cfg=None, python_path=None, version=None, out=print):
    """Write <config>/atrio/LOCAL.md from the example when there is none. Returns the profile's path."""
    version = version or tuple(sys.version_info[:2])
    if tuple(version) < MIN_PYTHON:
        raise Stop("this is Python %d.%d; ATRIO needs %d.%d or later: install it, then run this again with it"
                   % (tuple(version) + MIN_PYTHON))
    path = os.path.join(cfg or config_dir(), "atrio", "LOCAL.md")
    if os.path.lexists(path):
        out("kept      %s (a profile exists; it is never edited here)" % path)
    else:
        with open(os.path.join(skill, "LOCAL.example.md"), encoding="utf-8") as handle:
            text = render_profile(handle.read(), python_path or os.path.abspath(sys.executable))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "x", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        out("written   %s (fill in its placeholders before the first role starts)" % path)
    return path


# ------------------------------------------------------------------------------------------------------ the copy

def parts(skill=HERE):
    """What the copy holds: (key in the record, name, the skill's file, its place in the project with /)."""
    folder = "/".join(COPY_DIR)
    return [("files", n, os.path.join(skill, "tools", n), folder + "/" + n) for n in UNIT] + [
        ("rules", STANDARD, os.path.join(skill, STANDARD), "/".join(COPY_DIR[:-1] + (STANDARD,)))]


# ------------------------------------------------------------------------------------- the project's own standard

def own_standard(rec):
    """What the record says of a standard that is the project's own: {"date", "release"}, or None. `release` is the
    fingerprint of the release's standard that it was made from. Only the standard can stand under `own`, never a
    program: any other form refuses."""
    if not isinstance(rec, dict) or "own" not in rec:
        return None
    own_key, rules = rec["own"], rec.get("rules")
    entry = own_key.get(STANDARD) if isinstance(own_key, dict) and set(own_key) == {STANDARD} else None
    if not (isinstance(entry, dict) and set(entry) == {"date", "release"} and isinstance(rules, dict)
            and isinstance(rules.get(STANDARD), str)
            and isinstance(entry["date"], str) and re.fullmatch(r"\d{4}-\d\d-\d\d", entry["date"])
            and isinstance(entry["release"], str) and re.fullmatch(r"[0-9a-f]{64}", entry["release"])):
        raise Stop("%s: the key own can't be read; nothing was written. Put the record back from git, or mend it by "
                   "hand" % "/".join(COPY_DIR + (RECORD,)))
    return entry


def _own_words(entry, skill):
    theirs = os.path.join(skill, STANDARD)
    still = os.path.isfile(theirs) and folded_sha256(theirs) == entry["release"]
    return "the project's own since %s; this skill's standard is %s the one it was made from" % (
        entry["date"], "still" if still else "another than")


def _records_the_standard(rec):
    """The copy's record can say whether the project's standard was changed."""
    return (isinstance(rec, dict) and isinstance(rec.get("files"), dict) and isinstance(rec.get("rules"), dict)
            and isinstance(rec["rules"].get(STANDARD), str))


def keep(project, today=None, out=print):
    """Record a change of the project's standard as the project's own. It writes that record and nothing else."""
    standard = "/".join(COPY_DIR[:-1] + (STANDARD,))
    record_rel = "/".join(COPY_DIR + (RECORD,))
    path, record_path = (os.path.join(project, *rel.split("/")) for rel in (standard, record_rel))
    rec = _read_json(record_path)
    if not _records_the_standard(rec):
        raise Stop("%s is not there, or does not record the standard; nothing was written. Run `copy` first"
                   % record_rel)
    if not os.path.isfile(path):
        raise Stop("%s is not there; nothing was written. Put it back from git" % standard)
    entry = own_standard(rec)
    refuse_ignored(project, [standard, record_rel])
    mine = folded_sha256(path)
    if mine == rec["rules"][STANDARD]:
        out("unchanged  %s (%s)" % (record_rel, "the project's own since %s" % entry["date"] if entry
                                    else "the standard is the release's"))
        return
    release = entry["release"] if entry else rec["rules"][STANDARD]
    new = dict(rec, rules={STANDARD: mine})
    new.pop("own", None)
    if mine != release:
        new["own"] = {STANDARD: {"date": (today or datetime.date.today()).isoformat(), "release": release}}
    write_all([(record_path, (json.dumps(new, indent=2) + "\n").encode("utf-8"))], "the record")
    out("written    %s (%s)" % (record_rel, "the standard is the project's own" if "own" in new else
                                "the standard is the release's again"))


def _standard_to_keep(project, old, replace, drop_own, skill):
    """The entry under `own` when the project's standard stays in this run; None when the release's goes there. Stops
    where a change of the project's would be taken away unseen."""
    entry = own_standard(old)
    standard = "/".join(COPY_DIR[:-1] + (STANDARD,))
    path = os.path.join(project, *standard.split("/"))
    way = "--replace --drop-own, only on the CEO's word, takes the release's standard; the project's stays in git"
    if not os.path.isfile(path):
        if entry and not drop_own:
            raise Stop("%s is recorded as the project's own and is not there; nothing was written. Put it back from "
                       "git. %s" % (standard, way))
        return None
    mine, theirs = folded_sha256(path), folded_sha256(os.path.join(skill, STANDARD))
    if mine == theirs:  # without --replace a file that differs has stopped the copy already
        return None
    if drop_own:
        if _git(["ls-files", "--error-unmatch", standard], project) is None or _git(
                ["diff", "--quiet", "HEAD", "--", standard], project) is None:
            raise Stop("git does not hold %s as it is, so --drop-own would lose it; nothing was written: commit it "
                       "first" % standard)
        return None
    if not _records_the_standard(old):
        raise Stop("%s is not there, or does not record the standard, so nothing says whether the project changed %s; "
                   "nothing was written. Put the record back from git, or %s"
                   % ("/".join(COPY_DIR + (RECORD,)), standard, way))
    if mine != old["rules"][STANDARD]:
        raise Stop("%s was changed and nobody ran `keep`, so --replace would take the change away; nothing was "
                   "written. Commit it and run `keep`, or %s" % (standard, way))
    if entry and entry["release"] != theirs:
        raise Stop("%s is the project's own since %s, made from another standard than this release's, so the new "
                   "rules would be missing beside the new programs; nothing was written. %s. Then put the change into "
                   "the new text and run `keep`" % (standard, entry["date"], way))
    return entry


def copy(project, replace=False, skill=HERE, out=print, drop_own=False):
    if drop_own and not replace:
        raise Stop("--drop-own goes with --replace; nothing was written")
    held = parts(skill)
    missing = [os.path.relpath(source, skill).replace(os.sep, "/") for _k, _n, source, _r in held
               if not os.path.isfile(source)]
    if missing:
        raise Stop("this skill's folder lacks %s: reinstall ATRIO" % ", ".join(missing))
    there = {rel: os.path.join(project, *rel.split("/")) for _k, _n, _s, rel in held}
    same = {rel: os.path.isfile(there[rel]) and folded_sha256(there[rel]) == folded_sha256(source)
            for _k, _n, source, rel in held}
    differ = [name for _k, name, _s, rel in held if not same[rel] and os.path.isfile(there[rel])]
    if differ and not replace:
        raise Stop("the project's copy differs from this skill's in %s; nothing was written. Replacing it is an "
                   "upgrade: run again with --replace on the CEO's word" % ", ".join(differ))
    path = os.path.join(project, *COPY_DIR, RECORD)
    old = _read_json(path)
    kept = _standard_to_keep(project, old, replace, drop_own, skill)
    standard = "/".join(COPY_DIR[:-1] + (STANDARD,))
    refuse_ignored(project)
    changes = []
    for _k, _n, source, rel in held:
        if not same[rel] and not (kept and rel == standard):
            with open(source, "rb") as handle:
                changes.append((there[rel], handle.read()))
    new = record(skill)
    if kept:
        new["rules"], new["own"] = old["rules"], old["own"]
    recorded = isinstance(old, dict) and all(old.get(k) == new.get(k) for k in (
        "upstream", "version", "installed_from", "commit", "files", "rules", "own"))
    if not recorded:  # last, so that a run that was cut off leaves a record that does not fit, which drift names
        changes.append((path, (json.dumps(new, indent=2) + "\n").encode("utf-8")))
    os.makedirs(os.path.join(project, *COPY_DIR), exist_ok=True)
    write_all(changes, "a file of the copy")
    for _k, _n, _s, rel in held:
        if kept and rel == standard:
            out("kept       %s (the project's own since %s; this release changed no word of the rules)"
                % (rel, kept["date"]))
        else:
            out("%s  %s" % ("unchanged" if same[rel] else "copied   ", rel))
    out("unchanged  .claude/atrio/tools/%s" % RECORD if recorded else
        "written    .claude/atrio/tools/%s (version %s, %s, commit %s)"
        % (RECORD, new["version"], new["installed_from"], new["commit"]))


def refuse_ignored(project, rels=None):
    """Stop when git would ignore one of `rels` (default: the copy and its record): each must be tracked."""
    rels = rels or [p[3] for p in parts()] + ["/".join(COPY_DIR + (RECORD,))]
    ignored = [rel for rel in rels if _git(["check-ignore", "-q", rel], project) is not None]
    if ignored:
        raise Stop("git ignores %s: what is written here must be tracked. Narrow the ignore rule so it names "
                   ".claude/atrio/seats/ only, on the CEO's word" % ", ".join(ignored))


def drift(project, skill=HERE, out=print):
    """Says first where the project stands. True when every file of the project's copy equals its record."""
    where_it_stands(project, skill, out)
    dest = os.path.join(project, *COPY_DIR)
    rec = _read_json(os.path.join(dest, RECORD))
    if not isinstance(rec, dict) or not isinstance(rec.get("files"), dict):
        out("FAIL  .claude/atrio/tools/%s: absent or unreadable" % RECORD)
        return False
    out("recorded: version %s, %s, commit %s, %s" % (rec.get("version"), rec.get("installed_from"),
                                                    rec.get("commit"), rec.get("date")))
    out("this skill: version %s" % installed_version(skill))
    good, entry = True, None
    try:
        entry = own_standard(rec)
    except Stop as stop:
        out("FAIL  %s" % str(stop).replace("; nothing was written", ""))
        good = False
    for key, name, theirs, rel in parts(skill):
        path = os.path.join(project, *rel.split("/"))
        hashes = rec.get(key) if isinstance(rec.get(key), dict) else {}
        if key == "rules" and name not in hashes:
            out("--    %s: not in this record (the project was set up before the standard was copied into it)" % name)
            continue
        if not os.path.isfile(path) and name not in hashes:
            out("--    %s: not in this copy (this skill's is newer)" % name)
            continue
        if not os.path.isfile(path):
            out("FAIL  %s: absent" % name)
            good = False
            continue
        mine = folded_sha256(path)
        ok = mine == hashes.get(name)
        good = good and ok
        upstream = "equals this skill's" if os.path.isfile(theirs) and folded_sha256(theirs) == mine \
            else "differs from this skill's"
        if key == "rules" and entry:
            upstream = _own_words(entry, skill)
        out("%s  %s: %s the record; %s" % ("ok  " if ok else "FAIL", name, "equals" if ok else "differs from",
                                          upstream))
    return good


# ------------------------------------------------------------------------------------------- where a project stands

ROLE_SUFFIXES = ("cto", "architect", "tl", "team-lead", "orchestrator")
# how the role pages from before 2.10 and of 2.10 point at the rules; a page of the project's own that only mentions
# them in passing counts too, and makes a mix: the careful answer
_NAMES_STANDARD = re.compile(r"atrio/STANDARD\.md|\bSTANDARD(?:\.md)?`?[ \t]*\u00a7|\bATRIO(?:'s)? standard\b")
OWN_REPOSITORY = "skills/atrio/STANDARD.md"  # only ATRIO's own repository holds the standard there
# What the CEO is told first, before anything else: one text for each branch, without a word from inside the program.
FIRST = {
    "same": "ATRIO is set up here, and it is as new as the one on this machine: release {here}. What would you like "
            "to change?",
    "older": "ATRIO is set up here, but it is older than the one on this machine: release {here} here, the newer "
             "release {machine} on this machine. Shall I show you what an update would change? Nothing changes before "
             "you have seen it and said yes.",
    "other files": "ATRIO is set up here with the same number as on this machine, release {here}, but some of ATRIO's "
                   "own files are not the same. I can't tell which of the two is newer. Shall I show you what an "
                   "update from this machine would change? Nothing changes before you have seen it and said yes.",
    "newer": "ATRIO is set up here, and it is newer than the one on this machine: release {here} here, the older "
             "release {machine} on this machine. It probably came from another computer. Nothing has to change in the "
             "project; the ATRIO on this machine has to be renewed first. Shall I tell you how?",
    "machine": "ATRIO is set up here, but I can't tell whether it is as new as the one on this machine: that one does "
               "not say which release it is. Nothing has to change in the project; the ATRIO on this machine has to "
               "be installed again first. Shall I tell you how?",
    "in part": "ATRIO is set up here, but a piece of it is missing or damaged: {what}. Shall I look at how it can be "
               "put back? Nothing changes before you have seen it and said yes.",
    "on old ATRIO words": "An old ATRIO, from before release 2.10, is set up here. Its roles read ATRIO's rules from "
                          "this machine, and today's rules do not fit them. The step from it to today's ATRIO is not "
                          "built yet, so this machine needs the release that the project was set up with. Shall I "
                          "tell you how to go back to it?",
    "with roles of its own": "This project has a team of its own: {what}. ATRIO can take its place, if you want that. "
                             "Your work stays as it is, and your old board stays too, beside a new one. The pages of "
                             "these roles would be replaced, you decide on each other page and setting, and there is "
                             "a way back. Shall I show you what would change? Nothing changes before you have seen it "
                             "and said yes.",
    "a mix": "Something of an old ATRIO is here, and something of the project's own: {what}. The step from that to "
             "today's ATRIO is not built yet, so there is nothing that I can offer, and I change nothing.",
    "unclear": "I can't say yet how this project stands: {what}. That has to be put right first. Shall I show you the "
               "place? Nothing changes before you have seen it and said yes.",
    "ways": "There is no ATRIO here, and I found no team by the usual names, but there are ways of working: {what}. "
            "None of these is taken away or replaced. Shall I set ATRIO up beside them? I ask a few questions and "
            "show you every file first. Nothing changes before you have seen them and said yes.",
    "nothing": "There is no ATRIO here, and I found no team and no way of working. Shall I set ATRIO up? I ask a few "
               "questions and show you every file first. Nothing changes before you have seen them and said yes.",
    "itself": "This is the repository that ATRIO itself is made in, so there is nothing to set up or to update. Which "
              "of its own rules would you like to change?",
}
PIECES = {"programs": "its programs", "rules": "its rules", "values": "the answers from its setup",
          "roles": "the pages of its roles", "hand-over": "the setting that hands a full window over",
          "merges": "the setting for merges and the guard", "guard": "the lines that start its guard",
          "profile": "the page on how this project is built and tested", "board": "its board"}


def _files(project, rel, pattern):
    """The files below `rel` that match `pattern`, as sorted paths from the project's root with /."""
    base = pathlib.Path(project, *rel.split("/"))
    return sorted(p.relative_to(project).as_posix() for p in base.glob(pattern) if p.is_file())


def _is_role(name):
    """A role's name, whole or after a hyphen or an underscore: `p-tl` is one, `kubectl` is not."""
    return any(name == role or name.endswith(("-" + role, "_" + role)) for role in ROLE_SUFFIXES)


def role_page_files(project):
    """The role pages: a skill or a command whose name ends like a role's."""
    skills = [r for r in _files(project, ".claude/skills", "*/SKILL.md") if _is_role(r.split("/")[-2])]
    commands = [r for r in _files(project, ".claude/commands", "**/*.md") if _is_role(r.split("/")[-1][:-3])]
    return skills + commands


def _page_text(project, rel):
    """The page's text, or None when it cannot be read as UTF-8."""
    try:
        with open(os.path.join(project, *rel.split("/")), "rb") as handle:
            return handle.read().decode("utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return None


def _counted(number, word):
    return "%d %s%s" % (number, word, "" if number == 1 else "s")


def project_kind(project):
    """(the kind, what says so). It goes by four marks: "words": "2.10" in roleopt.json, the project's own standard,
    its values file, and in each role page the part "This project"."""
    if _is_itself(project):
        return "a mix", "this is ATRIO's own repository: its standard lies at %s" % OWN_REPOSITORY
    damaged, settings = [], {}
    for rel in (".claude/atrio.json", ".claude/roleopt.json"):
        path = os.path.join(project, *rel.split("/"))
        if os.path.lexists(path):
            settings[rel] = _read_json(path)
            if not isinstance(settings[rel], dict):
                damaged.append(rel)
    standard = "/".join(COPY_DIR[:-1] + (STANDARD,))
    there = {rel: os.path.lexists(os.path.join(project, *rel.split("/"))) for rel in (standard, VALUES_FILE)}
    if there[standard] and not os.path.isfile(os.path.join(project, *standard.split("/"))):
        damaged.append(standard)
    if there[VALUES_FILE]:
        try:
            role_values(project)
        except Stop as stop:
            damaged.append(getattr(stop, "named", None) or str(stop).replace("; nothing was written", ""))
    pages = {rel: _page_text(project, rel) for rel in role_page_files(project)}
    damaged += [rel for rel, text in pages.items() if text is None]
    if damaged:
        return "a mix", "damaged: " + "; ".join(damaged)
    if not pages and ".claude/atrio.json" not in settings:
        return "without a trio", "no role page and no .claude/atrio.json"
    words = (settings.get(".claude/roleopt.json") or {}).get("words") == "2.10"
    without = [rel for rel, text in pages.items() if not _PART.search(text)]
    counted = _counted(len(pages), "role page")
    if words and all(there.values()) and pages and not without:
        return "on 2.10", counted
    if pages and not words and not any(there.values()) and len(without) == len(pages):
        naming = sum(1 for text in pages.values() if _NAMES_STANDARD.search(text))
        if naming == len(pages):
            return "on old ATRIO words", counted + "; each names ATRIO's standard"
        if not naming:
            return "with roles of its own", counted + "; none names ATRIO's standard"
        return "a mix", "%s; %d of them %s ATRIO's standard" % (counted, naming, "names" if naming == 1 else "name")
    missing = [] if words else ['"words": "2.10" in .claude/roleopt.json']
    missing += [rel for rel in there if not there[rel]]
    if not pages:
        missing.insert(0, "a role page")
    elif without:
        missing.append('the part "This project" in %s' % ", ".join(without))
    return "a mix", "missing: " + "; ".join(missing)


def machine_words(skill=HERE):
    """The words this machine has: from the first line of the installed standard, never from the release number."""
    sys.path.insert(0, HERE)
    try:
        reader = importlib.import_module("standard_version")
    finally:
        sys.path.remove(HERE)
    return reader.version_in(reader.first_line(os.path.join(skill, STANDARD))) or "unknown"


def _number(version):
    """A release's number as three whole numbers, or None."""
    found = re.fullmatch(r"(\d+)\.(\d+)(?:\.(\d+))?", str(version))
    return tuple(int(part or 0) for part in found.groups()) if found else None


def how_new(project, skill=HERE):
    """The project's ATRIO beside this machine's: "same", "older", "newer", "other files" (the same number, and nobody
    can tell which is newer), "machine" (this machine's has no number), or None where the project's record does not say.
    The number alone is not enough: a machine that runs from a checkout keeps it while the files change."""
    rec = _read_json(os.path.join(project, *COPY_DIR, RECORD))
    theirs, ours = _number(rec.get("version") if isinstance(rec, dict) else None), _number(installed_version(skill))
    try:
        entry = own_standard(rec)
    except Stop:  # `drift` says below what is wrong with it
        return None
    if theirs is None or ours is None:
        return "machine" if theirs else None
    if theirs != ours:
        return "older" if theirs < ours else "newer"
    for key, _name, source, rel in parts(skill):
        if not os.path.isfile(source):  # the machine's own is not whole: that says nothing of the project
            continue
        path = os.path.join(project, *rel.split("/"))
        if key == "rules" and entry:
            mine = entry["release"]
        else:
            mine = folded_sha256(path) if os.path.isfile(path) else None
        if mine != folded_sha256(source):
            return "other files"
    return "same"


def _is_itself(project):
    return os.path.isfile(os.path.join(project, *OWN_REPOSITORY.split("/")))


def _set_up_here(project):
    """A mark that only this command leaves: the project's standard or its values file. The words in roleopt.json are
    none: /compaction-roleopt writes them too, for a team that has nothing to do with ATRIO."""
    return any(os.path.lexists(os.path.join(project, *rel.split("/")))
               for rel in ("/".join(COPY_DIR[:-1] + (STANDARD,)), VALUES_FILE))


def _pages_gone(project, values):
    """(is a page of a role or an agent gone, is one of the board's) of those that `roles` and `board` write."""
    gone = [not os.path.isfile(os.path.join(project, *rel.format(name=values["name"]).split("/")))
            for _template, rel, _role_page in ROLE_PAGES]
    try:
        there = os.path.isfile(os.path.join(project, ".claude", "atrio.json"))
        folder = board_folder(project, None if there else values["board"])
    except Stop:  # the board lies on another branch, or atrio.json is damaged, which has a name of its own
        return any(gone), False
    board_pages = [front_page(project, folder)] + [
        "%s/%s" % (folder, path.format(role=role)) for name, where, path, _per_role in TEMPLATES
        if where == "board" and name != ROOT_PAGE for role in ROLES]
    return any(gone), any(not os.path.isfile(os.path.join(project, *rel.split("/"))) for rel in board_pages)


def _guard_half_started(project, texts):
    """Do only some of the places start the guard? `arm` writes its lines into the settings and into each role page."""
    starts = [any(hook["whose"] == "guard" and hook["file"] == ".claude/settings.json"
                  for hook in settings_hooks(project))]
    starts += ["atrio_guard.py" in text.split("\n---", 1)[0] for text in texts if text]
    return any(starts) and not all(starts)


def missing_pieces(project, skill=HERE):
    """The pieces of a project's ATRIO that are not there or cannot be used, as keys of PIECES. It judges ATRIO's own
    pages only, by the name in the values. A standard that was changed is no damage: a CEO may do that."""
    found, folder = [], os.path.join(project, *COPY_DIR)
    rec = _read_json(os.path.join(folder, RECORD))
    files = rec.get("files") if isinstance(rec, dict) else None
    if not isinstance(files, dict) or any(not os.path.isfile(os.path.join(folder, name))
                                          or folded_sha256(os.path.join(folder, name)) != sha
                                          for name, sha in files.items()):
        found.append("programs")
    if not os.path.isfile(os.path.join(project, *COPY_DIR[:-1], STANDARD)):
        found.append("rules")
    page_gone = board_gone = False
    try:
        values = role_values(project)
        texts = [_page_text(project, rel.format(name=values["name"])) for _t, rel, role_page in ROLE_PAGES if role_page]
        # a page that an older project lacks may be new in this release: the update brings it, and it is not missing
        if isinstance(rec, dict) and rec.get("version") == installed_version(skill):
            page_gone, board_gone = _pages_gone(project, values)
    except Stop:  # without the values nobody knows the pages' names
        found.append("values")
        texts = [""] if not role_page_files(project) else []
    if page_gone or not all(text and _PART.search(text) for text in texts):
        found.append("roles")
    settings = _read_json(os.path.join(project, ".claude", "roleopt.json"))
    if not (isinstance(settings, dict) and settings.get("words") == "2.10"):
        found.append("hand-over")
    if not isinstance(_read_json(os.path.join(project, ".claude", "atrio.json")), dict):
        found.append("merges")
    if _guard_half_started(project, texts):
        found.append("guard")
    if not os.path.isfile(os.path.join(project, *PROFILE_FILE.split("/"))):
        found.append("profile")
    if board_gone:
        found.append("board")
    return found


def instruction_files(project):
    """Each page of instructions in any folder, by the merge tool's names; at the root also one that git ignores."""
    names, fold = _unit("merge")._INSTRUCTION_FILES, _unit("merge")._FOLD
    rels = set(_git_list(project, "--cached", "--others", "--exclude-standard") or [])
    listed = {rel.translate(fold) for rel in rels}  # on Windows `claude.md` answers to `CLAUDE.md` too
    rels |= {rel for rel in ("CLAUDE.md", ".claude/CLAUDE.md", "CLAUDE.local.md", "AGENTS.md")
             if rel.translate(fold) not in listed}
    return sorted(rel for rel in rels if rel.split("/")[-1].translate(fold) in names
                  and os.path.isfile(os.path.join(project, *rel.split("/"))))


def ways_of_working(project):
    """{what: the files} of what a project works with and that is no team."""
    roles = set(role_page_files(project) + handover_pages(project))
    found = {
        "skill": [r for r in _files(project, ".claude/skills", "*/SKILL.md") if r not in roles],
        "command": [r for r in _files(project, ".claude/commands", "**/*.md") if r not in roles],
        "agent": _files(project, ".claude/agents", "**/*.md"),
        "rule": _files(project, ".claude/rules", "**/*.md"),
        "page of instructions": instruction_files(project),
        "check at GitHub": _files(project, ".github/workflows", "*.y*ml")}
    return {what: rels for what, rels in found.items() if rels}


def _called(rels):
    """What the CEO calls them: a skill by its folder, each other file without its ending."""
    return sorted({rel.split("/")[-2] if rel.endswith("/SKILL.md") else rel.split("/")[-1].rpartition(".")[0]
                   for rel in rels})


def _joined(names):
    return " and ".join(filter(None, [", ".join(names[:-1]), names[-1]]))


def _named_ways(ways):
    lines = []
    for what, rels in ways.items():
        names = _called(rels)  # two files of one name are shown once and counted twice
        counted = _counted(len(rels), what) if " " not in what else "%d %s" % (
            len(rels), what if len(rels) == 1 else what.replace(" ", "s ", 1))
        lines.append(counted + ("" if what == "page of instructions" else " (%s%s)" % (
            ", ".join(names[:3]), " and more" if len(names) > 3 else "")))
    return ", ".join(lines)


def _two_halves(pages):
    """Who of a team works by an old ATRIO's rules, and who does not."""
    old = _called(rel for rel, text in pages.items() if _NAMES_STANDARD.search(text))
    rest = _called(rel for rel, text in pages.items() if not _NAMES_STANDARD.search(text))
    return ("%s %s by ATRIO's rules, read from this machine, and today's rules do not fit an old team; %s %s by other "
            "rules" % (_joined(old), "works" if len(old) == 1 else "work", _joined(rest),
                       "works" if len(rest) == 1 else "work"))


def first_answer(project, skill=HERE):
    """What whoever typed /atrio is told before anything else. It goes by `project_kind` and by the reason that gives."""
    (kind, why), what = project_kind(project), ""
    rec = _read_json(os.path.join(project, *COPY_DIR, RECORD))
    here, machine = rec.get("version") if isinstance(rec, dict) else None, installed_version(skill)
    pages = {rel: _page_text(project, rel) for rel in role_page_files(project)}
    if _is_itself(project):
        branch = "itself"
    elif _set_up_here(project):  # whatever else is in it: a page of its own with a role's name is no damage
        missing = missing_pieces(project, skill)
        branch = "in part" if missing else how_new(project, skill)
        if branch is None:  # the record is there, and does not say what it must
            branch, missing = "in part", ["programs"]
        what = ", ".join(PIECES[piece] for piece in missing)
    elif kind == "without a trio":
        ways = ways_of_working(project)
        branch, what = ("ways", _named_ways(ways)) if ways else ("nothing", "")
    elif why.startswith("damaged: "):
        branch, what = "unclear", "a page or a setting in it can't be read"
    elif why.startswith("missing: "):
        branch, what = "unclear", "some signs of ATRIO are here, and others are missing"
    else:
        branch, what = kind, _two_halves(pages) if kind == "a mix" else _joined(_called(pages))
    return FIRST[branch].format(here=here, machine=machine, what=what)


def where_it_stands(project, skill=HERE, out=print):
    """The first answer, a blank line, and then two lines for the window that reads it out."""
    out(first_answer(project, skill))
    out("")
    out("this project: %s (%s)" % project_kind(project))
    out("this machine: ATRIO's words %s (%s)" % (machine_words(skill), origin(skill)[0]))


# ------------------------------------------------------------------------------------------ what is the project's own

# No value of a settings file is shown, no word of a hook's command and no text of a page: a secret may stand there, and
# which word is harmless cannot be told for certain. So a hook has a number, a place and an owner, a page has lines.
# It is ATRIO's only when its whole command is one of these: one that does something else besides is the project's own.
_GUARD_COMMAND = re.compile(r'"\$ATRIO_PY" -I "\$CLAUDE_PROJECT_DIR/(?:\.claude/atrio/)?tools/atrio_guard\.py" '
                            r'(?:session|role [a-z0-9-]+) \|\| exit 2')
# the two commands of skills/compaction-roleopt/SKILL.md, for the shared gauge
_GAUGE_COMMAND = re.compile(
    r'p="[^"$`;]*"; \[ -x "\$p" \] \|\| \{ echo "roleopt: interpreter \$p not found" >&2; exit 1; \}; '
    r'"\$p" -I "[^"$`;]*(?:compaction-roleopt|atrio[/\\]+gauge)[/\\]+roleopt_gauge\.py" '
    r'(?:pre-compact --may-hold; c=\$\?; \[ \$c -eq 75 \] && exit 2; \[ \$c -eq 0 \] \|\| exit 1'
    r'|[a-z-]+ \|\| exit 1)')
_SHARED_GAUGE = re.compile(r"(?:compaction-roleopt|atrio[/\\]+gauge)[/\\]+roleopt_gauge\.py")
# the words that a matcher may be made of to be shown: tools, and what starts a session or a compaction
_MATCHER = re.compile(r"\*|(?:%s)(?:\|(?:%s))*" % ((
    "Agent|Task|Bash|PowerShell|Edit|MultiEdit|Write|NotebookEdit|Read|Glob|Grep|WebFetch|WebSearch|SendMessage|Skill|"
    "startup|resume|clear|compact|manual|auto",) * 2))
_HOOK_TYPES = ("http", "prompt", "agent", "mcp_tool")
_SETTINGS_FILES = (".claude/settings.json", ".claude/settings.local.json")


def _hooks_of_settings(data):
    """[(place, event, matcher, type, command, whole)] of a settings file's `hooks`; `whole` is all of the entry but
    its place: the event, its group but the group's other hooks, and the hook."""
    events = data.get("hooks") if isinstance(data, dict) else None
    found = []
    for event, groups in (events.items() if isinstance(events, dict) else []):
        for at, group in enumerate(groups if isinstance(groups, list) else [groups], 1):
            entries = group.get("hooks") if isinstance(group, dict) else None
            for number, entry in enumerate(entries if isinstance(entries, list) else [None], 1):
                entry = entry if isinstance(entry, dict) else {}
                rest = {k: v for k, v in group.items() if k != "hooks"} if isinstance(group, dict) else group
                found.append(("%s, group %d, hook %d" % (event, at, number), event,
                              group.get("matcher") if isinstance(group, dict) else None,
                              entry.get("type", "command"), entry.get("command"), [event, rest, entry]))
    return found


def settings_hooks(project):
    """The hooks of the project's settings files, numbered from 1. Those in a page are not taken apart: `_own_pages`
    says where the word stands, and `_stops_arm` what the setup's check says of it."""
    hooks = []
    for rel in _SETTINGS_FILES:
        data = _read_json(os.path.join(project, *rel.split("/")))
        for place, event, matcher, kind, command, whole in _hooks_of_settings(data):
            text = command if isinstance(command, str) else ""
            whose = "guard" if _GUARD_COMMAND.fullmatch(text) else "gauge" if _GAUGE_COMMAND.fullmatch(text) else None
            hooks.append({"number": len(hooks) + 1, "file": rel, "place": place, "event": event, "matcher": matcher,
                          "type": kind, "text": text, "whose": whose, "whole": whole})
    return hooks


def _hook_line(hook):
    line = "  %d. %s, %s" % (hook["number"], hook["file"], hook["place"])
    if hook["matcher"] is not None:
        known = isinstance(hook["matcher"], str) and _MATCHER.fullmatch(hook["matcher"])
        line += ", matcher %s" % hook["matcher"] if known else ", with a matcher"
    if hook["type"] in _HOOK_TYPES:
        line += ", type %s" % hook["type"]
    return line + (": the %s's" % hook["whose"] if hook["whose"] else ": not ATRIO's, read it there")


def _names(value, at=""):
    """The names of a settings file's keys, at any depth of its objects, never a value."""
    if not isinstance(value, dict) or not value:
        return [at] if at else []
    return [name for key, inner in value.items() for name in _names(inner, "%s.%s" % (at, key) if at else key)]


def _beyond(have, want, at=""):
    """The names of what `have` holds beyond `want`, at any depth, never a value: `_apart` asked the other way round."""
    lines = []
    for key, value in have.items():
        if key not in want:
            lines += _names(value, at + key)
        elif isinstance(value, dict) and isinstance(want[key], dict):
            lines += _beyond(value, want[key], at + key + ".")
        elif isinstance(value, list) and isinstance(want[key], list):
            more = sum(one not in want[key] for one in value)
            lines += ["%s: %d more" % (at + key, more)] if more else []
        elif value != want[key]:
            lines.append("%s: another value" % (at + key))
    return lines


def _own_settings(project, values, hooks, out):
    out("== settings")
    out("Only names and places are shown, never a value: it may be a secret.")
    unreadable = values is None and os.path.lexists(os.path.join(project, *VALUES_FILE.split("/")))
    if unreadable:
        out("%s: cannot be read, so every entry is named" % VALUES_FILE)
    wanted = {}
    if values:
        wanted = dict(zip((".claude/atrio.json", ".claude/roleopt.json"),
                          role_settings(values, _front_of(project, values))))
    for rel in (".claude/atrio.json", ".claude/roleopt.json"):
        path = os.path.join(project, *rel.split("/"))
        if not os.path.lexists(path):
            continue
        have = _read_json(path)
        if not isinstance(have, dict):
            out("%s: cannot be read" % rel)
            continue
        lines = _beyond(have, wanted.get(rel, {}))
        if not wanted:
            out("%s: %s, so every entry is named" % (rel, "no values to compare with" if unreadable
                                                       else "no values file to compare with"))
        elif not lines:
            out("%s: nothing beyond ATRIO's" % rel)
        else:
            out("%s: beyond ATRIO's" % rel)
        for line in lines:
            out("  " + line)
    if hooks:
        out("hooks of the settings files:")
        for hook in hooks:
            out(_hook_line(hook))
    else:
        out("hooks of the settings files: none")
    for rel in _hooks_unread(project)[0]:
        out("%s, hooks: in a form that is not read here" % rel)
    for rel in _SETTINGS_FILES + (".mcp.json",):
        path = os.path.join(project, *rel.split("/"))
        if not os.path.lexists(path):
            continue
        data = _read_json(path)
        if not isinstance(data, dict):
            out("%s: cannot be read" % rel)
            continue
        names = _names({key: value for key, value in data.items() if key != "hooks"})
        if names:
            out("%s, names only: %s" % (rel, ", ".join(names)))


def _git_list(project, *args):
    """git's NUL-separated list, or None where git could not be asked."""
    listed = _git(["ls-files", "-z"] + list(args), project)
    return None if listed is None else [name for name in listed.split("\0") if name]


def _page_lines(text):
    return text.replace("\r\n", "\n").rstrip("\n").split("\n") if text else []


def _numbers(numbers):
    """`line 3`, or `lines 3, 7 to 9`."""
    runs = []
    for number in numbers:
        if runs and number == runs[-1][1] + 1:
            runs[-1][1] = number
        else:
            runs.append([number, number])
    return "line%s %s" % ("" if len(numbers) == 1 else "s", ", ".join(
        "%d" % a if a == b else "%d to %d" % (a, b) for a, b in runs))


def _difference(ours, theirs, role_page):
    """Where a page is not ATRIO's text: the numbers of its lines, never a word of them."""
    ours, theirs = _page_lines(ours), _page_lines(theirs)

    def part_at(lines):
        return next((n for n, line in enumerate(lines) if role_page and _PART.match(line)), len(lines))
    a, b = part_at(ours), part_at(theirs)
    out, missing = [], 0
    for title, mine, here, first in (("not ATRIO's text", ours[:a], theirs[:b], 1),
                                     ('under "This project", beyond ATRIO\'s text', ours[a:], theirs[b:], b + 1)):
        lines = []
        for tag, i, j, k, m in difflib.SequenceMatcher(None, mine, here, autojunk=False).get_opcodes():
            if tag != "equal":
                missing += j - i
                lines += range(first + k, first + m)
        out += ["  %s: %s" % (title, _numbers(lines))] if lines else []
    if missing:
        out.append("  of ATRIO's text %s not here" % ("1 line is" if missing == 1 else "%d lines are" % missing))
    return out or ["  ATRIO's text, nothing added"]


def _as_armed(project, rel, text, here):
    """A role page as ATRIO fills it, with the hooks that `arm` puts there where the page holds just these."""
    check = _unit("atrio_check")
    block = check.role_hooks(check.guard_rel(project), rel.split("/")[-2]) + "\n---\n"
    return text.replace("\n---\n", "\n" + block, 1) if "\n" + block in here.replace("\r\n", "\n") else text


def _held_by_git(project, pages):
    """{page: what git says of it}, or None where git could not be asked. By git's own status, never worked out here:
    git alone knows how it holds a file's line ends. Not by `git diff`, which writes git's note of each file's time
    into the index, optional locks or not."""
    tracked = _git_list(project)
    status = _git(["--no-optional-locks", "status", "--porcelain=v2", "-z", "--no-renames", "--untracked-files=all",
                   "--ignored=traditional", "--", ".claude"], project)
    if tracked is None or status is None:
        return None
    states = {}  # a page out of the index that lies there still comes twice: the second time as what it is now
    for entry in filter(None, status.split("\0")):
        if entry[0] in "?!":
            states[entry[2:]] = "not committed" if entry[0] == "?" else "ignored by git"
        else:  # `1 XY sub mH ...`, and `u` with two fields more; mH is the mode in the last commit
            fields = entry.split(" ", 10 if entry[0] == "u" else 8)
            states[fields[-1]] = ("staged and never committed" if fields[3] == "000000" and entry[0] == "1"
                                  else "held by git, with changes that are not committed")
    whole = tuple(name for name in states if name.endswith("/"))  # a repository inside this one is one entry
    said = {}
    for rel in pages:
        around = next((name for name in whole if rel.startswith(name)), rel)
        said[rel] = states.get(around, "held by git" if rel in tracked else "not held by this repository")
    return said


def handover_pages(project):
    """The pages with which a role hands over: a skill named after a role, with `-oldtonew`."""
    return [rel for rel in _files(project, ".claude/skills", "*/SKILL.md")
            if rel.split("/")[-2].endswith("-oldtonew") and _is_role(rel.split("/")[-2][:-len("-oldtonew")])]


def page_files(project):
    """The pages that are the project's own to sort: role pages, handover pages, agents and commands."""
    return sorted(set(role_page_files(project) + handover_pages(project) + _files(project, ".claude/agents", "**/*.md")
                      + _files(project, ".claude/commands", "**/*.md")))


def hooks_word_lines(text):
    """The numbers of the lines on which the word `hooks:` stands, everywhere in the page: where its header ends is
    not guessed here."""
    return sorted({text.count("\n", 0, found.start()) + 1 for found in re.finditer(r"\bhooks[\"']?\s*:", text)})


def _own_pages(project, kind, values, skill, out):
    out("== pages")
    out("Only the numbers of lines are shown, never a line: it may hold a secret. Open the page there.")
    pages = page_files(project)
    held = _held_by_git(project, pages)
    ours = {}
    if kind == "on 2.10":
        ours = {rel: (text, role_page) for _t, rel, text, role_page
                in _filled_pages(values, _front_of(project, values), role_gaps(values, skill), skill)}
        out("Compared with this skill's templates (version %s): a line that a newer release changed shows too."
            % installed_version(skill))
    else:
        out("Not on 2.10, so no program can say which sentence of a page is the project's own: read each with the CEO.")
    for rel in pages:
        text = _page_text(project, rel)
        lines = _page_lines(text)
        out("%s: %s, %s" % (rel, _counted(len(lines), "line") if text is not None else "not UTF-8",
                            "git could not be asked" if held is None else held[rel]))
        if text is None:
            continue
        word = hooks_word_lines(text)
        if word:
            out("  the word `hooks:` stands on %s" % _numbers(word))
        if kind == "on 2.10" and rel not in ours:
            out("  the project's own")
        elif rel in ours:
            filled, role_page = ours[rel]
            for line in _difference(_as_armed(project, rel, filled, text) if role_page else filled, text, role_page):
                out(line)
    for rel in sorted(set(ours) - set(pages)):
        out("%s: ATRIO's page, not there" % rel)
    if not pages:
        out("none")
    standard = "/".join(COPY_DIR[:-1] + (STANDARD,))
    path = os.path.join(project, *standard.split("/"))
    record_path = os.path.join(project, *COPY_DIR, RECORD)
    rec = _read_json(record_path)
    if rec is None and os.path.lexists(record_path):
        out("%s: the copy's record, %s, cannot be read" % (standard, RECORD))
    try:
        entry = own_standard(rec)
    except Stop:
        out("%s: the record of the project's own standard can't be read" % standard)
        return
    if entry:
        out("%s: %s" % (standard, _own_words(entry, skill)))
    rules = rec.get("rules") if isinstance(rec, dict) else None
    if isinstance(rules, dict) and STANDARD in rules and os.path.isfile(path) and folded_sha256(path) != rules[STANDARD]:
        out("%s: changed, and the change is not recorded: `keep` records it" % standard)


def _keys_refused(config):
    """The keys of an atrio.json that the merge tool does not take, each with the number of its entry where one alone is
    at fault. Its own words quote the value, so each key is put to its own functions by itself."""
    merge, atrio_paths = _unit("merge"), _paths()

    def refused(read, value):
        try:
            read(value)
        except (merge.Refusal, atrio_paths.ConfigError):
            return True
        return False

    def patterns(value):
        atrio_paths.check_patterns("", value)

    def text(key):
        return lambda value: merge.allowed_text({"allowed_text": {"ranges": [], "chars": [], "cr_before_lf": True,
                                                                  key: value}})

    def setting(key):  # beside paths that hold the default place of the records
        return lambda value: merge.merge_settings({"paths": sound, key: value})
    sound = {name: ["board/**"] if name == "docs" else [] for name in atrio_paths.CLASSES}
    allowed = config.get("allowed_text")
    asked = [("paths." + name, config["paths"].get(name), patterns) for name in atrio_paths.CLASSES]
    asked += [("main_only", config["main_only"], patterns)] if "main_only" in config else []
    asked += [("allowed_text." + key, allowed[key], text(key)) for key in ("ranges", "chars")
              if isinstance(allowed, dict) and key in allowed]
    asked += [(key, config[key], setting(key)) for key in ("integration_branch", "required_check", "risky")
              if key in config]
    found = []
    for name, value, read in asked:
        if refused(read, value):
            entry = next((number for number, one in enumerate(value, 1) if refused(read, [one])), None) if isinstance(
                value, list) else None
            found.append("`%s`" % name + (", entry %d" % entry if entry else ""))
    if not any("allowed_text" in one for one in found) and refused(merge.allowed_text, config):
        found.append("`allowed_text`")
    if not found and (refused(merge.main_only_patterns, config) or refused(merge.merge_settings, config)):
        found.append("`records`: a folder that `paths.docs` holds, and a branch, if any, that is neither the "
                     "integration branch nor an `issue/` branch")
    return found


def _merge_config(project):
    """(the project's atrio.json as the merge tool reads it, why it refuses it). No file is no refusal: the set-up
    writes one."""
    merge, rel = _unit("merge"), ".claude/atrio.json"
    path = os.path.join(project, *rel.split("/"))
    if not os.path.lexists(path):
        return {}, []
    config = _read_json(path)
    if not isinstance(config, dict) or not isinstance(config.get("paths"), dict):
        return {}, ["%s: not a JSON object with `paths`" % rel]
    why = ["%s: the merge tool does not take %s" % (rel, one) for one in _keys_refused(config)]
    if any("`paths." in one for one in why):
        return {}, why
    missing = [pattern for klass, patterns in merge.REQUIRED_PATTERNS.items() for pattern in patterns
               if pattern not in config["paths"][klass]]
    return config, why + (["%s: it does not list %s" % (rel, ", ".join(missing))] if missing else [])


def _refused_data(rel, data, instruction, allowed):
    """What the merge tool says of one file's bytes."""
    merge = _unit("merge")
    found = []
    if instruction:
        problem = merge.instruction_problem(data)  # what check_instruction_imports says of each file
        if problem:
            found.append("%s %s" % (rel, problem))
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return found if instruction else ["%s: not UTF-8" % rel]  # of an instruction file it is said above
    counted = collections.Counter(char for _l, _c, char in merge.disallowed_characters(text, allowed))
    return found + ["%s: U+%04X (%s), %s" % (rel, ord(char), unicodedata.name(char, "no name"),
                                             _counted(number, "time")) for char, number in sorted(counted.items())]


def _refused_files(project):
    """What the merge tool would refuse at each merge: its config, a sign in a file of `.claude/`, an instruction file
    or one that the config adds to them, a submodule among them, and an instruction file that it cannot take. By the
    merge tool's own rules, of the file as it lies there and as git holds it."""
    merge, atrio_paths = _unit("merge"), _paths()
    config, found = _merge_config(project)
    classes = {name: [] for name in atrio_paths.CLASSES}
    for name, patterns in merge.REQUIRED_PATTERNS.items():
        classes[name] = list(patterns) + list(config.get("paths", {}).get(name, []))
    try:
        allowed = merge.allowed_text(config)
    except merge.Refusal:  # said above
        allowed = merge.allowed_text({})
    others = _git_list(project, "--others", "--exclude-standard")
    try:
        index = merge.git(["ls-files", "-s", "-z"], project).stdout
    except (merge.GitError, OSError):
        others = None
    if others is None:
        return found + ["git could not be asked for the files, so none was looked at"]
    held = {}
    for entry in index.split(b"\0"):
        meta, _, raw = entry.partition(b"\t")
        if raw:
            held[raw.decode("utf-8", "replace")] = meta.split()[:2]
    looked, instructions = [], []
    for rel in sorted(set(held) | set(others)):
        instruction = rel.split("/")[-1].translate(merge._FOLD) in merge._INSTRUCTION_FILES
        try:
            klass = atrio_paths.classify(rel, {"paths": classes})
        except atrio_paths.PathError:
            klass = "governing"
        if klass in merge.REQUIRED_PATTERNS:  # every instruction file is
            looked.append((rel, instruction))
            instructions += [rel] if instruction else []
    blobs = merge.read_blobs(project, sorted({held[rel][1].decode("ascii") for rel, _i in looked if rel in held}))
    for rel, instruction in looked:
        mode, sha = held.get(rel, (None, None))
        if mode == b"160000":
            found.append("%s: a submodule, so not a regular file's contents" % rel)
            continue
        path = os.path.join(project, *rel.split("/"))
        here = []
        if os.path.isfile(path) and not os.path.islink(path):
            try:
                with open(path, "rb") as handle:
                    here = _refused_data(rel, handle.read(), instruction, allowed)
            except OSError:
                here = ["%s: cannot be read" % rel]
        data = blobs.get(sha.decode("ascii")) if sha else None
        theirs = [] if data is None else _refused_data(rel, data, instruction, allowed)
        found += here + [line + " (as git holds it)" for line in theirs if line not in here]
    try:  # by the attributes that git holds, as at a merge
        said = merge.check_instruction_attributes(project, [(rel.encode("utf-8"), None, None) for rel in instructions])
        # the merge tool quotes the attribute's value in brackets; here only its name is shown
        found += [re.sub(r"( has the attribute \S+ set) \(.*\): ", r"\1: ", line, flags=re.S) for line in said]
    except merge.GitError:
        found.append("git could not be asked for the attributes of the instruction files")
    return found


def _hooks_unread(project):
    """The files of which no hook could be looked at: (the settings files, the pages)."""
    settings = []
    for rel in _SETTINGS_FILES:
        path = os.path.join(project, *rel.split("/"))
        data = _read_json(path)
        if os.path.lexists(path) and not (isinstance(data, dict) and isinstance(data.get("hooks", {}), dict)):
            settings.append(rel)
    pages = [rel for rel in _unit("atrio_check").header_pages(project) if _page_text(project, rel) is None]
    return settings, pages


def _stops_arm(project, hooks, unread):
    """At what `arm` stops. The setup's check decides it, so a page is read by the check's own functions, from the
    places where the check looks."""
    check, rel = _unit("atrio_check"), ".claude/settings.json"
    stop = ["hook %d, in %s" % (hook["number"], rel) for hook in hooks
            if hook["file"] == rel and hook["event"] == "PreToolUse" and hook["whose"] != "guard"]
    roles_there = [page for page in role_page_files(project) if page.startswith(".claude/skills/")]
    for page in check.header_pages(project):
        front, unread_header = check._header(os.path.join(project, *page.split("/")))
        front = front or ""
        if unread_header and not page.startswith(".claude/agents/"):  # of an agent `agent_faults` says it
            stop.append(check.UNREAD % page)
        if page in roles_there:  # of it the check passes over ATRIO's name and description, and `arm` adds its hooks
            role = page.split("/")[-2]
            named, rest = check._role_front(front, role)
            front = rest if named else front
            for guard in (check.guard_rel(project), "tools/" + check.GUARD):  # and as ATRIO's own repository has them
                front = front.replace(check.role_hooks(guard, role), "", 1)
        if check._has_hooks(front):
            stop.append("a hook in %s" % page)
    config = _read_json(os.path.join(project, ".claude", "atrio.json"))
    agents = config.get("sub_agents") if isinstance(config, dict) else None
    stop += check.agent_faults(project, agents if isinstance(agents, dict) else {})[0]
    for name in _SETTINGS_FILES:
        data = _read_json(os.path.join(project, *name.split("/")))
        if isinstance(data, dict) and data.get("disableAllHooks") is True:
            stop.append("disableAllHooks, in %s" % name)
    path = os.path.join(project, *rel.split("/"))
    events = (_read_json(path) or {}).get("hooks") if rel not in unread else None
    if "PreToolUse" in (events or {}) and not any(h["file"] == rel and h["event"] == "PreToolUse" for h in hooks):
        stop.append("`PreToolUse` with nothing in it, in %s" % rel)  # `arm` changes no key that is there
    if rel in unread or os.path.exists(path) and check._read_json(path, strict=True) is None:
        stop.append("%s cannot be read, or repeats a key" % rel)
    return stop


def own_gauges(hooks):
    """The hooks of `settings_hooks` that may be a gauge of the project's own."""
    found = []
    for hook in hooks:
        text = _SHARED_GAUGE.sub("", _GAUGE_COMMAND.sub("", hook["text"]))
        before = hook["event"] == "PreCompact" and text == hook["text"]
        if not hook["whose"] and (before or re.search(r"gauge|roleopt", text, re.I)):
            found.append(hook)
    return found


def _in_the_way(project, hooks, out):
    """The six things that stand in the way of a move, each with its reason."""
    out("== what stands in the way of a move")
    points = []
    held = _held_by_git(project, role_page_files(project))
    ignored = [rel for rel, said in (held or {}).items() if said == "ignored by git"]
    points.append((1, ignored, "git ignores this role page, so git gives no way back"))
    if held is None:
        points.append((1, ["git could not be asked whether it ignores a role page"], "so none is called clean"))
    points.append((2, _refused_files(project),
                   "the merge tool checks this at each merge, so every merge would stop once the project is set up"))
    settings, pages = _hooks_unread(project)
    points.append((3, _stops_arm(project, hooks, settings), "arm stops there"))
    points.append((3, ["%s cannot be read" % rel for rel in pages], "no hook of it was looked at"))
    gauges = ["hook %d, in %s" % (hook["number"], hook["file"]) for hook in own_gauges(hooks)]
    points.append((4, gauges, "a gauge of its own: two must never run side by side"))
    points.append((4, ["%s cannot be read" % rel for rel in settings if rel != ".claude/settings.json"],
                   "no hook of it was looked at, so a gauge there would not be seen"))
    records = []
    try:
        branch = _paths().records_place(_read_json(os.path.join(project, ".claude", "atrio.json")))[0]
        if branch:
            records.append("`records` in .claude/atrio.json names another branch")
    except _paths().ConfigError:
        records.append("`records` in .claude/atrio.json cannot be read")
    points.append((5, records, "the tickets' program refuses records on another branch"))
    listed = _git(["worktree", "list", "--porcelain"], project)
    if listed is None:
        points.append((6, ["git could not be asked for the working copies"], "so none is called clean"))
    else:
        others = sum(line.startswith("worktree ") for line in listed.split("\n")) - 1
        points.append((6, ["%d other working cop%s" % (others, "y" if others == 1 else "ies")] if others else [],
                       "each keeps the old pages"))
    for number, found, why in points:
        for one in found:
            out("%d. %s: %s" % (number, one, why))
    if not any(found for _n, found, _w in points):
        out("none of the six things that are looked for")


def _own_ways(project, out):
    """Whether one of them leads a team under another name, the window judges: no list of names can say it."""
    out("== ways of working")
    ways = ways_of_working(project)
    for what in ("skill", "rule", "page of instructions", "check at GitHub"):  # the others stand under the pages
        for rel in ways.get(what, []):
            out("%s: %s" % (what, rel))
    if not set(ways) - {"command", "agent"}:
        out("none but the commands and agents above" if ways else "none")


def own(project, skill=HERE, out=print):
    """What in the project is its own, and what stands in the way of a move. Judges nothing and writes nothing."""
    kind = project_kind(project)[0]
    values = None
    if os.path.isfile(os.path.join(project, *VALUES_FILE.split("/"))):
        try:
            values = role_values(project)
        except Stop:
            pass  # _own_settings says that it cannot be read
    hooks = settings_hooks(project)
    _own_pages(project, kind, values, skill, out)
    _own_ways(project, out)
    _own_settings(project, values, hooks, out)
    _in_the_way(project, hooks, out)


# ----------------------------------------------------------------------------------------------------- the board

def board_folder(project, board_dir=None):
    """The board's folder: `--board`, else the `records` path of `.claude/atrio.json`, else `board`. Both go through
    atrio_paths.records_place, as the guard and the merge tool read it, so a path outside the project, a glob or a
    malformed `records` stops here. Records kept on another branch stop too: the window writes them there by hand."""
    atrio_paths = _paths()
    config = None
    path = os.path.join(project, ".claude", "atrio.json")
    if os.path.isfile(path):
        config = _read_json(path)
        if not isinstance(config, dict):
            raise Stop(".claude/atrio.json is not a JSON object: fix it before the board is written")
    try:
        if board_dir is not None:
            return atrio_paths.records_place({"records": {"path": board_dir}})[1]
        branch, folder = atrio_paths.records_place(config)
    except atrio_paths.ConfigError as exc:
        raise Stop("%s" % exc)
    if branch:
        raise Stop("the board lives on the branch %r (records.branch in .claude/atrio.json): write its files there "
                   "by hand from the templates; this step writes only on the current branch" % branch)
    return folder


def front_page(project, folder):
    """The CEO's page of this project. One at the project's root stays the only one: the board never gets a second
    front door, and everything that names the page names that one."""
    if os.path.isfile(os.path.join(project, ROOT_PAGE)) and not os.path.exists(
            os.path.join(project, folder, ROOT_PAGE)):
        return ROOT_PAGE
    return "%s/%s" % (folder, ROOT_PAGE)


def refuse_old_words(project):
    """Stop where the gauge works by the words from before 2.10: it would refuse the state files written here."""
    path = os.path.join(project, ".claude", "roleopt.json")
    if os.path.lexists(path):
        config = _read_json(path)
        if not isinstance(config, dict):
            raise Stop(".claude/roleopt.json is not a JSON object: fix it before the board is written")
        if config.get("words") != "2.10":
            raise Stop('this project has the old words: .claude/roleopt.json does not say "words": "2.10". Nothing '
                       "was written; its pages are moved over as a whole, not one by one")


def board(project, board_dir=None, skill=HERE, out=print):
    """Write the templates into the project, their gaps filled from VALUES_FILE; a file already there is kept.
    Returns (written, kept)."""
    folder = board_folder(project, board_dir)
    refuse_old_words(project)
    source = os.path.join(skill, TEMPLATES_DIR)
    missing = [t[0] for t in TEMPLATES if not os.path.isfile(os.path.join(source, t[0]))]
    if missing:
        raise Stop("this skill's folder lacks templates/%s: reinstall ATRIO" % ", templates/".join(missing))
    if os.path.exists(os.path.join(project, folder)) and not os.path.isdir(os.path.join(project, folder)):
        raise Stop("%s exists and is a file, not a folder: move it before the board is written" % folder)
    root_page = front_page(project, folder) == ROOT_PAGE
    values = role_values(project)
    named = _paths().records_place({"records": {"path": values["board"]}})[1]
    if folder != named:  # the role pages and the gauge's settings name that one: this would be a second board
        raise Stop("the board would be written to %s/, but %s says %s/: run `roles` first, or name one folder in "
                   "both; nothing was written" % (folder, VALUES_FILE, named))
    gaps = dict(role_gaps(values, skill), front_page=front_page(project, folder))
    pages = _board_pages(folder, source, gaps)
    written, kept = [], []
    try:
        _write_board(project, folder, pages, written, kept, out, root_page)
        _ignore_seats(project, written, kept, out)
    except OSError as exc:
        raise Stop("the board could not be written (%s); %d files were written before it stopped"
                   % (exc, len(written)))
    return written, kept


def _board_pages(folder, source, gaps):
    """[(template, its path in the project, its text)], each filled before the first one is written."""
    pages = []
    for name, where, path, per_role in TEMPLATES:
        if where is None:
            continue
        with open(os.path.join(source, name), "rb") as handle:
            text = handle.read().decode("utf-8")
        for role in (ROLES if per_role else (None,)):
            rel = path.format(role=role) if per_role else path
            pages.append((name, "%s/%s" % (folder, rel) if where == "board" else rel,
                          fill(text, dict(gaps, role=role) if per_role else gaps)))
    return pages


def _write_board(project, folder, pages, written, kept, out, root_page=False):
    for name, rel, text in pages:
        if root_page and name == "BOARD.md":
            kept.append("BOARD.md")
            out("kept      BOARD.md (the project's front page, at its root; the check's cap on it reads it "
                "there)")
            continue
        target = os.path.join(project, *rel.split("/"))
        if os.path.exists(target):
            kept.append(rel)
            out("kept      %s" % rel)
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        written.append(rel)
        out("written   %s" % rel)
    for rel in ["%s/%s" % (folder, name) for name in BOARD_FOLDERS] + list(DOCS_FOLDERS):
        target = os.path.join(project, *rel.split("/"))
        if os.path.isdir(target):
            kept.append(rel + "/")
            out("kept      %s/" % rel)
            continue
        os.makedirs(target)
        with open(os.path.join(target, ".gitkeep"), "w", encoding="utf-8", newline="\n"):
            pass
        written.append(rel + "/")
        out("written   %s/" % rel)


SEATS_RULE = ".claude/atrio/seats/"


def _ignore_seats(project, written, kept, out):
    """Append the seat files' ignore rule to .gitignore when it is missing: never a duplicate, never another line
    rewritten, and the file's own line ending kept. Nothing wider under .claude/ is ever ignored here."""
    path = os.path.join(project, ".gitignore")
    raw = b""
    if os.path.exists(path):
        with open(path, "rb") as handle:
            raw = handle.read()
    # Git keeps a leading space or a trailing tab as part of the pattern, so only trailing spaces are cut.
    have = {line.rstrip(" ") for line in raw.decode("utf-8", "replace").splitlines()}
    if have & {SEATS_RULE, SEATS_RULE.rstrip("/"), "/" + SEATS_RULE, "/" + SEATS_RULE.rstrip("/")}:
        kept.append(".gitignore")
        out("kept      .gitignore (it already ignores %s)" % SEATS_RULE)
        return
    eol = "\r\n" if b"\r\n" in raw else "\n"
    lead = eol if raw and not raw.endswith(b"\n") else ""
    with open(path, "ab") as handle:
        handle.write((lead + SEATS_RULE + eol).encode("ascii"))
    written.append(".gitignore")
    out("written   .gitignore (added %s)" % SEATS_RULE)


# ------------------------------------------------------------------------------------------------------- the roles

def _one_line(value):
    return isinstance(value, str) and value == value.strip() != "" and len(value.splitlines()) == 1 \
        and "{{" not in value


def _bytes(path, rel):
    """What the file holds, or None when nothing is there."""
    if not os.path.lexists(path):
        return None
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:  # a folder of that name, or a file this user may not read
        raise Stop("%s could not be read (%s); nothing was written" % (rel, exc)) from None


def _refuse_characters(rel, text):
    """In a project these files lie under `.claude/`, where the merge tool takes only its default allowed text."""
    merge = _unit("merge")
    found = merge.disallowed_characters(text, merge.allowed_text({}))
    if found:
        raise Stop("%s would hold the character U+%04X, which the merge tool refuses there: write %s without it; "
                   "nothing was written" % (rel, ord(found[0][2]), VALUES_FILE))


def role_settings(values, front=None):
    """(atrio.json, roleopt.json) as dicts, for values whose shapes role_values has seen. `front` is the CEO's page,
    the board's by default."""
    name, board, branch = values["name"], values["board"], values["integration_branch"]
    cto, architect, tl = ("%s-%s" % (name, role) for role in ROLES)
    fixed = {"code": [], "docs": ["README.md", "docs/**", board + "/**"],
             "ceo_gated": ["**/CLAUDE.md", "**/CLAUDE.local.md", "**/AGENTS.md"],
             "governing": ["**/.claude/**", "**/.mcp.json", "**/.worktreeinclude", "**/.gitattributes", ".git/**",
                           ".worktrees/**"]}
    reader = {"no_merge": True, "write_only_outside_repo": True, "no_commit_or_push": True}
    no_push = [branch] + ([values["protected_branch"]] if "protected_branch" in values else [])
    agents = {name + "-worker": {"no_merge": True, "no_push_to": no_push, "no_write": "governing"},
              name + "-reviewer": reader}
    for role in ROLES:
        tools = ["Read", "Grep", "Glob", "Bash"] + (["WebFetch", "WebSearch"] if role == "architect" else [])
        agents["%s-%s-helper" % (name, role)] = dict({"tools": tools}, **reader)
    builtin = ["claude-code-guide", "web-fetch"]
    spawn = {role: ["%s-%s-helper" % (name, role)] + builtin for role in ROLES}
    spawn["tl"] = [name + "-worker", name + "-reviewer", tl + "-helper"] + builtin
    records = board + "/"
    front = front or records + ROOT_PAGE
    if front == ROOT_PAGE:  # outside the board's folder, but of the board's kind: documents, on the main branch only
        fixed["docs"].append(ROOT_PAGE)
    config = {
        "integration_branch": branch,
        "required_check": values["required_check"],
        "records": {"path": board},
        "paths": {k: v + [p for p in values["paths"].get(k, []) if p not in v] for k, v in fixed.items()},
        "main_only": [records + "**"] + ([ROOT_PAGE] if front == ROOT_PAGE else []),
        "risky": values["risky"],
        "write_allowlist": {
            cto: [records + "BACKLOG.md", front] + [records + p for p in (
                "CHARTER.md", "PROJECT.md", "briefs/**", "decisions/**", "state/cto.md", "tasks/**")] + ["docs/**"],
            architect: [records + "state/architect.md", "docs/**"],
            tl: [records + p for p in ("briefs/**", "reviews/**", "state/{seat}.md", "tasks/**")] + ["docs/**"],
        },
        "worktree_code": [tl],
        "readonly_agent_types": ["Explore", "Plan"] + builtin,
        "spawn_agent_types": spawn,
        "sub_agents": agents,
    }
    seats = {cto: {"state_file": records + "state/cto.md", "boot_gate": True, "front_page": front},
             architect: {"state_file": records + "state/architect.md", "boot_gate": True},
             # named: without it `/<name>-tl second` takes the first Team Lead's seat
             tl: {"state_file": records + "state/{seat}.md", "boot_gate": True, "named": True}}
    return config, {"words": "2.10", "autocompact": values["autocompact"], "roles": seats}


def _values_refused(config):
    """The keys of VALUES_FILE that make a config which the merge tool does not take; its `records` come from `board`."""
    names = [re.match(r"`([a-z_.]+)`", one).group(1) for one in _keys_refused(config)]
    return " and ".join("`%s`" % ("board" if name == "records" else name) for name in names)


def role_values(project):
    """The values of VALUES_FILE; Stop on a key that is missing, unknown or malformed. The branch, the board's
    folder, the patterns and the check's command are judged by the unit's own rules, on the config they make."""
    atrio_paths, merge = _paths(), _unit("merge")
    raw = _bytes(os.path.join(project, *VALUES_FILE.split("/")), VALUES_FILE)
    if raw is None:
        raise Stop("%s is not there: write the project's values into it first" % VALUES_FILE)

    def bad(why, key=None):
        """`key` where the reason quotes a value: `drift` then names the key alone."""
        stop = Stop("%s: %s; nothing was written" % (VALUES_FILE, why))
        stop.named = "%s: %s" % (VALUES_FILE, "%s cannot be taken" % key if key else why)
        raise stop
    try:
        text = raw.decode("utf-8-sig")
        values = json.loads(text)
    except ValueError as exc:
        bad("not valid JSON in UTF-8 (%s)" % exc)
    _refuse_characters(VALUES_FILE, text)
    if not isinstance(values, dict):
        bad("not a JSON object")
    missing = [k for k in VALUE_KEYS if k not in values]
    unknown = sorted(set(values) - set(VALUE_KEYS + OPTIONAL_KEYS))
    if missing or unknown:
        bad("; ".join("%s key %s" % (word, ", ".join(keys))
                      for word, keys in (("missing", missing), ("unknown", unknown)) if keys))
    name, models, added, said = (values[k] for k in ("name", "models", "paths", "this_project"))
    if not (_one_line(name) and len(name) <= 40 and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)):
        bad("name must be lower-case letters, digits and single hyphens, at most 40")
    if not _one_line(values["title"]):
        bad("title must be one line of text")
    if type(values["autocompact"]) is not int or values["autocompact"] <= 0:
        bad("autocompact must be a whole number of tokens")
    if not (isinstance(models, dict) and set(models) == set(MODELS) and all(
            isinstance(m, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/\[\]-]*", m) for m in models.values())):
        bad("models must give a model id for %s, and nothing else" % ", ".join(MODELS))
    if not (isinstance(added, dict) and set(added) <= set(atrio_paths.CLASSES)):
        bad("paths must be an object with no other keys than %s" % ", ".join(atrio_paths.CLASSES))
    if not (isinstance(said, dict) and set(said) <= set(ROLES) and all(
            isinstance(lines, list) and all(map(_one_line, lines)) for lines in said.values())):
        bad("this_project must give lists of lines for %s, and nothing else" % ", ".join(ROLES))
    try:
        atrio_paths.records_place({"records": {"path": values["board"]}})
    except atrio_paths.ConfigError as exc:
        bad("board must be a plain folder below the project's root (%s)" % exc, "`board`")
    try:
        for klass, patterns in added.items():
            key = "`paths.%s`" % klass
            atrio_paths.check_patterns("paths." + klass, patterns)
        config, key = role_settings(values)[0], None
        atrio_paths.parse_config(json.dumps(config))
        merge.merge_settings(config)
    except atrio_paths.ConfigError as exc:
        bad(str(exc), key or _values_refused(config))
    except merge.Refusal as refusal:
        bad("; ".join(refusal.reasons), _values_refused(config))
    if "protected_branch" in values:
        protected, branch = values["protected_branch"], values["integration_branch"]
        if not atrio_paths.branch_name_ok(protected) or atrio_paths.fold(protected).startswith(
                ("issue/", "origin/", "refs/")):  # with a prefix the guard would hold a name that nobody pushes to
            bad("protected_branch must be a plain branch name outside issue/, without origin/ or refs/ before it; "
                "leave the key out if there is none")
        if atrio_paths.fold(protected) == atrio_paths.fold(branch):
            bad("integration_branch and protected_branch are both %s: the roles work on a branch of their own, which "
                "takes a push" % branch, "`integration_branch` or `protected_branch`")
    return values


def role_gaps(values, skill=HERE):
    """What fills each `{{gap}}` of a template in a project. No path of this machine is among them."""
    how, version = origin(skill)[0], installed_version(skill)
    plugin = how.startswith("plugin ")
    if how.startswith("release ") and how != "release None":
        ref = how.split()[1]
    else:  # a checkout has no installed release: the page on the default branch
        ref = "v" + version if plugin and version else "main"
    gaps = {key: values[key] for key in ("name", "title", "board")}
    gaps.update({"%s_model" % k: v for k, v in values["models"].items()})
    gaps.update(branch=values["integration_branch"], standard="/".join(COPY_DIR[:-1] + (STANDARD,)),
                tools="/".join(COPY_DIR),
                gauge="~/.claude/%s/roleopt_gauge.py" % ("atrio/gauge" if plugin else "skills/compaction-roleopt"))
    gaps.update({gap: "%s/blob/%s/%s" % (UPSTREAM, ref, page) for gap, page in UPSTREAM_PAGES.items()})
    at = values["autocompact"]
    gaps["setting"] = "{:,}".format(at)
    for gap, below in PLAN_STEPS:
        at = max(1, at - below)
        gaps[gap] = "{:,}".format(at)
    return gaps


def _profile_gaps(values):
    """The gaps that only the profile has."""
    protected = values.get("protected_branch")
    return {"check": " ".join('"%s"' % w if " " in w else w for w in values["required_check"]),
            "protected": "" if not protected else
            " `%s` takes pull requests only: nobody pushes to it, and a person brings `%s` over with a pull request, "
            "merged as a merge commit." % (protected, values["integration_branch"])}


def fill(template, gaps):
    """The template with each `{{gap}}` filled, its line endings as LF."""
    def value(found):
        if found.group(1) not in gaps:
            raise Stop("a template holds the unknown gap %s: reinstall ATRIO" % found.group())
        return gaps[found.group(1)]
    return re.sub(r"\{\{(\w+)\}\}", value, template.replace("\r\n", "\n"))


_BOM = b"\xef\xbb\xbf"
_FRONT = re.compile(r"---\r?\n(.*?\n)---[ \t]*(?:\r?\n|\Z)", re.S)
# the key `hooks` and every line that belongs to it: up to the next key of the frontmatter's top level
_HOOKS = re.compile(r"^[\"']?hooks[\"']?[ \t]*:.*\n(?:(?:[ \t#-].*)?\r?\n)*", re.M)
_PART = re.compile(r"^## This project[ \t]*\r?$", re.M)


def renewed(old, fresh, rel, role_page):
    """The bytes that replace a page: `fresh`, with the old page's line endings, its hook lines, and for a role page
    everything from "This project" on, byte for byte."""
    bom = _BOM if old.startswith(_BOM) else b""
    try:
        text = old[len(bom):].decode("utf-8")
    except UnicodeDecodeError:
        raise Stop("%s is not UTF-8, so nothing of it can be kept; nothing was written" % rel) from None
    nl = "\r\n" if "\r\n" in text else "\n"
    new = fresh.replace("\n", nl)
    if text.startswith("---"):
        front = _FRONT.match(text)
        if not front:
            raise Stop("%s has a frontmatter that does not end, so its hook lines cannot be kept; nothing was "
                       "written" % rel)
        hooks = _HOOKS.search(front.group(1))
        if hooks:
            at = re.search("\r?\n---\r?\n", new).start() + len(nl)
            new = new[:at] + hooks.group() + new[at:]
    if role_page:
        kept = _PART.search(text)
        if not kept:
            raise Stop('%s has no part "## This project": its own words would be lost, so nothing was written. '
                       "Moving such a page over is not this command's work" % rel)
        new = new[:_PART.search(new).start()] + text[kept.start():]
    return bom + new.encode("utf-8")


def _apart(have, want, at=""):
    """(the keys of `want` that `have` lacks, those it holds with another value), at any depth of the objects."""
    lacks, differs = [], []
    for key, value in want.items():
        if key not in have:
            lacks.append(at + key)
        elif isinstance(value, dict) and isinstance(have[key], dict):
            deeper = _apart(have[key], value, at + key + ".")
            lacks += deeper[0]
            differs += deeper[1]
        elif have[key] != value:
            differs.append(at + key)
    return lacks, differs


def _front_of(project, values):
    return front_page(project, _paths().records_place({"records": {"path": values["board"]}})[1])


def _filled_pages(values, front, gaps, skill):
    """[(template, the page's place, ATRIO's text of it, a role page?)], without the values' own lines."""
    pages = []
    for template, place, role_page in ROLE_PAGES:
        with open(os.path.join(skill, TEMPLATES_DIR, "roles", template + ".md"), "rb") as handle:
            text = handle.read().decode("utf-8")
        if front == ROOT_PAGE:  # the templates name the board's page
            text = text.replace("{{board}}/" + ROOT_PAGE, ROOT_PAGE)
        pages.append((template, place.format(name=values["name"]), fill(text, gaps), role_page))
    return pages


def roles(project, replace=False, skill=HERE, out=print):
    """Write the role pages, the agents and the two settings files: all of them, or nothing."""
    for _k, _n, _s, rel in parts(skill):
        if not os.path.isfile(os.path.join(project, *rel.split("/"))):
            raise Stop("%s is not there, and the role pages name the copy: run `copy` first" % rel)
    values = role_values(project)
    source = os.path.join(skill, TEMPLATES_DIR, "roles")
    missing = [t for t, _r, _p in ROLE_PAGES if not os.path.isfile(os.path.join(source, t + ".md"))]
    if missing:
        raise Stop("this skill's folder lacks templates/roles/%s.md: reinstall ATRIO"
                   % ".md, templates/roles/".join(missing))
    profile_template = os.path.join(skill, TEMPLATES_DIR, "profile.md")
    if not os.path.isfile(profile_template):
        raise Stop("this skill's folder lacks templates/profile.md: reinstall ATRIO")
    gaps, pages = role_gaps(values, skill), []
    front = _front_of(project, values)
    for template, rel, text, role_page in _filled_pages(values, front, gaps, skill):
        if role_page:
            text += "".join("- %s\n" % line for line in values["this_project"].get(template, []))
        _refuse_characters(rel, text)
        pages.append((rel, text, role_page))
    with open(profile_template, "rb") as handle:
        profile_page = fill(handle.read().decode("utf-8"), dict(gaps, **_profile_gaps(values)))
    _refuse_characters(PROFILE_FILE, profile_page)
    config, roleopt = role_settings(values, front)
    settings = ((".claude/atrio.json", config), (".claude/roleopt.json", roleopt))
    refuse_ignored(project, [VALUES_FILE, PROFILE_FILE] + [p[0] for p in pages] + [s[0] for s in settings])

    changes, lines, differ = [], [], []
    for rel, fresh, role_page in pages:
        path = os.path.join(project, *rel.split("/"))
        old = _bytes(path, rel)
        if old is None:
            changes.append((path, fresh.encode("utf-8")))
            lines.append("written    %s" % rel)
        elif old.replace(b"\r\n", b"\n") == fresh.encode("utf-8"):
            lines.append("unchanged  %s" % rel)
        elif not replace:
            differ.append(rel)
        else:
            data = renewed(old, fresh, rel, role_page)
            if data == old:
                lines.append("unchanged  %s" % rel)
                continue
            changes.append((path, data))
            lines.append("replaced   %s%s" % (rel, ' (its part "This project" kept as it was)' if role_page else ""))
    if differ:
        raise Stop("these pages are there and differ: %s; nothing was written. --replace renews them and keeps "
                   'their hook lines and the part "This project"' % ", ".join(differ))
    path = os.path.join(project, *PROFILE_FILE.split("/"))
    if _bytes(path, PROFILE_FILE) is None:
        changes.append((path, profile_page.encode("utf-8")))
        lines.append("written    %s" % PROFILE_FILE)
    else:  # filled in by the window: it is the project's own from the first day, `--replace` or not
        lines.append("kept       %s" % PROFILE_FILE)
    for rel, wanted in settings:
        path = os.path.join(project, *rel.split("/"))
        old = _bytes(path, rel)
        if old is None:
            changes.append((path, (json.dumps(wanted, indent=2) + "\n").encode("utf-8")))
            lines.append("written    %s" % rel)
            continue
        have = _read_json(path)
        if not isinstance(have, dict):
            raise Stop("%s is not a JSON object: fix it first; nothing was written" % rel)
        # said each time: after a change in VALUES_FILE the pages follow it, and these files do not
        lacks, differs = _apart(have, wanted)
        said = ["it lacks: " + ", ".join(lacks)] if lacks else []
        if differs:
            said.append("it differs from what %s gives in: %s" % (VALUES_FILE, ", ".join(differs)))
        lines.append("kept       %s%s" % (rel, " (%s)" % "; ".join(said) if said else ""))

    made = set()  # the folders this run makes: a failed write takes them away again
    for path, _data in changes:
        folder = os.path.dirname(path)
        while not os.path.exists(folder):
            made.add(folder)
            folder = os.path.dirname(folder)
    try:
        write_all(changes, "a file of the roles")
    except Stop:
        for folder in sorted(made, key=len, reverse=True):
            try:
                os.rmdir(folder)
            except OSError:  # never made, or something else lies in it by now
                pass
        raise
    for line in lines:
        out(line)


# ------------------------------------------------------------------------------------------------------- arming

def _read_json(path):
    try:
        with open(path, encoding="utf-8-sig") as handle:
            return json.load(handle)
    except (OSError, ValueError):
        return None


_WS = " \t\r\n"


def _skip(text, i):
    while i < len(text) and text[i] in _WS:
        i += 1
    return i


def _members(text, start):
    """[(key, where the key's quote starts, where its value starts, where it ends)] of the JSON object at `start`."""
    decoder = json.JSONDecoder()
    if text[start:start + 1] != "{":
        raise Stop("not a JSON object")
    out, i = [], _skip(text, start + 1)
    if text[i:i + 1] == "}":
        return out
    while True:
        key, after = decoder.raw_decode(text, i)
        j = _skip(text, after)
        if text[j:j + 1] != ":":
            raise Stop("not a JSON object")
        vstart = _skip(text, j + 1)
        _value, vend = decoder.raw_decode(text, vstart)
        out.append((key, i, vstart, vend))
        i = _skip(text, vend)
        if text[i:i + 1] == "}":
            return out
        if text[i:i + 1] != ",":
            raise Stop("not a JSON object")
        i = _skip(text, i + 1)


def _indent_of(text, at):
    line = text.rfind("\n", 0, at) + 1
    lead = text[line:at]
    return lead if not lead.strip() else ""


def _dump(value, indent, nl):
    return json.dumps(value, indent=2).replace("\n", nl + indent)


def add_key(text, path, value, nl="\n"):
    """`text` (a JSON object) with `value` added at the key path `path`, e.g. ("hooks", "PreToolUse"), as new text
    inserted before the first member of the innermost object that exists. Every byte of `text` stays, in order."""
    obj, at = json.loads(text), _skip(text, 0)
    for depth, key in enumerate(path):
        members = _members(text, at)
        if key in obj and depth < len(path) - 1:
            if not isinstance(obj[key], dict):
                raise Stop("%s is not a JSON object" % ".".join(path[:depth + 1]))
            obj, at = obj[key], [m for m in members if m[0] == key][-1][2]
            continue
        if key in obj:
            raise Stop("%s is already there" % ".".join(path))
        rest = value
        for inner in reversed(path[depth + 1:]):
            rest = {inner: rest}
        if not members:  # an empty object: its braces are replaced, and nothing was in them
            close = text.index("}", at)
            return text[:at] + _dump({key: rest}, _indent_of(text, at), nl) + text[close + 1:]
        first = members[0][1]
        indent = _indent_of(text, first)
        return text[:first] + json.dumps(key) + ": " + _dump(rest, indent, nl) + "," + nl + indent + text[first:]
    raise Stop("an empty key path")


def settings_with_hooks(project, hooks):
    """(path, new bytes, what changes): `.claude/settings.json` with `hooks` (the canonical settings value)
    added, keeping every byte already there. Nothing is written here."""
    path = os.path.join(project, ".claude", "settings.json")
    if not os.path.exists(path):
        return path, (json.dumps({"hooks": hooks}, indent=2) + "\n").encode("utf-8"), "written (new file)"
    with open(path, "rb") as handle:
        raw = handle.read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw[3 if bom else 0:].decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    new = text
    for event in sorted(hooks):
        new = add_key(new, ("hooks", event), hooks[event], nl)
    before, after = json.loads(text), json.loads(new)
    expected = dict(before, hooks=dict(before.get("hooks") or {}, **hooks))
    if after != expected:
        raise Stop(".claude/settings.json: the hooks could not be added without changing anything else")
    return (path, (b"\xef\xbb\xbf" if bom else b"") + new.encode("utf-8"),
            "hooks." + ", hooks.".join(sorted(hooks)) + " added; every other byte kept")


def role_with_hooks(project, role, block):
    """(path, new bytes): a role skill with the canonical `hooks` block at the end of its frontmatter. The
    frontmatter is found as the check finds it (a BOM dropped, CRLF read as LF): it ends at the first line `---`
    after the opening one. The BOM and every line ending stay; the block's lines end as the frontmatter's last
    line does. Nothing is written here."""
    path = os.path.join(project, ".claude", "skills", role, "SKILL.md")
    with open(path, "rb") as handle:
        raw = handle.read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw[3 if bom else 0:].decode("utf-8")
    close = re.search("\r?\n---\r?\n", text)
    if not re.match("---\r?\n", text) or not close:
        raise Stop(".claude/skills/%s/SKILL.md has no frontmatter" % role)
    nl = "\r\n" if close.group().startswith("\r") else "\n"
    at = close.start() + len(nl)
    new = text[:at] + block.replace("\n", nl) + nl + text[at:]
    return path, (b"\xef\xbb\xbf" if bom else b"") + new.encode("utf-8")


def write_all(changes, what="a hook file"):
    """Write every (path, bytes); on a failed write, put back what was there, so it is all or nothing. Each file is
    replaced whole: other windows run the guard meanwhile, and an empty guard lets every call through."""
    write, old = _unit("atrio_asks")._write, {}
    for path, _data in changes:
        try:
            with open(path, "rb") as handle:
                old[path] = handle.read()
        except FileNotFoundError:
            old[path] = None
        except OSError as exc:  # a folder of that name, or a file this user may not read
            raise Stop("%s could not be read (%s); nothing was written" % (what, exc)) from None
    try:
        for path, data in changes:
            write(path, data)
    except (OSError, KeyboardInterrupt) as exc:
        lost = []
        for path, data in old.items():  # each file on its own: one that cannot be put back stops no other
            try:
                if data is None:
                    if os.path.exists(path):
                        os.remove(path)
                    continue
                with open(path, "rb") as handle:
                    if handle.read() == data:  # never written, or written back already
                        continue
                write(path, data)
            except OSError:
                lost.append(path)
        raise Stop("%s could not be written (%s); %s" % (
            what, str(exc) or "interrupted", "every file was put back" if not lost else
            "these could not be put back, restore them by hand: " + ", ".join(lost)))


def _check(project, *option, out=print, env=None):
    """`env`, where given, is what the check runs with in place of this window's environment."""
    interpreter = (os.environ if env is None else env).get("ATRIO_PY")
    if not interpreter:
        raise Stop("ATRIO_PY is not set in this window. Every hook runs \"$ATRIO_PY\", so arming now would lock "
                   "the project out: set it in .claude/settings.local.json's env block, reopen the window, run again")
    script = os.path.join(project, *COPY_DIR + ("atrio_check.py",))
    try:
        done = subprocess.run([interpreter, "-I", script, "--project", project] + list(option),
                              env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=CHECK_TIMEOUT)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Stop("the check could not run: %s" % exc)
    text = done.stdout.decode("utf-8", "replace")
    if option != ("--print-hooks",):
        out(text.rstrip("\n"))
    err = done.stderr.decode("utf-8", "replace").strip()
    if err:
        out(err)
    return done.returncode, text


def arm(project, out=print):
    """The check's exit code after arming; raises Stop before anything is written when the gate does not pass."""
    refuse_ignored(project)
    out("== the check before arming")
    code, _ = _check(project, "--before-arming", out=out)
    if code != 0:
        raise Stop("the check before arming exited %d: no hook written%s" % (
            code, "" if code != 2 else " (a usage error)"))
    code, text = _check(project, "--print-hooks", out=out)
    if code != 0:
        raise Stop("--print-hooks exited %d: no hook written" % code)
    canon = json.loads(text)
    path, data, what = settings_with_hooks(project, canon["settings_hooks"])  # every text is built first
    changes = [(path, data)] + [role_with_hooks(project, role, canon["role_skill_hooks"][role])
                                for role in sorted(canon["role_skill_hooks"])]
    out("== arming")
    write_all(changes)
    out(".claude/settings.json: " + what)
    for role in sorted(canon["role_skill_hooks"]):
        out(".claude/skills/%s/SKILL.md: hooks block added to its frontmatter" % role)
    out("== the check after arming")
    code, _ = _check(project, out=out)
    out("installed" if code == 0 else "the check after arming exited %d: read its FAIL lines" % code)
    return code


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):  # a heading or a name that the console cannot encode must not stop `own`
        sys.stdout.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(description="Set up ATRIO in a project: the copy, the roles, the board and "
                                                 "the guard.")
    parser.add_argument("command", choices=("copy", "roles", "drift", "own", "keep", "arm", "board", "profile"))
    parser.add_argument("--project", help="the project root (default: the git root above the current folder)")
    parser.add_argument("--board", help="board: the board's folder (default: records.path of .claude/atrio.json, "
                                        "else board)")
    parser.add_argument("--replace", action="store_true",
                        help="copy: replace a copy that differs (an upgrade); roles: renew a page that differs")
    parser.add_argument("--drop-own", action="store_true",
                        help="copy --replace: take the release's standard where the project's is its own, on the CEO's "
                             "word")
    try:
        args = parser.parse_args(argv)
        if args.drop_own and args.command != "copy":
            parser.error("--drop-own is for copy")
    except SystemExit:
        return 2
    if args.command == "profile":
        try:
            profile()
            return 0
        except Stop as stop:
            print("STOP  %s" % stop)
            return 1
    project = os.path.abspath(args.project) if args.project else find_project(os.getcwd())
    if not project or not os.path.isdir(os.path.join(project, ".git")) and not os.path.isfile(
            os.path.join(project, ".git")):
        sys.stderr.write("atrio_adopt: no git project found\n")
        return 2
    try:
        if args.command == "copy":
            copy(project, replace=args.replace, drop_own=args.drop_own)
            return 0
        if args.command == "roles":
            roles(project, replace=args.replace)
            return 0
        if args.command == "board":
            board(project, args.board)
            return 0
        if args.command == "keep":
            keep(project)
            return 0
        if args.command == "own":
            own(project)
            return 0
        if args.command == "drift":
            return 0 if drift(project) else 1
        return 0 if arm(project) == 0 else 1
    except Stop as stop:
        print("STOP  %s" % stop)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
