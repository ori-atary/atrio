"""Every git call of the tools, the skills' scripts and their tests runs with no inherited variable that could point
git at another repository (backlog item 120; brief atrio-20261216-2, Lane GitEnv; docs/architect-findings.md, A16).

The rule lives in tools/atrio_paths.py ("running git"): GIT_DROPPED_ENV, git_env and run_git. Two files run on their
own and hold a copy, which this file keeps equal: install.py (the rehearsal copies it alone into another checkout)
and the roadmap page's git_hours.py (a skill installed on its own). The /atrio skill's copy of the unit is held equal
by test_skill_copy.py.

Three kinds of test:
  - the helper: what it drops and keeps, and that git's own list of repository variables is inside it;
  - a decoy: GIT_DIR, GIT_WORK_TREE and GIT_INDEX_FILE name a decoy repository while each tool and two test fixtures
    run git; their work lands in the repository they name and the decoy stays byte for byte as it was;
  - a source scan: no file under tools/ or skills/, nor install.py, starts git through subprocess or os outside a
    run_git. Its limit: it sees a command written in the call, or held by a name (`=`, `+=`, an annotation with a
    value, a `for` target, a parameter's default, a `global` or `nonlocal` write), followed from name to name, in
    the same function, an enclosing function or the module (backlog item 125). A command built elsewhere and run
    through a runner of another name (the rehearsal's Target.run, which cleans its own environment and has a test
    below), an attribute (`self.cmd`), a value bound by a `:=` or a tuple target, a comprehension's own variable, a
    lambda's default and an argument passed in by a caller are beyond it, and so is a change made to a command in
    place (`cmd.extend([...])`, `cmd.insert(0, ...)`, `cmd[0] = ...`), which passes. A call written in a parameter's
    default or a decorator is read in the function's own scope, not the one it runs in. A local name bound only by an
    `import`, an `except ... as`, a lambda's parameter, a `match` capture, a tuple target, a comprehension's variable,
    `:=` or a nested `def` or `class` does not hide a module name of the same spelling, so such a call can be a false
    alarm: flagged when it runs no git. The test then fails loudly and names the line.
"""
import ast
import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))
import atrio_check as ck  # noqa: E402
import atrio_paths  # noqa: E402
import merge as mt  # noqa: E402
import rehearsal  # noqa: E402
import test_atrio_check_board as tcb  # noqa: E402  (its git fixture: init and commit)
import test_merge as tm  # noqa: E402  (its git fixture)


def load(name, path):
    """A module from its file, without putting its folder on sys.path."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


install = load("install_for_git_env", ROOT / "install.py")
git_hours = load("git_hours_for_git_env", ROOT / "skills" / "roadmap-page" / "scripts" / "git_hours.py")
adopt = load("atrio_adopt_for_git_env", ROOT / "skills" / "atrio" / "atrio_adopt.py")
startload = load("atrio_startload_for_git_env", ROOT / "skills" / "atrio" / "atrio_startload.py")
rename_lib = load("rename_lib_for_git_env", TOOLS / "rename" / "rename_lib.py")

needs_git = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")

IDENT = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
         "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
PROJECT_TIME = 1767323045
DECOY_TIME = 1700000000


@needs_git
def test_a_repository_that_a_test_makes_or_copies_starts_no_background_maintenance(tmp_path):
    """The root conftest.py switches it off. A run left behind takes `maintenance.lock` away while a fixture copies."""
    made, copied, cloned = (tmp_path / name for name in ("made", "copied", "cloned"))
    env = dict(os.environ, GIT_TRACE="1", **IDENT)

    def started_by(args, cwd):
        done = atrio_paths.run_git(args, cwd=str(cwd), env=env, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0 and "built-in: git" in done.stderr, done.stderr
        return [line for line in done.stderr.splitlines() if "maintenance" in line]

    commit = ["commit", "-q", "--allow-empty", "-m", "x"]
    assert started_by(["init", "-q", str(made)], tmp_path) == []
    assert started_by(commit, made) == []
    shutil.copytree(made, copied)
    assert started_by(commit, copied) == []
    assert started_by(["clone", "-q", str(made), str(cloned)], tmp_path) == []
    assert started_by(commit, cloned) == []


# ------------------------------------------------------------------------------------------------------ the helper

def test_git_env_drops_every_listed_variable_in_any_case_and_keeps_the_rest():
    base = {name: "x" for name in atrio_paths.GIT_DROPPED_ENV}
    base.update({"git_dir": "x", "Git_Work_Tree": "x", "PATH": "p", "GIT_TERMINAL_PROMPT": "0",
                 "GIT_CEILING_DIRECTORIES": "c"}, **IDENT)
    kept = atrio_paths.git_env(base)
    assert kept == dict({"PATH": "p", "GIT_TERMINAL_PROMPT": "0", "GIT_CEILING_DIRECTORIES": "c"}, **IDENT)
    assert "GIT_DIR" in base  # a copy: the caller's mapping is left as it was


def test_git_env_reads_the_process_environment_by_default(monkeypatch):
    monkeypatch.setenv("GIT_DIR", "elsewhere")
    monkeypatch.setenv("GIT_AUTHOR_NAME", "kept")
    env = atrio_paths.git_env()
    assert "GIT_DIR" not in env and env["GIT_AUTHOR_NAME"] == "kept" and "GIT_DIR" in os.environ


def test_run_git_starts_git_with_the_clean_environment(monkeypatch):
    seen = []

    def fake(argv, **kwargs):
        seen.append((argv, kwargs))
        return subprocess.CompletedProcess(argv, 0, b"", b"")
    monkeypatch.setattr(subprocess, "run", fake)
    atrio_paths.run_git(("status", "-s"), cwd="here", env={"GIT_DIR": "x", "LC_ALL": "C"}, timeout=5)
    assert seen == [(["git", "status", "-s"], {"cwd": "here", "env": {"LC_ALL": "C"}, "timeout": 5})]


@needs_git
def test_the_list_holds_every_variable_git_itself_clears_for_another_repository(tmp_path):
    done = atrio_paths.run_git(["rev-parse", "--local-env-vars"], cwd=str(tmp_path), capture_output=True, text=True,
                               timeout=60)
    assert done.returncode == 0, done.stderr
    named = set(done.stdout.split())
    assert "GIT_DIR" in named
    assert named <= set(atrio_paths.GIT_DROPPED_ENV), (
        "this git names more repository variables: add %s to GIT_DROPPED_ENV in tools/atrio_paths.py and its copies"
        % ", ".join(sorted(named - set(atrio_paths.GIT_DROPPED_ENV))))
    assert "GIT_NAMESPACE" in atrio_paths.GIT_DROPPED_ENV  # the merge tool's own addition stays


def _rule(path):
    """The copy's GIT_DROPPED_ENV value and its git_env and run_git, docstrings left out (comments are not in the
    tree)."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    value, functions = None, {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and [getattr(t, "id", None) for t in node.targets] == ["GIT_DROPPED_ENV"]:
            value = ast.literal_eval(node.value)
        elif isinstance(node, ast.FunctionDef) and node.name in ("git_env", "run_git"):
            body = node.body[1:] if ast.get_docstring(node) is not None else node.body
            functions[node.name] = ast.dump(ast.FunctionDef(name=node.name, args=node.args, body=body,
                                                            decorator_list=[], returns=None, type_params=[]))
    return value, functions


@pytest.mark.parametrize("copy", ["install.py", "skills/roadmap-page/scripts/git_hours.py",
                                  "skills/compaction-roleopt/roleopt_gauge.py"])
def test_a_copy_of_the_rule_equals_its_home(copy):
    home = _rule(TOOLS / "atrio_paths.py")
    assert home[0] and set(home[1]) == {"git_env", "run_git"}
    assert _rule(ROOT / copy) == home, "%s's running-git lines differ from tools/atrio_paths.py's: copy them" % copy


# ------------------------------------------------------------------------------------------------------ the decoy

def _repo(path, files, when):
    """A repository at `path` with `files` committed at `when` (seconds), made with a clean environment."""
    path.mkdir()
    env = dict(os.environ, **IDENT, GIT_AUTHOR_DATE="%d +0000" % when, GIT_COMMITTER_DATE="%d +0000" % when)
    for rel, text in files.items():
        (path / rel).write_text(text, encoding="utf-8", newline="\n")
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "first"]):
        done = atrio_paths.run_git(args, cwd=str(path), env=env, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0, done.stderr
    return path


def _head(path):
    return atrio_paths.run_git(["rev-parse", "HEAD"], cwd=str(path), env=dict(os.environ, **IDENT),
                               capture_output=True, text=True, timeout=60).stdout.strip()


def _bytes(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(folder.rglob("*")) if p.is_file()}


@pytest.fixture
def world(tmp_path, monkeypatch):
    """A project repository and a decoy; then GIT_DIR, GIT_WORK_TREE and GIT_INDEX_FILE name the decoy."""
    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    project = _repo(tmp_path / "project", {"a.md": "mine\n"}, PROJECT_TIME)
    decoy = _repo(tmp_path / "decoy", {"a.md": "decoy\n"}, DECOY_TIME)
    w = SimpleNamespace(project=project, decoy=decoy, head=_head(project), decoy_head=_head(decoy),
                        before=_bytes(decoy))
    w.untouched = lambda: _bytes(decoy) == w.before
    for name, value in IDENT.items():
        monkeypatch.setenv(name, value)  # identity and a hermetic config: a tool that commits needs them
    monkeypatch.setenv("GIT_DIR", str(decoy / ".git"))
    monkeypatch.setenv("GIT_WORK_TREE", str(decoy))
    monkeypatch.setenv("GIT_INDEX_FILE", str(decoy / ".git" / "index"))
    return w


def test_the_decoy_catches_a_git_call_that_takes_the_callers_environment(world):
    """The control: without the helper, git in the project's folder answers from the decoy."""
    raw = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(world.project),  # raw git on purpose: the control
                         capture_output=True, text=True, timeout=60)
    assert raw.stdout.strip() == world.decoy_head != world.head


def test_the_setup_check_reads_the_projects_history(world):
    assert ck._stamp(str(world.project), "a.md") == PROJECT_TIME
    assert world.untouched()


def test_the_merge_tool_stages_and_commits_in_the_project(world):
    (world.project / "b.md").write_text("new\n", encoding="utf-8")
    mt.git(["add", "b.md"], str(world.project))
    mt.git(["commit", "-q", "-m", "second"], str(world.project))
    assert mt.git_text(["rev-parse", "HEAD~1"], str(world.project)) == world.head
    assert mt.git_text(["ls-files"], str(world.project)).split() == ["a.md", "b.md"]
    assert world.untouched()


def test_atrio_adopt_reads_the_projects_head(world):
    assert adopt._git(["rev-parse", "HEAD"], str(world.project)) == world.head
    assert world.untouched()


def test_the_other_scripts_read_the_project(world):
    tracked = startload.tracked_files(str(world.project))
    assert tracked == {os.path.normcase(os.path.normpath(os.path.join(os.path.realpath(str(world.project)), "a.md")))}
    assert install._git(str(world.project), "rev-parse", "HEAD").decode().strip() == world.head
    assert git_hours.commit_times(str(world.project)) == [PROJECT_TIME]
    assert rename_lib.tracked_files(world.project) == ["a.md"]
    assert world.untouched()


def test_the_rehearsals_commands_run_without_the_variables(world, tmp_path):
    target = rehearsal.Target("local", sys.executable, str(tmp_path / "work"), str(tmp_path / "log"))
    code, out = target.run(["git", "rev-parse", "HEAD"], cwd=str(world.project))
    assert (code, out.strip()) == (0, world.head)
    assert world.untouched()


def test_a_test_fixtures_git_init_and_commit_land_in_their_own_folder(world, tmp_path):
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    tcb.init(fresh)
    (fresh / "x.md").write_text("x\n", encoding="utf-8")
    tcb.commit(fresh, "from the board fixture", "2026-01-01T00:00:00+0000")
    other = tmp_path / "other"
    other.mkdir()
    tm.git(other, "init", "-q")
    assert (fresh / ".git").is_dir() and (other / ".git").is_dir()
    assert tm.git(fresh, "log", "--format=%s") == "from the board fixture"
    assert world.untouched()


# --------------------------------------------------------------------------------------------------- the scan

PROCESS = {"run", "Popen", "call", "check_call", "check_output", "getoutput", "getstatusoutput"}
OS_PROCESS = re.compile(r"^(system|popen|exec\w*|spawn\w*|posix_spawn\w*)$")
GIT_WORD = re.compile(r"(?:^|[\s;&|(/\\])git(?:\.exe)?(?=\s|$)", re.I)
RAW_ON_PURPOSE = "# raw git on purpose"
HELPERS = {"tools/atrio_paths.py", "skills/atrio/tools/atrio_paths.py", "install.py",
           "skills/roadmap-page/scripts/git_hours.py", "skills/compaction-roleopt/roleopt_gauge.py"}


def _dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
    return list(reversed(parts))


def _names_git(node):
    return any(isinstance(n, ast.Constant) and isinstance(n.value, str) and GIT_WORD.search(n.value)
               for n in ast.walk(node))


def raw_git_calls(source, rel):
    """The line numbers in `source` (the file `rel`, relative to the repository) where git is started through
    subprocess or os outside a run_git of a helper file, and not marked RAW_ON_PURPOSE."""
    tree = ast.parse(source)
    lines = source.splitlines()
    modules, functions = {"subprocess"}, set()  # names bound to the subprocess module, and to its functions
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            modules |= {a.asname or a.name for a in node.names if a.name == "subprocess"}
        elif isinstance(node, ast.ImportFrom) and node.module == "subprocess":
            functions |= {a.asname or a.name for a in node.names if a.name in PROCESS}
    hits = []

    def starts_process(call):
        name = _dotted(call.func)
        if len(name) == 1:
            return name[0] in functions
        if len(name) >= 2 and name[-2] in modules and name[-1] in PROCESS:
            return True
        return len(name) >= 2 and name[-2] == "os" and bool(OS_PROCESS.match(name[-1]))

    # the module, each class and each function is a scope; a call belongs to the innermost one
    scopes = [tree] + [n for n in ast.walk(tree) if isinstance(n, SCOPES)]
    owns = {id(scope): list(_own_nodes(scope)) for scope in scopes}
    assigned = {id(scope): _assigned(scope, owns[id(scope)]) for scope in scopes}
    declarations = {id(scope): {name: "global" if isinstance(node, ast.Global) else "nonlocal"
                                for node in owns[id(scope)] if isinstance(node, (ast.Global, ast.Nonlocal))
                                for name in node.names} for scope in scopes}
    declarations[id(tree)] = {}  # `global x` at module level changes nothing: x is the module's own name
    enclosing = {}  # each scope's scopes outside it, innermost first, the module last
    for scope in scopes:
        for node in owns[id(scope)]:
            if isinstance(node, SCOPES):
                enclosing[id(node)] = [scope] + enclosing.get(id(scope), [])

    defaults = {id(d) for scope in scopes if isinstance(scope, (ast.FunctionDef, ast.AsyncFunctionDef))
                for d in scope.args.defaults + [k for k in scope.args.kw_defaults if k is not None]}
    written = {}  # (id of the scope a `global` or `nonlocal` name lives in, name): [(the writing scope, value)]
    for scope in scopes:
        for name, kind in declarations[id(scope)].items():
            outers = [o for o in enclosing.get(id(scope), []) if not isinstance(o, ast.ClassDef)]
            # a nonlocal lives in the nearest enclosing function that binds it and does not pass it on outward
            home = outers[-1] if kind == "global" else next(
                (o for o in outers[:-1] if name in assigned[id(o)] and name not in declarations[id(o)]),
                next((o for o in outers[:-1] if name not in declarations[id(o)]), None))
            if home is not None:
                written.setdefault((id(home), name), []).extend(
                    (scope, v) for v in assigned[id(scope)].get(name, ()))

    def bound_in(scope, name):
        return name in assigned[id(scope)] or (id(scope), name) in written

    def from_scope(where, name):
        """The values `where` binds `name` to, each with the scope it is read in (a parameter's default is read
        where the `def` runs), and the values that `global` or `nonlocal` writes give it from inside."""
        found = [(enclosing[id(where)][0] if id(v) in defaults else where, v)
                 for v in assigned[id(where)].get(name, ())]
        return found + written.get((id(where), name), [])

    def values(scope, name):
        """[(the scope a value is read in, the value)] for what `name` may hold where `scope` reads it, as Python
        resolves a name: the scope's own bindings when it binds the name (an assignment, a parameter, a loop or
        `with` target), else those of the nearest enclosing function, else the module's. A class body is no
        enclosing scope for the functions inside it. A name declared `global` or `nonlocal` is the outer scope's
        name, and what any scope writes to it through such a declaration counts as the outer scope's value."""
        declared = declarations[id(scope)].get(name)
        if not declared and bound_in(scope, name):
            return from_scope(scope, name)
        outers = enclosing.get(id(scope), [])
        if declared == "global":
            outers = outers[-1:]
        for outer in outers:
            # a function that passes the name outward (`nonlocal x`) is not where it lives, and one that declares
            # it `global` reads the module's
            if isinstance(outer, ast.ClassDef) or declarations[id(outer)].get(name) == "nonlocal":
                continue
            if declarations[id(outer)].get(name) == "global":
                return values(outer, name)
            if bound_in(outer, name):
                return from_scope(outer, name)
        return []

    def reaches_git(scope, node, seen):
        """Whether `node`, read in `scope`, names git itself or through the names it reads, followed through
        their values (`base = ["git"]; cmd = base + ["log"]`), each name once."""
        if _names_git(node):
            return True
        for name in sorted({n.id for n in ast.walk(node) if isinstance(n, ast.Name)}):
            if (id(scope), name) in seen:
                continue
            seen.add((id(scope), name))
            if any(reaches_git(where, value, seen) for where, value in values(scope, name)):
                return True
        return False

    for scope in scopes:
        own = owns[id(scope)]
        for node in own:
            if not (isinstance(node, ast.Call) and starts_process(node)):
                continue
            command = node.args[0] if node.args else next((k.value for k in node.keywords if k.arg == "args"), None)
            if command is None:
                continue
            git = reaches_git(scope, command, set())
            if not git or (getattr(scope, "name", None) == "run_git" and rel in HELPERS):
                continue
            if any(RAW_ON_PURPOSE in line for line in lines[node.lineno - 1:node.end_lineno]):
                continue
            hits.append(node.lineno)
    return sorted(hits)


SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def _assigned(scope, nodes):
    """{name: [the values it may be bound to]} over `nodes`, the scope's own: a plain `=` (each target that is a
    name), an augmented one (`cmd += [...]`, which adds its value to what the name held), an annotated one with a
    value (`cmd: list = [...]`), a `for` target (its iterable), and, binding a name with no value it can read, a
    `with ... as` target and the scope's own parameters (a default value counts). A name bound only another way (a
    bare annotation, a tuple target, `:=`, a comprehension's variable, a nested `def` or `class`) is not listed."""
    found = {}
    if isinstance(scope, (ast.FunctionDef, ast.AsyncFunctionDef)):
        args = scope.args
        positional = args.posonlyargs + args.args
        defaults = dict(zip(positional[len(positional) - len(args.defaults):], args.defaults))
        defaults.update((a, d) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None)
        for arg in positional + args.kwonlyargs + [a for a in (args.vararg, args.kwarg) if a]:
            found.setdefault(arg.arg, []).extend([defaults[arg]] if arg in defaults else [])
    for node in nodes:
        if isinstance(node, ast.Assign):
            pairs = [(t, node.value) for t in node.targets]
        elif isinstance(node, (ast.AugAssign, ast.AnnAssign)) and node.value is not None:
            pairs = [(node.target, node.value)]
        elif isinstance(node, (ast.For, ast.AsyncFor)):
            pairs = [(node.target, node.iter)]
        elif isinstance(node, ast.withitem) and node.optional_vars is not None:
            pairs = [(node.optional_vars, None)]
        else:
            continue
        for target, value in pairs:
            if isinstance(target, ast.Name):
                found.setdefault(target.id, []).extend([value] if value is not None else [])
    return found


def _own_nodes(scope):
    """The nodes of `scope`, without going into the functions and classes defined inside it."""
    todo = list(ast.iter_child_nodes(scope))
    while todo:
        node = todo.pop()
        yield node
        if not isinstance(node, SCOPES):
            todo.extend(ast.iter_child_nodes(node))


SAMPLES = [
    ('import subprocess\nsubprocess.run(["git", "init"])\n', "x.py", [2]),
    ('import subprocess as sp\nsp.check_output(["git", "log"])\n', "x.py", [2]),
    ('from subprocess import run\nrun(["git", "log"])\n', "x.py", [2]),
    ('import subprocess\ndef f(r):\n    cmd = ["git", "-C", r, "log"]\n    cmd.append("x")\n'
     '    return subprocess.run(cmd)\n', "x.py", [5]),
    ('import os\nos.system("cd x && git status")\n', "x.py", [2]),
    ('import shutil, subprocess\ndef f():\n    git = shutil.which("git")\n    subprocess.run([git, "status"])\n',
     "x.py", [4]),
    ('import merge as mt\nmt.subprocess.run(["git", "x"], cwd=".")\n', "x.py", [2]),
    ('import subprocess\nclass T:\n    def m(self):\n        subprocess.Popen(args=["C:/Git/cmd/git.exe", "x"])\n',
     "x.py", [4]),
    ('import subprocess\ndef run_git(args):\n    return subprocess.run(["git"] + list(args))\n', "x.py", [3]),
    ('import subprocess\ndef run_git(args):\n    return subprocess.run(["git"] + list(args))\n', "install.py", []),
    ('import subprocess\ndef run_git(args):\n    def inner():\n        subprocess.run(["git", "x"])\n'
     '    return inner\n', "install.py", [4]),
    ('import atrio_paths\natrio_paths.run_git(["init"], cwd=".")\n', "x.py", []),
    ('import subprocess, sys\nsubprocess.run([sys.executable, "-c", "print(1)"])\n', "x.py", []),
    ('import subprocess\nsubprocess.run(["python", "--git-dir", "git_hours.py"])\n', "x.py", []),
    ('import subprocess\nsubprocess.run(["git", "status"],  %s: a control\n               cwd=".")\n'
     % RAW_ON_PURPOSE, "x.py", []),
    # backlog item 125: the three forms the GitEnv review found the scan missed (should-fix 1)
    ('import subprocess, sys\ndef f():\n    cmd = [sys.executable]\n    cmd += ["git", "status"]\n'
     '    subprocess.run(cmd)\n', "x.py", [5]),
    ('import subprocess\ndef f():\n    cmd: list[str] = ["git", "status"]\n    subprocess.run(cmd)\n', "x.py", [4]),
    ('import subprocess\nGIT = ["git", "status"]\ndef f():\n    subprocess.run(GIT)\n', "x.py", [4]),
    ('import subprocess\nGIT = ["git"]\nclass T:\n    def m(self, r):\n        return subprocess.run(GIT + ["-C", r])\n',
     "x.py", [5]),
    ('import subprocess\nGIT: str = "git"\nsubprocess.run([GIT, "log"])\n', "x.py", [3]),
    ('import subprocess\ndef outer():\n    cmd = ["git", "log"]\n    def inner():\n        subprocess.run(cmd)\n'
     '    return inner\n', "x.py", [5]),
    ('import subprocess\nCMD = ["git"]\ndef f():\n    global CMD\n    CMD += ["log"]\n    subprocess.run(CMD)\n',
     "x.py", [6]),
    ('import subprocess\ndef outer():\n    cmd = ["git"]\n    def inner():\n        nonlocal cmd\n'
     '        cmd += ["log"]\n        subprocess.run(cmd)\n    return inner\n', "x.py", [7]),
    ('import subprocess\ndef f():\n    base = ["git"]\n    cmd = base + ["log"]\n    subprocess.run(cmd)\n',
     "x.py", [5]),
    ('import subprocess\nGIT = ["git"]\ndef f():\n    cmd = GIT + ["log"]\n    subprocess.run(cmd)\n', "x.py", [5]),
    ('import subprocess\ndef f(cmd=("git", "log")):\n    subprocess.run(cmd)\n', "x.py", [3]),
    ('import subprocess\ndef f():\n    for cmd in (["git", "log"],):\n        subprocess.run(cmd)\n', "x.py", [4]),
    ('import subprocess, sys\nCMD = ["git"]\ndef o():\n    CMD = [sys.executable]\n    def i():\n'
     '        global CMD\n        subprocess.run(CMD)\n    return i\n', "x.py", [7]),
    ('import subprocess\na = b = None\na = b\nb = a\nsubprocess.run(a)\n', "x.py", []),
    ('import subprocess\nGIT = ["git", "log"]\ndef f(GIT=GIT):\n    subprocess.run(GIT)\n', "x.py", [4]),
    ('import subprocess\ndef f(*, cmd=["git", "log"]):\n    subprocess.run(cmd)\n', "x.py", [3]),
    ('import subprocess, sys\nCMD = [sys.executable]\ndef setup():\n    global CMD\n    CMD = ["git", "log"]\n'
     'def f():\n    subprocess.run(CMD)\n', "x.py", [7]),
    ('import subprocess, sys\nCMD = [sys.executable]\ndef f():\n    global CMD\n    CMD += ["git"]\n'
     '    subprocess.run(CMD)\n', "x.py", [6]),
    ('import subprocess, sys\ndef outer():\n    cmd = [sys.executable]\n    def set_it():\n        nonlocal cmd\n'
     '        cmd = ["git"]\n    def use():\n        subprocess.run(cmd)\n    return set_it, use\n', "x.py", [8]),
    # each resolution rule pinned by a sample (the third stage-2 pass's mutants)
    ('import subprocess\ndef setup():\n    global CMD\n    CMD = ["git", "log"]\ndef f():\n    subprocess.run(CMD)\n',
     "x.py", [6]),
    ('import subprocess, sys\ndef outer():\n    cmd = [sys.executable]\n    class K:\n        cmd = [sys.executable]\n'
     '        def m(self):\n            nonlocal cmd\n            cmd = ["git"]\n    def use():\n'
     '        subprocess.run(cmd)\n', "x.py", [10]),
    ('import subprocess, sys\ndef a():\n    cmd = [sys.executable]\n    def b():\n        cmd = [sys.executable]\n'
     '        def c():\n            nonlocal cmd\n            cmd = ["git"]\n        def d():\n'
     '            subprocess.run(cmd)\n', "x.py", [10]),
    ('import subprocess, sys\nCMD = [sys.executable]\ndef o():\n    CMD = [sys.executable]\n    def i():\n'
     '        global CMD\n        CMD = ["git"]\ndef f():\n    subprocess.run(CMD)\n', "x.py", [9]),
    ('import subprocess\ndef setup():\n    global CMD\n    base = ["git"]\n    CMD = base + ["log"]\ndef f():\n'
     '    subprocess.run(CMD)\n', "x.py", [7]),
    ('import subprocess\ndef f(cmd=["git", "log"], /):\n    subprocess.run(cmd)\n', "x.py", [3]),
    ('import subprocess, sys\ndef a():\n    cmd = [sys.executable]\n    def b():\n        nonlocal cmd\n'
     '        cmd = [sys.executable]\n        def c():\n            nonlocal cmd\n            cmd = ["git"]\n'
     '    def d():\n        subprocess.run(cmd)\n', "x.py", [11]),
    ('import subprocess\nglobal CMD\nCMD = ["git"]\nsubprocess.run(CMD)\n', "x.py", [4]),
    ('import subprocess, sys\ndef a():\n    cmd = [sys.executable]\n    def b():\n        nonlocal cmd\n'
     '        cmd = [sys.executable]\n        def c():\n            nonlocal cmd\n            cmd = ["git"]\n'
     '            subprocess.run(cmd)\n', "x.py", [10]),
    ('import subprocess\nCMD = ["git"]\ndef b():\n    global CMD\n    def c():\n        subprocess.run(CMD)\n',
     "x.py", [6]),
    # a `nonlocal` write to a name the outer function binds with no value the scan reads: a bare annotation, a tuple
    # target, `:=`
    ('import subprocess\ndef o():\n    c: list\n    def i():\n        nonlocal c\n        c = ["git", "log"]\n'
     '        subprocess.run(c)\n', "x.py", [7]),
    ('import subprocess\ndef o():\n    c, d = None, None\n    def i():\n        nonlocal c\n'
     '        c = ["git", "log"]\n        subprocess.run(c)\n', "x.py", [7]),
    ('import subprocess\ndef o():\n    (c := None)\n    def i():\n        nonlocal c\n        c = ["git", "log"]\n'
     '        subprocess.run(c)\n', "x.py", [7]),
    # ... or by an `except ... as`
    ('import subprocess\ndef o():\n    try:\n        pass\n    except OSError as c:\n        pass\n    def i():\n'
     '        nonlocal c\n        c = ["git", "log"]\n        subprocess.run(c)\n', "x.py", [10]),
    # a comprehension's variable stays inside it: the call after it still reads the module's git command
    ('import subprocess\nCMD = ["git", "log"]\ndef f():\n    x = [CMD for CMD in ()]\n    subprocess.run(CMD)\n',
     "x.py", [5]),
    # an outer function's `global` sends an inner read to the module's name, past a local one further out
    ('import subprocess, sys\nCMD = ["git"]\ndef a():\n    CMD = [sys.executable]\n    def b():\n'
     '        global CMD\n        def c():\n            subprocess.run(CMD)\n', "x.py", [8]),
    # and what they must not catch: a local name shadows the module's, a class body is no enclosing scope, an
    # annotation with no value assigns nothing, and a module constant that names no git stays quiet
    ('import subprocess, sys\nCMD = ["git", "log"]\ndef f():\n    CMD = [sys.executable, "-V"]\n'
     '    subprocess.run(CMD)\n', "x.py", []),
    ('import subprocess, sys\nCMD = [sys.executable, "-V"]\nclass T:\n    CMD = ["git", "log"]\n'
     '    def m(self):\n        subprocess.run(CMD)\n', "x.py", []),
    ('import subprocess, sys\ndef f():\n    cmd: list\n    cmd = [sys.executable]\n    subprocess.run(cmd)\n',
     "x.py", []),
    ('import subprocess, sys\nPY = [sys.executable, "-V"]\ndef f():\n    subprocess.run(PY)\n', "x.py", []),
    ('import subprocess\nGIT = ["git", "log"]\ndef f(GIT):\n    subprocess.run(GIT)\n', "x.py", []),
    ('import subprocess\nGIT = ["git", "log"]\ndef f(GIT, /):\n    subprocess.run(GIT)\n', "x.py", []),
    ('import subprocess\nGIT = ["git"]\ndef f(*GIT, **CMD):\n    subprocess.run(GIT)\n    subprocess.run(CMD)\n',
     "x.py", []),
    ('import subprocess, sys\ncmd = ["git", "log"]\ndef f():\n    for cmd in ([sys.executable],):\n'
     '        subprocess.run(cmd)\n', "x.py", []),
    ('import subprocess\ncmd = ["git", "log"]\ndef f():\n    with open("x") as cmd:\n        subprocess.run(cmd)\n',
     "x.py", []),
]


@pytest.mark.parametrize("source, rel, expected", SAMPLES)
def test_the_scan_finds_a_raw_git_call(source, rel, expected):
    assert raw_git_calls(source, rel) == expected


def _sources():
    yield ROOT / "install.py"
    for top in ("tools", "skills"):
        for path in sorted((ROOT / top).rglob("*.py")):
            if "__pycache__" not in path.parts:
                yield path


def test_no_git_call_bypasses_run_git():
    found = []
    for path in _sources():
        rel = path.relative_to(ROOT).as_posix()
        try:
            found += ["%s:%d" % (rel, n) for n in raw_git_calls(path.read_text(encoding="utf-8"), rel)]
        except (SyntaxError, RecursionError, ValueError) as exc:  # name the file a failure comes from
            pytest.fail("the scan could not read %s: %r" % (rel, exc))
    assert not found, ("git started without atrio_paths.run_git (or a held copy), so an inherited GIT_DIR could point "
                       "it at another repository. The command may reach git through a name set elsewhere, or "
                       "this may be a false alarm (the limits are at the top of this file); if the call is meant to "
                       "stay as it is, mark it `%s`:\n  " % RAW_ON_PURPOSE + "\n  ".join(found))
