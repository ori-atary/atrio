"""Tests for atrio_adopt.py, /atrio's copy, record, compare and arm (brief atrio-20261214-1, lane 1b).

Each test builds a small project in a temporary folder, shaped as /atrio leaves it before the guard step, with
invented names. The arming tests run the copy's own check as a subprocess, as /atrio does.
"""
import collections
import json
import os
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
