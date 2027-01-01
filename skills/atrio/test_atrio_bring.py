"""Tests for atrio_bring.py: a project with roles, a board and a gauge of its own comes to 2.10 (ticket T-42).

Each test builds a made-up project with invented names and plays the window's part in the working copy: it takes the old
pages and gauge lines out, sets the copy up with `atrio_adopt.py`, commits, and answers the entries of `move.json`.
Git is real, the setup's check and the gauge's `hooks` command run as they do for a user.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402
import atrio_bring as bring  # noqa: E402

run_git = ad._paths().run_git
GAUGE = HERE.parent / "compaction-roleopt" / "roleopt_gauge.py"
SECRET = "kZ9qPw+Vm7aa/Tn4QsX=="
PIECES = ("kZ9qPw", "Vm7aa", "Tn4QsX")
TRUST = "# Trust\n\none\n\ntwo\n\nthree\n\nfour\n\nfive\n"
OLD_GAUGE = "python .claude/hooks/old_gauge.py prompt"
OLD_COMPACT = "python .claude/hooks/old_gauge.py pre-compact"
KEPT_HOOK = "backup --token " + SECRET
LOCAL = ".claude/settings.local.json"
CTO = ".claude/skills/harbor-cto/SKILL.md"
AGENT = ".claude/agents/helper.md"


def named(why):
    """A test's name from the reason it waits for: one word, so that `-k` can pick it."""
    return re.sub(r"\W+", "_", why)


def put(root, rel, text):
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def read(root, rel):
    return (Path(root) / rel).read_bytes().decode("utf-8")


def git(root, *args):
    done = run_git(list(args), cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert done.returncode == 0, done.stderr.decode("utf-8", "replace")
    return done.stdout.decode("utf-8", "replace").strip()


def commit(root, message="work"):
    git(root, "add", "-A")
    git(root, "commit", "-q", "--allow-empty", "-m", message)


def tree(root):
    """Every file with its bytes and every folder, but git's own."""
    files, folders = {}, []
    for base, dirs, names in os.walk(str(root)):
        dirs[:] = sorted(d for d in dirs if d != ".git")
        folders.append(os.path.relpath(base, str(root)).replace(os.sep, "/"))
        for name in names:
            path = os.path.join(base, name)
            with open(path, "rb") as handle:
                files[os.path.relpath(path, str(root)).replace(os.sep, "/")] = handle.read()
    return files, sorted(folders)


def hooks(*entries):
    out = {}
    for event, matcher, command in entries:
        group = {"hooks": [{"type": "command", "command": command}]}
        out.setdefault(event, []).append(group if matcher is None else dict(group, matcher=matcher))
    return out


def our_gauge():
    """The eight entries that /compaction-roleopt writes."""
    start = ('p="%s"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; "$p" -I "%s" '
             % (sys.executable, GAUGE))
    hold = "pre-compact --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1"
    return [(event, matcher, start + (hold if event == "PreCompact" else mode + " || exit 1"))
            for event, matcher, mode in (
                ("UserPromptSubmit", None, "prompt"), ("PostToolUse", "*", "post-tool"), ("PreCompact", None, ""),
                ("SessionStart", "compact|resume", "session-start"), ("Stop", None, "stop"),
                ("PreToolUse", "Agent", "pre-tool"), ("PreToolUse", "Read", "pre-tool"),
                ("PreToolUse", "Bash|PowerShell", "pre-tool"))]


def gauges(root):
    """(the old gauge's entries, ours) in the project's settings files."""
    old = ours = 0
    for hook in ad.settings_hooks(str(root)):
        ours += hook["whose"] == "gauge"
        old += "old_gauge" in hook["text"]
    return old, ours


REAL_CHECK = ("test_the_move_brings_the_project_over_and_its_first_ticket_is_made",)


def written_hooks(project, *option, out=print, env=None):
    """In the place of the setup's check, which starts the guard many times: it passes, and prints the true hooks."""
    if option != ("--print-hooks",):
        return 0, ""
    roles = sorted(json.loads(read(project, ".claude/atrio.json"))["write_allowlist"])
    return 0, json.dumps(ad._unit("atrio_check").canonical(str(project), roles))


@pytest.fixture(autouse=True)
def machine(request, tmp_path, monkeypatch):
    # the real check runs where the whole move is shown and where its failure is the reason to stop
    if request.function.__name__ not in REAL_CHECK and "setup_check" not in request.node.name:
        monkeypatch.setattr(ad, "_check", written_hooks)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    monkeypatch.setenv("CLAUDECODE", "")  # so that what a test sets is taken away again
    monkeypatch.delenv("CLAUDECODE")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv("GIT_%s_NAME" % who, "h")
        monkeypatch.setenv("GIT_%s_EMAIL" % who, "h@example.com")


def make(tmp_path, variant):
    """`ignored`: the role pages and the gauge's program are ignored by git, and `main` takes pull requests only.
    `board-branch`: git holds the pages, and the old board lies on another branch."""
    root = tmp_path / "old harbor"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "core.autocrlf", "false")  # the trees are held byte for byte; Windows' ends have a test
    ignore = LOCAL + "\n"
    if variant == "ignored":
        ignore += ".claude/skills/harbor-*/\n.claude/hooks/\n.claude/roleopt.json\n"
    put(root, ".gitignore", ignore)
    put(root, "src/app.py", "print('harbor')\n")
    put(root, "docs/trust.md", TRUST)
    put(root, ".claude/skills/harbor-cto/SKILL.md", "---\nname: harbor-cto\n---\n# Our own lead\n")
    put(root, ".claude/skills/harbor-tl/SKILL.md", "---\nname: harbor-tl\n---\n# Our own team lead\n")
    put(root, AGENT, "# Helper\nOurs.\n")
    # settings of the same names as ATRIO's: the second project's say that the board lies on another branch
    put(root, ".claude/roleopt.json", json.dumps({"roles": {"harbor-cto": {}}}))
    if variant == "board-branch":
        put(root, ".claude/atrio.json", json.dumps({"records": {"path": "board", "branch": "board-branch"}}))
    put(root, ".claude/commands/ship.md", "Ship it.\n")
    put(root, ".claude/hooks/old_gauge.py", "print('gauge')\n")
    put(root, ".claude/settings.json", json.dumps({"permissions": {"allow": ["Bash(make test)"]}}, indent=2) + "\n")
    put(root, LOCAL, json.dumps({"env": {"ATRIO_PY": sys.executable, "TOKEN": SECRET}, "hooks": hooks(
        ("UserPromptSubmit", None, OLD_GAUGE), ("UserPromptSubmit", None, KEPT_HOOK),
        ("PreCompact", None, OLD_COMPACT))}, indent=2))
    if variant == "ignored":
        commit(root, "the project as it is")
        remote = tmp_path / "origin.git"
        git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
        git(root, "remote", "add", "origin", str(remote))
        git(root, "push", "-q", "origin", "main")
        put(remote, "hooks/pre-receive", "#!/bin/sh\nwhile read a b ref; do [ \"$ref\" = refs/heads/main ] && exit 1; "
            "done\nexit 0\n")
        os.chmod(str(remote / "hooks" / "pre-receive"), 0o755)
        git(root, "checkout", "-q", "-b", "work")
    else:
        commit(root, "the project as it is")
        git(root, "checkout", "-q", "-b", "board-branch")
        put(root, "board/BOARD.md", "# The old board\n")
        commit(root, "the old board")
        git(root, "checkout", "-q", "main")
    return root


def branch_of(variant):
    return "work" if variant == "ignored" else "main"


def said():
    lines = []
    return lines, lines.append


def start(root, variant):
    lines, out = said()
    bring.start(str(root), branch_of(variant), out=out)
    return "\n".join(lines)


def work(root, variant, gauge=True, extra=None):
    """What the window does in the working copy, ending in one commit. Returns the copy."""
    state = bring.open_move(str(root))
    copy = Path(state["copy"])
    for name in ("harbor-cto", "harbor-tl"):
        shutil.rmtree(str(copy / ".claude" / "skills" / name), ignore_errors=True)
    for name in ("atrio.json", "roleopt.json"):  # ATRIO's are written anew
        if (copy / ".claude" / name).exists():
            (copy / ".claude" / name).unlink()
    put(copy, ".gitignore", "".join(line for line in read(copy, ".gitignore").splitlines(True)
                                    if "harbor" not in line and "roleopt" not in line))
    put(copy, "docs/trust.md", read(copy, "docs/trust.md").replace("two", "two, and the project's rule"))
    put(copy, ".claude/atrio/roles.json", json.dumps({
        "name": "harbor", "title": "harbor", "board": "journal", "integration_branch": branch_of(variant),
        "required_check": ["{python}", "-m", "unittest", "-q"], "autocompact": 400000,
        "models": {"worker": "model-w", "reviewer": "model-r", "helper": "model-h"},
        "paths": {"code": ["src/**"]}, "risky": [], "this_project": {}}, indent=2))
    quiet = [].append
    ad.copy(str(copy), out=quiet)
    ad.roles(str(copy), out=quiet)
    ad.board(str(copy), out=quiet)
    local = json.loads(read(copy, LOCAL))
    local["hooks"] = hooks(*([("UserPromptSubmit", None, KEPT_HOOK)] + (our_gauge() if gauge else [])))
    put(copy, LOCAL, json.dumps(local, indent=2))
    ad.arm(str(copy), out=quiet)
    if extra:
        extra(copy)
    commit(copy, "move to ATRIO")
    return copy


def answer(root, **by_file):
    """Every entry gets its answer: the old gauge's lines and the role pages go, the rest stays. `by_file` sets
    another one for a file."""
    state = bring.open_move(str(root))
    for entry in state["entries"]:
        if entry["kind"] == "hook":
            entry["answer"] = "goes" if entry["gauge"] else "stays"
        else:
            entry["answer"] = "goes" if entry["role"] else "stays"
        entry["answer"] = by_file.get(entry["file"], entry["answer"])
    bring.save(state)


def moved_in(root):
    lines, out = said()
    bring.bring_in(str(root), out=out)
    return "\n".join(lines)


def taken_back(root):
    lines, out = said()
    bring.back(str(root), out=out)
    return "\n".join(lines)


def prepared(tmp_path, variant, **more):
    root = make(tmp_path, variant)
    start(root, variant)
    work(root, variant, **more)
    answer(root)
    return root


def head(root):
    return git(root, "rev-parse", "HEAD")


VARIANTS = ("ignored", "board-branch")


@pytest.mark.parametrize("variant", VARIANTS)
def test_the_move_brings_the_project_over_and_its_first_ticket_is_made(tmp_path, variant):
    root = make(tmp_path, variant)
    before = tree(root)
    text = start(root, variant)
    assert tree(root) == before and git(root, "status", "--porcelain") == ""
    copy = work(root, variant)
    assert tree(root) == before
    answer(root)
    old = head(root)
    text += moved_in(root)
    assert git(root, "rev-list", "--count", old + "..HEAD") == "1"
    assert gauges(root) == (0, 8)
    assert "Our own" not in read(root, CTO) and "## This project" in read(root, CTO)
    assert read(root, AGENT) == "# Helper\nOurs.\n" and read(root, ".claude/commands/ship.md") == "Ship it.\n"
    local = json.loads(read(root, LOCAL))
    assert local["env"]["TOKEN"] == SECRET and local["hooks"]["UserPromptSubmit"][0]["hooks"][0][
        "command"] == KEPT_HOOK
    assert git(root, "status", "--porcelain") == ""
    lines, out = said()
    assert ad._check(str(root), out=out)[0] == 0, lines
    assert ad.project_kind(str(root))[0] == "on 2.10"
    made = subprocess.run([sys.executable, "-I", str(root / ".claude/atrio/tools/atrio_tasks.py"), "new", "task",
                           "Paint the door"], cwd=str(root), capture_output=True, text=True)
    assert made.returncode == 0, made.stdout + made.stderr
    assert (root / "journal" / "tasks" / "single" / "T-1.md").is_file()
    if variant == "board-branch":
        assert git(root, "show", "board-branch:board/BOARD.md") == "# The old board"
    else:
        git(root, "push", "-q", "origin", "work")
    assert not (copy / LOCAL).exists()  # it holds what the project's own holds, so it does not lie twice
    for piece in PIECES:
        assert piece not in text, piece
        assert piece not in git(root, "log", "-p", old + "..HEAD"), piece
    moves = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves"
    saved = b"".join(p.read_bytes() for p in moves.rglob("*") if p.is_file() and p.name != "move.json")
    assert SECRET.encode() in saved
    assert SECRET not in (next(moves.glob("*/move.json"))).read_text(encoding="utf-8")


@pytest.mark.parametrize("variant", VARIANTS)
def test_one_step_brings_the_old_state_back_file_for_file(tmp_path, variant):
    root = make(tmp_path, variant)
    before, old_tree = tree(root), git(root, "rev-parse", "HEAD^{tree}")
    start(root, variant)
    work(root, variant)
    answer(root)
    moved_in(root)
    text = taken_back(root)
    assert tree(root) == before
    assert git(root, "rev-parse", "HEAD^{tree}") == old_tree and git(root, "status", "--porcelain") == ""
    assert gauges(root) == (2, 0)
    for piece in PIECES:
        assert piece not in text
    with pytest.raises(ad.Stop, match="no move"):
        taken_back(root)


def test_with_windows_line_ends_the_move_goes_both_ways(tmp_path):
    root = make(tmp_path, "board-branch")
    git(root, "config", "core.autocrlf", "true")
    for rel in git(root, "ls-files").splitlines():
        (root / rel).unlink()
    git(root, "checkout", "-q", "--", ".")

    def folded():
        files, folders = tree(root)
        return {rel: data.replace(b"\r\n", b"\n") for rel, data in files.items()}, folders
    before = folded()
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    moved_in(root)
    taken_back(root)
    assert folded() == before and git(root, "status", "--porcelain") == ""


def test_a_plain_merge_loses_the_ignored_page_which_the_saving_prevents(tmp_path):
    root = prepared(tmp_path, "ignored")
    git(root, "merge", "-q", "--ff-only", "atrio-move")
    assert "Our own" not in read(root, CTO)
    moves = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves"
    assert "Our own lead" in next(moves.glob("*/files/" + CTO)).read_text(encoding="utf-8")


STEPS = ("take_commit", "drop_old_pages", "replace_local")


def breaks_at(monkeypatch, name, after):
    real = getattr(bring, name)

    def step(*args):
        if after:
            real(*args)
        raise KeyboardInterrupt
    monkeypatch.setattr(bring, name, step)


@pytest.mark.parametrize("after", [False, True])
@pytest.mark.parametrize("step", STEPS)
@pytest.mark.parametrize("variant", VARIANTS)
def test_broken_off_anywhere_the_same_command_finishes_and_back_still_works(tmp_path, monkeypatch, variant, step,
                                                                           after):
    root = make(tmp_path, variant)
    before = tree(root)
    start(root, variant)
    work(root, variant)
    answer(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, step, after)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    old, ours = gauges(root)
    assert not (old and ours)
    if step == "take_commit" and not after:
        assert tree(root) == before and git(root, "status", "--porcelain") == ""
    saved = tmp_path / "copy of the broken state"
    shutil.copytree(str(root), str(saved), symlinks=True)
    moved_in(root)
    assert gauges(root) == (0, 8) and "Our own" not in read(root, CTO)
    assert git(root, "status", "--porcelain") == ""
    taken_back(root)
    assert tree(root) == before


@pytest.mark.parametrize("after", [False, True])
@pytest.mark.parametrize("step", STEPS)
def test_back_from_a_broken_off_move_gives_the_old_state(tmp_path, monkeypatch, step, after):
    root = make(tmp_path, "ignored")
    before = tree(root)
    start(root, "ignored")
    work(root, "ignored")
    answer(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, step, after)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    taken_back(root)
    assert tree(root) == before


@pytest.mark.parametrize("after", [False, True])
@pytest.mark.parametrize("step", ("restore_local", "take_commit", "restore_files", "drop_seats"))
def test_a_broken_off_way_back_finishes(tmp_path, monkeypatch, step, after):
    root = make(tmp_path, "ignored")
    before = tree(root)
    start(root, "ignored")
    work(root, "ignored")
    answer(root)
    moved_in(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, step, after)
        with pytest.raises(KeyboardInterrupt):
            taken_back(root)
    old, ours = gauges(root)
    assert not (old and ours)
    taken_back(root)
    assert tree(root) == before


def test_back_before_in_closes_the_move_and_touches_nothing(tmp_path):
    root = make(tmp_path, "board-branch")
    before = tree(root)
    start(root, "board-branch")
    copy = work(root, "board-branch")
    taken_back(root)
    assert tree(root) == before and not (copy / LOCAL).exists()
    with pytest.raises(ad.Stop, match="atrio-move"):  # the copy is the CEO's to remove
        start(root, "board-branch")
    git(root, "worktree", "remove", "--force", str(copy))
    git(root, "branch", "-q", "-D", "atrio-move")
    start(root, "board-branch")


def used(root):
    """The moved project after some work: the board, a page of docs, a role page and the code have changed."""
    put(root, "journal/state/cto.md", read(root, "journal/state/cto.md") + "\nUsed.\n")
    put(root, "journal/BACKLOG.md", "# Finds\n\n- one\n")
    put(root, "docs/glossary.md", read(root, "docs/glossary.md") + "\nA word of ours.\n")
    put(root, CTO, read(root, CTO) + "- a later line\n")
    put(root, "src/app.py", "print('harbor, later')\n")
    put(root, ".claude/atrio/seats/harbor-cto.json", "{}")
    put(root, "docs/trust.md", read(root, "docs/trust.md").replace("five", "five, later"))
    commit(root, "work after the move")


def test_back_after_use_keeps_the_new_board_and_the_later_work(tmp_path):
    root = prepared(tmp_path, "ignored")
    moved_in(root)
    used(root)
    moved = head(root)
    text = taken_back(root)
    assert "Our own lead" in read(root, CTO)
    assert read(root, "journal/state/cto.md").endswith("Used.\n") and (root / "journal/PROJECT.md").is_file()
    assert read(root, "docs/glossary.md").endswith("A word of ours.\n")
    assert read(root, "src/app.py") == "print('harbor, later')\n"
    assert read(root, "docs/trust.md") == TRUST.replace("five", "five, later")  # both changes of one page
    assert not (root / "docs/gauge.md").exists() and not (root / ".claude/atrio").exists()
    assert "journal" in text and "docs/glossary.md" in text
    assert git(root, "rev-parse", "HEAD~1") == moved  # one commit that undoes, nothing rewritten
    assert gauges(root) == (2, 0)


def test_back_stops_where_git_cannot_join_a_later_change_and_changes_nothing(tmp_path):
    root = prepared(tmp_path, "board-branch")
    moved_in(root)
    put(root, "docs/trust.md", read(root, "docs/trust.md").replace("two, and the project's rule", "two, later"))
    commit(root, "the same line")
    before, old = tree(root), head(root)
    with pytest.raises(ad.Stop, match="docs/trust.md"):
        taken_back(root)
    assert tree(root) == before and head(root) == old and gauges(root) == (0, 8)


def test_what_git_would_write_over_without_a_word_is_saved_first(tmp_path):
    root = make(tmp_path, "board-branch")
    rules = read(root, ".gitignore")
    put(root, ".gitignore", rules + "docs/gauge.md\n")
    commit(root, "a page that git does not hold")
    put(root, "docs/gauge.md", "Our own gauge page.\n")  # outside .claude/, and a page that `board` writes
    before = tree(root)
    start(root, "board-branch")

    def window(copy):
        put(copy, ".gitignore", "".join(line for line in read(copy, ".gitignore").splitlines(True)
                                        if "gauge" not in line))
        (copy / ".claude/commands/ship.md").unlink()
    work(root, "board-branch", extra=window)
    answer(root, **{".claude/commands/ship.md": "goes"})
    moved_in(root)
    assert "Our own" not in read(root, "docs/gauge.md")
    put(root, ".git/info/exclude", ".claude/commands/ship.md\n")
    put(root, ".claude/commands/ship.md", "Written after the move.\n")
    taken_back(root)
    assert tree(root)[0] == before[0]
    moves = Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves"
    assert next(moves.glob("*/later/*/.claude/commands/ship.md")).read_bytes() == b"Written after the move.\n"


def test_a_record_that_cannot_be_read_stops_every_step(tmp_path):
    root = prepared(tmp_path, "board-branch")
    state = bring.open_move(str(root))
    put(state["folder"], "move.json", "{")
    with pytest.raises(ad.Stop, match="cannot be read"):
        moved_in(root)


def test_back_wants_the_branch_of_the_move(tmp_path):
    root = prepared(tmp_path, "board-branch")
    moved_in(root)
    git(root, "checkout", "-q", "-b", "other")
    with pytest.raises(ad.Stop, match="does not stand on main"):
        taken_back(root)
    assert gauges(root) == (0, 8)


def test_back_wants_a_clean_checkout(tmp_path):
    root = prepared(tmp_path, "board-branch")
    moved_in(root)
    put(root, "src/app.py", "print('not committed')\n")
    before = tree(root)
    with pytest.raises(ad.Stop, match="src/app.py"):
        taken_back(root)
    assert tree(root) == before


# ------------------------------------------------------------------------------------------------ reasons to stop

def set_answer(root, value, **want):
    state = bring.open_move(str(root))
    hits = [e for e in state["entries"] if all(e.get(k) == v for k, v in want.items())]
    assert hits, want
    hits[0]["answer"] = value
    bring.save(state)


def edit(folder, rel, old, new):
    text = read(folder, rel)
    assert old in text, (rel, old)
    put(folder, rel, text.replace(old, new))


def in_copy(change):
    """A harm in the working copy, amended into its one commit."""
    def harm(root, copy):
        change(copy)
        git(copy, "add", "-A")
        git(copy, "commit", "-q", "--amend", "--no-edit")
    return harm


def edit_local(folder, change):
    data = json.loads(read(folder, LOCAL))
    change(data)
    put(folder, LOCAL, json.dumps(data, indent=2))


def second_commit(_root, copy):
    put(copy, "src/more.py", "\n")
    commit(copy, "more")


def moved_on(root, _copy):
    put(root, "src/app.py", "print('on')\n")
    commit(root, "the project moved on")


def edit_tracked_settings(copy):
    data = json.loads(read(copy, ".claude/settings.json"))
    data["hooks"] = dict(data.get("hooks", {}), **hooks(our_gauge()[0]))
    put(copy, ".claude/settings.json", json.dumps(data, indent=2))


def no_interpreter(root, copy):
    edit_local(copy, lambda d: d["env"].pop("ATRIO_PY"))
    os.environ.pop("ATRIO_PY")


HARMS = [
    (lambda r, c: set_answer(r, None, kind="hook"), "no answer"),
    (lambda r, c: set_answer(r, "maybe", kind="page", file=AGENT), "no answer"),
    (lambda r, c: set_answer(r, "stays", kind="page", file=CTO), "a role page always goes"),
    (lambda r, c: edit_local(c, lambda d: d["hooks"]["UserPromptSubmit"].pop(0)), "gone, and was not answered"),
    (lambda r, c: set_answer(r, "goes", kind="hook", gauge=False), "still there"),
    (lambda r, c: set_answer(r, "stays", kind="hook", gauge=True), "may be a gauge"),
    (lambda r, c: set_answer(r, "goes", kind="page", file=AGENT), "still there"),
    (lambda r, c: put(r, "src/app.py", "dirty\n"), "not clean"),
    (lambda r, c: put(c, "src/app.py", "dirty\n"), "the working copy is not clean"),
    (second_commit, "one commit"),
    (moved_on, "one commit"),
    (lambda r, c: put(r, ".claude/hooks/old_gauge.py", "print('changed')\n"), "changed since it was saved"),
    (lambda r, c: put(r, CTO, "# changed\n"), "changed since"),
    (lambda r, c: put(r, ".claude/commands/new.md", "New.\n"), "not clean"),
    (lambda r, c: put(r, ".claude/skills/harbor-architect/SKILL.md", "Late.\n"), "has no entry"),
    (in_copy(lambda c: put(c, ".claude/settings.json", "{}\n")), "setup check"),
    (lambda r, c: edit_local(c, lambda d: d["hooks"].pop("Stop")), "eight hook entries"),
    (in_copy(edit_tracked_settings), "settings.local.json only"),
    (in_copy(lambda c: put(c, AGENT, "a \u2014 b\n")), "U\\+2014"),
    (lambda r, c: put(r, "journal/mine.txt", "x\n") or put(r, ".git/info/exclude", "journal/\n"),
     "journal is there already"),
    (in_copy(lambda c: edit(c, ".claude/atrio/roles.json", '"integration_branch": "work"',
                            '"integration_branch": "trunk"')), "another branch"),
    (in_copy(lambda c: edit(c, ".claude/settings.json", '"hooks": {',
                            '"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "%s"}]}],' % OLD_GAUGE)),
     "an old gauge is still there"),
    (no_interpreter, "ATRIO_PY"),
    (lambda r, c: os.environ.__setitem__("CLAUDECODE", "1"), "inside a session"),
]


@pytest.mark.parametrize("harm, why", HARMS, ids=[named(why) + "-%d" % n for n, (_h, why) in enumerate(HARMS)])
def test_in_stops_with_nothing_changed(tmp_path, monkeypatch, harm, why):
    root = make(tmp_path, "ignored")
    start(root, "ignored")
    copy = work(root, "ignored")
    answer(root)
    harm(root, copy)
    before, old = tree(root), head(root)
    with pytest.raises(ad.Stop, match=why) as stopped:
        moved_in(root)
    assert tree(root) == before and head(root) == old
    for piece in PIECES:
        assert piece not in str(stopped.value)


def rebased(root, copy):
    """The project moved on and the window brought the copy onto it again: only `start`'s entries are old."""
    git(copy, "rebase", "-q", "main")


def forgets_a_hook(root, _copy):
    state = bring.open_move(str(root))
    state["entries"] = [e for e in state["entries"] if e != [x for x in state["entries"] if x["kind"] == "hook"][-1]]
    bring.save(state)


LATER = [
    (lambda r, c: (put(r, AGENT, "# Helper, later\n"), commit(r), rebased(r, c)), "changed since `start`"),
    (lambda r, c: (put(r, ".claude/commands/new.md", "New.\n"), commit(r), rebased(r, c)), "has no entry"),
    (forgets_a_hook, "not those that `start` saw"),
    (lambda r, c: git(r, "checkout", "-q", "-b", "other"), "does not stand on main"),
    (lambda r, c: git(r, "worktree", "remove", "--force", str(c)), "is not there on the branch"),
]


@pytest.mark.parametrize("harm, why", LATER, ids=[named(why) for _h, why in LATER])
def test_in_stops_at_what_came_after_start(tmp_path, harm, why):
    root = make(tmp_path, "board-branch")
    start(root, "board-branch")
    copy = work(root, "board-branch")
    answer(root)
    harm(root, copy)
    old = head(root)
    with pytest.raises(ad.Stop, match=why):
        moved_in(root)
    assert head(root) == old and gauges(root) == (2, 0)


def test_in_the_middle_of_a_move_what_was_changed_is_not_written_over(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    before = tree(root)
    with pytest.raises(ad.Stop, match="no move is open"):
        moved_in(tmp_path / "elsewhere")
    with monkeypatch.context() as patch:
        breaks_at(patch, "drop_old_pages", True)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    ours = read(root, LOCAL)
    edit_local(root, lambda d: d.update(later=True))
    with pytest.raises(ad.Stop, match="settings.local.json changed since it was saved"):
        moved_in(root)
    assert "later" in read(root, LOCAL)
    put(root, LOCAL, ours)
    put(root, "src/app.py", "print('on')\n")
    commit(root, "the project moved on")
    with pytest.raises(ad.Stop, match="moved on in the middle"):
        moved_in(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, "restore_local", True)
        with pytest.raises(KeyboardInterrupt):
            taken_back(root)
    with pytest.raises(ad.Stop, match="way back is under way"):
        moved_in(root)
    taken_back(root)
    assert read(root, "src/app.py") == "print('on')\n"
    assert {k: v for k, v in tree(root)[0].items() if k != "src/app.py"} == {
        k: v for k, v in before[0].items() if k != "src/app.py"}


def test_start_stops_where_the_hooks_cannot_be_read(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, LOCAL, "{" + SECRET)
    with pytest.raises(ad.Stop, match="cannot be read") as stopped:
        start(root, "board-branch")
    assert SECRET not in str(stopped.value)


def test_a_root_board_page_that_was_used_stays_and_the_setup_check_passes(tmp_path):
    page = "# Harbor\n\nOur page.\n"
    headed = page + "\nRefreshed: 2027-01-01\n\n## Waits for you\n\n## In work\n"
    root = make(tmp_path, "board-branch")
    put(root, "BOARD.md", page)
    commit(root, "the CEO's page")
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: put(c, "BOARD.md", headed))
    answer(root)
    moved_in(root)
    named_in = [read(root, ".claude/roleopt.json")] + [p.read_text(encoding="utf-8")
                                                       for p in (root / ".claude" / "skills").glob("*/SKILL.md")]
    assert "BOARD.md" in named_in[0] and any("BOARD.md" in text for text in named_in[1:])
    assert not any("journal/BOARD.md" in text for text in named_in)
    assert read(root, "BOARD.md") == headed and not (root / "journal" / "BOARD.md").exists()
    lines, out = said()
    assert ad._check(str(root), out=out)[0] == 0, lines
    later = headed.replace("2027-01-01", "2027-01-02").replace("## In work\n", "## In work\n- T-1\n")
    put(root, "BOARD.md", later)
    commit(root, "the first day of use")
    text = taken_back(root)
    assert read(root, "BOARD.md") == later and "stays      BOARD.md:" in text
    assert "Our own lead" in read(root, CTO) and read(root, "docs/trust.md") == TRUST
    assert gauges(root) == (2, 0) and not (root / ".claude/atrio").exists()


def test_a_root_board_page_that_was_deleted_is_not_said_to_stay(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, "BOARD.md", "# Harbor\n")
    commit(root, "the CEO's page")
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: put(c, "BOARD.md", "# Harbor\n\n## Waits for you\n"))
    answer(root)
    moved_in(root)
    git(root, "rm", "-q", "BOARD.md")
    commit(root, "the page goes")
    before, old = tree(root), head(root)
    with pytest.raises(ad.Stop, match="BOARD.md"):
        taken_back(root)
    assert tree(root) == before and head(root) == old


def test_a_page_with_hooks_that_stays_needs_its_own_answer(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, ".claude/skills/notes/SKILL.md", "---\nname: notes\nhooks: \"" + SECRET + "\"\n---\nNotes.\n")  # in its header
    commit(root, "a page with hooks")
    text = start(root, "board-branch")
    assert "line 3" in text and SECRET not in text
    work(root, "board-branch", extra=lambda c: put(c, ".claude/skills/notes/SKILL.md", "Notes.\n"))
    answer(root)
    before = tree(root)
    with pytest.raises(ad.Stop, match="`hooks:`"):
        moved_in(root)
    assert tree(root) == before
    set_answer(root, "stays, no gauge", file=".claude/skills/notes/SKILL.md")
    moved_in(root)


def test_a_hook_that_only_looks_like_a_gauge_stays_with_its_own_answer(tmp_path):
    root = make(tmp_path, "board-branch")
    other = "python tools/gauge_readings.py " + SECRET  # a tide gauge: no context gauge
    edit_local(root, lambda d: d["hooks"].setdefault("Stop", []).extend(hooks(("Stop", None, other))["Stop"]))
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: edit_local(
        c, lambda d: d["hooks"]["Stop"].extend(hooks(("Stop", None, other))["Stop"])))
    answer(root)
    set_answer(root, "stays", kind="hook", place="Stop, group 1, hook 1")
    with pytest.raises(ad.Stop, match="may be a gauge"):
        moved_in(root)
    set_answer(root, "stays, no gauge", kind="hook", place="Stop, group 1, hook 1")
    text = moved_in(root)
    shown = text.split("stays, no gauge:\n")[1].split("\n")[0]
    assert "hook in %s, Stop, group 1, hook 1" % LOCAL in shown
    assert "gauge_readings" not in text and SECRET not in text
    assert "gauge_readings" in read(root, LOCAL)


def link_folder(target, link):
    if os.name == "nt":
        import _winapi  # a junction needs no right of the user, a symbolic link does
        _winapi.CreateJunction(str(target), str(link))
    else:
        os.symlink(str(target), str(link), target_is_directory=True)


def test_an_old_page_behind_a_link_is_not_removed(tmp_path):
    root = make(tmp_path, "board-branch")
    shared = tmp_path / "shared lead"
    put(shared, "SKILL.md", "# Shared by two projects\n")
    link_folder(shared, root / ".claude" / "skills" / "old-team-lead")
    put(root, ".git/info/exclude", ".claude/skills/old-team-lead\n.claude/skills/old-team-lead/\n")
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    old = head(root)
    with pytest.raises(ad.Stop, match="behind a link"):
        moved_in(root)
    assert head(root) == old and (shared / "SKILL.md").is_file()


def test_a_project_folder_that_is_a_link_moves_and_comes_back(tmp_path):
    root = make(tmp_path, "ignored")
    before = tree(root)
    link = tmp_path / "linked harbor"
    link_folder(root, link)
    start(link, "ignored")
    work(link, "ignored")
    answer(root)
    moved_in(link)
    assert gauges(root) == (0, 8)
    taken_back(root)
    assert tree(root) == before


def test_of_two_equal_hooks_one_may_go_and_one_stay(tmp_path):
    root = make(tmp_path, "board-branch")
    edit_local(root, lambda d: d["hooks"]["UserPromptSubmit"].append(d["hooks"]["UserPromptSubmit"][1]))
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    set_answer(root, "goes", kind="hook", gauge=False)
    moved_in(root)
    assert read(root, LOCAL).count("backup") == 1


def test_start_saves_what_git_does_not_hold_and_shows_no_value(tmp_path):
    root = make(tmp_path, "ignored")
    text = start(root, "ignored")
    state = bring.open_move(str(root))
    assert {s["path"] for s in state["saved"]} == {
        CTO, ".claude/skills/harbor-tl/SKILL.md", ".claude/hooks/old_gauge.py", ".claude/roleopt.json", LOCAL}
    folder = Path(state["folder"])
    assert folder.parent == Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves"
    assert all((folder / "files" / s["path"]).read_bytes() == (root / s["path"]).read_bytes() for s in state["saved"])
    assert [e["answer"] for e in state["entries"]] == [None] * len(state["entries"])
    assert sorted(e["file"] for e in state["entries"] if e["kind"] == "hook") == [LOCAL] * 3
    assert Path(state["copy"]).parent == root.parent and read(Path(state["copy"]), LOCAL) == read(root, LOCAL)
    for piece in PIECES:
        assert piece not in text and piece not in (folder / "move.json").read_text(encoding="utf-8")


def on_another_branch(root):
    git(root, "checkout", "-q", "-b", "other")


START_STOPS = [
    (lambda r: put(r, "src/app.py", "dirty\n"), "not clean"),
    (lambda r: put(r, "new.txt", "x\n"), "not clean"),
    (on_another_branch, "stands on other"),
    (lambda r: (shutil.rmtree(str(r / ".claude/skills")), (r / ".claude/atrio.json").unlink(), commit(r, "no roles")),
     "without a trio"),
    (lambda r: (r.parent / (r.name + "-atrio-move")).mkdir(), "atrio-move"),
    (lambda r: git(r, "branch", "atrio-move"), "atrio-move"),
]


@pytest.mark.parametrize("harm, why", START_STOPS, ids=["%s-%d" % (named(w), n) for n, (_h, w) in enumerate(START_STOPS)])
def test_start_stops_and_saves_nothing(tmp_path, harm, why):
    root = make(tmp_path, "board-branch")
    harm(root)
    before = tree(root)
    with pytest.raises(ad.Stop, match=why):
        start(root, "board-branch")
    assert tree(root) == before
    assert not (Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves").exists()


def test_start_stops_while_a_move_is_open(tmp_path):
    root = make(tmp_path, "board-branch")
    start(root, "board-branch")
    with pytest.raises(ad.Stop, match="a move is open"):
        start(root, "board-branch")


def test_compiled_files_of_atrios_programs_that_git_holds_are_named_first(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, "tools/__pycache__/atrio_paths.cpython-314.pyc", "x")
    put(root, "tools/__pycache__/theirs.cpython-314.pyc", "x")
    commit(root, "compiled files")
    text = start(root, "board-branch")
    first = text.splitlines()[0]
    assert "atrio_paths.cpython-314.pyc" in first and "theirs" not in text


def test_the_commands_from_the_command_line(tmp_path, capsys, monkeypatch):
    root = make(tmp_path, "board-branch")
    assert bring.main(["start", "--project", str(root), "--branch", "main"]) == 0
    monkeypatch.setenv("CLAUDECODE", "1")
    capsys.readouterr()
    for command in ("in", "back"):
        assert bring.main([command, "--project", str(root)]) == 1
        text = capsys.readouterr().out
        assert "inside a session" in text and "atrio_bring.py" in text and "%s --project" % command in text
    assert bring.main(["start", "--project", str(root)]) == 2
    assert bring.main(["nonsense"]) == 2
