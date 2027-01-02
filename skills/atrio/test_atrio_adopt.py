"""Tests for atrio_adopt.py, /atrio's copy, record, compare and arm (brief atrio-20261214-1, lane 1b).

Each test builds a small project in a temporary folder, shaped as /atrio leaves it before the guard step, with
invented names. The arming tests run the copy's own check as a subprocess, as /atrio does.
"""
import collections
import datetime
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_adopt as ad  # noqa: E402

atrio_paths = ad._paths()  # the unit's module: its run_git is how a test runs git

ROLES = ("harbor-architect", "harbor-cto", "harbor-tl")
COPY = ".claude/atrio/tools/"
STANDARD = ".claude/atrio/STANDARD.md"
CONFIG = {
    "integration_branch": "main",
    "required_check": ["{python}", "-m", "unittest", "-q"],
    "records": {"path": "board"},
    "paths": {
        "code": ["src/**"],
        "docs": ["README.md", "docs/**", "board/**"],
        "ceo_gated": ["CLAUDE.md", "**/CLAUDE.md", "**/CLAUDE.local.md", "**/AGENTS.md"],
        "governing": [".claude/**", "**/.claude/**", "**/.mcp.json", "**/.worktreeinclude", "**/.gitattributes"],
    },
    "write_allowlist": {
        "harbor-cto": ["board/BACKLOG.md", "board/briefs/**", "board/decisions/**", "board/state/cto.md", "docs/**"],
        "harbor-architect": ["board/state/architect.md", "docs/**"],
        "harbor-tl": ["board/briefs/**", "board/reviews/**", "board/state/tl.md", "docs/**"],
    },
    "readonly_agent_types": ["Explore", "Plan"],
    "sub_agents": {
        "harbor-worker": {"no_merge": True, "no_push_to": ["main"], "no_write": "governing"},
        "harbor-reviewer": {"no_merge": True, "write_only_outside_repo": True, "no_commit_or_push": True},
    },
}
# a project's own hooks, the context gauge's kind: none of them PreToolUse
OWN_SETTINGS = ('{\n    "permissions": {"allow": ["Bash(make test)"]},\n    "hooks": {\n'
                '        "SessionStart": [{"hooks": [{"type": "command", "command": "harbor-start"}]}],\n'
                '        "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "harbor-prompt"}]}],\n'
                '        "PostToolUse": [{"matcher": "*", "hooks": [{"type": "command", "command": "harbor-after"}]}]\n'
                '    }\n}\n')


def put(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def role_skill(role, nl="\n"):
    return nl.join(["---", "name: " + role, "description: >", "  The %s of the harbor project." % role, "---",
                    "Body.", ""])


def snapshot(root):
    out = {}
    for base, dirs, files in os.walk(str(root)):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            with open(os.path.join(base, name), "rb") as handle:
                out[os.path.relpath(os.path.join(base, name), str(root))] = handle.read()
    return out


def is_insertion(old, new):
    """True when `new` is `old` with one run of text inserted and nothing else changed."""
    p = 0
    while p < len(old) and old[p] == new[p]:
        p += 1
    return len(new) > len(old) and new[:p] == old[:p] and new[p + len(new) - len(old):] == old[p:]


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    root = tmp_path / "harbor"
    root.mkdir()
    atrio_paths.run_git(["init", "-q"], cwd=str(root), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    put(root, ".claude/atrio.json", json.dumps(CONFIG, indent=2))
    put(root, ".claude/settings.json", OWN_SETTINGS)
    put(root, ".claude/settings.local.json", json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [
        {"type": "command", "command": "gauge"}]}]}}))
    put(root, ".claude/roleopt.json", json.dumps({"roles": {role: {} for role in ROLES}}))
    for role in ROLES:
        put(root, ".claude/skills/%s/SKILL.md" % role, role_skill(role))
    put(root, ".gitignore", ".claude/atrio/seats/\n")
    return root


# ------------------------------------------------------------------------------------------------- copy and record

def test_the_hash_folds_crlf_to_lf(tmp_path):
    (tmp_path / "a").write_bytes(b"one\r\ntwo\n")
    (tmp_path / "b").write_bytes(b"one\ntwo\n")
    assert ad.folded_sha256(str(tmp_path / "a")) == ad.folded_sha256(str(tmp_path / "b"))


def test_copy_puts_the_programs_the_standard_and_their_record(project):
    out = []
    ad.copy(str(project), out=out.append)
    for name in ad.UNIT:
        assert (project / COPY / name).read_bytes() == (HERE / "tools" / name).read_bytes()
    rec = json.loads((project / COPY / "upstream.json").read_text(encoding="utf-8"))
    assert rec["upstream"] == ad.UPSTREAM and rec["version"] == ad.installed_version()
    assert sorted(rec["files"]) == sorted(ad.UNIT)
    assert all(rec["files"][n] == ad.folded_sha256(str(HERE / "tools" / n)) for n in ad.UNIT)
    assert sorted(os.listdir(str(project / COPY))) == sorted(ad.UNIT + ("upstream.json",))  # no test file
    assert (project / STANDARD).read_bytes() == (HERE / "STANDARD.md").read_bytes()
    assert rec["rules"] == {"STANDARD.md": ad.folded_sha256(str(HERE / "STANDARD.md"))}


@pytest.mark.parametrize("name", ["atrio_tasks.py", "record_review.py", "atrio_meeting.py", "atrio_spend.py"])
def test_the_programs_the_role_pages_call_start_from_the_copy(project, name):
    ad.copy(str(project), out=lambda _l: None)
    before = snapshot(project)
    done = subprocess.run([sys.executable, "-I", str(project / COPY / name), "--help"], cwd=str(project),
                          capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stdout + done.stderr
    assert snapshot(project) == before  # no __pycache__ in the project


@pytest.mark.parametrize("board", ["board", "journal"])
def test_a_ticket_and_a_meeting_from_the_copy_use_the_projects_own_board(project, tmp_path, board):
    ad.copy(str(project), out=lambda _l: None)
    if board != "board":
        put(project, ".claude/atrio.json", json.dumps(dict(CONFIG, records={"path": board})))
        put(project, "board/tasks/BACKLOG.md", "# Another program's tasks\n")
    put(project, board + "/tasks/BACKLOG.md", "# The order\n")
    put(project, board + "/BOARD.md", "## Decisions waiting\n\n- a blue door?\n")
    for args in (["add", "-A"], ["-c", "user.name=h", "-c", "user.email=h@example.com", "commit", "-q", "-m", "board"]):
        atrio_paths.run_git(args, cwd=str(project), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    before = snapshot(project)

    def program(name, *args):
        return subprocess.run([sys.executable, "-I", str(project / COPY / name), *args], cwd=str(project),
                              capture_output=True, text=True, check=False)
    made = program("atrio_tasks.py", "new", "task", "Paint the door")
    assert made.returncode == 0, made.stdout + made.stderr
    after = snapshot(project)
    assert set(after) - set(before) == {os.path.join(board, "tasks", "single", "T-1.md")}
    assert all(after[name] == before[name] for name in before)
    checked = program("atrio_tasks.py", "check")
    assert checked.stdout.splitlines()[-1].startswith("1 tickets, "), checked.stdout + checked.stderr
    told = program("atrio_tasks.py", "data")  # it also needs the merge tool and the readers' program beside it
    assert told.returncode == 0, told.stdout + told.stderr
    assert [(t["tid"], t["title"]) for t in json.loads(told.stdout)["tasks"]] == [("T-1", "Paint the door")]
    opened = program("atrio_meeting.py", "open", str(project), "--folder", str(tmp_path / "meeting"))
    assert opened.returncode == 0, opened.stderr
    assert "`%s/BOARD.md`" % board in (tmp_path / "meeting" / "CLAUDE.md").read_text(encoding="utf-8")
    assert snapshot(project) == after


def release(tmp_path, name, change):
    """A skill folder of another release: this one's files, each with `change` at its end."""
    skill = tmp_path / name
    (skill / "tools").mkdir(parents=True)
    for n in ad.UNIT:
        (skill / "tools" / n).write_bytes((HERE / "tools" / n).read_bytes() + change)
    (skill / "STANDARD.md").write_bytes((HERE / "STANDARD.md").read_bytes() + change)
    (skill / "RELEASE.md").write_text("version: %s\n" % name, encoding="utf-8")
    return skill


def test_a_newer_release_changes_nothing_until_the_copy_is_replaced_whole(project, tmp_path):
    old, new = release(tmp_path, "8.1", b"# one\n"), release(tmp_path, "8.2", b"# two\r\n")
    ad.copy(str(project), skill=str(old), out=lambda _l: None)
    before = snapshot(project)
    assert ad.drift(str(project), skill=str(new), out=lambda _l: None)
    with pytest.raises(ad.Stop, match="STANDARD.md.*--replace"):
        ad.copy(str(project), skill=str(new), out=lambda _l: None)
    assert snapshot(project) == before
    ad.copy(str(project), replace=True, skill=str(new), out=lambda _l: None)
    assert all((project / COPY / n).read_bytes() == (new / "tools" / n).read_bytes() for n in ad.UNIT)
    assert (project / STANDARD).read_bytes() == (new / "STANDARD.md").read_bytes()
    assert ad.drift(str(project), skill=str(new), out=lambda _l: None)


def test_a_copy_that_breaks_off_leaves_the_old_programs_and_the_old_standard(project, tmp_path, monkeypatch):
    old, new = release(tmp_path, "8.1", b"# one\n"), release(tmp_path, "8.2", b"# two\n")
    ad.copy(str(project), skill=str(old), out=lambda _l: None)
    before, real = snapshot(project), os.replace

    def breaks_off(source, target):
        if str(target).endswith("STANDARD.md") and not hits:
            hits.append(target)
            raise broken
        return real(source, target)
    monkeypatch.setattr(os, "replace", breaks_off)
    for broken, word in ((OSError("no space"), "no space"), (KeyboardInterrupt(), "interrupted")):
        hits = []
        with pytest.raises(ad.Stop, match=word + ".*put back"):
            ad.copy(str(project), replace=True, skill=str(new), out=lambda _l: None)
        assert hits and snapshot(project) == before


@pytest.mark.parametrize("place", [STANDARD, COPY + "atrio_meeting.py"])
def test_a_folder_where_a_file_of_the_copy_belongs_is_named(project, place, capsys):
    (project / place).mkdir(parents=True)
    before = snapshot(project)
    assert ad.main(["copy", "--project", str(project)]) == 1
    last = capsys.readouterr().out.rstrip("\n").splitlines()[-1]
    assert last.startswith("STOP  ") and os.path.basename(place) in last and "nothing was written" in last
    assert snapshot(project) == before


def test_no_reader_finds_a_file_of_the_copy_half_written(project, tmp_path):
    old, new = release(tmp_path, "8.1", b"# one\n"), release(tmp_path, "8.2", b"# two\n")
    ad.copy(str(project), skill=str(old), out=lambda _l: None)
    guard, found, done = project / COPY / "atrio_guard.py", collections.Counter(), threading.Event()

    def read():
        while not done.is_set():
            try:
                found[guard.read_bytes()] += 1
            except PermissionError:  # Windows, in the moment of the move
                pass
    reader = threading.Thread(target=read)
    reader.start()
    try:
        for skill in (new, old) * 5:
            ad.copy(str(project), replace=True, skill=str(skill), out=lambda _l: None)
    finally:
        done.set()
        reader.join()
    assert found and set(found) <= {(s / "tools" / "atrio_guard.py").read_bytes() for s in (old, new)}


def test_a_standard_git_ignores_is_refused(project):
    put(project, ".gitignore", ".claude/atrio/*.md\n")
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="git ignores .claude/atrio/STANDARD.md"):
        ad.copy(str(project), out=lambda _l: None)
    assert snapshot(project) == before


def test_a_skill_without_its_standard_is_refused(project, tmp_path):
    skill = release(tmp_path, "8.1", b"")
    (skill / "STANDARD.md").unlink()
    with pytest.raises(ad.Stop, match="lacks STANDARD.md"):
        ad.copy(str(project), skill=str(skill), out=lambda _l: None)


def test_a_second_copy_changes_nothing(project):
    ad.copy(str(project), out=lambda _l: None)
    before = snapshot(project)
    out = []
    ad.copy(str(project), out=out.append)
    assert snapshot(project) == before
    assert all(line.startswith("unchanged") for line in out), out


def test_a_copy_that_differs_is_refused_unless_replaced(project):
    ad.copy(str(project), out=lambda _l: None)
    guard = project / COPY / "atrio_guard.py"
    guard.write_bytes(guard.read_bytes() + b"# changed in the project\n")
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="atrio_guard.py.*--replace"):
        ad.copy(str(project), out=lambda _l: None)
    assert snapshot(project) == before
    ad.copy(str(project), replace=True, out=lambda _l: None)
    assert guard.read_bytes() == (HERE / "tools" / "atrio_guard.py").read_bytes()


def test_a_copy_git_ignores_is_refused(project):
    put(project, ".gitignore", ".claude/\n")
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="git ignores"):
        ad.copy(str(project), out=lambda _l: None)
    assert snapshot(project) == before  # refused before the first write


def test_arming_an_ignored_copy_is_refused_before_the_gate(project):
    ad.copy(str(project), out=lambda _l: None)
    put(project, ".gitignore", ".claude/atrio/seats/\n.claude/atrio/tools/\n")
    before = snapshot(project)
    out = []
    with pytest.raises(ad.Stop, match="git ignores"):
        ad.arm(str(project), out=out.append)
    assert snapshot(project) == before and out == []


def test_the_record_reads_a_release_folder_marker(tmp_path):
    skill = tmp_path / "v9.9" / "skills" / "atrio"
    (skill / "tools").mkdir(parents=True)
    for name in ad.UNIT:
        (skill / "tools" / name).write_bytes(b"x\r\n")
    (skill / "STANDARD.md").write_bytes(b"rules\r\n")
    (skill / "RELEASE.md").write_text("# ATRIO releases\n\nversion: 9.9\n", encoding="utf-8")
    (tmp_path / "v9.9" / ad.RELEASE_MARKER).write_text(json.dumps({"tag": "v9.9", "commit": "c" * 40}),
                                                        encoding="utf-8")
    rec = ad.record(str(skill))
    assert (rec["version"], rec["installed_from"], rec["commit"]) == ("9.9", "release v9.9", "c" * 40)
    assert rec["files"]["merge.py"] == ad.folded_sha256(str(skill / "tools" / "merge.py"))


def test_drift_does_not_fail_an_older_copy_for_a_file_it_never_had(project):
    ad.copy(str(project), out=lambda _l: None)
    path = project / COPY / "upstream.json"
    rec = json.loads(path.read_text(encoding="utf-8"))
    del rec["files"]["atrio_asks.py"]
    path.write_text(json.dumps(rec), encoding="utf-8")
    (project / COPY / "atrio_asks.py").unlink()
    out = []
    assert ad.drift(str(project), out=out.append)
    assert any(line.startswith("--    atrio_asks.py: not in this copy") for line in out)


def test_drift_passes_on_the_copy_and_names_a_changed_file(project):
    ad.copy(str(project), out=lambda _l: None)
    out = []
    assert ad.drift(str(project), out=out.append)
    lf = (project / COPY / "merge.py").read_bytes().replace(b"\r\n", b"\n")
    (project / COPY / "merge.py").write_bytes(lf.replace(b"\n", b"\r\n"))
    assert ad.drift(str(project), out=lambda _l: None)  # line endings alone are no drift
    (project / COPY / "merge.py").write_bytes(b"# not the merge tool\n")
    out = []
    assert not ad.drift(str(project), out=out.append)
    assert [line for line in out if line.startswith("FAIL")] == [
        "FAIL  merge.py: differs from the record; differs from this skill's"]


def test_drift_tells_the_three_states_of_the_standard_apart(project):
    ad.copy(str(project), out=lambda _l: None)
    standard, record = project / STANDARD, project / COPY / "upstream.json"
    lf = standard.read_bytes().replace(b"\r\n", b"\n")
    standard.write_bytes(lf.replace(b"\n", b"\r\n"))
    out = []
    assert ad.drift(str(project), out=out.append)
    assert "ok    STANDARD.md: equals the record; equals this skill's" in out
    standard.write_bytes(lf + b"A rule of our own.\n")
    out = []
    assert not ad.drift(str(project), out=out.append)
    assert [l for l in out if l.startswith("FAIL")] == [
        "FAIL  STANDARD.md: differs from the record; differs from this skill's"]
    standard.unlink()
    out = []
    assert not ad.drift(str(project), out=out.append)
    assert "FAIL  STANDARD.md: absent" in out
    rec = json.loads(record.read_text(encoding="utf-8"))  # a project set up before the standard was copied
    del rec["rules"]
    record.write_text(json.dumps(rec), encoding="utf-8")
    out = []
    assert ad.drift(str(project), out=out.append)
    assert any(l.startswith("--    STANDARD.md: not in this record") for l in out)
    standard.write_bytes(b"the project's own\n")  # there, but no copy of ours: named, and no fail
    out = []
    assert ad.drift(str(project), out=out.append)
    assert any(l.startswith("--    STANDARD.md: not in this record") for l in out)


def test_drift_fails_with_no_record(project):
    assert not ad.drift(str(project), out=lambda _l: None)


# ------------------------------------------------------------------------------------------------ adding the hooks

HOOK = [{"matcher": "*", "hooks": [{"type": "command", "command": "guard"}]}]


@pytest.mark.parametrize("nl", ["\n", "\r\n"])
def test_adding_the_hook_keeps_every_byte_of_the_projects_own_hooks(nl):
    old = OWN_SETTINGS.replace("\n", nl)
    new = ad.add_key(old, ("hooks", "PreToolUse"), HOOK, nl)
    assert is_insertion(old, new)
    assert json.loads(new) == dict(json.loads(old), hooks=dict(json.loads(old)["hooks"], PreToolUse=HOOK))
    assert new.count("\n") == new.count(nl)  # the inserted lines end as the file's do


@pytest.mark.parametrize("old", ['{"permissions": {}}', "{}", '{ "hooks": {} }', '{"hooks": {}, "x": 1}'])
def test_adding_the_hook_to_a_file_with_no_hook_of_its_own(old):
    new = ad.add_key(old, ("hooks", "PreToolUse"), HOOK)
    assert json.loads(new) == dict(json.loads(old), hooks={"PreToolUse": HOOK})


def test_adding_the_hook_never_replaces_one():
    with pytest.raises(ad.Stop, match="already there"):
        ad.add_key('{"hooks": {"PreToolUse": []}}', ("hooks", "PreToolUse"), HOOK)
    with pytest.raises(ad.Stop, match="not a JSON object"):
        ad.add_key('{"hooks": []}', ("hooks", "PreToolUse"), HOOK)


# -------------------------------------------------------------------------------------------------------- arming

def test_arming_a_project_with_its_own_hooks(project):
    ad.copy(str(project), out=lambda _l: None)
    out = []
    assert ad.arm(str(project), out=out.append) == 0, "\n".join(out)
    assert out[-1] == "installed"
    new = (project / ".claude/settings.json").read_text(encoding="utf-8")
    assert is_insertion(OWN_SETTINGS, new)  # the project's three hooks stay byte for byte
    canon = json.loads(subprocess.run([sys.executable, "-I", str(project / COPY / "atrio_check.py"), "--project",
                                       str(project), "--print-hooks"], stdout=subprocess.PIPE).stdout)
    assert json.loads(new)["hooks"]["PreToolUse"] == canon["settings_hooks"]["PreToolUse"]
    for role in ROLES:
        text = (project / ".claude/skills" / role / "SKILL.md").read_text(encoding="utf-8")
        assert text == role_skill(role).replace("---\nBody", canon["role_skill_hooks"][role] + "\n---\nBody")


def test_arming_stops_at_the_gate_and_writes_nothing(project):
    ad.copy(str(project), out=lambda _l: None)
    put(project, ".claude/settings.json", OWN_SETTINGS.replace('"PostToolUse"', '"PreToolUse"'))
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="before arming exited 1: no hook written"):
        ad.arm(str(project), out=lambda _l: None)
    assert snapshot(project) == before


def test_arming_stops_on_a_role_skill_that_holds_a_hook_of_its_own(project):
    ad.copy(str(project), out=lambda _l: None)
    put(project, ".claude/skills/harbor-tl/SKILL.md", role_skill("harbor-tl").replace(
        "---\nBody", "hooks:\n  PreToolUse: []\n---\nBody"))
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="no hook written"):
        ad.arm(str(project), out=lambda _l: None)
    assert snapshot(project) == before


def test_arming_stops_without_the_interpreter_variable(project, monkeypatch):
    ad.copy(str(project), out=lambda _l: None)
    monkeypatch.delenv("ATRIO_PY")
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="ATRIO_PY is not set"):
        ad.arm(str(project), out=lambda _l: None)
    assert snapshot(project) == before


def test_a_role_skill_with_crlf_keeps_its_line_endings(tmp_path):
    put(tmp_path, ".claude/skills/harbor-tl/SKILL.md", role_skill("harbor-tl", "\r\n"))
    _path, data = ad.role_with_hooks(str(tmp_path), "harbor-tl", "hooks:\n  x: 1")
    text = data.decode("utf-8")
    assert text == role_skill("harbor-tl", "\r\n").replace("---\r\nBody", "hooks:\r\n  x: 1\r\n---\r\nBody")


def test_usage_errors_exit_2(tmp_path):
    assert ad.main(["nonsense"]) == 2
    assert ad.main(["copy", "--project", str(tmp_path)]) == 2  # not a git project


def _armed(project, role_text):
    """Arm with one role skill given as bytes; return arm's code, its lines, and the skill after."""
    ad.copy(str(project), out=lambda _l: None)
    (project / ".claude/skills/harbor-tl/SKILL.md").write_bytes(role_text)
    out = []
    code = ad.arm(str(project), out=out.append)
    return code, out, (project / ".claude/skills/harbor-tl/SKILL.md").read_bytes()


def test_arming_a_role_skill_with_a_bom(project):
    text = b"\xef\xbb\xbf" + role_skill("harbor-tl").encode("utf-8")
    code, out, after = _armed(project, text)
    assert code == 0 and out[-1] == "installed", "\n".join(out)
    assert after.startswith(b"\xef\xbb\xbf---\nname: harbor-tl\n") and is_insertion(text, after)


def test_arming_a_role_skill_with_an_lf_frontmatter_and_one_crlf_line_in_its_body(project):
    text = (role_skill("harbor-tl") + "A Windows line.\r\nThe end.\n").encode("utf-8")
    code, out, after = _armed(project, text)
    assert code == 0 and out[-1] == "installed", "\n".join(out)
    assert is_insertion(text, after) and b"onFailure: block\n---\nBody" in after


def test_arming_writes_nothing_when_one_text_cannot_be_built(project, monkeypatch):
    ad.copy(str(project), out=lambda _l: None)
    real = ad.role_with_hooks

    def last_fails(project_dir, role, block):
        if role == ROLES[-1]:
            raise ad.Stop("no frontmatter")
        return real(project_dir, role, block)
    monkeypatch.setattr(ad, "role_with_hooks", last_fails)
    before = snapshot(project)
    with pytest.raises(ad.Stop, match="no frontmatter"):
        ad.arm(str(project), out=lambda _l: None)
    assert snapshot(project) == before


def test_arming_reports_the_check_after_arming_and_never_installed_without_it(project, monkeypatch):
    ad.copy(str(project), out=lambda _l: None)
    real, calls = ad._check, []

    def after_fails(project_dir, *option, out=print):
        calls.append(option)
        return (1, "FAIL  after\n") if option == () else real(project_dir, *option, out=out)
    monkeypatch.setattr(ad, "_check", after_fails)
    out = []
    assert ad.arm(str(project), out=out.append) == 1
    assert calls[-1] == () and "installed" not in out


def test_arming_a_project_with_no_settings_file_writes_the_hooks(project):
    ad.copy(str(project), out=lambda _l: None)
    (project / ".claude/settings.json").unlink()
    out = []
    assert ad.arm(str(project), out=out.append) == 0, "\n".join(out)
    canon = json.loads(subprocess.run([sys.executable, "-I", str(project / COPY / "atrio_check.py"), "--project",
                                       str(project), "--print-hooks"], stdout=subprocess.PIPE).stdout)
    assert json.loads((project / ".claude/settings.json").read_text(encoding="utf-8")) == {
        "hooks": canon["settings_hooks"]}


def test_a_lasting_write_failure_ends_in_a_stop_line_with_every_file_put_back(project, monkeypatch, capsys):
    ad.copy(str(project), out=lambda _l: None)
    locked = os.path.normcase(str(project / ".claude/skills" / ROLES[-1] / "SKILL.md"))
    real = os.replace

    def refused(source, target):  # the last role skill cannot be written, ever
        if os.path.normcase(str(target)) == os.path.normcase(os.path.realpath(locked)):
            raise PermissionError(13, "Permission denied", str(target))
        return real(source, target)
    monkeypatch.setattr(os, "replace", refused)
    before = snapshot(project)
    assert ad.main(["arm", "--project", str(project)]) == 1
    last = capsys.readouterr().out.rstrip("\n").splitlines()[-1]
    assert last.startswith("STOP  a hook file could not be written") and last.endswith("every file was put back")
    assert snapshot(project) == before


# ------------------------------------------------------------------------------- the profile, for a plugin install

EXAMPLE = (HERE / "LOCAL.example.md").read_text(encoding="utf-8")


def test_profile_writes_the_example_with_the_interpreter_once(tmp_path):
    lines = []
    path = ad.profile(cfg=str(tmp_path), python_path="/opt/py/bin/python3", version=(3, 13), out=lines.append)
    text = Path(path).read_text(encoding="utf-8")
    assert Path(path) == tmp_path / "atrio" / "LOCAL.md"
    assert ad.profile_values(text)["python"] == "/opt/py/bin/python3"
    assert lines[0].startswith("written")


def test_profile_never_edits_a_profile_that_exists(tmp_path):
    (tmp_path / "atrio").mkdir()
    (tmp_path / "atrio" / "LOCAL.md").write_text("mine\n", encoding="utf-8")
    lines = []
    ad.profile(cfg=str(tmp_path), python_path="/x", version=(3, 14), out=lines.append)
    assert (tmp_path / "atrio" / "LOCAL.md").read_text(encoding="utf-8") == "mine\n"
    assert lines[0].startswith("kept")


def test_profile_stops_on_a_python_older_than_3_13(tmp_path):
    with pytest.raises(ad.Stop, match="3.13"):
        ad.profile(cfg=str(tmp_path), python_path="/x", version=(3, 12))
    assert not (tmp_path / "atrio").exists()


def test_profile_escapes_a_windows_path_as_the_installer_does(tmp_path):
    path = ad.profile(cfg=str(tmp_path), python_path="C:\\Py 313\\python.exe", version=(3, 13), out=lambda _: None)
    assert ad.profile_values(Path(path).read_text(encoding="utf-8"))["python"] == "C:\\Py 313\\python.exe"


@pytest.mark.real_checkout
def test_profile_renders_as_install_py_does():
    """Two copies of the rendering (the installer is not in a plugin install): this fails when they part."""
    repo = HERE.parent.parent
    if not (repo / "install.py").is_file():
        pytest.skip("not in the ATRIO checkout (a plugin or release copy)")
    sys.path.insert(0, str(repo))
    try:
        import install
    finally:
        sys.path.pop(0)
    for p in ("/usr/bin/python3", "C:\\Program Files\\Python313\\python.exe"):
        assert ad.render_profile(EXAMPLE, p) == install.render_profile(EXAMPLE, p)
    assert (ad.PROFILE_HEADING, ad.PLACEHOLDER, ad.MIN_PYTHON) == (
        install.PROFILE_HEADING, install.PLACEHOLDER, install.MIN_PYTHON)


def test_the_profile_command_needs_no_project(tmp_path):
    env = dict(os.environ, CLAUDE_CONFIG_DIR=str(tmp_path / "cfg"))
    done = subprocess.run([sys.executable, "-I", str(HERE / "atrio_adopt.py"), "profile"], cwd=str(tmp_path),
                          env=env, capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stdout + done.stderr
    assert (tmp_path / "cfg" / "atrio" / "LOCAL.md").is_file()


def test_origin_names_a_plugin_install(tmp_path):
    skill = tmp_path / "plug" / "skills" / "atrio"
    skill.mkdir(parents=True)
    (tmp_path / "plug" / ".claude-plugin").mkdir()
    (tmp_path / "plug" / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "atrio", "version": "9.9.9"}), encoding="utf-8")
    how, commit = ad.origin(str(skill))
    assert how == "plugin 9.9.9"
    assert commit is None  # never the HEAD of whatever repository holds the plugin cache


def test_profile_writes_no_standard_and_leaves_one_that_lies_there(tmp_path):
    ad.profile(cfg=str(tmp_path), python_path="/x", version=(3, 13), out=lambda _: None)
    assert sorted(os.listdir(str(tmp_path / "atrio"))) == ["LOCAL.md"]
    (tmp_path / "atrio" / "STANDARD.md").write_bytes(b"an older release\n")
    ad.profile(cfg=str(tmp_path), python_path="/x", version=(3, 13), out=lambda _: None)
    assert (tmp_path / "atrio" / "STANDARD.md").read_bytes() == b"an older release\n"


def test_origin_names_a_portable_plugin_install(tmp_path):
    skill = tmp_path / "plug" / "skills" / "atrio"
    skill.mkdir(parents=True)
    (tmp_path / "plug" / "plugin.json").write_text(json.dumps({"name": "atrio", "version": "9.9.8"}), encoding="utf-8")
    assert ad.origin(str(skill))[0] == "plugin 9.9.8"


# ------------------------------------------------------------------------------------------------------- the roles

GAUGE = HERE.parent / "compaction-roleopt" / "roleopt_gauge.py"
VALUES = {
    "name": "demo", "title": "demo", "board": "journal", "integration_branch": "trunk",
    "required_check": ["{python}", "-m", "unittest", "-q"], "autocompact": 400000,
    "models": {"worker": "model-w", "reviewer": "model-r", "helper": "model-h"},
    "paths": {"code": ["src/**"]}, "risky": ["src/pay/**"],
    "this_project": {"tl": ["The demo's tests need no network."]},
}
SEATS = ("cto", "architect", "tl")
SKILL_PAGES = [".claude/skills/demo-%s%s/SKILL.md" % (s, end) for s in SEATS for end in ("", "-oldtonew")]
AGENT_PAGES = [".claude/agents/demo-%s.md" % a for a in
               ("worker", "reviewer", "cto-helper", "architect-helper", "tl-helper")]
SETTINGS = [".claude/atrio.json", ".claude/roleopt.json"]
PROFILE = ".claude/atrio/PROFILE.md"
TL_PAGE, CTO_PAGE = ".claude/skills/demo-tl/SKILL.md", ".claude/skills/demo-cto/SKILL.md"


def quiet(_line):
    pass


def commit(root, message="work"):
    for args in (["add", "-A"], ["-c", "user.name=h", "-c", "user.email=h@example.com", "commit", "-q", "--allow-empty",
                                 "-m", message]):
        atrio_paths.run_git(args, cwd=str(root), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def tree(root):
    """Every file with its bytes, and every folder."""
    return snapshot(root), sorted(os.path.relpath(base, str(root)) for base, _d, _f in os.walk(str(root))
                                  if ".git" not in Path(base).parts)


def values(root, **changes):
    put(root, ".claude/atrio/roles.json", json.dumps(dict(VALUES, **changes), indent=2))


def read(root, rel):
    return (root / rel).read_bytes().decode("utf-8")


@pytest.fixture
def demo(tmp_path, monkeypatch):
    """A new project as `/atrio` finds it, copied, with its values written."""
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    root = tmp_path / "demo"
    root.mkdir()
    atrio_paths.run_git(["init", "-q", "-b", "trunk"], cwd=str(root), check=True, capture_output=True)
    put(root, "README.md", "demo\n")
    put(root, ".gitignore", ".claude/settings.local.json\n")
    ad.copy(str(root), out=quiet)
    values(root)
    return root


def roles(root, **more):
    out = []
    ad.roles(str(root), out=out.append, **more)
    return out


def arm_it(root):
    """The steps after `roles`: the board, the gauge's prompt hook, the check before arming and arming."""
    ad.board(str(root), out=quiet)
    put(root, ".claude/settings.local.json", json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [
        {"type": "command", "command": "gauge"}]}]}}))
    out = []
    code = ad.arm(str(root), out=out.append)
    return code, out


def check_after(root):
    return subprocess.run([sys.executable, "-I", str(root / COPY / "atrio_check.py"), "--project", str(root)],
                          capture_output=True, text=True, check=False)


def test_roles_writes_the_pages_and_settings_of_a_made_up_project(demo):
    out = roles(demo)
    written = SKILL_PAGES + AGENT_PAGES + SETTINGS + [PROFILE]
    assert sorted(line.split()[1] for line in out) == sorted(written)
    assert all(line.startswith("written") for line in out), out
    for rel in written:
        text = read(demo, rel)
        assert "{{" not in text, rel
        assert not re.search(r"(?<![\w-])atrio-(cto|architect|tl|worker|reviewer)", text), rel
        # the profile says once what the standard's `tools/` is in a project
        assert not re.search(r"(?<![\w./-])(board|tools|skills/atrio)/",
                             text.replace("under `tools/`", "") if rel == PROFILE else text), rel
        assert "`main`" not in text and "origin/main" not in text, rel
    agents = read(demo, ".claude/agents/demo-worker.md")
    assert "model: model-w\n" in agents and "model: model-r\n" in read(demo, ".claude/agents/demo-reviewer.md")
    assert "model: model-h\n" in read(demo, ".claude/agents/demo-tl-helper.md")
    tl = read(demo, TL_PAGE)
    assert tl.endswith("- The demo's tests need no network.\n") and "## This project\n" in tl
    assert "origin/trunk" in tl and "`.claude/atrio/STANDARD.md`" in tl
    assert "<PY> .claude/atrio/tools/merge.py issue/<TID>" in tl and "--on-github" not in tl
    assert "journal/state/cto.md" in read(demo, CTO_PAGE)
    for seat in SEATS:  # the guard's test says in its own sentence that it holds only where a guard is armed
        assert "\n1. Only where `.claude/settings.json` names the guard: with the Write tool" in read(
            demo, ".claude/skills/demo-%s/SKILL.md" % seat)
    config, roleopt = (json.loads(read(demo, rel)) for rel in SETTINGS)
    assert config["integration_branch"] == "trunk" and config["records"] == {"path": "journal"}
    assert config["paths"]["code"] == ["src/**"] and "journal/**" in config["paths"]["docs"]
    assert config["risky"] == ["src/pay/**"] and config["worktree_code"] == ["demo-tl"]
    assert config["sub_agents"]["demo-worker"]["no_push_to"] == ["trunk"]
    assert {"journal/tasks/**", "journal/PROJECT.md"} <= set(config["write_allowlist"]["demo-cto"])
    assert roleopt["words"] == "2.10" and roleopt["autocompact"] == 400000
    assert roleopt["roles"]["demo-tl"] == {"state_file": "journal/state/{seat}.md", "boot_gate": True, "named": True}


def test_a_protected_branch_goes_into_the_workers_list_and_changes_nothing_else(demo):
    roles(demo)
    without = {rel: read(demo, rel) for rel in SKILL_PAGES + AGENT_PAGES + SETTINGS}
    for rel in without:
        (demo / rel).unlink()
    values(demo, protected_branch="main")
    roles(demo)
    config = json.loads(read(demo, ".claude/atrio.json"))
    assert config["sub_agents"]["demo-worker"]["no_push_to"] == ["trunk", "main"]
    config["sub_agents"]["demo-worker"]["no_push_to"] = ["trunk"]
    assert config == json.loads(without.pop(".claude/atrio.json"))
    assert {rel: read(demo, rel) for rel in without} == without
    code, out = arm_it(demo)
    assert code == 0 and out[-1] == "installed", "\n".join(out)


def test_a_made_up_project_passes_the_check_before_arming_and_is_armed(demo):
    roles(demo)
    code, out = arm_it(demo)
    assert code == 0 and out[-1] == "installed", "\n".join(out)
    assert "role demo-tl || exit 2" in read(demo, TL_PAGE)


# what a role page names and no step writes: made while working, or by /atrio's window
NOT_WRITTEN = {
    ".claude/guard-test.md": "a write that must be refused", "whole-<date>.md": "the answer on a whole epic",
    "docs/consults/<TID>.md": "a design, one file for each", "CLAUDE.md": "in the meeting's folder",
    "papers/": "in the meeting's folder",
    ".claude/settings.json": "`arm` writes it where a guard is wanted", "PROFILE.md": "that profile, named shortly",
    "LOCAL.md": "the machine's, outside the project",
}


def test_every_page_and_folder_that_a_role_page_names_is_there(demo):
    roles(demo)
    ad.board(str(demo), out=quiet)
    named = set()
    for rel in SKILL_PAGES + AGENT_PAGES:
        named |= set(re.findall(r"`([^`\s]*(?:\.md|\.json|/))`", read(demo, rel)))
    assert {"journal/PROJECT.md", "docs/trust.md", "docs/gauge.md", "docs/notes/"} <= named
    absent = {n for n in named if not n.startswith(("~/", "https://"))
              and not (demo / n.replace("<seat>", "tl")).exists()}
    assert absent == set(NOT_WRITTEN)


BOARD_PAGES = ["journal/" + n for n in ("PROJECT.md", "BOARD.md", "BACKLOG.md", "tasks/BACKLOG.md", "state/cto.md",
                                        "state/architect.md", "state/tl.md")] + [
    "docs/" + n for n in ("architecture.md", "trust.md", "glossary.md", "gauge.md")]


@pytest.mark.real_checkout
def test_every_path_and_address_on_the_pages_of_the_board_is_there(demo):
    """A gap that is missing in a template leaves this repository's own value: a path that no project has."""
    roles(demo)
    ad.board(str(demo), out=quiet)
    for rel in BOARD_PAGES:
        text = read(demo, rel)
        named = set(re.findall(r"`([^`\s]*(?:\.md|\.json|\.py|/))`", text))
        absent = {n for n in named if not n.startswith(("~/", "https://")) and not (demo / n).exists()}
        # the machine's, outside the project; the folder that atrio_asks.py makes with the first ask
        assert absent <= {"LOCAL.md", "journal/decisions/asks/"}, rel
        assert "`main`" not in text, rel
        assert not re.search(r"(?<![\w-])atrio-(cto|architect|tl|worker|reviewer)", text), rel
    here = HERE.parent.parent
    pages = [found for rel in BOARD_PAGES + SKILL_PAGES + AGENT_PAGES
             for found in re.findall(re.escape(ad.UPSTREAM) + r"/blob/[^/`\s]+/([^`\s)]+)", read(demo, rel))]
    assert set(pages) == set(ad.UPSTREAM_PAGES.values())
    assert [p for p in pages if not (here / p).is_file()] == []


def load_gauge():
    spec = importlib.util.spec_from_file_location("roleopt_gauge_for_adopt_tests", str(GAUGE))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("setting", (400000, 650000, 293000, 90000))
def test_the_gauges_page_has_the_lines_of_the_projects_own_setting(demo, setting):
    values(demo, autocompact=setting)
    roles(demo)
    ad.board(str(demo), out=quiet)
    rows = re.findall(r"^\| (?:Short-step line|Hand-over line|Compaction|The setting, `--autocompact`) "
                      r"\| (?:about )?([\d,]+)(?: tokens)? \|", read(demo, "docs/gauge.md"), re.M)
    assert [int(n.replace(",", "")) for n in rows] == [*load_gauge().place_lines(setting), setting]


def test_the_programs_that_read_the_pages_of_the_board_take_them(demo):
    """The gauge reads the state files and the CEO's page, the asks' program writes on that page."""
    roles(demo)
    ad.board(str(demo), out=quiet)
    commit(demo)
    gauge = load_gauge()
    for seat in SEATS:
        assert gauge.gate3({"project": str(demo), "seat": seat}, "demo-" + seat) == ("journal/state/%s.md" % seat, [])
    page = demo / "journal/BOARD.md"
    page.write_bytes(page.read_bytes().replace(b"## Next for the CEO\n", b"## Next for the CEO\n\nLook at the door.\n"))
    spec = json.loads(read(demo, ".claude/roleopt.json"))["roles"]["demo-cto"]
    said, sizes = gauge.boot_body("boot", "demo-cto", spec, str(demo), None, None)
    assert "Look at the door." in said and "Risks" not in said, sizes
    made = subprocess.run([sys.executable, "-I", str(demo / COPY / "atrio_asks.py"), "new", "decision", "Paint the door"],
                          cwd=str(demo), capture_output=True, text=True, check=False)
    assert made.returncode == 0, made.stdout + made.stderr
    waiting = read(demo, "journal/BOARD.md").split("## Decisions waiting\n")[1].split("\n## ")[0]
    assert "CEO-1" in waiting, made.stdout + made.stderr


def test_a_ticket_in_a_made_up_project_lands_on_its_own_board(demo):
    roles(demo)
    ad.board(str(demo), out=quiet)
    commit(demo)
    made, checked = (subprocess.run([sys.executable, "-I", str(demo / COPY / "atrio_tasks.py"), *args], cwd=str(demo),
                                    capture_output=True, text=True, check=False)
                     for args in (("new", "task", "Paint the door"), ("check",)))
    assert made.returncode == 0, made.stdout + made.stderr
    # T-1: an example with a number on a page of the board would count as a ticket that was there
    assert (demo / "journal/tasks/single/T-1.md").is_file() and not (demo / "board").exists()
    # a ticket that was only just made is not filled in yet: the check reads it, and says so
    assert checked.stdout.splitlines()[-1].startswith("1 tickets, "), checked.stdout + checked.stderr


def test_the_gauge_of_a_made_up_project_works_by_2_10(demo, tmp_path):
    roles(demo)
    env = dict(os.environ, CLAUDE_PROJECT_DIR=str(demo), ROLEOPT_STATE_DIR=str(tmp_path / "state"),
               CLAUDE_CONFIG_DIR=str(tmp_path / "cfg"), PYTHONIOENCODING="utf-8")

    def gauge(mode, sid, *args, prompt=None):
        hook = None if prompt is None else json.dumps({"session_id": sid, "prompt": prompt, "cwd": str(demo)})
        return subprocess.run([sys.executable, "-I", str(GAUGE), mode, *args], cwd=str(demo), input=hook or "",
                              env=dict(env, CLAUDE_CODE_SESSION_ID=sid), capture_output=True, text=True,
                              encoding="utf-8", check=False, timeout=60)
    first, second = "FIRSTWIN-1", "OTHERWIN-2"
    for sid, prompt in ((first, "/demo-tl"), (second, "/demo-tl second")):
        done = gauge("prompt", sid, prompt=prompt)
        assert done.returncode == 0 and "no seat was claimed" not in done.stdout, done.stdout + done.stderr
    seats = {s: json.loads(read(demo, ".claude/atrio/seats/%s.json" % s))["session_id"] for s in ("tl", "tl-second")}
    assert seats == {"tl": first, "tl-second": second}

    parts_210 = ("In work", "Waiting for", "Decided, and where", "Known and written nowhere", "Lessons")
    for held, code in ((parts_210[:-1], 1), (parts_210, 0)):
        put(demo, "journal/state/tl.md", "# TL\n" + "".join("## %s\nnone\n" % p for p in held))
        commit(demo)
        done = gauge("handed-off", first, first[:8])
        assert done.returncode == code, done.stdout + done.stderr
        assert code == 0 or '"Lessons"' in done.stderr, done.stderr


def test_roles_writes_a_profile_that_says_where_the_programs_are(demo):
    values(demo, protected_branch="main", required_check=["{python}", "-m", "pytest", "-q"])
    roles(demo)
    text = read(demo, PROFILE)
    assert text.startswith("# Project profile: ") and "{{" not in text
    assert "`{python} -m pytest -q`" in text and "`trunk`" in text and "`main` takes pull requests only" in text
    assert "`journal/tasks/`" in text
    said = [line for line in text.splitlines() if "under `tools/`" in line]
    assert len(said) == 1 and "`.claude/atrio/tools/`" in said[0]
    for path in re.findall(r"`(\.claude/[^`\s]*)`", text):
        assert (demo / path).exists(), path


def test_the_profile_of_a_project_with_no_protected_branch_names_none(demo):
    roles(demo)
    assert "pull request" not in read(demo, PROFILE)


@pytest.mark.parametrize("replace", [False, True])
def test_a_profile_that_is_there_is_never_replaced(demo, replace):
    put(demo, PROFILE, "our own profile\n")
    assert "kept       %s" % PROFILE in roles(demo, replace=replace)
    assert read(demo, PROFILE) == "our own profile\n"


def test_a_front_page_at_the_root_is_the_one_every_page_and_setting_names(demo):
    page = "# Ours\n\nRefreshed: never\n\n## Decisions waiting\n\n## Next for the CEO\n"
    put(demo, "BOARD.md", page)
    roles(demo)
    arm_code, out = arm_it(demo)
    assert arm_code == 0, "\n".join(out)
    assert read(demo, "BOARD.md") == page and not (demo / "journal/BOARD.md").exists()
    for rel in SKILL_PAGES + AGENT_PAGES:
        assert "journal/BOARD.md" not in read(demo, rel), rel
    assert "the CEO's page `BOARD.md`" in read(demo, CTO_PAGE)
    assert "stands on `BOARD.md`" in read(demo, "journal/PROJECT.md")
    config, roleopt = (json.loads(read(demo, rel)) for rel in SETTINGS)
    assert roleopt["roles"]["demo-cto"]["front_page"] == "BOARD.md"
    assert "BOARD.md" in config["write_allowlist"]["demo-cto"] and "journal/BOARD.md" not in config[
        "write_allowlist"]["demo-cto"]
    assert "BOARD.md" in config["paths"]["docs"] and "BOARD.md" in config["main_only"]
    # a later run finds the same page, so nothing differs but the hook lines that arming added
    assert not any(line.startswith("replaced") for line in roles(demo, replace=True))


def test_a_front_page_at_the_root_beside_the_boards_own_changes_nothing(demo):
    put(demo, "BOARD.md", "a page of hardware\n")
    put(demo, "journal/BOARD.md", "the board's\n")
    roles(demo)
    assert "`journal/BOARD.md`" in read(demo, CTO_PAGE)
    assert "BOARD.md" not in json.loads(read(demo, ".claude/atrio.json"))["main_only"]


def test_roles_a_second_time_changes_nothing(demo):
    roles(demo)
    before = tree(demo)
    for replace in (False, True):
        out = roles(demo, replace=replace)
        assert all(line.startswith(("unchanged", "kept")) for line in out), out
        assert tree(demo) == before


def test_roles_takes_pages_with_crlf_endings_as_they_are(demo):
    roles(demo)
    for rel in SKILL_PAGES + AGENT_PAGES:
        (demo / rel).write_bytes((demo / rel).read_bytes().replace(b"\n", b"\r\n"))
    before = tree(demo)
    roles(demo)
    assert tree(demo) == before


@pytest.mark.parametrize("rel", [CTO_PAGE, ".claude/agents/demo-tl-helper.md"])
def test_roles_replaces_no_page_without_replace(demo, rel):
    roles(demo)
    put(demo, rel, read(demo, rel) + "Our own line.\n")
    (demo / SKILL_PAGES[1]).unlink()  # one that is missing is not written either
    before = tree(demo)
    with pytest.raises(ad.Stop, match=re.escape(rel) + ".*nothing was written.*--replace"):
        roles(demo)
    assert tree(demo) == before


def test_roles_never_changes_a_settings_file_and_names_what_it_lacks(demo):
    put(demo, ".claude/atrio.json", '{"paths": {"code": []}}')
    put(demo, ".claude/roleopt.json", '{"roles": {"demo-tl": {}}, "mine": 1}')
    for replace in (False, True):
        out = roles(demo, replace=replace)
        assert read(demo, ".claude/atrio.json") == '{"paths": {"code": []}}'
        assert read(demo, ".claude/roleopt.json") == '{"roles": {"demo-tl": {}}, "mine": 1}'
        lines = {line.split()[1]: line for line in out if line.startswith("kept")}
        assert "integration_branch" in lines[SETTINGS[0]] and "paths.docs" in lines[SETTINGS[0]]
        assert "words" in lines[SETTINGS[1]] and "roles.demo-tl.named" in lines[SETTINGS[1]]
        assert "roles.demo-cto" in lines[SETTINGS[1]]


def test_replace_names_the_settings_that_no_longer_fit_the_values(demo):
    roles(demo)
    values(demo, board="log", integration_branch="next", autocompact=300000)
    config, roleopt = [line for line in roles(demo, replace=True) if line.startswith("kept") and PROFILE not in line]
    assert "origin/next" in read(demo, TL_PAGE) and "trunk" not in read(demo, TL_PAGE)
    assert "lacks" not in config + roleopt
    for key in ("integration_branch", "records.path", "main_only", "sub_agents.demo-worker.no_push_to"):
        assert re.search(r"differs from .*[ ,]%s[,)]" % re.escape(key), config), (key, config)
    for key in ("autocompact", "roles.demo-tl.state_file"):
        assert re.search(r"differs from .*[ ,]%s[,)]" % re.escape(key), roleopt), (key, roleopt)
    assert "spawn_agent_types" not in config and "words" not in roleopt


def test_roles_stops_on_a_settings_file_that_is_no_json_object(demo):
    put(demo, ".claude/roleopt.json", "[1]")
    before = tree(demo)
    with pytest.raises(ad.Stop, match="roleopt.json is not a JSON object"):
        roles(demo)
    assert tree(demo) == before


@pytest.mark.parametrize("broken", [OSError("no space"), KeyboardInterrupt()], ids=["no space", "interrupted"])
def test_roles_that_cannot_write_the_last_file_leaves_every_file_and_folder_as_before(demo, monkeypatch, broken):
    before, real, hits = tree(demo), os.replace, []

    def breaks_off(source, target):
        if str(target).endswith("roleopt.json") and not hits:
            hits.append(target)
            raise broken
        return real(source, target)
    monkeypatch.setattr(os, "replace", breaks_off)
    with pytest.raises(ad.Stop, match="every file was put back"):
        roles(demo)
    assert hits and tree(demo) == before


def test_replace_that_cannot_write_the_last_page_puts_the_old_pages_back(demo, monkeypatch):
    roles(demo)
    for rel in (CTO_PAGE, ".claude/agents/demo-tl-helper.md"):
        put(demo, rel, read(demo, rel).replace("You ", "We "))
    before, real = tree(demo), os.replace

    def refused(source, target):
        if str(target).endswith("demo-tl-helper.md"):
            raise PermissionError(13, "Permission denied", str(target))
        return real(source, target)
    monkeypatch.setattr(os, "replace", refused)
    with pytest.raises(ad.Stop, match="every file was put back"):
        roles(demo, replace=True)
    assert tree(demo) == before


@pytest.mark.parametrize("nl", ["\n", "\r\n"], ids=["lf", "crlf"])
def test_replace_in_an_armed_project_keeps_the_hooks_and_this_project(demo, nl):
    roles(demo)
    code, out = arm_it(demo)
    assert code == 0, "\n".join(out)
    armed = read(demo, TL_PAGE)
    block = armed[armed.index("hooks:\n"):armed.index("---\n# /demo-tl")]
    part = "## This project\n- Our own line, \u00a7 1.\n\n## And one more\nkept too"
    changed = armed[:armed.index("## This project")].replace("You build", "You make") + part
    for rel in SKILL_PAGES + AGENT_PAGES:
        text = changed if rel == TL_PAGE else read(demo, rel)
        (demo / rel).write_bytes(text.replace("\n", nl).encode("utf-8"))
    put(demo, ".claude/atrio.json", read(demo, ".claude/atrio.json").replace('"Plan",', '"Plan", "ours",'))
    settings = [(demo / rel).read_bytes() for rel in SETTINGS + [".claude/settings.json"]]
    out = roles(demo, replace=True)
    after = (demo / TL_PAGE).read_bytes()
    assert after == (armed[:armed.index("## This project")] + part).replace("\n", nl).encode("utf-8")
    assert block.replace("\n", nl).encode("utf-8") in after and after.endswith(part.replace("\n", nl).encode("utf-8"))
    assert [(demo / rel).read_bytes() for rel in SETTINGS + [".claude/settings.json"]] == settings
    assert [line.split()[1] for line in out if line.startswith("replaced")] == [TL_PAGE]
    done = check_after(demo)
    assert done.returncode == 0, done.stdout + done.stderr


def test_replace_keeps_a_byte_order_mark_and_renews_an_agent_whole(demo):
    roles(demo)
    agent = ".claude/agents/demo-worker.md"
    (demo / agent).write_bytes(b"\xef\xbb\xbf" + read(demo, agent).replace("model-w", "old").encode("utf-8"))
    roles(demo, replace=True)
    assert (demo / agent).read_bytes().startswith(b"\xef\xbb\xbf---\n")
    assert "model: model-w\n" in read(demo, agent)


@pytest.mark.parametrize("old, why", [
    ("---\nname: demo-cto\n---\nOur own words.\n", "This project"),
    ("---\nname: demo-cto\nhooks:\n  x: 1\n## This project\n", "frontmatter"),
])
def test_replace_stops_on_a_role_page_it_cannot_keep_the_words_of(demo, old, why):
    roles(demo)
    put(demo, CTO_PAGE, old)
    put(demo, ".claude/agents/demo-worker.md", "ours\n")
    before = tree(demo)
    with pytest.raises(ad.Stop, match=why + ".*nothing was written"):
        roles(demo, replace=True)
    assert tree(demo) == before


def test_roles_wants_the_copy_first(demo):
    (demo / COPY / "atrio_meeting.py").unlink()
    before = tree(demo)
    with pytest.raises(ad.Stop, match="atrio_meeting.py is not there.*run `copy` first"):
        roles(demo)
    assert tree(demo) == before


@pytest.mark.parametrize("rule", [".claude/agents/", ".claude/atrio/roles.json", PROFILE, ".claude/roleopt.json"])
def test_roles_refuses_a_file_git_ignores(demo, rule):
    put(demo, ".gitignore", rule + "\n")
    before = tree(demo)
    with pytest.raises(ad.Stop, match="git ignores"):
        roles(demo)
    assert tree(demo) == before


MODEL = VALUES["models"]
BAD_VALUES = [
    ({"name": "Demo"}, "name"), ({"name": "a b"}, "name"), ({"name": "../x"}, "name"), ({"name": 7}, "name"),
    ({"title": ""}, "title"), ({"title": "two\nlines"}, "title"), ({"title": "{{name}}"}, "title"),
    ({"title": "caf\u00e9"}, "U\\+00E9"),
    ({"board": "../out"}, "board must"), ({"board": "a/*"}, "board must"), ({"board": None}, "board must"),
    ({"board": ""}, "board must"),
    ({"board": ".claude/board"}, "docs-class"),
    ({"integration_branch": "a..b"}, "integration_branch"), ({"integration_branch": "issue/x"}, "integration_branch"),
    ({"protected_branch": "a..b"}, "protected_branch must"), ({"protected_branch": None}, "protected_branch must"),
    ({"protected_branch": "issue/x"}, "protected_branch must"), ({"protected_branch": "Issue/x"}, "protected_branch must"),
    ({"protected_branch": "origin/main"}, "protected_branch must"),
    ({"protected_branch": "refs/heads/main"}, "protected_branch must"),
    ({"protected_branch": "trunk"}, "both trunk"), ({"protected_branch": "Trunk"}, "both trunk"),
    ({"required_check": []}, "required_check"), ({"required_check": "pytest"}, "required_check"),
    ({"autocompact": "400000"}, "autocompact"), ({"autocompact": True}, "autocompact"),
    ({"autocompact": 0}, "autocompact"),
    ({"models": {"worker": "m", "reviewer": "m"}}, "models"), ({"models": dict(MODEL, helper="m\nx: 1")}, "models"),
    ({"paths": {"tests": []}}, "paths"), ({"paths": {"code": "src/**"}}, "paths.code"),
    ({"paths": {"code": ["src\\x"]}}, "paths.code"), ({"risky": "src/**"}, "risky"),
    ({"this_project": {"qa": []}}, "this_project"), ({"this_project": {"tl": "a line"}}, "this_project"),
    ({"this_project": {"tl": ["caf\u00e9"]}}, "U\\+00E9"), ({"extra": 1}, "unknown key extra"),
]


@pytest.mark.parametrize("change, why", BAD_VALUES)
def test_roles_stops_on_a_malformed_value_before_anything_is_written(demo, change, why):
    values(demo, **change)
    before = tree(demo)
    with pytest.raises(ad.Stop, match=why):
        roles(demo)
    assert tree(demo) == before


@pytest.mark.parametrize("key", ad.VALUE_KEYS)
def test_roles_stops_on_a_missing_value(demo, key):
    put(demo, ".claude/atrio/roles.json", json.dumps({k: v for k, v in VALUES.items() if k != key}))
    before = tree(demo)
    with pytest.raises(ad.Stop, match="missing key " + key):
        roles(demo)
    assert tree(demo) == before


@pytest.mark.parametrize("text, why", [("{", "not valid JSON"), ("[]", "not a JSON object"), (None, "is not there")])
def test_roles_stops_without_a_readable_values_file(demo, text, why):
    if text is None:
        (demo / ".claude/atrio/roles.json").unlink()
    else:
        put(demo, ".claude/atrio/roles.json", text)
    before = tree(demo)
    with pytest.raises(ad.Stop, match=why):
        roles(demo)
    assert tree(demo) == before


def a_folder_for_a_settings_file(root, _skill):
    (root / ".claude/roleopt.json").mkdir()


def a_page_that_is_not_utf8(root, _skill):
    (root / TL_PAGE).write_bytes((root / TL_PAGE).read_bytes() + b"- \xff\n")


def a_raw_sign_in_the_values(root, _skill):
    put(root, ".claude/atrio/roles.json", json.dumps(dict(VALUES, required_check=["caf\u00e9"]), ensure_ascii=False))


def an_unknown_gap(_root, skill):
    with open(skill / "templates/roles/worker.md", "ab") as handle:
        handle.write(b"{{nobody}}\n")


def a_missing_template(_root, skill):
    (skill / "templates/roles/worker.md").unlink()


def an_escaped_sign_in_the_check(root, _skill):
    """The file of the values is plain ASCII, and no role page holds the test command: only the profile does."""
    put(root, ".claude/atrio/roles.json", json.dumps(dict(VALUES, required_check=["caf\u00e9"])))


def a_missing_profile_template(_root, skill):
    (skill / "templates/profile.md").unlink()


@pytest.mark.parametrize("written, fault, why", [
    (False, a_folder_for_a_settings_file, "roleopt.json could not be read"),
    (True, a_page_that_is_not_utf8, "demo-tl/SKILL.md is not UTF-8"),
    (False, a_raw_sign_in_the_values, "roles.json would hold the character U\\+00E9"),
    (False, an_unknown_gap, "unknown gap {{nobody}}"),
    (False, a_missing_template, "lacks templates/roles/worker.md"),
    (False, an_escaped_sign_in_the_check, "PROFILE.md would hold the character U\\+00E9"),
    (False, a_missing_profile_template, "lacks templates/profile.md"),
])
def test_roles_stops_on_what_it_cannot_read_or_fill(demo, tmp_path, written, fault, why):
    """The harmless neighbour of each is a run above that writes, or renews, every page."""
    skill = tmp_path / "skill"
    shutil.copytree(HERE, skill, ignore=shutil.ignore_patterns("test_*", "__pycache__"))
    if written:
        roles(demo)
    fault(demo, skill)
    before = tree(demo)
    with pytest.raises(ad.Stop, match=why):
        roles(demo, replace=True, skill=str(skill))
    assert tree(demo) == before


def test_roles_takes_empty_lists_and_a_crlf_values_file(demo):
    values(demo, paths={}, risky=[], this_project={})
    path = demo / ".claude/atrio/roles.json"
    path.write_bytes(b"\xef\xbb\xbf" + path.read_bytes().replace(b"\n", b"\r\n"))
    roles(demo)
    assert json.loads(read(demo, ".claude/atrio.json"))["risky"] == []


def test_the_filled_pages_hold_only_what_the_merge_tool_takes(demo):
    roles(demo)
    merge = ad._unit("merge")
    allowed = merge.allowed_text({})
    for rel in SKILL_PAGES + AGENT_PAGES + SETTINGS + [PROFILE]:
        assert merge.disallowed_characters(read(demo, rel), allowed) == [], rel


@pytest.mark.parametrize("how, ref, gauge", [
    ("release v9.4", "v9.4", "~/.claude/skills/compaction-roleopt/roleopt_gauge.py"),
    ("release None", "main", "~/.claude/skills/compaction-roleopt/roleopt_gauge.py"),
    ("plugin 9.3", "v9.3", "~/.claude/atrio/gauge/roleopt_gauge.py"),
    ("checkout", "main", "~/.claude/skills/compaction-roleopt/roleopt_gauge.py"),
    ("unknown", "main", "~/.claude/skills/compaction-roleopt/roleopt_gauge.py"),
])
def test_a_page_names_the_merge_tools_page_and_the_gauge_by_how_the_skill_was_installed(monkeypatch, how, ref, gauge):
    monkeypatch.setattr(ad, "origin", lambda _skill: (how, None))
    monkeypatch.setattr(ad, "installed_version", lambda _skill: "9.3")
    gaps = ad.role_gaps(VALUES)
    assert gaps["merge_tool_page"] == "https://github.com/ori-atary/atrio/blob/%s/docs/merge-tool.md" % ref
    assert gaps["gauge"] == gauge


def test_the_roles_command_stops_with_a_line(demo, capsys):
    assert ad.main(["roles", "--project", str(demo)]) == 0
    put(demo, CTO_PAGE, "ours\n")
    assert ad.main(["roles", "--project", str(demo)]) == 1
    assert capsys.readouterr().out.rstrip("\n").splitlines()[-1].startswith("STOP  these pages are there and differ")


# ------------------------------------------------------------------------------ the list of files on the page

def listed(page):
    """The paths of the page's block of files, `{a,b}` written out, `<name>` and `<board>` as the made-up project's."""
    text = page.read_text(encoding="utf-8").replace("\r\n", "\n")
    block = re.search(r"```text\n((?:\s*\.claude/atrio/tools/.*?))\n\s*```", text, re.S).group(1)
    out = []
    for line in block.split():
        paths = [line.replace("<name>", "demo").replace("<board>", "journal")]
        while any("{" in p for p in paths):
            paths = [head + one + tail for p in paths
                     for head, many, tail in [re.match(r"([^{]*)\{([^}]*)\}(.*)", p).groups() if "{" in p
                                              else (p, "", "")]
                     for one in many.split(",")]
        out += paths
    return out


@pytest.mark.real_checkout
@pytest.mark.parametrize("page", [HERE / "SKILL.md", HERE.parent.parent / "docs" / "adopting.md"],
                         ids=["the page of /atrio", "adopting.md"])
def test_the_list_of_files_is_what_the_programs_write(tmp_path, monkeypatch, page):
    """The programs run as `/atrio` calls them, and git is asked what is new or changed."""
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    root = tmp_path / "demo"
    root.mkdir()
    atrio_paths.run_git(["init", "-q", "-b", "trunk"], cwd=str(root), check=True, capture_output=True)
    put(root, "README.md", "demo\n")
    commit(root)
    # the two things the window writes itself before the programs run
    put(root, ".gitignore", ".claude/settings.local.json\n")
    ad.copy(str(root), out=quiet)
    values(root)
    roles(root)
    code, out = arm_it(root)
    assert code == 0, "\n".join(out)
    status = atrio_paths.run_git(["status", "--porcelain", "--ignored", "--untracked-files=all"], cwd=str(root),
                                 check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    found = {line[3:] for line in status.stdout.decode("utf-8").splitlines()}
    wanted = set(listed(page))
    record = ".claude/atrio_record_<date>.md"  # the window's own, written at the end
    assert record in wanted
    assert found == wanted - {record}



# ------------------------------------------------------------------------------------------- where a project stands

OWN_PAGE = "# Lead\nOur own words.\n"
OLD_PAGE = "# Lead\nYour rules: `skills/atrio/STANDARD.md` \u00a70 and \u00a73.\n"


@pytest.fixture
def bare(tmp_path):
    root = tmp_path / "stand"
    root.mkdir()
    atrio_paths.run_git(["init", "-q", "-b", "trunk"], cwd=str(root), check=True, capture_output=True)
    return root


def skill_pages(root, pages):
    for name, text in pages.items():
        put(root, ".claude/skills/%s/SKILL.md" % name, text)


def first_lines(root, skill=HERE):
    """(the kind, the machine, the first answer): the answer comes first, then a blank line, then the two others."""
    out = []
    ad.drift(str(root), skill=str(skill), out=out.append)
    at = out.index("")
    return out[at + 1], out[at + 2], " ".join(out[:at])


def edit(root, rel, old, new):
    text = read(root, rel)
    assert old in text, (rel, old)
    put(root, rel, text.replace(old, new, 1))


def machine_with(tmp_path, version=None, change=None):
    """This machine with another release: a copy of the skill, its number or one of its files changed."""
    skill = tmp_path / "machine" / "skills" / "atrio"
    shutil.copytree(HERE, skill, ignore=shutil.ignore_patterns("test_*", "__pycache__"))
    if version:
        put(skill, "RELEASE.md", re.sub(r"(?m)^version:.*$", "version: " + version, read(skill, "RELEASE.md")))
    if change:
        put(skill, change, read(skill, change) + "\n# a later line\n")
    return str(skill)


@pytest.mark.parametrize("version, change, said", [
    (None, None, "same"), ("99.1", None, "older"), ("0.9", None, "newer"),
    (None, "tools/atrio_log.py", "other files"), (None, "STANDARD.md", "other files"),  # the number does not say it
    ("soon", None, "machine"),
    ("0.9", "tools/atrio_log.py", "newer")])
def test_how_new_a_projects_atrio_is_beside_this_machines(bare, tmp_path, version, change, said):
    ad.copy(str(bare), out=quiet)
    before = read(bare, ".claude/atrio/tools/upstream.json")
    assert ad.how_new(str(bare), machine_with(tmp_path, version, change)) == said
    assert read(bare, ".claude/atrio/tools/upstream.json") == before


def test_a_standard_of_the_projects_own_is_as_new_as_the_release_it_was_made_from(bare, tmp_path):
    ad.copy(str(bare), out=quiet)
    put(bare, ".claude/atrio/STANDARD.md", read(bare, ".claude/atrio/STANDARD.md") + "\nA rule of ours.\n")
    ad.keep(str(bare), out=quiet)
    assert ad.how_new(str(bare)) == "same"
    assert ad.how_new(str(bare), machine_with(tmp_path, change="STANDARD.md")) == "other files"


@pytest.mark.parametrize("version", ["soon", None])
def test_how_new_is_not_guessed_where_a_record_does_not_say_it(bare, version):
    ad.copy(str(bare), out=quiet)
    record = json.loads(read(bare, ".claude/atrio/tools/upstream.json"))
    put(bare, ".claude/atrio/tools/upstream.json", json.dumps(dict(record, version=version)))
    assert ad.how_new(str(bare)) is None
    (bare / ".claude/atrio/tools/upstream.json").unlink()
    assert ad.how_new(str(bare)) is None


def test_a_project_set_up_by_this_command_is_on_2_10(demo):
    roles(demo)
    ad.board(str(demo), out=quiet)
    project_line, machine_line, told = first_lines(demo)
    assert project_line == "this project: on 2.10 (3 role pages)"
    assert machine_line.startswith("this machine: ATRIO's words 2.10 (")
    assert told.startswith("ATRIO is set up here, and it is as new as the one on this machine")


FOUR_MARKS = [
    (lambda r: edit(r, ".claude/roleopt.json", '"words": "2.10"', '"words": "2.9"'), '"words": "2.10"',
     "the setting that hands a full window over"),
    (lambda r: (r / STANDARD).unlink(), "missing: .claude/atrio/STANDARD.md", "its rules"),
    (lambda r: (r / ".claude/atrio/roles.json").unlink(), "missing: .claude/atrio/roles.json", "the answers from its setup"),
    (lambda r: edit(r, TL_PAGE, "## This project", "## Ours"), 'the part "This project" in ' + TL_PAGE,
     "the pages of its roles"),
    (lambda r: put(r, ".claude/roleopt.json", "{"), "damaged: .claude/roleopt.json",
     "the setting that hands a full window over"),
    (lambda r: put(r, ".claude/atrio/roles.json", "{}"), "damaged: .claude/atrio/roles.json", "the answers from its setup"),
    (lambda r: put(r, ".claude/atrio.json", "[]"), "damaged: .claude/atrio.json",
     "the setting for merges and the guard"),
    (lambda r: (r / TL_PAGE).write_bytes(b"\xff\xfe"), "damaged: " + TL_PAGE, "the pages of its roles"),
]


@pytest.mark.parametrize("harm, named, piece", FOUR_MARKS)
def test_a_mark_missing_or_damaged_makes_a_mix_and_is_named(demo, harm, named, piece):
    roles(demo)
    ad.board(str(demo), out=quiet)
    harm(demo)
    project_line, _machine, told = first_lines(demo)
    assert project_line.startswith("this project: a mix (") and named in project_line, project_line
    assert told.startswith("ATRIO is set up here, but a piece of it is missing or damaged: %s. " % piece), told


@pytest.mark.parametrize("pages, kind, told", [
    ({"p-cto": OLD_PAGE, "p-architect": OLD_PAGE, "p-tl": OLD_PAGE},
     "on old ATRIO words (3 role pages; each names ATRIO's standard)", "An old ATRIO, from before release 2.10, is set up here. Its roles read ATRIO's rules from this machine, and today's rules do not fit them."),
    ({"p-cto": OWN_PAGE, "p-architect": OWN_PAGE, "p-team-lead": OWN_PAGE},
     "with roles of its own (3 role pages; none names ATRIO's standard)", "This project has a team of its own: p-architect, p-cto and p-team-lead."),
    ({"orchestrator": OWN_PAGE, "p-architect": OLD_PAGE, "p-tl": OWN_PAGE},
     "a mix (3 role pages; 1 of them names ATRIO's standard)", "Something of an old ATRIO is here, and something of the project's own: p-architect works by ATRIO's rules, read from this machine, and today's rules do not fit an old team; orchestrator and p-tl work by other rules."),
    ({"reviewer": OWN_PAGE}, "without a trio (no role page and no .claude/atrio.json)", "There is no ATRIO here, and I found no team by the usual names, but there are ways of working: 1 skill (reviewer)."),
])
def test_the_role_pages_that_name_the_standard_decide_the_kind(bare, pages, kind, told):
    skill_pages(bare, pages)
    project_line, _machine, last = first_lines(bare)
    assert project_line == "this project: " + kind
    assert last.startswith(told), last


INNER = re.compile(r"\b(kind|mix|drift|a trio|the trio|T-\d+)\b|\.(md|json|py)\b|[/`]")


def test_no_first_answer_holds_an_inner_word():
    """Whoever reads it has never seen the program."""
    said = list(ad.FIRST.values()) + list(ad.PIECES.values())
    assert len(ad.FIRST) >= 10 and not [text for text in said if INNER.search(text)]
    assert INNER.search("this project: a mix") and INNER.search("see T-35") and INNER.search("roles.json")


@pytest.mark.parametrize("version, said", [
    ("99.1", "older than the one on this machine: release %s here, the newer release 99.1 on this machine. Shall I show you what an update"),
    ("0.9", "newer than the one on this machine: release %s here, the older release 0.9 on this machine. It probably came from another")])
def test_the_first_answer_says_which_of_the_two_is_newer(demo, tmp_path, version, said):
    roles(demo)
    told = first_lines(demo, machine_with(tmp_path, version))[2]
    assert said % ad.installed_version() in told, told


def test_the_same_number_with_other_files_is_not_said_to_be_as_new(demo, tmp_path):
    roles(demo)
    ad.board(str(demo), out=quiet)
    told = first_lines(demo, machine_with(tmp_path, change="tools/atrio_log.py"))[2]
    assert "with the same number" in told and "some of ATRIO's own files are not the same" in told and "as new as" not in told


@pytest.mark.parametrize("gone, named", [
    (".claude/atrio/tools/atrio_log.py", "its programs"), (".claude/atrio/tools/upstream.json", "its programs"),
    (".claude/atrio/STANDARD.md", "its rules"), (".claude/atrio/roles.json", "the answers from its setup"),
    (TL_PAGE, "the pages of its roles"), (".claude/agents/demo-worker.md", "the pages of its roles"),
    (".claude/atrio.json", "the setting for merges and the guard"), ("journal/PROJECT.md", "its board"), ("journal/state/tl.md", "its board")])
def test_a_missing_piece_is_named_by_what_it_is_for(demo, gone, named):
    roles(demo)
    ad.board(str(demo), out=quiet)
    (demo / gone).unlink()
    told = first_lines(demo)[2]
    assert told.startswith("ATRIO is set up here, but a piece of it is missing or damaged: %s." % named), told


def test_a_page_that_an_older_project_lacks_comes_with_the_update_and_is_not_missing(demo, tmp_path):
    roles(demo)
    (demo / ".claude/agents/demo-worker.md").unlink()
    assert "older than the one on this machine" in first_lines(demo, machine_with(tmp_path, "99.1"))[2]


def test_the_projects_front_page_at_its_root_and_a_board_on_another_branch_are_no_missing_piece(demo):
    roles(demo)
    ad.board(str(demo), out=quiet)
    os.replace(demo / "journal" / "BOARD.md", demo / "BOARD.md")
    assert ad.missing_pieces(str(demo)) == []
    shutil.rmtree(demo / "journal")
    assert ad.missing_pieces(str(demo)) == ["board"]
    config = json.loads(read(demo, ".claude/atrio.json"))
    put(demo, ".claude/atrio.json", json.dumps(dict(config, records={"branch": "records", "path": "journal"})))
    assert ad.missing_pieces(str(demo)) == []


def whole(root):
    roles(root)
    ad.board(str(root), out=quiet)
    return root


def test_a_changed_program_and_a_record_that_says_nothing_are_damaged_programs(demo):
    whole(demo)
    told = "missing or damaged: its programs."
    record = json.loads(read(demo, RECORD_FILE))
    for harmed in (dict(record, version="soon"), dict(record, own={"merge.py": "x"})):
        put(demo, RECORD_FILE, json.dumps(harmed))
        assert told in first_lines(demo)[2]
    put(demo, RECORD_FILE, json.dumps(record))
    assert "as new as" in first_lines(demo)[2]
    put(demo, COPY + "/merge.py", read(demo, COPY + "/merge.py") + "# changed\n")
    assert told in first_lines(demo)[2]


@pytest.mark.parametrize("rel, text", [
    (".claude/skills/data-architect/SKILL.md", OWN_PAGE), (".claude/commands/release-orchestrator.md", OWN_PAGE)])
def test_a_page_of_the_projects_own_with_a_roles_name_is_no_damage(demo, rel, text):
    whole(demo)
    put(demo, rel, text)
    assert "as new as the one on this machine" in first_lines(demo)[2]


def test_a_machine_that_does_not_name_its_release_is_not_held_against_the_project(demo, tmp_path):
    whole(demo)
    told = first_lines(demo, machine_with(tmp_path, "soon"))[2]
    assert "that one does not say which release it is" in told and "damaged" not in told


def test_a_file_that_the_machines_own_skill_lacks_says_nothing_of_the_project(demo, tmp_path):
    whole(demo)
    skill = machine_with(tmp_path)
    os.remove(os.path.join(skill, "tools", "atrio_log.py"))
    assert ad.how_new(str(demo), skill) == "same"


def test_a_guard_that_only_some_places_start_is_a_missing_piece_and_one_that_was_never_armed_is_none(demo):
    whole(demo)
    assert ad.missing_pieces(str(demo)) == []
    assert arm_it(demo)[0] == 0 and ad.missing_pieces(str(demo)) == []
    settings = read(demo, ".claude/settings.json")
    (demo / ".claude/settings.json").unlink()
    assert ad.missing_pieces(str(demo)) == ["guard"]
    put(demo, ".claude/settings.json", settings)
    (demo / ".claude/atrio/PROFILE.md").unlink()
    assert ad.missing_pieces(str(demo)) == ["profile"]


@pytest.mark.parametrize("harm, what", [
    (lambda r: put(r, ".claude/roleopt.json", "{"), "a page or a setting in it can't be read"),
    (lambda r: put(r, ".claude/atrio.json", "[]"), "a page or a setting in it can't be read"),
    (lambda r: (r / ".claude/skills/p-tl/SKILL.md").write_bytes(b"\xff\xfe"), "a page or a setting in it can't be read"),
    (lambda r: put(r, ".claude/skills/p-tl/SKILL.md", OWN_PAGE + "\n## This project\nOurs.\n"),
     "some signs of ATRIO are here, and others are missing")])
def test_a_team_of_its_own_with_one_thing_to_put_right_is_not_called_an_old_atrio(bare, harm, what):
    skill_pages(bare, {"p-cto": OWN_PAGE, "p-tl": OWN_PAGE})
    harm(bare)
    told = first_lines(bare)[2]
    assert told.startswith("I can't say yet how this project stands: %s." % what), told


@pytest.mark.parametrize("names, told", [
    (("shop-lead", "shop-planner"), "There is no ATRIO here, and I found no team by the usual names"),
    (("p-cto", "p-architect", "p-tl"), "I can't say yet how this project stands: some signs of ATRIO are here")])
def test_the_gauges_own_setting_does_not_say_that_atrio_is_set_up(bare, names, told):
    """/compaction-roleopt writes it in any project with roles."""
    skill_pages(bare, {name: OWN_PAGE for name in names})
    put(bare, ".claude/roleopt.json", json.dumps({"words": "2.10", "roles": {name: {} for name in names}}))
    assert first_lines(bare)[2].startswith(told)


def test_ways_of_working_are_found_in_every_folder_and_a_handover_page_is_none(bare):
    for rel in ("claude.md", "src/CLAUDE.md", "lib/CLAUDE.md", "src/AGENTS.md", ".claude/rules/style.md",
                ".claude/commands/a/ship.md", ".claude/commands/b/ship.md"):
        put(bare, rel, "Text.\n")
    assert "2 commands (ship), 1 rule (style), 4 pages of instructions" in first_lines(bare)[2]
    skill_pages(bare, {"p-tl": OWN_PAGE, "p-tl-oldtonew": OWN_PAGE})
    assert "skill" not in ad.ways_of_working(str(bare))


def test_ways_of_working_are_counted_and_named_and_no_line_of_them_is_shown(bare):
    for rel in ("CLAUDE.md", ".claude/agents/scout.md", ".claude/commands/ship.md", ".github/workflows/tests.yml",
                ".claude/skills/a/SKILL.md", ".claude/skills/b/SKILL.md", ".claude/skills/c/SKILL.md",
                ".claude/skills/d/SKILL.md"):
        put(bare, rel, SECRET + "\n")
    told = first_lines(bare)[2]
    assert "4 skills (a, b, c and more), 1 command (ship), 1 agent (scout), 1 page of instructions, 1 check at GitHub (tests)" in told
    assert "None of these is taken away or replaced" in told and not any(piece in told for piece in PIECES)


def test_own_lists_the_ways_of_working_by_their_place_and_shows_no_line(bare):
    rels = ("CLAUDE.md", ".github/workflows/tests.yml", ".claude/skills/shop-lead/SKILL.md")
    for rel in rels + (".claude/skills/shop-tl/SKILL.md", ".claude/agents/scout.md"):
        put(bare, rel, "token: %s\n" % SECRET)
    before = {rel: read(bare, rel) for rel in rels}
    text = own(bare)
    ways = part(text, "ways of working")
    assert all(rel in ways for rel in rels), ways
    assert "shop-tl" not in ways and "scout" not in ways  # a role page and an agent stand under the pages
    assert not any(piece in text for piece in PIECES) and {rel: read(bare, rel) for rel in rels} == before


def test_own_says_where_no_way_of_working_was_found(bare):
    assert "none" in part(own(bare), "ways of working")


def test_roles_as_commands_are_role_pages_too(bare):
    put(bare, ".claude/commands/cto.md", OWN_PAGE)
    put(bare, ".claude/commands/team/p-tl.md", OWN_PAGE)
    assert first_lines(bare)[0] == "this project: with roles of its own (2 role pages; none names ATRIO's standard)"


def test_a_config_with_no_role_page_is_a_mix(bare):
    put(bare, ".claude/atrio.json", "{}")
    assert first_lines(bare)[0].startswith("this project: a mix (missing: a role page")


def test_a_set_up_that_broke_off_before_the_roles_is_of_the_kind_that_is_set_up(demo):
    assert first_lines(demo)[0] == "this project: without a trio (no role page and no .claude/atrio.json)"
    told = first_lines(demo)[2]
    assert told.startswith("ATRIO is set up here, but a piece of it is missing or damaged: the pages of its roles, "), told


def test_atrios_own_repository_is_a_mix_and_is_told_why(bare):
    skill_pages(bare, {"p-cto": OLD_PAGE})
    put(bare, "skills/atrio/STANDARD.md", "rules\n")
    assert first_lines(bare)[0].startswith("this project: a mix (this is ATRIO's own repository")


def test_the_machines_words_come_from_the_standards_first_line_not_the_release_number(bare, tmp_path):
    skill = release(tmp_path, "2.10", b"")
    (skill / "STANDARD.md").write_bytes(b"# The ATRIO standard (v2.8, in force)\n")
    assert first_lines(bare, skill)[1].startswith("this machine: ATRIO's words 2.8 (")


def test_drift_says_the_kind_before_it_fails_for_a_missing_copy_and_keeps_its_exit_code(bare, capsys):
    skill_pages(bare, {"p-cto": OWN_PAGE})
    before = snapshot(bare)
    assert ad.main(["drift", "--project", str(bare)]) == 1
    lines = capsys.readouterr().out.splitlines()
    assert lines[1] == "" and lines[2].startswith("this project: ") and lines[3].startswith("this machine: ")
    assert lines[4:] == ["FAIL  .claude/atrio/tools/upstream.json: absent or unreadable"]
    assert snapshot(bare) == before
    ad.copy(str(bare), out=quiet)
    assert ad.main(["drift", "--project", str(bare)]) == 0
    assert capsys.readouterr().out.splitlines()[-len(ad.UNIT) - 3].startswith("recorded: version ")


# ------------------------------------------------------------------------------------------- what is the project's own

SECRET = "kZ9qPw+Vm7aa/Tn4QsX=="  # the signs a real key holds: a slash, a plus, an equals sign
PIECES = ("kZ9qPw", "Vm7aa", "Tn4QsX")  # a program that cuts at a sign would show one of them alone
GUARD_COMMAND = '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/.claude/atrio/tools/atrio_guard.py" session || exit 2'
GAUGE_COMMAND = ('p="/opt/py/python"; [ -x "$p" ] || { echo "roleopt: interpreter $p not found" >&2; exit 1; }; '
                 '"$p" -I "/opt/claude/skills/compaction-roleopt/roleopt_gauge.py" prompt || exit 1')
GAUGE_HOLD = GAUGE_COMMAND.replace("prompt || exit 1",
                                   "pre-compact --may-hold; c=$?; [ $c -eq 75 ] && exit 2; [ $c -eq 0 ] || exit 1")


def hooks(*entries):
    """A settings file's `hooks`, from (event, matcher or None, command)."""
    out = {}
    for event, matcher, command in entries:
        group = {"hooks": [{"type": "command", "command": command}]}
        out.setdefault(event, []).append(group if matcher is None else dict(group, matcher=matcher))
    return out


def own(root, skill=HERE):
    out = []
    ad.own(str(root), skill=str(skill), out=out.append)
    return "\n".join(out)


def part(text, title):
    """The lines of one of the three lists."""
    return text.split("== %s\n" % title, 1)[1].split("\n== ", 1)[0]


def page_of(text, rel):
    """The lines that the list of pages holds for one page."""
    found = re.search(r"^%s: .*\n((?:  .*\n?)*)" % re.escape(rel), part(text, "pages") + "\n", re.M)
    assert found, text
    return found.group(0)


def in_the_way(text):
    return part(text, "what stands in the way of a move")


@pytest.fixture
def theirs(bare):
    """A project with roles of its own, committed, and nothing in the way of a move."""
    skill_pages(bare, {"p-cto": OWN_PAGE, "p-tl": "---\nname: p-tl\n---\n# Lead\n\n## Ways of work\nOurs.\n"})
    put(bare, ".claude/agents/helper.md", "# Helper\nSee \u00a72 \u2192 here\u2026\n")
    put(bare, ".claude/commands/ship.md", "Ship it.\n")
    put(bare, "src/notes.py", "# a dash \u2014 outside .claude/ stops no merge\n")
    commit(bare)
    return bare


def test_own_lists_each_page_with_its_size_and_what_git_holds(theirs):
    put(theirs, ".gitignore", ".claude/commands/\n")
    atrio_paths.run_git(["rm", "-q", "--cached", ".claude/commands/ship.md"], cwd=str(theirs), check=True)
    put(theirs, ".claude/agents/new.md", "New.\n")
    text = own(theirs)
    assert ".claude/skills/p-tl/SKILL.md: 7 lines, held by git" in text
    assert ".claude/agents/helper.md: 2 lines, held by git" in text
    assert ".claude/commands/ship.md: 1 line, ignored by git" in text
    assert ".claude/agents/new.md: 1 line, not committed" in text


def test_own_on_2_10_shows_what_differs_from_atrios_text_above_and_below_this_project(demo):
    roles(demo)
    commit(demo)
    worker = ".claude/agents/demo-worker.md"
    clean = own(demo)
    assert page_of(clean, CTO_PAGE).count("  ATRIO's text, nothing added") == 1
    assert "  ATRIO's text, nothing added" in page_of(clean, worker)
    # the values' own lines are the project's, not ATRIO's
    at = read(demo, TL_PAGE).splitlines().index("- The demo's tests need no network.") + 1
    assert page_of(clean, TL_PAGE).splitlines()[1:] == ['  under "This project", beyond ATRIO\'s text: line %d' % at]
    above = next(line for line in read(demo, TL_PAGE).splitlines() if line.startswith("You build"))
    edit(demo, TL_PAGE, above, above.replace("You build", "You make"))
    put(demo, TL_PAGE, read(demo, TL_PAGE) + "- Ask before a release.\n")
    put(demo, worker, read(demo, worker) + "Our worker rule.\n")
    lines, text = read(demo, TL_PAGE).splitlines(), own(demo)
    assert page_of(text, TL_PAGE).splitlines()[1:] == [
        "  not ATRIO's text: line %d" % (lines.index(above.replace("You build", "You make")) + 1),
        '  under "This project", beyond ATRIO\'s text: lines %d to %d' % (at, len(lines)),
        "  of ATRIO's text 1 line is not here"]
    assert page_of(text, worker).splitlines()[1:] == [
        "  not ATRIO's text: line %d" % len(read(demo, worker).splitlines())]


def test_the_hooks_that_arming_wrote_are_no_difference_of_a_page(demo):
    """The hooks are written by the same functions as `arm` uses, without its run of the check: that run starts the
    guard under time limits, and this test has no use for it. Arming as a whole is tried elsewhere."""
    roles(demo)
    check, rel = ad._unit("atrio_check"), COPY + "atrio_guard.py"
    changes = [ad.settings_with_hooks(str(demo), {"PreToolUse": [check.settings_entry(rel)]})[:2]]
    changes += [ad.role_with_hooks(str(demo), "demo-" + seat, check.role_hooks(rel, "demo-" + seat)) for seat in SEATS]
    ad.write_all(changes)
    text = own(demo)
    assert "  ATRIO's text, nothing added" in page_of(text, CTO_PAGE)
    found = part(text, "settings")
    assert ".claude/settings.json, PreToolUse, group 1, hook 1, matcher *: the guard's" in found
    assert "not ATRIO's" not in found and text.count("  the word `hooks:` stands on lines 7, 10\n") == 3
    assert "3. " not in in_the_way(text)


def test_own_shows_what_the_settings_of_atrio_hold_beyond_atrios(demo):
    roles(demo)
    clean = part(own(demo), "settings")
    assert ".claude/atrio.json: nothing beyond ATRIO's" in clean
    assert ".claude/roleopt.json: nothing beyond ATRIO's" in clean
    config = json.loads(read(demo, ".claude/atrio.json"))
    config["write_allowlist"]["demo-tl"].append("notes/**")
    config["our_key"] = 7
    config["integration_branch"] = "other"
    put(demo, ".claude/atrio.json", json.dumps(config))
    text = part(own(demo), "settings")
    assert "  write_allowlist.demo-tl: 1 more\n" in text
    assert "  our_key\n" in text and "  integration_branch: another value\n" in text and "notes" not in text


def test_own_without_a_values_file_names_every_entry_and_says_why(theirs):
    put(theirs, ".claude/atrio.json", json.dumps({"our_key": [1], "integration_branch": "main"}))
    text = part(own(theirs), "settings")
    assert "no values file to compare with, so every entry is named:\n" not in text
    assert "no values file to compare with, so every entry is named\n  our_key\n  integration_branch\n" in text


# forms of a command from which a program that looks for the program's name has shown, or could show, a part of a secret
COMMANDS = [
    'curl -H "Authorization: Bearer %s" https://x.invalid' % SECRET, "TOKEN=%s OTHER='a b' notify" % SECRET,
    'echo "%s' % SECRET, "$env:API_KEY='%s'; ./notify.ps1" % SECRET, "'$a/%s' | ./send.ps1" % PIECES[2],
    '"C:\\a\\%s" --quiet' % PIECES[2], "A= /a/%s run" % PIECES[2], SECRET, "%s run" % PIECES[0], 5, None,
]


def test_no_word_of_a_hook_that_is_not_atrios_is_shown(theirs):
    put(theirs, ".claude/settings.json", json.dumps({"hooks": hooks(*[("Stop", None, one) for one in COMMANDS])}))
    found = part(own(theirs), "settings")
    assert [line for line in found.splitlines() if re.match(r"  \d+\. ", line)] == [
        "  %d. .claude/settings.json, Stop, group %d, hook 1: not ATRIO's, read it there" % (n, n)
        for n in range(1, len(COMMANDS) + 1)]


def test_no_value_of_a_setting_is_shown_wherever_it_stands(theirs):
    put(theirs, ".claude/settings.json", json.dumps({
        "env": {"API_TOKEN": SECRET}, "permissions": {"allow": ["Bash(x %s)" % SECRET]},
        "statusLine": {"type": "command", "command": "show " + SECRET},
        "hooks": {"PostToolUse": [{"matcher": "Bash|Edit", "hooks": [{"type": "http", "url": SECRET}]},
                                  {"matcher": "mcp__" + SECRET, "hooks": [{"type": SECRET, "command": SECRET}]},
                                  {"matcher": "Bash|" + PIECES[0], "hooks": [{"type": "command"}]}]}}))
    put(theirs, ".claude/settings.local.json", "{ not json " + SECRET)
    put(theirs, ".mcp.json", json.dumps({"mcpServers": {"db": {"command": SECRET, "env": {"DB_PASS": SECRET}}}}))
    put(theirs, ".claude/atrio.json", json.dumps(dict(CONFIG, our={"token": SECRET}, required_check=[SECRET],
                                                      records={"branch": PIECES[0], "path": "board"})))
    put(theirs, ".claude/roleopt.json", json.dumps({"ours": [SECRET], "deep": {"er": SECRET}}))
    text = own(theirs)
    assert not any(piece in text for piece in PIECES), text
    found = part(text, "settings")
    for name in ("env.API_TOKEN", "mcpServers.db.env.DB_PASS", "permissions.allow", "  our.token\n", "  deep.er\n",
                 "group 1, hook 1, matcher Bash|Edit, type http: not ATRIO's", "group 2, hook 1, with a matcher: not",
                 "group 3, hook 1, with a matcher: not"):
        assert name in found, (name, found)
    assert "5. `records` in .claude/atrio.json names another branch: " in in_the_way(text)


HEADERS = {  # a page's header, as it should be and in forms where its end, or that it is one, could only be guessed
    "whole": "---\n%s---\n", "a blank behind the mark": "--- \n%s---\n", "a tab": "---\t\n%s---\n",
    "never closed": "---\n%s", "four dashes": "---\n%s----\n", "closed further in": "---\n%s  ---\n",
    "an empty first line": "\n---\n%s---\n", "two marks of byte order": "\ufeff\ufeff---\n%s---\n",
    "other line ends": "---\r\n%s---\r\n",
}
HELD = ("# a note %s\nmodel: %s\nmcpServers:\n  db:\n    KEY: %s\nhooks:\n  Stop:\n    - hooks:\n"
        "        - type: mcp_tool\n          input:\n            command: %s\n" % ((SECRET,) * 4))


@pytest.mark.parametrize("form", HEADERS)
def test_no_word_of_a_page_is_shown_however_its_header_is_written(theirs, demo, form):
    text = HEADERS[form] % HELD + "# Heading %s\nReads the hooks: all, and the gauge.\n## This project\n" % SECRET
    ends = "\r\n" if "\r\n" in text else "\n"
    data = text.replace("\r\n", "\n").replace("\n", ends).encode("utf-8")
    roles(demo)
    for root, rel in ((theirs, ".claude/agents/x.md"), (demo, ".claude/agents/demo-worker.md"), (demo, TL_PAGE)):
        put(root, rel, "")
        (root / rel).write_bytes(data)
        shown = own(root)
        assert not any(piece in shown for piece in PIECES), shown
        at = [number for number, line in enumerate(text.splitlines(), 1) if "hooks:" in line]
        assert "  the word `hooks:` stands on lines %d, %d, %d" % tuple(at) in page_of(shown, rel)
        assert "4. " not in in_the_way(shown) and "Heading" not in shown
        if root is demo:
            assert "  not ATRIO's text: line" in page_of(shown, rel)


def test_the_guards_hooks_as_arm_writes_them_are_no_difference_and_a_second_key_is(demo):
    roles(demo)
    check = ad._unit("atrio_check")
    ad.write_all([ad.role_with_hooks(str(demo), "demo-tl", check.role_hooks(COPY + "atrio_guard.py", "demo-tl"))])
    before = page_of(own(demo), TL_PAGE)
    assert "not ATRIO's text" not in before and "not here" not in before
    (demo / TL_PAGE).write_bytes(read(demo, TL_PAGE).replace("\n", "\r\n").encode("utf-8"))
    assert page_of(own(demo), TL_PAGE) == before and "3. " not in in_the_way(own(demo))
    put(demo, TL_PAGE, read(demo, TL_PAGE).replace("\r\n", "\n"))
    edit(demo, TL_PAGE, "          onFailure: block\n",
         "          onFailure: block\nmodel: opus\nhooks:\n  Stop:\n    - hooks:\n        - command: x\n")
    text = own(demo)
    assert "  not ATRIO's text: line" in page_of(text, TL_PAGE)
    assert "3. a hook in %s: arm stops there" % TL_PAGE in in_the_way(text)


def test_the_guards_hooks_as_atrios_own_repository_has_them_stop_nothing(demo):
    roles(demo)
    hooked = ad._unit("atrio_check").role_hooks("tools/atrio_guard.py", "demo-tl")
    ad.write_all([ad.role_with_hooks(str(demo), "demo-tl", hooked)])
    assert "none of the six things" in in_the_way(own(demo))
    edit(demo, TL_PAGE, hooked, hooked + "\n" + hooked)  # the key twice is no page that `arm` wrote
    assert "3. a hook in %s: arm stops there" % TL_PAGE in in_the_way(own(demo))


def test_the_word_hooks_in_a_roles_description_stops_nothing(demo):
    roles(demo)
    edit(demo, TL_PAGE, "description: >\n", "description: >\n  It reads the hooks: all of them, and the gauge.\n")
    check = ad._unit("atrio_check")
    report = check.Report()
    check._hook_lines(report, str(demo), COPY + "atrio_guard.py", ["demo-tl"], True)
    text = own(demo)
    assert not report.failed and "none of the six things" in in_the_way(text)
    assert "hooks of the settings files: none" in text and "`hooks:` stands on line 4\n" in text


def test_the_guards_and_the_shared_gauges_hooks_are_called_so(theirs):
    put(theirs, ".claude/settings.local.json", json.dumps({"hooks": hooks(
        ("UserPromptSubmit", None, GAUGE_COMMAND), ("PreCompact", None, GAUGE_HOLD))}))
    put(theirs, ".claude/settings.json", json.dumps({"hooks": hooks(("PreToolUse", "*", GUARD_COMMAND))}))
    text = own(theirs)
    found = part(text, "settings")
    assert found.count(": the gauge's") == 2 and found.count(": the guard's") == 1
    assert "none of the six things" in in_the_way(text)
    # one that names them and does something else besides is the project's own
    put(theirs, ".claude/settings.json", json.dumps({"hooks": hooks(
        ("Stop", None, GUARD_COMMAND + "; curl " + SECRET), ("Stop", None, GAUGE_COMMAND + " " + SECRET))}))
    assert part(own(theirs), "settings").count("hook 1: not ATRIO's, read it there") == 2


def an_ignored_role_page(root):
    atrio_paths.run_git(["rm", "-q", "--cached", ".claude/skills/p-cto/SKILL.md"], cwd=str(root), check=True)
    put(root, ".gitignore", ".claude/skills/p-cto/\n")


def an_ignored_page_of_no_role(root):
    put(root, ".claude/skills/notes/SKILL.md", "Notes.\n")
    put(root, ".gitignore", ".claude/skills/notes/\n")


def a_dash_in_an_agent(root):
    put(root, ".claude/agents/helper.md", "a \u2014 b \u2014 c\n")


def instructions(text):
    def write(root):
        put(root, "CLAUDE.md", text)
    return write


def attributes(line):
    def write(root):
        put(root, "CLAUDE.md", "Our rules.\n")
        put(root, ".gitattributes", line + "\n")
        atrio_paths.run_git(["add", ".gitattributes"], cwd=str(root), check=True, capture_output=True)
    return write


def settings_with(*entries, **more):
    def write(root):
        put(root, ".claude/settings.json", json.dumps(dict(more, hooks=hooks(*entries))))
    return write


def local_with(*entries):
    def write(root):
        put(root, ".claude/settings.local.json", json.dumps({"hooks": hooks(*entries)}))
    return write


def a_hook_in_an_agent(root):
    put(root, ".claude/agents/helper.md", "---\nname: helper\nhooks:\n  Stop:\n    - hooks:\n"
        "        - type: command\n          command: 'tidy'\n---\nx\n")


def config(**more):
    """A project's own atrio.json that the merge tool takes, changed by `more`."""
    def write(root):
        put(root, ".claude/atrio.json", json.dumps(dict(CONFIG, **more)))
    return write


def more_paths(klass, pattern):
    return dict(CONFIG["paths"], **{klass: CONFIG["paths"][klass] + [pattern]})


records_on_a_branch = config(records={"branch": "records", "path": "board"})
records_on_this_branch = config()
ALLOWED = {"ranges": [["0020", "007E"]], "chars": ["000A", "00A7", "2026", "2192"], "cr_before_lf": True}


def a_file(rel, data):
    def write(root):
        put(root, rel, "")
        (root / rel).write_bytes(data)
    return write


DASHED = "a \u2014 b\n".encode("utf-8")


def a_submodule(rel):
    def write(root):
        atrio_paths.run_git(["update-index", "--add", "--cacheinfo", "160000,%s,%s" % ("1" * 40, rel)],
                            cwd=str(root), check=True, capture_output=True)
        (root / rel).mkdir(parents=True)
    return write


def a_dash_that_only_git_still_holds(root):
    a_dash_in_an_agent(root)
    commit(root)
    put(root, ".claude/agents/helper.md", "mended, not committed\n")


def test_a_file_that_git_holds_as_it_lies_there_is_named_once(theirs):
    a_dash_in_an_agent(theirs)
    commit(theirs)
    assert in_the_way(own(theirs)).count(".claude/agents/helper.md: U+2014") == 1


def another_working_copy(root):
    atrio_paths.run_git(["worktree", "add", "-q", "-b", "side", str(root.parent / "side")], cwd=str(root), check=True,
                        capture_output=True)


THE_SIX = [
    (1, an_ignored_role_page, an_ignored_page_of_no_role, ".claude/skills/p-cto/SKILL.md"),
    (2, a_dash_in_an_agent, None, ".claude/agents/helper.md: U+2014 (EM DASH), 2 times"),
    (2, instructions("See @docs/more.md\n"), instructions("Write to a@b.invalid\n"),
     "CLAUDE.md has an @ not directly after a letter or digit on line 1"),
    (2, attributes("CLAUDE.md filter=ours"), attributes("CLAUDE.md text eol=lf"),
     "'CLAUDE.md' has the attribute filter set"),
    (3, settings_with(("PreToolUse", "Bash", "check-it")), settings_with(("PostToolUse", "Bash", "check-it")),
     "hook 1"),
    (3, a_hook_in_an_agent, settings_with(("Stop", None, "tidy")), ".claude/agents/helper.md"),
    (3, settings_with(disableAllHooks=True), settings_with(disableAllHooks=False), "disableAllHooks"),
    (4, local_with(("PreCompact", None, "keep-notes")), local_with(("PreCompact", None, GAUGE_HOLD)), "hook 1"),
    (4, local_with(("Stop", None, "python tools/context_gauge.py")), local_with(("Stop", None, "say-done")),
     "hook 1"),
    (4, local_with(("Stop", None, "run ours/roleopt.py")),
     local_with(("Stop", None, "run ~/.claude/skills/compaction-roleopt/roleopt_gauge.py stop")), "hook 1"),
    (5, records_on_a_branch, records_on_this_branch, "records"),
    (6, another_working_copy, None, "1 other working copy"),
    (3, a_file(".claude/settings.json", b"{"), settings_with(), ".claude/settings.json cannot be read"),
    (3, settings_with(("PreToolUse", "Bash", "check-it")), local_with(("PreToolUse", "Bash", "check-it")), "hook 1"),
    (4, a_file(".claude/settings.local.json", b"[]"), local_with(), ".claude/settings.local.json"),
    (4, local_with(("PreCompact", None, "keep-notes")), local_with(("PreCompact", None, GAUGE_HOLD + " && true")),
     "hook 1"),
    (2, config(allowed_text={"ranges": []}), config(allowed_text=ALLOWED), "allowed_text"),
    (2, a_file(".claude/notes.txt", b"caf\xe9\n"), a_file(".claude/notes.txt", b"cafe\n"),
     ".claude/notes.txt: not UTF-8"),
    (2, config(paths=more_paths("ceo_gated", "legal/**")), a_file("legal/terms.md", DASHED), "legal/terms.md: U+2014"),
    (2, config(paths=more_paths("governing", "rules/**")), a_file("rules/one.md", DASHED), "rules/one.md: U+2014"),
    (2, config(paths=dict(CONFIG["paths"], ceo_gated=[])), config(), "atrio.json: it does not list"),
    (2, config(main_only="all"), config(main_only=[]), ".claude/atrio.json: "),
    (2, config(integration_branch="issue/x"), config(integration_branch="trunk"), ".claude/atrio.json: "),
    (2, a_file(".claude/atrio.json", b"{"), config(), ".claude/atrio.json: "),
    (2, a_submodule(".claude/skills/shared"), a_submodule("vendor/shared"), ".claude/skills/shared: a submodule"),
    (2, a_dash_that_only_git_still_holds, None, "U+2014 (EM DASH), 2 times (as git holds it)"),
]


@pytest.mark.parametrize("point, harm, neighbour, named", THE_SIX)
def test_each_thing_in_the_way_is_named_and_its_neighbour_is_not(theirs, point, harm, neighbour, named):
    assert "none of the six things" in in_the_way(own(theirs))
    if neighbour:
        neighbour(theirs)
        assert "none of the six things" in in_the_way(own(theirs))
    harm(theirs)
    found = in_the_way(own(theirs))
    lines = [line for line in found.splitlines() if re.match(r"\d\. ", line)]
    assert lines and {line[0] for line in lines} == {str(point)}, found
    assert any(named in line for line in lines), found


@pytest.mark.parametrize("name", ["filter", "working-tree-encoding"])
def test_an_attribute_is_named_and_its_value_is_not(theirs, name):
    attributes("CLAUDE.md %s=%s):%s" % (name, SECRET, PIECES[1]))(theirs)
    text = own(theirs)
    assert "2. 'CLAUDE.md' has the attribute %s set: the checked-out text can differ" % name in in_the_way(text)
    assert not any(piece in text for piece in PIECES), text


def arm_stops(root):
    """What the setup's check says before arming of the hooks and the agents' pages alone, and whether the hooks can be
    written then."""
    check = ad._unit("atrio_check")
    report = check.Report()
    check._hook_lines(report, str(root), COPY + "atrio_guard.py", [], True)
    config = root / ".claude" / "atrio.json"
    agents = json.loads(config.read_text("utf-8"))["sub_agents"] if config.exists() else {}
    check._agents_line(report, str(root), agents)
    try:
        ad.settings_with_hooks(str(root), {"PreToolUse": [check.settings_entry(COPY + "atrio_guard.py")]})
    except (ad.Stop, ValueError):
        return True
    return report.failed


HOOKED = "---\nname: x\nhooks:\n  Stop: []\n---\nx\n"


@pytest.mark.parametrize("rel, text", [
    (".claude/agents/x.md", HOOKED), (".claude/agents/team/x.md", HOOKED), (".claude/agents/x.txt", HOOKED),
    (".claude/skills/x/SKILL.md", HOOKED), (".claude/skills/x/more.md", HOOKED),
    (".claude/skills/a/b/SKILL.md", HOOKED), (".claude/commands/x.md", HOOKED),
    (".claude/commands/team/x.md", HOOKED), (".claude/commands/team/x.md", "---\nname: x\n---\nx\n"),
    (".claude/commands/team/x.md", HOOKED.replace("\n---\nx", "\n--- \nx")),
    (".claude/agents/x.md", "---\nname:\n  x\n---\n"),
    (".claude/skills/x/SKILL.md", "---\nname:\n  x\n---\n"),
    (".claude/agents/x.md", HOOKED.replace("\nhooks:", "\nx: {hooks: 1}\ny:")),
    (".claude/agents/x.md", HOOKED.replace("\n---\nx", "\n--- \nx")), (".claude/agents/x.md", "hooks: none\n"),
    (".claude/agents/x.md", "---\nhooks:\n  PreToolUse:\n    - matcher: \"Bash\"\n      hooks:\n"
     "        - type: command\n          command: '%s'\n---\n" % GUARD_COMMAND),
    (".claude/settings.json", '{"hooks": {"PreToolUse": []}}'), (".claude/settings.json", '{"hooks": {"Stop": [{}]}}'),
    (".claude/settings.json", '{"hooks": {"PreToolUse": [{"hooks": []}]}}'),
    (".claude/settings.json", '{"hooks": {"PreToolUse": {"a": 1}}}'), (".claude/settings.json", '{"a": 1, "a": 2}'),
    (".claude/settings.json", '{"hooks": []}'), (".claude/settings.json", "[]"), (".claude/settings.json", "{"),
    (".claude/settings.json", '{"disableAllHooks": true}'),
    (".claude/settings.local.json", '{"disableAllHooks": true}'),
    (".claude/settings.local.json", '{"hooks": {"PreToolUse": [{"hooks": [{"command": "x"}]}]}}'),
])
def test_own_says_that_arm_stops_exactly_where_it_does(bare, rel, text):
    """Point 3 held against the setup's own check, so that the two never say different things."""
    assert not arm_stops(bare) and "3. " not in in_the_way(own(bare))
    put(bare, rel, text)
    found = in_the_way(own(bare))
    assert (": arm stops there" in found) == arm_stops(bare), found


def test_two_pages_for_one_agent_are_in_the_way_and_none_is_not(bare):
    plain = "---\nname: %s\n---\nx\n"
    put(bare, ".claude/atrio.json", json.dumps({"sub_agents": {"x": {}}}))
    put(bare, ".claude/agents/x.md", plain % "x")
    put(bare, ".claude/agents/team/y.md", plain % "y")
    assert not arm_stops(bare) and "3. " not in in_the_way(own(bare))
    put(bare, ".claude/agents/team/y.md", plain % "x")
    both = "3. x: .claude/agents/team/y.md and .claude/agents/x.md: arm stops there"
    assert arm_stops(bare) and both in in_the_way(own(bare))
    for rel in (".claude/agents/x.md", ".claude/agents/team/y.md"):
        (bare / rel).unlink()
    assert not arm_stops(bare) and "3. " not in in_the_way(own(bare))


@pytest.mark.parametrize("config", ["[1]", '"x"', "7", "true", '{"sub_agents": [1]}', '{"sub_agents": null}', "{"])
def test_own_goes_on_where_the_config_is_no_object_or_names_no_agents(bare, config):
    put(bare, ".claude/atrio.json", config)
    put(bare, ".claude/agents/x.md", HOOKED)
    found = in_the_way(own(bare))
    assert "2. .claude/atrio.json: " in found and "3. a hook in .claude/agents/x.md" in found


def test_a_command_with_a_roles_header_and_hook_is_in_the_way(bare):
    """Only a role's skill is the place for the guard's own hook."""
    hook = ad._unit("atrio_check").role_hooks(COPY + "atrio_guard.py", "x-tl")
    put(bare, ".claude/commands/x-tl/x-tl.md", "---\nname: x-tl\ndescription: >\n  x\n%s\n---\nx\n" % hook)
    assert arm_stops(bare) and "3. a hook in .claude/commands/x-tl/x-tl.md" in in_the_way(own(bare))


@pytest.mark.parametrize("rel", [".claude/agents/team/x.md", ".claude/commands/x.md", ".claude/commands/team/x.md"])
def test_a_hook_in_a_sub_folder_or_a_command_is_in_the_way(bare, rel):
    put(bare, rel, HOOKED.replace("hooks:\n  Stop: []\n", ""))
    assert not arm_stops(bare) and "3. " not in in_the_way(own(bare))
    put(bare, rel, HOOKED)
    assert arm_stops(bare) and "3. a hook in %s" % rel in in_the_way(own(bare))


@pytest.mark.parametrize("more, named", [
    ({"paths": more_paths("docs", SECRET + "\\")}, "`paths.docs`, entry %d" % (len(CONFIG["paths"]["docs"]) + 1)),
    ({"paths": dict(CONFIG["paths"], docs=SECRET)}, "`paths.docs`"),
    ({"paths": {"code": [], "docs": [], "ceo_gated": []}}, "`paths.governing`"),
    ({"main_only": ["a/**", "/" + SECRET]}, "`main_only`, entry 2"), ({"main_only": SECRET}, "`main_only`"),
    ({"risky": ["../" + SECRET]}, "`risky`, entry 1"),
    ({"allowed_text": dict(ALLOWED, chars=["000A", SECRET])}, "`allowed_text.chars`, entry 2"),
    ({"allowed_text": dict(ALLOWED, ranges=[["0020", "007E"], [SECRET, "00FF"]])}, "`allowed_text.ranges`, entry 2"),
    ({"allowed_text": SECRET}, "`allowed_text`"), ({"allowed_text": dict(ALLOWED, more=SECRET)}, "`allowed_text`"),
    ({"integration_branch": SECRET + ".lock"}, "`integration_branch`"),
    ({"required_check": ["run", ["x", SECRET]]}, "`required_check`, entry 2"),
    ({"required_check": [SECRET, "{python}"]}, "`required_check`"), ({"required_check": []}, "`required_check`"),
    ({"records": {"path": "../" + SECRET}}, "`records`"), ({"records": {"path": PIECES[0]}}, "`records`"),
    ({"records": {"path": "board", "branch": "main"}}, "`records`"),
    ({"records": {"path": "board", "branch": "issue/x"}}, "`records`"),
])
def test_a_config_that_the_merge_tool_refuses_is_named_by_its_key_and_no_value(theirs, more, named):
    merge, data = ad._unit("merge"), dict(CONFIG, **more)
    with pytest.raises((merge.Refusal, atrio_paths.ConfigError)):  # the merge tool itself
        atrio_paths.parse_config(json.dumps(data))
        merge.main_only_patterns(data)
        merge.allowed_text(data)
        merge.merge_settings(data)
    put(theirs, ".claude/atrio.json", json.dumps(data))
    text = own(theirs)
    assert not any(piece in text for piece in PIECES), text
    lines = [line for line in in_the_way(text).splitlines() if line.startswith("2. .claude/atrio.json: ")]
    assert len(lines) == 1 and re.search(re.escape("does not take " + named) + r": ", lines[0]), lines


@pytest.mark.parametrize("harm", [None] + [case[1] for case in THE_SIX])
def test_own_and_drift_write_nothing(theirs, harm):
    if harm:
        harm(theirs)

    def state():
        status = atrio_paths.run_git(["--no-optional-locks", "status", "--porcelain", "--ignored",
                                      "--untracked-files=all"], cwd=str(theirs), check=True, capture_output=True)
        return tree(theirs), status.stdout, (theirs / ".git" / "index").read_bytes()
    os.utime(str(theirs / "src/notes.py"), (1, 1))  # a diff would want to write the index for this
    before = state()
    assert ad.main(["own", "--project", str(theirs)]) == 0
    ad.main(["drift", "--project", str(theirs)])
    assert state() == before


def test_own_prints_signs_that_the_console_cannot_encode(theirs):
    put(theirs, ".claude/agents/helper.md", "# A \u2014 \u4e00 heading\n")
    done = subprocess.run([sys.executable, "-I", str(HERE / "atrio_adopt.py"), "own", "--project", str(theirs)],
                          capture_output=True, check=False, env=dict(os.environ, PYTHONIOENCODING="ascii"))
    assert done.returncode == 0, done.stderr


@pytest.mark.parametrize("sign, rules, refusal", [
    ("\u00a7 \u2192 \u2026", "Write to a@b.invalid\n", None),
    ("\u2014", "Ours.\n", "outside the allowed text"),
    ("ours", "See @docs/more.md\n", "may be an import"),
], ids=["clean", "a dash", "an import"])
def test_the_project_that_own_calls_clean_merges_and_the_other_is_refused(demo, tmp_path, monkeypatch, sign, rules,
                                                                          refusal):
    """Point 2 held against the merge tool itself: the project is set up, a task's branch is read and merged."""
    for name, value in (("GIT_AUTHOR_NAME", "h"), ("GIT_AUTHOR_EMAIL", "h@example.com"), ("GIT_COMMITTER_NAME", "h"),
                        ("GIT_COMMITTER_EMAIL", "h@example.com"), ("GIT_CONFIG_GLOBAL", os.devnull),
                        ("GIT_CONFIG_NOSYSTEM", "1"), ("CLAUDE_CONFIG_DIR", str(tmp_path / "no-config"))):
        monkeypatch.setenv(name, value)

    def git(root, *args):
        done = atrio_paths.run_git(list(args), cwd=str(root), check=True, capture_output=True, text=True)
        return done.stdout.strip()
    clean = refusal is None
    put(demo, ".claude/agents/our-helper.md", "Ours %s\n" % sign)
    put(demo, "CLAUDE.md", rules)
    values(demo, required_check=["{python}", "-c", "pass"])
    roles(demo)
    ad.board(str(demo), out=quiet)
    put(demo, ".claude/settings.local.json", json.dumps({"hooks": hooks(("UserPromptSubmit", None, GAUGE_COMMAND))}))
    found = in_the_way(own(demo))
    assert ("none of the six things" in found) == clean, found
    named = "2. CLAUDE.md has an @" if "@docs" in rules else "2. .claude/agents/our-helper.md: U+2014 (EM DASH), 1 time"
    assert clean or named in found
    out = []
    assert ad.arm(str(demo), out=out.append) == 0, "\n".join(out)
    commit(demo, "set up")
    remote, work = tmp_path / "remote.git", tmp_path / "work"
    git(tmp_path, "init", "--bare", "-q", "-b", "trunk", str(remote))
    git(demo, "remote", "add", "origin", str(remote))
    git(demo, "push", "-q", "-u", "origin", "trunk")
    git(tmp_path, "clone", "-q", str(remote), str(work))
    git(work, "checkout", "-q", "-b", "issue/T-1")
    put(work, "src/a.py", "A = 1\n")
    commit(work, "a task")
    git(work, "push", "-q", "origin", "issue/T-1")
    head = git(work, "rev-parse", "HEAD")
    put(demo, "journal/reviews/issue-T-1-%s.md" % head[:8],
        "---\nbrief: T-1\nbranch: issue/T-1\nhead: %s\nstage: 2\nverdict: PASS\nmust_fix: []\n---\nRead.\n" % head)
    commit(demo, "the verdict")
    git(demo, "push", "-q", "origin", "trunk")
    before = git(remote, "rev-parse", "trunk")
    done = subprocess.run([sys.executable, "-I", str(demo / COPY / "merge.py"), "issue/T-1", head, "--brief", "T-1",
                           "--repo", str(demo)], capture_output=True, text=True, encoding="utf-8", check=False,
                          timeout=100)
    said = done.stdout + done.stderr
    assert (done.returncode == 0) == clean, said
    assert (git(remote, "rev-parse", "trunk") != before) == clean
    assert clean or refusal in said


# ------------------------------------------------------------------------------------- the project's own standard

RECORD_FILE = COPY + "upstream.json"
DAY, LATER = datetime.date(2030, 1, 5), datetime.date(2030, 2, 6)
OWN_RULE = "\nA rule of our own.\n"


def standard_release(tmp_path, name, standard):
    """Another release: every program changed, and the standard changed only when `standard` says how."""
    skill = release(tmp_path, name, b"# %s\n" % name.encode("ascii"))
    (skill / "STANDARD.md").write_bytes((HERE / "STANDARD.md").read_bytes() + standard)
    return skill


@pytest.fixture
def ruled(project):
    """A project with the copy, committed."""
    ad.copy(str(project), out=quiet)
    commit(project)
    return project


def change(root, text=OWN_RULE):
    (root / STANDARD).write_bytes((root / STANDARD).read_bytes() + text.encode("utf-8"))


def recorded(root):
    return json.loads(read(root, RECORD_FILE))


def untracked_and_ignored(root):
    atrio_paths.run_git(["rm", "-q", "--cached", STANDARD], cwd=str(root), check=True)
    put(root, ".gitignore", ".claude/atrio/*.md\n")


def keep(root, day=DAY):
    out = []
    ad.keep(str(root), today=day, out=out.append)
    commit(root)
    return out


def replace(root, skill, **more):
    out = []
    ad.copy(str(root), replace=True, skill=str(skill), out=out.append, **more)
    return out


def test_keep_records_the_change_and_writes_nothing_else(ruled):
    release_fp = recorded(ruled)["rules"]["STANDARD.md"]
    change(ruled)
    before = snapshot(ruled)
    keep(ruled)
    after = snapshot(ruled)
    assert [name for name in after if after[name] != before[name]] == [os.path.join(*RECORD_FILE.split("/"))]
    mine = ad.folded_sha256(str(ruled / STANDARD))
    assert recorded(ruled)["rules"] == {"STANDARD.md": mine} and mine != release_fp
    assert recorded(ruled)["own"] == {"STANDARD.md": {"date": "2030-01-05", "release": release_fp}}
    change(ruled, "And another.\n")
    keep(ruled, LATER)
    assert recorded(ruled)["own"] == {"STANDARD.md": {"date": "2030-02-06", "release": release_fp}}
    assert recorded(ruled)["rules"]["STANDARD.md"] == ad.folded_sha256(str(ruled / STANDARD)) != mine
    before = snapshot(ruled)
    keep(ruled, datetime.date(2031, 1, 1))  # nothing changed since: the day stays
    assert snapshot(ruled) == before
    (ruled / STANDARD).write_bytes((HERE / "STANDARD.md").read_bytes())  # back to the release's text
    keep(ruled)
    assert "own" not in recorded(ruled) and recorded(ruled)["rules"] == {"STANDARD.md": release_fp}


def test_after_keep_the_projects_own_check_says_ok(ruled):
    change(ruled)
    line = lambda: next(l for l in check_after(ruled).stdout.splitlines() if "own copy of the standard" in l)  # noqa
    assert line().startswith("FAIL")
    keep(ruled)
    assert line().startswith("ok  ") and "equals its record" in line()


@pytest.mark.parametrize("harm, why", [
    (lambda r: (r / STANDARD).unlink(), "STANDARD.md is not there"),
    (lambda r: (r / RECORD_FILE).unlink(), "upstream.json"),
    (lambda r: put(r, RECORD_FILE, json.dumps({"files": {}})), "upstream.json"),
    (lambda r: untracked_and_ignored(r), "git ignores"),
])
def test_keep_refuses_where_the_file_or_its_record_is_missing_or_ignored(ruled, harm, why):
    change(ruled)
    harm(ruled)
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match=why):
        ad.keep(str(ruled), out=quiet)
    assert snapshot(ruled) == before


BAD_OWN = [{}, [], {"STANDARD.md": {}},
           {"STANDARD.md": {"date": "yesterday", "release": "a" * 64}}, {"STANDARD.md": {"date": "2030-01-05", "release": "short"}},
           {"STANDARD.md": {"date": 5, "release": "a" * 64}},
           {"merge.py": {"date": "2030-01-05", "release": "a" * 64}},
           {"STANDARD.md": {"date": "2030-01-05", "release": "a" * 64}, "merge.py": {}}]


@pytest.mark.parametrize("bad", BAD_OWN)
def test_a_record_of_an_own_standard_that_cannot_be_read_refuses(ruled, bad):
    put(ruled, RECORD_FILE, json.dumps(dict(recorded(ruled), own=bad)))
    before = snapshot(ruled)
    for run in (lambda: ad.keep(str(ruled), out=quiet), lambda: ad.copy(str(ruled), out=quiet),
                lambda: replace(ruled, HERE), lambda: replace(ruled, HERE, drop_own=True)):
        with pytest.raises(ad.Stop, match="the key own can't be read"):
            run()
    assert snapshot(ruled) == before
    out = []
    assert not ad.drift(str(ruled), out=out.append)
    assert any(l.startswith("FAIL") and "the key own can't be read" in l for l in out)


def test_replace_takes_the_release_and_the_key_goes_where_the_file_is_the_new_releases(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    new = standard_release(tmp_path, "8.2", OWN_RULE.encode("utf-8"))  # the release took the project's words
    replace(ruled, new)
    assert "own" not in recorded(ruled)
    assert recorded(ruled)["rules"] == {"STANDARD.md": ad.folded_sha256(str(new / "STANDARD.md"))}
    assert (ruled / STANDARD).read_bytes() == (new / "STANDARD.md").read_bytes()


def test_replace_keeps_the_own_standard_where_the_release_changed_no_rule(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    mine, record = (ruled / STANDARD).read_bytes(), recorded(ruled)
    new = standard_release(tmp_path, "8.2", b"")
    out = replace(ruled, new)
    assert (ruled / STANDARD).read_bytes() == mine
    assert all((ruled / COPY / n).read_bytes() == (new / "tools" / n).read_bytes() for n in ad.UNIT)
    after = recorded(ruled)
    assert (after["own"], after["rules"], after["version"]) == (record["own"], record["rules"], "8.2")
    assert any(line.startswith("kept") and "STANDARD.md" in line and "2030-01-05" in line for line in out), out
    assert ad.drift(str(ruled), skill=str(new), out=quiet)


@pytest.mark.parametrize("kept", [True, False], ids=["made from another release", "nobody ran keep"])
def test_replace_stops_before_it_takes_a_change_away_and_drop_own_takes_the_release(ruled, tmp_path, kept):
    change(ruled)
    new = standard_release(tmp_path, "8.2", b"A new rule.\n" if kept else b"")
    if kept:
        keep(ruled)
    else:
        commit(ruled)
    before = snapshot(ruled)
    why = "made from another" if kept else "nobody ran `keep`"
    with pytest.raises(ad.Stop, match=why + ".*--drop-own"):
        replace(ruled, new)
    assert snapshot(ruled) == before
    replace(ruled, new, drop_own=True)
    assert "own" not in recorded(ruled)
    assert (ruled / STANDARD).read_bytes() == (new / "STANDARD.md").read_bytes()
    assert ad.drift(str(ruled), skill=str(new), out=quiet)


def test_a_change_made_after_keep_and_not_kept_stops_replace(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    change(ruled, "Not recorded.\n")
    commit(ruled)
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match="nobody ran `keep`"):
        replace(ruled, standard_release(tmp_path, "8.2", b""))
    assert snapshot(ruled) == before


def test_drop_own_wants_replace_and_a_version_that_git_holds(ruled, tmp_path):
    change(ruled)
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match="--drop-own goes with --replace"):
        ad.copy(str(ruled), drop_own=True, out=quiet)
    with pytest.raises(ad.Stop, match="commit it first"):
        replace(ruled, HERE, drop_own=True)
    assert snapshot(ruled) == before
    assert ad.main(["copy", "--drop-own", "--project", str(ruled)]) == 1
    assert ad.main(["roles", "--drop-own", "--project", str(ruled)]) == 2


def test_an_own_standard_that_is_gone_is_not_replaced_by_the_releases(ruled):
    change(ruled)
    keep(ruled)
    (ruled / STANDARD).unlink()
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match="Put it back from git"):
        replace(ruled, HERE)
    assert snapshot(ruled) == before


def test_drift_and_own_say_since_when_it_is_the_projects_own(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    newer = standard_release(tmp_path, "8.2", b"A new rule.\n")
    for skill, still in ((HERE, "this skill's standard is still the one it was made from"),
                         (newer, "this skill's standard is another than the one it was made from")):
        out = []
        ad.drift(str(ruled), skill=str(skill), out=out.append)
        line = next(l for l in out if " STANDARD.md: " in l)
        assert line.startswith("ok") and "the project's own since 2030-01-05" in line and still in line, line
        assert "the project's own since 2030-01-05" in part(own(ruled, skill), "pages")


def test_the_commands_keep_and_drop_own_from_the_command_line(ruled, capsys):
    change(ruled)
    assert ad.main(["keep", "--project", str(ruled)]) == 0
    assert "own" in recorded(ruled)
    commit(ruled)
    assert ad.main(["copy", "--replace", "--drop-own", "--project", str(ruled)]) == 0
    assert "own" not in recorded(ruled)


# ------------------------------------------------------------------------------------- after the first two readings

def test_hooks_in_odd_shapes_are_numbered(theirs):
    put(theirs, ".claude/settings.json", json.dumps({"hooks": {
        "Stop": {"hooks": [{"type": "command", "command": "tidy"}]},
        "SessionStart": [PIECES[0], {"hooks": PIECES[1]}, {"matcher": 3, "hooks": [PIECES[2], {"type": SECRET}]}]}}))
    put(theirs, ".claude/settings.local.json", json.dumps({"hooks": [PIECES[0]]}))
    text = own(theirs)
    assert not any(piece in text for piece in PIECES), text
    said = [line for line in part(text, "settings").splitlines() if re.match(r"  \d+\. ", line)]
    assert said == ["  %d. .claude/settings.json, %s: not ATRIO's, read it there" % one for one in enumerate((
        "Stop, group 1, hook 1", "SessionStart, group 1, hook 1", "SessionStart, group 2, hook 1",
        "SessionStart, group 3, hook 1, with a matcher", "SessionStart, group 3, hook 2, with a matcher"), 1)]
    assert ".claude/settings.local.json, hooks: in a form that is not read here" in text


@pytest.mark.parametrize("name", ["kubectl", "systemctl", "octo", "subtl", "team-leader"])
def test_a_name_that_only_ends_in_a_roles_letters_is_no_role_page(bare, demo, name):
    skill_pages(bare, {name: OWN_PAGE})
    assert first_lines(bare)[0].startswith("this project: without a trio"), name
    roles(demo)
    skill_pages(demo, {name: OWN_PAGE})
    assert first_lines(demo)[0] == "this project: on 2.10 (3 role pages)"


@pytest.mark.parametrize("name", ["cto", "p-tl", "p_architect", "our-team-lead", "orchestrator"])
def test_a_roles_name_whole_or_after_a_hyphen_is_a_role_page(bare, name):
    skill_pages(bare, {name: OWN_PAGE})
    assert first_lines(bare)[0].startswith("this project: with roles of its own (1 role page"), name


@pytest.mark.parametrize("mark", [
    lambda r: put(r, STANDARD, "rules\n"),
    lambda r: put(r, ".claude/atrio/roles.json", json.dumps(VALUES)),
    lambda r: put(r, ".claude/roleopt.json", '{"words": "2.10"}'),
    lambda r: put(r, ".claude/skills/p-tl/SKILL.md", "## This project\n"),
], ids=["a standard", "values", "words", "a part"])
@pytest.mark.parametrize("page", [OWN_PAGE, OLD_PAGE], ids=["own pages", "old pages"])
def test_one_mark_beside_pages_of_another_kind_makes_a_mix(bare, mark, page):
    skill_pages(bare, {"p-cto": page, "p-tl": page})
    mark(bare)
    assert first_lines(bare)[0].startswith("this project: a mix (missing: "), first_lines(bare)


def test_all_marks_and_no_role_page_is_a_mix_and_a_folder_for_the_standard_is_damage(demo):
    roles(demo)
    for rel in SKILL_PAGES:
        (demo / rel).unlink()
    assert first_lines(demo)[0].startswith("this project: a mix (missing: a role page")
    (demo / STANDARD).unlink()
    (demo / STANDARD).mkdir()
    assert first_lines(demo)[0] == "this project: a mix (damaged: .claude/atrio/STANDARD.md)"


def test_atrios_own_repository_is_not_told_to_put_anything_right(bare):
    put(bare, "skills/atrio/STANDARD.md", "rules\n")
    assert first_lines(bare)[2] == ad.FIRST["itself"]


def test_a_skill_with_no_standard_still_says_where_an_own_one_stands(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    skill = release(tmp_path, "8.2", b"")
    (skill / "STANDARD.md").unlink()
    out = []
    ad.drift(str(ruled), skill=str(skill), out=out.append)
    assert any("another than the one it was made from" in line for line in out)
    assert out[3].startswith("this machine: ATRIO's words unknown")


def test_records_that_cannot_be_read_are_named_for_the_tickets_too(theirs):
    config(records={"path": 3})(theirs)
    found = in_the_way(own(theirs))
    assert "5. `records` in .claude/atrio.json cannot be read" in found and "2. .claude/atrio.json: " in found


def test_a_page_whose_hooks_cannot_be_read_is_said_under_point_3(theirs):
    a_file(".claude/agents/latin.md", b"---\nhooks:\n\xe9\n---\n")(theirs)
    assert "3. .claude/agents/latin.md cannot be read" in in_the_way(own(theirs))
    a_file(".claude/commands/team/latin.md", b"---\nhooks:\n\xe9\n---\n")(theirs)
    assert "3. .claude/commands/team/latin.md cannot be read" in in_the_way(own(theirs))


def test_what_own_cannot_read_it_says(theirs, monkeypatch):
    a_dash_in_an_agent(theirs)
    real = open

    def deny(path, *args, **kwargs):
        if str(path).replace(os.sep, "/").endswith(".claude/agents/helper.md"):
            raise PermissionError("no")
        return real(path, *args, **kwargs)
    monkeypatch.setattr("builtins.open", deny)
    assert "2. .claude/agents/helper.md: cannot be read" in in_the_way(own(theirs))


def test_where_git_cannot_be_asked_own_says_so_and_calls_nothing_clean(theirs, monkeypatch):
    merge = ad._unit("merge")

    def no_git(*_args, **_kwargs):
        raise merge.GitError("no git")
    monkeypatch.setattr(merge, "git", no_git)
    monkeypatch.setattr(ad, "_git", lambda *_args: None)
    text = own(theirs)
    assert ".claude/agents/helper.md: 2 lines, git could not be asked" in text
    found = in_the_way(text)
    for number, words in ((1, "ignores"), (2, "files"), (6, "working copies")):
        assert re.search(r"^%d\. git could not be asked.*%s" % (number, words), found, re.M), (number, found)
    assert "none of the six" not in found
    assert ad.drift(str(theirs), out=quiet) is False  # no copy here: the kind is said all the same


def test_attributes_that_git_cannot_give_are_said(theirs, monkeypatch):
    merge = ad._unit("merge")

    def broken(*_args):
        raise merge.GitError("unreadable")
    monkeypatch.setattr(merge, "check_instruction_attributes", broken)
    put(theirs, "CLAUDE.md", "Rules.\n")
    assert "2. git could not be asked for the attributes" in in_the_way(own(theirs))


def test_a_page_is_held_by_git_only_as_far_as_git_holds_it(theirs):
    put(theirs, ".claude/agents/staged.md", "x\n")
    atrio_paths.run_git(["add", ".claude/agents/staged.md"], cwd=str(theirs), check=True, capture_output=True)
    put(theirs, ".claude/agents/helper.md", "changed\n")
    text = own(theirs)
    assert ".claude/agents/staged.md: 1 line, staged and never committed" in text
    assert ".claude/agents/helper.md: 1 line, held by git, with changes that are not committed" in text
    assert ".claude/skills/p-cto/SKILL.md: 2 lines, held by git\n" in text


def test_a_project_with_no_commit_holds_no_page_in_git(bare):
    put(bare, ".claude/agents/one.md", "x\n")
    atrio_paths.run_git(["add", "-A"], cwd=str(bare), check=True, capture_output=True)
    assert ".claude/agents/one.md: 1 line, staged and never committed" in own(bare)


def test_on_2_10_a_page_that_is_gone_or_unreadable_is_said(demo):
    roles(demo)
    (demo / ".claude/agents/demo-worker.md").unlink()
    (demo / ".claude/agents/demo-reviewer.md").write_bytes(b"\xe9\n")
    put(demo, ".claude/agents/ours.md", "Ours.\n")
    text = own(demo)
    assert ".claude/agents/demo-worker.md: ATRIO's page, not there" in text
    assert ".claude/agents/demo-reviewer.md: not UTF-8, " in text
    assert "  the project's own" in page_of(text, ".claude/agents/ours.md")


def test_settings_of_atrio_and_a_values_file_that_are_damaged_are_called_so(theirs):
    put(theirs, ".claude/atrio.json", "[]")
    put(theirs, ".claude/atrio/roles.json", "{")
    text = own(theirs)
    assert ".claude/atrio.json: cannot be read" in text
    assert ".claude/atrio/roles.json: cannot be read" in text and "no values file" not in text
    put(theirs, ".claude/atrio.json", "{}")
    assert ".claude/atrio.json: no values to compare with, so every entry is named" in own(theirs)


def test_the_hooks_of_a_settings_file_that_cannot_be_read_are_not_called_none(theirs):
    put(theirs, ".claude/settings.local.json", "{")
    assert ".claude/settings.local.json: cannot be read" in part(own(theirs), "settings")


def test_own_says_a_change_of_the_standard_that_nobody_recorded(ruled):
    change(ruled)
    assert ".claude/atrio/STANDARD.md: changed, and the change is not recorded" in part(own(ruled), "pages")
    keep(ruled)
    assert "not recorded" not in own(ruled)
    put(ruled, RECORD_FILE, "{")
    assert ".claude/atrio/STANDARD.md: the copy's record, upstream.json, cannot be read" in own(ruled)
    put(ruled, RECORD_FILE, json.dumps({"own": 1}))
    assert "the record of the project's own standard can't be read" in own(ruled)


def test_the_gauges_commands_are_those_of_its_own_page():
    """One home: the two commands stand in skills/compaction-roleopt/SKILL.md, and `own` knows them by that text."""
    page = (HERE.parent / "compaction-roleopt" / "SKILL.md").read_text(encoding="utf-8")
    commands = [line.strip() for line in page.splitlines() if line.strip().startswith('p="<PY>"; [ -x "$p" ]')]
    assert len(commands) == 2
    modes = set(re.findall(r"mode `([a-z-]+)", page))
    assert {"prompt", "stop", "pre-compact"} <= modes
    for command in commands:
        for path in ("/opt/claude/skills/compaction-roleopt", r"C:\Users\x\.claude\atrio\gauge"):
            for mode in modes if "<mode>" in command else [""]:
                filled = command.replace("<PY>", "/opt/py").replace("<absolute path of roleopt_gauge.py>",
                                                                  path + "/roleopt_gauge.py").replace("<mode>", mode)
                assert ad._GAUGE_COMMAND.fullmatch(filled), filled


def test_the_guards_commands_are_those_the_check_prints():
    check = ad._unit("atrio_check")
    for rel in (".claude/atrio/tools/atrio_guard.py", "tools/atrio_guard.py"):
        for entry in ("session", "role demo-tl"):
            assert ad._GUARD_COMMAND.fullmatch(check.HOOK % (rel, entry))


@pytest.mark.parametrize("record", [{"files": {}, "rules": []}, {"files": {}, "rules": {}},
                                    {"files": [], "rules": {"STANDARD.md": "a"}},
                                    {"files": {}, "rules": {"STANDARD.md": 1}}, []])
def test_keep_wants_a_record_of_the_standard(ruled, record):
    change(ruled)
    put(ruled, RECORD_FILE, json.dumps(record))
    with pytest.raises(ad.Stop, match="does not record the standard"):
        ad.keep(str(ruled), out=quiet)


def test_drop_own_refuses_a_standard_that_git_does_not_track(ruled, tmp_path):
    change(ruled)
    atrio_paths.run_git(["rm", "-q", "--cached", STANDARD], cwd=str(ruled), check=True, capture_output=True)
    commit_only = ["-c", "user.name=h", "-c", "user.email=h@example.com", "commit", "-q", "-m", "out"]
    atrio_paths.run_git(commit_only, cwd=str(ruled), check=True, capture_output=True)
    with pytest.raises(ad.Stop, match="commit it first"):
        replace(ruled, HERE, drop_own=True)


def test_keep_says_which_standard_the_record_now_holds(ruled):
    assert keep(ruled) == ["unchanged  %s (the standard is the release's)" % RECORD_FILE]
    change(ruled)
    assert keep(ruled) == ["written    %s (the standard is the project's own)" % RECORD_FILE]
    assert keep(ruled, LATER) == ["unchanged  %s (the project's own since 2030-01-05)" % RECORD_FILE]
    (ruled / STANDARD).write_bytes((HERE / "STANDARD.md").read_bytes())
    assert keep(ruled) == ["written    %s (the standard is the release's again)" % RECORD_FILE]


GOOD_OWN = {"STANDARD.md": {"date": "2030-01-05", "release": "a" * 64}}


@pytest.mark.parametrize("more", [
    {"rules": None, "own": GOOD_OWN},
    {"rules": {"STANDARD.md": 5}, "own": GOOD_OWN},
    {"own": {"STANDARD.md": {"date": "2030-01-05", "release": 5}}},
])
def test_an_own_key_beside_odd_values_refuses_and_does_not_break_off(ruled, more):
    put(ruled, RECORD_FILE, json.dumps(dict(recorded(ruled), **more)))
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match="the key own can't be read"):
        ad.copy(str(ruled), out=quiet)
    assert snapshot(ruled) == before


def test_drop_own_puts_the_releases_standard_where_the_own_one_is_gone(ruled):
    change(ruled)
    keep(ruled)
    (ruled / STANDARD).unlink()
    replace(ruled, HERE, drop_own=True)
    assert (ruled / STANDARD).read_bytes() == (HERE / "STANDARD.md").read_bytes() and "own" not in recorded(ruled)


def test_a_second_copy_leaves_files_with_other_line_endings_as_they_are(ruled):
    for name in ad.UNIT:
        path = ruled / COPY / name
        data = path.read_bytes()
        unix = data.replace(b"\r\n", b"\n")
        path.write_bytes(unix if b"\r\n" in data else unix.replace(b"\n", b"\r\n"))  # the other kind than here
    before = snapshot(ruled)
    ad.copy(str(ruled), out=quiet)
    assert snapshot(ruled) == before


def test_a_kept_standard_is_the_only_file_that_replace_calls_kept(ruled, tmp_path):
    change(ruled)
    keep(ruled)
    lines = replace(ruled, standard_release(tmp_path, "8.2", b""))
    assert [line.split()[1] for line in lines if line.startswith("kept")] == [STANDARD]
    assert "copied     %smerge.py" % COPY in lines


@pytest.mark.parametrize("record", [{"version": "1"}, {"files": []}])
def test_drift_fails_on_a_record_that_lists_no_files(ruled, record):
    put(ruled, RECORD_FILE, json.dumps(record))
    out = []
    assert not ad.drift(str(ruled), out=out.append)
    assert out[4:] == ["FAIL  %s: absent or unreadable" % RECORD_FILE]


def test_drift_holds_a_file_that_the_record_does_not_name_against_it(ruled):
    rec = recorded(ruled)
    del rec["files"]["merge.py"]
    put(ruled, RECORD_FILE, json.dumps(rec))
    out = []
    assert not ad.drift(str(ruled), out=out.append)
    assert "FAIL  merge.py: differs from the record; equals this skill's" in out


def test_drift_calls_the_standard_alone_the_projects_own(ruled):
    change(ruled)
    keep(ruled)
    out = []
    assert ad.drift(str(ruled), out=out.append)
    assert [line.split()[1] for line in out if "the project's own since" in line] == ["STANDARD.md:"]
    assert "ok    merge.py: equals the record; equals this skill's" in out


def a_folder_for_the_standard(root):
    (root / STANDARD).unlink()
    (root / STANDARD).mkdir()


def test_a_folder_where_the_standard_belongs_is_damage(demo):
    roles(demo)
    a_folder_for_the_standard(demo)
    assert first_lines(demo)[0] == "this project: a mix (damaged: %s)" % STANDARD


def test_a_damaged_values_file_is_named_once(demo):
    roles(demo)
    put(demo, ".claude/atrio/roles.json", "{}")
    line = first_lines(demo)[0]
    assert line.startswith("this project: a mix (damaged: .claude/atrio/roles.json: missing key"), line
    assert line.count("roles.json") == 1 and "nothing was written" not in line


@pytest.mark.parametrize("more, named", [
    ({"integration_branch": SECRET + ".lock"}, "`integration_branch`"), ({"board": "../" + SECRET}, "`board`"),
    ({"paths": {"docs": [SECRET + "\\"]}}, "`paths.docs`"), ({"risky": ["../" + SECRET]}, "`risky`"),
    ({"required_check": [SECRET, "{python}"]}, "`required_check`"),
    ({"paths": {"governing": [VALUES["board"] + "/**"]}}, "`board`"),  # the board's folder must stay a place for docs
    ({"integration_branch": PIECES[0], "protected_branch": PIECES[0]}, "`integration_branch` or `protected_branch`"),
])
def test_drift_names_the_key_of_a_damaged_values_file_and_no_value(demo, more, named):
    roles(demo)
    put(demo, ".claude/atrio/roles.json", json.dumps(dict(VALUES, **more)))
    out = []
    ad.drift(str(demo), out=out.append)
    assert not any(piece in line for piece in PIECES for line in out), out
    assert out[out.index("") + 1] == "this project: a mix (damaged: .claude/atrio/roles.json: %s cannot be taken)" % named
    with pytest.raises(ad.Stop, match="must|bad pattern|are both"):  # who writes the file is still told the reason
        ad.role_values(str(demo))


def test_the_marks_without_one_role_page_are_a_mix(demo):
    roles(demo)
    for rel in ad.role_page_files(str(demo)):
        (demo / rel).unlink()
    assert first_lines(demo)[0].startswith("this project: a mix (missing: a role page")


def test_an_empty_command_before_compacting_is_named_as_a_gauge(theirs):
    put(theirs, ".claude/agents/hooked.md", "---\nhooks:\n  PreCompact:\n    - hooks:\n        - command:\n---\nx\n")
    commit(theirs)
    assert "4. " not in in_the_way(own(theirs))  # nothing in a page is called a gauge: what it is was only guessed
    put(theirs, ".claude/settings.local.json", '{"hooks": {"PreCompact": [{"hooks": [{"type": "command"}]}]}}')
    assert "4. hook 1, in .claude/settings.local.json: a gauge of its own" in in_the_way(own(theirs))


def test_an_empty_group_of_settings_is_still_named(theirs):
    put(theirs, ".claude/settings.json", json.dumps({"env": {}}))
    assert ".claude/settings.json, names only: env" in part(own(theirs), "settings")


def test_a_setting_of_another_shape_than_atrios_is_named(demo):
    roles(demo)
    config = json.loads(read(demo, ".claude/atrio.json"))
    config["write_allowlist"] = "all"
    config["protected_branches"] = 5
    config["integration_branch"] = ["a"]
    config["our_key"] = {"c": 3}
    config["paths"]["docs"] = {"b": 2}
    put(demo, ".claude/atrio.json", json.dumps(config))
    text = part(own(demo), "settings")
    for line in ("write_allowlist: another value", "protected_branches",
                 "integration_branch: another value", "our_key.c", "paths.docs: another value"):
        assert "  %s\n" % line in text, line
    assert "cannot be read" not in text


def test_only_what_is_there_is_said_to_be_unreadable(theirs):
    text = own(theirs)
    assert "cannot be read" not in text and "  the project's own" not in part(text, "pages")
    assert "not there" not in part(text, "pages")


def test_own_in_a_project_without_a_page_says_none(bare):
    assert part(own(bare), "pages").rstrip().split("\n")[-1] == "none"


def test_own_names_as_a_handover_page_only_that_of_a_role(theirs):
    skill_pages(theirs, {"p-tl-oldtonew": OWN_PAGE, "p-tl-reviewer": OWN_PAGE, "notes-oldtonew": OWN_PAGE})
    text = part(own(theirs), "pages")
    assert ".claude/skills/p-tl-oldtonew/SKILL.md: " in text
    assert "p-tl-reviewer" not in text and "notes-oldtonew" not in text


def test_a_page_without_frontmatter_and_another_page_with_this_project_are_compared_whole(demo):
    roles(demo)
    worker = ".claude/agents/demo-worker.md"
    put(demo, TL_PAGE, "Only this.\n## This project\nHere.\n")
    put(demo, worker, read(demo, worker) + "## This project\nOurs.\n")
    text = own(demo)
    assert page_of(text, TL_PAGE).splitlines()[1] == "  not ATRIO's text: line 1"
    size = len(read(demo, worker).splitlines())
    assert page_of(text, worker).splitlines()[1:] == ["  not ATRIO's text: lines %d to %d" % (size - 1, size)]


@pytest.mark.parametrize("rules", [{}, {"STANDARD.md": "a" * 64}])
def test_own_takes_a_record_that_does_not_fit_the_standard_there(ruled, rules):
    put(ruled, RECORD_FILE, json.dumps(dict(recorded(ruled), rules=rules)))
    if rules:
        (ruled / STANDARD).unlink()
    assert "change is not recorded" not in own(ruled)


def test_own_says_nothing_of_a_record_that_is_not_there(ruled):
    assert "the copy's record" not in own(ruled)  # nor of one that can be read
    (ruled / RECORD_FILE).unlink()
    assert "the copy's record" not in own(ruled)


def git_in(root, *args, check=True):
    """With a name of its own: a machine that has none for git refuses to commit and to merge."""
    return atrio_paths.run_git(["-c", "user.name=h", "-c", "user.email=h@example.com"] + list(args), cwd=str(root),
                               check=check, capture_output=True).returncode


def test_own_calls_no_page_held_when_git_cannot_say_whether_it_changed(theirs, monkeypatch):
    real = ad._git
    monkeypatch.setattr(ad, "_git", lambda args, cwd: None if "status" in args else real(args, cwd))
    text = own(theirs)
    assert "held by git" not in part(text, "pages")
    assert ".claude/agents/helper.md: 2 lines, git could not be asked" in text
    assert "1. git could not be asked whether it ignores a role page" in in_the_way(text)


def test_a_page_that_git_calls_clean_is_not_called_changed(theirs):
    """Committed with CRLF, then read in a checkout with the usual setting of Git for Windows."""
    (theirs / ".claude/agents/helper.md").write_bytes(b"one\r\ntwo\r\n")
    git_in(theirs, "-c", "core.autocrlf=false", "add", "-A")
    git_in(theirs, "-c", "core.autocrlf=false", "commit", "-qm", "crlf")
    git_in(theirs, "config", "core.autocrlf", "true")
    assert ".claude/agents/helper.md: 2 lines, held by git\n" in own(theirs)


def test_one_changed_page_of_very_many_is_named(theirs):
    names = [".claude/agents/%s-%03d.md" % ("a" * 100, number) for number in range(300)]  # no command line holds them
    for name in names:
        put(theirs, name, "x\n")
    commit(theirs)
    put(theirs, names[170], "changed\n")
    text = own(theirs)
    assert names[170] + ": 1 line, held by git, with changes that are not committed" in text
    assert text.count("changes that are not committed") == 1 and names[171] + ": 1 line, held by git\n" in text


def test_a_new_page_is_named_where_git_is_set_to_hide_new_files(theirs):
    put(theirs, ".claude/agents/new.md", "x\n")
    git_in(theirs, "config", "status.showUntrackedFiles", "no")
    assert ".claude/agents/new.md: 1 line, not committed" in own(theirs)


def test_a_page_that_was_moved_is_said_by_its_new_name(theirs):
    commit(theirs)
    git_in(theirs, "mv", ".claude/agents/helper.md", ".claude/agents/moved.md")
    assert ".claude/agents/moved.md: 2 lines, staged and never committed" in own(theirs)


def test_own_leaves_gits_index_alone_when_only_the_time_of_a_page_changed(theirs):
    commit(theirs)
    index = theirs / ".git/index"
    os.utime(theirs / ".claude/agents/helper.md", (1000000000, 1000000000))  # git would note the new time there
    before = index.read_bytes()
    assert ".claude/agents/helper.md: 2 lines, held by git\n" in own(theirs)
    assert index.read_bytes() == before


def test_a_page_in_the_middle_of_a_merge_is_not_called_clean(theirs):
    page = ".claude/agents/both.md"
    git_in(theirs, "branch", "side")
    put(theirs, page, "here\n")
    commit(theirs)
    git_in(theirs, "checkout", "-q", "side")
    put(theirs, page, "there\n")
    commit(theirs)
    assert git_in(theirs, "merge", "-q", "-", check=False) == 1  # both added it, so git stops in the middle
    assert page + ": 5 lines, held by git, with changes that are not committed" in own(theirs)


def test_a_page_in_a_repository_of_its_own_is_not_called_held(theirs):
    inner = theirs / ".claude/skills/p-architect"
    put(inner, "SKILL.md", "x\n")
    git_in(inner, "init", "-q")
    git_in(inner, "add", "-A")
    git_in(inner, "commit", "-qm", "inner")
    assert ".claude/skills/p-architect/SKILL.md: 1 line, not committed" in own(theirs)
    git_in(theirs, "add", "-A")  # git takes it as a submodule now
    assert ".claude/skills/p-architect/SKILL.md: 1 line, not held by this repository" in own(theirs)


def test_own_shows_no_change_where_nothing_changed(theirs):
    assert "with changes" not in own(theirs)


def test_an_instruction_file_that_is_not_utf8_is_said_once(theirs):
    (theirs / "CLAUDE.md").write_bytes(b"\xff\n")
    text = in_the_way(own(theirs))
    assert "CLAUDE.md is not strict UTF-8" in text and "CLAUDE.md: not UTF-8" not in text


def test_a_file_that_is_gone_from_the_disk_is_read_from_git_alone(theirs):
    (theirs / ".claude/commands/ship.md").unlink()
    assert "cannot be read" not in in_the_way(own(theirs))


def test_a_link_is_not_followed_for_its_contents(theirs, monkeypatch):
    put(theirs, ".claude/linked.txt", "a \u2014 b\n")  # not committed: only the file on the disk could show the dash
    real = os.path.islink
    monkeypatch.setattr(os.path, "islink", lambda path: str(path).endswith("linked.txt") or real(path))
    assert "linked.txt" not in in_the_way(own(theirs))


def test_a_name_that_the_rules_cannot_place_counts_as_governing(theirs, monkeypatch):
    real = ad._git_list
    monkeypatch.setattr(ad, "_git_list", lambda project, *args: (real(project, *args) or []) + ["a\\..\\b"]
                        if args else real(project, *args))
    assert in_the_way(own(theirs)).strip() == "none of the six things that are looked for"


def test_the_guards_hook_before_compacting_is_no_gauge(theirs):
    put(theirs, ".claude/settings.json", json.dumps({"hooks": hooks(("PreCompact", None, GUARD_COMMAND))}))
    commit(theirs)
    assert "4. " not in in_the_way(own(theirs))


def test_a_copy_says_whether_it_wrote_the_record(project):
    out = []
    ad.copy(str(project), out=out.append)
    assert out[-1].startswith("written    %s (version " % RECORD_FILE)
    out = []
    ad.copy(str(project), out=out.append)
    assert out[-1] == "unchanged  %s" % RECORD_FILE


@pytest.mark.parametrize("record", [None, [], {"rules": []}])
def test_replace_keeps_a_changed_standard_where_the_record_cannot_vouch_for_it(ruled, record):
    change(ruled)
    if record is None:
        (ruled / RECORD_FILE).unlink()
    else:
        put(ruled, RECORD_FILE, json.dumps(record))
    before = snapshot(ruled)
    with pytest.raises(ad.Stop, match="does not record the standard.*Put the record back.*--drop-own") as stopped:
        replace(ruled, HERE)
    assert "`keep`" not in str(stopped.value) and snapshot(ruled) == before  # `keep` needs that record too
    commit(ruled)
    replace(ruled, HERE, drop_own=True)
    assert ad.drift(str(ruled), out=quiet)


def test_two_role_pages_of_three_that_name_the_standard_are_said_so(bare):
    skill_pages(bare, {"p-cto": OLD_PAGE, "p-architect": OLD_PAGE, "p-tl": OWN_PAGE})
    assert first_lines(bare)[0] == "this project: a mix (3 role pages; 2 of them name ATRIO's standard)"


def test_attributes_are_asked_of_instruction_files_alone(theirs):
    put(theirs, ".gitattributes", ".claude/agents/helper.md filter=ours\n")
    commit(theirs)
    assert "has the attribute" not in in_the_way(own(theirs))


def test_two_other_working_copies_are_counted_as_two(theirs, tmp_path):
    for name in ("one", "two"):
        atrio_paths.run_git(["worktree", "add", "-q", "--detach", str(tmp_path / name)], cwd=str(theirs), check=True,
                            capture_output=True)
    assert "6. 2 other working copies: " in in_the_way(own(theirs))


def test_an_empty_settings_file_has_no_name_to_show(theirs):
    put(theirs, ".claude/settings.json", "{}")
    assert "names only" not in part(own(theirs), "settings")
