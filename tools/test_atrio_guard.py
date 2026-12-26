"""Tests for tools/atrio_guard.py (brief ceo-trio-20261211-1, lane A2)."""
import io
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard as tg  # noqa: E402
from test_atrio_paths import _checkout  # noqa: E402

CONFIG = {
    "integration_branch": "main",
    "paths": {
        "code": ["skills/**/*.py", "install.ps1", "tools/**"],
        "docs": ["README.md", "NOTICE", "docs/**", "board/**"],
        "ceo_gated": ["skills/atrio/STANDARD.md", "skills/*/SKILL.md", "CLAUDE.md", "LICENSE"],
        "governing": [".claude/**"],
    },
    "write_allowlist": {
        "atrio-cto": ["board/BACKLOG.md", "board/briefs/**", "board/decisions/**", "board/state/cto.md", "docs/**"],
        "atrio-architect": ["board/BACKLOG.md", "board/state/architect.md", "docs/**"],
        "atrio-tl": ["board/BACKLOG.md", "board/briefs/**", "board/reviews/**", "board/state/tl.md", "docs/**"],
    },
    "readonly_agent_types": ["Explore", "Plan", "claude-code-guide", "web-fetch"],
    "sub_agents": {
        "atrio-worker": {"no_merge": True, "no_push_to": ["main"], "no_write": "governing"},
        "atrio-reviewer": {"write_only_outside_repo": True, "no_commit_or_push": True},
    },
}
W, R = "atrio-worker", "atrio-reviewer"


@pytest.fixture
def root(tmp_path):
    r = tmp_path / "repo"
    (r / ".git").mkdir(parents=True)
    (r / ".claude" / "atrio" / "seats").mkdir(parents=True)
    (r / ".claude" / "atrio.json").write_text(json.dumps(CONFIG), encoding="utf-8")
    (tmp_path / "outside").mkdir()
    for slug in ("x", "w1"):  # real worktrees: a refusal below them is the rule's own, not the place's
        _checkout(r / ".worktrees" / slug)
    return r


def seat(root, name, session="s1"):
    rec = {"role": name, "skill": "atrio-" + name, "session_id": session, "generation": 1,
           "claimed_at": "2026-12-11T09:30:00Z"}
    (root / ".claude" / "atrio" / "seats" / (name + ".json")).write_text(json.dumps(rec), encoding="utf-8")


def put_config(root, cfg):
    (root / ".claude" / "atrio.json").write_text(json.dumps(cfg), encoding="utf-8")


def call(tool, session="s1", agent=None, cwd=None, **tool_input):
    hook = {"session_id": session, "hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input}
    if cwd is not None:
        hook["cwd"] = str(cwd)
    if agent:
        hook["agent_type"] = agent
        hook["agent_id"] = "a1"
    return hook


def refused(fn, *args):
    with pytest.raises(tg.Refuse) as info:
        fn(*args)
    return str(info.value)


def p(root, tail):
    return str(root) + os.sep + tail.replace("/", os.sep)


# -- role guard: writes ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize("role,seatname,tail", [
    ("atrio-cto", "cto", "board/BACKLOG.md"), ("atrio-cto", "cto", "board/briefs/x/y.md"),
    ("atrio-cto", "cto", "docs/a.md"), ("atrio-architect", "architect", "board/state/architect.md"),
    ("atrio-tl", "tl", "board/reviews/r.md"), ("atrio-tl", "tl", "board/state/tl.md"),
])
def test_role_allowed_writes(root, role, seatname, tail):
    seat(root, seatname)
    for tool in ("Write", "Edit", "MultiEdit"):
        tg.role_decide(role, call(tool, file_path=p(root, tail)), str(root))


@pytest.mark.parametrize("role,seatname,tail,why", [
    ("atrio-cto", "cto", "tools/atrio_guard.py", "allowlist"),
    ("atrio-cto", "cto", "skills/x/y.py", "allowlist"),
    ("atrio-cto", "cto", "board/state/tl.md", "allowlist"),          # another role's state file
    ("atrio-cto", "cto", "board/reviews/r.md", "allowlist"),
    ("atrio-architect", "architect", "board/decisions/d.md", "allowlist"),
    ("atrio-architect", "architect", "board/state/cto.md", "allowlist"),
    ("atrio-tl", "tl", "tools/x.py", "allowlist"),
    ("atrio-tl", "tl", "board/decisions/d.md", "allowlist"),
    ("atrio-tl", "tl", "board/state/cto.md", "allowlist"),
    ("atrio-tl", "tl", "README.md", "allowlist"),
    ("atrio-cto", "cto", "Board/BACKLOG.md", "allowlist"),           # exact case grants
    ("atrio-cto", "cto", "DOCS/a.md", "allowlist"),
    ("atrio-cto", "cto", ".claude/atrio.json", "governing"),
    ("atrio-cto", "cto", ".CLAUDE/settings.json", "governing"),
    ("atrio-tl", "tl", ".claude/skills/atrio-tl/SKILL.md", "governing"),
    ("atrio-tl", "tl", "skills/atrio/STANDARD.md", "CEO-gated"),
    ("atrio-cto", "cto", "CLAUDE.md", "CEO-gated"),
    ("atrio-cto", "cto", "docs/.git/config", "governing"),
    ("atrio-cto", "cto", "docs/x~y.md", "governing"),
])
def test_role_refused_writes(root, role, seatname, tail, why):
    seat(root, seatname)
    assert why in refused(tg.role_decide, role, call("Write", file_path=p(root, tail)), str(root))


def test_role_worktree_paths_are_judged_by_their_name_inside(root):
    seat(root, "tl")
    tg.role_decide("atrio-tl", call("Write", file_path=p(root, ".worktrees/x/docs/a.md")), str(root))
    assert "governing" in refused(tg.role_decide, "atrio-tl",
                                  call("Write", file_path=p(root, ".worktrees/x/.claude/atrio.json")), str(root))
    assert "allowlist" in refused(tg.role_decide, "atrio-tl",
                                  call("Write", file_path=p(root, ".worktrees/x/tools/a.py")), str(root))


def test_role_outside_repo_write_passes(root, tmp_path):
    seat(root, "cto")
    tg.role_decide("atrio-cto", call("Write", file_path=str(tmp_path / "outside" / "m.md")), str(root))


@pytest.mark.parametrize("path", ["docs/a.md", "~/x", "", None, 5, "..\\docs\\a.md"])
def test_role_bad_paths_refused(root, path):
    seat(root, "cto")
    assert "full drive path" in refused(tg.role_decide, "atrio-cto", call("Write", file_path=path), str(root))


def test_role_refuses_missing_or_double_path(root):
    seat(root, "cto")
    assert "path" in refused(tg.role_decide, "atrio-cto", call("Write"), str(root))
    both = call("Write", file_path=p(root, "docs/a.md"), notebook_path=p(root, "docs/b.md"))
    assert "path" in refused(tg.role_decide, "atrio-cto", both, str(root))


def test_notebook_edit_uses_notebook_path(root):
    seat(root, "cto")
    tg.role_decide("atrio-cto", call("NotebookEdit", notebook_path=p(root, "docs/n.ipynb")), str(root))
    refused(tg.role_decide, "atrio-cto", call("NotebookEdit", notebook_path=p(root, "tools/n.ipynb")), str(root))


def test_unknown_role_and_unguarded_tools(root):
    seat(root, "cto")
    refused(tg.role_decide, "atrio-other", call("Write", file_path=p(root, "docs/a")), str(root))
    tg.role_decide("atrio-cto", call("Read", file_path=p(root, "tools/x.py")), str(root))
    tg.role_decide("atrio-cto", call("Grep", pattern="x"), str(root))


# -- role guard: agents ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize("seatname,role", [("cto", "atrio-cto"), ("architect", "atrio-architect")])
def test_cto_and_architect_spawn_only_readonly_types(root, seatname, role):
    seat(root, seatname)
    for ok in ("Explore", "Plan", "claude-code-guide", "web-fetch"):
        tg.role_decide(role, call("Agent", subagent_type=ok, prompt="x"), str(root))
    for bad in ("atrio-worker", "general-purpose", "fork", "explore", "", None):
        assert "read-only" in refused(tg.role_decide, role, call("Agent", subagent_type=bad), str(root))
    assert "read-only" in refused(tg.role_decide, role, call("Agent", prompt="no type"), str(root))
    assert "read-only" in refused(tg.role_decide, role, call("Task", subagent_type="general-purpose"), str(root))


def test_tl_may_spawn_workers_and_reviewers(root):
    seat(root, "tl")
    for t in ("atrio-worker", "atrio-reviewer", "general-purpose"):
        tg.role_decide("atrio-tl", call("Agent", subagent_type=t), str(root))


@pytest.mark.parametrize("bad", [None, "Explore", [1], ["a/../b"]])
def test_agent_refused_when_readonly_list_missing_or_bad(root, bad):
    seat(root, "cto")
    cfg = {k: v for k, v in CONFIG.items() if k != "readonly_agent_types"}
    if bad is not None:
        cfg["readonly_agent_types"] = bad
    put_config(root, cfg)
    refused(tg.role_decide, "atrio-cto", call("Agent", subagent_type="Explore"), str(root))


# -- I8: the seat ----------------------------------------------------------------------------------------------------

def test_seat_missing_tells_the_window_to_type_its_command(root):
    reason = refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, "docs/a.md")), str(root))
    assert "/atrio-cto" in reason and "seat" in reason


def test_replaced_holder_is_refused_and_current_holder_passes(root):
    seat(root, "tl", session="new")
    tg.role_decide("atrio-tl", call("Write", session="new", file_path=p(root, "docs/a.md")), str(root))
    old = call("Write", session="old", file_path=p(root, "docs/a.md"))
    assert "no longer holds" in refused(tg.role_decide, "atrio-tl", old, str(root))
    for hook in (call("Agent", session="old", subagent_type="x"), call("SendMessage", session="old", to="x"),
                 call("Bash", session="old", command="git merge x"),
                 call("PowerShell", session="old", command="git push origin main")):
        assert "no longer holds" in refused(tg.role_decide, "atrio-tl", hook, str(root))


def test_plain_commands_need_no_seat_or_config(root):
    tg.role_decide("atrio-tl", call("Bash", session="old", command="git status"), str(root))
    (root / ".claude" / "atrio.json").unlink()
    tg.role_decide("atrio-tl", call("Bash", session="old", command="ls"), str(root))


@pytest.mark.parametrize("content", ["", "not json", "[]", "null", '{"session_id": ""}', '{"session_id": 5}', "{}"])
def test_invalid_seat_files_are_refused(root, content):
    (root / ".claude" / "atrio" / "seats" / "cto.json").write_text(content, encoding="utf-8")
    assert "seat" in refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, "docs/a.md")), str(root))


@pytest.mark.parametrize("sid", [None, 5, ""])
def test_session_id_missing_or_wrong_type_is_refused(root, sid):
    seat(root, "cto")
    hook = call("Write", file_path=p(root, "docs/a.md"))
    hook["session_id"] = sid
    refused(tg.role_decide, "atrio-cto", hook, str(root))


def test_role_without_a_seat_name_is_refused(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["write_allowlist"]["x-lead"] = ["docs/**"]
    put_config(root, cfg)
    assert "no seat" in refused(tg.role_decide, "x-lead", call("Write", file_path=p(root, "docs/a.md")), str(root))


def _lock_seat_reads(monkeypatch, failures):
    real_open, calls = open, []

    def flaky(path, *a, **k):
        if str(path).endswith("cto.json") and len(calls) < failures:
            calls.append(1)
            raise PermissionError("sharing violation")
        return real_open(path, *a, **k)
    monkeypatch.setattr("builtins.open", flaky)
    monkeypatch.setattr(tg.time, "sleep", lambda s: None)
    return calls


def test_seat_read_retries_a_sharing_error(root, monkeypatch):
    seat(root, "cto")
    calls = _lock_seat_reads(monkeypatch, 2)
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, "docs/a.md")), str(root))
    assert len(calls) == 2


def test_seat_read_gives_up_after_the_tries(root, monkeypatch):
    seat(root, "cto")
    _lock_seat_reads(monkeypatch, 99)
    assert "locked" in refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, "docs/a.md")), str(root))


def test_seat_of_matches_the_gauge_examples():
    assert tg.seat_of("atrio-tl") == "tl"
    assert tg.seat_of("atrio-tl-oldtonew") is None
    assert tg.seat_of("x-lead") is None
    assert tg.seat_of("tl") is None


# -- fail closed on the config ---------------------------------------------------------------------------------------

@pytest.mark.parametrize("content", [None, "", "not json", "[]", "{}", '{"paths": {}}'])
def test_bad_config_refuses_file_writes(root, content):
    seat(root, "cto")
    cfg = root / ".claude" / "atrio.json"
    if content is None:
        cfg.unlink()
    else:
        cfg.write_text(content, encoding="utf-8")
    assert "atrio.json" in refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, "docs/a.md")),
                                  str(root))
    assert "atrio.json" in refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, "docs/a.md")),
                                  str(root))


@pytest.mark.parametrize("mutate", [
    lambda c: c.pop("write_allowlist"),
    lambda c: c.update(write_allowlist=[]),
    lambda c: c["write_allowlist"].pop("atrio-cto"),
    lambda c: c["write_allowlist"].update({"atrio-cto": "docs/**"}),
    lambda c: c["write_allowlist"].update({"atrio-cto": ["docs/"]}),
    lambda c: c["write_allowlist"].update({"atrio-cto": ["d\u00f6cs/**"]}),
])
def test_bad_allowlist_refuses(root, mutate):
    seat(root, "cto")
    cfg = json.loads(json.dumps(CONFIG))
    mutate(cfg)
    put_config(root, cfg)
    refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, "docs/a.md")), str(root))


# -- commands --------------------------------------------------------------------------------------------------------

def flags(command):
    return tg._command_flags(command)


@pytest.mark.parametrize("command", [
    "git merge issue/x", "git -C D:/r merge x", "git -c a=b merge x", "FOO=1 git merge x", "cd x && git merge y",
    "echo a; git merge y", "echo a\ngit merge y", "echo a | git merge y", "git.exe merge y", "/usr/bin/git merge y",
    "bash -c 'git merge y'", 'pwsh -Command "git merge y"', "gh pr merge 5 --squash", "gh -R a/b pr merge 5",
    "python tools/merge.py issue/x", "python D:\\r\\tools\\merge.py x", "command git merge x", "git MERGE x",
    "(git merge x)", "git --no-pager merge x", "& git merge x",
])
def test_command_scanner_sees_merges(command):
    assert flags(command)["merge"], command


MERGE_TOOL_RUNS = [
    "python tools/merge.py b", "python3 tools/merge.py b", "python3.14 tools/merge.py", "py tools/merge.py",
    "python -I tools/merge.py b", "python -X utf8 -I tools/merge.py", '"$PY" -I tools/merge.py b',
    '$DESK_PY tools/merge.py', "./tools/merge.py b", "tools/merge.py", "merge.py", "python D:\\r\\tools\\merge.py x",
    "bash tools/merge.py", "sh -c 'python tools/merge.py b'", "FOO=1 python tools/merge.py",
    "nohup python tools/merge.py",
    "cd x && python tools/merge.py", "python tools/MERGE.PY", "pwsh -File tools/merge.py", "& python tools/merge.py",
    "node tools/merge.py",
]
MERGE_TOOL_MENTIONS = [
    "cat tools/merge.py", "git diff -- tools/merge.py", "git show main:tools/merge.py",
    "git add tools/merge.py tools/test_merge.py", "git commit -m 'fix merge.py'", 'git commit -m "merge.py: refuse x"',
    "grep -n def tools/merge.py", "python -m pytest tools/test_merge.py", "python -c 'import merge'",
    "python tools/test_merge.py", "ls tools/merge.py", "wc -l tools/merge.py", "git log --oneline -- tools/merge.py",
    "echo merge.py", "git checkout main -- tools/merge.py", "python -m py_compile tools/merge.py",
]


@pytest.mark.parametrize("command", MERGE_TOOL_RUNS)
def test_running_the_merge_tool_is_a_merge(command):
    assert flags(command)["merge"], command


@pytest.mark.parametrize("command", MERGE_TOOL_MENTIONS)
def test_naming_the_merge_tool_is_not_a_merge(command):
    assert not flags(command)["merge"], command


@pytest.mark.parametrize("agent", [W, "general-purpose", "made-up-type"])
def test_workers_and_unnamed_types_may_read_and_stage_the_merge_tool_but_not_run_it(root, agent):
    for command in MERGE_TOOL_MENTIONS:
        if command.startswith("git checkout"):
            continue
        tg.subagent_decide(call("Bash", agent=agent, command=command), str(root))
    for command in MERGE_TOOL_RUNS:
        for tool in ("Bash", "PowerShell"):
            refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))


@pytest.mark.parametrize("command", [
    "if true; then git merge y; fi", "for i in 1; do git merge y; done", "{ git merge y; }", "! git merge y",
    "false || { git merge y; }", "if false; then :; else git merge y; fi",
])
def test_command_scanner_sees_through_shell_keywords(command):
    assert flags(command)["merge"], command


def test_ceo_gated_and_governing_reasons_differ(root):
    seat(root, "tl")
    gated = refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, "CLAUDE.md")), str(root))
    governing = refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, ".claude/x")), str(root))
    assert "recorded go" in gated and "/atrio" not in gated
    assert "/atrio" in governing


@pytest.mark.parametrize("command", [
    "git status", "git commit -m 'git merge conflict'", "echo git merge", "git log --merges", "git branch merge-x",
    "ls tools", 'git commit -m "a; git merge b"', "python tools/test_merge.py", "git pull --ff-only",
])
def test_command_scanner_ignores_other_commands(command):
    assert not flags(command)["merge"], command


PUSH_ALLOWED = [
    "git push origin issue/x", "git push -u origin issue/atrio-x", "git push --set-upstream origin issue/x",
    "git push origin issue/x 2>&1", "git push origin issue/x 2>&1 | tail -3", "git push -u origin issue/x > out.txt",
    "git push origin feature_1.2-b", "git -C D:/r/.worktrees/x push origin issue/x", "git -C ../w -c a=b push origin x",
    "cd w && git push -u origin issue/x", "git push origin issue/main-fix", "git push origin mainline",
    "git push origin 'issue/x'", 'git push origin "issue/x"',  # quotes around a plain literal change nothing
]
PUSH_REFUSED = [
    # implicit, and the forms of earlier rounds
    "git push", "git push origin", "git push origin HEAD", "git push -u origin HEAD", "git push origin @",
    "git push --force origin HEAD", "git push --repo r origin HEAD", "git push -o ci.skip origin HEAD",
    "git push 2>&1", "git push 2>&1 | tail -3", "git push origin HEAD 2>&1", "git push -u origin HEAD 2>/dev/null",
    "git push > out.txt", "git push &> log", "git push >> out.txt 2>&1", "git push 2> err.txt",
    "git push origin issue/x HEAD", "git push origin @ x/y", "git push origin *>&1", "git push *>&1",
    # substitution, quoting, refspecs
    "git push -u origin $(git branch --show-current)", 'git push origin "$(git rev-parse --abbrev-ref HEAD)"',
    "git push origin `git branch --show-current`", "git push origin $BRANCH", "git push origin ${B}",
    "git push origin 'issue/x'; git push origin \"$(git rev-parse HEAD)\"",
    "git push origin main", "git push origin MAIN", "git push origin Main", "git push -u origin main",
    "git push origin issue/x:main", "git push origin HEAD:main", "git push origin +main", "git push origin :main",
    "git push origin :", "git push origin issue/x:", "git push origin refs/heads/main", "git push origin refs/heads/x",
    "git push origin head", "git push origin *", "git push origin issue/*", "git push origin issue/x main",
    "git push origin issue/x issue/y",
    # options, remotes, everything
    "git push --all", "git push --mirror origin", "git push --tags", "git push origin --tags",
    "git push --delete origin x",
    "git push -f origin issue/x", "git push --force-with-lease origin issue/x", "git push --force origin issue/x",
    "git push origin issue/x --force", "git push origin -u issue/x", "git push upstream issue/x",
    "git push https://example.invalid/r.git issue/x", "git push . issue/x", "git push -u -f origin issue/x",
    "git push origin -- issue/x", "git push -- origin issue/x", "git push origin -x", "git push origin ../x",
]


@pytest.mark.parametrize("agent", [W, "general-purpose", "made-up-type"])
@pytest.mark.parametrize("command", PUSH_ALLOWED)
def test_the_one_allowed_push_form(root, agent, command):
    for tool in ("Bash", "PowerShell"):
        tg.subagent_decide(call(tool, agent=agent, command=command), str(root))


@pytest.mark.parametrize("agent", [W, "general-purpose", "made-up-type"])
@pytest.mark.parametrize("command", PUSH_REFUSED)
def test_every_other_push_form_is_refused_with_the_allowed_form(root, agent, command):
    for tool in ("Bash", "PowerShell"):
        reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))
        assert "git push [-u] origin <branch>" in reason


def test_a_hook_cwd_does_not_matter_to_a_push(root, tmp_path):
    for cwd in (None, tmp_path, tmp_path / "missing"):
        tg.subagent_decide(call("Bash", agent=W, cwd=cwd, command="git push origin issue/x"), str(root))
        refused(tg.subagent_decide, call("Bash", agent=W, cwd=cwd, command="git push origin HEAD"), str(root))


def test_the_integration_branch_comes_from_the_config(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["integration_branch"] = "Trunk"
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Bash", agent="made-up-type", command="git push origin trunk"), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command="git push origin TRUNK"), str(root))
    tg.subagent_decide(call("Bash", agent=W, command="git push origin issue/x"), str(root))


def test_pushes_are_not_judged_for_an_agent_with_no_push_rule(root):
    tg.subagent_decide(call("Bash", agent=R, command="git status"), str(root))
    refused(tg.subagent_decide, call("Bash", agent=R, command="git push origin issue/x"), str(root))


def test_the_scanner_keeps_only_the_push_arguments():
    assert flags("git push origin main 2>&1")["pushes"] == [["origin", "main"]]
    assert flags("git push 2>&1 && git status")["git"] == {"push", "status"}
    assert flags("git -C d push -u origin x > f")["pushes"] == [["-u", "origin", "x"]]
    assert flags("git push >")["pushes"] == [[]]


# -- the sub-agent guard ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("tail", [".claude/atrio.json", ".claude/agents/x.md", ".worktrees/x/.claude/settings.json",
                                  ".worktrees/x/.CLAUDE/atrio.json", "board/reviews/r.md", "board/decisions/d.md",
                                  ".worktrees/x/board/reviews/r.md", "BOARD/DECISIONS/d.md", ".git/config"])
def test_worker_refused_writes(root, tail):
    reason = refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, tail)), str(root))
    assert ("the record folders" if "/r" in tail or "/d" in tail else "the governing path") in reason


@pytest.mark.parametrize("tail", [".worktrees/x/tools/a.py", ".worktrees/x/docs/a.md", "tools/a.py",
                                  "board/state/tl.md", ".worktrees/x/skills/atrio/SKILL.md",
                                  "skills/atrio/STANDARD.md", "board/briefs/b.md"])
def test_worker_allowed_writes(root, tail):
    tg.subagent_decide(call("Write", agent=W, file_path=p(root, tail)), str(root))
    tg.subagent_decide(call("Edit", agent=W, file_path=p(root, tail)), str(root))


def test_worker_push_refusal_names_the_allowed_form_and_the_protected_branch(root):
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="git push origin main"), str(root))
    assert "git push [-u] origin <branch>" in reason and "not main;" in reason


def test_worker_outside_repo_and_bad_path(root, tmp_path):
    tg.subagent_decide(call("Write", agent=W, file_path=str(tmp_path / "outside" / "a")), str(root))
    assert "full drive path" in refused(tg.subagent_decide, call("Write", agent=W, file_path="a.py"), str(root))


def test_worker_record_folders_follow_config_when_given(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write_paths"] = ["docs/secret/**"]
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, "docs/secret/a.md")), str(root))
    tg.subagent_decide(call("Write", agent=W, file_path=p(root, "board/reviews/r.md")), str(root))


def test_reviewer_writes_only_outside_the_repository(root, tmp_path):
    tg.subagent_decide(call("Write", agent=R, file_path=str(tmp_path / "outside" / "review.md")), str(root))
    for tail in ("docs/a.md", "tools/a.py", ".worktrees/x/tools/a.py", "board/reviews/r.md", ".claude/x"):
        refused(tg.subagent_decide, call("Write", agent=R, file_path=p(root, tail)), str(root))
    refused(tg.subagent_decide, call("Write", agent=R, file_path="rel.md"), str(root))


@pytest.mark.parametrize("command", ["git merge x", "gh pr merge 3", "python tools/merge.py b", "git push origin main",
                                     "git push --all", "git push origin HEAD:main", "cd w && git merge x",
                                     "bash -c 'git push origin main'"])
def test_worker_refused_commands(root, command):
    for tool in ("Bash", "PowerShell"):
        refused(tg.subagent_decide, call(tool, agent=W, command=command), str(root))


@pytest.mark.parametrize("command", ["git push origin issue/x", "git push -u origin issue/x",
                                     "git commit -m 'merge notes'", "git status", "python -m pytest skills tools",
                                     "git fetch origin main", "git log origin/main..HEAD"])
def test_worker_allowed_commands(root, command):
    tg.subagent_decide(call("Bash", agent=W, command=command), str(root))


@pytest.mark.parametrize("command", ["git commit -m x", "git push origin issue/x", "git merge y", "git rebase main",
                                     "git cherry-pick abc", "git -C d commit --amend", "cd x; git push",
                                     "git checkout main", "git reset --hard", "git switch x", "git restore .",
                                     "git stash", "git clean -fd"])
def test_reviewer_refused_commands(root, command):
    refused(tg.subagent_decide, call("Bash", agent=R, command=command), str(root))


@pytest.mark.parametrize("command", ["git diff main...HEAD", "git log -3", "python -m pytest tools", "git status",
                                     "git show HEAD:tools/x.py"])
def test_reviewer_allowed_commands(root, command):
    tg.subagent_decide(call("Bash", agent=R, command=command), str(root))


def test_main_window_and_other_tools_pass(root):
    tg.subagent_decide(call("Write", file_path=p(root, ".claude/atrio.json")), str(root))      # no agent_type
    tg.subagent_decide(call("Read", agent=W, file_path=p(root, ".claude/atrio.json")), str(root))
    tg.subagent_decide(call("Agent", agent=W, subagent_type="x"), str(root))
    tg.subagent_decide(call("Grep", agent="general-purpose", pattern="x"), str(root))


UNNAMED = ["general-purpose", "made-up-type", "Explore", "x"]


@pytest.mark.parametrize("agent", UNNAMED)
@pytest.mark.parametrize("tail", [".claude/atrio.json", ".claude/agents/x.md", ".worktrees/x/.claude/settings.json",
                                  "skills/atrio/STANDARD.md", "CLAUDE.md", "skills/a/SKILL.md", "board/reviews/r.md",
                                  "board/decisions/d.md", ".worktrees/x/board/reviews/r.md", ".git/config"])
def test_unnamed_agent_types_get_the_strictest_file_rules(root, agent, tail):
    reason = refused(tg.subagent_decide, call("Write", agent=agent, file_path=p(root, tail)), str(root))
    assert ("the record folders" if "board/" in tail else "the governing path" if "/." in "/" + tail
            else "the ceo_gated path") in reason


@pytest.mark.parametrize("agent", UNNAMED)
def test_unnamed_agent_types_may_still_write_code_and_docs(root, agent, tmp_path):
    for tail in ("tools/a.py", "docs/a.md", ".worktrees/x/tools/a.py"):
        tg.subagent_decide(call("Write", agent=agent, file_path=p(root, tail)), str(root))
    tg.subagent_decide(call("Write", agent=agent, file_path=str(tmp_path / "outside" / "a")), str(root))


@pytest.mark.parametrize("agent", UNNAMED)
@pytest.mark.parametrize("command", ["git merge x", "gh pr merge 3", "python tools/merge.py b", "cd w && git merge x",
                                     "git push origin main", "git push --all", "git push origin HEAD:main",
                                     "bash -c 'git push origin main'"])
def test_unnamed_agent_types_never_merge_or_push_to_main(root, agent, command):
    for tool in ("Bash", "PowerShell"):
        refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))


@pytest.mark.parametrize("agent", UNNAMED)
def test_unnamed_agent_types_may_run_ordinary_commands(root, agent):
    for command in ("git status", "git push origin issue/x", "git commit -m x", "python -m pytest tools"):
        tg.subagent_decide(call("Bash", agent=agent, command=command), str(root))


def test_unnamed_rules_hold_when_the_integration_branch_is_not_main(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["integration_branch"] = "trunk"
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Bash", agent="made-up-type", command="git push origin trunk"), str(root))
    refused(tg.subagent_decide, call("Bash", agent="made-up-type", command="git push origin main"), str(root))


@pytest.mark.parametrize("entry", ["x", ["a"], {"no_write": 5}, {"no_write": [1]},
                                   {"no_write": "governing", "no_write_paths": ["a/"]}])
def test_malformed_sub_agent_entry_refuses(root, entry):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W] = entry
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, "tools/a.py")), str(root))


def test_missing_sub_agents_section_refuses(root):
    put_config(root, {k: v for k, v in CONFIG.items() if k != "sub_agents"})
    refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, "tools/a.py")), str(root))


# -- the entry point -------------------------------------------------------------------------------------------------

def run(argv, hook, env):
    out, err = io.StringIO(), io.StringIO()
    code = tg.main(argv, hook if isinstance(hook, str) else json.dumps(hook), env, out, err)
    return code, out.getvalue(), err.getvalue()


def test_subagent_entry_ignores_the_main_window_before_the_root_check(root, tmp_path):
    code, out, err = run(["subagent"], call("Write", file_path=p(root, "tools/a.py")),
                         {"CLAUDE_PROJECT_DIR": str(tmp_path / "outside")})
    assert (code, out, err) == (0, "", "")
    code, out, _ = run(["subagent"], call("Write", file_path="x", agent=W), {})
    assert code == 0 and "CLAUDE_PROJECT_DIR" in out


def test_main_allow_deny_and_crash(root):
    seat(root, "cto")
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    assert run(["role", "atrio-cto"], call("Write", file_path=p(root, "docs/a.md")), env) == (0, "", "")
    code, out, _ = run(["role", "atrio-cto"], call("Write", file_path=p(root, "tools/a.py")), env)
    decision = json.loads(out)["hookSpecificOutput"]
    assert code == 0 and decision["permissionDecision"] == "deny" and decision["hookEventName"] == "PreToolUse"
    assert "allowlist" in decision["permissionDecisionReason"]
    for argv, hook in ((["role", "atrio-cto"], "not json"), (["role", "atrio-cto"], "[]"),
                       (["role"], call("Write")), (["bogus"], call("Write")), ([], call("Write")),
                       (["subagent", "x"], call("Write"))):
        code, out, err = run(argv, hook, env)
        assert code == 2 and out == "" and "failed closed" in err, (argv, hook)


def test_main_without_project_dir_denies(root):
    seat(root, "cto")
    code, out, _ = run(["role", "atrio-cto"], call("Write", file_path=p(root, "docs/a.md")), {})
    assert code == 0 and "CLAUDE_PROJECT_DIR" in json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]


def test_main_root_is_not_a_checkout_denies(root, tmp_path):
    code, out, _ = run(["subagent"], call("Write", agent=W, file_path=p(root, "tools/a.py")),
                       {"CLAUDE_PROJECT_DIR": str(tmp_path / "outside")})
    assert code == 0 and "main checkout" in out


def test_run_as_a_script_under_isolated_mode(root):
    seat(root, "cto")
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(root)}
    cmd = [sys.executable, "-I", str(TOOLS / "atrio_guard.py"), "role", "atrio-cto"]

    def go(stdin):
        return subprocess.run(cmd, input=stdin, capture_output=True, text=True, env=env, timeout=60)
    deny = go(json.dumps(call("Write", file_path=p(root, "tools/a.py"))))
    assert deny.returncode == 0 and "deny" in deny.stdout, deny.stderr
    ok = go(json.dumps(call("Write", file_path=p(root, "docs/a.md"))))
    assert ok.returncode == 0 and ok.stdout == "", ok.stderr
    assert go("garbage").returncode == 2


# -- shell writes to a governing path (brief ceo-trio-20261211-4, lane N6) -----------------------------------------------

WRITE_FORMS = [
    "echo x > {t}", "echo x >> {t}", "echo x >{t}", "echo x>>{t}", "echo x 1> {t}", "echo x &> {t}", "echo x 2>{t}",
    "echo x >| {t}", "echo x | tee {t}", "echo x | tee -a {t}", "echo x | tee -a /dev/null {t}",
    "cp /tmp/a {t}", "cp -f /tmp/a {t}", "cp -t {t} /tmp/a", "mv /tmp/a {t}", "mv {t} /tmp/a",
    "install -m 644 /tmp/a {t}", "ln -s /tmp/a {t}", "ln -sf /tmp/a {t}", "sed -i 's/a/b/' {t}",
    "sed -i.bak 's/a/b/' {t}", "sed -ni 's/a/b/p' {t}", "sed --in-place -e 's/a/b/' {t}", "dd if=/tmp/a of={t}",
    "dd of={t} if=/tmp/a", "truncate -s 0 {t}", "touch {t}", "rm {t}", "rm -f {t}", "rm -- {t}",
    "cd x && echo y > {t}", "bash -c 'echo x > {t}'", "FOO=1 tee {t}",
    "Set-Content {t} 'x'", "Set-Content -Path {t} -Value 'x'", "Add-Content -LiteralPath {t} -Value x",
    "'x' | Out-File {t}", "Out-File -FilePath {t}", "New-Item {t} -ItemType File", "New-Item -Path {t} -Force",
    "Copy-Item C:/a.txt {t}", "Copy-Item -Path C:/a.txt -Destination {t}", "Move-Item C:/a.txt {t}",
    "Move-Item {t} C:/a.txt", "Remove-Item {t}", "sc {t} x", "ni {t}",
]
# a governing path at several depths and in several spellings
GOVERNING_TARGETS = [".claude/settings.local.json", "./.claude/settings.local.json", ".claude/atrio.json",
                     ".claude/agents/x.md", "sub/.claude/settings.local.json", "a/b/c/.claude/settings.local.json",
                     ".worktrees/x/.claude/atrio.json", ".worktrees/x/.claude/settings.local.json",
                     "tools/../.claude/atrio.json", ".CLAUDE/Settings.Local.JSON"]


def _forms(root, tail):
    """One tail written as a relative, a Windows, a forward-slash and a Git Bash path."""
    base = str(root)
    forms = [tail, p(root, tail), base.replace("\\", "/") + "/" + tail]
    if os.name == "nt":
        forms.append("/" + base[0].lower() + base[2:].replace("\\", "/") + "/" + tail)
    return forms


@pytest.mark.parametrize("form", WRITE_FORMS)
def test_shell_write_forms_to_governing_paths_are_refused_for_every_guard(root, form):
    for tail in GOVERNING_TARGETS:
        for target in _forms(root, tail):
            for tool in ("Bash", "PowerShell"):
                command = form.format(t=target)
                reasons = [
                    refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root)),
                    refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root)),
                    refused(tg.subagent_decide, call(tool, agent="general-purpose", command=command, cwd=root),
                            str(root)),
                ]
                for reason in reasons:
                    assert "shell command may not write" in reason and "governing" in reason, (command, reason)
                    assert "which checkout" not in reason, (command, reason)


def test_the_refusal_names_the_path_and_the_rule(root):
    reason = refused(tg.role_decide, "atrio-cto", call("Bash", command="echo x > .claude/atrio.json", cwd=root),
                     str(root))
    assert ".claude/atrio.json" in reason and "governing path" in reason and "(I6)" in reason
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="tee sub/.claude/settings.local.json",
                                              cwd=root), str(root))
    assert "sub/.claude/settings.local.json" in reason and "governing file" in reason and "(I6)" in reason


@pytest.mark.parametrize("command", [
    "cat .claude/settings.local.json", "cat .claude/atrio.json | grep x", "grep -r hooks .claude/",
    "cp .claude/atrio.json /tmp/y", "cp .claude/settings.local.json /tmp/y", "cp -r .claude /tmp/backup",
    "head -3 .claude/agents/x.md > /tmp/out.txt", "diff .claude/atrio.json /tmp/y 2>&1", "ls .claude",
    "sed 's/a/b/' .claude/atrio.json", "sed -n 1,3p .claude/atrio.json > /tmp/x", "git diff -- .claude/atrio.json",
    "git status", "echo hi > tools/a.py", "echo hi >> docs/a.md", "touch tools/new.py", "rm tools/old.py",
    "tee /tmp/x < .claude/atrio.json", "wc -l .claude/atrio.json 2>/dev/null", "cp tools/a.py tools/b.py",
    "dd if=.claude/atrio.json of=/tmp/x", "mv tools/a.py tools/b.py", "cp x .", "ln -s ../tools/a.py link",
    "echo '.claude/settings.local.json' > /tmp/notes.txt", "grep settings.local.json docs/a.md",
    "python -m pytest tools -q 2>&1 | tail -3", "git commit -m 'touch .claude/atrio.json in docs'",
    "Get-Content .claude/atrio.json", "Copy-Item .claude/atrio.json C:/tmp/y", "Set-Content tools/a.py 'x'",
    "Get-ChildItem .claude | Out-File C:/tmp/list.txt", "cp $SRC $DEST", "echo x > $OUT",
])
def test_honest_shell_commands_pass(root, command):
    for tool in ("Bash", "PowerShell"):
        tg.role_decide("atrio-tl", call(tool, command=command, cwd=root), str(root))
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))


def test_a_relative_target_is_read_against_the_hooks_cwd(root):
    work = root / ".worktrees" / "w1"
    (work / "tools").mkdir(parents=True)
    refused(tg.subagent_decide, call("Bash", agent=W, command="echo x > .claude/atrio.json", cwd=work), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command="echo x > ../.claude/atrio.json", cwd=work / "tools"),
            str(root))
    tg.subagent_decide(call("Bash", agent=W, command="echo x > a.txt", cwd=work), str(root))
    tg.subagent_decide(call("Bash", agent=W, command="echo x > ../a.txt", cwd=work / "tools"), str(root))


def test_a_settings_local_name_is_refused_outside_the_repository_too(root, tmp_path):
    target = str(tmp_path / "outside" / ".claude" / "settings.local.json")
    refused(tg.role_decide, "atrio-tl", call("Bash", command="echo x > " + target), str(root))
    for agent in (W, R, "general-purpose"):
        refused(tg.subagent_decide, call("Bash", agent=agent, command="tee " + target), str(root))


def test_ceo_gated_shell_writes_are_refused_for_a_role_and_when_the_agent_lists_the_class(root):
    command = "echo x >> CLAUDE.md"
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))
    assert "CEO-gated" in reason and "CLAUDE.md" in reason
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))  # the worker's config: governing only
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Bash", agent=W, command="cp /tmp/a skills/x/SKILL.md", cwd=root), str(root))


def test_the_reviewer_gets_the_protected_classes_for_shell_writes_too(root):
    for command in ("echo x > .claude/atrio.json", "echo x > CLAUDE.md", "tee skills/x/SKILL.md",
                    "Set-Content .claude/agents/x.md 'y'", "echo x > .claude/settings.local.json"):
        for tool in ("Bash", "PowerShell"):
            refused(tg.subagent_decide, call(tool, agent=R, command=command, cwd=root), str(root))
    for command in ("cat .claude/atrio.json", "cp .claude/atrio.json /tmp/y", "echo x > /tmp/review.md",
                    "git diff main...HEAD > /tmp/d.txt"):
        tg.subagent_decide(call("Bash", agent=R, command=command, cwd=root), str(root))


def test_a_broken_config_refuses_a_shell_write_inside_the_repository_only(root):
    (root / ".claude" / "atrio.json").write_text("not json", encoding="utf-8")
    refused(tg.role_decide, "atrio-tl", call("Bash", command="echo x > tools/a.py", cwd=root), str(root))
    tg.role_decide("atrio-tl", call("Bash", command="echo x > /tmp/a.py", cwd=root), str(root))
    tg.role_decide("atrio-tl", call("Bash", command="git status", cwd=root), str(root))


def test_the_hook_main_refuses_a_shell_write_end_to_end(root):
    hook = json.dumps(call("Bash", agent=W, command="echo '{}' > .claude/settings.local.json", cwd=root))
    out, err = io.StringIO(), io.StringIO()
    assert tg.main(["subagent"], hook, {"CLAUDE_PROJECT_DIR": str(root)}, out, err) == 0
    decision = json.loads(out.getvalue())["hookSpecificOutput"]
    assert decision["permissionDecision"] == "deny" and "settings.local.json" in decision["permissionDecisionReason"]


# -- the review's folds: here-documents, worktrees, folders, cd, Tee-Object, the root -------------------------------------

HEREDOC_NOTES = [
    "cat > notes.md <<'EOF'\necho '{}' > .claude/settings.local.json\nEOF",
    "cat > notes.md <<EOF\n> CLAUDE.md is gated\ncp x .claude/atrio.json\nEOF\ngit status",
    "cat >> docs/n.md <<-\"END\"\n\t> .claude/atrio.json\n\tEND\n",
    "cat <<'MSG' | wc -l\nUse tee .claude/atrio.json, not that.\n> .claude/atrio.json\nMSG",
]


@pytest.mark.parametrize("command", HEREDOC_NOTES)
def test_here_document_bodies_are_not_commands(root, command):
    tg.role_decide("atrio-tl", call("Bash", command=command, cwd=root), str(root))
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))


def test_a_command_after_the_here_document_is_still_read(root):
    command = "cat > notes.md <<'EOF'\nquoted\nEOF\necho x > .claude/atrio.json"
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command="cat <<'EOF' > .claude/atrio.json\nx\nEOF", cwd=root),
            str(root))
    tg.subagent_decide(call("Bash", agent=W, command="cat <<< 'x' > a.txt", cwd=root), str(root))


@pytest.mark.parametrize("command", ["rm -rf .worktrees/w1", "rm -rf .worktrees/w1/", "rm -r .WORKTREES/w1",
                                     "Remove-Item -Recurse .worktrees\\w1",
                                     "Remove-Item -Recurse -Force .\\.worktrees\\w1"])
def test_removing_a_worktree_folder_passes(root, command):
    for tool in ("Bash", "PowerShell"):
        tg.role_decide("atrio-tl", call(tool, command=command, cwd=root), str(root))
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["rm -rf .worktrees", "rm -rf .worktrees/w1/.claude", "rm .worktrees/w1/CLAUDE.md"])
def test_other_removals_under_worktrees_are_still_judged(root, command):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))
    assert "which checkout" not in reason


@pytest.mark.parametrize("command", ["rm -rf skills/atrio", "rm -r skills", "mv skills/atrio /tmp/t", "rm -rf skills/other",
                                     "Remove-Item -Recurse skills\\atrio", "Move-Item skills/atrio C:/tmp/t",
                                     "mv .claude /tmp/c", "rm -rf .claude", "del skills\\atrio"])
def test_removing_or_moving_a_folder_that_holds_protected_files_is_refused(root, command):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    for tool in ("Bash", "PowerShell"):
        refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root))
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["rm -rf tools", "rm -rf docs/old", "rm -rf board/x", "mv tools/a.py tools/b.py",
                                     "ls skills/atrio", "cp -r skills/atrio /tmp/t"])
def test_removals_of_unprotected_folders_and_reads_of_protected_ones_pass(root, command):
    tg.role_decide("atrio-tl", call("Bash", command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["rm -rf .", "rm -rf ./", "Remove-Item -Recurse .", "mv . /tmp/r",
                                     "rm -rf {root}", "Remove-Item -Recurse {root}"])
def test_removing_the_repository_root_is_refused(root, command):
    command = command.format(root=str(root))
    for tool in ("Bash", "PowerShell"):
        reason = refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root))
        assert "repository root" in reason
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


def test_the_root_named_as_something_not_removed_passes(root):
    tg.role_decide("atrio-tl", call("Bash", command="cp tools/a.py .", cwd=root), str(root))
    tg.role_decide("atrio-tl", call("Bash", command="ls .; echo x > a.txt", cwd=root), str(root))


@pytest.mark.parametrize("command", ["cd .claude && echo x > atrio.json", "cd .claude; tee settings.json",
                                     "cd /tmp && cd {root}/.claude && echo x > t",
                                     "cd .claude\necho x > atrio.json", "cd {root}/.claude && rm atrio.json",
                                     "Set-Location .claude; Set-Content atrio.json 'x'"])
def test_a_literal_cd_changes_where_a_relative_target_lands(root, command):
    command = command.format(root=str(root).replace("\\", "/"))
    for tool in ("Bash", "PowerShell"):
        refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root))
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


def test_a_cd_to_an_unprotected_folder_and_a_variable_cd_do_not_refuse(root):
    for command in ("cd tools && echo x > a.py", "cd docs; cat ../.claude/atrio.json", "cd $D && echo x > atrio.json",
                    "cd /tmp && echo x > atrio.json"):
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=root), str(root))


def test_tee_object_is_read(root):
    for command in ("'x' | Tee-Object -FilePath .claude/settings.local.json", "Tee-Object .claude/atrio.json",
                    "Get-Date | Tee-Object -FilePath C:/tmp/x.txt -Variable v; Tee-Object -FilePath .claude/atrio.json"):
        refused(tg.subagent_decide, call("PowerShell", agent=W, command=command, cwd=root), str(root))
    tg.subagent_decide(call("PowerShell", agent=W, command="Get-Date | Tee-Object -FilePath C:/tmp/x.txt -Variable v",
                            cwd=root), str(root))


def test_the_name_rule_reason_says_it_covers_the_shell_wherever_the_file_is(root, tmp_path):
    target = str(tmp_path / "outside" / "settings.local.json")
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", command="echo x > " + target), str(root))
    assert "wherever it is" in reason and "file tool" in reason and "/atrio window" in reason


# -- lane N6-tail: mv sources, the cwd note, delimiters, sed scripts, New-Item -Name, shell here-documents --------------

MV_HONEST = ["mv /tmp/notes.md .", "mv /tmp/a.txt ./", "mv -f /tmp/a.txt .", "move C:/tmp/a.txt .",
             "Move-Item -Path C:/tmp/a.txt -Destination .", "Move-Item C:/tmp/a.txt .", "mv tools/a.py tools/b.py",
             "mv -t . /tmp/a.txt", "cd {work} && mv sub/helper.py ."]


@pytest.mark.parametrize("command", MV_HONEST)
def test_a_mv_destination_is_written_not_removed(root, command):
    work = root / ".worktrees" / "w1"
    (work / "sub").mkdir(parents=True, exist_ok=True)
    command = command.format(work=str(work).replace("\\", "/"))
    for tool in ("Bash", "PowerShell"):
        tg.role_decide("atrio-tl", call(tool, command=command, cwd=root), str(root))
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=work), str(root))


def test_a_worker_may_move_a_file_into_a_ceo_gated_folder_it_does_not_replace(root):
    tg.subagent_decide(call("Bash", agent=W, command="mv tools/a.py skills/atrio/", cwd=root), str(root))


@pytest.mark.parametrize("command", ["mv x .claude/", "mv x .claude/atrio.json", "mv -t .claude x", "mv .claude/atrio.json /tmp/y",
                                     "move x .claude\\", "Move-Item x .claude\\", "Move-Item -Path x -Destination .claude/",
                                     "Move-Item -Path .claude/atrio.json -Destination C:/tmp/y", "mv skills/atrio /tmp/t"])
def test_a_mv_into_or_out_of_a_protected_path_is_still_refused(root, command):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    for tool in ("Bash", "PowerShell"):
        refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root))
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


def test_a_refused_relative_name_says_how_it_was_read(root):
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="cd /tmp/s && echo x > .claude/atrio.json",
                                              cwd=root), str(root))
    assert "relative" in reason and "session folder" in reason and str(root) in reason
    assert "`cd`" in reason and "full path" in reason and "scratch" in reason
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="rm -rf .", cwd=root), str(root))
    assert "session folder" in reason


def test_a_refused_full_path_has_no_relative_note(root):
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="echo x > " + p(root, ".claude/atrio.json"),
                                              cwd=root), str(root))
    assert "session folder" not in reason


@pytest.mark.parametrize("command", ["cat > n.md <<'END-NOTE'\necho x > .claude/atrio.json\nEND-NOTE",
                                     "cat > n.md <<END-NOTE\necho x > .claude/atrio.json\nEND-NOTE\ngit status",
                                     "cat > n.md <<-'E.OF'\n\techo x > .claude/atrio.json\n\tE.OF",
                                     "cat > n.md <<\"__x\"\n> CLAUDE.md\n__x"])
def test_here_document_delimiters_may_hold_a_dash_or_a_dot(root, command):
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))


def test_a_command_after_a_dashed_delimiter_is_read(root):
    refused(tg.subagent_decide, call("Bash", agent=W, command="cat <<END-NOTE\nx\nEND-NOTE\necho x > .claude/atrio.json",
                                     cwd=root), str(root))


@pytest.mark.parametrize("command", ["sed -i 's~a/b~c~g' board/BACKLOG.md", "sed -i 's/a/b/' tools/a.py",
                                     "sed -i -e 's~a~b~' tools/a.py", "sed -ni 's/CLAUDE.md/x/p' docs/a.md",
                                     "sed -i.bak '/.claude/d' tools/a.py", "sed -i -f /tmp/script.sed tools/a.py",
                                     "sed --in-place --expression='s~a~b~' tools/a.py"])
def test_a_sed_script_is_not_read_as_a_file(root, command):
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["sed -i 's/a/b/' .claude/atrio.json", "sed -i -e 's~a~b~' .claude/atrio.json",
                                     "sed -ie 's/a/b/' .claude/atrio.json", "sed -i -f /tmp/s.sed .claude/atrio.json",
                                     "sed --in-place --expression=s/a/b/ .claude/atrio.json",
                                     "sed -i 's/a/b/' tools/a.py .claude/atrio.json"])
def test_a_sed_in_place_on_a_protected_file_is_still_refused(root, command):
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["New-Item -Path . -Name CLAUDE.md", "New-Item -Path .claude -Name atrio.json -ItemType File",
                                     "ni -Path .claude -Name x.json", "New-Item -Path . -Name '.claude'",
                                     "Push-Location .claude; Set-Content atrio.json x",
                                     "Push-Location .claude; New-Item -Name atrio.json"])
def test_new_item_name_and_push_location_are_read(root, command):
    refused(tg.role_decide, "atrio-tl", call("PowerShell", command=command, cwd=root), str(root))


def test_new_item_with_a_name_in_an_unprotected_place_passes(root):
    for command in ("New-Item -Path tools -Name a.py", "New-Item -Path C:/tmp -Name CLAUDE.md",
                    "New-Item -Name a.txt", "Push-Location tools; Set-Content a.py x"):
        tg.role_decide("atrio-tl", call("PowerShell", command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["bash <<'EOF'\necho x > .claude/atrio.json\nEOF",
                                     "cat <<EOF | sh\ntee .claude/settings.json\nEOF",
                                     "sh -s <<'EOF'\ncp /tmp/a .claude/x.json\nEOF",
                                     "pwsh -Command - <<'EOF'\nSet-Content .claude/atrio.json x\nEOF",
                                     "bash <<EOF\nrm .claude/atrio.json\nEOF"])
def test_a_here_document_fed_to_a_shell_is_read_as_commands(root, command):
    refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


def test_a_here_document_fed_to_a_shell_with_honest_commands_passes(root):
    tg.role_decide("atrio-tl", call("Bash", command="bash <<'EOF'\necho hi > /tmp/x\ncat .claude/atrio.json\nEOF",
                                       cwd=root), str(root))


# -- lane N6-fix: renames, delimiter edge cases, which shell reads a body --------------------------------------------------

@pytest.mark.parametrize("command", ["Rename-Item skills/atrio atrio-old", "Rename-Item -Path skills\\atrio -NewName atrio-old",
                                     "rni skills/atrio atrio-old", "ren skills\\atrio atrio-old", "rename skills/atrio atrio-old",
                                     "Rename-Item .claude old-claude", "Rename-Item CLAUDE.md OLD.md"])
def test_renaming_a_protected_folder_or_file_is_refused(root, command):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    for tool in ("Bash", "PowerShell"):
        refused(tg.role_decide, "atrio-tl", call(tool, command=command, cwd=root), str(root))
        refused(tg.subagent_decide, call(tool, agent=R, command=command, cwd=root), str(root))
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["Rename-Item tools/a.py b.py", "rni docs/a.md b.md", "ren tools\\a.py b.py"])
def test_renaming_an_unprotected_file_passes(root, command):
    tg.role_decide("atrio-tl", call("PowerShell", command=command, cwd=root), str(root))
    tg.subagent_decide(call("PowerShell", agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["echo $((1<<2)) > .claude/atrio.json", "x=$((1<<2)); echo x > .claude/atrio.json\ny",
                                     "echo $((x<<y))\necho x > .claude/atrio.json",
                                     "cat <<\\EOF\nquoted\nEOF\necho x > .claude/atrio.json",
                                     "cat <<\\END-1\nquoted\nEND-1\necho x > .claude/atrio.json"])
def test_arithmetic_shifts_and_backslash_delimiters_do_not_hide_a_later_write(root, command):
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


def test_a_backslash_delimiter_still_skips_its_body(root):
    tg.subagent_decide(call("Bash", agent=W, command="cat > n.md <<\\EOF\necho x > .claude/atrio.json\nEOF\n", cwd=root),
                       str(root))


def test_a_shell_elsewhere_on_the_line_does_not_make_the_body_commands(root):
    for command in ("bash -c 'echo start' ; cat > n.md <<'EOF'\nmv .claude old\nEOF",
                    "sh -c true && cat > n.md <<'EOF'\nmv .claude old\nEOF",
                    "cat > n.md <<'EOF' ; bash -c true\nmv .claude old\nEOF",
                    "echo hi | cat > n.md <<'EOF'\nmv .claude old\nEOF"):
        tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=root), str(root))


def test_a_shell_fed_by_the_heredoc_or_its_pipe_still_reads_the_body(root):
    for command in ("bash <<'EOF'\nmv .claude old\nEOF", "cat <<'EOF' | bash\nmv .claude old\nEOF",
                    "cat <<EOF | tee /tmp/x | sh\nmv .claude old\nEOF", "echo a; sh <<EOF\nmv .claude old\nEOF"):
        refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


# -- who may start claude (the CEO's ruling, brief ceo-trio-20261211-4, lane N6-fix). The tests only drive the guard
# with hook JSON; none of them starts claude. -----------------------------------------------------------------------

import tempfile  # noqa: E402


@pytest.fixture
def scratch():
    """A folder outside the project's parent: the temp folder itself, not the one pytest's tmp_path lives in."""
    folder = tempfile.mkdtemp(prefix="atrio-scratch-")
    yield Path(folder)
    import shutil
    shutil.rmtree(folder, ignore_errors=True)


CLAUDE_FORMS = ["claude", "claude -p 'hi'", "claude -p hi --max-budget-usd 1", "claude.exe -p hi",
                "/usr/local/bin/claude -p hi", "C:\\Users\\x\\.local\\bin\\claude.exe -p hi",
                "'C:/Program Files/claude/claude.exe' -p hi", "npx @anthropic-ai/claude-code -p hi",
                "npx -y @anthropic-ai/claude-code@latest -p hi", "pnpm dlx @anthropic-ai/claude-code",
                "bash -c 'claude -p hi'", "sh -c \"cd /tmp && claude -p hi\"", "cmd /c claude -p hi",
                "cmd /c \"claude -p hi\"", "pwsh -c claude", "pwsh -Command 'claude -p hi'", "powershell -c claude -p hi",
                "FOO=1 claude -p hi", "env X=1 claude -p hi", "cd /tmp; claude -p hi", "echo a && claude", "echo | claude",
                "& claude -p hi", "& 'C:\\bin\\claude.exe' -p hi", "Start-Process claude", "Start-Process -FilePath claude.exe",
                "Start-Process claude -ArgumentList '-p','hi'", "saps claude", "start claude -p hi", "bash <<'EOF'\nclaude -p hi\nEOF"]


@pytest.mark.parametrize("command", CLAUDE_FORMS)
def test_a_worker_or_a_reviewer_or_any_sub_agent_never_starts_claude(root, command):
    for agent in (W, R, "general-purpose", "made-up-type"):
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
            assert "ruling on Claude starts" in reason and "never start claude" in reason


def test_a_sub_agent_start_is_refused_even_with_the_cap_and_a_scratch_folder(root, scratch):
    command = "cd %s && claude -p hi --max-budget-usd 1" % str(scratch).replace("\\", "/")
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=scratch), str(root))
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W] = {}
    put_config(root, cfg)  # whatever the entry says
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=scratch), str(root))


@pytest.mark.parametrize("command", CLAUDE_FORMS)
def test_the_cto_and_the_architect_never_start_claude(root, scratch, command):
    for role in ("atrio-cto", "atrio-architect"):
        reason = refused(tg.role_decide, role, call("Bash", command=command, cwd=scratch), str(root))
        assert "ruling on Claude starts" in reason
    refused(tg.role_decide, "atrio-cto",
            call("Bash", command="claude -p hi --max-budget-usd 2", cwd=scratch), str(root))


def sc(scratch):
    return str(scratch).replace("\\", "/")


def test_the_tl_may_start_the_capped_form_in_a_scratch_fixture(root, scratch):
    for command in ("claude -p 'hi' --max-budget-usd 1", "claude --max-budget-usd 0.5 -p hi",
                    "claude --print --max-budget-usd=2 hi", "claude.exe -p hi --max-budget-usd 1.25",
                    "cd %s && claude -p hi --max-budget-usd 1" % sc(scratch),
                    "cd /nowhere; cd %s; claude -p hi --max-budget-usd 1" % sc(scratch),
                    "bash -c 'cd %s && claude -p hi --max-budget-usd 1'" % sc(scratch),
                    "cd %s && claude -p hi --max-budget-usd 1 --add-dir %s" % (sc(scratch), sc(scratch))):
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    tg.role_decide("atrio-tl", call("Bash", command="cd %s && claude -p hi --max-budget-usd 1" % sc(scratch),
                                       cwd=root), str(root))  # the window sits in the project; the cd moves it out
    tg.role_decide("atrio-tl", call("PowerShell", command="Set-Location %s; & claude -p hi --max-budget-usd 1"
                                       % sc(scratch), cwd=root), str(root))


@pytest.mark.parametrize("command", ["claude", "claude -p hi", "claude --max-budget-usd 1", "claude hi --max-budget-usd 1",
                                     "claude -p hi --max-budget-usd 0", "claude -p hi --max-budget-usd -3",
                                     "claude -p hi --max-budget-usd abc", "claude -p hi --max-budget-usd inf",
                                     "claude -p hi --max-budget-usd", "claude --version", "claude mcp list"])
def test_the_tl_may_not_start_claude_without_the_cap(root, scratch, command):
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    assert "max-budget-usd" in reason and "ruling on Claude starts" in reason


def test_the_tl_may_not_start_claude_outside_a_scratch_fixture(root, scratch, tmp_path):
    capped = "claude -p hi --max-budget-usd 1"
    sibling = tmp_path / "sibling"
    sibling.mkdir()
    inside = root / "tools"
    inside.mkdir()
    worktree = root / ".worktrees" / "w1"
    for folder in (root, inside, worktree, tmp_path, sibling, tmp_path.parent):
        reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=capped, cwd=folder), str(root))
        assert "scratch fixture" in reason and "ruling on Claude starts" in reason
    for command in ("cd %s && %s" % (str(root).replace("\\", "/"), capped), "cd %s && %s" % (str(tmp_path).replace("\\", "/"), capped),
                    "pushd %s; %s" % (str(sibling).replace("\\", "/"), capped),
                    "cd %s && cd %s && %s" % (sc(scratch), str(root).replace("\\", "/"), capped),
                    "cd $WORK && " + capped, "cd && " + capped, "cd ~ && " + capped, "cd - && " + capped):
        refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command="cd tools && " + capped, cwd=root), str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command=capped), str(root))  # no cwd: cannot prove it
    refused(tg.role_decide, "atrio-tl", call("PowerShell", command="Set-Location %s; & %s"
                                                % (str(root).replace("\\", "/"), capped), cwd=scratch), str(root))


def test_the_scratch_definition_is_outside_the_parent_and_not_above_it(root, tmp_path, scratch):
    assert tg.is_scratch(str(scratch), str(root))
    assert not tg.is_scratch(str(root), str(root))
    assert not tg.is_scratch(str(root / "a" / "b"), str(root))
    assert not tg.is_scratch(str(tmp_path), str(root))            # the project's parent
    assert not tg.is_scratch(str(tmp_path / "sibling"), str(root))  # inside the parent
    assert not tg.is_scratch(str(tmp_path.parent), str(root))      # above the parent: it contains the project
    assert not tg.is_scratch(os.path.splitdrive(str(root))[0] + os.sep, str(root))   # a drive root


def test_the_tl_may_not_add_the_project_to_the_capped_start(root, scratch):
    base = "cd %s && claude -p hi --max-budget-usd 1 " % sc(scratch)
    rootp = str(root).replace("\\", "/")
    for extra in ("--add-dir " + rootp, "--add-dir=" + rootp, "--add-dir %s/tools" % rootp,
                  "--add-dir %s --add-dir %s" % (sc(scratch), rootp), "--add-dir %s %s" % (sc(scratch), rootp),
                  "--add-dir " + str(root.parent).replace("\\", "/"), "--add-dir $PROJECT", "--add-dir ~/x"):
        reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=base + extra, cwd=scratch), str(root))
        assert "--add-dir" in reason and "ruling on Claude starts" in reason


def test_start_process_is_not_the_tls_form_and_is_refused_for_every_role(root, scratch):
    capped = "Start-Process claude -ArgumentList '-p','hi','--max-budget-usd','1' -WorkingDirectory %s" % sc(scratch)
    for role in ("atrio-cto", "atrio-architect", "atrio-tl"):
        refused(tg.role_decide, role, call("PowerShell", command=capped, cwd=scratch), str(root))


HONEST_CLAUDE_WORDS = ["cat CLAUDE.md", "ls .claude", "ls -la .claude/skills", "cat .claude/atrio.json", "cd .claude && ls",
                       "ls ~/.claude", "ls ~/.claude/projects", "cat /home/x/.claude/settings.json", "type CLAUDE.md",
                       "Get-Content .claude\\atrio.json", "cp CLAUDE.md /tmp/c.md", "ls C:/Users/x/.claude",
                       "cd ~/.claude/projects/p && ls", "cat docs/claude-notes.md", "git diff -- skills/claude-x",
                       "cat docs/CLAUDE.md.bak", "ls /home/x/claude/projects", "cat C:\\x\\claude\\a.txt",
                       "echo claude_x claude-foo claudeish xclaude claude.md", "git log --oneline -3"]
# the accepted price of the raw-text rule: any match of the word, even in a command that only mentions it
HONEST_MENTIONS_REFUSED = ["git log --grep claude", "git log --grep=claude --oneline", "echo claude", "which claude",
                           "git log --format=%s --grep 'claude starts'", "command -v claude", "where claude",
                           "grep -r claude docs", "Select-String claude docs\\a.md", "python -m pytest tools -k claude",
                           "bash -c 'echo claude'", "Write-Output claude", "cat ~/.claude/claude", "ls /usr/bin/claude",
                           "npm view @anthropic-ai/claude-code version",
                           "npm ls @anthropic-ai/claude-code", "npm install -g @anthropic-ai/claude-code",
                           "cat > n.md <<'EOF'\nclaude -p hi\nEOF", "cat <<EOF | wc -l\nclaude\nEOF",
                           "echo 'the claude session'", "echo \"claude\""]


@pytest.mark.parametrize("command", HONEST_CLAUDE_WORDS)
def test_words_that_only_contain_claude_pass_for_every_caller(root, command):
    for tool in ("Bash", "PowerShell"):
        for role in ("atrio-cto", "atrio-architect", "atrio-tl"):
            tg.role_decide(role, call(tool, command=command, cwd=root), str(root))
        for agent in (W, R, "general-purpose"):
            tg.subagent_decide(call(tool, agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", HONEST_MENTIONS_REFUSED)
def test_a_command_that_only_mentions_the_word_is_refused_and_told_what_to_do(root, command):
    for agent in (W, R):
        reason = refused(tg.subagent_decide, call("Bash", agent=agent, command=command, cwd=root), str(root))
        assert "another word" in reason and "ruling on Claude starts" in reason
    refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))
    refused(tg.role_decide, "atrio-cto", call("Bash", command=command, cwd=root), str(root))


WRAPPERS_IN_FRONT = ["timeout 600", "timeout -s KILL 30", "timeout --kill-after=5 60s", "stdbuf -oL", "stdbuf -o L -e0", "nice",
                     "nice -n 10", "winpty", "env X=1", "env X=1 Y=2", "xargs", "xargs -n1", "time", "sudo", "nohup",
                     "timeout 600 stdbuf -oL nice -n5", "command", "exec"]


@pytest.mark.parametrize("wrapper", WRAPPERS_IN_FRONT)
def test_a_wrapper_in_front_does_not_hide_a_claude_start(root, scratch, wrapper):
    for command in (wrapper + " claude -p hi", wrapper + " claude.exe -p hi --max-budget-usd 1",
                    wrapper + " /usr/bin/claude -p hi", wrapper + " npx @anthropic-ai/claude-code -p hi"):
        for agent in (W, R, "general-purpose"):
            refused(tg.subagent_decide, call("Bash", agent=agent, command=command, cwd=scratch), str(root))
        for role in ("atrio-cto", "atrio-architect"):
            refused(tg.role_decide, role, call("Bash", command=command, cwd=scratch), str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command=wrapper + " claude -p hi", cwd=scratch), str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command=wrapper + " claude hi --max-budget-usd 1", cwd=scratch),
            str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command=wrapper + " claude -p hi --max-budget-usd 1", cwd=root),
            str(root))


@pytest.mark.parametrize("wrapper", ["timeout 600", "stdbuf -oL", "nice -n 5", "winpty", "env X=1", "time", "xargs",
                                     "timeout 600 stdbuf -oL"])
def test_the_tl_may_start_the_capped_form_behind_a_wrapper(root, scratch, wrapper):
    tg.role_decide("atrio-tl", call("Bash", command=wrapper + " claude -p hi --max-budget-usd 1", cwd=scratch),
                   str(root))
    tg.role_decide("atrio-tl", call("Bash", command="cd %s && %s claude -p hi --max-budget-usd 1" % (sc(scratch), wrapper),
                                       cwd=root), str(root))


def test_a_whole_number_budget_before_a_redirect_is_read(root, scratch):
    for command in ("claude -p hi --max-budget-usd 1 < /dev/null", "claude -p hi --max-budget-usd 2 > /tmp/out.txt",
                    "claude -p hi --max-budget-usd 3 2>&1", "claude -p hi --max-budget-usd 1 >> /tmp/o 2>/dev/null",
                    "claude --max-budget-usd 1 -p hi 1<&0", "claude -p hi --max-budget-usd 5 | tee /tmp/o"):
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    refused(tg.role_decide, "atrio-tl", call("Bash", command="claude -p hi --max-budget-usd 0 < /dev/null", cwd=scratch),
            str(root))


def test_a_descriptor_glued_to_the_operator_is_still_not_an_argument(root):
    out = tg._simple_commands("cat x 2>/dev/null; echo 3 > f; ls 1>&2")
    assert out == [("cat", ["x"]), ("echo", ["3"]), ("ls", [])]


@pytest.mark.parametrize("command", ["timeout 60 git push origin main", "timeout -s KILL 60 git push origin main",
                                     "nice -n 5 git push --force origin HEAD", "stdbuf -oL git push origin main",
                                     "winpty git push origin main", "xargs git push origin main",
                                     "env X=1 timeout 5 git -C x push origin main"])
def test_git_push_is_read_through_a_wrapper(root, command):
    for agent in (W, "general-purpose"):
        refused(tg.subagent_decide, call("Bash", agent=agent, command=command, cwd=root), str(root))


def test_an_allowed_push_behind_a_wrapper_still_passes(root):
    tg.subagent_decide(call("Bash", agent=W, command="timeout 60 git push origin issue/x", cwd=root), str(root))
    tg.subagent_decide(call("Bash", agent=W, command="timeout 60 git status", cwd=root), str(root))


def test_other_refusals_are_read_through_a_wrapper(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    for command in ("timeout 30 rm -rf skills/atrio", "timeout 60 git merge x", "nice python tools/merge.py b",
                    "timeout 5 tee .claude/settings.json"):
        refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))
        refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))


def test_npm_views_are_not_starts_but_runners_are(root, scratch):
    for command in ("npx @anthropic-ai/claude-code -p hi", "npx -y @anthropic-ai/claude-code@latest", "bunx @anthropic-ai/claude-code",
                    "pnpm dlx @anthropic-ai/claude-code", "npm exec @anthropic-ai/claude-code -- -p hi",
                    "yarn dlx @anthropic-ai/claude-code", "bun x @anthropic-ai/claude-code"):
        refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=scratch), str(root))
        refused(tg.role_decide, "atrio-cto", call("Bash", command=command, cwd=scratch), str(root))


def test_an_open_arithmetic_hides_a_here_document_but_a_closed_one_does_not(root):
    refused(tg.subagent_decide, call("Bash", agent=W, command="x=$((1+2)); cat <<EOF\nq\nEOF\necho x > .claude/atrio.json",
                                     cwd=root), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command="echo $((1+2)) && cat <<'EOF' > .claude/atrio.json\nx\nEOF",
                                     cwd=root), str(root))
    tg.subagent_decide(call("Bash", agent=W, command="echo $((1+2)) && cat > n.md <<'EOF'\necho x > .claude/atrio.json\nEOF",
                            cwd=root), str(root))


@pytest.mark.parametrize("command", ["cmd /c ren skills\\atrio old", "cmd /c del .claude\\atrio.json",
                                     "cmd /c echo x > .claude\\atrio.json", "pwsh -c Set-Content .claude/atrio.json x",
                                     "powershell -Command Remove-Item .claude/atrio.json"])
def test_the_write_scan_reads_an_unquoted_shell_command(root, command):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["sub_agents"][W]["no_write"] = ["governing", "ceo_gated"]
    put_config(root, cfg)
    refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))
    refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


def test_the_refusal_does_not_cite_i6_for_a_claude_start(root):
    reason = refused(tg.subagent_decide, call("Bash", agent=W, command="claude -p hi", cwd=root), str(root))
    assert "(I6)" not in reason


def test_the_hook_main_refuses_a_start_end_to_end(root):
    hook = json.dumps(call("Bash", agent=W, command="claude -p hi", cwd=root))
    out, err = io.StringIO(), io.StringIO()
    assert tg.main(["subagent"], hook, {"CLAUDE_PROJECT_DIR": str(root)}, out, err) == 0
    decision = json.loads(out.getvalue())["hookSpecificOutput"]
    assert decision["permissionDecision"] == "deny" and "ruling on Claude starts" in decision["permissionDecisionReason"]


# -- the raw-text rule (the CTO's ruling /cto/31): every form from both reviews, for every role --------------------------

RAW_FORMS = [
    "Start-Process wt -ArgumentList 'claude'", "Start-Process pwsh -ArgumentList '-NoExit','-Command','claude'",
    "Start-Process cmd -ArgumentList '/c','claude -p hi'", "Start-Process -FilePath powershell -ArgumentList '-c claude'",
    "Start-Process -FilePath claude.exe", "saps wt -ArgumentList claude", "Start-Process claude",
    "npx.cmd @anthropic-ai/claude-code -p hi", "npm.cmd exec @anthropic-ai/claude-code", "pnpm.cmd dlx @anthropic-ai/claude-code",
    "npx --yes @anthropic-ai/claude-code@latest", "out=`claude -p hi`", "echo `claude -p hi`", "x=$(claude -p hi)",
    "{claude -p hi}", "& {claude -p hi}", "$sb = {claude -p hi}; & $sb", "(claude -p hi)", "if true; then claude; fi",
    "'claude' -p hi", "\"claude\" -p hi", "& \"claude\" -p hi", "Invoke-Expression 'claude -p hi'", "iex \"claude\"",
    "pwsh -NoProfile -Command \"claude -p hi\"", "powershell -c {claude}", "cmd /c \"claude -p hi\"", "cmd /c claude",
    "bash -lc 'claude -p hi'", "wt claude", "wt.exe -d . claude", "start /b claude", "/usr/bin/claude -p hi",
    "C:\\Users\\x\\bin\\claude.exe -p hi", "C:/x/claude.cmd -p hi", "claude.ps1 -p hi", 
    "env -i claude -p hi", "find . -exec claude {} \\;", "echo hi | claude -p", "claude\n", "echo a\nclaude -p hi\n",
    "x=claude; $x -p hi", "python -c \"import os; os.system('claude -p hi')\"",
    "cat > run.sh <<'EOF'\nclaude -p hi\nEOF", "git log --grep=claude",
]


@pytest.mark.parametrize("command", RAW_FORMS)
def test_every_form_that_names_claude_is_refused_for_every_role_and_agent(root, scratch, command):
    for tool in ("Bash", "PowerShell"):
        for role in ("atrio-cto", "atrio-architect"):
            reason = refused(tg.role_decide, role, call(tool, command=command, cwd=scratch), str(root))
            assert "ruling on Claude starts" in reason
        for agent in (W, R, "general-purpose", "made-up-type"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=scratch), str(root))
            assert "ruling on Claude starts" in reason


@pytest.mark.parametrize("command", RAW_FORMS)
def test_the_tl_is_refused_every_form_that_is_not_the_one_plain_start(root, scratch, command):
    refused(tg.role_decide, "atrio-tl", call("PowerShell", command=command, cwd=scratch), str(root))


@pytest.mark.parametrize("command", ["{claude -p hi --max-budget-usd 1}", "out=`claude -p hi --max-budget-usd 1`",
                                     "Start-Process claude -ArgumentList '-p','hi','--max-budget-usd','1'",
                                     "npx.cmd @anthropic-ai/claude-code -p hi --max-budget-usd 1",
                                     "Invoke-Expression 'claude -p hi --max-budget-usd 1'",
                                     "claude -p 'ask claude' --max-budget-usd 1",
                                     "claude -p hi --max-budget-usd 1 && claude -p again --max-budget-usd 1",
                                     "claude -p hi --max-budget-usd 1; echo claude", "echo claude; claude -p hi --max-budget-usd 1",
                                     "claude -p hi --max-budget-usd 1 --append-system-prompt claude",
                                     "bash -c 'claude -p hi --max-budget-usd 1' && claude -p x --max-budget-usd 1"])
def test_the_tl_passes_only_when_the_raw_match_is_the_one_parsed_start(root, scratch, command):
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    assert "ruling on Claude starts" in reason


def test_the_tls_one_plain_start_still_passes_and_may_skip_permissions(root, scratch):
    for command in ("claude -p hi --max-budget-usd 1", "timeout 600 claude -p hi --max-budget-usd 1",
                    "claude -p hi --max-budget-usd 1 --dangerously-skip-permissions",
                    "claude --dangerously-skip-permissions -p hi --max-budget-usd 2 --model x < /dev/null",
                    "cd %s && env X=1 claude -p hi --max-budget-usd 1 2>&1 | tee /tmp/o" % sc(scratch)):
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=scratch), str(root))


@pytest.mark.parametrize("text,expect", [
    ("claude", True), ("/usr/bin/claude", True), ("C:\\x\\claude.exe", True), ("{claude", True), ("`claude", True),
    ("'claude'", True), ('"-Command claude"', True), ("claude.cmd", True), ("claude.bat", True), ("a claude b", True),
    ("(claude)", True), ("=claude", True), (";claude", True), ("claude\n", True), ("x/claude", True),
    ("CLAUDE.md", False), (".claude/x", False), ("~/.claude/projects", False), ("claude-foo", False),
    ("claude_x", False), ("xclaude", False), ("1claude", False), ("claudeish", False), ("claude.md", False),
    ("claude/x", False), ("claude\\x", False), ("/home/claude/x", False), ("claude.exe.bak", False),
    ("claude.exe/x", False), ("my-claude", False), ("my_claude", False), ("a.claude", False),
    ("@anthropic-ai/claude-code", True), ("npx @anthropic-ai/claude-code@latest", True),
    ("claude-code", False), ("x-claude-code-y", False), ("https://claude.com/claude-code", False),
    ("CLAUDE", False), ("Claude", False), ("Claude.EXE", False), ("claude.BAT", False), ("Co-Authored-By: Claude Opus", False),
])
def test_the_raw_pattern(text, expect):
    assert bool(tg._claude_matches(text)) is expect


def test_echo_git_push_is_no_push_but_a_wrapped_one_still_is(root):
    for command in ("echo git push origin main", "printf 'git push origin main'", "grep 'git push' docs/a.md",
                    "cat docs/git push.md", "man git push"):
        tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))
    for command in ("xargs git push origin main", "parallel git push origin main", "timeout 5 git push origin main"):
        refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))


# -- prose is not a start: the commit trailer and PR footer the standard requires (the CTO's ruling /cto/33) ------------

EVERY_CALLER = [("role", "atrio-tl"), ("role", "atrio-cto"), ("role", "atrio-architect"), ("agent", W),
                ("agent", R), ("agent", "made-up-type")]
TRAILER = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
PROSE_PASSES = [
    'git commit -m "Change the guard\n\n%s"' % TRAILER,
    "git commit -m 'Change the guard' -m '%s'" % TRAILER,
    "git commit -q -F - <<'EOF'\nChange the guard\n\n%s\nEOF" % TRAILER,
    'git commit -m "$(cat <<\'EOF\'\nChange the guard\n\n%s\nEOF\n)"' % TRAILER,
    'gh pr create --title t --body "Notes\n\n\U0001F916 Generated with [Claude Code](https://claude.com/claude-code)"',
    'git commit -m "Document how Claude Code starts sessions"', 'echo "Claude Code is a tool"',
    "echo Claude", "echo CLAUDE", "cat CLAUDE.md", "ls .claude",
]
STILL_REFUSED = ["claude -p hi", "echo claude", "npx @anthropic-ai/claude-code", "npx @anthropic-ai/claude-code -p hi",
                 "Start-Process pwsh -ArgumentList '-Command','claude'", "git commit -m x && claude -p hi",
                 "timeout 600 claude -p hi"]


def _call_as(kind, name, command, root, scratch):
    if kind == "role":
        return tg.role_decide, (name, call("Bash", command=command, cwd=scratch), str(root))
    return tg.subagent_decide, (call("Bash", agent=name, command=command, cwd=scratch), str(root))


@pytest.mark.parametrize("command", PROSE_PASSES)
def test_prose_and_trailers_that_say_claude_in_capitals_pass_for_every_caller(root, scratch, command):
    for kind, name in EVERY_CALLER:
        if name == R and command.startswith(("git commit",)):
            continue  # the reviewer never commits (its own rule); the claude rule is what is under test
        fn, args = _call_as(kind, name, command, root, scratch)
        fn(*args)


@pytest.mark.parametrize("command", STILL_REFUSED)
def test_a_lowercase_start_is_still_refused_for_every_caller(root, scratch, command):
    for kind, name in EVERY_CALLER:
        fn, args = _call_as(kind, name, command, root, scratch)
        if name == "atrio-tl" or kind == "agent" or "cto" in name or "architect" in name:
            refused(fn, *args)


def test_the_reviewer_may_name_claude_in_prose_but_not_commit(root, scratch):
    reason = refused(tg.subagent_decide, call("Bash", agent=R, command='git commit -m "%s"' % TRAILER, cwd=scratch),
                     str(root))
    assert "commit" in reason and "ruling on Claude starts" not in reason


# -- a refusal says where the name stands, and what passes ---------------------------------------------------------

def everyone(root, tool, command, cwd):
    """(the caller, a call that judges the command for it) for each kind of caller."""
    for role in ("atrio-cto", "atrio-architect", "atrio-tl"):
        yield role, lambda role=role: tg.role_decide(role, call(tool, command=command, cwd=cwd), str(root))
    for agent in (W, R, "general-purpose"):
        yield agent, lambda agent=agent: tg.subagent_decide(call(tool, agent=agent, command=command, cwd=cwd), str(root))


@pytest.mark.parametrize("command, place", [
    ("ls .claude; echo 'one more claude line of the list'; ls tools", "`...ude; echo 'one more claude line of the list';...`"),
    ("claude -p hi", "`claude -p hi`"),
    ("echo a\nclaude\necho b", "`echo a claude echo b`"),
    ("npm view @anthropic-ai/claude-code version", "`npm view @anthropic-ai/claude-code version`"),
    ("echo cl''aude", "`echo cl''aude`"),
    ("""ls "one" "two" 'three' "four"; echo cl''aude; ls tools/x""", """`...three' "four"; echo cl''aude; ls tools/x`"""),
])
def test_a_refusal_shows_the_place_and_that_the_folder_does_not_count(root, scratch, command, place):
    for _, judged in everyone(root, "Bash", command, scratch):
        reason = refused(judged)
        assert place in reason, reason
        assert "The .claude folder, typed plainly in a path, does not count" in reason and "never split the word" in reason
        assert "does not appear" not in reason and "rephrase" not in reason


def test_the_team_leads_refusals_show_every_place(root, scratch, tmp_path):
    reason = refused(tg.role_decide, "atrio-tl", call(
        "Bash", command="claude -p hi --max-budget-usd 1 && ls /a/long/way/to/some/folder && echo claude", cwd=scratch),
        str(root))
    assert "`claude -p hi --max-budget-...`" in reason and "`...some/folder && echo claude`" in reason
    for command, cwd in (("claude -p hi", scratch), ("claude -p hi --max-budget-usd 1", root),
                         ("claude -p hi --max-budget-usd 1 --add-dir %s" % sc(root), scratch)):
        assert "`claude -p hi" in refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=cwd), str(root))


# -- a name is read as the shell reads it ----------------------------------------------------------------------------

SPELLED_BASH = [
    'cl""aude -p x', "cl''aude -p x", '"clau"de -p x', "c'l'a'u'd'e' -p x", "cl\\aude -p x", "\\c\\l\\a\\u\\d\\e -p x",
    "cl$''aude -p x", 'cl$""aude -p x', "claude\\.exe -p x", 'claude."exe" -p x', 'claude.e""xe -p x',
    '/usr/bin/cl""aude -p x', 'timeout 9 cl""aude -p x', "bash -c 'cl\"\"aude -p x'", 'bash -c "cl\'\'aude -p x"',
    'X=1 cl""aude -p x', 'echo $(cl""aude -p x)', 'npx @anthropic-ai/cl""aude-code', 'npx "@anthropic-ai"/claude-code',
    'grep cl""aude f', 'cat <<E | bash\ncl""aude -p x\nE', 'eval "cl\\aude -p x"',
]
SPELLED_POWERSHELL = ['cl""aude -p x', "cl`aude -p x", "c`laude -p x", "& 'cl''aude'", 'D:\\bin\\cl""aude.exe -p x', "cmd /c cl^aude -p x",
                    'iex "cl`aude -p x"']
NOT_THE_NAME = [
    'cat ~/.cl""aude/a', 'ls ~/.cl""aude', 'cat ".cl"aude/x', "ls '.claude'/x", 'ls "$HOME"/.claude/x', 'cat CL""AUDE.md',
    'ls cl""aude-notes.md', 'ls /home/x/cl""aude/p', "cd /d/claude\\ notes/", "grep '\\.claude/' f", "grep '\\bclaude\\b' f",
    "ls .cl\\aude/x", "ls D:\\\\x\\\\.claude\\\\y", 'echo "include"', "echo clau de", 'echo "clau" "de"',
    "sed 's/a/.claude\\/x/' f", 'ls "claude-"code', "echo 'cla' ude",
]
BUILT = ["$(printf clau)de -p x"]  # a named limit (docs/atrio-guard.md)


@pytest.mark.parametrize("tool, command", [("Bash", c) for c in SPELLED_BASH] + [("PowerShell", c) for c in SPELLED_POWERSHELL])
def test_the_name_is_judged_alike_in_each_spelling(root, scratch, tool, command):
    for caller, judged in everyone(root, tool, command, scratch):
        assert "ruling on Claude starts" in refused(judged), caller


@pytest.mark.parametrize("command", NOT_THE_NAME + BUILT)
def test_a_word_that_is_not_the_name_passes(root, scratch, command):
    for _, judged in everyone(root, "Bash", command, scratch):
        judged()


def test_the_team_leads_one_form_needs_the_same_in_each_spelling(root, scratch):
    split = 'cl""aude -p x --max-budget-usd 1'
    for command in (split, 'env A="b" B="c" claude -p "x" --max-budget-usd 1'):
        tg.role_decide("atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    for command, cwd in (('cl""aude -p x', scratch), (split, root), (split + " && echo claude", scratch),
                         ("claude -p \"cl''aude\" --max-budget-usd 1", scratch)):
        refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=cwd), str(root))


# -- a word is read as Bash reads it ---------------------------------------------------------------------------------

def test_a_command_is_read_as_bash_reads_it(root, tmp_path):
    for command in ("gi\\t push origin main", "git pu\\sh origin main", "\\git push origin main", "echo $(gi\\t push origin main)",
                    "bash -c 'gi\\t push origin main'", "echo a  # don't\ngi\\t push origin main",
                    'x="$(gi\\t push origin main)"', 'echo "a $(gi\\t push origin main) b"', 'echo "`gi\\t push origin main`"',
                    "cat <<E | bash\ngi\\t push origin main\nE"):
        refused(tg.subagent_decide, call("Bash", agent=W, command=command, cwd=root), str(root))
    # behind the first: a quote inside another quoting opens nothing
    for command in ("r\\m CLAUDE.md", "echo x > CLA\\UDE.md", "rm CLAUDE\\.md", "echo x > CLAUDE\\.md", "echo $'a\\'b' && r\\m CLAUDE.md 'x'",
                    "echo '\"' && r\\m CLAUDE.md '\"'", "echo \"it's\" && r\\m CLAUDE.md \"it's\""):
        reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=root), str(root))
        assert "CLAUDE.md" in reason


@pytest.mark.parametrize("command", [
    'grep "a\\b" f', "grep 'gi\\t push origin main' f", "find . -name \\*.py", "ls D:\\\\x", "rm docs\\\\x.md", "echo \\$HOME",
    'echo "gi\\t push origin main"', 'echo "$(ls) gi\\t push origin main"', "cat <<'E'\ngi\\t push origin main\nE", "printf 'a\\tb\\n'",
])
def test_a_text_with_a_backslash_that_is_no_such_command_passes(root, command):
    tg.subagent_decide(call("Bash", agent=W, command=command, cwd=root), str(root))


def test_the_further_reading_is_added_and_takes_none_away():
    typed = "cp a\\b C:\\x\\y"
    texts = [r[0] for r in tg._readings(typed, "Bash")]
    assert texts[0] == typed and "cp ab C:xy" in texts
    # before a sign that means something to Bash it stays: there it is what makes the sign plain
    signs = "a\\b\\1\\_\\.\\/\\-\\:\\@\\%\\+ \\$x \\; \\# \\* \\~ \\= \\\\ \\\""
    assert "ab1_./-:@%+ \\$x \\; \\# \\* \\~ \\= \\\\ \\\"" in [r[0] for r in tg._readings(signs, "Bash")]
    assert [r[0] for r in tg._readings(typed, "PowerShell")] == [typed]
    quoted = [r[0] for r in tg._readings('echo "a\\b" \\c', "Bash")]
    assert 'echo "a\\b" c' in quoted and 'echo "ab" c' not in quoted  # between double quotes Bash keeps it
    assert "echo \\' && rm a \\'" in [r[0] for r in tg._readings("echo \\' && r\\m a \\'", "Bash")]
    texts = [r[0].split() for r in tg._readings("cp \\\na\\b c", "Bash")]
    assert ["cp", "a\\b", "c"] in texts and ["cp", "ab", "c"] in texts


def test_a_name_that_only_another_shell_reads_is_refused_for_the_team_lead(root, scratch):
    command = "bash -c 'X=cla; ${X}ude -p x'"
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", command=command, cwd=scratch), str(root))
    assert "text another shell runs" in reason and "claude -p x" in reason


def test_a_capitalised_start_passes_the_scanner_a_named_limit(root, scratch):
    tg.subagent_decide(call("Bash", agent=W, command="Claude -p hi", cwd=scratch), str(root))


# -- the session entry and named seats (brief atrio-20261212-4, lane A; consult atrio-20261212-4-tl-2) -----------------

# The seat-name table: (name, its kind, or None when it is not a seat). Lane B's gauge holds the same rule and cannot
# import from tools/, so its tests hold this same table, copied verbatim. A seat is `cto`, `architect`, `tl` or
# `tl-<name>`, the name a lower-case ASCII letter then up to 15 lower-case ASCII letters or digits; the kind is the
# part before the first '-'.
SEAT_NAME_TABLE = [
    ("cto", "cto"), ("architect", "architect"), ("tl", "tl"),
    ("tl-a", "tl"), ("tl-backend", "tl"), ("tl-a1", "tl"), ("tl-x9y8", "tl"),
    ("tl-abcdefghijklmnop", "tl"),            # a name of 16 characters, the longest
    ("tl-abcdefghijklmnopq", None),           # 17
    ("", None), ("TL", None), ("Tl", None), ("CTO", None), ("tl-Backend", None), ("tl-BACKEND", None),
    ("tl-", None), ("tl-1", None), ("tl-1a", None), ("tl-_a", None), ("tl--a", None),
    ("tl-back-end", None), ("tl-back_end", None), ("tl-back end", None), ("tl-back.end", None),
    ("cto-x", None), ("architect-x", None), ("lead", None), ("tlx", None), ("-tl", None), ("x-tl", None),
    ("atrio-tl", None), ("tl.json", None), (" tl", None), ("tl ", None), ("tl\n", None), ("tl-a\n", None),
    ("tl-é", None), ("tl-ı", None), ("tl-ａ", None), ("tl-١", None), ("tl-á", None),
    ("tl-*", None), ("tl-?", None), ("tl-[a]", None), ("tl-{seat}", None), ("tl-a/b", None), ("tl-a\\b", None),
    ("tl-..", None), ("..", None), (".", None),
]


@pytest.mark.parametrize("name,kind", SEAT_NAME_TABLE)
def test_the_seat_name_table(name, kind):
    assert tg.seat_kind(name) == kind


@pytest.mark.parametrize("value", [None, 5, ["tl"], b"tl"])
def test_a_seat_name_that_is_not_text_is_no_seat(value):
    assert tg.seat_kind(value) is None


def seat_file(root, name, session="s1", **fields):
    """A seat file as the gauge writes it, or with only the fields given (`full=False`)."""
    full = fields.pop("full", True)
    rec = {"role": name, "skill": "atrio-" + name.split("-")[0], "session_id": session, "generation": 1,
           "claimed_at": "2026-12-13T09:30:00Z"} if full else {"session_id": session}
    rec.update(fields)
    (root / ".claude" / "atrio" / "seats" / (name + ".json")).write_text(json.dumps(rec), encoding="utf-8")


def raw_seat(root, name, content):
    path = root / ".claude" / "atrio" / "seats" / (name + ".json")
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")


def sess(hook, root):
    return tg.session_decide(hook, str(root))


# -- the lookup, step by step

def test_step_1_no_seat_folder_or_no_seat_file_passes(root):
    (root / ".claude" / "atrio" / "seats").rmdir()
    sess(call("Write", file_path=p(root, ".claude/atrio.json")), root)  # no folder: not a role window
    (root / ".claude" / "atrio" / "seats").mkdir()
    sess(call("Write", file_path=p(root, "tools/x.py")), root)  # an empty folder


def test_lock_temp_and_other_names_in_the_seat_folder_are_not_seat_files(root):
    seats = root / ".claude" / "atrio" / "seats"
    for name in (".gitignore", "tl.lock", "tl.json.4242.tmp", "notes.json", "TL.json", "tl-.json", "tl-x-y.json",
                 "cto-x.json", "tl-Backend.json", "seat.json", "tl.JSON", "tl-[a].json"):
        (seats / name).write_text("{not json", encoding="utf-8")
    sess(call("Write", file_path=p(root, "tools/x.py")), root)  # none is read: no broken-file refusal
    (seats / "tl-[a].json").write_text(json.dumps({"session_id": "s1"}), encoding="utf-8")
    sess(call("Write", file_path=p(root, "tools/x.py")), root)  # nor placed by a file that is not a seat


def test_step_2_the_holder_gets_its_seats_rules(root):
    seat_file(root, "tl")
    sess(call("Write", file_path=p(root, "board/state/tl.md")), root)
    assert "allowlist of atrio-tl" in refused(sess, call("Write", file_path=p(root, "tools/x.py")), root)
    assert "governing" in refused(sess, call("Write", file_path=p(root, ".claude/atrio.json")), root)
    sess(call("Agent", subagent_type=W), root)
    seat_file(root, "cto", session="c1")
    assert "read-only" in refused(sess, call("Agent", session="c1", subagent_type=W), root)
    sess(call("Agent", session="c1", subagent_type="Explore"), root)


def test_step_2_a_seat_file_holding_only_session_id_is_enough(root):
    # the merge tool's probe on main writes exactly this; the guard must not ask for generation, role, skill or time
    seat_file(root, "architect", session="a1", full=False)
    sess(call("Write", session="a1", file_path=p(root, "board/state/architect.md")), root)
    tg.role_decide("atrio-architect", call("Write", session="a1", file_path=p(root, "board/state/architect.md")),
                   str(root))
    sess(call("Write", session="other", file_path=p(root, "tools/x.py")), root)  # replaced absent: nobody replaced


def test_step_2_the_holder_in_two_seat_files_is_refused_naming_both(root):
    seat_file(root, "cto")
    seat_file(root, "tl")
    reason = refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)
    assert ".claude/atrio/seats/cto.json" in reason and ".claude/atrio/seats/tl.json" in reason
    assert "<name>" not in reason  # neither is a named seat
    sess(call("Write", session="s2", file_path=p(root, "tools/x.py")), root)  # only that session is affected
    seat_file(root, "tl-backend", session="s3")
    seat_file(root, "tl-front", session="s3")
    reason = refused(sess, call("Bash", session="s3", command="git merge x"), root)
    assert "tl-backend.json" in reason and "tl-front.json" in reason
    assert "followed by <name>" in reason  # two named seats


def test_holder_comes_before_replaced(root):
    # a window whose old seat was taken may hold another seat: it works under the seat it holds
    seat_file(root, "tl", session="new", replaced=["s1"])
    seat_file(root, "cto", session="s1")
    sess(call("Write", file_path=p(root, "board/state/cto.md")), root)
    assert "allowlist of atrio-cto" in refused(sess, call("Write", file_path=p(root, "board/state/tl.md")), root)


def test_holder_comes_before_a_broken_seat_file(root):
    # a TL in the middle of a merge keeps working when another seat's file breaks
    seat_file(root, "tl")
    raw_seat(root, "cto", "{not json")
    sess(call("Write", file_path=p(root, "board/state/tl.md")), root)
    sess(call("Bash", command="git push origin issue/x"), root)
    assert "allowlist" in refused(sess, call("Write", file_path=p(root, "tools/x.py")), root)


# Every form of a seat file the guard cannot read, with the words its refusal gives.
UNREADABLE_SEATS = [
    ("", "is not JSON"), ("{not json", "is not JSON"), (b"\xff\xfe{", "is not JSON"),
    ("[]", "not a JSON object"), ("null", "not a JSON object"), ('"s1"', "not a JSON object"), ("5", "not a JSON object"),
    ("{}", "no session_id string"), ('{"session_id": ""}', "no session_id string"),
    ('{"session_id": 5}', "no session_id string"), ('{"session_id": null}', "no session_id string"),
    ('{"session_id": ["s1"]}', "no session_id string"),
    ('{"session_id": "x", "replaced": "s1"}', "replaced that is not a list of strings"),
    ('{"session_id": "x", "replaced": null}', "replaced that is not a list of strings"),
    ('{"session_id": "x", "replaced": [1]}', "replaced that is not a list of strings"),
    ('{"session_id": "x", "replaced": ["s1", null]}', "replaced that is not a list of strings"),
    ('{"session_id": "x", "replaced": {"s1": 1}}', "replaced that is not a list of strings"),
    pytest.param("[" * 1_000_000 + "]" * 1_000_000, "is not JSON", id="nested-past-the-recursion-limit"),
]


def test_a_deeply_nested_seat_file_is_unreadable_for_the_role_entry_too(root):
    # json.load raises RecursionError on it, which is not a ValueError: uncaught, every window's call would crash
    seat_file(root, "tl")
    raw_seat(root, "cto", "[" * 1_000_000 + "]" * 1_000_000)
    tg.role_decide("atrio-tl", call("Write", file_path=p(root, "board/state/tl.md")), str(root))
    assert "the cto seat file is unreadable" in refused(tg.role_decide, "atrio-cto",
                                                         call("Write", file_path=p(root, "docs/a.md")), str(root))
    code, out, err = run(["session"], call("Write", session="ceo", file_path=p(root, "docs/a.md")),
                         {"CLAUDE_PROJECT_DIR": str(root)})
    assert code == 0 and err == "" and "seats/cto.json is not JSON" in deny_reason(out)


@pytest.mark.parametrize("content,why", UNREADABLE_SEATS)
def test_step_3_an_unreadable_seat_file_is_a_named_refusal(root, content, why):
    raw_seat(root, "tl", content)
    reason = refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)
    assert ".claude/atrio/seats/tl.json" in reason and why in reason
    assert "type /atrio-tl there" in reason and "needs no tool" in reason and "another window" in reason


def test_step_3_a_folder_named_as_a_seat_file_is_unreadable_not_locked(root):
    (root / ".claude" / "atrio" / "seats" / "cto.json").mkdir()
    reason = refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)
    assert "cto.json is not JSON or cannot be read" in reason


def test_step_3_names_every_broken_file_and_a_named_seats_command(root):
    raw_seat(root, "cto", "[]")
    raw_seat(root, "tl-backend", "{")
    reason = refused(sess, call("Bash", command="git merge x"), root)
    assert "seats/cto.json is not a JSON object" in reason and "type /atrio-cto there" in reason
    assert "seats/tl-backend.json is not JSON" in reason and "type /atrio-tl backend there" in reason


def test_step_3_a_broken_config_still_gives_the_named_refusal(root):
    raw_seat(root, "tl", "{")
    (root / ".claude" / "atrio.json").write_text("{", encoding="utf-8")
    reason = refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)
    assert ".claude/atrio/seats/tl.json" in reason and "type its role command" in reason
    raw_seat(root, "tl-backend", "{")
    reason = refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)
    assert "(the tl-backend seat: type its role command followed by backend there)" in reason
    assert "(the tl seat)" in reason  # the bare seat's part says no more than it did


def test_step_3_a_locked_seat_file_is_read_again_then_refused_by_name(root, monkeypatch):
    seat_file(root, "cto", session="c1")
    calls = _lock_seat_reads(monkeypatch, 2)
    sess(call("Write", file_path=p(root, "tools/x.py")), root)  # read on the third try: not this session's seat
    assert len(calls) == 2
    _lock_seat_reads(monkeypatch, 99)
    reason = refused(sess, call("Write", file_path=p(root, "tools/x.py")), root)
    assert "seats/cto.json stayed locked" in reason


def test_a_broken_seat_file_comes_before_replaced(root):
    seat_file(root, "tl", session="new", replaced=["s1"])
    raw_seat(root, "cto", "{")
    assert "seats/cto.json" in refused(sess, call("Write", file_path=p(root, "docs/a.md")), root)


def test_step_4_a_replaced_holder_is_refused_as_the_skills_hook_refuses_a_non_holder(root, tmp_path):
    seat_file(root, "tl", session="new", replaced=["old", "older"])
    for session in ("old", "older"):
        for hook in (call("Write", session=session, file_path=p(root, "docs/a.md")),
                     # outside the repository too: the seat check comes before the outside-the-repository return
                     call("Write", session=session, file_path=str(tmp_path / "outside" / "m.md")),
                     call("Edit", session=session, file_path=p(root, "board/state/tl.md")),
                     call("Agent", session=session, subagent_type=W), call("SendMessage", session=session, to="x"),
                     call("Bash", session=session, command="git merge x"),
                     call("PowerShell", session=session, command="git push origin main")):
            reason = refused(sess, hook, root)
            assert reason == refused(tg.role_decide, "atrio-tl", hook, str(root))  # the same code, the same words
            assert "no longer holds the tl seat" in reason
            assert "(/atrio-tl; a window with a named seat: /atrio-tl <name>)" in reason
        sess(call("Bash", session=session, command="git status"), root)  # a plain command, as today
        sess(call("Read", session=session, file_path=p(root, "tools/x.py")), root)
        assert "governing" in refused(sess, call("Bash", session=session, command="echo x > .claude/atrio.json"),
                                      root)


def test_step_4_in_two_replaced_lists_the_strictest_seat_is_taken(root, scratch):
    # A session replaced in the cto and the tl seat is judged as the replaced CTO, whose rule on claude is the
    # strictest: even the TL's one allowed form (capped, in a scratch fixture) is refused.
    seat_file(root, "cto", session="c-new", replaced=["old"])
    seat_file(root, "tl", session="t-new", replaced=["old"])
    reason = refused(sess, call("Write", session="old", file_path=p(root, "docs/a.md")), root)
    assert "no longer holds the cto seat" in reason and "(/atrio-cto)" in reason and "<name>" not in reason
    capped = call("Bash", session="old", command="claude -p hi --max-budget-usd 1", cwd=scratch)
    tg.role_decide("atrio-tl", call("Bash", session="t-new", command="claude -p hi --max-budget-usd 1", cwd=scratch),
                   str(root))  # the form itself is the TL's allowed one
    assert "may not name claude" in refused(sess, capped, root)


def test_step_4_a_replaced_named_holder_is_told_its_own_command(root):
    seat_file(root, "tl-backend", session="new", replaced=["old"])
    reason = refused(sess, call("Write", session="old", file_path=p(root, "docs/a.md")), root)
    assert "no longer holds the tl-backend seat" in reason and "(/atrio-tl backend)" in reason
    assert "<name>" not in reason


@pytest.mark.parametrize("replaced", [[], ["someone-else"]])
def test_step_5_a_session_in_no_list_passes(root, replaced):
    seat_file(root, "tl", session="new", replaced=replaced)
    sess(call("Write", session="ceo", file_path=p(root, ".claude/atrio.json")), root)
    sess(call("Agent", session="ceo", subagent_type="general-purpose"), root)


@pytest.mark.parametrize("sid", [None, "", 5, ["s1"]])
def test_a_call_without_a_session_id_holds_no_seat(root, sid):
    seat_file(root, "tl", session="s1", replaced=[""])
    hook = call("Write", file_path=p(root, "tools/x.py"))
    hook["session_id"] = sid
    sess(hook, root)


def test_only_calls_the_guard_judges_read_the_seat_files(root, monkeypatch):
    raw_seat(root, "tl", "{")

    def no_reads(_root):
        raise AssertionError("seat files read for a call the guard does not judge")
    monkeypatch.setattr(tg, "read_seats", no_reads)
    for tool in ("Read", "Grep", "Glob", None):
        sess(call(tool, file_path=p(root, "tools/x.py")), root)
    for tool in ("WebFetch", "TodoWrite"):  # neither a path nor a command (item 173)
        sess(call(tool, url="https://example.invalid"), root)


# -- named seats, {seat}, and the allowlist by seat kind

def named_config(root, tl_patterns=("board/briefs/**", "board/state/{seat}.md", "docs/**")):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["write_allowlist"]["atrio-tl"] = list(tl_patterns)
    put_config(root, cfg)
    return cfg


def test_seat_in_a_pattern_is_the_calling_seats_name(root):
    named_config(root)
    seat_file(root, "tl-backend", session="b")
    seat_file(root, "tl", session="t")
    sess(call("Write", session="b", file_path=p(root, "board/state/tl-backend.md")), root)
    assert "allowlist" in refused(sess, call("Write", session="b", file_path=p(root, "board/state/tl.md")), root)
    sess(call("Write", session="t", file_path=p(root, "board/state/tl.md")), root)
    assert "allowlist" in refused(sess, call("Write", session="t", file_path=p(root, "board/state/tl-backend.md")),
                                  root)
    # the skill's entry: the hook cannot see the typed name, so it asks for a seat of its kind
    tg.role_decide("atrio-tl", call("Write", session="b", file_path=p(root, "board/state/tl-backend.md")), str(root))
    assert "allowlist" in refused(tg.role_decide, "atrio-tl",
                                  call("Write", session="b", file_path=p(root, "board/state/tl.md")), str(root))


def test_an_unreplaced_seat_pattern_matches_only_its_own_text():
    assert tg.tp.match_any("board/state/{seat}.md", ["board/state/{seat}.md"], exact=True)
    for rel in ("board/state/tl.md", "board/state/s.md", "board/state/e.md", "board/state/x.md"):
        assert not tg.tp.match_any(rel, ["board/state/{seat}.md"], exact=True)
    tg.tp.check_patterns("write_allowlist.atrio-tl", ["board/state/{seat}.md"])


@pytest.mark.parametrize("name", [n for n, kind in SEAT_NAME_TABLE if kind])
def test_a_seat_name_cannot_widen_a_pattern(name):
    assert not set(name) & set("*?[]{}!\\/")
    pattern = "board/state/{seat}.md".replace(tg.SEAT_IN_PATTERN, name)
    others = ["board/state/%s.md" % n for n, kind in SEAT_NAME_TABLE if kind and n != name]
    assert tg.tp.match_any("board/state/%s.md" % name, [pattern], exact=True)
    assert not any(tg.tp.match_any(o, [pattern], exact=True) for o in others + ["board/state/x.md"])


def test_the_allowlist_key_is_the_one_whose_last_part_is_the_seat_kind(root):
    cfg = json.loads(json.dumps(CONFIG))
    assert tg._allowlist_key(cfg, "tl") == "atrio-tl" and tg._allowlist_key(cfg, "cto") == "atrio-cto"
    cfg["write_allowlist"]["atrio-tl-oldtonew"] = ["docs/**"]  # its last part is not a kind
    assert tg._allowlist_key(cfg, "tl") == "atrio-tl"
    cfg["write_allowlist"]["other-tl"] = ["tools/**"]
    reason = refused(tg._allowlist_key, cfg, "tl")
    assert "atrio-tl" in reason and "other-tl" in reason
    del cfg["write_allowlist"]["atrio-cto"]
    assert "no key" in refused(tg._allowlist_key, cfg, "cto")
    assert "no key" in refused(tg._allowlist_key, {"write_allowlist": None}, "cto")


def test_two_allowlist_keys_for_a_kind_refuse_that_holder_only(root):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["write_allowlist"]["other-tl"] = ["tools/**"]
    put_config(root, cfg)
    seat_file(root, "tl-backend", session="b")
    seat_file(root, "cto", session="c")
    assert "two keys" in refused(sess, call("Write", session="b", file_path=p(root, "tools/x.py")), root)
    assert "two keys" in refused(sess, call("Agent", session="b", subagent_type=W), root)
    sess(call("Write", session="c", file_path=p(root, "board/state/cto.md")), root)
    sess(call("Write", session="plain", file_path=p(root, "tools/x.py")), root)


def test_a_named_tl_seat_has_the_tl_kinds_rules(root):
    named_config(root)
    seat_file(root, "tl-backend", session="b")
    sess(call("Agent", session="b", subagent_type=W), root)  # a TL may spawn a worker
    assert "allowlist of atrio-tl" in refused(sess, call("Write", session="b", file_path=p(root, "tools/x.py")), root)


def test_the_role_entry_refuses_a_session_holding_two_seats_of_its_kind(root):
    seat_file(root, "tl", session="s1")
    seat_file(root, "tl-x", session="s1")
    reason = refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, "docs/a.md")), str(root))
    assert "tl.json" in reason and "tl-x.json" in reason


# -- role and subagent answer today's calls as today (consult section 3, condition 3)

def test_the_role_entry_still_passes_a_session_that_holds_two_seats_of_two_kinds(root):
    # today's gauge lets one window claim the cto and the tl seat; each skill's hook lets it through today
    seat_file(root, "cto")
    seat_file(root, "tl")
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, "board/state/cto.md")), str(root))
    tg.role_decide("atrio-tl", call("Write", file_path=p(root, "board/state/tl.md")), str(root))


def test_the_role_entry_ignores_another_kinds_broken_seat_file(root):
    seat_file(root, "tl")
    raw_seat(root, "cto", "{")
    tg.role_decide("atrio-tl", call("Write", file_path=p(root, "board/state/tl.md")), str(root))
    seat_file(root, "tl", session="new")
    assert "no longer holds the tl seat" in refused(tg.role_decide, "atrio-tl",
                                                    call("Write", file_path=p(root, "docs/a.md")), str(root))


@pytest.mark.parametrize("content,why", [("{", "unreadable"), ("[]", "invalid"), ('{"session_id": ""}', "invalid")])
def test_the_role_entry_keeps_todays_reasons(root, content, why):
    raw_seat(root, "tl", content)
    reason = refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, "docs/a.md")), str(root))
    both = "(/atrio-tl; a window with a named seat: /atrio-tl <name>)"
    assert reason == "the tl seat file is %s: type your role command %s in this window to take the seat" % (why, both)
    (root / ".claude" / "atrio" / "seats" / "tl.json").unlink()
    assert refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, "docs/a.md")), str(root)) == (
        "no seat file for tl: type your role command %s in this window to take the seat" % both)


@pytest.mark.parametrize("kind", ["cto", "architect"])
def test_the_role_entry_shows_no_seat_name_to_a_kind_that_cannot_be_named(root, kind):
    hook = call("Write", file_path=p(root, "docs/a.md"))
    command = "type your role command (/atrio-%s) in this window" % kind
    reason = refused(tg.role_decide, "atrio-" + kind, hook, str(root))  # no seat file
    assert command in reason and "<name>" not in reason
    raw_seat(root, kind, "{")
    reason = refused(tg.role_decide, "atrio-" + kind, hook, str(root))
    assert command in reason and "<name>" not in reason


# -- the entry point

def deny_reason(out):
    return json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]


def test_each_entrys_refusal_names_its_entry(root):
    seat_file(root, "cto")
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    governing = call("Write", file_path=p(root, ".claude/x.txt"))
    _, out, _ = run(["role", "atrio-cto"], governing, env)
    assert deny_reason(out).startswith("atrio guard: (role atrio-cto) .claude/x.txt is a governing path")
    _, out, _ = run(["session"], governing, env)
    assert deny_reason(out).startswith("atrio guard: (session) .claude/x.txt is a governing path")
    _, out, _ = run(["subagent"], call("Write", agent=W, file_path=p(root, ".claude/x.txt")), env)
    assert deny_reason(out).startswith("atrio guard: (subagent) atrio-worker may not write")
    _, out, _ = run(["session"], call("Write", agent=W, file_path=p(root, ".claude/x.txt")), env)
    assert deny_reason(out).startswith("atrio guard: (session) atrio-worker may not write")


SUBAGENT_CALLS = [
    call("Write", agent=W, file_path="{root}/.claude/atrio.json"), call("Write", agent=W, file_path="{root}/tools/a.py"),
    call("Write", agent=R, file_path="{root}/docs/a.md"), call("Write", agent="general-purpose", file_path="{root}/CLAUDE.md"),
    call("Bash", agent=W, command="git push origin main"), call("Bash", agent=W, command="git push origin issue/x"),
    call("Bash", agent=R, command="git commit -m x"), call("Bash", agent=W, command="claude -p hi"),
    call("Agent", agent=W, subagent_type="x"), call("Read", agent=W, file_path="{root}/x"),
    call("Write", agent=W, file_path="docs/a.md"),
]


@pytest.mark.parametrize("index", range(len(SUBAGENT_CALLS)))
def test_session_gives_a_sub_agent_exactly_the_subagent_entrys_answer(root, index):
    seat_file(root, "tl")  # the sub-agent's parent holds a seat: a sub-agent is still judged as a sub-agent
    hook = json.loads(json.dumps(SUBAGENT_CALLS[index]).replace("{root}", str(root).replace("\\", "/")))
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    sub, ses = run(["subagent"], hook, env), run(["session"], hook, env)
    assert sub[0] == ses[0] and sub[2] == ses[2]
    assert sub[1].replace("(subagent)", "(session)") == ses[1]


@pytest.mark.parametrize("agent", [5, ["atrio-worker"], {"x": 1}, True, ""])
def test_session_places_a_call_whose_agent_type_is_not_a_name(root, agent):
    # neither rule set would apply on the sub-agent road (subagent_decide passes a type that is not text), so such a
    # call goes through the lookup and gets the rules of the seat its session holds
    seat_file(root, "cto")
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    hook = call("Write", file_path=p(root, "tools/x.py"))
    hook["agent_type"] = agent
    code, out, _ = run(["session"], hook, env)
    assert code == 0 and deny_reason(out).startswith("atrio guard: (session) tools/x.py is not on the write allowlist")
    hook["session_id"] = "plain"
    assert run(["session"], hook, env) == (0, "", "")


@pytest.mark.parametrize("agent", [5, ["atrio-worker"], {"x": 1}, True])
def test_session_refuses_a_type_that_is_not_a_name_on_a_root_that_is_not_the_main_checkout(root, tmp_path, agent):
    # the `subagent` entry refuses a non-main root for such a call; the `session` entry does the same, seats or none
    worktree = tmp_path / "wt"
    worktree.mkdir()
    (worktree / ".git").write_text("gitdir: x\n", encoding="utf-8")
    hook = call("Write", file_path=p(root, "tools/x.py"))
    hook["agent_type"] = agent
    for entry in ("subagent", "session"):
        code, out, err = run([entry], hook, {"CLAUDE_PROJECT_DIR": str(worktree)})
        assert code == 0 and err == "" and "is not the main checkout" in deny_reason(out), entry
    hook["agent_type"] = ""  # a window with no name at all: placed by the lookup, and a worktree has no seats
    assert run(["session"], hook, {"CLAUDE_PROJECT_DIR": str(worktree)}) == (0, "", "")


def test_session_end_to_end_allow_deny_and_crash(root):
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    assert run(["session"], call("Write", file_path=p(root, "tools/a.py")), env) == (0, "", "")
    raw_seat(root, "tl", "{")
    code, out, err = run(["session"], call("Write", file_path=p(root, "tools/a.py")), env)
    assert code == 0 and err == "" and "seats/tl.json" in deny_reason(out)
    for argv, hook in ((["session"], "not json"), (["session"], "[]"), (["session", "x"], call("Write"))):
        code, out, err = run(argv, hook, env)
        assert code == 2 and out == "" and "failed closed" in err, (argv, hook)


def test_session_needs_the_project_dir_and_a_checkout_only_to_judge_a_placed_window(root, tmp_path):
    hook = call("Write", file_path=p(root, "tools/a.py"))
    code, out, _ = run(["session"], hook, {})
    assert code == 0 and "CLAUDE_PROJECT_DIR" in deny_reason(out)
    worktree = tmp_path / "wt"  # a window opened in a folder that is not a main checkout, with no seats there
    worktree.mkdir()
    (worktree / ".git").write_text("gitdir: x\n", encoding="utf-8")
    assert run(["session"], hook, {"CLAUDE_PROJECT_DIR": str(worktree)}) == (0, "", "")
    (worktree / ".claude" / "atrio" / "seats").mkdir(parents=True)
    (worktree / ".claude" / "atrio" / "seats" / "tl.json").write_text(json.dumps({"session_id": "s1"}),
                                                                       encoding="utf-8")
    code, out, _ = run(["session"], hook, {"CLAUDE_PROJECT_DIR": str(worktree)})
    assert code == 0 and "not the main checkout" in deny_reason(out)


def test_session_run_as_a_script_under_isolated_mode(root):
    seat_file(root, "cto")
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(root)}
    cmd = [sys.executable, "-I", str(TOOLS / "atrio_guard.py"), "session"]

    def go(hook):
        return subprocess.run(cmd, input=json.dumps(hook), capture_output=True, text=True, env=env, timeout=60)
    ok = go(call("Write", file_path=p(root, "board/state/cto.md")))
    assert ok.returncode == 0 and ok.stdout == "" and ok.stderr == ""
    deny = go(call("Write", file_path=p(root, "tools/a.py")))
    assert deny.returncode == 0 and "atrio guard: (session)" in deny.stdout, deny.stderr


# -- derived from the contract, not from the code (consult atrio-20261212-4-tl-2, sections 1.2 and 2)

def test_contract_a_broken_seat_file_stops_the_ceos_plain_window_and_the_way_back_needs_no_tool(root):
    # The consult: one broken file stops the windows the guard cannot place, the CEO's included, with a reason that
    # names the file; the way back is the claim the role command makes, which rewrites the file and is no tool call.
    seat_file(root, "architect", session="arch")
    raw_seat(root, "tl", '{"session_id": "tl-window", "replaced": "not a list"}')
    for hook in (call("Write", session="ceo", file_path=p(root, "README.md")),
                 call("Bash", session="ceo", command="git status"), call("SendMessage", session="ceo", to="x"),
                 call("Write", session="tl-window", file_path=p(root, "board/state/tl.md"))):
        assert ".claude/atrio/seats/tl.json" in refused(sess, hook, root)
    sess(call("Write", session="arch", file_path=p(root, "board/state/architect.md")), root)  # a placed window works
    seat_file(root, "tl", session="tl-window", replaced=["old"])  # the claim, as the gauge writes it
    sess(call("Write", session="ceo", file_path=p(root, "README.md")), root)
    sess(call("Write", session="tl-window", file_path=p(root, "board/state/tl.md")), root)
    assert "no longer holds" in refused(sess, call("Write", session="old", file_path=p(root, "docs/a.md")), root)


def test_contract_a_replaced_holder_is_refused_by_the_session_entry_alone(root):
    # Live test 2 of consult atrio-20261212-2 section 7, in miniature: after a resume the skill's hook is gone, and
    # the settings entry alone must refuse the replaced holder's writes, spawns, messages, merges and pushes (I8).
    seat_file(root, "cto", session="new", replaced=["old"])
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    for hook in (call("Write", session="old", file_path=p(root, "board/BACKLOG.md")),
                 call("Agent", session="old", subagent_type="Explore"), call("SendMessage", session="old", to="tl"),
                 call("Bash", session="old", command="git merge issue/x"),
                 call("Bash", session="old", command="git push origin main")):
        code, out, _ = run(["session"], hook, env)
        assert code == 0 and "no longer holds the cto seat" in deny_reason(out), hook


# ------------------------------------------- the record folders follow the config's `records` key (atrio-20261214-1)

@pytest.mark.parametrize("records,denied,free", [
    (None, ["board/reviews/r.md", "BOARD/DECISIONS/d.md"], ["ops/reviews/r.md"]),
    ({"path": "ops"}, ["ops/reviews/r.md", "ops/decisions/d.md", "OPS/Reviews/r.md"], ["board/reviews/r.md"]),
    ({"branch": "atrio-records", "path": "ops"}, ["ops/reviews/r.md"], ["board/decisions/d.md"]),
], ids=["no-key", "on-the-integration-branch", "on-another-branch"])
def test_the_record_folders_follow_the_records_key(root, records, denied, free):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["paths"]["docs"] = cfg["paths"]["docs"] + ["ops/**"]
    if records is not None:
        cfg["records"] = records
    put_config(root, cfg)
    for agent in (W, "an-unnamed-type"):
        for tail in denied:
            reason = refused(tg.subagent_decide, call("Write", agent=agent, file_path=p(root, tail)), str(root))
            folder = (records or {}).get("path", "board")
            assert "record folders (%s/reviews, %s/decisions)" % (folder, folder) in reason, reason
        for tail in free:
            tg.subagent_decide(call("Write", agent=agent, file_path=p(root, tail)), str(root))


@pytest.mark.parametrize("records", [{"path": "a/../b"}, {"path": "x*"}, {"branch": "a..b", "path": "x"}, "board",
                                     {"path": "x", "other": 1}])
def test_a_malformed_records_key_refuses_a_workers_write(root, records):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["records"] = records
    put_config(root, cfg)
    refused(tg.subagent_decide, call("Write", agent=W, file_path=p(root, "docs/a.md")), str(root))


def test_an_unnamed_type_never_pushes_the_records_branch(root):
    # the review of eba57d94: the records branch joins the integration branch among the unnamed type's push targets
    cfg = json.loads(json.dumps(CONFIG))
    cfg["paths"]["docs"] = cfg["paths"]["docs"] + ["ops/**"]
    cfg["records"] = {"branch": "atrio-records", "path": "ops"}
    put_config(root, cfg)
    for command in ("git push origin atrio-records", "git push -u origin atrio-records", "git push origin main"):
        reason = refused(tg.subagent_decide, call("Bash", agent="made-up-type", command=command), str(root))
        assert "atrio-records" in reason, reason
    tg.subagent_decide(call("Bash", agent="made-up-type", command="git push origin issue/x"), str(root))
    cfg["records"] = {"path": "ops"}  # on the integration branch: no records branch to add
    put_config(root, cfg)
    tg.subagent_decide(call("Bash", agent="made-up-type", command="git push origin atrio-records"), str(root))


# -- a directive is the program's to write (T-29) --------------------------------------------------------------------

DIRECTIVE = "board/decisions/2026-12-27-directive-shelves.md"
NO_DIRECTIVE = [  # what a role writes by hand as before: each near the name the program uses
    "board/decisions/2026-12-27-waiver-shelves.md", "board/decisions/2026-12-27-go-for-the-directive-file.md",
    "board/decisions/2026-12-27-stop.md", "board/decisions/2026-12-27-answer-directive-wording.md",
    "board/decisions/2026-12-27-directive.md", "board/decisions/directive-shelves.md",
    "board/decisions/2026-12-27-directive-shelves.txt", "board/briefs/2026-12-27-directive-shelves.md",
    "docs/2026-12-27-directive-shelves.md", "board/decisions/asks/2026-12-27-directive-shelves.md",
]


def keyed(root, value="2026-12-27", **more):
    put_config(root, dict(CONFIG, final_word_from=value, **more))


@pytest.mark.parametrize("tool", ["Write", "Edit"])
@pytest.mark.parametrize("tail", [DIRECTIVE, "board/decisions/2026-12-25-directive-atrio-2-10.md",
                                  "Board/Decisions/2026-12-27-Directive-x.MD",
                                  ".worktrees/x/board/decisions/2026-12-27-directive-shelves.md"])
def test_nobody_writes_a_directive_by_hand(root, tool, tail):
    keyed(root)
    seat(root, "cto")
    why = refused(tg.role_decide, "atrio-cto", call(tool, file_path=p(root, tail)), str(root))
    assert "is a directive" in why and "tools/final_word.py directive <summary file>" in why, why
    assert "is a directive" in refused(tg.session_decide, call(tool, file_path=p(root, tail)), str(root))


@pytest.mark.parametrize("tail", NO_DIRECTIVE)
def test_the_other_records_are_written_as_before(root, tail):
    put_config(root, dict(CONFIG, final_word_from="2026-12-27",
                          write_allowlist={**CONFIG["write_allowlist"], "atrio-cto": ["board/**", "docs/**"]}))
    seat(root, "cto")
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, tail)), str(root))


def test_without_the_key_a_directive_is_written_as_before(root):
    seat(root, "cto")
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, DIRECTIVE)), str(root))
    tg.subagent_decide(call("Write", agent="loose", file_path=p(root, "docs/x.md")), str(root))


@pytest.mark.parametrize("tail", ["board/state/cto.md", DIRECTIVE])
def test_without_the_key_a_malformed_records_entry_changes_nothing(root, tail):
    put_config(root, dict(CONFIG, records="board"))
    seat(root, "cto")
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, tail)), str(root))
    keyed(root, records="board")
    assert "records" in refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, tail)), str(root))


def test_the_directive_lies_in_the_projects_own_records_folder(root):
    put_config(root, dict(CONFIG, final_word_from="2026-12-27", records={"path": "journal"},
                          write_allowlist={**CONFIG["write_allowlist"], "atrio-cto": ["board/**", "journal/**"]}))
    seat(root, "cto")
    assert "is a directive" in refused(tg.role_decide, "atrio-cto", call(
        "Write", file_path=p(root, "journal/decisions/2026-12-27-directive-x.md")), str(root))
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, DIRECTIVE)), str(root))


@pytest.mark.parametrize("value", ["", "2026-13-01", "soon", None, 20261227])
def test_a_key_that_is_no_day_refuses_the_directive(root, value):
    keyed(root, value)
    seat(root, "cto")
    why = refused(tg.role_decide, "atrio-cto", call("Write", file_path=p(root, DIRECTIVE)), str(root))
    assert "final_word_from must be a day" in why, why
    tg.role_decide("atrio-cto", call("Write", file_path=p(root, "board/state/cto.md")), str(root))


@pytest.mark.parametrize("entry", [{"no_merge": True}, {"no_write": "governing", "no_write_paths": []},
                                   {"tools": ["Write"]}])
def test_no_sub_agent_writes_a_directive(root, entry):
    keyed(root, sub_agents={"atrio-worker": entry})
    why = refused(tg.subagent_decide, call("Write", agent="atrio-worker", file_path=p(root, DIRECTIVE)), str(root))
    assert "is a directive" in why, why
    tg.subagent_decide(call("Write", agent="atrio-worker", file_path=p(root, NO_DIRECTIVE[0])), str(root))
