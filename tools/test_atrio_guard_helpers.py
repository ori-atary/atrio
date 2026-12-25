"""A role's own helper and every sub-agent held to its parent (brief atrio-20261216-2, the guard lane).

The design is consult atrio-20261217-7, addendum A1. Spawn lists per role (with the old key as the fallback), a
`tools` list that judges every tool of a sub-agent, a message only to the parent, a connector only if the entry
lists it. The helper entries below are the ones the CEO's /atrio window writes into the config after this lane.
"""
import json
import os
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard as tg  # noqa: E402
from test_atrio_guard import CONFIG, R, W, call, p, put_config, refused, run, scratch, seat  # noqa: E402,F401
from test_atrio_guard_forms import cfg, env_for, interp, machine_entry, profile_text, put_profile  # noqa: E402,F401
from test_atrio_paths import _checkout  # noqa: E402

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
FALSE_KEYS = "pj-false-keys"  # an entry with a tools list that sets the two keys to false: a helper all the same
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
    cfg["sub_agents"][FALSE_KEYS] = {"tools": READ_TOOLS + ["PowerShell"], "no_merge": False,
                                     "no_commit_or_push": False}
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
    # a role's own calls and a worker's carry no whole-repository rule: unchanged by round 3. A write below
    # .worktrees passes only in a worktree one level deep that git made and that is there already
    def roles(command, tool):
        return [(tg.role_decide, ("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))),
                (tg.session_decide, (call(tool, session="s-tl", command=command, cwd=root), str(root))),
                (tg.subagent_decide, (call(tool, agent=W, command=command, cwd=root), str(root)))]

    copy_in = _fill(root, tmp_path, "cp {out}/r.md .worktrees/w1", "")  # here w1 is a plain folder, no worktree
    for tool in ("Bash", "PowerShell"):
        for decide, args in roles(copy_in, tool):
            assert "that git made and that exists already" in refused(decide, *args)
    _checkout(root / ".worktrees" / "w1")
    for form in ("rm -rf .worktrees/w1", "Remove-Item -Recurse -Force .worktrees\\w1", "cp {out}/r.md .",
                 "cp {out}/r.md .worktrees/w1", "mv .worktrees/w1 {out}/gone"):
        command = _fill(root, tmp_path, form, "")
        for tool in ("Bash", "PowerShell"):
            for decide, args in roles(command, tool):
                decide(*args)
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

UNC = "echo x > //server/share/x.txt"


@pytest.mark.parametrize("command", ["echo x > docs/a.", 'echo x > "docs/a."', UNC])
def test_the_tl_and_a_worker_pass_a_write_the_guard_cannot_place(root, command):
    # should-fix 1: a name the path rules cannot place is a named limit of the scan for a role and a worker, not a
    # crash (the guard would exit 2) and not a refusal; a helper is refused it, inside the repository or out.
    # Finding 4 of the v2.7.1 review: `//server/share` is a UNC name only on Windows; on Linux and macOS it is a
    # plain absolute path outside the repository, which a helper writes as it writes any scratch
    shell_config(root)
    for tool in ("Bash", "PowerShell"):
        tg.role_decide("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
        tg.session_decide(call(tool, session="s-tl", command=command, cwd=root), str(root))
        tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))
        if command == UNC and os.name != "nt":
            tg.subagent_decide(call(tool, agent=HELPER, command=command, cwd=root), str(root))
            continue
        reason = refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))
        assert "cannot place" in reason and "(I9)" in reason


@pytest.mark.parametrize("windows,name,text", [(True, "\\", "/"), (True, "a\\b", "a/b"), (False, "\\", ""),
                                               (False, "\\\\", ""), (False, "a\\b", "a/b"), (True, "a/b", "a/b"),
                                               (False, "a/b", "a/b")])
def test_a_lone_backslash_is_a_name_only_on_windows(windows, name, text):
    # finding 4: on Linux and macOS a word of backslashes alone is no name (it was read as the root of the file
    # system); a backslash inside a name separates on every OS, as PowerShell reads it
    assert tg._path_text(name, windows=windows) == text
    assert tg._path_text(name) == tg._path_text(name, windows=os.name == "nt")


@pytest.mark.skipif(os.name == "nt", reason="on Windows a lone backslash is a drive-rooted name")
def test_a_lone_backslash_names_no_file_on_linux_or_macos(root):
    # finding 4: there `rm -rf \\` (a continued line read on its own) was read as `rm -rf /`, the root of the file
    # system, and refused before the joined reading could name `.claude`
    assert tg._join(str(root), "\\") is None
    tg.role_decide("atrio-tl", call("Bash", session="s-tl", command="rm -rf \\", cwd=root), str(root))
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", session="s-tl", command="bash -c 'rm -rf \\\n.claude'",
                                                     cwd=root), str(root))
    assert ".claude" in reason and "read as /:" not in reason, reason


def test_the_reason_names_the_root_it_read(root):
    # finding 4: the reason says which folder the name was read as, on each OS its own root (`/`, or the drive)
    shell_config(root)
    anchor = Path(str(root)).anchor
    command = "rm -rf " + anchor.replace("\\", "/")
    for tool in ("Bash", "PowerShell"):
        reason = refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
        assert "read as %s:" % os.path.normpath(anchor) in reason, reason
        reason = refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))
        assert "read as %s)" % os.path.normpath(anchor) in reason, reason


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
    for agent in (TOOLS_ONLY, HELPER, FALSE_KEYS):  # round 5's nice-to-have 2: an explicit false changes nothing
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
            assert "(I9)" in reason and "review" not in reason, (agent, command, reason)


HELPER_GIT_CHANGES = ["git rm -r docs", "git mv a.md b.md", "git add -A", "git branch -f main HEAD~1",
                      "git update-ref refs/heads/main HEAD~1", "git tag v9", "git tag -l", "git config user.name x",
                      "git worktree add ../wt", "git checkout-index -a -f", "git stash", "git stash drop",
                      "git stash push -m x", "git branch new", "git branch -d old", "git branch -D old",
                      "git branch -m a b", "git branch --set-upstream-to=origin/x", "git branch -av -f x",
                      "git remote add up https://example.invalid/r.git", "git remote -v set-url origin x",
                      "git reflog expire --all", "git reflog delete HEAD@{1}", "git notes add -m x",
                      "git gc", "git fetch", "git submodule update", "git -c core.pager=less log",
                      "git --exec-path=/x status", "git --config-env=a.b=C log", "git diff --output=o.txt",
                      "git log --output o.txt", "git grep -Oless x", "git some-alias", "git -C .. rm x",
                      "git --git-dir=.git --work-tree=. add x", "git -C D:/x -P rm y", "xargs git rm",
                      "find . -name x -exec git rm {} ;",
                      # findings 1 to 4 of the GuardFix review: grep's pager by a prefix or in a short cluster,
                      # --output by a prefix, `branch --abbrev <name>`, every git after a wrapper, git's environment
                      "git grep --op=rm hi", "git grep --ope=rm hi", "git grep --open=rm hi", "git grep --open rm hi",
                      "git grep --open-f=rm hi", "git grep --open-files-in-p=rm hi", "git grep -nOrm hi",
                      "git grep -iOecho x", "git -C x grep --ope=rm hi", "git -C x grep -nOrm hi",
                      "git diff --outp=o.txt", "git log --ou o.txt", "git show --outpu=o.txt",
                      "git branch --abbrev newb", "find . -exec git status {} + -exec git add {} +",
                      "xargs git status ; find . -exec git log {} + -exec git rm {} +",
                      "GIT_PAGER='rm -rf docs' git -p log", "env GIT_EXTERNAL_DIFF=x git diff",
                      "export GIT_PAGER=x; git -p log", "PAGER=x git -p log",
                      "$env:GIT_PAGER = 'rm -rf docs'; git -p log", "Set-Item env:GIT_PAGER x; git -p log",
                      # should-fix 2 of the GuardFix delta review: the forms that set one without a plain `=`, and
                      # the names Windows reads in any case
                      "GIT_EXTERNAL_DIFF+=x git diff",
                      "printf -v GIT_EXTERNAL_DIFF %s x; export GIT_EXTERNAL_DIFF; git diff",
                      "printf -vGIT_PAGER %s x; export GIT_PAGER; git -p log",
                      "read GIT_PAGER <<< x; export GIT_PAGER; git -p log",
                      "Set-Item -Path Env:/GIT_EXTERNAL_DIFF -Value x; git diff",
                      "Set-Item -Path Env:\\GIT_EXTERNAL_DIFF -Value x; git diff",
                      "$env:git_pager = 'x'; git -p log", "Set-Item Env:/pager x; git -p log",
                      "declare -x PAGER; PAGER+=x; git -p log"]


@pytest.mark.parametrize("command", HELPER_GIT_CHANGES)
def test_a_helper_runs_only_the_read_only_git_forms(root, command):
    # finding 10 of the v2.7.1 review: a deny list let a helper change the repository through git; an allow list
    shell_config(root)
    for agent in (HELPER, TOOLS_ONLY):
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))
            assert "(I9)" in reason and "read-only forms" in reason, (agent, command, reason)


HELPER_GIT_READS = ["git status", "git status --short", "git log --oneline -5", "git show HEAD:docs/a.md",
                    "git diff main...HEAD --stat", "git blame docs/a.md", "git grep -n x", "git ls-files docs",
                    "git rev-parse HEAD", "git stash list", "git stash show -p", "git worktree list",
                    "git -C D:/x log", "git -C ../wt --no-pager diff", "git --git-dir=.git log", "git --version",
                    "git branch", "git branch -a", "git branch -vv", "git branch --show-current",
                    "git branch --list 'issue/*'", "git branch -r --contains HEAD", "git branch --sort=-committerdate",
                    "git remote", "git remote -v", "git remote get-url origin", "git reflog", "git reflog -n 5",
                    "git reflog show HEAD", "git cat-file -p HEAD", "git merge-base main HEAD",
                    "git for-each-ref refs/heads", "git ls-tree -r HEAD", "git rev-list --count HEAD",
                    "git describe --tags", "git shortlog -sn", "git log | xargs git show",
                    "git branch --abbrev=7", "git branch -v --abbrev=7", "git branch -v --abbrev", "git grep -n -i x",
                    "git grep -e open x", "git grep --or x", "git log --oneline docs",
                    "find . -exec git status {} + -exec git log {} +"]


@pytest.mark.parametrize("command", HELPER_GIT_READS)
def test_a_helpers_read_only_git_passes(root, command):
    shell_config(root)
    for tool in ("Bash", "PowerShell"):
        tg.subagent_decide(call(tool, agent=HELPER, command=command), str(root))


def test_a_reviewer_keeps_its_own_git_rule(root):
    # the allow list is a helper's; a reviewer is judged by its deny list (I4), as before
    for command in ("git fetch", "git log", "git branch -a"):
        tg.subagent_decide(call("Bash", agent=R, command=command), str(root))
    assert "(I4)" in refused(tg.subagent_decide, call("Bash", agent=R, command="git stash"), str(root))


@pytest.mark.parametrize("command,needle", [
    ("git push origin issue/x; if ($?) {git push origin main}", "(I3)"),
    ("if ($a) {Remove-Item -Recurse .claude}", ".claude"), ("if ($a) {Remove-Item -Recurse .claude }", ".claude"),
    ("if ($a) { Remove-Item -Recurse .claude}", ".claude"), ("try {git merge x} catch {}", "(I3)"),
    ("Get-ChildItem | ForEach-Object {git push origin main}", "(I3)"),
    ("if ($a) {if ($b) {git push origin main}}", "(I3)"), ("$r = {git merge x}; & $r", "(I3)")])
def test_a_script_block_glued_to_its_braces_is_read(root, command, needle):
    # finding 11 of the v2.7.1 review (item 83): `{git` and `main}` hid a command from every reading
    assert needle in refused(tg.subagent_decide, call("PowerShell", agent=W, command=command, cwd=root), str(root))


def test_the_powershell_reading_splits_braces_outside_quotes_only():
    read = lambda text: " ".join(tg._powershell_reading(text, True)[0].split())  # noqa: E731
    assert read("if ($?) {git push origin main}") == "if ($?) { git push origin main }"
    assert read("Write-Output '{git push origin main}'") == "Write-Output '{git push origin main}'"
    assert read('Write-Output "{0}" -f ${env:X}') == 'Write-Output "{0}" -f ${env:X}'
    assert read("$h = @{a=1}") == "$h = @{ a=1 }"
    assert tg._brace_split("{git") == ["{", "git"] and tg._brace_split("main}") == ["main", "}"]
    assert tg._brace_split("'{x}'") == ["'{x}'"] and tg._brace_split("@{a=1}") == ["@{", "a=1", "}"]


@pytest.mark.parametrize("command", ["git push origin issue/x; if ($?) {git status}",
                                     "Get-ChildItem | ForEach-Object {$_.Name}", "$h = @{a=1}; $h.a",
                                     "git log --format='{%H}' -1", "Write-Output ${env:PATH}"])
def test_honest_braced_powershell_still_passes(root, command):
    tg.subagent_decide(call("PowerShell", agent=W, command=command, cwd=root), str(root))


def test_a_sub_agents_key_is_matched_case_folded(root):
    # finding 19 of the v2.7.1 review: a key in another letter case left the type unnamed, judged by the unnamed
    # rules (which let a write in the repository through) instead of its own helper entry
    cfg = helper_config()
    cfg["sub_agents"]["PJ-CTO-Helper"] = cfg["sub_agents"].pop(HELPER)
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command="echo x > docs/a.md", cwd=root), str(root))
    assert "(I9)" in reason, reason
    assert "(I9)" in refused(tg.subagent_decide, call("Bash", agent=HELPER, command="git mv a.md b.md"), str(root))
    tg.subagent_decide(call("Bash", agent=HELPER, command="git status"), str(root))


def test_two_sub_agents_keys_that_differ_only_in_case_refuse(root):
    cfg = helper_config()
    cfg["sub_agents"]["PJ-CTO-Helper"] = {"no_write": ["governing"]}
    put_config(root, cfg)
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command="git status"), str(root))
    assert "differ only in letter case" in reason and "PJ-CTO-Helper" in reason, reason


def test_a_tools_only_entry_never_merges_by_gh_either(root):
    # `git merge` is refused by the commit rule too; `gh pr merge` only by the merge rule
    shell_config(root)
    for agent in (TOOLS_ONLY, FALSE_KEYS):
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command="gh pr merge 3", cwd=root), str(root))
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


# -- a line that only looks continued is read on its own: round 4's five forms among them (item 83) ----------------
#
# Each row is refused by main and by this guard, and was let through by round 4's join (record b410fe45, must fix 1),
# which glued lines the shell keeps apart. `<i>` is the interpreter the profile fixture forbids with `-`.

BOTH = (("role", "atrio-tl"), None)  # the TL's role entry and a worker
WORKER = (None,)
LOOKS_CONTINUED = [
    ("# a note \\\nrm -rf .claude", "Bash", BOTH), ("# a note `\nrm -rf .claude", "PowerShell", BOTH),
    ("echo \\\\\nrm -rf .claude", "Bash", BOTH), ("cat <<'EOF' > n.md\nfoo \\\nEOF\nrm -rf .claude", "Bash", BOTH),
    ("dir C:\\\nRemove-Item -Recurse .claude", "PowerShell", BOTH), ("echo `date`\nrm -rf .claude", "Bash", BOTH),
    # round 4's form 1: a backtick glued to a parameter; PowerShell runs the next line on its own
    ("Get-ChildItem -Recurse`\nRemove-Item -Recurse .claude", "PowerShell", BOTH),
    ("Write-Output -a`\ngit merge x", "PowerShell", WORKER),
    # form 2: a glued backtick before CR-LF escapes the CR, and the LF ends the line
    ("Write-Output a`\r\nRemove-Item -Recurse .claude", "PowerShell", BOTH),
    # form 3: a comment right after `{` ends at its line, backtick and all
    ("if ($true) {# note `\nRemove-Item -Recurse .claude\n}", "PowerShell", BOTH),
    # form 4: a here-string with an apostrophe whose last line ends in a backtick; the body stays data
    ("git commit -m @'\nit's a note `\n'@\n& \"<i>\" -", "PowerShell", BOTH),
    # form 5: the commit idiom with an odd number of double quotes and a body line that ends in a backslash
    ("git commit -m \"$(cat <<'EOF'\nSubject \"odd\nbody \\\nEOF\n)\"\n\"<i>\" - < f", "Bash", BOTH),
]


@pytest.mark.parametrize("command,tool,who", LOOKS_CONTINUED)
def test_a_line_that_only_looks_continued_is_still_read_on_its_own(root, cfg, interp, command, tool, who):
    put_profile(cfg, profile_text(machine_entry(interp)))
    command = command.replace("<i>", interp)
    for caller in who:
        argv, agent, session = (list(caller), None, "s-tl") if caller else (["subagent"], W, "s1")
        code, out, err = run(argv, call(tool, session=session, agent=agent, command=command, cwd=root),
                             env_for(root, cfg))
        assert code == 0 and err == "" and "permissionDecision" in out, (caller, out, err)
        assert "type it on one line" not in out, out  # nothing here is continued, so no reading joins it


# -- the monotone join (item 83, `/cto/25` and `/cto/26`): the joined reading and the typed one, refused if either ---

JOINED = [
    ("rm -rf \\\n.claude", "Bash"), ("rm -rf .cla\\\nude", "Bash"), ("cp {out}/r.md \\\n  .claude/atrio.json", "Bash"),
    ("rm -rf \\\r\n.claude", "Bash"),  # backslash-CR-LF: Git Bash joins it
    ("Remove-Item `\n-Recurse .claude", "PowerShell"), ("Remove-Item -Recurse `\r\n.claude", "PowerShell"),
    ("Copy-Item {out}/r.md `\n  .claude/atrio.json", "PowerShell"), ("cp o.md\\\n#\\\n .claude/atrio.json", "Bash"),
]


@pytest.mark.parametrize("command,tool", JOINED)
def test_a_continued_write_is_read_joined(root, tmp_path, command, tool):
    # round 3's outside finding 1: a continuation hid the rest of a command from every text rule
    command = command.replace("{out}", (tmp_path / "outside").as_posix())
    assert "(I6)" in refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root),
                             str(root))
    for agent in (W, R):
        reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
        assert ".claude" in reason, reason


@pytest.mark.parametrize("command,tool", [
    ("git \\\nmerge x", "Bash"), ("git mer\\\nge x", "Bash"), ("git \\\r\nmerge x", "Bash"),
    ("git push origin \\\n  main", "Bash"), ("git `\nmerge x", "PowerShell"), ("git `\r\nmerge x", "PowerShell"),
    ("git push `\n  origin main", "PowerShell")])
def test_a_continued_merge_or_push_is_read_joined(root, command, tool):
    for agent in (W, "made-up"):
        assert "(I3)" in refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))


@pytest.mark.parametrize("command,tool", [
    ("bash -c \"cp {out}/r.md \\\n.claude/atrio.json\"", "Bash"), ("bash -c 'rm -rf \\\n.claude'", "Bash"),
    ("eval \"rm -rf \\\n.claude\"", "Bash"), ("bash <<'EOF'\nrm -rf \\\n.claude\nEOF", "Bash"),
    ("cat <<'EOF' | sh\nrm -rf \\\n.claude\nEOF", "Bash"), ("pwsh -c 'Remove-Item -Recurse `\n.claude'", "PowerShell"),
    ("powershell -Command 'Remove-Item -Recurse `\n.claude'", "PowerShell"),
    ("bash -c 'rm -rf \\\n.claude'", "PowerShell")])
def test_a_continuation_in_text_another_shell_runs_is_joined_by_that_shell(root, tmp_path, command, tool):
    # round 4's should-fix 2 and `/cto/23` item 2: the text of `bash -c`, `eval` and `powershell -Command`, and a
    # here-document body fed to a shell, are joined with that shell's mark before they are read
    command = command.replace("{out}", (tmp_path / "outside").as_posix())
    for agent in (W, R):
        assert ".claude" in refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command,tool", [
    ("bash -c 'git \\\nmerge x'", "Bash"), ("bash <<'EOF'\ngit \\\nmerge x\nEOF", "Bash"),
    ("powershell -Command \"git `\nmerge x\"", "PowerShell"), ("powershell -Command 'git `\nmerge x'", "PowerShell")])
def test_a_merge_in_text_another_shell_runs_is_read_joined(root, command, tool):
    assert "(I3)" in refused(tg.subagent_decide, call(tool, agent=W, command=command), str(root))


def test_a_refusal_of_the_line_by_line_reading_says_to_type_it_on_one_line(root):
    # the Architect's forward line on the third FAIL: a real continuation refused only line by line is told the way
    for command, tool in (("git push origin \\\n  issue/x", "Bash"), ("git push origin `\n  issue/x", "PowerShell"),
                          ("git push origin \\\r\n  issue/x", "Bash")):
        reason = refused(tg.subagent_decide, call(tool, agent=W, command=command), str(root))
        assert "type it on one line" in reason, reason
        tg.subagent_decide(call(tool, agent=W, command=command.replace(" \\\r\n ", "").replace(" \\\n ", "")
                                .replace(" `\n ", "")), str(root))
    # what is refused as the shell joins it, or what only looks continued, gets no such hint
    for command, tool in (("rm -rf \\\n.claude", "Bash"), ("# a note \\\nrm -rf .claude", "Bash"),
                          ("Get-ChildItem -Recurse`\nRemove-Item -Recurse .claude", "PowerShell"),
                          ("echo 'a \\\n' && rm -rf .claude", "Bash")):
        assert "type it on one line" not in refused(tg.subagent_decide, call(tool, agent=W, command=command),
                                                    str(root)), command


def test_the_bash_reading_joins_where_bash_does_and_nowhere_else():
    read = lambda text: tg._bash_reading(text, True)[0]  # noqa: E731
    assert read("rm -rf .cla\\\nude") == "rm -rf .claude"
    assert read("rm -rf .cla\\\r\nude") == "rm -rf .claude"
    assert read("echo 'a \\\nb'") == "echo 'a \\\nb'"  # single quotes keep it
    assert read("echo a # c \\\necho b") == "echo a \necho b"  # a comment ends at its line, backslash and all
    assert read("cat <<'EOF' > n.md\nfoo \\\nEOF\necho b") == "cat   > n.md\necho b"  # a quoted body stays data
    # a delimiter that is not quoted: Bash joins the body's lines first, so the first EOF is not the end
    assert "rm" not in read("cat <<EOF > n.md\na \\\nEOF\nrm -rf .claude\nEOF\necho b")
    assert "rm" in tg._bash_reading("cat <<EOF > n.md\na \\\nEOF\nrm -rf .claude\nEOF\necho b", False)[0]
    assert read("bash <<'EOF'\ngit \\\nmerge x\nEOF") == "bash  \ngit merge x\n"  # fed to a shell: its commands
    assert read("echo \"<<EOF\"\nrm x") == "echo \"< <EOF\"\nrm x"  # a `<<` in quotes opens no here-document
    assert read("echo $((1<<2)) $((x << y))\nrm x") == "echo $((1<<2)) $((x << y))\nrm x"
    # `))` closes the arithmetic frame, in double quotes too: the next line's quotes are read as quotes
    assert read("echo \"$((1+2))\"\necho \"<<EOF\"\nrm x") == "echo \"$((1+2))\"\necho \"< <EOF\"\nrm x"


def test_the_powershell_reading_joins_a_backtick_that_starts_a_token_only():
    read = lambda text: tg._powershell_reading(text, True)[0]  # noqa: E731
    assert read("Remove-Item `\n-Recurse .claude") == "Remove-Item  -Recurse .claude"
    assert read("Remove-Item `\r\n-Recurse .claude") == "Remove-Item  -Recurse .claude"
    assert read("Write-Output \"a\"`\nb") == "Write-Output \"a\" b"  # after a closed quote, a token starts
    assert read("Get-ChildItem -Recurse`\nRemove-Item x") == "Get-ChildItem -Recurse`\nRemove-Item x"  # glued
    assert read("Write-Output 'a `\nb'") == "Write-Output 'a `\nb'"  # quotes keep it
    assert read("Write-Output a # c `\nb") == "Write-Output a \nb"
    assert read("<# a\nnote #> git status") == "  git status"
    assert read("git commit -m @'\nit's `\n'@\ngit push") == "git commit -m ''\ngit push"
    assert read("Write-Output \"<<EOF\"") == "Write-Output \"< <EOF\""


# -- the scanner's gaps (item 83, `/cto/22` (b), `/cto/23`, round 4's findings outside the lane) -------------------

GAP_WRITES = [
    ("rd /s /q .claude", "PowerShell"), ("rd -Recurse .claude", "PowerShell"), ("rd .claude -Recurse", "PowerShell"),
    ("clc .claude/atrio.json", "PowerShell"), ("cmd /c rd /s /q .claude", "Bash"),
    ("cmd //c del .claude\\atrio.json", "Bash"), ("cmd //c rd /s /q .claude", "Bash"),
    ("iex \"Remove-Item -Recurse .claude\"", "PowerShell"), ("Invoke-Expression 'Remove-Item .claude'", "PowerShell"),
    ("iex -Command 'Remove-Item -Recurse .claude'", "PowerShell"),
    ("Copy-Item -Dest .claude/atrio.json {out}/r.md", "PowerShell"),
    ("Copy-Item -Destin .claude/atrio.json {out}/r.md", "PowerShell"),
    ("Set-Content -Val x .claude/atrio.json", "PowerShell"),
    ("echo \"<<EOF\"\nrm -rf .claude", "Bash"), ("git log --format=\"<<EOF\"\nrm -rf .claude", "Bash"),
    ("echo \"$((1+2))\"\necho \"<<EOF\"\nrm -rf .claude", "Bash"),  # review of 1574e7ef, Should fix 1
    ("Write-Output \"<<EOF\"\nRemove-Item -Recurse .claude", "PowerShell"),
    ("cp {out}/r.md .claude/atrio.json # note", "Bash"), ("rsync {out}/r.md .claude/atrio.json # note", "Bash"),
    ("echo done # it's ok\nrm -rf .claude", "Bash"), ("# don't forget\ncp {out}/r.md .claude/atrio.json", "Bash"),
    ("eval rm -rf .claude", "Bash"), ("$null = Remove-Item -Recurse .claude", "PowerShell"),
    ("$r = Copy-Item {out}/r.md .claude/atrio.json", "PowerShell"),
    ("try { Remove-Item -Recurse .claude } catch { }", "PowerShell"),
    ("<# note #> Remove-Item -Recurse .claude", "PowerShell"),
    ("git commit -m \"$(cat <<'EOF'\nSubject \"odd\nEOF\n)\"\ncp {out}/r.md .claude/atrio.json", "Bash"),
    ("D=.claude; rm -rf $D", "Bash"), ("$D = '.claude'; Remove-Item -Recurse $D", "PowerShell"),
]


@pytest.mark.parametrize("command,tool", GAP_WRITES)
def test_the_scanners_gaps_are_read(root, tmp_path, command, tool):
    command = command.replace("{out}", (tmp_path / "outside").as_posix())
    assert "(I6)" in refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root),
                             str(root))
    refused(tg.subagent_decide, call(tool, agent=R, command=command, cwd=root), str(root))
    for agent in (W, "made-up"):
        reason = refused(tg.subagent_decide, call(tool, agent=agent, command=command, cwd=root), str(root))
        assert ".claude" in reason, reason


@pytest.mark.parametrize("command,tool", [
    ("eval git merge x", "Bash"), ("echo done # it's ok\ngit merge x", "Bash"), ("$r = git merge x", "PowerShell"),
    ("iex 'git merge x'", "PowerShell"), ("Get-ChildItem | ForEach-Object { git merge x }", "PowerShell"),
    ("Write-Output \"$(git merge x)\"", "PowerShell"), ("echo `git merge x`", "Bash"),
    ("<# a\nnote #> git merge x", "PowerShell"), ("Write-Output done # it's ok\ngit merge x", "PowerShell"),
    ("git commit -m @'\nit's a note\n'@\ngit push origin main", "PowerShell"),
    ("git commit -m \"$(cat <<'EOF'\nSubject \"odd\nEOF\n)\"\ngit merge x", "Bash"),
    # review of 1574e7ef, Should fix 1: a double-quoted `$((...))` left the reading in arithmetic context
    ("echo \"$((1+2))\"\ngit commit -q -F - <<'EOF'\nit's the body\nEOF\ngit push -q origin main", "Bash"),
    # review of 83-c2015133, Should fix 1: the same, with an arithmetic expansion nested in a command substitution
    ("echo \"$(echo $((1+2)))\"\ngit commit -q -F - <<'EOF'\nit's the body\nEOF\ngit push -q origin main", "Bash")])
def test_a_hidden_merge_or_push_is_read(root, command, tool):
    # round 4's outside findings 2 to 4: one unbalanced quote, `eval` with unquoted words, `$name = <command>`
    assert "(I3)" in refused(tg.subagent_decide, call(tool, agent=W, command=command), str(root))


@pytest.mark.parametrize("command", ["git worktree remove --force .worktrees/x", "git worktree remove -f .worktrees/x",
                                     "git apply p.diff", "git pull", "git pull --rebase origin main"])
def test_a_helper_and_a_reviewer_may_not_force_a_worktree_away_apply_or_pull(root, command):
    shell_config(root)
    for tool in ("Bash", "PowerShell"):
        for agent in (HELPER, TOOLS_ONLY):
            assert "(I9)" in refused(tg.subagent_decide, call(tool, agent=agent, command=command), str(root))
        assert "changes nothing it reviews" in refused(tg.subagent_decide, call(tool, agent=R, command=command),
                                                       str(root))
        tg.subagent_decide(call(tool, agent=W, command=command), str(root))  # a worker's own worktree is its own
    for command in ("git worktree remove .worktrees/x", "git worktree list"):
        tg.subagent_decide(call("Bash", agent=R, command=command), str(root))


def test_the_refusal_names_the_way_for_a_scratch_worktree_and_an_export(root):
    # review of 1574e7ef, Should fix 2: both forms stay refused wherever they point, and the reason says what passes
    shell_config(root)
    for agent in (HELPER, R):
        for tool in ("Bash", "PowerShell"):
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command="git worktree remove --force "
                                                      "../scratch/wt"), str(root))
            assert "delete its folder, then run `git worktree prune`" in reason, reason
            assert "patch -p1" not in reason, reason
            reason = refused(tg.subagent_decide, call(tool, agent=agent, command="git apply --check e.diff"),
                             str(root))
            assert "apply it with `patch -p1`" in reason and "worktree prune" not in reason, reason
        reason = refused(tg.subagent_decide, call("Bash", agent=agent, command="git commit -m x"), str(root))
        assert "The way" not in reason, reason


def test_a_reviewer_never_merges_by_gh_whether_or_not_its_entry_names_no_merge(root):
    # `/cto/23` item 1: this config's reviewer has no no_merge, and `gh` is not `git`; I4, not the worker's I3
    for entry in ({"write_only_outside_repo": True, "no_commit_or_push": True},
                  {"write_only_outside_repo": True, "no_commit_or_push": True, "no_merge": True}):
        cfg = helper_config()
        cfg["sub_agents"][R] = entry
        put_config(root, cfg)
        for command in ("gh pr merge 3", "gh pr merge --squash 3", "git merge x"):
            reason = refused(tg.subagent_decide, call("Bash", agent=R, command=command), str(root))
            assert "never merges (I4)" in reason, reason
    assert "never merges (I3)" in refused(tg.subagent_decide, call("Bash", agent=W, command="gh pr merge 3"),
                                          str(root))


def test_a_helper_that_names_a_push_rule_is_told_it_pushes_nothing(root):
    # round 5's nice-to-have 3: the helper's git rule comes before the worker's push form
    cfg = helper_config()
    cfg["sub_agents"][HELPER]["no_push_to"] = ["main"]
    put_config(root, cfg)
    for command in ("git push origin main", "git push origin issue/x"):
        reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command), str(root))
        assert "makes no commit, push or change of the repository: no push (I9)" in reason, reason


def test_the_tls_start_is_not_hidden_by_a_continuation_or_another_shell(root, scratch):
    start = STARTER + " -p x --max-budget-usd 1"
    tg.role_decide("atrio-tl", call("Bash", session="s-tl", command=start, cwd=scratch), str(root))
    for command in ("cl" + "a\\\nude -p x", "bash -c 'cl" + "a\\\nude -p x'"):  # the name split by a continuation
        refused(tg.role_decide, "atrio-tl", call("Bash", session="s-tl", command=command, cwd=scratch), str(root))
    # read joined, the TL's own start continued over two lines passes that reading; line by line it does not
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", session="s-tl", command=STARTER + " -p x \\\n"
                                                      "  --max-budget-usd 1", cwd=scratch), str(root))
    assert "type it on one line" in reason


HONEST = [
    ("git commit -m \"$(cat <<'EOF'\nLane 83: it's \"read\" twice \\\n# not a comment\nEOF\n)\"", "Bash"),
    ("git add -A && git commit -q -F - <<'EOF'\nA body that quotes rm -rf .claude\nEOF", "Bash"),
    ("git commit -m @'\nLane 83: it's the readings `\ngit merge x\n'@", "PowerShell"),
    ("git push -u origin issue/x\n# push the lane", "Bash"), ("ls # it's a list\ngit status", "Bash"),
    ("\"$DESK_PY\" -m pytest \\\n  tools/test_atrio_guard.py \\\n  -q -p no:cacheprovider", "Bash"),
    ("Get-ChildItem `\n  -Recurse -Filter *.py tools", "PowerShell"), ("echo \"<<EOF\" && git status", "Bash"),
    ("X={out}/a.txt; echo hi > \"$X\"", "Bash"), ("$o = '{out}/a.txt'; Set-Content -Path $o -Value x", "PowerShell"),
    ("try { git status } catch { Write-Output 'no' }", "PowerShell"), ("eval \"git status\"", "Bash"),
    ("cmd //c dir", "Bash"), ("echo $((1<<2))\ngit status", "Bash"), ("echo \"n=$((n+1))\"\ngit status", "Bash"),
]


@pytest.mark.parametrize("command,tool", HONEST)
def test_honest_commands_pass_every_reading(root, tmp_path, command, tool):
    command = command.replace("{out}", (tmp_path / "outside").as_posix())
    tg.role_decide("atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root))
    tg.subagent_decide(call(tool, agent=W, command=command, cwd=root), str(root))


def test_rd_takes_cmds_switches_as_switches():
    # `/s` and `/q` are no files; read as Git Bash drive paths they would name the root of a drive S: or Q:
    assert tg._program_targets("rd", ["/s", "/q", ".claude"]) == [(".claude", True)]
    assert tg._program_targets("rd", ["-Recurse", ".claude"]) == [(".claude", True)]


@pytest.mark.parametrize("command,tool", [("git \\\nmerge x", "Bash"), ("eval git merge x", "Bash"),
                                          ("$r = git merge x", "PowerShell"), ("git push `\n  origin issue/x",
                                                                                "PowerShell")])
def test_a_role_window_that_does_not_hold_its_seat_is_refused_a_merge_any_reading_finds(root, command, tool):
    # a role's merge or push needs the seat (I8), whichever reading finds it
    reason = refused(tg.role_decide, "atrio-tl", call(tool, session="s-gone", command=command), str(root))
    assert "no longer holds the tl seat" in reason, reason
    tg.role_decide("atrio-tl", call(tool, session="s-gone", command="git status"), str(root))


def test_a_removed_holder_is_named_by_the_base_that_gave_it(root):
    # should-fix 5 of the GuardFix review: after `cd <parent>`, `rm -rf <repo>` removes the repository; the reason
    # names it, not the name read against the session folder (`<session folder>/<repo>`)
    shell_config(root)
    outside = root.parent / "outside"
    command = "cd %s; rm -rf %s" % (root.parent.as_posix(), root.name)
    wrong = os.path.normpath(os.path.join(str(outside), root.name))
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command=command, cwd=outside), str(root))
    assert "read as %s)" % os.path.normpath(str(root)) in reason and wrong not in reason, reason
    reason = refused(tg.role_decide, "atrio-tl", call("Bash", session="s-tl", command=command, cwd=outside), str(root))
    assert "read as %s:" % os.path.normpath(str(root)) in reason and wrong not in reason, reason


@pytest.mark.parametrize("name,tool,rooted", [("\\", "PowerShell", True), ("\\", "Bash", True), ("/", "PowerShell", True),
                                              ("/", "Bash", False), ("\\Users", "PowerShell", True),
                                              ("/Users", "PowerShell", True), ("/tmp", "Bash", False),
                                              ("\\Users", "Bash", True), ("\\", None, True),
                                              ("\\\\server\\s", "Bash", False), ("/w/x", "PowerShell", True),
                                              ("\\\\server\\s", "PowerShell", False), ("//server/s", "PowerShell", False),
                                              ("a\\b", "PowerShell", False), ("C:/x", "PowerShell", False)])
def test_a_drive_rooted_name_is_read_only_on_windows(name, tool, rooted):
    # should-fix 6 of the GuardFix review: on Windows PowerShell reads `\` and `/` as the root of the current drive;
    # must-fix 1 of its delta review: Git Bash and cmd read one `\` first so too, `/` first is Git's root to Bash;
    # on Linux and macOS finding 4's rule stays (a lone backslash is a continued line or an escape, no file)
    assert tg._drive_rooted(name, tool, windows=True) is rooted
    assert tg._drive_rooted(name, tool, windows=False) is False


@pytest.mark.skipif(os.name != "nt", reason="a drive root is a Windows name")
@pytest.mark.parametrize("command,tool", [("Remove-Item -Recurse -Force \\", "PowerShell"),
                                          ("Remove-Item -Recurse -Force /", "PowerShell"),
                                          ("Remove-Item -Recurse -Force -Path \\", "PowerShell"),
                                          ("Remove-Item -Recurse -Force \\Users", "PowerShell"),
                                          ("rd /s /q \\", "PowerShell"), ("pwsh -c 'Remove-Item -Recurse \\'", "Bash")])
def test_removing_the_drive_root_is_refused_for_every_seat(root, command, tool):
    # should-fix 6 of the GuardFix review: `Remove-Item -Recurse -Force \` from inside the repository removes the
    # drive that holds it; it passed for every seat
    shell_config(root)
    drive = os.path.normpath(Path(str(root)).anchor)
    reasons = [refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root)),
               refused(tg.session_decide, call(tool, session="s-tl", command=command, cwd=root), str(root)),
               refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root)),
               refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))]
    for reason in reasons:
        assert "read as %s" % drive in reason or "Users" in command, reason
    tg.subagent_decide(call("Bash", agent=W, command="rm -rf /tmp/x", cwd=root), str(root))  # Git Bash's own root


def _seat_reasons(root, command, tool):
    """The refusals of the TL, a worker and a helper for one command run from inside the repository."""
    return [refused(tg.role_decide, "atrio-tl", call(tool, session="s-tl", command=command, cwd=root), str(root)),
            refused(tg.subagent_decide, call(tool, agent=W, command=command, cwd=root), str(root)),
            refused(tg.subagent_decide, call(tool, agent=HELPER, command=command, cwd=root), str(root))]


@pytest.mark.skipif(os.name != "nt", reason="a drive root is a Windows name")
@pytest.mark.parametrize("command,tool", [("rm -rf \\", "Bash"), ("rm -rf '\\'", "Bash"), ("rm -rf \"\\\\\"", "Bash"),
                                          ("rm -rf '\\{top}'", "Bash"), ("rm -r -f '\\{top}'", "Bash"),
                                          ("mv '\\{top}' /c/x", "Bash"), ("echo a; rm -rf \\", "Bash"),
                                          ("rm -rf \"\\\\{top}\"", "Bash"),
                                          ("bash -c 'rm -rf \\'", "Bash"), ("bash -c 'rm -rf \\'", "PowerShell"),
                                          ("cmd /c rd /s /q \\", "Bash"), ("cmd //c rd /s /q \\", "Bash"),
                                          ("cmd /c rmdir /s \\", "Bash"), ("cmd /c rd /s /q \\", "PowerShell"),
                                          ("cmd /c rmdir /s \\", "PowerShell")])
def test_removing_the_drive_root_through_git_bash_and_cmd_is_refused(root, command, tool):
    # must-fix 1 of the GuardFix delta review: Git Bash reads one `\` first as the current drive's root (`ls '\'`
    # lists it, `cygpath -w '\'` gives it) and so does cmd; `rm -rf \` and `cmd /c rd /s /q \` passed for every seat
    shell_config(root)
    top = Path(str(root)).parts[1].rstrip("\\/")  # the folder under the drive root that holds the repository
    drive = os.path.normpath(Path(str(root)).anchor)
    read_as = os.path.join(drive, top) if "{top}" in command else drive
    for reason in _seat_reasons(root, command.replace("{top}", top), tool):
        # a helper may be refused first for the name as typed (`"\\"` is `\\`, a name it cannot place)
        assert "read as %s" % read_as in reason or (HELPER in reason and "cannot place" in reason), reason


@pytest.mark.parametrize("command", ["rm -rf {out} \\\n  {out2}", "rm -rf {out} \\\r\n  {out2}",
                                     "rm -rf {out} \\\n.claude"])
def test_a_backslash_that_continues_a_line_is_no_name(root, tmp_path, command):
    # must-fix 1 of the GuardFix delta review keeps the continued line: a `\` that ends a line is its mark, not the
    # drive's root, so a removal written over two lines outside the repository passes; what it joins is still read
    shell_config(root)
    command = command.replace("{out2}", (tmp_path / "outside" / "b").as_posix()).replace(
        "{out}", (tmp_path / "outside" / "a").as_posix())
    if ".claude" in command:
        for reason in _seat_reasons(root, command, "Bash"):
            assert ".claude" in reason and "read as" not in reason, reason
        return
    tg.role_decide("atrio-tl", call("Bash", session="s-tl", command=command, cwd=root), str(root))
    for agent in (W, HELPER):
        tg.subagent_decide(call("Bash", agent=agent, command=command, cwd=root), str(root))


@pytest.mark.parametrize("command", ["rm -rf \\.claude", "mv \\.claude x", "rm -rf \\.claude/atrio.json"])
def test_an_escape_first_is_read_as_bash_reads_it(root, command):
    # found with must-fix 1 of the GuardFix delta review: Bash reads an unquoted `\.claude` as `.claude`; the scanner
    # keeps the backslash, so the name was read as `/.claude`, outside the repository, on every OS
    shell_config(root)
    for reason in _seat_reasons(root, command, "Bash"):
        assert ".claude" in reason, reason


@pytest.mark.skipif(os.name != "nt", reason="a Git Bash drive path is a Windows name")
def test_a_name_powershell_gives_is_not_read_as_a_git_bash_drive_path(root, monkeypatch):
    # should-fix 3 of the GuardFix delta review: PowerShell reads `/w/x` as `<drive>:\w\x`; the guard read it as
    # the Git Bash drive path `W:\x`, so a name that only looked like the repository was refused, and a name of it
    # in that form was read on another drive: `Remove-Item -Recurse -Force /w/repo` passed for a repository at
    # `<drive>:\w\repo`
    base = str(root)
    drive = os.path.splitdrive(base)[0]
    assert os.path.normpath(tg._join(base, "/w/x", "PowerShell")) == os.path.normpath(drive + "/w/x")
    assert os.path.normcase(tg.tp.from_git_bash(tg._join(base, "/w/x", "Bash"))) == os.path.normcase("W:/x")
    fake = drive + "/w/repo"  # a repository at `<drive>:\w\repo`, read as text only: nothing there is placed in it
    monkeypatch.setattr(tg.tp, "to_repo_relative", lambda text, root_: None)
    for command in ("Remove-Item -Recurse -Force /w/repo", "Move-Item /w/repo D:/elsewhere", "rd /s /q /w/repo"):
        hook = {"cwd": fake, "tool_name": "PowerShell"}
        reason = refused(tg.refuse_shell_writes, command, hook, fake, (), "a helper")
        assert "read as %s" % os.path.normpath(fake) in reason, reason
    monkeypatch.undo()
    # a Git program PowerShell starts reads `/c/x` as `C:\x`, so that reading is kept beside PowerShell's own
    shell_config(root)
    gitbash = "/" + drive[0].lower() + Path(base).as_posix()[2:]
    for command in ("Remove-Item -Recurse -Force " + gitbash, "touch %s/.claude/x" % gitbash):
        reason = refused(tg.subagent_decide, call("PowerShell", agent=W, command=command, cwd=root), str(root))
        assert ".claude" in reason or "it is the repository root" in reason, reason


def test_a_helper_told_a_git_env_name_hears_how_to_search_for_it(root):
    # nice-to-have 4 of the GuardFix delta review: failing closed on a mere mention names the way that passes
    shell_config(root)
    reason = refused(tg.subagent_decide, call("Bash", agent=HELPER, command="git grep -n GIT_PAGER"), str(root))
    assert "GIT_PAGER" in reason and "plain `grep` or `rg`" in reason and "ask the TL" in reason, reason
    for command in ("grep -rn GIT_PAGER tools", "git --no-pager log -3", "git log --grep=pagers"):
        tg.subagent_decide(call("Bash", agent=HELPER, command=command), str(root))
