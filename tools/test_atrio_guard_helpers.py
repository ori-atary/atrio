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


@pytest.mark.parametrize("bad", ["Explore", ["Explore"], 3, {"cto": "Explore"}, {"cto": [1]}, {"cto": ["a/../b"]}])
def test_a_malformed_spawn_table_refuses_the_cto(root, bad):
    put_config(root, helper_config(spawn_agent_types=bad))
    refused(tg.role_decide, "atrio-cto", agent_call("atrio-cto", "claude-code-guide"), str(root))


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
