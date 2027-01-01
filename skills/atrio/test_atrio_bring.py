"""Tests for atrio_bring.py: a project with roles, a board and a gauge of its own comes to 2.10 (ticket T-42).

Each test builds a made-up project with invented names and plays the window's part in the working copy: it takes the old
pages and gauge lines out, sets the copy up with `atrio_adopt.py`, commits, and answers the entries of `move.json`.
Git is real, the setup's check and the gauge's `hooks` command run as they do for a user.
"""
import json
import os
import re
import shutil
import stat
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
    # a machine's own ignore file can hide a settings file that the move would commit
    (tmp_path / "gitconfig").write_bytes(b"")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "gitconfig"))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    monkeypatch.setenv("CLAUDECODE", "")  # so that what a test sets is taken away again
    monkeypatch.delenv("CLAUDECODE")
    for who in ("AUTHOR", "COMMITTER"):
        monkeypatch.setenv("GIT_%s_NAME" % who, "h")
        monkeypatch.setenv("GIT_%s_EMAIL" % who, "h@example.com")


def make(tmp_path, variant):
    """`ignored`: the role pages and the gauge's program are ignored by git, and `main` takes pull requests only.
    `board-branch`: git holds the pages, and the old board lies on another branch. `whole`: git ignores all of
    `.claude/`, with a file there that no step knows."""
    root = tmp_path / "old harbor"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "core.autocrlf", "false")  # the trees are held byte for byte; Windows' ends have a test
    ignore = LOCAL + "\n"
    if variant == "ignored":
        ignore += ".claude/skills/harbor-*/\n.claude/hooks/\n.claude/roleopt.json\n"
    if variant == "whole":
        ignore = ".claude/\n"
        put(root, ".claude/plans/mine.txt", "a plan of ours\n")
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
    if variant == "whole":  # the rule is narrowed; what stays and is the project's own goes in or keeps a line
        put(copy, ".gitignore", "".join(".claude/%s\n" % rule for rule in (
            "atrio/seats/", "settings.local.json", "hooks/", "plans/")))
        for rel in (AGENT, ".claude/commands/ship.md"):
            put(copy, rel, read(root, rel))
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
        if entry["kind"] == "settings":
            entry["answer"] = "looked through, no secret"
        elif entry["kind"] == "hook":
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


VARIANTS = ("ignored", "board-branch", "whole")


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
    if variant != "ignored":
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
    gone = [line for line in text.splitlines() if line.startswith("goes ")]
    assert len(gone) == 1 and CTO in gone[0] and moved in gone[0]
    assert "- a later line" in git(root, "show", "%s:%s" % (moved, CTO))  # where the line says it is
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
    with pytest.raises(ad.Stop, match="does not stand on main") as stop:
        taken_back(root)
    assert gauges(root) == (0, 8)
    assert 'git -C "%s" checkout main`' % root in str(stop.value)


def test_back_says_the_way_out_where_the_branch_of_the_move_was_deleted(tmp_path):
    root = prepared(tmp_path, "ignored")
    moved_in(root)
    git(root, "checkout", "-q", "main")
    git(root, "merge", "-q", "--no-ff", "-m", "the pull request", "work")
    git(root, "branch", "-q", "-D", "work")
    with pytest.raises(ad.Stop, match="does not stand on work") as stop:
        taken_back(root)
    assert 'git -C "%s" checkout -b work`' % root in str(stop.value)
    assert "stand on the branch that took its work in, pulled first" in str(stop.value)  # the one right place
    git(root, "checkout", "-q", "-b", "work")
    taken_back(root)
    assert gauges(root) == (2, 0) and "Our own lead" in read(root, CTO)


def test_back_takes_back_a_move_that_was_squashed_into_another_commit(tmp_path):
    root = prepared(tmp_path, "ignored")
    moved_in(root)
    git(root, "checkout", "-q", "main")
    git(root, "merge", "-q", "--squash", "work")
    git(root, "commit", "-q", "-m", "the pull request, squashed")
    git(root, "branch", "-q", "-D", "work")
    git(root, "checkout", "-q", "-b", "work")
    taken_back(root)
    assert gauges(root) == (2, 0) and "Our own lead" in read(root, CTO)
    assert not (root / ".claude/atrio").exists() and is_clean(root)


def test_the_lines_that_remove_the_working_copy_run_from_any_folder(tmp_path):
    root = prepared(tmp_path, "board-branch")
    copy = bring.open_move(str(root))["copy"]
    with_project = 'git -C "%s" ' % root
    lines = (with_project + 'worktree remove %s"' + copy.replace("%", "%%") + '", then ' + with_project
             + "branch %s atrio-move")
    assert lines % ("", "-d") in moved_in(root)
    taken_back(root)
    with pytest.raises(ad.Stop) as stop:
        start(root, "board-branch")
    assert lines % ("", "-D") in str(stop.value)
    git(root, "worktree", "remove", "--force", copy)
    git(root, "branch", "-D", "atrio-move")
    start(root, "board-branch")
    assert lines % ("--force ", "-D") in taken_back(root)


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
    put(root, "tools/__pycache__/merge.cpython-314.pyc", "x")
    put(root, "tools/__pycache__/theirs.cpython-314.pyc", "x")
    put(root, "boot/__pycache__/atrio_startload.cpython-314.pyc", "x")
    put(root, "src/__pycache__/merge.cpython-314.pyc", "x")  # alone: as likely a program of the project's own
    commit(root, "compiled files")
    text = start(root, "board-branch")
    first = text.splitlines()[0]
    assert "atrio_paths.cpython-314.pyc" in first and "theirs" not in text
    assert "tools/__pycache__/merge" in first and "boot/__pycache__/atrio_startload" in first
    assert "src/__pycache__" not in text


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


# ------------------------------------------------------------------------------------- what ignore rules and git hide

def moves():
    return Path(os.environ["CLAUDE_CONFIG_DIR"]) / "atrio" / "moves"


def stops_unchanged(root, why):
    before, old = tree(root), head(root)
    with pytest.raises(ad.Stop, match=why) as stopped:
        moved_in(root)
    assert tree(root) == before and head(root) == old
    for piece in PIECES:
        assert piece not in str(stopped.value)
    return str(stopped.value)


def narrowed_to(*rules):
    def extra(copy):
        put(copy, ".gitignore", "".join(".claude/%s\n" % rule for rule in rules))
    return extra


def test_in_stops_where_the_new_commit_holds_the_local_settings(tmp_path):
    root = prepared(tmp_path, "whole", extra=narrowed_to("atrio/seats/", "hooks/", "plans/"))
    stops_unchanged(root, "holds .claude/settings.local.json")


def test_in_stops_where_a_file_would_not_be_ignored_any_more_and_names_each(tmp_path):
    root = make(tmp_path, "whole")
    put(root, ".gitignore", read(root, ".gitignore") + "node_modules/\n")
    commit(root, "a package folder")
    for number in range(300):
        put(root, "node_modules/p/%d.js" % number, "x\n")
    # folders that ignore themselves, as test and environment folders do: nothing changes for them
    put(root, ".claude/cache/.gitignore", "*\n")
    put(root, ".claude/cache/x", "x\n")
    put(root, "tool-cache/.gitignore", "*\n")
    put(root, "tool-cache/x", "x\n")
    start(root, "whole")
    work(root, "whole", extra=narrowed_to("atrio/seats/", "settings.local.json"))
    answer(root)
    put(state_copy(root), ".gitignore", read(state_copy(root), ".gitignore") + "node_modules/\n")
    git(state_copy(root), "commit", "-q", "-a", "--amend", "--no-edit")
    text = stops_unchanged(root, "would not be any more")
    assert ".claude/plans/mine.txt" in text and ".claude/hooks/old_gauge.py" in text
    assert "node_modules/" not in text and "-cache" not in text and "cache/x" not in text and CTO not in text
    assert not (state_copy(root) / "tool-cache").exists()  # what was lent for the question is gone again


def state_copy(root):
    return Path(bring.open_move(str(root))["copy"])


def test_start_puts_the_projects_own_settings_into_the_copy_and_they_keep_their_permissions(tmp_path):
    root = make(tmp_path, "whole")
    start(root, "whole")
    assert read(state_copy(root), ".claude/settings.json") == read(root, ".claude/settings.json")
    work(root, "whole")
    answer(root)
    moved_in(root)
    assert "Bash(make test)" in read(root, ".claude/settings.json")
    assert "atrio_guard.py" in read(root, ".claude/settings.json")


def test_in_stops_where_git_would_not_hold_the_settings_file(tmp_path):
    root = prepared(tmp_path, "whole", extra=narrowed_to("atrio/seats/", "settings.local.json", "hooks/", "plans/",
                                                         "settings.json"))
    stops_unchanged(root, "does not hold .claude/settings.json")


def test_a_settings_file_that_git_did_not_hold_needs_the_ceos_look_before_it_is_committed(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, ".gitignore", ".claude/settings*.json\n")
    git(root, "rm", "-q", "--cached", ".claude/settings.json")
    commit(root, "ignored")
    put(root, ".claude/settings.json", json.dumps({"env": {"KEY": SECRET}}))
    text = start(root, "board-branch")
    assert "settings file .claude/settings.json" in text and "looked through, no secret" in text
    assert SECRET not in text
    work(root, "board-branch", extra=lambda c: put(c, ".gitignore", LOCAL + "\n"))
    answer(root)
    for wrong in (None, "stays"):
        set_answer(root, wrong, kind="settings", file=".claude/settings.json")
        assert ".claude/settings.json" in stops_unchanged(root, "looked through")
    set_answer(root, "looked through, no secret", kind="settings", file=".claude/settings.json")
    moved_in(root)


def test_in_stops_at_a_settings_file_that_came_after_start(tmp_path):
    root = make(tmp_path, "board-branch")
    (root / ".claude/settings.json").unlink()
    commit(root, "no settings")
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    put(root, ".git/info/exclude", ".claude/settings.json\n")
    put(root, ".claude/settings.json", "{}")
    stops_unchanged(root, "came after `start`")


def test_in_stops_where_local_settings_came_after_start(tmp_path):
    root = make(tmp_path, "board-branch")
    (root / LOCAL).unlink()
    start(root, "board-branch")

    def local(copy):
        edit_local(copy, lambda d: d.setdefault("env", {}).update(ATRIO_PY=sys.executable))
    state = bring.open_move(str(root))
    put(state["copy"], LOCAL, "{}")
    work(root, "board-branch", extra=local)
    answer(root)
    put(root, LOCAL, json.dumps({"env": {"TOKEN": SECRET}}))
    stops_unchanged(root, "came after `start`")


def with_own_file(root, rel, text, rule):
    put(root, ".gitignore", read(root, ".gitignore") + rule + "\n")
    commit(root, "a file that git does not hold")
    put(root, rel, text)


def test_a_file_that_lies_where_a_folder_comes_is_saved_and_comes_back(tmp_path):
    root = make(tmp_path, "board-branch")
    with_own_file(root, "docs/notes", "my notes\n", "docs/notes")
    before = tree(root)
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: put(c, ".gitignore", LOCAL + "\n"))
    answer(root)
    moved_in(root)
    assert (root / "docs/notes").is_dir()
    assert next(moves().glob("*/files/docs/notes")).read_text() == "my notes\n"
    taken_back(root)
    assert tree(root) == before


def test_the_way_back_saves_a_file_that_lies_where_a_folder_comes(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, "docs/old/page.md", "Old.\n")
    commit(root, "a page")
    start(root, "board-branch")

    def window(copy):
        shutil.rmtree(str(copy / "docs/old"))
    work(root, "board-branch", extra=window)
    answer(root)
    moved_in(root)
    put(root, ".git/info/exclude", "docs/old\n")
    put(root, "docs/old", "written later\n")
    taken_back(root)
    assert read(root, "docs/old/page.md") == "Old.\n"
    assert next(moves().glob("*/later/*/docs/old")).read_text() == "written later\n"


@pytest.mark.parametrize("how", ["gone", "replaced"])
@pytest.mark.parametrize("answered", ["stays", "stays, no gauge"])
def test_a_staying_page_that_git_holds_and_the_commit_does_not_stops_in(tmp_path, answered, how):
    root = make(tmp_path, "board-branch")
    extra = (lambda c: (c / AGENT).unlink()) if how == "gone" else (lambda c: (c / AGENT).rename(c / "moved.md"))
    start(root, "board-branch")
    work(root, "board-branch", extra=extra)
    answer(root, **{AGENT: answered})
    stops_unchanged(root, "answered `%s`" % answered)


def test_a_staying_page_that_git_ignored_is_not_replaced(tmp_path):
    root = make(tmp_path, "board-branch")
    with_own_file(root, ".claude/agents/own.md", "Our own.\n", ".claude/agents/own.md")
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: (put(c, ".gitignore", LOCAL + "\n"),
                                                put(c, ".claude/agents/own.md", "Theirs.\n")))
    answer(root)
    stops_unchanged(root, "own.md was answered `stays`")


def test_in_names_every_hook_that_stays_and_is_not_atrios(tmp_path):
    root = prepared(tmp_path, "board-branch")
    text = moved_in(root)
    shown = text.split("stays:\n")[1]
    assert "hook in %s, UserPromptSubmit, group 2, hook 1" % LOCAL in shown.split("\n")[0]
    assert "backup" not in text


def test_a_file_given_back_has_the_mode_it_had(tmp_path, monkeypatch):
    """A hook's script that lost its right to run would be a broken hook."""
    root = make(tmp_path, "ignored")
    os.chmod(str(root / CTO), 0o750)
    os.chmod(str(root / LOCAL), 0o640)
    had = {rel: stat.S_IMODE(os.stat(str(root / rel)).st_mode) for rel in (CTO, LOCAL)}
    start(root, "ignored")
    work(root, "ignored")
    answer(root)
    moved_in(root)
    real, given = os.chmod, {}

    def seen(path, mode, **more):
        given[Path(path)] = mode
        real(path, mode, **more)
    monkeypatch.setattr(os, "chmod", seen)
    taken_back(root)
    assert {rel: given.get(root / rel) for rel in had} == had  # Windows keeps no such mode, so the call is held too
    assert {rel: stat.S_IMODE(os.stat(str(root / rel)).st_mode) for rel in had} == had


def test_the_secrets_are_written_for_their_owner_alone(tmp_path, monkeypatch):
    asks = ad._unit("atrio_asks")
    real, written = asks._write, []

    def seen(path, data, new=False, secret=False):
        written.append((Path(path), secret))
        real(path, data, new=new, secret=secret)
    monkeypatch.setattr(asks, "_write", seen)
    root = make(tmp_path, "whole")
    start(root, "whole")
    copy = state_copy(root)
    at_start = [(p, s) for p, s in written if p.name != "move.json"]
    assert at_start and all(s for _p, s in at_start), at_start
    assert {copy / LOCAL, copy / ".claude/settings.json"} <= {p for p, _s in at_start}
    work(root, "whole")
    answer(root)
    del written[:]
    moved_in(root)
    taken_back(root)
    kept = [(p, s) for p, s in written if p.name != "move.json" and moves() in p.parents and "join" not in p.parts]
    assert {"new-settings.local.json"} <= {p.name for p, _s in kept} and any("later" in p.parts for p, _s in kept)
    assert all(s for _p, s in kept), kept
    if os.name != "nt":
        assert all(p.stat().st_mode & 0o077 == 0 for p in moves().rglob("*") if p.is_file() and p.name != "move.json")


def test_back_names_what_came_under_claude_after_the_move(tmp_path):
    root = prepared(tmp_path, "whole")
    moved_in(root)
    put(root, ".claude/skills/harbor-tl2/SKILL.md", "A second lead.\n")
    commit(root, "a further lead")
    text = taken_back(root)
    assert "stays      .claude/skills/harbor-tl2/SKILL.md" in text
    assert "mine.txt" not in text and "helper.md" not in text


def test_back_keeps_a_compiled_file_that_git_holds(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, ".claude/atrio/tools/__pycache__/atrio_paths.cpython-314.pyc", "x")
    commit(root, "compiled")
    before = tree(root)
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    moved_in(root)
    taken_back(root)
    assert tree(root) == before and git(root, "status", "--porcelain") == ""


# ------------------------------------------------------------------------------------------- guards that keep data

def test_in_stops_where_a_saved_copy_was_changed(tmp_path):
    root = prepared(tmp_path, "ignored")
    put(bring.open_move(str(root))["folder"], "files/" + CTO, "changed in the saved folder\n")
    stops_unchanged(root, "changed since it was saved")


def test_in_stops_where_the_copy_stands_on_another_branch(tmp_path):
    root = prepared(tmp_path, "board-branch")
    git(state_copy(root), "checkout", "-q", "-b", "elsewhere")
    stops_unchanged(root, "is not there on the branch")


def test_back_leaves_seat_files_that_were_there_before_the_move(tmp_path):
    root = make(tmp_path, "board-branch")
    put(root, ".git/info/exclude", ".claude/atrio/seats/\n")
    put(root, ".claude/atrio/seats/old.json", "{}")
    before = tree(root)
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    moved_in(root)
    taken_back(root)
    assert tree(root) == before


def test_back_keeps_what_it_writes_over_or_removes(tmp_path):
    root = prepared(tmp_path, "ignored")
    moved_in(root)
    edit_local(root, lambda d: d.update(later=True))
    put(root, ".git/info/exclude", ".claude/skills/harbor-tl/\n")
    now = read(root, LOCAL)
    git(root, "rm", "-q", "--cached", ".claude/skills/harbor-tl/SKILL.md")
    commit(root, "no longer held")
    put(root, ".claude/skills/harbor-tl/SKILL.md", "our later words\n")
    text = taken_back(root)
    assert "aside      %s: " % LOCAL in text and "aside      .claude/skills/harbor-tl/SKILL.md: " in text
    later = {p.relative_to(p.parents[[q.name for q in p.parents].index("later") - 1]).as_posix(): p.read_bytes()
             for p in moves().glob("*/later/**/*") if p.is_file()}
    assert later[LOCAL] == now.encode()
    assert later[".claude/skills/harbor-tl/SKILL.md"] == b"our later words\n"


def test_in_keeps_an_old_page_that_changed_while_it_was_broken_off(tmp_path, monkeypatch):
    root = make(tmp_path, "board-branch")
    with_own_file(root, ".claude/commands/old.md", "Old.\n", ".claude/commands/old.md")
    start(root, "board-branch")
    work(root, "board-branch", extra=lambda c: put(c, ".gitignore", LOCAL + "\n"))
    answer(root, **{".claude/commands/old.md": "goes"})
    with monkeypatch.context() as patch:
        breaks_at(patch, "drop_old_pages", False)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    put(root, ".claude/commands/old.md", "Changed.\n")
    moved_in(root)
    assert next(moves().glob("*/later/1/.claude/commands/old.md")).read_text() == "Changed.\n"


def test_the_setup_check_takes_the_interpreter_from_the_copys_local_settings(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    monkeypatch.delenv("ATRIO_PY")  # a plain terminal
    moved_in(root)
    assert gauges(root) == (0, 8)


# --------------------------------------------------------------------------------------- git breaks off in a merge

def half(root, source, rels):
    """What git leaves when it stops in the middle: these paths are as `source` has them, HEAD and index are not."""
    for rel in rels:
        there = run_git(["cat-file", "blob", "%s:%s" % (source, rel)], cwd=str(root), stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE)
        if there.returncode:
            (root / rel).unlink()
        else:
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_bytes(there.stdout)


HALF = ("docs/trust.md", "journal/BACKLOG.md", ".claude/commands/ship.md", "docs/gauge.md")


def broken_in(tmp_path, monkeypatch, variant="board-branch"):
    """(project, its tree before, the copy's commit): `in` stopped where git begins to write."""
    root = make(tmp_path, variant)
    before = tree(root)
    start(root, variant)
    work(root, variant, extra=None if variant == "whole" else lambda c: (c / ".claude/commands/ship.md").unlink())
    answer(root, **{".claude/commands/ship.md": "stays" if variant == "whole" else "goes"})
    with monkeypatch.context() as patch:
        breaks_at(patch, "take_commit", False)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    return root, before, bring.open_move(str(root))["new"]


@pytest.mark.parametrize("then", ["in", "back"])
@pytest.mark.parametrize("staged", [False, True])
def test_a_half_written_merge_is_put_right_and_the_same_command_finishes(tmp_path, monkeypatch, then, staged):
    root, before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, HALF)
    if staged:
        git(root, "add", "-A", "--", "docs", "journal")
    if then == "in":
        moved_in(root)
        assert gauges(root) == (0, 8) and git(root, "status", "--porcelain") == ""
    taken_back(root)
    assert tree(root) == before and git(root, "status", "--porcelain") == ""


def test_a_half_written_merge_in_a_project_that_ignored_claude_whole(tmp_path, monkeypatch):
    root, before, new = broken_in(tmp_path, monkeypatch, "whole")
    half(root, new, (".gitignore", CTO, ".claude/settings.json", ".claude/atrio/roles.json", "docs/gauge.md"))
    (root / AGENT).unlink()
    moved_in(root)
    assert gauges(root) == (0, 8) and git(root, "status", "--porcelain") == ""
    taken_back(root)
    assert tree(root) == before


@pytest.mark.parametrize("where", ["folder", "index", "new path"])
def test_what_is_neither_old_nor_new_stops_and_is_not_written_over(tmp_path, monkeypatch, where):
    root, before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, ("journal/BACKLOG.md",))
    rel = "journal/PROJECT.md" if where == "new path" else "docs/trust.md"
    put(root, rel, "neither\n")
    if where == "index":
        git(root, "add", rel)
        git(root, "show", "HEAD:" + rel)
        put(root, rel, TRUST)
    frozen = tree(root)
    with pytest.raises(ad.Stop, match=re.escape(rel)) as stopped:
        moved_in(root)
    assert "neither" in str(stopped.value) and tree(root) == frozen
    with pytest.raises(ad.Stop, match=re.escape(rel)):
        taken_back(root)
    assert tree(root) == frozen
    # the way out that the message gives: move it out of the project, then the same line
    if where == "index":
        git(root, "reset", "-q", "--", rel)
    else:
        shutil.move(str(root / rel), str(tmp_path / "kept"))
    moved_in(root)
    taken_back(root)
    assert tree(root) == before


def test_a_folder_that_lies_where_a_file_belongs_is_not_emptied(tmp_path, monkeypatch):
    root, before, new = broken_in(tmp_path, monkeypatch)
    (root / "docs/trust.md").unlink()
    put(root, "docs/trust.md/mine", "ours\n")
    frozen = tree(root)
    with pytest.raises(ad.Stop, match="neither .*docs/trust.md"):
        moved_in(root)
    assert tree(root) == frozen
    shutil.move(str(root / "docs/trust.md"), str(tmp_path / "kept"))
    moved_in(root)
    taken_back(root)
    assert tree(root) == before


def test_a_file_that_became_a_folder_is_put_right(tmp_path, monkeypatch):
    root = make(tmp_path, "board-branch")
    put(root, "docs/old", "A page.\n")
    commit(root, "a page")
    before = tree(root)
    start(root, "board-branch")

    def window(copy):
        (copy / "docs/old").unlink()
        put(copy, "docs/old/page.md", "Moved.\n")
    work(root, "board-branch", extra=window)
    answer(root)
    moved_in(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, "drop_old_pages", False)
        # as if the machine had stopped after the merge and before the record said so
        state = bring.open_move(str(root))
        bring.save(dict(state, state="moving"))
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    taken_back(root)
    assert tree(root) == before


def test_back_removes_nothing_where_git_cannot_say_what_it_holds(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    moved_in(root)
    monkeypatch.setattr(bring.ad, "_git_list", lambda *args: None)
    taken_back(root)
    assert not list(moves().glob("*/later/*/docs/trust.md")) and read(root, "docs/trust.md") == TRUST


def test_gits_lock_is_named_and_never_removed(tmp_path, monkeypatch):
    root, before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, HALF)
    put(root, ".git/index.lock", "")
    frozen = tree(root)
    for step in (moved_in, taken_back):
        with pytest.raises(ad.Stop, match="index.lock"):
            step(root)
        assert tree(root) == frozen and (root / ".git/index.lock").is_file()
    (root / ".git/index.lock").unlink()
    moved_in(root)
    taken_back(root)
    assert tree(root) == before


def test_a_way_back_that_git_broke_off_finishes(tmp_path, monkeypatch):
    root = make(tmp_path, "board-branch")
    before = tree(root)
    start(root, "board-branch")
    work(root, "board-branch")
    answer(root)
    moved_in(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, "take_commit", False)
        with pytest.raises(KeyboardInterrupt):
            taken_back(root)
    undo = bring.open_move(str(root))["undo"]
    half(root, undo, ("docs/trust.md", "journal/BACKLOG.md", ".claude/skills/harbor-cto/SKILL.md"))
    taken_back(root)
    assert tree(root) == before and git(root, "status", "--porcelain") == ""


def test_git_that_fails_in_a_merge_says_how_to_go_on(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    real = bring._git

    def failing(where, *args, **kwargs):
        if args[0] == "merge":
            raise ad.Stop("git merge failed")
        return real(where, *args, **kwargs)
    monkeypatch.setattr(bring, "_git", failing)
    with pytest.raises(ad.Stop, match="run the same line again"):
        moved_in(root)


# ------------------------------------------------------------------------ git alone says whether a file is as held

CRLF_IN_GIT = (".gitignore", "docs/trust.md")  # the move changes both
ENDS = [("true", None), ("input", None), ("true", "* text=auto\n")]  # core.autocrlf, and the project's .gitattributes
ENDS_IDS = ["autocrlf-true", "autocrlf-input", "gitattributes"]
PLAIN_TEXT = ("true", "*.md text\n")  # git's own check then calls a page changed that it holds with CRLF


def crlf_project(tmp_path, autocrlf, attributes):
    """git holds two of the files that the move changes with CRLF inside, and `git status` is clean."""
    root = make(tmp_path, "board-branch")
    for rel in CRLF_IN_GIT:
        put(root, rel, read(root, rel).replace("\n", "\r\n"))
        os.utime(str(root / rel), (1700000000, 1700000000))  # written long ago: git goes by the time it noted
    commit(root, "Windows line ends")
    if attributes:  # afterwards, and alone: else git would take the CRLF out as it adds the files
        put(root, ".gitattributes", attributes)
        git(root, "add", ".gitattributes")
        git(root, "commit", "-q", "-m", "attributes")
    git(root, "config", "core.autocrlf", autocrlf)
    assert git(root, "status", "--porcelain") == ""
    for rel in CRLF_IN_GIT:
        assert b"\r\n" in run_git(["cat-file", "blob", "HEAD:" + rel], cwd=str(root), stdout=subprocess.PIPE).stdout
    return root


def folded(root):
    """The tree with one kind of line end, and the files that git holds with CRLF byte for byte."""
    files, folders = tree(root)
    return ({rel: data.replace(b"\r\n", b"\n") for rel, data in files.items()}, folders,
            [files[rel] for rel in CRLF_IN_GIT])


def ready(root, variant="board-branch", **more):
    start(root, variant)
    work(root, variant, **more)
    answer(root)


def broken_off(monkeypatch, step, root, name="take_commit"):
    with monkeypatch.context() as patch:
        breaks_at(patch, name, False)
        with pytest.raises(KeyboardInterrupt):
            step(root)


def is_clean(root):
    return git(root, "status", "--porcelain") == ""


@pytest.mark.parametrize("autocrlf, attributes", ENDS + [PLAIN_TEXT], ids=ENDS_IDS + ["plain-text"])
def test_files_that_git_holds_with_crlf_move_and_come_back(tmp_path, autocrlf, attributes):
    root = crlf_project(tmp_path, autocrlf, attributes)
    before = folded(root)
    ready(root)
    moved_in(root)
    assert gauges(root) == (0, 8) and is_clean(root)
    taken_back(root)
    assert folded(root) == before and (is_clean(root) or (autocrlf, attributes) == PLAIN_TEXT)


@pytest.mark.parametrize("first", ["in", "back"])
def test_where_git_itself_calls_a_half_written_file_changed_the_way_out_ends(tmp_path, monkeypatch, first):
    root = crlf_project(tmp_path, *PLAIN_TEXT)
    before, old = folded(root), gauges(root)
    ready(root)
    broken_off(monkeypatch, moved_in, root)
    half(root, bring.open_move(str(root))["new"], CRLF_IN_GIT)
    try:  # git's clock counts in seconds: a file written in the second of its index is compared anew
        (moved_in if first == "in" else taken_back)(root)
    except ad.Stop as stopped:
        assert "commit" in str(stopped)  # git's own words, or ours
        commit(root, "the line ends, as git wants them")
    if bring.open_move(str(root)):
        taken_back(root)
    assert folded(root) == before and gauges(root) == old


@pytest.mark.parametrize("written", [("docs/trust.md",), (".gitattributes",), ("docs/trust.md", ".gitattributes")],
                         ids=["page", "attributes", "both"])
@pytest.mark.parametrize("old, new", [("*.md text eol=crlf\n", "*.md -text\n"), ("*.md -text\n", "*.md text eol=crlf\n")],
                         ids=["to-binary", "to-crlf"])
def test_a_step_that_changes_the_line_end_rules_is_put_right(tmp_path, monkeypatch, old, new, written):
    root = make(tmp_path, "board-branch")
    put(root, ".gitattributes", old)
    pages = ["docs/trust.md"] if old.endswith("-text\n") else git(root, "ls-files", "*.md").split("\n")
    for rel in pages:  # each page lies there as git writes it by these rules
        put(root, rel, read(root, rel).replace("\n", "\r\n"))
    commit(root, "rules for line ends")
    before = tree(root)
    ready(root, extra=lambda c: put(c, ".gitattributes", new))
    broken_off(monkeypatch, moved_in, root)
    there = tmp_path / "as-git-writes-it"
    git(root, "worktree", "add", "-q", "--detach", str(there), bring.open_move(str(root))["new"])
    for rel in written:
        shutil.copyfile(str(there / rel), str(root / rel))
    git(root, "worktree", "remove", "--force", str(there))
    moved_in(root)
    assert gauges(root) == (0, 8) and is_clean(root)
    taken_back(root)
    assert tree(root) == before


@pytest.mark.parametrize("state, said", [("open", None), ("moving", "the move is begun and not finished"),
                                         ("in", None), ("backing", "the way back is begun and not finished")])
def test_a_stop_in_the_middle_says_so(tmp_path, monkeypatch, capsys, state, said):
    root = prepared(tmp_path, "board-branch")
    bring.save(dict(bring.open_move(str(root)), state=state))

    def stopping(_project):
        raise ad.Stop("a reason")
    monkeypatch.setattr(bring, "back", stopping)
    assert bring.main(["back", "--project", str(root)]) == 1
    text = capsys.readouterr().out
    assert "STOP  a reason" in text and ("NOTE" in text) == bool(said) and (said or "") in text


@pytest.mark.parametrize("fault", [PermissionError(13, "held open"), ValueError("a value")], ids=["file", "program"])
@pytest.mark.parametrize("state, noted", [("open", False), ("moving", True)])
def test_every_kind_of_stop_in_the_middle_says_so(tmp_path, monkeypatch, capsys, fault, state, noted):
    root = prepared(tmp_path, "board-branch")
    bring.save(dict(bring.open_move(str(root)), state=state))

    def failing(_project):
        raise fault
    monkeypatch.setattr(bring, "bring_in", failing)
    assert bring.main(["in", "--project", str(root)]) == 1
    text = capsys.readouterr().out
    assert "STOP" in text and ("NOTE  the move is begun" in text) == noted and "a value" not in text


def test_a_record_that_cannot_be_read_is_no_stop_that_changed_nothing(tmp_path, capsys):
    root = prepared(tmp_path, "board-branch")
    put(bring.open_move(str(root))["folder"], "move.json", "{")
    assert bring.main(["in", "--project", str(root)]) == 1
    assert "NOTE  the record of a move cannot be read" in capsys.readouterr().out


@pytest.mark.parametrize("command", ["in", "back"])
def test_the_record_says_done_only_after_the_last_thing_that_can_fail(tmp_path, monkeypatch, capsys, command):
    """A file held open at the very end: the stop has its note, and the same line finishes."""
    root = prepared(tmp_path, "board-branch")
    before, copy_local = tree(root), os.path.join(bring.open_move(str(root))["copy"], *LOCAL.split("/"))
    if command == "back":
        moved_in(root)
    remove, aside = os.remove, bring._still_aside

    def held_open(path, *args, **kwargs):
        if os.path.normpath(str(path)) == os.path.normpath(copy_local):
            raise PermissionError(13, "held open", str(path))
        return remove(path, *args, **kwargs)

    def unreadable(state):
        yield from aside(state)
        raise PermissionError(13, "held open")
    with monkeypatch.context() as patch:
        patch.setattr(os, "remove", held_open)
        patch.setattr(bring, "_still_aside", unreadable)
        assert bring.main([command, "--project", str(root)]) == 1
    text = capsys.readouterr().out
    assert "STOP" in text and "NOTE" in text, text
    assert bring.main([command, "--project", str(root)]) == 0
    text = capsys.readouterr().out
    if command == "in":
        assert "the working copy is not needed now" in text and not os.path.exists(copy_local)
        assert gauges(root) == (0, 8)
    else:
        assert "back       the old state is there again" in text and tree(root) == before


def test_a_way_back_that_stops_while_it_makes_room_says_so_and_finishes(tmp_path, monkeypatch, capsys):
    root = prepared(tmp_path, "board-branch")
    before = tree(root)
    moved_in(root)
    for rel in (CTO, ".claude/skills/harbor-tl/SKILL.md"):  # out of git, and ignored: each lies where `back` writes
        git(root, "rm", "-q", "--cached", rel)
    put(root, ".git/info/exclude", ".claude/skills/harbor-*/\n")
    commit(root, "the role pages are ours alone")
    real, removed = os.remove, []

    def held_open(path, *args, **kwargs):
        if str(path).endswith("SKILL.md"):
            if removed:
                raise PermissionError(13, "held open", str(path))
            removed.append(path)
        return real(path, *args, **kwargs)
    with monkeypatch.context() as patch:
        patch.setattr(os, "remove", held_open)
        assert bring.main(["back", "--project", str(root)]) == 1
    text = capsys.readouterr().out
    assert removed and "STOP" in text and "NOTE  the way back is begun" in text, text
    assert bring.main(["in", "--project", str(root)]) == 1  # not "in already"
    assert "STOP  the way back is under way" in capsys.readouterr().out
    assert bring.main(["back", "--project", str(root)]) == 0
    assert tree(root)[0][CTO] == before[0][CTO] and gauges(root) == (2, 0)


@pytest.mark.parametrize("then", ["in", "back"])
@pytest.mark.parametrize("autocrlf, attributes", ENDS, ids=ENDS_IDS)
def test_a_half_written_merge_of_crlf_files_is_put_right(tmp_path, monkeypatch, autocrlf, attributes, then):
    root = crlf_project(tmp_path, autocrlf, attributes)
    before = folded(root)
    ready(root)
    broken_off(monkeypatch, moved_in, root)
    half(root, bring.open_move(str(root))["new"], CRLF_IN_GIT)
    if then == "in":
        moved_in(root)
        assert gauges(root) == (0, 8) and is_clean(root)
    taken_back(root)
    assert folded(root) == before and is_clean(root)


@pytest.mark.parametrize("autocrlf, attributes", ENDS, ids=ENDS_IDS)
def test_a_half_written_way_back_of_crlf_files_finishes(tmp_path, monkeypatch, autocrlf, attributes):
    root = crlf_project(tmp_path, autocrlf, attributes)
    before = folded(root)
    ready(root)
    moved_in(root)
    broken_off(monkeypatch, taken_back, root)
    half(root, bring.open_move(str(root))["undo"], CRLF_IN_GIT)
    taken_back(root)
    assert folded(root) == before and is_clean(root)


def scratches(root):
    return git(root, "worktree", "list").count("judge")


def test_asking_git_leaves_the_projects_index_and_no_scratch_behind(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    broken_off(monkeypatch, moved_in, root)
    state = bring.open_move(str(root))
    index = (root / ".git/index").read_bytes()
    both = state["old"], state["new"]
    (old, new), own = bring._judge(state, both, HALF)
    assert "docs/trust.md" not in old and "docs/trust.md" in new and not own
    assert (root / ".git/index").read_bytes() == index and scratches(root) == 0
    real = bring._git

    def failing(where, *args, **kwargs):
        if "diff-files" in args:
            raise ad.Stop("git diff-files failed")
        return real(where, *args, **kwargs)
    with monkeypatch.context() as patch:
        patch.setattr(bring, "_git", failing)
        with pytest.raises(ad.Stop, match="diff-files"):
            bring._judge(state, both, HALF)
    assert scratches(root) == 0
    git(root, "worktree", "add", "-q", "--detach", "--no-checkout", str(Path(state["folder"]) / "judge"))  # one left
    assert bring._judge(state, both, HALF) == ([old, new], own) and scratches(root) == 0


def test_on_the_first_run_nothing_is_repaired_before_the_merge(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    old, real, at = head(root), bring._settle, []

    def seen(*args):
        at.append(head(root))
        real(*args)
    monkeypatch.setattr(bring, "_settle", seen)
    moved_in(root)
    assert at and old not in at


def test_where_nothing_is_half_done_nothing_is_written(tmp_path, monkeypatch):
    root, _before, new = broken_in(tmp_path, monkeypatch)
    state = bring.open_move(str(root))
    before, real, ran = tree(root), bring._git, []

    def seen(where, *args, **kwargs):
        ran.extend(args if where == state["project"] else [])  # in the scratch copy git may write
        return real(where, *args, **kwargs)
    monkeypatch.setattr(bring, "_git", seen)
    bring._settle(state, state["old"], new)
    assert "worktree" in ran and "reset" not in ran and "checkout-index" not in ran and tree(root) == before


def test_a_new_file_that_the_old_ignore_rule_hides_is_still_half_done(tmp_path, monkeypatch):
    root, before, new = broken_in(tmp_path, monkeypatch, "whole")
    half(root, new, (".claude/atrio/roles.json",))
    assert is_clean(root)
    taken_back(root)
    assert tree(root) == before


def after_the_merge(monkeypatch, root, leave):
    """`leave` runs as if git had done it: after its merge, before the program looks."""
    real = bring._git

    def merging(where, *args, **kwargs):
        done = real(where, *args, **kwargs)
        if args[0] == "merge":
            leave(root)
        return done
    monkeypatch.setattr(bring, "_git", merging)


def test_what_git_could_not_remove_goes_after_the_merge(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch", extra=lambda c: (c / ".claude/commands/ship.md").unlink())
    answer(root, **{".claude/commands/ship.md": "goes"})
    after_the_merge(monkeypatch, root, lambda r: put(r, ".claude/commands/ship.md", "Ship it.\n"))
    moved_in(root)
    assert not (root / ".claude/commands/ship.md").exists() and is_clean(root)


@pytest.mark.parametrize("way", ["in", "back"])
def test_a_stop_after_the_merge_says_what_is_so_and_its_way_out_ends(tmp_path, monkeypatch, way):
    root = prepared(tmp_path, "board-branch")
    before = tree(root)
    if way == "back":
        moved_in(root)
    step = moved_in if way == "in" else taken_back
    with monkeypatch.context() as patch:
        after_the_merge(patch, root, lambda r: put(r, "docs/trust.md", "neither\n"))
        with pytest.raises(ad.Stop, match="neither .*docs/trust.md") as stopped:
            step(root)
    assert "Nothing was written" not in str(stopped.value)
    shutil.move(str(root / "docs/trust.md"), str(tmp_path / "kept"))
    step(root)
    assert is_clean(root)
    if way == "in":
        assert gauges(root) == (0, 8)
        taken_back(root)
    assert tree(root) == before


def test_a_file_on_a_folder_that_the_step_makes_stops_and_is_not_written_over(tmp_path, monkeypatch):
    root, before, _new = broken_in(tmp_path, monkeypatch)
    put(root, ".git/info/exclude", "journal\n")  # git writes over an ignored file without a word
    put(root, "journal", "late\n")
    frozen = tree(root)
    with pytest.raises(ad.Stop, match="neither .*journal"):
        moved_in(root)
    assert tree(root) == frozen
    shutil.move(str(root / "journal"), str(tmp_path / "kept"))
    moved_in(root)
    assert gauges(root) == (0, 8)


# ------------------------------------------------------------------------------------- a link that git does not hold

LINKS = [("docs/new", "docs/new/page.md"), ("docs/new.md", "docs/new.md")]  # above what is written, and at it
LINKS_IDS = ["folder-above", "the-path"]


def with_ignored_link(tmp_path, root, link):
    (tmp_path / "elsewhere").mkdir()
    put(root, ".git/info/exclude", link + "\n")
    (root / link).parent.mkdir(parents=True, exist_ok=True)
    link_folder(tmp_path / "elsewhere", root / link)


def unlink(path):
    os.rmdir(str(path)) if os.name == "nt" else os.unlink(str(path))


def stops_at_the_link(step, root, link):
    frozen, old = tree(root), head(root)
    with pytest.raises(ad.Stop, match="a link that git does not hold .*: %s\\." % re.escape(link)) as stopped:
        step(root)
    assert tree(root) == frozen and head(root) == old
    assert os.path.lexists(str(root / link))
    return str(stopped.value)


@pytest.mark.parametrize("link, written", LINKS, ids=LINKS_IDS)
@pytest.mark.parametrize("when", ["first run", "broken off"])
def test_in_stops_at_a_link_that_git_does_not_hold(tmp_path, monkeypatch, link, written, when):
    root = make(tmp_path, "board-branch")
    ready(root, extra=lambda c: put(c, written, "A page.\n"))
    if when == "broken off":
        broken_off(monkeypatch, moved_in, root)
    with_ignored_link(tmp_path, root, link)
    stops_at_the_link(moved_in, root, link)
    unlink(root / link)
    moved_in(root)
    assert read(root, written) == "A page.\n"


@pytest.mark.parametrize("link, written", LINKS, ids=LINKS_IDS)
def test_back_stops_at_a_link_that_git_does_not_hold(tmp_path, link, written):
    root = make(tmp_path, "board-branch")
    put(root, written, "Old.\n")
    commit(root, "a page that the move takes away")
    before = tree(root)
    ready(root, extra=lambda c: (c / written).unlink())
    moved_in(root)
    if (root / link).is_dir():
        (root / link).rmdir()
    with_ignored_link(tmp_path, root, link)
    stops_at_the_link(taken_back, root, link)
    assert gauges(root) == (0, 8)
    unlink(root / link)
    taken_back(root)
    assert tree(root) == before


# ------------------------------------------------------------------------------ a folder, and a path held as a link

def test_back_names_a_folder_that_lies_where_a_saved_file_was(tmp_path):
    root = make(tmp_path, "board-branch")
    with_own_file(root, "docs/notes", "my notes\n", "docs/notes")
    ready(root, extra=lambda c: put(c, ".gitignore", LOCAL + "\n"))
    moved_in(root)
    put(root, "docs/notes/later.md", "Later.\n")
    commit(root, "a later page")
    with pytest.raises(ad.Stop, match="folder lies where the file docs/notes was"):
        taken_back(root)
    shutil.move(str(root / "docs/notes"), str(tmp_path / "kept"))
    commit(root, "moved away")
    taken_back(root)
    assert read(root, "docs/notes") == "my notes\n"


def link_file(root, rel, target):
    """A symbolic link as git writes it: where the system makes none, its text in a plain file."""
    (root / rel).unlink(missing_ok=True)
    if os.name == "nt":
        put(root, rel, target)
    else:
        os.symlink(target, str(root / rel))


def test_a_path_that_git_holds_as_a_link_is_put_right_after_a_broken_off_in(tmp_path, monkeypatch):
    root = make(tmp_path, "board-branch")
    if os.name == "nt":
        git(root, "config", "core.symlinks", "false")
    link_file(root, "docs/latest", "trust.md")
    git(root, "add", "docs/latest")
    if os.name == "nt":
        git(root, "update-index", "--cacheinfo", "120000,%s,docs/latest" % git(root, "hash-object", "-w", "docs/latest"))
    git(root, "commit", "-q", "-m", "a link")
    before = tree(root)

    def window(copy):  # one link is changed, and one is new
        link_file(copy, "docs/latest", "gauge.md")
        link_file(copy, "docs/also", "trust.md")
        git(copy, "add", "docs/also")
        if os.name == "nt":
            git(copy, "update-index", "--cacheinfo", "120000,%s,docs/also" % git(copy, "hash-object", "-w",
                                                                              "docs/also"))
    ready(root, extra=window)
    broken_off(monkeypatch, moved_in, root)
    new = bring.open_move(str(root))["new"]
    for rel, target in (("docs/latest", "gauge.md"), ("docs/also", "trust.md")):
        assert git(root, "ls-tree", new, rel).startswith("120000")
        link_file(root, rel, target)  # git wrote it and stopped
    moved_in(root)
    assert is_clean(root)
    taken_back(root)
    assert tree(root) == before and is_clean(root)


# ------------------------------------------------------------------- git's index, and what git could not write again

def as_git_writes(tmp_path, root, source, rels):
    """A merge that broke off: git wrote these files of `source` and did not note them."""
    there = tmp_path / "as-git-writes-it"
    git(root, "worktree", "add", "-q", "--detach", str(there), source)
    for rel in rels:
        shutil.copyfile(str(there / rel), str(root / rel))
    git(root, "worktree", "remove", "--force", str(there))


@pytest.mark.parametrize("way", ["in", "in, then back", "back from a broken-off in", "back"])
def test_pages_with_other_line_ends_than_git_writes_are_put_right(tmp_path, monkeypatch, way):
    """git goes by the size that it noted: a page put right behind its back would count as changed for good."""
    root = make(tmp_path, "board-branch")  # every page lies there with LF
    git(root, "config", "core.autocrlf", "true")
    before = folded(root)[0]
    ready(root)
    if way == "back":
        moved_in(root)
        for rel in ("docs/trust.md", ".claude/settings.json"):
            put(root, rel, read(root, rel).replace("\r\n", "\n"))
        git(root, "add", "-u")
    assert is_clean(root)
    broken_off(monkeypatch, taken_back if way == "back" else moved_in, root)
    source = bring.open_move(str(root))["undo" if way == "back" else "new"]
    as_git_writes(tmp_path, root, source, ("docs/trust.md", ".gitignore"))
    if way.startswith("in"):
        moved_in(root)
        assert is_clean(root) and gauges(root) == (0, 8)
    if way != "in":
        taken_back(root)
        assert folded(root)[0] == before and is_clean(root)


HIDDEN = "hidden: 1\n"


def filtered_project(tmp_path):
    """A clean filter takes a line out of a page before git holds it, and `git status` is clean."""
    root = make(tmp_path, "board-branch")
    git(root, "config", "filter.strip.clean", "sed -e /hidden/d")
    put(root, ".gitattributes", "docs/trust.md filter=strip\n")
    put(root, "docs/trust.md", read(root, "docs/trust.md") + HIDDEN)
    commit(root, "a filter")
    assert is_clean(root) and "hidden" not in git(root, "show", "HEAD:docs/trust.md")
    return root


def nothing_lost(root, text, *words):
    """Each of `words` stands in the page or in a file that was kept and named."""
    page = read(root, "docs/trust.md")
    kept = [Path(line.split(" it lies in ")[1]).read_text(encoding="utf-8") for line in text.split("\n")
            if line.startswith("kept ") and " docs/trust.md: " in line]
    for word in words:
        assert word in page or any(word in piece for piece in kept)
    assert word not in text
    return kept


def test_what_a_filter_hides_from_git_is_kept_before_a_plain_merge(tmp_path):
    root = filtered_project(tmp_path)
    ready(root)
    assert nothing_lost(root, moved_in(root), HIDDEN)
    later = read(root, "docs/trust.md") + "hidden: 2\n"
    put(root, "docs/trust.md", later)
    git(root, "add", "-u")
    text = taken_back(root)
    assert is_clean(root) and nothing_lost(root, text, "hidden: 2\n")
    named = [line for line in text.split("\n") if line.startswith("aside ")]  # of `in` and of `back`, each once
    assert len(named) == 2 and all(" docs/trust.md: " in line for line in named)
    assert ["hidden: %d" % at in Path(line.split(" lies in ")[1]).read_text(encoding="utf-8")
            for at, line in enumerate(named, 1)] == [True, True]


def test_back_names_nothing_aside_where_it_put_all_back(tmp_path):
    root = prepared(tmp_path, "ignored")
    moved_in(root)
    assert "aside " not in taken_back(root)


@pytest.mark.parametrize("way", ["in", "back from a broken-off in", "back"])
@pytest.mark.parametrize("touched", ["same size", "other size", "half written"])
def test_what_a_filter_hides_from_git_is_kept_where_a_merge_broke_off(tmp_path, monkeypatch, way, touched):
    root = filtered_project(tmp_path)
    ready(root)
    if way == "back":
        moved_in(root)
    broken_off(monkeypatch, taken_back if way == "back" else moved_in, root)
    source = bring.open_move(str(root))["undo" if way == "back" else "new"]
    as_git_writes(tmp_path, root, source, (".gitignore",) + (("docs/trust.md",) if touched == "half written" else ()))
    page = read(root, "docs/trust.md").replace(HIDDEN, "")
    word = "hidden: 3\n" if touched == "same size" else "hidden: 4444\n"
    put(root, "docs/trust.md", page + word)
    text = (moved_in if way == "in" else taken_back)(root)
    nothing_lost(root, text, word)
    assert is_clean(root)


def test_the_projects_own_checkout_hook_does_not_run_in_a_repair(tmp_path, monkeypatch):
    root, before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, HALF)
    put(root, ".git/hooks/post-checkout", "#!/bin/sh\necho ran > hook-ran\nexit 1\n")
    os.chmod(str(root / ".git/hooks/post-checkout"), 0o755)
    taken_back(root)
    assert tree(root) == before


def test_in_stops_where_the_local_settings_are_a_link(tmp_path, monkeypatch):
    root = prepared(tmp_path, "board-branch")
    if os.name == "nt":  # a link to a file needs a right there that the machine may not give
        real = bring._behind_a_link
        monkeypatch.setattr(bring, "_behind_a_link", lambda project, rel: rel == LOCAL or real(project, rel))
    else:
        shutil.move(str(root / LOCAL), str(tmp_path / "shared.json"))
        os.symlink(str(tmp_path / "shared.json"), str(root / LOCAL))
    stops_unchanged(root, "a link that git does not hold .*settings.local.json")


def test_only_new_files_half_written_leaves_the_rest_of_the_project_alone(tmp_path, monkeypatch):
    """git's command with an empty list of paths would write over the whole project."""
    root, _before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, ("docs/gauge.md",))
    put(root, "src/app.py", "print('an hour of work')\n")
    moved_in(root)
    assert read(root, "src/app.py") == "print('an hour of work')\n" and gauges(root) == (0, 8)


@pytest.mark.parametrize("broken", [False, True])
def test_a_project_with_a_part_checked_out_moves_and_comes_back(tmp_path, monkeypatch, broken):
    root = make(tmp_path, "board-branch")
    git(root, "sparse-checkout", "set", "--cone", ".claude", "src")
    assert not (root / "docs/trust.md").exists()
    start(root, "board-branch")
    git(bring.open_move(str(root))["copy"], "sparse-checkout", "disable")
    work(root, "board-branch")
    answer(root)
    if broken:
        broken_off(monkeypatch, moved_in, root)
        half(root, bring.open_move(str(root))["new"], (".claude/commands/ship.md",))
    moved_in(root)
    assert gauges(root) == (0, 8) and is_clean(root)
    old = bring.open_move(str(root))["old"]
    taken_back(root)
    assert git(root, "rev-parse", "HEAD^{tree}") == git(root, "rev-parse", old + "^{tree}") and is_clean(root)


# ------------------------------------------------------------------------------ git's marks, and the order of the parts

def with_held_local_settings(tmp_path, extra):
    """git holds the local settings of this project, and its old gauge stands in both settings files."""
    root = make(tmp_path, "board-branch")
    put(root, ".gitignore", "")
    commit(root, "the local settings too")
    assert LOCAL in git(root, "ls-files") and gauges(root)[0] == 2
    ready(root, extra=extra)
    return root


def test_in_stops_where_git_goes_on_holding_the_local_settings(tmp_path):
    root = with_held_local_settings(tmp_path, lambda c: put(c, ".gitignore", ""))
    stops_unchanged(root, "holds .claude/settings.local.json")


@pytest.mark.parametrize("after", [False, True])
@pytest.mark.parametrize("way, step", [("in", step) for step in STEPS] + [("back", "restore_local"), ("back", "take_commit")])
def test_local_settings_that_git_held_go_out_of_it_and_come_back(tmp_path, monkeypatch, way, step, after):
    def taken_out(copy):
        put(copy, ".gitignore", LOCAL + "\n")
        git(copy, "rm", "-q", "--cached", LOCAL)
    root = with_held_local_settings(tmp_path, taken_out)
    before = tree(root)
    if way == "back":
        moved_in(root)
    with monkeypatch.context() as patch:
        breaks_at(patch, step, after)
        with pytest.raises(KeyboardInterrupt):
            (moved_in if way == "in" else taken_back)(root)
    assert 0 in gauges(root)
    if way == "in":
        moved_in(root)
        assert gauges(root) == (0, 8) and LOCAL not in git(root, "ls-files") and is_clean(root)
    taken_back(root)
    assert tree(root) == before and is_clean(root)


@pytest.mark.parametrize("mark", ["--assume-unchanged", "--skip-worktree"])
def test_in_stops_at_a_change_that_git_was_told_not_to_see(tmp_path, mark):
    root = prepared(tmp_path, "board-branch")
    git(root, "update-index", mark, "docs/trust.md")
    put(root, "docs/trust.md", read(root, "docs/trust.md") + "ours alone\n")
    assert is_clean(root)
    stops_unchanged(root, "told not to look at these.*docs/trust.md")
    assert bring.open_move(str(root))["state"] == "open"
    git(root, "update-index", "--no-assume-unchanged", "--", "docs/trust.md")
    git(root, "update-index", "--no-skip-worktree", "--", "docs/trust.md")
    git(root, "checkout", "--", "docs/trust.md")
    moved_in(root)
    assert gauges(root) == (0, 8)


@pytest.mark.parametrize("after", [False, True])
@pytest.mark.parametrize("step", STEPS)
def test_an_old_page_goes_before_our_gauge_comes(tmp_path, monkeypatch, step, after):
    """A gauge may stand in the header of an old page that git ignores, which the count in the settings cannot see."""
    root, page = make(tmp_path, "ignored"), ".claude/skills/old-lead/SKILL.md"
    with_own_file(root, page, "---\nname: old-lead\nhooks:\n  Stop: old_gauge\n---\nLead.\n", page)
    start(root, "ignored")
    work(root, "ignored")
    answer(root, **{page: "goes"})
    with monkeypatch.context() as patch:
        breaks_at(patch, step, after)
        with pytest.raises(KeyboardInterrupt):
            moved_in(root)
    assert not ((root / page).exists() and gauges(root)[1])
    moved_in(root)
    assert not (root / page).exists() and gauges(root) == (0, 8)


def test_git_that_fails_in_the_repair_names_its_command_and_the_way_out(tmp_path, monkeypatch):
    root, _before, new = broken_in(tmp_path, monkeypatch)
    half(root, new, ("docs/trust.md",))
    real = ad._paths().run_git

    def failing(args, **more):
        if "checkout" in args:
            args = ["-c", "core.quotePath=false", "checkout", "-q", "no-such-commit", "--", "docs/trust.md"]
        return real(args, **more)
    monkeypatch.setattr(ad._paths(), "run_git", failing)
    with pytest.raises(ad.Stop, match="git checkout failed (.|\n)*Close what holds a file open, and run the same line"):
        moved_in(root)


@pytest.mark.parametrize("mark", ["--assume-unchanged", "--skip-worktree"])
def test_back_stops_at_a_change_that_git_was_told_not_to_see_before_it_begins(tmp_path, mark):
    root = prepared(tmp_path, "board-branch")
    before = tree(root)
    moved_in(root)
    git(root, "update-index", mark, "docs/trust.md")
    held = read(root, "docs/trust.md")
    put(root, "docs/trust.md", held + "ours alone\n")
    frozen = tree(root)
    with pytest.raises(ad.Stop, match="told not to look at these.*docs/trust.md"):
        taken_back(root)
    assert tree(root) == frozen and bring.open_move(str(root))["state"] == "in"
    put(root, "docs/trust.md", held)  # the same text again, and git would still refuse for its time
    with pytest.raises(ad.Stop, match="told not to look at"):
        taken_back(root)
    git(root, "update-index", "--no-assume-unchanged", "--", "docs/trust.md")
    git(root, "update-index", "--no-skip-worktree", "--", "docs/trust.md")
    taken_back(root)
    assert tree(root) == before


def test_back_makes_room_before_it_says_that_it_began(tmp_path, monkeypatch):
    """The local settings of a later day, where git held that file before: a second run would not know them."""
    def taken_out(copy):
        put(copy, ".gitignore", LOCAL + "\n")
        git(copy, "rm", "-q", "--cached", LOCAL)
    root = with_held_local_settings(tmp_path, taken_out)
    before = tree(root)
    moved_in(root)
    edit_local(root, lambda d: d.update(later=True))
    broken_off(monkeypatch, taken_back, root, "restore_local")
    assert "aside      %s: " % LOCAL in taken_back(root)
    assert tree(root) == before
