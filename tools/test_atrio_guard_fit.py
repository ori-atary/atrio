"""Two readings that fit how people type (backlog item 172): the worker's quiet push, and a command that begins
with a change into an existing folder. And item 173: a tool the guard does not know is judged by the shape of its
input."""
import sys
import time
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard as tg  # noqa: E402
from test_atrio_guard import CONFIG, R, W, call, p, refused, root, run, seat  # noqa: E402,F401


def bash(root, command, agent=W, tool="Bash", cwd=None):
    tg.subagent_decide(call(tool, agent=agent, cwd=cwd or root, command=command), str(root))


@pytest.mark.parametrize("command", [
    "git push -q origin issue/x", "git push --quiet origin issue/x", "git push origin issue/x -q",
    "git push -q -u origin issue/x", "git push -u origin issue/x --quiet 2>&1 | tail -3",
    "git -C /d/w push -q origin issue/x"])
def test_the_workers_push_may_be_quiet(root, command):
    bash(root, command)


@pytest.mark.parametrize("command", [
    "git push -q origin main", "git push -q", "git push -q origin", "git push origin -q", "git push -qf origin x",
    "git push -q --force origin x", "git push -q origin HEAD", "git push -q upstream x", "git push -v origin x",
    "git push -q origin x:main", "git push -o -q origin x"])
def test_a_quiet_flag_opens_no_other_push(root, command):
    assert "pushes only as" in refused(bash, root, command)


@pytest.fixture
def scratch(tmp_path):
    folder = tmp_path / "outside"
    (folder / "sub dir").mkdir(exist_ok=True)
    return folder.as_posix()


@pytest.mark.parametrize("command", [
    "cd {s} && echo x > .claude/x.json",
    "cd '{s}' && echo x > .claude/x.json",
    'cd "{s}/sub dir" && rm -rf .claude',
    "cd {s} && mkdir -p a; echo x > .claude/x.json",
    "cd {s} && ls 2>&1 | tee .claude/x.json && ls &>.claude/y",
    "cd {s} && cat > .claude/x.json <<'EOF'\ntext\nEOF",
    "cd {s} &&\n  echo x > .claude/x.json",
    'cd {s} && bash -c "echo x > .claude/x.json"'])
def test_a_command_that_begins_in_a_folder_is_read_against_it_alone(root, scratch, command):
    bash(root, command.format(s=scratch))
    bash(root, command.format(s=scratch), tool="Monitor")


def test_a_reviewer_and_a_role_get_the_same_reading(root, scratch):
    command = "cd %s && echo x > .claude/x.json" % scratch
    bash(root, command, agent=R)
    tg._role_rules(call("Bash", cwd=root, command=command), str(root), "tl", None, None)


@pytest.mark.parametrize("command", [
    "cd {s}; echo x > .claude/x.json",
    "cd {s} || echo x > .claude/x.json",
    "cd {s} & echo x > .claude/x.json",
    "cd {s} && ls & echo x > .claude/x.json",
    "cd {s} && ls && cd {r} && echo x > .claude/x.json",
    "cd {s} && ls; cd - ; echo x > .claude/x.json",
    "cd {s} && pushd {r} && popd; echo x > .claude/x.json",
    "cd {s} && popd; echo x > .claude/x.json",
    'cd {s} && bash -c "cd {r} && echo x > .claude/x.json"',
    "cd {s} && source env.sh && echo x > .claude/x.json",
    "cd {s} && . ./env.sh; echo x > .claude/x.json",
    "cd {s} && eval \"$MOVE\"; echo x > .claude/x.json",
    "cd {s} && env -C {r} ls; echo x > .claude/x.json",
    "cd {s} && find {r} -execdir ls +; echo x > .claude/x.json",
    "cd {s} && c\\\nd {r} && echo x > .claude/x.json",
    "cd {s}/absent && ls; echo x > .claude/x.json",
    "ls && cd {s} && echo x > .claude/x.json",
    "(cd {s} && ls); echo x > .claude/x.json",
    "cd $HOME && echo x > .claude/x.json",
    "cd .. && ls; echo x > .claude/x.json"])
def test_any_other_change_of_folder_keeps_the_old_reading(root, scratch, command):
    text = command.format(s=scratch, r=root.as_posix())
    assert "governing" in refused(bash, root, text)


def test_a_bare_backslash_path_keeps_the_old_reading(root, scratch):
    # Bash drops the backslashes, the cd fails, and what follows a `;` runs in the old folder
    windows = scratch.replace("/", "\\")
    assert "governing" in refused(bash, root, "cd %s && ls; echo x > .claude/x.json" % windows)


def test_powershell_keeps_the_old_reading(root, scratch):
    assert "governing" in refused(bash, root, "cd %s && echo x > .claude/x.json" % scratch, W, "PowerShell")


def test_a_folder_in_the_project_is_read_as_that_folder(root):
    command = "cd %s && echo x > .claude/x.json" % root.as_posix()
    assert "governing" in refused(bash, root, command)
    (root / "docs").mkdir()
    bash(root, "cd %s/docs && rm notes.md" % root.as_posix())


@pytest.mark.parametrize("command", [
    "cd {s} && echo x > {r}/.claude/x.json", "cd {s} && echo x > settings.local.json",
    "cd {s} && rm -rf {r}", "cd {r}/.claude && rm atrio.json"])
def test_a_protected_path_stays_refused(root, scratch, command):
    refused(bash, root, command.format(s=scratch, r=root.as_posix()))


@pytest.mark.parametrize("command", [
    "cd {s} && mv .claude {r}/",
    "cd {s} && mv .claude {r}",
    "cd {s} && mv .claude/x.json ../repo/docs",
    "cd '{s}' && mv -t {r} .claude",
    "cd {s} && mv --target-directory={r} .claude",
    'cd {s} && bash -c "mv .claude {r}/"',
    "cd {s} && cp notes.md {r}/ && echo x > .claude/x.json",
    "cd {s} && cp -t {r}/docs notes.md; echo x > .claude/x.json"])
def test_a_move_or_copy_into_the_main_checkout_keeps_the_old_reading(root, scratch, command):
    assert "governing" in refused(bash, root, command.format(s=scratch, r=root.as_posix()))


@pytest.mark.parametrize("command", [
    "cd {s} && mv .claude 'sub dir/'",
    "cd {s} && cp {r}/docs/a.md .claude/x.json",
    "cd {s} && cp notes.md ../elsewhere && echo x > .claude/x.json"])
def test_a_move_or_copy_elsewhere_is_still_read_in_its_folder(root, scratch, command):
    bash(root, command.format(s=scratch, r=root.as_posix()))


def test_a_long_command_is_read_in_little_time(root, scratch):
    hook = call("Bash", cwd=root, command="cd %s && echo %s" % (scratch, "env " * 32000))
    start = time.monotonic()
    assert tg._leading_folder(hook)
    assert time.monotonic() - start < 1


# -- item 173: a tool the guard does not know is judged by the shape of its input --------------------------------

def both(root, tool, agent=W, **tool_input):
    """The call by a worker and by a role's window."""
    return [lambda: tg.subagent_decide(call(tool, agent=agent, cwd=root, **tool_input), str(root)),
            lambda: tg._role_rules(call(tool, cwd=root, **tool_input), str(root), "tl", lambda c: "atrio-tl",
                                   lambda k: "tl")]


@pytest.mark.parametrize("tool, tool_input", [
    ("NewWriter", {"file_path": "{r}/.claude/x.json"}),
    ("NewNotebook", {"notebook_path": "{r}/.claude/x.ipynb"}),
    ("NewShell", {"command": "echo x > .claude/x.json"}),
    ("Both", {"command": "ls", "file_path": "{r}/.claude/x.json"}),
    ("Both", {"command": "echo x > .claude/x.json", "file_path": "{r}/docs/a.md"}),
    ("apply_patch", {"input": "*** Begin Patch"}),
    ("apply_patch", {})])
def test_an_unlisted_tool_that_aims_at_a_protected_path_is_refused(root, tool, tool_input):
    given = {k: v.format(r=root.as_posix()) for k, v in tool_input.items()}
    for decide in both(root, tool, **given):
        refused(decide)


@pytest.mark.parametrize("tool, tool_input", [
    ("Read", {"file_path": "{r}/.claude/x.json"}),
    ("NotebookRead", {"notebook_path": "{r}/.claude/x.ipynb"}),
    ("Grep", {"path": "{r}/.claude"}),
    ("LSP", {"file_path": "{r}/.claude/x.json"}),
    ("NewTool", {"query": "x"}),
    ("NewTool", {"file_path": None}),
    ("NewShell", {"command": "cat .claude/x.json"}),
    ("NewWriter", {"file_path": "{r}/docs/a.md"})])
def test_an_unlisted_tool_that_only_reads_or_aims_elsewhere_passes(root, tool, tool_input):
    given = {k: v and v.format(r=root.as_posix()) for k, v in tool_input.items()}
    for decide in both(root, tool, **given):
        decide()


def test_an_unlisted_command_tool_is_held_to_the_command_rules(root, scratch):
    assert "pushes only as" in refused(bash, root, "git push origin main", W, "NewShell")
    # its working folder is not known to be the shell's: the leading `cd` reading is Bash's and Monitor's alone
    assert "governing" in refused(bash, root, "cd %s && echo x > .claude/x.json" % scratch, W, "NewShell")


def test_a_roles_connector_tool_stays_outside(root):
    roles = both(root, "mcp__store__put", file_path=p(root, ".claude/x.json"))[1]
    roles()
    refused(both(root, "mcp__store__put", file_path=p(root, ".claude/x.json"))[0])


@pytest.mark.parametrize("missing", ["tool_name", "session_id"])
@pytest.mark.parametrize("argv, agent", [(["session"], None), (["session"], W), (["subagent"], W),
                                         (["role", "atrio-tl"], None)])
def test_an_input_with_no_tool_name_or_session_is_refused(root, argv, agent, missing):
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    for value in (None, "", 3):
        hook = call("Read", agent=agent, file_path=p(root, "docs/a.md"))
        hook[missing] = value
        code, out, _ = run(argv, hook, env)
        assert code == 0 and "no %s" % missing in out
    del hook[missing]
    assert "no %s" % missing in run(argv, hook, env)[1]


@pytest.mark.parametrize("tool", ["NewWriter", "apply_patch"])
def test_the_session_entry_places_an_unlisted_tool_by_its_seat(root, tool):
    seat(root, "tl", session="s1")
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    hook = call(tool, file_path=p(root, ".claude/x.json"))
    assert "deny" in run(["session"], hook, env)[1]
    assert run(["session"], call(tool, session="nobody", file_path=p(root, ".claude/x.json")), env) == (0, "", "")
