"""Tests for tools/atrio_check.py (briefs ceo-trio-20261211-2, lane T, and atrio-20261214-1, lane 1a).

Every test builds a small project in a temporary folder, shaped as /atrio leaves it: the five files of the unit in
`.claude/atrio/tools/`, the canonical hooks, the config. The check runs from this repository's `tools/`, outside the
project, so its canon names the copy's place. One test reads this repository's own hook files, to hold that the
canon is today's hooks here; nothing else reads this checkout. Each line is proved both ways.
"""
import ast
import io
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_check as ck  # noqa: E402
import atrio_paths  # noqa: E402
import merge  # noqa: E402

CONFIG = json.loads((TOOLS / "fixtures" / "atrio_config.json").read_text(encoding="utf-8"))
for _klass, _patterns in merge.REQUIRED_PATTERNS.items():
    CONFIG["paths"][_klass] += [p for p in _patterns if p not in CONFIG["paths"][_klass]]
CONFIG["sub_agents"]["atrio-reviewer"]["no_merge"] = True
ROLES = ("atrio-architect", "atrio-cto", "atrio-tl")
COPY = ".claude/atrio/tools/"
GUARD = COPY + "atrio_guard.py"


def put(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def skill(role, hooks=True, rel=GUARD):
    front = "name: %s\ndescription: >\n  The %s of the project.\n  It does its work.\n" % (role, role)
    return "---\n%s%s---\nBody.\n" % (front, ck.role_hooks(rel, role) + "\n" if hooks else "")


def settings(rel=GUARD, **more):
    return json.dumps(dict({"hooks": {"PreToolUse": [ck.settings_entry(rel)]}}, **more), indent=2) + "\n"


def put_config(root, config):
    put(root, ".claude/atrio.json", json.dumps(config))


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("ATRIO_PY", sys.executable)
    root = tmp_path / "proj"
    root.mkdir()
    atrio_paths.run_git(["init", "-q"], cwd=str(root), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    for name in ck.UNIT:
        put(root, COPY + name, (TOOLS / name).read_text(encoding="utf-8"))
    put_config(root, CONFIG)
    put(root, ".claude/settings.json", settings())
    put(root, ".claude/settings.local.json", json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [
        {"type": "command", "command": "gauge"}]}]}}))
    put(root, ".claude/roleopt.json", json.dumps({"roles": {role: {} for role in ROLES}}))
    for role in ROLES:
        put(root, ".claude/skills/%s/SKILL.md" % role, skill(role))
    put(root, ".claude/skills/%s-oldtonew/SKILL.md" % ROLES[0], "---\nname: x\ndescription: x\n---\nbody\n")
    put(root, ".gitignore", ".claude/atrio/seats/\n")
    return root


def unhook(root):
    """The project as /atrio leaves it before arming: no hook anywhere."""
    put(root, ".claude/settings.json", json.dumps({"permissions": {}}))
    for role in ROLES:
        put(root, ".claude/skills/%s/SKILL.md" % role, skill(role, hooks=False))


def run(root, capsys, *extra):
    code = ck.main(["--project", str(root)] + list(extra))
    return code, capsys.readouterr().out


def line(out, needle):
    found = [entry for entry in out.splitlines() if needle in entry]
    assert len(found) == 1, (needle, out)
    return found[0]


def snapshot(root):
    out = {}
    for base, dirs, files in os.walk(str(root)):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            path = os.path.join(base, name)
            with open(path, "rb") as handle:
                out[os.path.relpath(path, str(root))] = handle.read()
        for name in dirs:
            out[os.path.relpath(os.path.join(base, name), str(root)) + "/"] = b""
    return out


# ------------------------------------------------------------------------------------------------ a whole project

def test_a_project_that_holds_everything_passes_every_line(project, capsys):
    code, out = run(project, capsys)
    assert code == 0, out
    lines = out.splitlines()
    assert lines[-1].startswith("Not checked:")
    assert all(entry.startswith("ok  ") for entry in lines[:-1]), out
    assert len(lines) > 25


def test_it_writes_nothing_into_the_project_and_leaves_no_scratch(project, capsys, tmp_path, monkeypatch):
    scratch = tmp_path / "scratch"
    scratch.mkdir()
    for var in ("TMP", "TEMP", "TMPDIR"):
        monkeypatch.setenv(var, str(scratch))
    import tempfile
    monkeypatch.setattr(tempfile, "tempdir", None)
    before = snapshot(project)
    run(project, capsys)
    run(project, capsys, "--before-arming")
    assert snapshot(project) == before
    assert list(scratch.iterdir()) == []


# ------------------------------------------------------------------- the canon: today's hooks, and the copy's place

def test_the_canon_is_this_repositorys_hooks_today():
    # here the check lives in tools/, so its canon names tools/atrio_guard.py, and the armed files equal it
    repo = TOOLS.parent
    rel = ck.guard_rel(str(repo))
    assert rel == "tools/atrio_guard.py"
    armed = json.loads((repo / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert armed["hooks"]["PreToolUse"] == [ck.settings_entry(rel)]
    config = json.loads((repo / ".claude" / "atrio.json").read_text(encoding="utf-8"))
    for role in sorted(config["write_allowlist"]):
        front = ck._frontmatter(str(repo / ".claude" / "skills" / role / "SKILL.md"))
        named, rest = ck._role_front(front, role)
        assert named and rest == ck.role_hooks(rel, role), role


def test_the_canon_names_the_copys_place_in_an_adopting_project(tmp_path):
    assert ck.guard_rel(str(tmp_path)) == ".claude/atrio/tools/atrio_guard.py"  # the check is outside this project
    assert ck.settings_entry(GUARD)["hooks"][0]["command"] == (
        '"$ATRIO_PY" -I "$CLAUDE_PROJECT_DIR/.claude/atrio/tools/atrio_guard.py" session || exit 2')


def test_the_merge_tools_reader_finds_the_guard_and_its_entry_in_the_canonical_commands():
    # the consult's condition 5: the two tools cannot disagree about the canonical hook
    for rel in (GUARD, "tools/atrio_guard.py"):
        assert merge.hook_scripts(ck.settings_entry(rel)["hooks"][0]["command"])[0] == [(rel, "session")]
        command = re.search(r"command: '(.*)'", ck.role_hooks(rel, "atrio-tl")).group(1)
        assert merge.hook_scripts(command)[0] == [(rel, "role")]


def test_print_hooks_prints_the_canon_and_writing_it_arms_a_project_that_then_passes(project, capsys):
    unhook(project)
    code, out = run(project, capsys, "--print-hooks")
    assert code == 0
    printed = json.loads(out)
    assert printed["guard"] == GUARD and set(printed["role_skill_hooks"]) == set(ROLES)
    # what /atrio does with it: the settings hooks, then each role skill's block after its description
    put(project, ".claude/settings.json", json.dumps({"permissions": {}, "hooks": printed["settings_hooks"]}))
    for role, block in printed["role_skill_hooks"].items():
        text = (project / ".claude" / "skills" / role / "SKILL.md").read_text(encoding="utf-8")
        put(project, ".claude/skills/%s/SKILL.md" % role, text.replace("---\nBody", block + "\n---\nBody"))
    code, out = run(project, capsys)
    assert code == 0, out


def test_the_check_run_from_the_copy_inside_the_project_names_that_copy(project, tmp_path):
    env = dict(os.environ, ATRIO_PY=sys.executable)
    proc = subprocess.run([sys.executable, "-I", str(project / COPY / "atrio_check.py"), "--project", str(project)],
                          env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    out = proc.stdout.decode("utf-8")
    assert proc.returncode == 0, out + proc.stderr.decode("utf-8")
    assert "naming .claude/atrio/tools/atrio_guard.py session: present" in out
    # a copy in another folder of the project names that folder, so this repository's tools/ is the same rule
    other = project / "tools2"
    shutil.copytree(str(project / COPY), str(other))
    proc = subprocess.run([sys.executable, "-I", str(other / "atrio_check.py"), "--project", str(project),
                           "--print-hooks"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    assert json.loads(proc.stdout.decode("utf-8"))["guard"] == "tools2/atrio_guard.py"


# ------------------------------------------------------------------------- the hooks, by equality and nothing else

SETTINGS_LINE = "settings.json PreToolUse hook naming"


@pytest.mark.parametrize("change", [
    lambda s: s.replace("session ||", "subagent ||"),
    lambda s: s.replace("exit 2", "exit 1"),
    lambda s: s.replace('\\"$ATRIO_PY\\"', "$ATRIO_PY"),
    lambda s: s.replace('"matcher": "*"', '"matcher": "Write"'),
    lambda s: s.replace('"onFailure": "block"', '"onFailure": "ignore"'),
    lambda s: s.replace('"shell": "bash"', '"shell": "powershell"'),
], ids=["another-entry", "one-character", "unquoted", "matcher", "on-failure", "shell"])
def test_a_settings_hook_that_is_not_the_canonical_one_fails(project, capsys, change):
    text = (project / ".claude" / "settings.json").read_text(encoding="utf-8")
    assert change(text) != text
    put(project, ".claude/settings.json", change(text))
    code, out = run(project, capsys)
    assert code == 1 and line(out, SETTINGS_LINE).startswith("FAIL") and ck.NOT_CANON in line(out, SETTINGS_LINE)


def test_a_second_pretooluse_entry_or_a_repeated_key_fails_and_other_keys_are_free(project, capsys):
    data = json.loads(settings())
    data["hooks"]["PreToolUse"].append({"matcher": "Bash", "hooks": [{"type": "command", "command": "scan"}]})
    put(project, ".claude/settings.json", json.dumps(data))
    assert line(run(project, capsys)[1], SETTINGS_LINE).startswith("FAIL")
    put(project, ".claude/settings.json", settings().replace('{\n  "hooks"', '{\n  "hooks": {},\n  "hooks"', 1))
    assert "repeats a key" in line(run(project, capsys)[1], "settings.json PreToolUse hook")
    put(project, ".claude/settings.json", "not json")
    assert line(run(project, capsys)[1], "settings.json PreToolUse hook").startswith("FAIL")
    put(project, ".claude/settings.json", settings(permissions={"allow": ["Read"]}, env={"X": "1"}))
    code, out = run(project, capsys)
    assert code == 0, out  # key order, whitespace and other keys are free


@pytest.mark.parametrize("change", [
    lambda s: s.replace("role atrio-tl ||", "role atrio-cto ||"),
    lambda s: s.replace("|SendMessage", ""),
    lambda s: s.replace("atrio_guard.py", "atrio_guard2.py"),
    lambda s: s.replace("description: >\n", "model: opus\ndescription: >\n"),
    lambda s: s.replace("onFailure: block", "onFailure: block\n      extra: 1"),
    lambda s: s.replace("description: >\n  The atrio-tl of the project.\n  It does its work.\n",
                        "description: one line\n"),
    lambda s: s.replace("          shell: bash\n", "          shell: bash \n"),
], ids=["another-role", "short-matcher", "another-script", "another-key", "an-extra-line", "one-line-description",
        "a-trailing-space"])
def test_a_role_skill_that_is_not_the_canonical_one_fails(project, capsys, change):
    path = project / ".claude" / "skills" / "atrio-tl" / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    assert change(text) != text
    put(project, ".claude/skills/atrio-tl/SKILL.md", change(text))
    code, out = run(project, capsys)
    assert code == 1 and line(out, "skills/atrio-tl/SKILL.md").startswith("FAIL"), out
    assert line(out, "skills/atrio-cto/SKILL.md").startswith("ok")


def test_crlf_line_endings_in_a_role_skill_pass(project, capsys):
    path = project / ".claude" / "skills" / "atrio-tl" / "SKILL.md"
    path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    assert line(run(project, capsys)[1], "skills/atrio-tl/SKILL.md").startswith("ok")


def test_a_missing_role_skill_fails(project, capsys):
    (project / ".claude" / "skills" / "atrio-tl" / "SKILL.md").unlink()
    code, out = run(project, capsys)
    assert code == 1 and line(out, "skills/atrio-tl/SKILL.md").startswith("FAIL")


@pytest.mark.parametrize("rel", [".claude/skills/atrio-architect-oldtonew/SKILL.md", ".claude/agents/helper.md"])
def test_a_hook_in_any_other_skill_or_agent_fails(project, capsys, rel):
    assert line(run(project, capsys)[1], "a hook in any other skill").endswith("absent")
    put(project, rel, "---\nname: x\ndescription: x\nhooks:\n  Stop: []\n---\nbody\n")
    code, out = run(project, capsys)
    assert code == 1 and line(out, "a hook in any other skill").startswith("FAIL")
    assert rel.split(".claude/")[1].replace("/SKILL.md", "") in line(out, "a hook in any other skill")


@pytest.mark.parametrize("name", ["settings.json", "settings.local.json"])
def test_disable_all_hooks_fails(project, capsys, name):
    path = project / ".claude" / name
    data = json.loads(path.read_text(encoding="utf-8"))
    data["disableAllHooks"] = True
    put(project, ".claude/" + name, json.dumps(data))
    code, out = run(project, capsys)
    assert code == 1 and line(out, "disableAllHooks").startswith("FAIL") and name in line(out, "disableAllHooks")


# ---------------------------------------------------------------------------------------- the gate before arming

def test_before_arming_passes_only_with_no_hook_yet_and_a_guard_that_answers(project, capsys):
    unhook(project)
    code, out = run(project, capsys, "--before-arming")
    assert code == 0, out
    assert line(out, "PreToolUse hook before arming").endswith("absent")
    code, out = run(project, capsys)  # after arming the same project fails: the hooks are missing
    assert code == 1 and line(out, SETTINGS_LINE).startswith("FAIL")


def test_before_arming_fails_when_a_hook_is_already_written(project, capsys):
    unhook(project)
    put(project, ".claude/skills/atrio-tl/SKILL.md", skill("atrio-tl"))
    code, out = run(project, capsys, "--before-arming")
    assert code == 1 and line(out, "skills/atrio-tl/SKILL.md").startswith("FAIL")
    unhook(project)
    put(project, ".claude/settings.json", settings())
    code, out = run(project, capsys, "--before-arming")
    assert code == 1 and line(out, "PreToolUse hook before arming").startswith("FAIL")


def test_before_arming_fails_on_a_guard_that_does_not_start(project, capsys):
    unhook(project)
    put(project, GUARD, "import sys\nsys.exit(2)\n")
    code, out = run(project, capsys, "--before-arming")
    assert code == 1 and "does not start" in line(out, "guard script: ")


def test_the_two_modes_exclude_each_other_and_a_missing_project_is_a_usage_error(project, tmp_path):
    assert ck.main(["--project", str(project), "--before-arming", "--print-hooks"]) == 2
    assert ck.main(["--project", str(tmp_path / "nowhere")]) == 2


# ------------------------------------------------------------------------------------ each other line, both ways

def test_interpreter_variable_present_and_absent(project, capsys, monkeypatch):
    _code, out = run(project, capsys)
    assert "ATRIO_PY in this environment: present (the interpreter running this check)" in out
    monkeypatch.delenv("ATRIO_PY")
    code, out = run(project, capsys)
    assert code == 1 and line(out, "variable ATRIO_PY").startswith("FAIL")
    monkeypatch.setenv("ATRIO_PY", str(project / GUARD))
    assert "another file than the interpreter" in run(project, capsys)[1]


def test_config_present_and_absent(project, capsys):
    (project / ".claude" / "atrio.json").unlink()
    code, out = run(project, capsys)
    assert code == 1
    assert line(out, ".claude/atrio.json:").startswith("FAIL") and line(out, ".claude/atrio.json:").endswith("absent")
    assert "guard probe calls: did not answer as configured" in out


@pytest.mark.parametrize("name", ck.UNIT)
def test_each_file_of_the_copy_present_and_absent(project, capsys, name):
    assert line(run(project, capsys)[1], COPY + name + ":").endswith("present")
    (project / COPY / name).unlink()
    code, out = run(project, capsys)
    assert code == 1 and line(out, COPY + name + ":").startswith("FAIL")


def test_the_projects_standard_is_held_against_the_record_that_names_it(project, capsys):
    what = "the project's own copy of the standard"
    assert what not in run(project, capsys)[1]  # no record: a project of its own making, or this repository
    put(project, COPY + "upstream.json", json.dumps({"files": {}}))
    code, out = run(project, capsys)
    assert code == 0 and line(out, what).startswith("ok") and "set up before" in line(out, what)
    put(project, COPY + "upstream.json", json.dumps({"files": {}, "rules": {
        "STANDARD.md": hashlib.sha256(b"one\ntwo\n").hexdigest()}}))
    code, out = run(project, capsys)
    assert code == 1 and line(out, what).startswith("FAIL") and "absent" in line(out, what)
    for text, good in (("one\r\ntwo\r\n", True), ("one\ntwo\n", True), ("one\ntwo\nthree\n", False)):
        (project / ".claude/atrio/STANDARD.md").write_bytes(text.encode())
        code, out = run(project, capsys)
        assert (code == 0) is good and line(out, what).startswith("ok" if good else "FAIL"), (text, out)
    assert "differs from its record" in line(out, what)


def test_a_guard_that_starts_and_one_that_does_not(project, capsys):
    assert line(run(project, capsys)[1], "guard script: ").endswith("starts (one harmless call answered)")
    put(project, GUARD, "import sys\nsys.exit(2)\n")
    code, out = run(project, capsys)
    assert code == 1 and "does not start" in line(out, "guard script: ")


def test_a_guard_that_hangs_does_not_start(project, capsys, monkeypatch):
    put(project, GUARD, "import time\ntime.sleep(60)\n")
    monkeypatch.setattr(merge, "GUARD_TIMEOUT", 2)
    code, out = run(project, capsys)
    assert code == 1 and "does not start" in line(out, "guard script: ")


REFUSALS = ("atrio-worker: a governing write", "atrio-reviewer: a write inside", "unnamed type: a CEO-gated write",
            "role atrio-tl: a governing write", "seat: a call from a session")


def test_refusals_show_when_the_guard_refuses_and_fail_when_it_allows_everything(project, capsys):
    _code, out = run(project, capsys)
    for needle in REFUSALS:
        assert line(out, needle).endswith("refused the probe"), needle
    put(project, GUARD, "import sys\nsys.stdin.read()\n")  # allows all
    code, out = run(project, capsys)
    assert code == 1
    for needle in REFUSALS:
        assert line(out, needle).startswith("FAIL") and line(out, needle).endswith("did not refuse the probe"), needle
    assert line(out, "guard script: ").startswith("ok")  # it starts; it just refuses nothing


def test_a_guard_that_refuses_everything_fails_the_allowed_lines(project, capsys):
    deny = {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": "x"}}
    put(project, GUARD, "import sys,json\nsys.stdin.read()\nprint(%r)\n" % json.dumps(deny))
    code, out = run(project, capsys)
    assert code == 1
    assert line(out, "guard script: ").startswith("FAIL")
    assert line(out, "role atrio-tl: an allowlisted write").endswith("did not answer as configured")
    for kind, count in (("session", 9), ("subagent", 9)):
        assert line(out, "%s entry: the merge tool" % kind).endswith("did not answer as configured (%d calls)" % count)


def test_a_session_entry_broken_alone_fails_its_line(project, capsys):
    text = (project / GUARD).read_text(encoding="utf-8")
    broken = text.replace("    found, name = seat_lookup(", "    raise SystemExit(2)\n    found, name = seat_lookup(")
    assert broken != text
    put(project, GUARD, broken)
    code, out = run(project, capsys)
    assert code == 1 and line(out, "session entry: the merge tool").startswith("FAIL")
    assert line(out, "subagent entry: the merge tool").startswith("ok")


def test_a_config_without_the_reviewer_or_worker_entry_fails_those_lines(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    del config["sub_agents"]["atrio-worker"]
    del config["sub_agents"]["atrio-reviewer"]
    put_config(project, config)
    code, out = run(project, capsys)
    assert code == 1
    assert line(out, "sub-agent of the named type: a governing write").startswith("FAIL")
    assert line(out, "sub-agent of the named type: a write inside").startswith("FAIL")
    assert line(out, "the reviewer's entry with its three fields").endswith("absent")


def test_the_reviewer_entry_needs_all_three_fields(project, capsys):
    assert line(run(project, capsys)[1], "the reviewer's entry").endswith("present")
    config = json.loads(json.dumps(CONFIG))
    del config["sub_agents"]["atrio-reviewer"]["no_merge"]
    put_config(project, config)
    assert line(run(project, capsys)[1], "the reviewer's entry").startswith("FAIL")


def test_helper_entries_never_stand_in_for_the_reviewers_entry(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    helper = {"no_merge": True, "write_only_outside_repo": True, "no_commit_or_push": True, "tools": ["Read"]}
    for name in ("atrio-architect-helper", "atrio-cto-helper", "atrio-tl-helper"):
        config["sub_agents"][name] = dict(helper)
    del config["sub_agents"]["atrio-reviewer"]["no_merge"]  # the reviewer's own entry is the one that is short
    put_config(project, config)
    assert line(run(project, capsys)[1], "the reviewer's entry").startswith("FAIL")
    config["sub_agents"]["atrio-reviewer"]["no_merge"] = True
    put_config(project, config)
    assert line(run(project, capsys)[1], "the reviewer's entry").endswith("present")
    assert ck._find_agent(config["sub_agents"], ck.REVIEWER_MARK, "-reviewer") == "atrio-reviewer"
    assert ck._find_agent({"x-helper": dict(helper)}, ck.REVIEWER_MARK, "-reviewer") is None


def test_the_gauge_hook_roleopt_and_ignore_rule_present_and_absent(project, capsys):
    _code, out = run(project, capsys)
    for needle in ("prompt hook of the gauge", "roleopt.json names", "ignore rule for"):
        assert line(out, needle).endswith("present"), needle
    (project / ".claude" / "settings.local.json").unlink()
    put(project, ".claude/roleopt.json", json.dumps({"roles": {"atrio-cto": {}}}))
    (project / ".gitignore").write_text("", encoding="utf-8")
    code, out = run(project, capsys)
    assert code == 1
    for needle in ("prompt hook of the gauge", "roleopt.json names", "ignore rule for"):
        assert line(out, needle).startswith("FAIL") and line(out, needle).endswith("absent"), needle


def test_the_config_patterns_texts_and_merge_keys_present_and_absent(project, capsys):
    assert line(run(project, capsys)[1], "seven path patterns").endswith("present")
    config = json.loads(json.dumps(CONFIG))
    config["paths"]["governing"].remove("**/.mcp.json")
    config["allowed_text"] = {"ranges": "no"}
    put_config(project, config)
    code, out = run(project, capsys)
    assert code == 1
    assert line(out, "seven path patterns").startswith("FAIL") and "**/.mcp.json" in line(out, "seven path patterns")
    assert line(out, "three keys parse").startswith("FAIL")
    config = json.loads(json.dumps(CONFIG))
    config["required_check"] = "pytest"
    put_config(project, config)
    assert "required_check must be" in line(run(project, capsys)[1], "three keys parse")


def test_records_on_another_branch_need_that_branch_in_the_workers_no_push_to(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    config["paths"]["docs"] += ["ops/**"]
    config["records"] = {"branch": "atrio-records", "path": "ops"}
    put_config(project, config)
    code, out = run(project, capsys)
    assert code == 1 and line(out, "records branch atrio-records in the worker's no_push_to").endswith("absent")
    config["sub_agents"]["atrio-worker"]["no_push_to"].append("atrio-records")
    put_config(project, config)
    code, out = run(project, capsys)
    assert code == 0, out
    config.pop("records")
    put_config(project, config)
    assert "records branch" not in run(project, capsys)[1]


# ----------------------------------------------------------------------------------------------- what it never does

def test_the_exit_code_follows_the_lines(project, capsys):
    assert run(project, capsys)[0] == 0
    (project / ".claude" / "roleopt.json").unlink()
    assert run(project, capsys)[0] == 1


def test_no_banned_word_can_be_printed(project, capsys):
    banned = ck.BANNED
    # every string the module holds, but its docstrings and the pattern itself
    tree = ast.parse((TOOLS / "atrio_check.py").read_text(encoding="utf-8"))
    docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    strings = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
               and id(n) not in docs and n.value != banned.pattern]
    assert len(strings) > 30
    for text in strings:
        assert not banned.search(text), text
    outputs = [run(project, capsys)[1], run(project, capsys, "--before-arming")[1]]
    for rel in (".claude/roleopt.json", ".claude/settings.json", GUARD, ".claude/atrio.json"):
        (project / rel).unlink()
        outputs.append(run(project, capsys)[1])
    for out in outputs:
        assert not banned.search(out), out
    with pytest.raises(ValueError):
        ck.Report().add("the hook is active", ck.PRESENT, True)


def test_the_words_are_the_fixed_vocabulary():
    assert set(ck.WORDS) == {"present", "absent", "starts", "does not start", "answers as configured",
                             "did not answer as configured", "refused the probe", "did not refuse the probe"}
    with pytest.raises(ValueError):
        ck.Report().add("x", "verified", True)


def test_it_never_starts_claude_and_never_uses_the_network():
    source = (TOOLS / "atrio_check.py").read_text(encoding="utf-8")
    assert not re.search(r"urllib|socket|http\.client|requests|ftplib|smtplib", source)
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") in ("run", "Popen", "call", "check_output"):
            first = node.args[0] if node.args else None
            if isinstance(first, ast.List) and first.elts and isinstance(first.elts[0], ast.Constant):
                assert first.elts[0].value == "git"  # the only program it names; the guard goes through merge


def test_project_names_are_never_tested_for_banned_words(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    config["write_allowlist"]["active-tl"] = config["write_allowlist"].pop("atrio-tl")
    put_config(project, config)
    put(project, ".claude/skills/active-tl/SKILL.md", skill("active-tl"))
    put(project, ".claude/roleopt.json", json.dumps({"roles": {"atrio-cto": {}, "atrio-architect": {},
                                                               "active-tl": {}}}))
    _code, out = run(project, capsys)
    assert "role active-tl: a governing write: refused the probe" in out, out
    assert "Traceback" not in out


def test_the_worker_and_reviewer_are_found_by_their_fields_not_their_names(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    config["sub_agents"] = {"acme-worker": config["sub_agents"]["atrio-worker"],
                            "acme-reviewer": config["sub_agents"]["atrio-reviewer"]}
    put_config(project, config)
    code, out = run(project, capsys)
    assert code == 0, out
    assert "sub-agent acme-worker: a governing write: refused the probe" in out
    assert "sub-agent acme-reviewer: a write inside the repository: refused the probe" in out


def test_a_refusal_counts_only_when_the_reason_is_the_guards_own(project, capsys):
    real = (project / GUARD).read_text(encoding="utf-8")
    # the real guard, with its reason prefix changed: every refusal now has a reason that is not its own
    put(project, GUARD, real.replace('"atrio guard: (', '"other tool: ('))
    assert '"other tool: (' in (project / GUARD).read_text(encoding="utf-8")
    code, out = run(project, capsys)
    assert code == 1
    for needle in ("a governing write", "a write inside the repository", "a CEO-gated write", "seat: a call"):
        assert any(entry.startswith("FAIL") and needle in entry and entry.endswith("did not refuse the probe")
                   for entry in out.splitlines()), needle


def test_without_the_merge_tool_the_check_prints_a_line_and_exits_1(tmp_path):
    lone = tmp_path / "lone"
    lone.mkdir()
    for name in ("atrio_check.py", "atrio_paths.py"):
        (lone / name).write_text((TOOLS / name).read_text(encoding="utf-8"), encoding="utf-8")
    proc = subprocess.run([sys.executable, "-I", str(lone / "atrio_check.py"), "--project", str(tmp_path)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    out = proc.stdout.decode("utf-8")
    assert proc.returncode == 1 and "FAIL  merge tool beside the check: absent" in out
    assert "Traceback" not in proc.stderr.decode()
    assert out.rstrip().splitlines()[-1].startswith("Not checked:")


def test_a_git_check_that_times_out_is_an_absent_ignore_rule(project, capsys, monkeypatch):
    real = subprocess.run

    def slow(args, *a, **kw):
        if args[:2] == ["git", "check-ignore"]:
            raise subprocess.TimeoutExpired(args, 1)
        return real(args, *a, **kw)

    monkeypatch.setattr(ck.subprocess, "run", slow)
    code, out = run(project, capsys)
    assert code == 1 and line(out, "ignore rule for").endswith("absent")


def test_the_merge_tools_probe_is_the_one_the_check_uses():
    assert ck.merge.run_guard_call is merge.run_guard_call and ck.merge.guard_probe_calls is merge.guard_probe_calls
    source = (TOOLS / "atrio_check.py").read_text(encoding="utf-8")
    assert "sys.executable, \"-I\"" not in source and "subprocess.run([sys.executable" not in source


@pytest.mark.parametrize("key", ['"hooks"', "'hooks'"])
def test_a_quoted_hooks_key_in_another_skill_fails(project, capsys, key):
    put(project, ".claude/skills/helper/SKILL.md", "---\nname: x\ndescription: x\nmetadata: {%s: {Stop: []}}\n---\n"
                                                    "body\n" % key)
    code, out = run(project, capsys)
    assert code == 1 and line(out, "a hook in any other skill").startswith("FAIL")


# ------------------------------------------------------------------------------------------------- --caps mode

def _board(root, state=None, page=None, folder="board"):
    for name, count in (state or {}).items():
        put(root, "%s/state/%s.md" % (folder, name), "x\n" * count)
    if page is not None:
        put(root, "%s/%s" % (folder, ck.PAGE_NAME), "x\n" * page)


def test_caps_a_file_under_its_cap_is_ok_and_one_over_it_warns(tmp_path, capsys):
    _board(tmp_path, {"cto": 150, "tl": 151}, page=60)
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0
    assert line(out, "state/cto.md").startswith("ok") and "150 lines" in line(out, "state/cto.md")
    warn = line(out, "state/tl.md")
    assert warn.startswith("WARN") and "151 lines" in warn and "about 150" in warn
    assert line(out, ck.PAGE_NAME).startswith("ok")


def test_caps_the_page_has_its_own_cap(tmp_path, capsys):
    _board(tmp_path, page=61)
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0
    warn = line(out, ck.PAGE_NAME)
    assert warn.startswith("WARN") and "61 lines" in warn and "about 60" in warn


def test_caps_a_missing_file_is_a_line_and_not_a_failure(tmp_path, capsys):
    _board(tmp_path, {"cto": 5})
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0
    assert "not found" in line(out, ck.PAGE_NAME)


def test_caps_a_missing_board_folder_does_not_crash(tmp_path, capsys):
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and "no board folder" in out


def test_caps_roles_of_the_config_without_a_file_are_listed_as_not_found(project, capsys):
    _board(project, {"cto": 5})
    code, out = run(project, capsys, "--caps")
    assert code == 0
    assert "not found" in line(out, "state/architect.md") and "not found" in line(out, "state/tl.md")


def test_caps_the_board_folder_comes_from_the_configs_records_key(project, capsys):
    config = json.loads(json.dumps(CONFIG))
    config["records"] = {"path": "work/board"}
    put_config(project, config)
    _board(project, {"cto": 151}, folder="work/board")
    code, out = run(project, capsys, "--caps")
    assert code == 0
    assert line(out, "work/board/state/cto.md").startswith("WARN")


def test_caps_a_broken_config_falls_back_to_the_default_folder(tmp_path, capsys):
    put(tmp_path, ".claude/atrio.json", "{not json")
    _board(tmp_path, {"cto": 3})
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and line(out, "board/state/cto.md").startswith("ok")


def test_caps_exit_codes_and_the_usage_error(tmp_path, capsys):
    _board(tmp_path, {"cto": 999}, page=999)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0  # over every cap still exits 0
    capsys.readouterr()
    assert ck.main(["--project", str(tmp_path), "--caps", "--before-arming"]) == 2
    assert ck.main(["--project", str(tmp_path / "nowhere"), "--caps"]) == 2


def test_caps_it_needs_no_merge_tool_and_writes_nothing(tmp_path, capsys, monkeypatch):
    _board(tmp_path, {"cto": 1}, page=1)
    before = snapshot(tmp_path)
    monkeypatch.setattr(ck, "merge", None)
    assert run(tmp_path, capsys, "--caps")[0] == 0
    assert snapshot(tmp_path) == before


def test_caps_the_side_modes_sit_in_one_table():
    assert "caps" in ck.SIDE_MODES and callable(ck.SIDE_MODES["caps"][1])
    assert isinstance(ck.SIDE_MODES["caps"][0], dict)


def test_caps_this_repositorys_own_state_files_are_read_without_error(capsys):
    repo = str(TOOLS.parent)
    assert ck.main(["--project", repo, "--caps"]) == 0  # a file over its cap only warns
    out = capsys.readouterr().out
    assert out.strip() and all(entry[:2] in ("ok", "WA", "--") for entry in out.splitlines())
    assert "board/state/cto.md" in out


def test_caps_the_page_is_named_board_md():
    assert ck.PAGE_NAME == "BOARD.md"


def test_caps_an_unlistable_state_folder_is_not_a_crash(tmp_path, capsys, monkeypatch):
    _board(tmp_path, {"cto": 5}, page=5)

    def broken(path):
        raise PermissionError("no")
    monkeypatch.setattr(ck.os, "listdir", broken)
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and ck.PAGE_NAME in out


def test_caps_any_failure_inside_the_mode_is_one_line_and_exit_0(tmp_path, capsys, monkeypatch):
    def boom(project):
        raise RuntimeError("x")
    monkeypatch.setattr(ck, "caps_lines", boom)
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and out.count("\n") == 1 and "could not be checked" in out and "Traceback" not in out


def test_a_mode_that_takes_an_argument_is_one_function_and_one_entry(tmp_path, capsys, monkeypatch):
    seen = []
    monkeypatch.setitem(ck.SIDE_MODES, "record", ({"metavar": "FILE", "help": "x"},
                                                      lambda project, value: seen.append(value) or 0))
    assert ck.main(["--project", str(tmp_path), "--record", "some.md"]) == 0
    assert seen == ["some.md"]
    assert ck.main(["--project", str(tmp_path), "--record", "a", "--caps"]) == 2  # still one mode at a time
    capsys.readouterr()


def test_caps_lines_are_newlines_and_a_form_feed_or_nel_does_not_split_one(tmp_path):
    path = tmp_path / "f.md"
    path.write_bytes(b"a\x0cb\nc\xc2\x85d\n")
    assert ck._count_lines(str(path)) == 2
    path.write_bytes(b"a\nb")  # a last line with no newline still counts
    assert ck._count_lines(str(path)) == 2
    path.write_bytes(b"")
    assert ck._count_lines(str(path)) == 0
    path.write_bytes(b"x\n" * 70000)  # more than one chunk
    assert ck._count_lines(str(path)) == 70000


def test_caps_a_name_the_console_cannot_encode_is_printed_replaced_and_exits_0(tmp_path, monkeypatch):
    _board(tmp_path, {"cto": 3}, page=2)
    put(tmp_path, "board/state/\u05e9\u05dc\u05d5\u05dd.md", "x\n" * 4)
    raw = io.BytesIO()
    fake = io.TextIOWrapper(raw, encoding="cp1252", write_through=True)
    monkeypatch.setattr(sys, "stdout", fake)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0
    text = raw.getvalue().decode("cp1252")
    assert "Traceback" not in text and "could not be checked" not in text and "\\u05e9\\u05dc\\u05d5\\u05dd" in text
    assert len(text.splitlines()) == 3 and text.count("lines") >= 2  # two state files and the page, one line each


def test_caps_a_print_that_fails_gives_one_line_and_exit_0(tmp_path, capsys, monkeypatch):
    _board(tmp_path, {"cto": 1})
    real, calls = print, []

    def flaky(*args, **kwargs):
        calls.append(args)
        if len(calls) == 1:
            raise OSError("closed")
        real(*args, **kwargs)
    monkeypatch.setattr(ck, "print", flaky, raising=False)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0
    out = capsys.readouterr().out
    assert out.count("\n") == 1 and "could not be checked (OSError)" in out


def test_caps_when_every_print_fails_it_still_exits_0_and_raises_nothing(tmp_path, capsys, monkeypatch):
    """Backlog item 79: the inner guard of the "could not be checked" line. Every print fails, that line's too."""
    _board(tmp_path, {"cto": 1})
    calls = []

    def broken(*args, **kwargs):
        calls.append(args)
        raise OSError("closed")
    monkeypatch.setattr(ck, "print", broken, raising=False)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0
    assert len(calls) == 2  # the first line, then the "could not be checked" line, and no third try
    assert "could not be checked (OSError)" in calls[1][0]
    assert capsys.readouterr().out == ""


def test_caps_an_unencodable_name_is_shown_escaped_and_the_stream_is_left_alone(tmp_path, monkeypatch):
    put(tmp_path, "board/state/\u05e9\u05dc.md", "x\n")
    raw = io.BytesIO()
    fake = io.TextIOWrapper(raw, encoding="cp1252", write_through=True)
    monkeypatch.setattr(sys, "stdout", fake)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0
    assert "\\u05e9\\u05dc.md" in raw.getvalue().decode("cp1252")
    assert fake.errors == "strict"  # the process's stdout is not reconfigured


def test_caps_a_stringio_stdout_works(tmp_path, monkeypatch):
    _board(tmp_path, {"cto": 1})
    out = io.StringIO()
    monkeypatch.setattr(sys, "stdout", out)
    assert ck.main(["--project", str(tmp_path), "--caps"]) == 0
    assert "board/state/cto.md" in out.getvalue()


def _fake_check(extra):
    def check(project, scratch, before=False):
        rep = ck.Report()
        rep.add("a line with a name", ck.PRESENT, True, extra=extra)
        return rep
    return check


def test_the_other_modes_print_an_unencodable_name_escaped_not_as_a_traceback(tmp_path, monkeypatch):
    monkeypatch.setattr(ck, "check", _fake_check("\u05e9\u05dc"))
    raw = io.BytesIO()
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(raw, encoding="cp1252", write_through=True))
    assert ck.main(["--project", str(tmp_path)]) == 0
    assert "[\\u05e9\\u05dc]" in raw.getvalue().decode("cp1252")


def test_the_other_modes_output_for_ascii_names_is_unchanged(tmp_path, monkeypatch):
    monkeypatch.setattr(ck, "check", _fake_check("plain-name"))
    raw = io.BytesIO()
    monkeypatch.setattr(sys, "stdout", io.TextIOWrapper(raw, encoding="cp1252", write_through=True, newline="\n"))
    assert ck.main(["--project", str(tmp_path)]) == 0
    assert raw.getvalue().decode("cp1252") == "ok    a line with a name: present [plain-name]\n" + ck.NOT_CHECKED + "\n"


# ---------------------------------------------------------------------------------------------- --record mode
# One good record per form, and one planted fault per form, each refused (brief atrio-20261214-11, lane R).

HEAD40 = "a" * 40


def _brief(**over):
    parts = {
        "status": "**Status and authority.** New work, asked by the CEO (decisions/x.md). Budget: 5M tokens central. "
                  "Not authorised: any change to the guard.",
        "grounding": "**Grounding.**\n- The check exists (exists: tools/atrio_check.py)\n- A new mode (new)\n"
                     "- It is cheap (inferred from the caps mode; check: read it, the TL)",
        "short": "**The short version.** The CEO gets one check mode.",
        "done": "**Definition of Done.** The mode runs and its tests pass.",
        "out": "**Out of scope.** The standard's text.",
        "decisions": "**Decisions for the CEO.** None.",
    }
    parts.update(over)
    front = "---\nid: atrio-20261299-1\nfrom: CTO\nto: TL\ndate: 2026-12-15\nform: short\nclass: standard\n---\n"
    return front + "# Brief atrio-20261299-1: one check mode\n\n" + "\n\n".join(v for v in parts.values() if v) + "\n"


def _consult(**over):
    parts = {
        "title": "# Consult atrio-20261299-2: is it sound?",
        "asked": "Asked by the CTO on 2026-12-15 under STANDARD section 4 step 1. Request: the brief.",
        "answer": "**The answer.** Yes, build it.",
        "read": "**Read for it.** The standard at abc1234. **Not read:** the code.",
        "who": "## Who decides what\nThe CTO decides the order.",
        "not": "## Not answered here\nNothing.",
        "fwd": "## Forward lines",
        "q": None,
    }
    parts.update(over)
    return "\n\n".join(v for v in parts.values() if v) + "\n"


def _lanes(**over):
    parts = {"title": "# Lanes of brief atrio-20261299-3", "challenge": "**Challenge.** One lane, standard.",
             "states": "## Lane states\nIn flight.",
             "report": "## Report\n- **Definition of Done:** met, the merge.\n- **Merged:** abc1234.\n"
                       "- **Cost:** 4M against 5M, tokens, by part.\n- **Docs made untrue:** none.\n"
                       "- **Findings outside the lanes:** none.\n- **Not done:** nothing."}
    parts.update(over)
    return "\n\n".join(v for v in parts.values() if v) + "\n"


def _review(header=None, **over):
    head = {"brief": "atrio-20261299-4", "branch": "issue/atrio-20261299-4-x", "head": HEAD40, "stage": "2",
            "verdict": "PASS", "must_fix": "[]", "ceo_only": "[]"}
    head.update(header or {})
    parts = {"title": "# Review: issue/atrio-20261299-4-x at aaaaaaaa",
             "does": "**What this change does.** It adds a check.",
             "read": "**Read.** Standard class; a fresh reviewer read the diff.",
             "stage": "**Stage 1, value and placement.** Pass, it belongs in the setup check.",
             "must": "## Must fix\nNone.", "should": "## Should fix", "nice": "## Nice to have",
             "evidence": "## Evidence\n- `12 passed`", "nc": "**Not checked.** The live hook.",
             "verdict": "**Verdict:** PASS, at " + HEAD40 + "."}
    parts.update(over)
    front = "---\n" + "".join("%s: %s\n" % kv for kv in head.items()) + "---\n"
    return front + "\n\n".join(v for v in parts.values() if v) + "\n"


def _go(**over):
    head = {"date": "2026-12-15", "kind": "go", "brief": "atrio-20261299-5", "paths": "[skills/atrio/SKILL.md]",
            "branch": "issue/atrio-20261299-5-x", "head": HEAD40}
    head.update(over)
    return ("---\n" + "".join("%s: %s\n" % kv for kv in head.items() if kv[1] is not None) + "---\n"
            "# The CEO's go\n\n**The CEO's words** (2026-12-15 10:00): \"yes, go on this one\".\n")


def _rec(tmp_path, capsys, text, name="x.md"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8", newline="\n")
    return ck.main(["--project", str(tmp_path), "--record", str(path)]), capsys.readouterr().out


def _brief_file(tmp_path, capsys, text):
    return _rec(tmp_path, capsys, text, "atrio-20261299-1.md")


def _consult_file(tmp_path, capsys, text):
    return _rec(tmp_path, capsys, text, "atrio-20261299-2.md")


def _lanes_file(tmp_path, capsys, text):
    (tmp_path / "atrio-20261299-3").mkdir(exist_ok=True)
    return _rec(tmp_path, capsys, text, "atrio-20261299-3/lanes.md")


@pytest.mark.parametrize("make, run_it", [(_brief, _brief_file), (_consult, _consult_file), (_lanes, _lanes_file),
                                          (_review, _rec), (_go, _rec)])
def test_record_a_good_record_of_each_form_passes(tmp_path, capsys, make, run_it):
    code, out = run_it(tmp_path, capsys, make())
    assert code == 0 and "FAIL" not in out and "holds the form of" in out, out
    assert "Not checked: that anything the record says is true" in out


def test_record_a_brief_fault_is_refused(tmp_path, capsys):
    code, out = _brief_file(tmp_path, capsys, _brief(grounding="**Grounding.**\n- A fact with no mark"))
    assert code == 1 and "exactly one mark" in out and "does not hold the form of a brief" in out


@pytest.mark.parametrize("over, word", [
    ({"done": None}, "Definition of Done: absent"),
    ({"short": "**The short version.**"}, "The short version: empty"),
    ({"status": "**Status and authority.** New work. Budget: 5M tokens."}, "Not authorised"),
    ({"status": "**Status and authority.** New work. Not authorised: x."}, "budget"),
    ({"grounding": "**Grounding.**\n- inferred (inferred from x)"}, "check:"),
    ({"decisions": "**Decisions for the CEO.**\n- Which? Options a, b."}, "Default:"),
    ({"out": "**Out of scope.** <what is not built>"}, "angle brackets"),
])
def test_record_a_brief_each_part_is_held(tmp_path, capsys, over, word):
    code, out = _brief_file(tmp_path, capsys, _brief(**over))
    assert code == 1 and word in out, out


def test_record_a_brief_header_and_class_rules(tmp_path, capsys):
    text = _brief().replace("form: short", "form: short").replace("class: standard", "class: high-assurance")
    assert "never the short form" in _brief_file(tmp_path, capsys, text)[1]
    assert "not the file's name" in _rec(tmp_path, capsys, _brief(), "other.md")[1]
    assert "to: absent" in _brief_file(tmp_path, capsys, _brief().replace("to: TL\n", ""))[1]
    assert "form: absent" in _brief_file(tmp_path, capsys, _brief().replace("form: short\n", ""))[1]
    assert "Hard lines: absent" in _brief_file(tmp_path, capsys, _brief().replace("form: short", "form: full"))[1]


def test_record_a_full_brief_needs_its_five_parts(tmp_path, capsys):
    five = "\n\n".join("**%s.** none." % n for n in ck.BRIEF_FULL)
    good = _brief().replace("form: short", "form: full") + "\n" + five + "\n"
    assert _brief_file(tmp_path, capsys, good)[0] == 0
    code, out = _brief_file(tmp_path, capsys, good.replace("**Weak spots.** none.", ""))
    assert code == 1 and "Weak spots: absent" in out


def test_record_a_brief_warns_without_failing(tmp_path, capsys):
    many = "**Decisions for the CEO.**\n" + "\n".join("- Q%d? Default: a." % i for i in range(4))
    code, out = _brief_file(tmp_path, capsys, _brief(decisions=many))
    assert code == 0 and "WARN" in out and "4 decisions" in out
    code, out = _brief_file(tmp_path, capsys, _brief(out="**Out of scope.** " + "x\n" * 70))
    assert code == 0 and "WARN" in out and "far over" in out


def test_record_a_brief_reads_the_head_and_checks_its_acceptance(tmp_path, capsys):
    ok = ("\n## Product acceptance (CTO), 2026-12-15 10:30\n**Accepted,** on the TL's report `x/tl/report`.\n"
          "- **Met:** all.\n- **Limits accepted:** none.\n- **Spend:** 4M against 5M, tokens.\n"
          "- **Findings filed:** none.\n")
    assert _brief_file(tmp_path, capsys, _brief() + ok)[0] == 0
    assert "carry its time" in _brief_file(tmp_path, capsys, _brief() + ok.replace(" 10:30", ""))[1]
    assert "Spend line" in _brief_file(tmp_path, capsys, _brief() + ok.replace("4M against 5M, tokens", "a lot"))[1]
    assert "report" in _brief_file(tmp_path, capsys, _brief() + ok.replace("on the TL's report `x/tl/report`", "as agreed"))[1]
    # a scope message after the head is not the brief's form
    assert _brief_file(tmp_path, capsys, _brief() + "\n## Scope message\n<anything in angle brackets>\n")[0] == 0


@pytest.mark.parametrize("over, word", [
    ({"asked": "Asked by the CTO under STANDARD section 4."}, "Asked by"),
    ({"answer": None}, "The answer: absent"),
    ({"read": "**Read for it.** The standard."}, "Not read"),
    ({"read": "**Read for it.** The standard. **Not read:**"}, "Not read"),
    ({"who": None}, "Who decides what"),
    ({"not": None, "q": "## Is it sound?\nYes."}, "Not answered here"),
    ({"title": "# Consult atrio-20261299-9: other"}, "not the file's name"),
])
def test_record_a_consult_each_part_is_held(tmp_path, capsys, over, word):
    code, out = _consult_file(tmp_path, capsys, _consult(**over))
    assert code == 1 and word in out, out


def test_record_a_consult_on_a_departure_states_one_of_three(tmp_path, capsys):
    asked = "Asked by the CTO on 2026-12-15 under STANDARD § 2, a departure."
    assert _consult_file(tmp_path, capsys, _consult(asked=asked, answer="**The answer.** Perhaps."))[0] == 1
    assert _consult_file(tmp_path, capsys, _consult(asked=asked, answer="**The answer.** An exception is recorded."))[0] == 0


def test_record_a_lane_file_fault_is_refused(tmp_path, capsys):
    code, out = _lanes_file(tmp_path, capsys, _lanes(challenge=None))
    assert code == 1 and "Challenge: absent" in out
    assert "Lane states" in _lanes_file(tmp_path, capsys, _lanes(states=None))[1]
    assert "Reused: absent" not in _lanes_file(tmp_path, capsys, _lanes())[1]  # the short form has no five parts
    half = _lanes(challenge="**Challenge.** x.\n\n**Reused.** the check.")
    assert "Testing: absent" in _lanes_file(tmp_path, capsys, half)[1]  # a full file holds all five or none
    assert "folder's name" in _rec(tmp_path, capsys, _lanes(), "lanes.md")[1]


@pytest.mark.parametrize("drop", ["Merged", "Cost", "Docs made untrue", "Not done"])
def test_record_a_report_part_missing_is_refused(tmp_path, capsys, drop):
    report = "\n".join(e for e in _lanes().split("\n") if not e.startswith("- **%s:" % drop))
    code, out = _lanes_file(tmp_path, capsys, report)
    assert code == 1 and '"%s": absent' % drop in out


def test_record_a_report_cost_needs_two_numbers_and_a_unit(tmp_path, capsys):
    bad = _lanes().replace("4M against 5M, tokens, by part.", "about four million")
    code, out = _lanes_file(tmp_path, capsys, bad)
    assert code == 1 and "Cost line" in out


def test_record_a_review_header_is_read_as_the_merge_tool_reads_it(tmp_path, capsys):
    assert "does not parse" in _rec(tmp_path, capsys, _review().replace("brief: ", "brief:  x\nbrief: ", 1))[1]
    assert "does not parse" in _rec(tmp_path, capsys, _review(header={"must_fix": "[1, 2"}))[1]
    assert "head is absent" in _rec(tmp_path, capsys, _review(header={"head": "abc"}), "r.md")[1]
    assert "verdict is not one of" in _rec(tmp_path, capsys, _review(header={"verdict": "OK"}))[1]
    code, out = _rec(tmp_path, capsys, _review(header={"must_fix": "[1]"}))  # a PASS with a Must-fix
    assert code == 1 and "does not count it" in out


def test_record_a_review_verdict_and_must_fix_agree_in_header_and_body(tmp_path, capsys):
    code, out = _rec(tmp_path, capsys, _review(verdict="**Verdict:** FAIL, at " + HEAD40 + "."))
    assert code == 1 and "PASS in the header and FAIL in the body" in out
    code, out = _rec(tmp_path, capsys, _review(header={"verdict": "FAIL", "must_fix": "[1, 2]"},
                                               must="## Must fix\n1. a.f:1 fails.",
                                               verdict="**Verdict:** FAIL, at " + HEAD40 + "."))
    assert code == 1 and "Must-fix numbers" in out
    good = _review(header={"verdict": "FAIL", "must_fix": "[1, 2]"}, must="## Must fix\n1. a\n2. b",
                   verdict="**Verdict:** FAIL, at " + HEAD40 + ".")
    assert _rec(tmp_path, capsys, good)[0] == 0
    code, out = _rec(tmp_path, capsys, _review(must="## Must fix\n1. a thing"))  # body names one, header none
    assert code == 1 and "Must-fix numbers" in out


def test_record_a_review_fail_needs_a_must_fix_or_a_stage_1_fail(tmp_path, capsys):
    fail = {"verdict": "FAIL"}
    code, out = _rec(tmp_path, capsys, _review(header=fail, verdict="**Verdict:** FAIL, at " + HEAD40 + "."))
    assert code == 1 and "does not count it" in out  # stage 2, no Must-fix
    stage1 = _review(header={"verdict": "FAIL", "stage": "1"}, verdict="**Verdict:** FAIL, at " + HEAD40 + ".",
                     stage="**Stage 1, value and placement.** Fail, it belongs elsewhere.")
    assert _rec(tmp_path, capsys, stage1)[0] == 0
    code, out = _rec(tmp_path, capsys, stage1.replace("Fail, it", "Pass, it"))
    assert code == 1 and "stage 1" in out


@pytest.mark.parametrize("over, word", [
    ({"does": None}, "What this change does: absent"), ({"read": None}, "Read: absent"),
    ({"stage": None}, "Stage 1"), ({"should": None}, "Should fix"), ({"evidence": "## Evidence"}, "Evidence"),
    ({"nc": None}, "Not checked: absent"), ({"verdict": None}, "Verdict: the closing line"),
    ({"title": "# Review: issue/other at aaaaaaaa"}, "title"),
    ({"verdict": "**Verdict:** PASS."}, "full head"),
])
def test_record_a_review_every_part_is_present(tmp_path, capsys, over, word):
    code, out = _rec(tmp_path, capsys, _review(**over))
    assert code == 1 and word in out, out


def test_record_a_decision_go_and_waiver_are_read_as_the_merge_tool_reads_them(tmp_path, capsys):
    assert "does not count this go" in _rec(tmp_path, capsys, _go(head=None))[1]
    assert "does not count this go" in _rec(tmp_path, capsys, _go(paths="[]"))[1]
    waiver = _go(kind="waiver", finding="1", owner="CEO", reason="accepted")
    assert _rec(tmp_path, capsys, waiver)[0] == 0
    assert "does not count this waiver" in _rec(tmp_path, capsys, _go(kind="waiver"))[1]


def test_record_a_decision_of_another_kind_needs_a_date_and_the_words_quoted(tmp_path, capsys):
    text = "---\ndate: 2026-12-15\nkind: ruling\n---\n# A ruling\n\n**The CEO's words:** \"keep it small, please\".\n"
    assert _rec(tmp_path, capsys, text)[0] == 0
    assert "date" in _rec(tmp_path, capsys, text.replace("2026-12-15", "15 Dec"))[1]
    code, out = _rec(tmp_path, capsys, text.replace("\"keep it small, please\"", "keep it small"))
    assert code == 1 and "not quoted" in out
    assert _rec(tmp_path, capsys, text.replace("\"keep it small, please\"", "").replace("# A ruling", "> keep it small"))[0] == 0


def test_record_an_unknown_form_is_one_line_and_exit_1(tmp_path, capsys):
    code, out = _rec(tmp_path, capsys, "Just some notes.\n")
    assert code == 1 and out.count("\n") == 1 and "no form recognised" in out


def test_record_exit_codes_and_the_usage_error(tmp_path, capsys):
    assert ck.main(["--project", str(tmp_path), "--record", str(tmp_path / "nowhere.md")]) == 2
    assert "no such file" in capsys.readouterr().out
    assert ck.main(["--project", str(tmp_path), "--record"]) == 2
    capsys.readouterr()
    (tmp_path / "bin.md").write_bytes(b"\xff\xfe\x00bad")
    code, out = _rec(tmp_path, capsys, "x")
    assert code == 1
    assert ck.main(["--project", str(tmp_path), "--record", str(tmp_path / "bin.md")]) == 1
    assert "UTF-8" in capsys.readouterr().out


def test_record_it_is_one_table_entry_and_a_form_is_one_row():
    assert callable(ck.SIDE_MODES["record"][1]) and ck.SIDE_MODES["record"][0]["metavar"] == "FILE"
    assert set(ck.FORMS) == {"ask", "request", "brief", "review", "consult", "lanes", "decision", "charter"}


def test_record_a_checker_that_breaks_is_one_line_not_a_traceback(tmp_path, capsys, monkeypatch):
    def boom(text, path):
        raise RuntimeError("x")
    monkeypatch.setitem(ck.FORMS, "brief", ("a brief", boom))
    code, out = _brief_file(tmp_path, capsys, _brief())
    assert code == 1 and "could not be checked" in out and "Traceback" not in out


def test_record_it_writes_nothing(tmp_path, capsys):
    path = tmp_path / "atrio-20261299-1.md"
    path.write_text(_brief(), encoding="utf-8", newline="\n")
    before = snapshot(tmp_path)
    ck.main(["--project", str(tmp_path), "--record", str(path)])
    assert snapshot(tmp_path) == before
    capsys.readouterr()


def test_record_a_name_the_console_cannot_encode_is_shown_escaped(tmp_path, monkeypatch):
    class Narrow(io.StringIO):
        encoding = "ascii"
    out = Narrow()
    monkeypatch.setattr(sys, "stdout", out)
    path = tmp_path / "café.md"
    path.write_text("notes", encoding="utf-8")
    assert ck.main(["--project", str(tmp_path), "--record", str(path)]) == 1
    assert "caf\\xe9" in out.getvalue()


def test_record_a_decision_quote_is_any_text_in_quotes_across_lines_or_a_quote_line(tmp_path, capsys):
    base = "---\ndate: 2026-12-15\nkind: ruling\n---\n# A ruling\n\n**The CEO's words:** %s\n"
    for words in ('"Go"', '"yes, go"', '"keep it\nsmall, and\nplain"', "\u201cgo\u201d"):
        assert _rec(tmp_path, capsys, base % words)[0] == 0, words
    assert _rec(tmp_path, capsys, base % "\n> go")[0] == 0
    for words in ('""', '"  "', "go"):
        assert _rec(tmp_path, capsys, base % words)[0] == 1, words


def test_record_a_byte_order_mark_is_one_fault_and_the_decoding_is_strict(tmp_path, capsys):
    code, out = _rec(tmp_path, capsys, "\ufeff" + _review())
    assert code == 1 and out.count("byte order mark") == 1 and "(1 fault)" in out
    code, out = _rec(tmp_path, capsys, "\ufeff" + _go())
    assert code == 1 and "byte order mark" in out
    assert _rec(tmp_path, capsys, _review())[0] == 0
    (tmp_path / "bad.md").write_bytes(_review().encode("utf-8") + b"\xff")
    assert ck.main(["--project", str(tmp_path), "--record", str(tmp_path / "bad.md")]) == 1
    assert "UTF-8" in capsys.readouterr().out


def test_record_a_fact_or_decision_that_starts_with_bold_text_stays_in_its_part(tmp_path, capsys):
    grounding = "**Grounding.**\n- **The check** exists (exists: tools/atrio_check.py)\n- **A new mode** (new)"
    decisions = "**Decisions for the CEO.**\n- **Which order?** Options a, b. Default: a."
    assert _brief_file(tmp_path, capsys, _brief(grounding=grounding, decisions=decisions))[0] == 0
    code, out = _brief_file(tmp_path, capsys, _brief(decisions="**Decisions for the CEO.**\n- **Which?** Options a, b."))
    assert code == 1 and "Default:" in out
    # a bold part name still ends a part
    code, out = _brief_file(tmp_path, capsys, _brief(short="**The short version.**"))
    assert code == 1 and "The short version: empty" in out


def test_record_the_one_question_consult_may_leave_out_not_answered_here(tmp_path, capsys):
    assert _consult_file(tmp_path, capsys, _consult(**{"not": None}))[0] == 0
    code, out = _consult_file(tmp_path, capsys, _consult(**{"not": None, "q": "## First question\nAnswer."}))
    assert code == 1 and "Not answered here" in out


WRAPPED = "<§4 step 2: a placeholder that starts with a section sign\nand wraps over two lines.>"


def test_record_a_brief_left_with_a_placeholder_in_any_part_fails(tmp_path, capsys):
    five = {n: "**%s.** none." % n for n in ck.BRIEF_FULL}
    for name in ("Hard lines", "Operations and privacy", "Definitions", "Weak spots"):
        parts = dict(five, **{name: "**%s.** %s" % (name, WRAPPED)})
        good = _brief().replace("form: short", "form: full") + "\n" + "\n\n".join(parts.values()) + "\n"
        code, out = _brief_file(tmp_path, capsys, good)
        assert code == 1 and "angle brackets" in out, name
    for key in ("status", "short", "done", "out"):
        label = {"status": "Status and authority. New work. Budget: 5M tokens. Not authorised: x.",
                 "short": "The short version.", "done": "Definition of Done.", "out": "Out of scope."}[key]
        text = _brief(**{key: "**%s** %s" % (label if key == "status" else label, WRAPPED)}) \
            if key != "status" else _brief(status=_brief().split("\n\n")[1] + " " + WRAPPED)
        code, out = _brief_file(tmp_path, capsys, text)
        assert code == 1 and "angle brackets" in out, key
    template_decisions = '**Decisions for the CEO.** <"None", or at most three (§3 CTO). Each: the question,\nthe options, "Default:", why.>'
    code, out = _brief_file(tmp_path, capsys, _brief(decisions=template_decisions))
    assert code == 1 and "angle brackets" in out
    assert _brief_file(tmp_path, capsys, _brief(out="**Out of scope.** The `<file>` and a <file> in prose."))[0] == 0


def test_record_the_acceptance_block_is_checked_for_placeholders(tmp_path, capsys):
    ok = ("\n## Product acceptance (CTO), 2026-12-15 10:30\n**Accepted,** on the TL's report `x/tl/report`.\n"
          "- **Met:** all.\n- **Limits accepted:** none.\n- **Spend:** 4M against 5M, tokens.\n"
          "- **Findings filed:** none.\n")
    assert _brief_file(tmp_path, capsys, _brief() + ok)[0] == 0
    for old, new in (("all.", "<against the outcome.>"), ("Limits accepted:** none.", "Limits accepted:** <each, and by\nwhom (§5).>"),
                     ("Findings filed:** none.", "Findings filed:** <by id.>")):
        code, out = _brief_file(tmp_path, capsys, _brief() + ok.replace(old, new))
        assert code == 1 and "angle brackets" in out, old


def test_record_a_lane_file_left_with_a_placeholder_fails(tmp_path, capsys):
    for kw in ({"challenge": "**Challenge.** " + WRAPPED}, {"states": "## Lane states\n" + WRAPPED}):
        code, out = _lanes_file(tmp_path, capsys, _lanes(**kw))
        assert code == 1 and "angle brackets" in out
    full = _lanes(challenge="**Challenge.** x.\n\n" + "\n".join(
        "**%s.** %s" % (n, WRAPPED if n == "Method and architecture" else "x.") for n in ck.LANE_FULL))
    code, out = _lanes_file(tmp_path, capsys, full)
    assert code == 1 and "angle brackets" in out
    report = _lanes().replace("met, the merge.", WRAPPED)
    assert "angle brackets" in _lanes_file(tmp_path, capsys, report)[1]


def test_record_a_consult_and_a_review_left_with_a_placeholder_fail(tmp_path, capsys):
    assert "angle brackets" in _consult_file(tmp_path, capsys, _consult(answer="**The answer.** " + WRAPPED))[1]
    assert "angle brackets" in _consult_file(tmp_path, capsys, _consult(who="## Who decides what\n" + WRAPPED))[1]
    assert "angle brackets" in _rec(tmp_path, capsys, _review(read="**Read.** " + WRAPPED))[1]
    assert "angle brackets" in _rec(tmp_path, capsys, _review(evidence="## Evidence\n" + WRAPPED))[1]
    assert _rec(tmp_path, capsys, _review(does="**What this change does.** It adds a<=b and a -> b, and <file>."))[0] == 0


def test_record_a_legacy_brief_keeps_its_own_name_and_a_wrapped_not_authorised_passes(tmp_path, capsys):
    assert _rec(tmp_path, capsys, _brief(), "atrio-20261299-1-export.md")[0] == 0
    assert _rec(tmp_path, capsys, _brief(), "atrio-20261299-1.md")[0] == 0
    code, out = _rec(tmp_path, capsys, _brief(), "atrio-20261299-12.md")
    assert code == 1 and "not the file's name" in out
    wrapped = _brief(status="**Status and authority.** New work. Budget: 5M tokens. Not\nauthorised: any change to the guard.")
    assert _brief_file(tmp_path, capsys, wrapped)[0] == 0


def test_record_a_projects_own_layout_for_lane_and_consult_files_passes(tmp_path, capsys):
    assert _rec(tmp_path, capsys, _consult(), "answer-from-the-architect.md")[0] == 0
    assert _rec(tmp_path, capsys, _consult(), "atrio-20261299-2-answer.md")[0] == 0
    code, out = _rec(tmp_path, capsys, _consult(), "atrio-20261299-7.md")  # named as another consult
    assert code == 1 and "not the file's name" in out
    assert _rec(tmp_path, capsys, _lanes(), "lanes-of-3.md")[0] == 0
    (tmp_path / "atrio-20261299-3-export").mkdir()
    assert _rec(tmp_path, capsys, _lanes(), "atrio-20261299-3-export/lanes.md")[0] == 0


def _short_id_brief(ident, title_id):
    return (_brief().replace("id: atrio-20261299-1", "id: " + ident)
            .replace("# Brief atrio-20261299-1:", "# Brief %s:" % title_id))


def test_record_an_id_cut_short_at_a_dash_is_not_the_files_name(tmp_path, capsys):
    cut = _short_id_brief("t-20261201", "t-20261201-1")  # the id lacks its number: the file is t-20261201-1.md
    code, out = _rec(tmp_path, capsys, cut, "t-20261201-1.md")
    assert code == 1 and "not the file's name" in out
    whole = _short_id_brief("t-20261201-1", "t-20261201-1")
    assert _rec(tmp_path, capsys, whole, "t-20261201-1.md")[0] == 0
    # the title's id ends at a colon, a space or the line end, not at a word boundary
    code, out = _rec(tmp_path, capsys, _short_id_brief("t-20261201-1", "t-20261201-1-x"), "t-20261201-1.md")
    assert code == 1 and "the title is not" in out
    # a lane file and a consult cut the same way
    cut_lane = _lanes().replace("brief atrio-20261299-3", "brief atrio-20261299")
    (tmp_path / "atrio-20261299-3").mkdir(exist_ok=True)
    assert "not the folder's name" in _rec(tmp_path, capsys, cut_lane, "atrio-20261299-3/lanes.md")[1]
    cut_consult = _consult().replace("# Consult atrio-20261299-2:", "# Consult atrio-20261299:")
    assert "not the file's name" in _rec(tmp_path, capsys, cut_consult, "atrio-20261299-2.md")[1]


def test_record_a_legacy_name_keeps_passing_and_a_cut_id_of_it_fails(tmp_path, capsys):
    legacy = _short_id_brief("B-7", "B-7")
    assert _rec(tmp_path, capsys, legacy, "B-7-export.md")[0] == 0
    assert _rec(tmp_path, capsys, legacy, "B-7.md")[0] == 0
    code, out = _rec(tmp_path, capsys, _short_id_brief("B", "B"), "B-7-export.md")
    assert code == 1 and "not the file's name" in out


def test_record_a_single_word_placeholder_in_front_matter_or_on_a_heading_is_flagged(tmp_path, capsys):
    code, out = _brief_file(tmp_path, capsys, _brief().replace("class: standard", "class: <class>"))
    assert code == 1 and "angle brackets" in out and "front matter" in out
    code, out = _lanes_file(tmp_path, capsys, _lanes(states="## Lane states\nIn flight.\n\n## <slug>\nx."))
    assert code == 1 and "angle brackets" in out
    assert _lanes_file(tmp_path, capsys, _lanes(states="## Lane states\nIn flight, see <slug> here."))[0] == 0


def test_record_a_less_than_sign_in_prose_is_not_a_placeholder(tmp_path, capsys):
    for prose in ("n<5 so x > 3.", "a < b and c > d.", "x <= y and y -> z, and <file>."):
        assert _brief_file(tmp_path, capsys, _brief(out="**Out of scope.** " + prose))[0] == 0, prose


# backlog item 84, the record check's minors (review issue-atrio-20261214-11-record-2eaf133c)

def test_record_a_name_in_the_ids_shape_is_compared_exactly(tmp_path, capsys):
    """Should fix 1: a name that begins in the id's shape is held to the whole id, and a longer id is no prefix."""
    assert ck._named_by("foo", "foo-bar-20261201-1") is False      # the name is another id, not foo plus a suffix
    assert ck._named_by("t-20261201-1-x", "t-20261201-1-x-y") is True
    assert ck._named_by("t-20261201-1", "t-20261201-1-x") is True
    assert ck._named_by("t-20261201", "t-20261201-1-x") is False
    code, out = _rec(tmp_path, capsys, _short_id_brief("foo", "foo"), "foo-bar-20261201-1.md")
    assert code == 1 and "not the file's name" in out
    assert _rec(tmp_path, capsys, _short_id_brief("t-20261201-1-x", "t-20261201-1-x"), "t-20261201-1-x-y.md")[0] == 0


@pytest.mark.parametrize("prose", ["x <y -> z.", "a <b => c.", "x <y -> z and a <b => c."])
def test_record_an_arrow_closing_a_less_than_is_not_a_placeholder(tmp_path, capsys, prose):
    """Should fix 2: the closing `>` of `->` and `=>` is no placeholder's end (the pattern's lookbehind)."""
    assert _brief_file(tmp_path, capsys, _brief(out="**Out of scope.** " + prose))[0] == 0, prose
    assert not ck._PLACEHOLDER.search(prose)


def test_record_a_placeholder_inside_code_is_the_checks_known_limit(tmp_path, capsys):
    """Code is never read: a record may quote `git diff <recorded HEAD>`. The same text in prose fails."""
    quoted = _brief(out="**Out of scope.** The command `git diff <recorded HEAD>` and nothing else.")
    assert _brief_file(tmp_path, capsys, quoted)[0] == 0
    code, out = _brief_file(tmp_path, capsys, _brief(out="**Out of scope.** <recorded HEAD> and nothing else."))
    assert code == 1 and "angle brackets" in out


def test_record_a_consult_named_consult_and_its_id_passes(tmp_path, capsys):
    """Nice 1: `consult-<id>.md` is the consult's own id with a prefix, not another consult's id."""
    assert _rec(tmp_path, capsys, _consult(), "consult-atrio-20261299-2.md")[0] == 0
    assert _rec(tmp_path, capsys, _consult(), "consult-atrio-20261299-2-answer.md")[0] == 0
    code, out = _rec(tmp_path, capsys, _consult(), "consult-atrio-20261299-7.md")   # another consult's id
    assert code == 1 and "not the file's name" in out


def test_record_the_name_message_reads_right_when_the_id_starts_the_name(tmp_path, capsys):
    """Nice 2: `B-7` starts `B-7-2`, so the message must not say "(or its start)"."""
    code, out = _rec(tmp_path, capsys, _short_id_brief("B-7", "B-7"), "B-7-2.md")
    assert code == 1 and "or its start" not in out
    assert "id B-7 is not the file's name B-7-2 (a name may add to the id a dash and a suffix that does not begin " \
           "with a digit and does not make it another id)" in out


def test_caps_a_front_page_at_the_root_is_held_by_the_same_cap(tmp_path, capsys):
    _board(tmp_path, {"cto": 5})  # no board/BOARD.md
    (tmp_path / ck.PAGE_NAME).write_text("x\n" * 61, encoding="utf-8")
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and line(out, ck.PAGE_NAME).startswith("WARN  %s: 61 lines" % ck.PAGE_NAME)
    assert "board/BOARD.md" not in out
    (tmp_path / ck.PAGE_NAME).write_text("x\n" * 10, encoding="utf-8")
    assert line(run(tmp_path, capsys, "--caps")[1], ck.PAGE_NAME).startswith("ok    BOARD.md: 10 lines, cap about 60")


def test_caps_the_board_page_wins_over_a_root_page_and_neither_is_not_found(tmp_path, capsys):
    _board(tmp_path, {"cto": 5}, page=5)
    (tmp_path / ck.PAGE_NAME).write_text("x\n" * 90, encoding="utf-8")
    out = run(tmp_path, capsys, "--caps")[1]
    assert "ok    board/BOARD.md: 5 lines" in out and "WARN" not in out
    (tmp_path / ck.PAGE_NAME).unlink()
    (tmp_path / "board" / ck.PAGE_NAME).unlink()
    assert "--    board/BOARD.md: not found" in run(tmp_path, capsys, "--caps")[1]


# ------------------------------------------------------------------------------- the charter form (brief -16-2, lane T)

def _charter(**over):
    parts = {"title": "# Charter: Harbor", "confirmed": "Confirmed on 2026-12-17 in the record board/records/start.md. "
             "It changes only on the CEO's recorded word.",
             "What it is": "- A booking tool for harbour pilots (the CEO's words)",
             "For whom": "- Harbour pilots, not shipping agents (the CEO's words)",
             "What \"working\" means": "- A pilot books a slot in under a minute (from the study, confirmed)",
             "Off-limits": "- Unknown: to be settled by the Architect, by the first milestone (backlog 4)",
             "What comes first": "- The first slot booking, items 2 to 4 (the CEO's words)",
             "People": "- The CEO (the CEO's words)",
             "Unknowns": "- Unknown: to be settled by the Architect, by the first milestone (backlog 4)",
             "Changes": "- None yet."}
    parts.update(over)
    out = [parts["title"], "", parts["confirmed"], ""]
    for name in ck.CHARTER_FIELDS:
        if parts.get(name) is not None:
            out += ["## " + name, "", parts[name], ""]
    return "\n".join(out)


def _charter_file(tmp_path, capsys, text):
    return _rec(tmp_path, capsys, text, "CHARTER.md")


def test_record_a_good_charter_passes_and_the_form_is_the_charter(tmp_path, capsys):
    code, out = _charter_file(tmp_path, capsys, _charter())
    assert code == 0 and "holds the form of the project's charter" in out and "FAIL" not in out, out


@pytest.mark.parametrize("over, word", [
    ({"For whom": None}, "For whom: absent"),
    ({"Off-limits": ""}, "Off-limits: empty"),
    ({"What it is": "- A booking tool"}, "without its source mark"),
    ({"What it is": "- <one line, left as the template has it> (the CEO's words)"}, "angle brackets"),
    ({"title": "# Charter:"}, "title"),
    ({"confirmed": "Confirmed. It changes only on the CEO's recorded word."}, "the line under the title"),
    ({"Unknowns": "- Unknown: later"}, "Unknowns:"),
    ({"Changes": "- the page moved"}, "Changes:"),
])
def test_record_a_charter_each_planted_fault_fails(tmp_path, capsys, over, word):
    code, out = _charter_file(tmp_path, capsys, _charter(**over))
    assert code == 1 and word in out and "does not hold the form of the project's charter" in out, out


def test_record_an_over_cap_charter_warns_and_still_passes(tmp_path, capsys):
    code, out = _charter_file(tmp_path, capsys, _charter(**{"What it is": "- A tool (the CEO's words)\n" * 60}))
    assert code == 0 and "WARN" in out and "over the cap of about 60" in out


@pytest.mark.parametrize("header", ["id: atrio-20261299-9", "kind: go", "verdict: PASS"])
def test_record_a_charter_title_under_an_old_forms_header_keeps_the_old_form(header):
    assert ck.record_form("---\n%s\n---\n%s" % (header, _charter())) != "charter"
    assert ck.record_form(_charter()) == "charter"


def test_caps_the_charter_is_held_at_60_lines_a_warning_and_exit_0(tmp_path, capsys):
    _board(tmp_path, {"cto": 5}, page=5)
    assert "CHARTER" not in run(tmp_path, capsys, "--caps")[1]  # a project without one gets no line
    put(tmp_path, "board/CHARTER.md", "x\n" * 60)
    assert line(run(tmp_path, capsys, "--caps")[1], "CHARTER.md").startswith("ok    board/CHARTER.md: 60 lines")
    put(tmp_path, "board/CHARTER.md", "x\n" * 61)
    code, out = run(tmp_path, capsys, "--caps")
    assert code == 0 and line(out, "CHARTER.md").startswith("WARN  board/CHARTER.md: 61 lines")

