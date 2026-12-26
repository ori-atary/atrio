"""The machine's forbidden command forms, refused by the guard (brief atrio-20261215-1, lane G2).

Every case runs through main(), with the hook JSON on stdin as the hook runs it, against a temporary installation
profile that CLAUDE_CONFIG_DIR points at; the real profile is never read. The interpreter is a temporary path.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_guard as tg  # noqa: E402
from test_atrio_guard import CONFIG, R, W, call, run, seat  # noqa: E402

MISSING = object()


@pytest.fixture
def root(tmp_path):
    r = tmp_path / "repo"
    (r / ".git").mkdir(parents=True)
    (r / ".claude" / "atrio" / "seats").mkdir(parents=True)
    (r / ".claude" / "atrio.json").write_text(json.dumps(CONFIG), encoding="utf-8")
    for name in ("tl", "architect"):
        seat(r, name, session="s-" + name)
    return r


@pytest.fixture
def interp(tmp_path):
    """The allowed interpreter's full path, native form (a placeholder: it need not exist)."""
    return str(tmp_path / "pyhome" / "pythoncore-3.14-64" / "python.exe")


def machine_entry(interp):
    """The shape this machine needs: the launchers in any form, and the interpreter (by its path or through a
    variable) with `-` as its script."""
    return [{"program": ["py", "python", "python3"]},
            {"program": [interp, "$PY", "$env:PY"], "script": "-"}]


def profile_text(entry=MISSING, heading="## Values the tools read"):
    values = {"python": "<full path of the interpreter>"}
    if entry is not MISSING:
        values["forbidden_commands"] = entry
    return ("# ATRIO installation profile\n\n## Machine rules\n\nNever run the launchers.\n\n%s\n\n```json\n%s\n```\n"
            "\n## Launch lines\n\nNothing here.\n" % (heading, json.dumps(values, indent=1)))


@pytest.fixture
def cfg(tmp_path):
    folder = tmp_path / "cfg"
    (folder / "atrio").mkdir(parents=True)
    return folder


def put_profile(cfg, text):
    path = cfg / "atrio" / "LOCAL.md"
    if isinstance(text, bytes):
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8")
    return path


def env_for(root, cfg):
    return {"CLAUDE_PROJECT_DIR": str(root), "CLAUDE_CONFIG_DIR": str(cfg)}


# (the hook's entry as argv, the agent_type, the session id): every sub-agent and every role, by each entry
CALLERS = [
    (["session"], W, "s1"),
    (["session"], R, "s1"),
    (["session"], "general-purpose", "s1"),
    (["subagent"], W, "s1"),
    (["session"], None, "s-tl"),
    (["session"], None, "s-architect"),
    (["role", "atrio-tl"], None, "s-tl"),
    (["role", "atrio-architect"], None, "s-architect"),
]
CALLER_IDS = ["session-worker", "session-reviewer", "session-unnamed", "subagent-worker", "session-tl",
              "session-architect", "role-tl", "role-architect"]
# callers that no other rule refuses for the honest commands below (a reviewer may not commit)
HONEST_CALLERS = [c for c in CALLERS if c[1] != R]
HONEST_IDS = [i for c, i in zip(CALLERS, CALLER_IDS) if c[1] != R]


def hook_run(env, caller, tool, command):
    argv, agent, session = caller
    return run(argv, call(tool, session=session, agent=agent, command=command), env)


def reason_of(out):
    return json.loads(out)["hookSpecificOutput"]["permissionDecisionReason"]


def assert_form_refused(result, caller):
    code, out, err = result
    assert code == 0 and err == "", err
    assert out, "not refused"
    reason = reason_of(out)
    assert reason.startswith("atrio guard: (%s) this command runs " % " ".join(caller[0])), reason
    assert "installation profile forbids" in reason, reason


def assert_passes(result):
    assert result == (0, "", ""), result


def gitbash(path):
    return "/" + path[0].lower() + path[2:].replace("\\", "/")


# -- the forbidden forms, each refused for every caller ------------------------------------------------------------

LAUNCHER_FORMS = [
    ("Bash", "py -3 x.py"), ("Bash", "python x.py"), ("Bash", "python3 -c 1"), ("Bash", "cd x && python y.py"),
    ("Bash", "echo 1 | python"), ("Bash", "py"), ("Bash", "PY.EXE x.py"), ("Bash", "python.exe x.py"),
    ("Bash", "Python3.exe -m pytest"), ("Bash", '"python" x.py'), ("Bash", "env X=1 python x.py"),
    ("Bash", "timeout 60 python x.py"), ("Bash", "(python x.py)"), ("Bash", "true || python3 x.py"),
    ("Bash", "ls; python x.py"), ("Bash", "echo $(python -c 1)"), ("Bash", 'echo "$(py x.py)"'),
    ("Bash", "echo `python x.py`"), ("Bash", 'bash -c "python x.py"'), ("Bash", "cmd /c python x.py"),
    ("Bash", "ls\npython x.py"), ("Bash", "cat <<'EOF'\nnot run\nEOF\npython x.py"),
    ("PowerShell", "py -3 x.py"), ("PowerShell", "python x.py"), ("PowerShell", "python3 -c 1"),
    ("PowerShell", "cd x; python y.py"), ("PowerShell", "Get-Content f | python"),
    ("PowerShell", "cd x && python y.py"), ("PowerShell", "& python x.py"), ("PowerShell", "& 'py.exe' x.py"),
    ("PowerShell", 'Write-Output "$(python -c 1)"'),
]


def interp_forms(i):
    return [
        ("Bash", "\"%s\" - <<'EOF'\nprint(1)\nEOF" % i), ("Bash", '"%s" -I - < f' % i), ("Bash", 'cat f | "%s" -' % i),
        ("Bash", '"%s" -' % i), ("Bash", '"%s" -I -X utf8 -' % i), ("Bash", '"%s" -- -' % i),
        ("Bash", "printf 'print(1)' | \"%s\" - && echo done" % i),
        ("PowerShell", '& "%s" -' % i), ("PowerShell", "& '%s' -I -" % i), ("PowerShell", 'Get-Content f | & "%s" -' % i),
        ("PowerShell", "& \"%s\" - @'\nprint(1)\n'@" % i),
    ]


@pytest.mark.parametrize("caller", CALLERS, ids=CALLER_IDS)
@pytest.mark.parametrize("tool,command", LAUNCHER_FORMS)
def test_each_launcher_form_is_refused_for_every_caller(root, cfg, interp, caller, tool, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_form_refused(hook_run(env_for(root, cfg), caller, tool, command), caller)


@pytest.mark.parametrize("caller", CALLERS, ids=CALLER_IDS)
@pytest.mark.parametrize("n", range(11))
def test_each_stdin_form_of_the_interpreter_is_refused_for_every_caller(root, cfg, interp, caller, n):
    put_profile(cfg, profile_text(machine_entry(interp)))
    tool, command = interp_forms(interp)[n]
    result = hook_run(env_for(root, cfg), caller, tool, command)
    assert_form_refused(result, caller)
    assert "as its script argument" in reason_of(result[1]) and "run it by its path" in reason_of(result[1])


def spellings(i):
    """One interpreter, spelled every way a command may give it, each with `-` as its script."""
    forward = i.replace("\\", "/")
    out = [("Bash", '"%s" -' % i), ("Bash", '"%s" -' % forward), ("Bash", "%s -" % forward),
           ("Bash", '"%s" -' % forward[:-4]), ("Bash", "'%s' -" % i), ("Bash", '"%s" -' % i.upper()),
           ("PowerShell", "& %s -" % i), ("PowerShell", "& \"%s\" -" % i[:-4]),
           ("Bash", '"$PY" -'), ("Bash", "$PY -"), ("Bash", '"${PY}" -'), ("PowerShell", "& $env:PY -"),
           ("PowerShell", '& "$env:PY" -')]
    if os.name == "nt":  # a Git Bash drive path names the same file only on Windows
        out += [("Bash", '"%s" -' % gitbash(i)), ("Bash", '"%s" -' % gitbash(i)[:-4])]
    return out


@pytest.mark.parametrize("caller", [CALLERS[0], CALLERS[6]], ids=["session-worker", "role-tl"])
def test_every_spelling_of_the_interpreter_is_refused(root, cfg, interp, caller):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for tool, command in spellings(interp):
        assert_form_refused(hook_run(env_for(root, cfg), caller, tool, command), caller)


def test_a_path_with_a_space_is_matched_when_quoted(root, cfg, tmp_path):
    spaced = str(tmp_path / "Py Home" / "python.exe")
    put_profile(cfg, profile_text([{"program": [spaced], "script": "-"}]))
    env = env_for(root, cfg)
    assert_form_refused(hook_run(env, CALLERS[0], "Bash", '"%s" -' % spaced), CALLERS[0])
    assert_form_refused(hook_run(env, CALLERS[0], "PowerShell", "& '%s' -" % spaced), CALLERS[0])
    assert_passes(hook_run(env, CALLERS[0], "Bash", '"%s" x.py' % spaced))


def test_a_variable_matches_only_when_the_profile_names_it(root, cfg, interp):
    put_profile(cfg, profile_text([{"program": [interp], "script": "-"}]))
    assert_passes(hook_run(env_for(root, cfg), CALLERS[0], "Bash", '"$PY" -'))


# -- the near-misses, each passed ----------------------------------------------------------------------------------

def near_misses(i):
    forward = i.replace("\\", "/")
    return [
        # a forbidden word inside a path
        ("Bash", "ls D:/python/x"), ("Bash", "D:/python/x --help"), ("Bash", '"D:/python/x" a'),
        ("Bash", "tools/python_helper.py --check"), ("Bash", "cat tools/python_helper.py"),
        ("Bash", '"%s" tools/x.py' % i), ("Bash", '"%s" -I tools/x.py' % forward),
        ("PowerShell", '& "%s" tools/x.py' % i), ("Bash", "./python x.py"), ("Bash", "/usr/bin/python3 x.py"),
        # the word inside a quoted string or a commit message
        ("Bash", 'git commit -m "never run python -"'), ("Bash", "echo py"), ("Bash", "echo 'python -' | cat"),
        ("Bash", "git commit -m 'py -3 x.py; python -'"), ("PowerShell", "Write-Output 'python -'"),
        ("PowerShell", 'Write-Host "py -3"'), ("PowerShell", "git commit -m @'\nnever run python -\npy x\n'@"),
        ("Bash", "git commit -F - <<'EOF'\nnever run python -\npy -3 x.py\nEOF"),
        ("Bash", "git commit -m \"$(cat <<'EOF'\nThe `py` launcher; never `python -` (see 1) here.\nIt's done.\n"
                 "EOF\n)\""),
        ("Bash", "cat <<'EOF'\npython -\nEOF"), ("Bash", "echo 'it costs $(python)'"),
        ("Bash", "echo \"a \\$(python x) b\""), ("PowerShell", 'Write-Output "a `$(python x) b"'),
        ("Bash", "ls # then; python x.py"), ("PowerShell", "Get-ChildItem # ; python x.py"),
        # `-` as an argument to another program
        ("Bash", "cat -"), ("Bash", "git diff -- -"), ("Bash", "tar -cf - tools | cat"), ("Bash", "echo x | cat - f"),
        # options to the allowed interpreter
        ("Bash", '"%s" --version' % i), ("Bash", '"%s" -V' % i), ("Bash", '"%s" -I x.py -' % i),
        ("Bash", '"%s" -m pytest -q -' % i), ("Bash", '"%s" -c "import sys" -' % i),
        ("Bash", '"%s" -Ic "print(1)"' % i), ("Bash", '"%s" -Im pytest' % i), ("Bash", '"%s" -X utf8 x.py' % i),
        ("Bash", '"%s" -W error x.py -' % i), ("Bash", '"%s" -Werror x.py -' % i),
        ("Bash", 'PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 "%s" -m pytest skills tools -q -p no:cacheprovider' % i),
        ("PowerShell", '& "%s" -m pytest tools -q' % i), ("Bash", 'cat f | "%s" x.py' % i),
        # other programs whose names hold the words
        ("Bash", "grep python tools/x.py"), ("Bash", "grep -rn 'py -3' ."), ("Bash", "pytest -q"),
        ("Bash", "pythonw x.py"), ("Bash", "python3.14 x.py"), ("Bash", "py.test -q"), ("Bash", "pyenv versions"),
        ("Bash", "echo $PY"), ("Bash", "echo \"$PY -\""),
    ]


@pytest.mark.parametrize("caller", HONEST_CALLERS, ids=HONEST_IDS)
def test_each_near_miss_passes_for_every_caller(root, cfg, interp, caller):
    put_profile(cfg, profile_text(machine_entry(interp)))
    env = env_for(root, cfg)
    for tool, command in near_misses(interp):
        assert hook_run(env, caller, tool, command) == (0, "", ""), (tool, command)


def test_the_reviewer_is_refused_a_form_and_passes_a_near_miss_its_own_rules_allow(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    env = env_for(root, cfg)
    reviewer = CALLERS[1]
    assert_passes(hook_run(env, reviewer, "Bash", 'grep -n "python -" tools/x.py'))
    assert_passes(hook_run(env, reviewer, "Bash", '"%s" -m pytest tools -q' % interp))
    assert_form_refused(hook_run(env, reviewer, "Bash", 'cat f | "%s" -' % interp), reviewer)


# -- the profile's rows ----------------------------------------------------------------------------------------------

@pytest.mark.parametrize("make", ["no file", "no folder", "no heading", "no fence", "no key", "empty entry"])
def test_rows_that_refuse_nothing(root, cfg, tmp_path, interp, make):
    env = env_for(root, cfg)
    if make == "no folder":
        env["CLAUDE_CONFIG_DIR"] = str(tmp_path / "nowhere")
    elif make == "no heading":
        put_profile(cfg, profile_text(machine_entry(interp), heading="## Other values"))
    elif make == "no fence":
        put_profile(cfg, "# P\n\n## Values the tools read\n\nNo block yet.\n")
    elif make == "no key":
        put_profile(cfg, profile_text())
    elif make == "empty entry":
        put_profile(cfg, profile_text([]))
    for caller in (CALLERS[0], CALLERS[6]):
        for command in ("git status", "python x.py", '"%s" -' % interp):
            assert_passes(hook_run(env, caller, "Bash", command))


def test_an_environment_with_no_home_refuses_nothing(root):
    assert_passes(hook_run({"CLAUDE_PROJECT_DIR": str(root)}, CALLERS[0], "Bash", "python x.py"))


MALFORMED = ["python", {"program": ["python"]}, None, 1, ["python"], [{}], [{"program": []}],
             [{"program": "python"}], [{"program": [""]}], [{"program": [1]}], [{"script": "-"}],
             [{"program": ["x"], "scirpt": "-"}], [{"program": ["x"], "script": ""}],
             [{"program": ["x"], "script": 1}], [{"program": ["x"]}, "y"]]


@pytest.mark.parametrize("entry", MALFORMED, ids=[json.dumps(m) for m in MALFORMED])
def test_a_malformed_entry_refuses_every_shell_call(root, cfg, entry):
    path = put_profile(cfg, profile_text(entry))
    env = env_for(root, cfg)
    for i, caller in enumerate(CALLERS):
        for tool in ("Bash", "PowerShell"):
            code, out, err = hook_run(env, caller, tool, "git status")
            assert code == 0 and out, (CALLER_IDS[i], tool)
            reason = reason_of(out)
            assert reason.startswith("atrio guard: (%s) the machine's installation profile %s has a malformed "
                                     "forbidden_commands entry" % (" ".join(caller[0]), path)), reason
            assert "refuses every shell call" in reason and "any editor" in reason
            assert "outside every repository" in reason


@pytest.mark.parametrize("text", [
    "## Values the tools read\n\n```json\n{\"forbidden_commands\": [],}\n```\n",
    "## Values the tools read\n\n```json\n[]\n```\n",
    "## Values the tools read\n\n```json\n{\"forbidden_commands\": []}\n",
    "## Values the tools read\n\n```json\n\n```\n",
    "## Values the tools read\n\n```json\n" + "[" * 100000 + "\n```\n",
], ids=["trailing comma", "not an object", "never closed", "empty", "deeply nested"])
def test_a_broken_block_refuses_every_shell_call(root, cfg, text):
    path = put_profile(cfg, text)
    reason = reason_of(hook_run(env_for(root, cfg), CALLERS[0], "Bash", "git status")[1])
    assert "installation profile %s has a values block the guard cannot read" % path in reason
    assert "any editor" in reason


NEAR_MISSES = {
    "heading case": profile_text([{"program": ["python"]}], heading="## values the tools read"),
    "heading colon": profile_text([{"program": ["python"]}], heading="## Values the tools read:"),
    "heading slip": profile_text([{"program": ["python"]}], heading="## Values the tool reads"),
    "fence spaced": profile_text([{"program": ["python"]}]).replace("```json", "``` json"),
    "fence jsonc": profile_text([{"program": ["python"]}]).replace("```json", "```jsonc"),
    "fence tilde": profile_text([{"program": ["python"]}]).replace("```json", "~~~json").replace("\n```\n", "\n~~~\n"),
    "fence bare": profile_text([{"program": ["python"]}]).replace("```json", "```"),
    "key case": profile_text().replace('"python"', '"Forbidden_Commands": [{"program": ["python"]}], "python"'),
    "key dash": profile_text().replace('"python"', '"forbidden-commands": [{"program": ["python"]}], "python"'),
    "key slip": profile_text().replace('"python"', '"forbiden_commands": [{"program": ["python"]}], "python"'),
    "key beside": profile_text([]).replace('"python"', '"ForbiddenCommands": [{"program": ["python"]}], "python"'),
}


@pytest.mark.parametrize("make", sorted(NEAR_MISSES))
def test_a_near_miss_in_the_profile_refuses_every_shell_call(root, cfg, make):
    # finding 19 of the v2.7.1 review: a slip in the heading, the fence or the key read as "nothing forbidden" would
    # switch the forms off unseen; the guard refuses, as for a broken block, and names what it reads
    path = put_profile(cfg, NEAR_MISSES[make])
    forms, why = tg.machine_forms({"CLAUDE_CONFIG_DIR": str(cfg)})
    assert forms is None and "installation profile %s has a " % path in why, why
    assert '"Values the tools read"' in why and "```json" in why and '"forbidden_commands" key' in why, why
    reason = reason_of(hook_run(env_for(root, cfg), CALLERS[0], "Bash", "git status")[1])
    assert "refuses every shell call" in reason and "any editor" in reason, reason


@pytest.mark.parametrize("text", [
    profile_text([{"program": ["python"]}], heading="## Other values"),
    "# P\n\n## Values the tools read\n\nNo block yet.\n\n```text\nan example\n```\n",
    profile_text([{"program": ["python"]}]).replace("## Launch lines", "## Launch lines\n\n```json\n{}\n```"),
], ids=["other heading", "a text fence", "a json fence in another section"])
def test_what_is_not_a_near_miss_is_read_as_before(cfg, text):
    put_profile(cfg, text)
    forms, why = tg.machine_forms({"CLAUDE_CONFIG_DIR": str(cfg)})
    assert why is None, why


@pytest.mark.parametrize("make", ["a folder", "not utf-8"])
def test_a_profile_that_cannot_be_read_refuses_every_shell_call(root, cfg, make):
    path = cfg / "atrio" / "LOCAL.md"
    if make == "a folder":
        path.mkdir()
    else:
        put_profile(cfg, b"## Values the tools read\n\n\xff\xfe\n")
    for caller in (CALLERS[0], CALLERS[6]):
        code, out, err = hook_run(env_for(root, cfg), caller, "PowerShell", "git status")
        assert code == 0 and "installation profile %s cannot be read" % path in reason_of(out), (out, err)


def test_a_broken_profile_refuses_only_the_shell(root, cfg, tmp_path):
    put_profile(cfg, profile_text("python"))
    env = env_for(root, cfg)
    docs = str(root / "docs" / "a.md")
    assert_passes(run(["session"], call("Write", agent=W, file_path=docs), env))
    assert_passes(run(["session"], call("Read", agent=W, file_path=docs), env))
    assert_passes(run(["role", "atrio-tl"], call("Write", session="s-tl", file_path=str(root / "docs" / "a.md")),
                      env))


def test_a_window_with_no_seat_is_not_judged_a_named_limit(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    env = env_for(root, cfg)
    assert_passes(hook_run(env, (["session"], None, "no-seat"), "Bash", "python x.py"))
    put_profile(cfg, profile_text("python"))
    assert_passes(hook_run(env, (["session"], None, "no-seat"), "Bash", "git status"))


def test_a_form_without_a_script_refuses_every_run_of_that_program(root, cfg, interp):
    put_profile(cfg, profile_text([{"program": [interp]}]))
    env = env_for(root, cfg)
    reason = reason_of(hook_run(env, CALLERS[0], "Bash", '"%s" -m pytest' % interp)[1])
    assert "a program the machine's installation profile forbids" in reason
    assert_passes(hook_run(env, CALLERS[0], "Bash", "python x.py"))


def test_the_direct_entry_points_refuse_nothing_without_a_profile(root):
    tg.subagent_decide(call("Bash", agent=W, command="python x.py"), str(root))
    tg.role_decide("atrio-tl", call("Bash", session="s-tl", command="python x.py"), str(root))


def test_the_hook_refuses_a_form_when_run_as_a_script_under_isolated_mode(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(root), "CLAUDE_CONFIG_DIR": str(cfg)}
    cmd = [sys.executable, "-I", str(TOOLS / "atrio_guard.py"), "session"]

    def go(command):
        hook = json.dumps(call("Bash", agent=W, command=command))
        return subprocess.run(cmd, input=hook, capture_output=True, text=True, env=env, timeout=60)
    deny = go('cat f | "%s" -' % interp)
    assert deny.returncode == 0 and "installation profile forbids" in deny.stdout, deny.stderr
    ok = go('"%s" -m pytest tools -q' % interp)
    assert ok.returncode == 0 and ok.stdout == "", ok.stderr


def test_the_public_examples_entry_is_well_formed_and_refuses_no_honest_command(root, cfg):
    example = (TOOLS.parent / "skills" / "atrio" / "LOCAL.example.md").read_text(encoding="utf-8")
    put_profile(cfg, example)
    forms, problem = tg.machine_forms({"CLAUDE_CONFIG_DIR": str(cfg)})
    assert problem is None and len(forms) == 2
    env = env_for(root, cfg)
    for command in ("python x.py", "py -3 x.py", '"$PY" -', "git status"):
        assert_passes(hook_run(env, CALLERS[0], "Bash", command))


# -- the script argument -------------------------------------------------------------------------------------------

NONE = "no program"  # stands for tg.NO_PROGRAM in the table below


@pytest.mark.parametrize("args,expect", [
    ([], NONE), (["-"], "-"), (["x.py", "-"], "x.py"), (["-I", "-"], "-"), (["-c", "1", "-"], None),
    (["-m", "pytest", "-"], None), (["-Ic", "1"], None), (["-Im", "pytest"], None), (["-X", "utf8", "-"], "-"),
    (["-Xutf8", "-"], "-"), (["-W", "error", "x.py"], "x.py"), (["-Werror", "-"], "-"), (["--", "-"], "-"),
    (["--"], NONE), (["--version"], None), (["--check-hash-based-pycs", "always", "-"], "-"), (["-IuB", "-"], "-"),
    (["-I"], NONE), (["-X", "utf8"], NONE), (["-i"], NONE), (["-V"], None), (["-VV"], None), (["-h"], None),
    (["-?"], None), (["-IV"], None), (["--help"], None), (["--help-all"], None), (["--help-env"], None),
    (["--help-xoptions"], None), ([""], ""),
])
def test_the_script_argument_follows_pythons_options(args, expect):
    got = tg._script_word(args)
    assert (NONE if got is tg.NO_PROGRAM else got) == expect


# -- the review's folds (PASS-WITH-MINORS at 3962242d) ---------------------------------------------------------------

def no_program_forms(i):
    """The interpreter given no program: it reads stdin, as with `-`."""
    return [("Bash", "\"%s\" <<'EOF'\nprint(1)\nEOF" % i), ("Bash", 'cat f | "%s"' % i), ("Bash", '"%s"' % i),
            ("Bash", '"%s" -I < f' % i), ("Bash", '"%s" -X utf8' % i),
            ("PowerShell", '& "%s"' % i), ("PowerShell", 'Get-Content f | & "%s"' % i),
            ("PowerShell", "@'\nprint(1)\n'@ | & \"%s\" -I" % i)]


@pytest.mark.parametrize("caller", [CALLERS[0], CALLERS[1], CALLERS[6]], ids=["session-worker", "reviewer", "role-tl"])
def test_the_interpreter_given_no_program_is_refused(root, cfg, interp, caller):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for tool, command in no_program_forms(interp):
        result = hook_run(env_for(root, cfg), caller, tool, command)
        assert_form_refused(result, caller)
        assert "with no program, so it reads stdin" in reason_of(result[1]), command


@pytest.mark.parametrize("tool,shape", [("Bash", '"%s"'), ("PowerShell", '& "%s"')])
def test_the_interpreter_given_a_program_or_an_option_that_exits_passes(root, cfg, interp, tool, shape):
    put_profile(cfg, profile_text(machine_entry(interp)))
    head = shape % interp
    for tail in ("--version", "-V", "-h", "--help", '-c "import sys"', "-m pytest tools -q", "tools/x.py",
                 "-I tools/x.py", "-X utf8 -m pytest"):
        assert_passes(hook_run(env_for(root, cfg), CALLERS[0], tool, head + " " + tail))


def test_a_form_with_another_script_word_does_not_match_no_program(root, cfg, interp):
    put_profile(cfg, profile_text([{"program": [interp], "script": "x.py"}]))
    env = env_for(root, cfg)
    assert_passes(hook_run(env, CALLERS[0], "Bash", '"%s"' % interp))
    assert_form_refused(hook_run(env, CALLERS[0], "Bash", '"%s" -I x.py' % interp), CALLERS[0])


HERE_STRING_MESSAGES = [
    "git commit -m @'\nIt's the python launcher; never run python -\npython x.py\npy -3 x.py | python\n'@",
    "git commit -m @\"\nIt's the python launcher; never run python -\npython x.py\n\"@",
    "git commit -m @'\r\nDon't run python - (it hangs)\r\npython x.py\r\n'@",
    "$msg = @'\nIt's python; py -3 x.py\n'@\ngit commit -m $msg",
]


@pytest.mark.parametrize("command", HERE_STRING_MESSAGES)
def test_a_powershell_here_string_body_is_data(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in (CALLERS[0], CALLERS[6]):
        assert_passes(hook_run(env_for(root, cfg), caller, "PowerShell", command))


@pytest.mark.parametrize("after", ["\npython x.py", "; python x.py", "\n& py -3 x.py"])
def test_a_launcher_after_the_here_string_closes_is_still_refused(root, cfg, interp, after):
    put_profile(cfg, profile_text(machine_entry(interp)))
    command = "git commit -m @'\nIt's the python launcher\n'@" + after
    assert_form_refused(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command), CALLERS[0])


POWERSHELL_RUNS = ["$r = python x.py", "$r=python x.py", "$r = py -3 x.py", "try { python x.py } catch { }",
                   "Measure-Command { python x.py }", "1..3 | ForEach-Object { python x.py }",
                   "try { $r = python x.py } catch { Write-Host 'failed' }", "if ($a) { python3 x.py }",
                   "Invoke-Command -ScriptBlock { python x.py }", "$env:X = 1; $out = python x.py"]
POWERSHELL_NEAR = ["$h = @{ python = 1 }", "@{ python = 1 }", "$x = \"python\"", "$x = 'py -3 x.py'",
                   "Get-ChildItem | Where-Object { $_.Name -eq 'python' }", "1..3 | ForEach-Object { \"python\" }",
                   "$env:PY = 'C:/x/python.exe'", "$n = $python", "$x = @('python', 'py')",
                   "Select-String -Pattern python -Path x.txt", "$x = 'a'; Write-Output { python }"]


@pytest.mark.parametrize("command", POWERSHELL_RUNS)
def test_powershell_runs_a_launcher_after_an_assignment_or_in_a_block(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in (CALLERS[0], CALLERS[6]):
        assert_form_refused(hook_run(env_for(root, cfg), caller, "PowerShell", command), caller)


@pytest.mark.parametrize("command", POWERSHELL_NEAR[:-1])
def test_powershell_values_that_name_a_launcher_pass(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in (CALLERS[0], CALLERS[6]):
        assert_passes(hook_run(env_for(root, cfg), caller, "PowerShell", command))


def test_a_block_passed_as_a_value_is_read_as_commands_a_named_price(root, cfg, interp):
    # `Write-Output { python }` prints the block and runs nothing; the scan cannot tell a block that runs from one
    # passed as a value, so it is refused (the price of reading `{ ... }` at all)
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_form_refused(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", POWERSHELL_NEAR[-1]), CALLERS[0])


def test_a_block_ends_at_its_brace(root, cfg, interp):
    # the interpreter alone in a block is given no program: the `}` and what follows are not its arguments
    put_profile(cfg, profile_text(machine_entry(interp)))
    forward = interp.replace("\\", "/")
    for command in ("try { %s } catch { }" % forward, "Measure-Command { %s -I } | Out-Null" % forward):
        assert_form_refused(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command), CALLERS[0])


def test_the_powershell_readings_do_not_apply_to_bash(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for command in ("echo '{ python x.py }' $r = python", "echo { python x.py }"):
        assert_passes(hook_run(env_for(root, cfg), CALLERS[0], "Bash", command))


@pytest.mark.parametrize("word,same", [
    ("python", "PYTHON.EXE"), ("C:\\a\\python.exe", "c:/a/python"), ("C:\\a\\python.exe", "C:\\\\a\\\\python.exe"),
    ("${PY}", "$PY"), ("$env:PY", "$ENV:py"),
])
def test_program_words_compare_after_normalising(word, same):
    assert tg._form_word(word) == tg._form_word(same)


@pytest.mark.parametrize("word,other", [
    ("python", "D:/python/python"), ("python", "./python"), ("python", "pythonw"), ("$PY", "$env:PY"),
    ("C:/a/python.exe", "C:/b/python.exe"),
])
def test_program_words_that_differ(word, other):
    assert tg._form_word(word) != tg._form_word(other)


# -- the delta review's folds (PASS-WITH-MINORS at 0edcea7d) ----------------------------------------------------------

def block_end_forms(i):
    """The interpreter with no program at the end of a one-line block: the `}` is no script word."""
    return ['try { & "%s" } catch { }' % i, "if ($a) { & $env:PY }", 'if ($a) { & "%s" -I }' % i,
            'Get-Content f | ForEach-Object { $_ | & "%s" }' % i, "try { Get-Content f | & $env:PY } catch { }"]


def test_a_brace_after_the_interpreter_is_not_its_program(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for command in block_end_forms(interp):
        for caller in (CALLERS[0], CALLERS[6]):
            result = hook_run(env_for(root, cfg), caller, "PowerShell", command)
            assert_form_refused(result, caller)
            assert "with no program" in reason_of(result[1]), command


def test_a_block_that_gives_the_interpreter_a_program_passes(root, cfg, interp):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for command in ('try { & "%s" -m pytest } catch { }' % interp, 'if ($a) { & "%s" x.py }' % interp,
                    'try { & "%s" --version } catch { }' % interp, "try { & $PY --version } catch { }",
                    'try { & "%s" x.py } catch { \'python failed\' }' % interp):
        assert_passes(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command))


def test_a_brace_is_still_an_argument_in_bash(root, cfg, interp):
    # in Bash `}` is a word like any other: the interpreter given `}` as its script is given a program
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_passes(hook_run(env_for(root, cfg), CALLERS[0], "Bash", '"%s" }' % interp))


@pytest.mark.parametrize("command", ["$v = @\"\nVersion: $(python --version)\n\"@",
                                     "@\"\n$(py -3 x.py)\n\"@ | Set-Content out.txt",
                                     "git commit -m @\"\nIt's $( $r = python x.py ) here\n\"@"])
def test_an_expandable_here_string_runs_its_subexpressions(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_form_refused(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command), CALLERS[0])


@pytest.mark.parametrize("command", ["$t = @'\nRun $(python x.py) never; it's literal\n'@",
                                     "$body = @\"\nHead: $(git rev-parse HEAD)\npython x.py; don't\n\"@",
                                     "$t = @\"\nNot run: `$(python x.py); it's escaped\n\"@"])
def test_a_literal_here_string_and_an_honest_subexpression_pass(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_passes(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command))


@pytest.mark.parametrize("command", ["$a = @'\n'@\npython x.py\n$b = @'\ntext\n'@",
                                     "$a = @\"\n\"@\npython x.py\n$b = @\"\ntext\n\"@",
                                     "$a = @'\r\n'@\r\npython x.py\r\n$b = @'\r\ntext\r\n'@"])
def test_an_empty_here_string_hides_nothing(root, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    assert_form_refused(hook_run(env_for(root, cfg), CALLERS[0], "PowerShell", command), CALLERS[0])


# One line for each branch the delta review found untested; each fails when its branch is removed.
BRANCH_LINES = [
    ("a body ends at its first closer, not the last", "PowerShell",
     "$a = @'\none's\n'@\npython x.py\n$b = @'\ntwo's\n'@", "refused"),
    ("a closer counts only at the start of a line", "PowerShell",
     "git commit -m @'\nmail me'@home; it's\npython x.py\n'@", "passes"),
    ("a closer mid-line does not end the body early", "PowerShell",
     "git commit -m @'\nit's a'@ b\n'@\npython x.py", "refused"),
    ("the @\" kind is a here-string too", "PowerShell",
     "git commit -m @\"\nHe said \"no\npython x.py\nok\" then\n\"@", "passes"),
    ("a CRLF opener", "PowerShell", "git commit -m @'\r\nIt's\r\npython x.py\r\ndon't\r\n'@", "passes"),
    ("here-strings are not read in Bash", "Bash", "echo x@'\n'; python x.py; echo '\n'@", "refused"),
    ("a value that starts with $ is no program", "PowerShell", "$p = $env:PY", "passes"),
    ("a second block of a command is read", "PowerShell", "if ($a) { 'x' } else { python x.py }", "refused"),
    ("an assignment inside a subexpression is read", "PowerShell", 'Write-Output "$( $r = python x.py )"',
     "refused"),
]


@pytest.mark.parametrize("name,tool,command,expect", BRANCH_LINES, ids=[b[0] for b in BRANCH_LINES])
def test_each_branch_the_delta_review_named(root, cfg, interp, name, tool, command, expect):
    put_profile(cfg, profile_text(machine_entry(interp)))
    result = hook_run(env_for(root, cfg), CALLERS[0], tool, command)
    if expect == "passes":
        assert_passes(result)
    else:
        assert_form_refused(result, CALLERS[0])


# -- a variable the same command assigns is read as its value (item 83, ruling atrio-20261216-2/cto/27) -------------

def assigned_forms(i):
    forward = i.replace("\\", "/")
    return [
        ("Bash", "python3_=%s\n$python3_ -" % forward), ("Bash", "python3_=%s; \"$python3_\" - < f" % forward),
        ("Bash", "export P=%s && $P -" % forward), ("Bash", "P=\"%s\"; ${P} -" % i), ("Bash", "P='%s'\ncat f | $P" % i),
        ("Bash", "A=%s; B=$A; \"$B\" -" % forward), ("Bash", "P=%s \\\n; $P -" % forward),
        ("PowerShell", "$python3_ = '%s'; & $python3_ -" % i), ("PowerShell", "$P='%s'\n& \"$P\" -" % i),
        ("PowerShell", "$env:P = \"%s\"; & $env:P -" % i), ("PowerShell", "$p = '%s'; & $P -" % i),
    ]


@pytest.mark.parametrize("caller", CALLERS, ids=CALLER_IDS)
@pytest.mark.parametrize("n", range(11))
def test_an_interpreter_run_through_a_variable_assigned_in_the_command_is_refused(root, cfg, interp, caller, n):
    # lane K's round-5 worker ran `python3_=<the interpreter>` then `$python3_ -`, and the forms matched only the
    # variable names the profile lists
    put_profile(cfg, profile_text(machine_entry(interp)))
    tool, command = assigned_forms(interp)[n]
    assert_form_refused(hook_run(env_for(root, cfg), caller, tool, command), caller)


@pytest.mark.parametrize("tool,command", [
    ("Bash", "P=<i>; \"$P\" -m pytest tools -q"), ("Bash", "P=/tmp/other.exe; $P -"), ("Bash", "echo P=<i>; $P -"),
    ("Bash", "P=<i>; P=$(pick); $P -"), ("Bash", "P='<i>'; echo '$P -'"),
    ("PowerShell", "$p = '<i>'; & $p -m pytest tools -q"), ("PowerShell", "$p = '<i>'; Write-Output '$p -'"),
    ("PowerShell", "$p = '<i>' + 'x'; & $p -")])
def test_a_variable_that_does_not_give_the_forbidden_form_passes(root, cfg, interp, tool, command):
    # the assigned value read: an allowed run, another program, an `echo` that only prints the text, a value the
    # guard cannot read as one word, and a variable inside single quotes, which the shell does not expand
    put_profile(cfg, profile_text(machine_entry(interp)))
    command = command.replace("<i>", interp.replace("\\", "/") if tool == "Bash" else interp)
    assert_passes(hook_run(env_for(root, cfg), HONEST_CALLERS[0], tool, command))


# -- a variable the guard cannot see passes: a named limit (ruling atrio-20261216-2/architect/8) --------------------

def test_an_interpreter_run_through_a_variable_the_guard_cannot_see_passes(root, cfg, interp):
    """The named limit in docs/consults/atrio-20261217-7.md, its 2026-12-18 line ("an interpreter run through a
    variable the guard cannot see is not refused", `atrio-20261216-2/architect/8`).

    A variable used as a program word is judged by its spelling, when the profile lists it, and by its value, when
    the same command assigns it one plain word. Any other variable has no reading to judge and passes. This test
    pins that limit beside the cases refused, so a later change to it is deliberate and changes this test too.
    """
    put_profile(cfg, profile_text(machine_entry(interp)))
    env, forward = env_for(root, cfg), interp.replace("\\", "/")
    for tool, command in [("Bash", "$X -"), ("Bash", "cat f | $X"), ("Bash", ". ./env.sh; $X -"),
                          ("Bash", "X=$(pick); $X -"), ("PowerShell", "& $X -")]:
        assert hook_run(env, CALLERS[0], tool, command) == (0, "", ""), (tool, command)
    for tool, command in [("Bash", "X=%s; $X -" % forward), ("Bash", "X=python; $X script.py"), ("Bash", "$PY -"),
                          ("Bash", "PY=/tmp/other.exe; $PY -")]:
        assert_form_refused(hook_run(env, CALLERS[0], tool, command), CALLERS[0])


# -- the Monitor tool runs a shell command too (backlog item 149) ----------------------------------------------------

STARTER = "cl" + "aude"  # spelled apart, as a command that names the program is refused
REPLACED = "s-old"  # a holder that a newer window replaced: it may not push
PUSH = "git push origin main"
WRITE = "echo x > .claude/atrio.json"


def monitor_run(root, cfg, caller, tool, **tool_input):
    argv, agent, session = caller
    return run(argv, call(tool, session=session, agent=agent, cwd=root, **tool_input), env_for(root, cfg))


@pytest.fixture
def seated(root):
    path = root / ".claude" / "atrio" / "seats" / "tl.json"
    record = json.loads(path.read_text(encoding="utf-8"))
    record["replaced"] = [REPLACED]
    path.write_text(json.dumps(record), encoding="utf-8")
    return root


WORKERS = [(["session"], W, "s1"), (["subagent"], W, "s1")]
TL = [(["session"], None, "s-tl"), (["role", "atrio-tl"], None, "s-tl")]
OLD_TL = [(["session"], None, REPLACED), (["role", "atrio-tl"], None, REPLACED)]
ARCHITECT = [(["session"], None, "s-architect"), (["role", "atrio-architect"], None, "s-architect")]

MONITOR_REFUSED = [
    ("a governing write", WORKERS + TL + ARCHITECT, WRITE, "governing"),
    ("a push of main", WORKERS + OLD_TL, PUSH, ""),
    ("a forbidden program", WORKERS + TL + ARCHITECT, "python x.py", "installation profile forbids"),
    ("an until loop with a forbidden program", WORKERS + TL, "until python x.py; do sleep 5; done",
     "installation profile forbids"),
    ("a start of the program", WORKERS + TL + ARCHITECT, STARTER + " -p hi", "ruling on %s starts" % STARTER.title()),
]


@pytest.mark.parametrize("name,callers,command,why", MONITOR_REFUSED, ids=[c[0] for c in MONITOR_REFUSED])
def test_a_monitor_command_is_refused(seated, cfg, interp, name, callers, command, why):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in callers:
        code, out, err = monitor_run(seated, cfg, caller, "Monitor", command=command)
        assert code == 0 and err == "" and out, (caller, out, err)
        assert why in reason_of(out), reason_of(out)


@pytest.mark.parametrize("command", [
    "tail -f out/run.log", "until gh run view 1 --exit-status; do sleep 30; done",
    "tail -n 0 -f out/run.log | grep --line-buffered -E 'PASS|FAIL'"])
def test_a_read_only_watch_passes(seated, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in WORKERS + TL + ARCHITECT:
        assert_passes(monitor_run(seated, cfg, caller, "Monitor", command=command))


@pytest.mark.parametrize("entry", ["usable", "malformed"])
def test_the_web_socket_form_of_monitor_runs_no_command_and_passes(seated, cfg, interp, entry):
    put_profile(cfg, profile_text(machine_entry(interp) if entry == "usable" else "not a list"))
    for caller in WORKERS + TL + OLD_TL + ARCHITECT:
        assert_passes(monitor_run(seated, cfg, caller, "Monitor", ws={"url": "wss://example.com"}))


@pytest.mark.parametrize("command", [None, 5, ["ls"]])
def test_a_monitor_command_that_is_not_text_is_refused_as_bashs_is(seated, cfg, command):
    for caller in WORKERS + TL:
        seen = monitor_run(seated, cfg, caller, "Monitor", command=command)
        assert seen == monitor_run(seated, cfg, caller, "Bash", command=command)
        assert "no command text" in reason_of(seen[1])


# existing Bash cases of each kind of rule, passing and refused; the later ones rest on Bash's own reading
PARITY = [
    "ls", "git status", "git push origin issue/x", PUSH, "git merge x", "bash -c 'git push origin main'",
    "git commit -m 'merge notes'", "python x.py", "echo 1 | python", "echo { python x.py }", "git reset --hard",
    WRITE, "cat .claude/atrio.json", "echo x > docs/a.md", "rm -rf .", "cp a CLAUDE.md",
    STARTER + " -p hi", STARTER + " -p hi --max-budget-usd 1", "git push \\\norigin main", "py\\\nthon x.py",
    "echo x > \\.claude/atrio.json", "cat <<'EOF'\npython x.py\nEOF", "P=python; $P x.py", "`python x.py`",
]
PARITY_CALLERS = WORKERS + [(["session"], R, "s1"), (["session"], "general-purpose", "s1")] + TL + OLD_TL + ARCHITECT


@pytest.mark.parametrize("command", PARITY)
def test_monitor_and_bash_get_the_same_answer(seated, cfg, interp, command):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for caller in PARITY_CALLERS:
        bash = monitor_run(seated, cfg, caller, "Bash", command=command)
        assert monitor_run(seated, cfg, caller, "Monitor", command=command) == bash, caller


@pytest.mark.parametrize("caller", CALLERS, ids=CALLER_IDS)
def test_a_program_is_read_as_bash_reads_it(root, interp, cfg, caller):
    put_profile(cfg, profile_text(machine_entry(interp)))
    for command in ("pyth\\on3 x.py", "\\python x.py", "ls && \\p\\y x.py", "x=$(pyth\\on -V)",
                    "python\\3 x.py", "bash -c 'python\\3 x.py'"):
        assert_form_refused(hook_run(env_for(root, cfg), caller, "Bash", command), caller)
    code, out, err = hook_run(env_for(root, cfg), caller, "Bash", "grep 'pyth\\on3 x' docs/a.md")
    assert (code, out, err) == (0, "", "")
