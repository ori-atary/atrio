"""The start-load audit: what a session loads before its first word (brief atrio-20261216-2, Lane 107).

    python -I <this skill's folder>/atrio_startload.py [--project DIR]

It measures the part of a session's start a project can move, as consult atrio-20261217-10, part 2, counts it:
  1. the instruction files in each folder from the project root up to the drive root (`CLAUDE.md`,
     `.claude/CLAUDE.md`, `CLAUDE.local.md`; an `AGENTS.md` only where none of those three sits anywhere on the walk);
  2. the user's `~/.claude/CLAUDE.md` and the managed policy `CLAUDE.md` where it exists;
  3. the rules: every `.md` under the project's and the user's `.claude/rules/`, except a file whose frontmatter
     has a `paths` key (it loads on demand);
  4. the imports (`@path`) of a counted file, outside code spans and fenced blocks, to four hops below the file first
     loaded, each file once;
  5. the memory index, `MEMORY.md` in the project's folder under `~/.claude/projects/`: its first 200 lines or first
     25,000 bytes, whichever is less;
  6. the start hooks' output, read from the newest transcript of that folder that begins with a SessionStart
     `startup` or `clear` attachment: each hook's output (the `additionalContext` where the stdout is JSON that has
     it), capped at 10,000 characters, over which a 2,000-character preview loads; and the first UserPromptSubmit
     hook's output on its own line, since every prompt pays it.
Tokens are characters divided by 2.7, rounded up: an estimate that errs high. Above 10,000 estimated tokens in total
(never at it) the report also proposes which sections of the files to move to a doc read on demand, behind a short
index with a pointer to each, drawn only from files under the project root that git tracks (any file under the root
where there is no repository), never from CLAUDE.local.md, and from none when git cannot answer (the others are listed
as not this project's to move). The script reads and prints. It changes nothing; the move is the CEO's to allow.

Options: --home DIR (the user's folder, default the real one), --managed DIR (the managed policy folder, default the
platform's), --walk-top DIR (stop the upward walk at this folder, for tests). Exit codes: 0 done, 2 usage error.
Standard library only.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(os.path.abspath(__file__))), "tools"))
try:
    import atrio_paths  # the unit's module beside this script, the one way the skill runs git
finally:
    sys.path.pop(0)

THRESHOLD_TOKENS = 10000  # the proposal comes above this, never at it
CHARS_PER_TOKEN = Fraction("2.7")  # measured on one machine; rounded down from the median, so the count errs high
IMPORT_HOPS = 4
MEMORY_LINES = 200
MEMORY_BYTES = 25000
HOOK_CAP_CHARS = 10000  # a start hook's output over this loads only a preview
HOOK_PREVIEW_CHARS = 2000
GUIDANCE_LINES = 200  # the docs' guidance for one instruction file
HEAD_ENTRIES = 200  # how far into a transcript the SessionStart attachments are looked for
MIN_SECTION_TOKENS = 60  # a section smaller than this costs about as much as its index line saves
SKIP_DIRS = {".git", "node_modules", ".worktrees", ".venv", "__pycache__"}
SCAN_DIRS = 5000
GIT_FAILED = "git could not answer"  # tracked_files' answer when git is missing, times out or refuses

FENCE = re.compile(r"^\s*(```|~~~)")
CODE_SPAN = re.compile(r"`[^`\n]*`")
IMPORT = re.compile(r"(?<![\w@`])@([^\s`]+)")
HEADING = re.compile(r"^(#{1,2})\s+(\S.*?)\s*$")


def tokens(chars):
    """Estimated tokens: characters divided by 2.7, rounded up."""
    return int(math.ceil(Fraction(chars) / CHARS_PER_TOKEN))


def read_text(path):
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8", errors="replace")


def _is_file(path):
    return os.path.isfile(path)


def key(path):
    return os.path.normcase(os.path.realpath(path))


def prose_lines(text):
    """The lines of a text outside fenced blocks, with the code spans taken out of each."""
    fenced = None
    for line in text.splitlines():
        mark = FENCE.match(line)
        if mark:
            if fenced is None:
                fenced = mark.group(1)
            elif mark.group(1) == fenced:
                fenced = None
            continue
        if fenced is None:
            yield CODE_SPAN.sub("", line)


def imports_of(text, folder, home):
    """The files an instruction text imports, resolved from its own folder, in order, as existing files only."""
    found = []
    for line in prose_lines(text):
        for match in IMPORT.finditer(line):
            raw = match.group(1).rstrip(".,;:!?)]}")
            if not raw:
                continue
            if raw == "~" or raw.startswith("~/") or raw.startswith("~\\"):
                path = os.path.join(home, raw[2:])
            elif os.path.isabs(raw):
                path = raw
            else:
                path = os.path.join(folder, raw)
            path = os.path.normpath(path)
            if _is_file(path):
                found.append(path)
    return found


def has_paths_key(text):
    """True when the frontmatter of a rule has a `paths` key (the rule then loads on demand)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    for line in lines[1:]:
        if line.strip() == "---":
            return False
        if re.match(r"^paths\s*:", line):
            return True
    return False


def walk_dirs(project, top=None):
    """The project's root, then each folder above it, to the drive root (or to `top`)."""
    current = os.path.abspath(project)
    stop = key(top) if top else None
    while True:
        yield current
        if stop is not None and key(current) == stop:
            return
        parent = os.path.dirname(current)
        if parent == current:
            return
        current = parent


def managed_dir():
    if sys.platform.startswith("win"):
        return os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "ClaudeCode")
    if sys.platform == "darwin":
        return "/Library/Application Support/ClaudeCode"
    return "/etc/claude-code"


def config_dir(home):
    """The user's Claude folder: CLAUDE_CONFIG_DIR when it is set, else `.claude` under `home`, as the profile's
    path (atrio_paths.profile_path) and the gauge find it."""
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(home, ".claude")


def instruction_roots(project, home, managed, top):
    """The files loaded first: (label, path) in load order, with AGENTS.md only where no CLAUDE file is on the walk."""
    names = ("CLAUDE.md", os.path.join(".claude", "CLAUDE.md"), "CLAUDE.local.md")
    dirs = list(walk_dirs(project, top))
    found = []
    for folder in dirs:
        for name in names:
            path = os.path.join(folder, name)
            if _is_file(path):
                found.append(("instruction file", path))
    if not found:
        for folder in dirs:
            path = os.path.join(folder, "AGENTS.md")
            if _is_file(path):
                found.append(("AGENTS.md", path))
    user = os.path.join(config_dir(home), "CLAUDE.md")
    if _is_file(user):
        found.append(("user instruction file", user))
    if managed:
        path = os.path.join(managed, "CLAUDE.md")
        if _is_file(path):
            found.append(("managed policy file", path))
    return found


def rule_files(base, config=None):
    """Every .md under `<base>/.claude/rules/` (or `<config>/rules/`), subfolders included, in a stable order."""
    root = os.path.join(config or os.path.join(base, ".claude"), "rules")
    out = []
    for folder, subs, files in os.walk(root):
        subs.sort()
        for name in sorted(files):
            if name.lower().endswith(".md"):
                out.append(os.path.join(folder, name))
    return out


class Item:
    def __init__(self, label, path, text, hops=0):
        self.label = label
        self.path = path
        self.text = text
        self.hops = hops
        self.movable = False  # set by load_files: under the project root, tracked by git, and not CLAUDE.local.md
        self.importers = []  # the files that import this one
        self.chars = len(text)
        self.lines = len(text.splitlines())

    @property
    def tokens(self):
        return tokens(self.chars)


def load_files(project, home, managed, top):
    """The counted files: instruction files, rules without `paths`, and their imports. Also the on-demand notes."""
    seen = {}
    items = []
    on_demand = []
    queue = []
    root = key(project)

    def add(label, path, hops, parent=None):
        k = key(path)
        if k in seen:
            if parent is not None and parent.path not in seen[k].importers:
                seen[k].importers.append(parent.path)
            return
        item = Item(label, path, read_text(path), hops)
        under = k == root or k.startswith(root.rstrip(os.sep) + os.sep)
        # a personal file never moves into tracked docs, by name, even where a project tracks it by mistake
        item.movable = under and os.path.basename(path).lower() != "claude.local.md"
        seen[k] = item
        items.append(item)
        queue.append(item)
        if parent is not None:
            item.importers.append(parent.path)

    for label, path in instruction_roots(project, home, managed, top):
        add(label, path, 0)
    for base, label, config in ((project, "project rule", None), (home, "user rule", config_dir(home))):
        for path in rule_files(base, config):
            if has_paths_key(read_text(path)):
                on_demand.append("rule with paths: %s" % path)
            else:
                add(label, path, 0)
    index = 0
    while index < len(queue):  # breadth first, so a file imported twice is counted at its first and shallowest reach
        item = queue[index]
        index += 1
        if item.hops >= IMPORT_HOPS:
            continue
        for path in imports_of(item.text, os.path.dirname(item.path), home):
            add("import", path, item.hops + 1, item)
    git = None
    if any(item.movable for item in items):  # git is asked only when a file under the root could move
        git = tracked_files(project)
        for item in items:
            if git == GIT_FAILED or (git is not None and key(item.path) not in git):
                item.movable = False  # only a file git tracks is the project's to move
    return items, on_demand, git


def _repository_at_or_above(project):
    return any(os.path.exists(os.path.join(folder, ".git")) for folder in walk_dirs(project))


def tracked_files(project):
    """The files git tracks under the project root, as keys; None where there is no repository at or above the root;
    GIT_FAILED where git cannot answer (missing, a timeout, any other refusal). Git is asked once, from the root and
    with no path, so it is asked only about files under the root."""
    try:
        # run_git drops GIT_DIR, GIT_WORK_TREE, GIT_INDEX_FILE and the rest: they could point git at another
        # repository, and then "tracked" would mean something else than the project's own index
        done = atrio_paths.run_git(["ls-files", "-z"], cwd=project, capture_output=True, timeout=20,
                                   env=dict(os.environ, LC_ALL="C"))
    except (OSError, subprocess.SubprocessError):
        return GIT_FAILED
    if done.returncode == 0:
        names = done.stdout.decode("utf-8", errors="replace").split("\0")
        real = os.path.realpath(project)  # the same form key() gives, without a realpath call per tracked file
        return {os.path.normcase(os.path.normpath(os.path.join(real, name))) for name in names if name}
    if b"not a git repository" in (done.stderr or b"").lower() and not _repository_at_or_above(project):
        return None
    return GIT_FAILED


def project_folder_name(project):
    return re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(project))


def memory_folder(project, home):
    """The project's folder under `projects/` in the user's Claude folder (CLAUDE_CONFIG_DIR when set, else
    `<home>/.claude`), by its exact name only: a name matched in another case
    could be another project's folder on a case-sensitive disk, and on Windows the disk already ignores case."""
    path = os.path.join(config_dir(home), "projects", project_folder_name(project))
    return path if os.path.isdir(path) else None


def memory_item(folder):
    path = os.path.join(folder, "memory", "MEMORY.md") if folder else None
    if not path or not _is_file(path):
        return None, []
    with open(path, "rb") as handle:
        raw = handle.read()
    by_lines = b"".join(raw.splitlines(keepends=True)[:MEMORY_LINES])
    kept = by_lines[:MEMORY_BYTES]
    item = Item("memory index", path, kept.decode("utf-8", errors="replace"))
    notes = []
    if len(kept) < len(raw):
        notes.append("memory index past its limit: %d of %d bytes load" % (len(kept), len(raw)))
    topics = [n for n in os.listdir(os.path.dirname(path)) if n.lower().endswith(".md") and n != "MEMORY.md"]
    if topics:
        notes.append("memory topic files: %d" % len(topics))
    return item, notes


def _entries(path, limit=None):
    """The JSON entries of a transcript, one per line; a line that does not parse is skipped."""
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        for number, line in enumerate(handle):
            if limit is not None and number >= limit:
                return
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if isinstance(entry, dict):
                yield entry


def _attachment(entry):
    att = entry.get("attachment")
    return att if entry.get("type") == "attachment" and isinstance(att, dict) else None


def hook_text(stdout):
    """What a hook adds to the context: the additionalContext of its JSON, else its plain stdout."""
    if not isinstance(stdout, str):
        return ""
    try:
        data = json.loads(stdout)
    except ValueError:
        return stdout
    if isinstance(data, dict):
        out = data.get("hookSpecificOutput")
        if isinstance(out, dict) and isinstance(out.get("additionalContext"), str):
            return out["additionalContext"]
    return stdout


def loaded_chars(text):
    """A start hook's characters in the context: the text, or the 2,000-character preview when it is over the cap."""
    return HOOK_PREVIEW_CHARS if len(text) > HOOK_CAP_CHARS else len(text)


def start_transcript(folder):
    """The newest transcript of the folder that begins with a SessionStart `startup` or `clear` attachment."""
    if not folder or not os.path.isdir(folder):
        return None
    files = [os.path.join(folder, n) for n in os.listdir(folder) if n.endswith(".jsonl")]
    files = [f for f in files if _is_file(f)]
    files.sort(key=lambda f: (os.path.getmtime(f), f), reverse=True)
    for path in files:
        for entry in _entries(path, HEAD_ENTRIES):
            att = _attachment(entry)
            if att and att.get("type") == "hook_success" and att.get("hookName") in (
                    "SessionStart:startup", "SessionStart:clear"):
                return path
            if entry.get("type") == "user":
                break
    return None


def hook_items(path):
    """(start hooks, the first UserPromptSubmit hook or None) read from a transcript; each is (name, chars, raw)."""
    starts = []
    prompt = None
    before_first_prompt = True
    for entry in _entries(path):
        if entry.get("type") == "user":
            before_first_prompt = False
        att = _attachment(entry)
        if not att or att.get("type") != "hook_success":
            continue
        name = str(att.get("hookName", ""))
        if before_first_prompt and name in ("SessionStart:startup", "SessionStart:clear"):
            text = hook_text(att.get("stdout"))
            starts.append((name, loaded_chars(text), len(text)))
        elif prompt is None and (att.get("hookEvent") == "UserPromptSubmit" or name.startswith("UserPromptSubmit")):
            text = hook_text(att.get("stdout"))
            prompt = (name, loaded_chars(text), len(text))
    return starts, prompt


def sections(item):
    """The `#` and `##` sections of a file, outside fenced blocks: (title, lines, chars). The opening stays."""
    lines = item.text.splitlines(keepends=True)
    out = []
    current = None
    fenced = None
    for line in lines:
        mark = FENCE.match(line)
        if mark:
            if fenced is None:
                fenced = mark.group(1)
            elif mark.group(1) == fenced:
                fenced = None
        head = None if fenced is not None or mark else HEADING.match(line.rstrip("\r\n"))
        if head:
            current = [head.group(2), 0, 0]
            out.append(current)
        if current is not None:
            current[1] += 1
            current[2] += len(line)
    return [tuple(s) for s in out]


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40] or "section"


def proposal(files, total_tokens):
    """Which sections to move to a doc read on demand, largest first, until the projected total is at the threshold."""
    candidates = []
    used = {}
    for item in files:
        if not item.movable:
            continue
        parts = sections(item)
        if not parts and item.label.endswith("rule"):
            parts = [(os.path.splitext(os.path.basename(item.path))[0], item.lines, item.chars)]
        for title, count, chars in parts:
            name = slug(title)
            used[name] = used.get(name, 0) + 1
            if used[name] > 1:
                name = "%s-%d" % (name, used[name])
            pointer = "- %s: docs/start-rules/%s.md" % (title, name)
            gain = tokens(chars) - tokens(len(pointer) + 1)
            if tokens(chars) >= MIN_SECTION_TOKENS and gain > 0:
                candidates.append((gain, item, title, count, chars, pointer))
    candidates.sort(key=lambda c: (-c[0], c[1].path, c[2]))
    chosen = []
    projected = total_tokens
    for cand in candidates:
        if projected <= THRESHOLD_TOKENS:
            break
        chosen.append(cand)
        projected -= cand[0]
    return chosen, projected, len(candidates)


def measure(project, home, managed=None, top=None):
    """Everything the report holds: the files, the memory item, the hook lines, the notes, the total."""
    files, notes, git = load_files(project, home, managed, top)
    folder = memory_folder(project, home)
    memory, memory_notes = memory_item(folder)
    notes += memory_notes
    transcript = start_transcript(folder)
    starts, prompt = hook_items(transcript) if transcript else ([], None)
    chars = sum(i.chars for i in files) + (memory.chars if memory else 0)
    chars += sum(h[1] for h in starts) + (prompt[1] if prompt else 0)
    return {"files": files, "memory": memory, "memory_folder": folder, "transcript": transcript,
            "starts": starts, "prompt": prompt, "notes": notes, "chars": chars, "tokens": tokens(chars), "git": git}


def subfolder_notes(project, counted=()):
    """Instruction files in subfolders of the project: loaded on demand, so only listed."""
    found = []
    scanned = 0
    for folder, subs, files in os.walk(project):
        subs[:] = sorted(s for s in subs if s not in SKIP_DIRS)
        scanned += 1
        if scanned > SCAN_DIRS:
            break
        if os.path.abspath(folder) == os.path.abspath(project):
            continue
        for name in ("CLAUDE.md", "AGENTS.md"):
            if name in files and key(os.path.join(folder, name)) not in counted:
                found.append("subfolder instruction file: %s" % os.path.join(folder, name))
    return found


def definition_notes(project):
    """Skill and agent definitions of the project: listed, not counted."""
    found = []
    base = os.path.join(project, ".claude")
    skills = os.path.join(base, "skills")
    if os.path.isdir(skills):
        for name in sorted(os.listdir(skills)):
            path = os.path.join(skills, name, "SKILL.md")
            if _is_file(path):
                found.append("skill definition: %s" % path)
    agents = os.path.join(base, "agents")
    if os.path.isdir(agents):
        for name in sorted(os.listdir(agents)):
            if name.lower().endswith(".md") and _is_file(os.path.join(agents, name)):
                found.append("agent definition: %s" % os.path.join(agents, name))
    return found


def report(project, home, managed=None, top=None, out=print):
    data = measure(project, home, managed, top)
    rows = [(i.tokens, "import, hop %d" % i.hops if i.hops else i.label, i.path, i.lines,
             " past the docs' guidance of %d lines" % GUIDANCE_LINES
             if i.label in ("instruction file", "user instruction file") and i.lines > GUIDANCE_LINES else "")
            for i in data["files"]]
    if data["memory"]:
        m = data["memory"]
        rows.append((m.tokens, "memory index", m.path, m.lines, ""))
    for name, chars, raw in data["starts"]:
        rows.append((tokens(chars), "start hook", name, None,
                     " (preview of %d characters)" % chars if raw > HOOK_CAP_CHARS else ""))
    if data["prompt"]:
        name, chars, raw = data["prompt"]
        rows.append((tokens(chars), "first prompt hook, paid on every prompt", name, None,
                     " (preview of %d characters)" % chars if raw > HOOK_CAP_CHARS else ""))
    rows.sort(key=lambda r: (-r[0], r[2]))
    out("start load of %s (estimated tokens: characters / 2.7, rounded up)" % os.path.abspath(project))
    for count, label, where, lines, note in rows:
        out("  %7d  %s: %s%s%s" % (count, label, where, "" if lines is None else " (%d lines)" % lines, note))
    if data["memory_folder"]:
        out("  memory folder read: %s" % os.path.basename(data["memory_folder"]))
    if data["transcript"]:
        out("  hooks read from the transcript: %s" % os.path.basename(data["transcript"]))
    else:
        out("  hooks: not measured (no transcript begins with a SessionStart startup or clear attachment)")
    if not data["memory_folder"]:
        out("  memory: no folder found for this project under the user's projects folder")
    counted = set(key(i.path) for i in data["files"])
    for note in data["notes"] + subfolder_notes(project, counted) + definition_notes(project):
        out("  on demand, not counted: %s" % note)
    out("TOTAL  %d estimated tokens (threshold %d, an estimate that errs high)" % (data["tokens"], THRESHOLD_TOKENS))
    if data["tokens"] <= THRESHOLD_TOKENS:
        out("no proposal: the start load is at or under the threshold.")
        return data
    chosen, projected, available = proposal(data["files"], data["tokens"])
    out("PROPOSAL  over the threshold; nothing has been changed. Move these sections to a doc read on demand, and keep")
    out("in the instruction file a short index, one line to each with its pointer, so no rule is lost:")
    for gain, item, title, count, chars, pointer in chosen:
        out("  - '%s' in %s (%d lines, %d tokens, saves about %d): index line  %s" % (
            title, item.path, count, tokens(chars), gain, pointer))
    if data["git"] == GIT_FAILED:
        out("  git could not answer, so nothing is proposed: only a file git tracks is the project's to move")
    elif not chosen:
        out("  (no section of a counted file is large enough to move; the weight is in the hooks, the memory index "
            "or files without headings)")
    out("  projected total after the moves: about %d tokens%s" % (
        projected, "" if projected <= THRESHOLD_TOKENS else " (still over: %d candidates in all)" % available))
    for item in data["files"]:
        if not item.movable:
            hint = ""
            if item.importers:
                hint = "; drop or narrow the import in %s" % ", ".join(item.importers)
            out("  not this project's to move: %s (%s, %d tokens%s)" % (item.path, item.label, item.tokens, hint))
    out("Applies only on the CEO's word: instruction files are CEO-gated.")
    return data


def main(argv):
    parser = argparse.ArgumentParser(description="Measure what a session loads before its first word.")
    parser.add_argument("--project", help="the project root (default: the current folder)")
    parser.add_argument("--home", help="the user's folder (default: the real one)")
    parser.add_argument("--managed", help="the managed policy folder (default: the platform's)")
    parser.add_argument("--walk-top", help="stop the walk up from the project at this folder")
    try:
        args = parser.parse_args(argv)
    except SystemExit:
        return 2
    project = os.path.abspath(args.project or os.getcwd())
    if not os.path.isdir(project):
        sys.stderr.write("atrio_startload: no such folder: %s\n" % project)
        return 2
    home = os.path.abspath(args.home) if args.home else os.path.expanduser("~")
    managed = os.path.abspath(args.managed) if args.managed else managed_dir()
    report(project, home, managed, args.walk_top)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
