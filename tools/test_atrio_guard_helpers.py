"""A role's own helper and every sub-agent held to its parent (brief atrio-20261216-2, the guard lane).

The design is consult atrio-20261217-7, addendum A1. Spawn lists per role (with the old key as the fallback), a
`tools` list that judges every tool of a sub-agent, a message only to the parent, a connector only if the entry
lists it. The helper entries below are the ones the CEO's /atrio window writes into the config after this lane.
"""
import json
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard as tg  # noqa: E402
from test_atrio_guard import CONFIG, R, W, call, p, put_config, refused, run, seat  # noqa: E402

HELPER = "pj-cto-helper"
READ_TOOLS = ["Read", "Grep", "Glob", "Bash"]
SPAWN = {
    "cto": [HELPER, "claude-code-guide", "web-fetch"],
    "architect": ["pj-architect-helper", "claude-code-guide", "web-fetch"],
    "tl": [W, R, "pj-tl-helper", "claude-code-guide", "web-fetch"],
}
STARTER = "cl" + "aude"  # the guard refuses any command that names the program, so the tests spell it apart


def helper_config(**extra):
    cfg = json.loads(json.dumps(CONFIG))
    cfg["spawn_agent_types"] = SPAWN
    cfg["sub_agents"][HELPER] = {"tools": READ_TOOLS, "write_only_outside_repo": True, "no_commit_or_push": True,
                                 "no_merge": True}
    cfg["sub_agents"]["pj-connector-helper"] = {"tools": READ_TOOLS + ["mcp__docs__read"]}
    cfg.update(extra)
    return cfg


@pytest.fixture
def root(tmp_path):
    r = tmp_path / "repo"
    (r / ".git").mkdir(parents=True)
    (r / ".claude" / "atrio" / "seats").mkdir(parents=True)
    put_config(r, helper_config())
    (tmp_path / "outside").mkdir()
    for name in ("cto", "architect", "tl"):
        seat(r, name, session="s-" + name)
    return r


def agent_call(role, kind, **extra):
    return call("Agent", session="s-" + role.split("-")[-1], subagent_type=kind, **extra)


# -- spawn lists per role --------------------------------------------------------------------------------------------

@pytest.mark.parametrize("role", ["atrio-cto", "atrio-architect", "atrio-tl"])
def test_each_role_starts_only_the_types_of_its_own_list(root, role):
    own = SPAWN[role.split("-")[-1]]
    for kind in own:
        tg.role_decide(role, agent_call(role, kind, prompt="x"), str(root))
    others = {t for lst in SPAWN.values() for t in lst} - set(own)
    for kind in sorted(others) + ["Explore", "Plan", "general-purpose", "fork", "", None]:
        assert "spawn list" in refused(tg.role_decide, role, agent_call(role, kind), str(root))


def test_another_roles_helper_is_refused_at_the_spawn(root):
    reason = refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "pj-tl-helper"), str(root))
    assert "pj-tl-helper" in reason
    refused(tg.role_decide, "atrio-architect", agent_call("atrio-architect", HELPER), str(root))
    refused(tg.role_decide, "atrio-tl", agent_call("atrio-tl", HELPER), str(root))


def test_the_tl_is_refused_a_general_purpose_type_and_a_fork(root):
    for kind in ("general-purpose", "fork", None):
        refused(tg.role_decide, "atrio-tl", agent_call("atrio-tl", kind), str(root))
    refused(tg.role_decide, "atrio-tl", call("Agent", session="s-tl", prompt="no type"), str(root))
    refused(tg.role_decide, "atrio-tl", call("Task", session="s-tl", subagent_type="general-purpose"), str(root))


def test_several_helpers_of_the_roles_own_run_at_once(root):
    for _ in range(3):
        tg.role_decide("atrio-cto", agent_call("atrio-cto", HELPER, prompt="one of three"), str(root))


def test_the_session_entry_holds_the_same_lists(root):
    tg.session_decide(agent_call("atrio-tl", "pj-tl-helper"), str(root))
    refused(tg.session_decide, agent_call("atrio-tl", "Explore"), str(root))
    refused(tg.session_decide, agent_call("atrio-cto", "pj-tl-helper"), str(root))


def test_old_key_is_the_fallback_for_the_cto_and_the_architect(root):
    put_config(root, CONFIG)  # today's config: no spawn_agent_types
    for role in ("atrio-cto", "atrio-architect"):
        for kind in ("Explore", "Plan", "claude-code-guide", "web-fetch"):
            tg.role_decide(role, agent_call(role, kind), str(root))
        for kind in ("atrio-worker", "general-purpose", "fork", None):
            assert "read-only" in refused(tg.role_decide, role, agent_call(role, kind), str(root))
    for kind in ("atrio-worker", "general-purpose", "Explore"):  # the TL has no limit on today's config
        tg.role_decide("atrio-tl", agent_call("atrio-tl", kind), str(root))


def test_the_new_key_wins_over_the_old_one_per_role(root):
    put_config(root, helper_config(readonly_agent_types=["Explore"]))
    refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "Explore"), str(root))
    tg.role_decide("atrio-cto", agent_call("atrio-cto", HELPER), str(root))


@pytest.mark.parametrize("table", [
    {"tl": SPAWN["tl"]}, {"cto": SPAWN["cto"], "architect": SPAWN["architect"]},
    {**SPAWN, "TL": SPAWN["tl"]}, {**SPAWN, "team_lead": SPAWN["tl"]}, {**SPAWN, "tl-x": SPAWN["tl"]}, {},
])
def test_a_table_that_lacks_a_seat_kind_or_names_a_wrong_one_refuses(root, table):
    put_config(root, helper_config(spawn_agent_types=table, readonly_agent_types=["Explore"]))
    for role in ("atrio-cto", "atrio-architect", "atrio-tl"):
        reason = refused(tg.role_decide, role, agent_call(role, "claude-code-guide"), str(root))
        assert "spawn_agent_types" in reason


def test_an_absent_table_keeps_the_v26_behaviour(root):
    cfg = helper_config()
    del cfg["spawn_agent_types"]
    put_config(root, cfg)
    tg.role_decide("atrio-cto", agent_call("atrio-cto", "Explore"), str(root))
    tg.role_decide("atrio-tl", agent_call("atrio-tl", "general-purpose"), str(root))


@pytest.mark.parametrize("bad", ["Explore", ["Explore"], 3, {"cto": "Explore"}, {"cto": [1]}, {"cto": ["a/../b"]}, None,
                                 False, ""])
def test_a_malformed_spawn_table_refuses_the_cto(root, bad):
    put_config(root, helper_config(spawn_agent_types=bad))
    refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "claude-code-guide"), str(root))


@pytest.mark.parametrize("role", ["atrio-cto", "atrio-architect", "atrio-tl"])
def test_a_null_spawn_table_is_malformed_not_absent(root, role):
    # round 3, should-fix 2: only a missing key reads as absent; a present null must not fall back to the old list
    # (the CTO and the Architect) or to no limit (the TL)
    put_config(root, helper_config(spawn_agent_types=None, readonly_agent_types=["claude-code-guide", "Explore"]))
    for kind in ("claude-code-guide", "Explore", "general-purpose"):
        assert "spawn_agent_types" in refused(tg.role_decide, role, agent_call(role, kind), str(root))
    assert "spawn_agent_types" in refused(tg.session_decide, agent_call(role, "Explore"), str(root))


def test_a_malformed_tl_entry_refuses_the_tl(root):
    put_config(root, helper_config(spawn_agent_types={"tl": "x"}))
    refused(tg.role_decide, "atrio-tl", agent_call("atrio-tl", W), str(root))


def test_no_list_at_all_still_refuses_the_cto(root):
    cfg = helper_config()
    del cfg["spawn_agent_types"]
    del cfg["readonly_agent_types"]
    put_config(root, cfg)
    refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "claude-code-guide"), str(root))


# -- a tools list judges every tool ----------------------------------------------------------------------------------

@pytest.mark.parametrize("tool,fields", [
    ("SendMessage", {"to": "main", "message": "hi"}), ("SendMessage", {"to": "x", "message": "hi"}),
    ("Agent", {"subagent_type": "Explore"}), ("Task", {"subagent_type": "Explore"}),
    ("mcp__mail__send", {}), ("mcp__docs__read", {}), ("WebFetch", {"url": "https://example.org"}),
    ("ToolSearch", {"query": "select:SendMessage"}), ("Write", {"file_path": "x"}), ("Edit", {"file_path": "x"}),
    ("NotebookEdit", {"notebook_path": "x"}), ("PushNotification", {}), ("ScheduleWakeup", {}), ("", {}),
])
def test_helper_is_refused_any_tool_off_its_list(root, tool, fields):
    reason = refused(tg.subagent_decide, call(tool, agent=HELPER, **fields), str(root))
    assert "tools its entry lists" in reason


@pytest.mark.parametrize("tool,fields", [
    ("Read", {"file_path": "x"}), ("Grep", {"pattern": "x"}), ("Glob", {"pattern": "*"}),
    ("Bash", {"command": "git log --oneline -5"}), ("Bash", {"command": "git status"}),
])
def test_helper_passes_the_tools_on_its_list(root, tool, fields):
    tg.subagent_decide(call(tool, agent=HELPER, **fields), str(root))


@pytest.mark.parametrize("command", ["git commit -m x", "git push origin issue/x", "git push origin main",
                                     "git merge x", "gh pr merge 3", "git rebase main"])
def test_helper_shell_refuses_commit_push_merge(root, command):
    refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command), str(root))


@pytest.mark.parametrize("command", [
    "echo x > .claude/atrio.json", "tee skills/atrio/STANDARD.md", "cp a .claude/agents/b.md",
    "sed -i s/a/b/ CLAUDE.md", "echo x >> board/state/cto.md", "echo x > docs/a.md", "tee tools/a.py",
    "cp a tools/b.py", "sed -i s/a/b/ docs/x.md",
    "echo x > board/reviews/r.md", "echo x > .worktrees/w1/tools/a.py", "cd docs && echo x > a.md"])
def test_helper_shell_writes_anywhere_in_the_repository_are_refused(root, command):
    # an entry with a tools list writes nothing in the repository (A1, I9): the scanner's drift guard, every path
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command), str(root))
    assert "inside the repository" in reason or "may not write" in reason


def test_helper_shell_write_by_full_path_in_the_repository_is_refused(root):
    target = p(root, "docs/a.md").replace("\\", "/")
    refused(tg.subagent_decide, call("Bash", agent=HELPER, command="echo x > " + target), str(root))


def test_reviewer_shell_rule_is_left_as_it_was(root):
    # the reviewer's entry has no tools list: only the protected classes are read (named for the Architect)
    tg.subagent_decide(call("Bash", agent=R, command="echo x > docs/a.md"), str(root))
    refused(tg.subagent_decide, call("Bash", agent=R, command="echo x > .claude/a.md"), str(root))


def test_helper_shell_may_write_outside_the_repository(root, tmp_path):
    target = (tmp_path / "outside" / "m.txt").as_posix()
    tg.subagent_decide(call("Bash", agent=HELPER, command="echo x > " + target), str(root))


# -- round 3: no shell write of a helper anywhere in the repository, the root and the worktrees included -------------

TOOLS_ONLY = "pj-tools-only"  # an entry with a tools list and none of the three keys (should-fix 3)
# `{x}` is the place written, `{out}` a folder outside the repository
INTO = ["cp {out}/r.md {x}", "cp -r {out}/d {x}", "mv {out}/r.md {x}", "mv -f {out}/r.md {x}", "cp -t {x} {out}/r.md",
        "rsync -a {out}/ {x}", "install {out}/r.md {x}", "Copy-Item {out}/r.md {x}",
        "Copy-Item -Path {out}/r.md -Destination {x}", "Move-Item {out}/r.md {x}", "copy {out}/r.md {x}"]
FILE_ONLY = ["echo x > {x}", "echo x >> {x}", "date | tee {x}", "touch {x}", "sed -i s/a/b/ {x}", "Set-Content {x} 'x'",
             "Add-Content -Path {x} -Value 'x'", "Out-File -FilePath {x}", "New-Item {x}"]
REMOVE = ["rm {x}", "rm -rf {x}", "rmdir {x}", "unlink {x}", "del {x}", "mv {x} {out}/gone", "Remove-Item {x}",
          "Remove-Item -Recurse -Force {x}", "Move-Item {x} {out}/gone", "Move-Item -Path {x} -Destination {out}/gone"]
FILES = ["a.md", "docs/a.md", ".worktrees/w1/docs/a.md", ".worktrees/w1/a.md", "{root}/a.md",
         "{root}/.worktrees/w1/docs/a.md"]
FOLDERS = [".", "./", ".worktrees/w1", ".worktrees/w1/", ".WORKTREES/w1", ".worktrees\\w1", "{root}",
           "{root}/.worktrees/w1"]
SHELL_CASES = ([(f, x) for x in FILES for f in INTO + FILE_ONLY + REMOVE]
               + [(f, x) for x in FOLDERS for f in INTO + REMOVE])


def shell_config(root):
    """The helper and a tools-only entry, each holding both shells, so the shell rule is what decides."""
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = READ_TOOLS + ["PowerShell"]
    cfg["sub_agents"][TOOLS_ONLY] = {"tools": READ_TOOLS + ["PowerShell"]}
    put_config(root, cfg)


def _fill(root, tmp_path, form, place):
    shell_config(root)
    (root / ".worktrees" / "w1" / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs").mkdir(exist_ok=True)
    out, top = (tmp_path / "outside").as_posix(), root.as_posix()
    return form.format(x=place.format(root=top), out=out, root=top, parent=root.parent.as_posix(),
                       drive=Path(root.anchor).as_posix())


@pytest.mark.parametrize("agent", [HELPER, TOOLS_ONLY])
@pytest.mark.parametrize("form,place", SHELL_CASES)
def test_a_helpers_shell_write_at_the_root_or_in_a_worktree_is_refused(root, tmp_path, agent, form, place):
    # must-fix 1 and should-fix 3 of the round-2 review: into the root, into or on a worktree folder, by every form
    # the scanner reads, destructive ones included, for a full helper entry and for a tools-only one
    command = _fill(root, tmp_path, form, place)
    for tool in ("Bash", "PowerShell"):
        reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
        assert "(I9)" in reason and "inside the repository" in reason, (command, reason)


@pytest.mark.parametrize("command", ["cp {out}/r.md .", "cp {out}/r.md {root}", "cp {out}/r.md {root}/",
                                     "cd docs && cp {out}/r.md ..", "cd docs && mv {out}/r.md ../",
                                     "cd .worktrees/w1 && cp {out}/r.md .", "cd {root}/.worktrees && rm -rf w1",
                                     "cd {root}/.worktrees && cp {out}/r.md w1", "rsync -a {out}/ ./",
                                     "Set-Location .worktrees; Remove-Item -Recurse w1"])
def test_the_reviews_ten_inputs_and_their_cd_forms_are_refused(root, tmp_path, command):
    command = _fill(root, tmp_path, command, "")
    for tool in ("Bash", "PowerShell"):
        assert "(I9)" in refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))


def test_the_tl_and_a_worker_still_remove_a_worktree_folder_and_copy_into_the_root(root, tmp_path):
    # a role's own calls and a worker's carry no whole-repository rule: unchanged by round 3
    for form in ("rm -rf .worktrees/w1", "Remove-Item -Recurse -Force .worktrees\\w1", "cp {out}/r.md .",
                 "cp {out}/r.md .worktrees/w1", "mv .worktrees/w1 {out}/gone"):
        command = _fill(root, tmp_path, form, "")
        for tool in ("Bash", "PowerShell"):
            tg.role_decide("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
            tg.session_decide(call(tool, session="s-tl", command=command, cwd=root), str(root))
            tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))
            refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))


@pytest.mark.parametrize("agent", [HELPER, TOOLS_ONLY])
def test_a_helper_may_still_write_and_remove_outside_the_repository(root, tmp_path, agent):
    for form in ("echo x > {out}/m.txt", "cp docs/a.md {out}/a.md", "rm -rf {out}/old", "mv {out}/a {out}/b",
                 "Set-Content {out}/m.txt 'x'", "Remove-Item -Recurse {out}/old", "git log > {out}/log.txt",
                 "cp {out}/r.md ..", "git status 2>/dev/null", "ls > /dev/null 2>&1"):
        command = _fill(root, tmp_path, form, "")
        for tool in ("Bash", "PowerShell"):
            tg.subagent_decide(call(tool, agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("name", ['"docs/a."', '"docs/a "', "docs/\u00e9.md", '"a."', '"tools/b. "', "docs/a:x"])
def test_a_helpers_write_to_a_name_the_guard_cannot_place_is_refused(root, name):
    # a name outside the closed name set inside the repository (Windows drops a trailing dot or space, so `docs/a.`
    # writes docs/a); the path rules cannot place it, and a helper writes only by a plain full path outside
    for form in ("echo x > %s", "cp README.md %s", "rm %s"):
        reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command=form % name), str(root))
        assert "(I9)" in reason and "cannot place" in reason


@pytest.mark.parametrize("command", ["rm -rf ..", "rm -rf ../", "cd docs && rm -rf ../..", "mv .. {out}/gone",
                                     "Remove-Item -Recurse -Force ..", "rm -rf {parent}", "rmdir {parent}",
                                     "rm -rf ../..", "rm -rf {drive}"])
def test_removing_a_folder_that_holds_the_repository_is_refused(root, tmp_path, command):
    # removing or moving a folder above the root takes the repository with it: refused as the root is
    command = _fill(root, tmp_path, command, "")
    for tool in ("Bash", "PowerShell"):
        assert "(I9)" in refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))
        reason = refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
        assert "repository root" in reason
        refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


def test_a_folder_beside_the_repository_may_still_be_removed(root, tmp_path):
    for command in ("rm -rf ../outside/old", "rm -rf {out}", "mv ../outside ../elsewhere"):
        command = _fill(root, tmp_path, command, "")
        tg.role_decide("atrio-tl", call("Bash", session="s-tl", command=command, cwd=root), str(root))
        tg.subagent_decide(call("Bash", agent=HELPER, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", [STARTER + " -p hi", STARTER, "npx " + STARTER, "bash -c '%s -p x'" % STARTER])
def test_helper_shell_never_starts_the_program(root, command):
    refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command), str(root))


def test_helper_file_write_in_the_repository_is_refused_even_if_listed(root):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = READ_TOOLS + ["Write"]
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Write", agent=HELPER, file_path=p(root, "docs/a.md")), str(root))
    assert "outside the repository" in reason


@pytest.mark.parametrize("tools", [None, [], "Read"])
def test_a_null_or_empty_tools_value_refuses_what_it_does_not_name(root, tools):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = tools
    put_config(root, cfg)
    refused(tg.subagent_decide, call("SendMessage", agent=HELPER, to="main"), str(root))
    refused(tg.subagent_decide, call("Grep", agent=HELPER, pattern="x"), str(root))


def test_a_tools_value_of_the_wrong_type_refuses_the_entry(root):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = [1]
    put_config(root, cfg)
    assert "malformed" in refused(tg.subagent_decide, call("Read", agent=HELPER, file_path="x"), str(root))


def test_an_entry_without_tools_judges_the_other_tools_as_before(root):
    for agent in (W, R, "general-purpose", "Explore", "made-up"):
        for tool in ("Read", "Grep", "WebFetch", "Agent", "ToolSearch"):
            tg.subagent_decide(call(tool, agent=agent), str(root))


# -- a message only to the parent ------------------------------------------------------------------------------------

@pytest.mark.parametrize("agent", [W, R, "general-purpose", "Explore", "made-up"])
@pytest.mark.parametrize("to", ["x", "tl", "cto", "pj-tl-helper", "*", "", None, "Main", ["main"], 3,
                                "main2", "main ", "main/x"])
def test_a_sub_agent_sends_a_message_only_to_its_parent(root, agent, to):
    hook = call("SendMessage", agent=agent, message="hi")
    if to is not None:
        hook["tool_input"]["to"] = to
    assert "parent" in refused(tg.subagent_decide, hook, str(root))


@pytest.mark.parametrize("agent", [W, R, "general-purpose", "Explore", "made-up"])
def test_a_message_to_main_passes_for_an_entry_without_tools(root, agent):
    tg.subagent_decide(call("SendMessage", agent=agent, to="main", message="done"), str(root))


def test_a_message_to_main_needs_the_name_on_a_tools_list(root):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = READ_TOOLS + ["SendMessage"]
    put_config(root, cfg)
    tg.subagent_decide(call("SendMessage", agent=HELPER, to="main", message="done"), str(root))
    assert "parent" in refused(tg.subagent_decide, call("SendMessage", agent=HELPER, to="tl"), str(root))


def test_a_message_without_tool_input_is_refused(root):
    hook = call("SendMessage", agent=W)
    hook["tool_input"] = "x"
    refused(tg.subagent_decide, hook, str(root))


def test_the_main_window_may_still_message_anyone(root):
    tg.subagent_decide(call("SendMessage", to="x"), str(root))  # no agent_type: not the sub-agent guard's business
    tg.session_decide(call("SendMessage", session="s-cto", to="x"), str(root))


# -- a connector only if the entry lists it --------------------------------------------------------------------------

@pytest.mark.parametrize("agent", [W, R, "general-purpose", "Explore", "made-up"])
def test_a_connector_tool_is_refused_for_an_entry_without_tools(root, agent):
    for tool in ("mcp__mail__send", "mcp__docs__read", "mcp__x"):
        assert "connector" in refused(tg.subagent_decide, call(tool, agent=agent), str(root))


def test_a_listed_connector_passes_and_only_that_one(root):
    tg.subagent_decide(call("mcp__docs__read", agent="pj-connector-helper"), str(root))
    refused(tg.subagent_decide, call("mcp__docs__write", agent="pj-connector-helper"), str(root))
    refused(tg.subagent_decide, call("mcp__docs__read", agent=HELPER), str(root))


def test_a_connector_name_is_matched_whole_not_by_prefix(root):
    refused(tg.subagent_decide, call("mcp__docs__read_all", agent="pj-connector-helper"), str(root))
    refused(tg.subagent_decide, call("MCP__docs__read", agent="pj-connector-helper"), str(root))


def test_the_main_window_keeps_its_connectors(root):
    tg.subagent_decide(call("mcp__mail__send"), str(root))
    tg.session_decide(call("mcp__mail__send", session="s-cto"), str(root))


# -- the refusal's form, through main() ------------------------------------------------------------------------------

def test_refusals_name_their_entry_through_main(root):
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    for entry in ("session", "subagent"):
        for hook in (call("SendMessage", agent=W, to="x"), call("mcp__mail__send", agent=W),
                     call("Agent", agent=HELPER, subagent_type="Explore")):
            code, out, err = run([entry], hook, env)
            reason = json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]
            assert code == 0 and reason.startswith("atrio guard: (%s) " % entry), (out, err)
    code, out, _ = run(["role", "atrio-cto"], agent_call("atrio-cto", "Explore"), env)
    reason = json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]
    assert reason.startswith("atrio guard: (role atrio-cto) ")


def test_a_broken_config_refuses_a_sub_agents_read_too(root):
    (root / ".claude" / "atrio.json").write_text("{", encoding="utf-8")
    assert "atrio.json" in refused(tg.subagent_decide, call("Read", agent=HELPER, file_path="x"), str(root))


def test_todays_config_changes_nothing_for_a_worker_or_a_reviewer(root):
    put_config(root, CONFIG)
    tg.subagent_decide(call("Read", agent=W, file_path="x"), str(root))
    tg.subagent_decide(call("Bash", agent=W, command="git push origin issue/x"), str(root))
    tg.subagent_decide(call("Bash", agent=R, command="git log"), str(root))
    put_config(root, {k: v for k, v in CONFIG.items() if k != "sub_agents"})
    tg.subagent_decide(call("Read", agent=W, file_path="x"), str(root))  # no section: a read was never judged
    refused(tg.subagent_decide, call("Bash", agent=W, command="git status"), str(root))


# -- B: a sub_agents section that is present but not a table ---------------------------------------------------------

@pytest.mark.parametrize("bad", [[], "x", None, 3, [HELPER]])
@pytest.mark.parametrize("tool,fields", [("Read", {"file_path": "x"}), ("Grep", {"pattern": "x"}),
                                         ("Agent", {"subagent_type": "Explore"}), ("SendMessage", {"to": "main"}),
                                         ("mcp__mail__send", {}), ("Bash", {"command": "git status"})])
def test_a_sub_agents_section_that_is_not_a_table_refuses_every_sub_agent_call(root, bad, tool, fields):
    cfg = helper_config()
    cfg["sub_agents"] = bad
    put_config(root, cfg)
    for agent in (HELPER, W, "made-up"):
        assert "sub_agents" in refused(tg.subagent_decide, call(tool, agent=agent, **fields), str(root))


def test_an_absent_sub_agents_key_stays_lenient_for_other_tools(root):
    cfg = helper_config()
    del cfg["sub_agents"]
    put_config(root, cfg)
    tg.subagent_decide(call("Read", agent=W, file_path="x"), str(root))
    tg.subagent_decide(call("SendMessage", agent=W, to="main"), str(root))
    refused(tg.subagent_decide, call("SendMessage", agent=W, to="tl"), str(root))


# -- D: tools that reach someone outside the session, refused to every sub-agent -------------------------------------

OUTWARD = ["ListMcpResourcesTool", "ReadMcpResourceTool", "PushNotification", "SendUserFile", "RemoteTrigger"]


@pytest.mark.parametrize("tool", OUTWARD)
@pytest.mark.parametrize("agent", [W, R, "general-purpose", "Explore", "made-up"])
def test_outward_tools_are_refused_for_an_entry_without_tools(root, agent, tool):
    assert "outward" in refused(tg.subagent_decide, call(tool, agent=agent), str(root))


@pytest.mark.parametrize("tool", OUTWARD)
def test_outward_tools_are_refused_even_when_a_tools_list_names_them(root, tool):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = READ_TOOLS + [tool]
    put_config(root, cfg)
    assert "outward" in refused(tg.subagent_decide, call(tool, agent=HELPER), str(root))


@pytest.mark.parametrize("tool", OUTWARD)
def test_outward_tools_are_not_the_main_windows_business(root, tool):
    tg.subagent_decide(call(tool), str(root))
    tg.session_decide(call(tool, session="s-cto"), str(root))


# -- the nice ones ---------------------------------------------------------------------------------------------------

def test_the_spawn_refusal_names_the_list_it_read(root):
    assert "spawn_agent_types.tl" in refused(tg.role_decide, "atrio-tl", agent_call("atrio-tl", "Explore"), str(root))
    assert "spawn_agent_types.cto" in refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "Explore"),
                                              str(root))
    put_config(root, CONFIG)
    assert "readonly_agent_types" in refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "atrio-worker"),
                                             str(root))


@pytest.mark.parametrize("tools", [None, []])
def test_an_empty_or_null_tools_value_is_named_in_the_refusal(root, tools):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = tools
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Read", agent=HELPER, file_path="x"), str(root))
    assert "empty or null" in reason


def test_a_comma_string_for_tools_is_refused_as_malformed(root):
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["tools"] = "Read,Grep"
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Read", agent=HELPER, file_path="x"), str(root))
    assert "malformed" in reason and "comma" in reason


def test_a_helpers_refused_commit_uses_the_helpers_own_sentence(root):
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command="git commit -m x"), str(root))
    assert "review" not in reason and "(I9)" in reason
    reason = refused(tg.subagent_decide, call("Bash", agent=R, command="git commit -m x"), str(root))
    assert "(I4)" in reason


# -- round 4: the fold of the top-tier review at 2ed63ee4 ------------------------------------------------------------

@pytest.mark.parametrize("command", ["echo x > docs/a.", 'echo x > "docs/a."', "echo x > //server/share/x.txt"])
def test_the_tl_and_a_worker_pass_a_write_the_guard_cannot_place(root, command):
    # should-fix 1: a name the path rules cannot place is a named limit of the scan for a role and a worker, not a
    # crash (the guard would exit 2) and not a refusal; a helper is refused it, inside the repository or out
    shell_config(root)
    for tool in ("Bash", "PowerShell"):
        tg.role_decide("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
        tg.session_decide(call(tool, session="s-tl", command=command, cwd=root), str(root))
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))
        reason = refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))
        assert "cannot place" in reason and "(I9)" in reason


def test_a_helper_is_told_a_holder_folder_holds_the_repository(root, tmp_path):
    # nice-to-have 4: `..` is not inside the repository, it holds it
    for command in ("rm -rf ..", "rm -rf {parent}"):
        command = _fill(root, tmp_path, command, "")
        reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command, cwd=root), str(root))
        assert "a folder that holds it" in reason and "which is inside it" not in reason
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command="echo x > docs/a.md", cwd=root), str(root))
    assert "which is inside it" in reason


HELPER_GIT = ["git commit -m x", "git push origin issue/x", "git push origin main", "git merge x", "git reset --hard",
              "git clean -fd", "git checkout -- docs/a.md"]


@pytest.mark.parametrize("command", HELPER_GIT)
def test_a_tools_only_entry_is_refused_commit_push_merge_and_the_checkout_changes(root, command):
    # should-fix 3: an entry with a tools list is a helper and carries no_commit_or_push and no_merge whether or not
    # it names them (I9's shell clause has no condition)
    shell_config(root)
    for agent in (TOOLS_ONLY, HELPER):
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
            assert "(I9)" in reason and "review" not in reason, (agent, command, reason)


def test_a_tools_only_entry_never_merges_by_gh_either(root):
    # `git merge` is refused by the commit rule too; `gh pr merge` only by the merge rule
    shell_config(root)
    for tool in ("Bash", "PowerShell"):
        reason = refused(tg.subagent_decide, call(tool, agent=TOOLS_ONLY, command="gh pr merge 3", cwd=root), str(root))
        assert "never merges (I9)" in reason


def test_an_entry_without_tools_keeps_the_keys_it_names(root):
    # the fold reads `tools` only: a worker, a reviewer, an unnamed type and a plain entry are judged as before
    cfg = helper_config()
    cfg["sub_agents"]["pj-plain"] = {"no_write": ["governing"]}
    put_config(root, cfg)
    worker_passes = ["git commit -m x", "git push origin issue/x", "git reset --hard", "git clean -fd",
                     "git checkout -- docs/a.md"]
    for command in worker_passes:
        tg.subagent_decide(call("Bash", agent=W, command=command), str(root))
        tg.subagent_decide(call("Bash", agent="made-up", command=command), str(root))
    for command in HELPER_GIT:
        tg.subagent_decide(call("Bash", agent="pj-plain", command=command), str(root))
        assert "(I4)" in refused(tg.subagent_decide, call("Bash", agent=R, command=command), str(root))
    for command in ("git merge x", "git push origin main"):
        assert "(I3)" in refused(tg.subagent_decide, call("Bash", agent=W, command=command), str(root))
        assert "(I3)" in refused(tg.subagent_decide, call("Bash", agent="made-up", command=command), str(root))


# -- round 4: a line continuation joins the next line to the command (the review's outside finding 1) ---------------

MARKS = {"Bash": "\\\n", "PowerShell": "`\n"}  # `^` in a case below is the shell's continuation


def _continued(root, tmp_path, form, tool):
    return _fill(root, tmp_path, form, "").replace("^", MARKS[tool])


@pytest.mark.parametrize("tool", ["Bash", "PowerShell"])
@pytest.mark.parametrize("form", ["cp {out}/r.md ^ .claude/atrio.json", "cp ^ {out}/r.md .claude/atrio.json",
                                  "rm -rf ^ .claude", "rm ^ -rf .claude", "Remove-Item -Recurse ^ .claude"])
def test_a_continuation_does_not_hide_a_governing_write(root, tmp_path, tool, form):
    command = _continued(root, tmp_path, form, tool)
    refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
    refused(tg.session_decide, call(tool, session="s-tl", command=command, cwd=root), str(root))
    for agent in (W, R):
        refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("tool", ["Bash", "PowerShell"])
@pytest.mark.parametrize("form", ["git ^ merge x", "git merge ^ x", "gh pr ^ merge 3", "git ^ push origin main",
                                  "git push origin ^ main", "git ^ commit -m x"])
def test_a_continuation_does_not_hide_a_merge_or_a_push(root, tmp_path, tool, form):
    shell_config(root)
    command = _continued(root, tmp_path, form, tool)
    one_line = command.replace(MARKS[tool], "")
    for agent in (W, HELPER, R):
        hook = call(tool, agent=agent, command=one_line, cwd=root)
        try:
            tg.subagent_decide(hook, str(root))
            expected = None
        except tg.Refuse as exc:
            expected = str(exc)
        if expected is None:  # the one-line form passes for this agent (a worker's commit, a reviewer's gh merge)
            tg.subagent_decide(call(tool, agent=agent, command=command, cwd=root), str(root))
        else:
            assert refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root),
                           str(root)) == expected
    if "commit" not in form:
        for agent in (W, HELPER):
            refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
    if "gh" not in form:
        refused(tg.subagent_decide, call(tool, agent=R, command=command, cwd=root), str(root))


@pytest.mark.parametrize("tool", ["Bash", "PowerShell"])
@pytest.mark.parametrize("form", ["cp {out}/r.md ^ docs/", "cp ^ {out}/r.md docs/a.md", "rm -rf ^ .worktrees/w1",
                                  "Remove-Item -Recurse -Force ^ .worktrees/w1"])
def test_a_continuation_does_not_hide_a_helpers_write_in_the_repository(root, tmp_path, tool, form):
    command = _continued(root, tmp_path, form, tool)
    for agent in (HELPER, TOOLS_ONLY):
        assert "(I9)" in refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command,tool", [
    ('git commit -m "one \\\n two"', "Bash"),
    ('Write-Output "one `\n two"', "PowerShell"),
    ("echo 'one \\\n two'", "Bash"),
    ("# a note \\\nrm -rf .claude", "Bash"),
    ("# a note `\nrm -rf .claude", "PowerShell"),
    ("echo \\\\\nrm -rf .claude", "Bash"),
    ("cat <<'EOF' > n.md\nfoo \\\nEOF\nrm -rf .claude", "Bash"),
    ("cat <<EOF > n.md\ngit \\\n  merge x\nEOF", "Bash"),
    ("dir C:\\\nRemove-Item -Recurse .claude", "PowerShell"),
    ("echo `date`\nrm -rf .claude", "Bash"),
])
def test_a_continuation_is_joined_only_where_the_shell_joins_it(command, tool):
    # inside quotes, in a comment, after an escaped mark, in a here-document body, or with the other shell's mark,
    # the text keeps the reading it had: the newline still ends the command line
    assert tg._join_continuations(command, tool) == command
    assert tg._join_continuations("git \\\nmerge x", "Read") == "git \\\nmerge x"


@pytest.mark.parametrize("command,tool", [
    ("# a note \\\nrm -rf .claude", "Bash"), ("# a note `\nrm -rf .claude", "PowerShell"),
    ("echo \\\\\nrm -rf .claude", "Bash"), ("cat <<'EOF' > n.md\nfoo \\\nEOF\nrm -rf .claude", "Bash"),
    ("dir C:\\\nRemove-Item -Recurse .claude", "PowerShell"), ("echo `date`\nrm -rf .claude", "Bash")])
def test_a_line_that_only_looks_continued_is_still_read_on_its_own(root, command, tool):
    refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
    refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root))


@pytest.mark.parametrize("tool", ["Bash", "PowerShell"])
def test_a_legitimate_continued_command_still_passes(root, tmp_path, tool):
    shell_config(root)
    for form in ("git log ^ --oneline -3", "git push origin ^ issue/x", "git commit ^ -m x",
                 "cp {out}/r.md ^ docs/a.md",
                 'git commit -m "one ^ two"'):
        command = _continued(root, tmp_path, form, tool)
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))
        tg.role_decide("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
    for form in ("git log ^ --oneline -3 > {out}/log.txt", "cat ^ docs/a.md", "grep -rn ^ x docs"):
        command = _continued(root, tmp_path, form, tool)
        tg.subagent_decide(call(tool, agent=HELPER, command=command, cwd=root), str(root))
    for form in ("cat <<'EOF' > {out}/n.md\nline \\\nmore\nEOF", "git log --oneline -3 ^ | head -1"):
        command = _continued(root, tmp_path, form, tool)
        tg.subagent_decide(call(tool, agent=R, command=command, cwd=root), str(root))
