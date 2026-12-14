"""Tests for tools/atrio_check.py (briefs ceo-trio-20261211-2, lane T, and atrio-20261214-1, lane 1a).

Every test builds a small project in a temporary folder, shaped as /atrio leaves it: the four files of the copy in
`.claude/atrio/tools/`, the canonical hooks, the config. The check runs from this repository's `tools/`, outside the
project, so its canon names the copy's place. One test reads this repository's own hook files, to hold that the
canon is today's hooks here; nothing else reads this checkout. Each line is proved both ways.
"""
import ast
import io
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
    subprocess.run(["git", "init", "-q"], cwd=str(root), check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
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
