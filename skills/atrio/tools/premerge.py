"""What a merge must not let through, checked before it: private text, and old tests that no longer hold.

    python tools/premerge.py private    [--branch NAME] [--head SHA] [--base SHA] [--repo DIR]
    python tools/premerge.py old-tests                  [--head SHA] [--base SHA] [--repo DIR]

`merge.py` runs both by itself; a builder or a reviewer runs each alone beforehand. `private` belongs before every push
of a branch: what is pushed to a public repository is public from then on, merged or not. `--head` is the commit
checked out here by default, `--base` origin's integration branch as last fetched.

private    searches what the commits add (lines, file names, messages) and the branch's name for the entries of this
           machine's private list. A hit names the list's line and the place, never the text.
old-tests  runs the base's own versions of the tests a change touches against the new code, and names each test that
           fails, is gone or stops running. A review can allow one, by word and name, in its verdict (`old_tests`).

Nothing is written into the repository: the work is done in clones in a temporary folder.
Exit codes: 0 nothing found, or not looked at (the output says which), 1 an error, 2 something found.
docs/merge-tool.md is the page on both. The standard library only.
"""
import argparse
import collections
import configparser
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_paths  # noqa: E402
import merge  # noqa: E402

LIST_NAME = "atrio/private-text.txt"
LIST_PLACE = "%s in the Claude Code config folder" % LIST_NAME
SHOWN = 20
FAILS, GONE, STOPS = "fails", "gone", "stops"  # the strongest first
_MEANS = {FAILS: "its old version passes on the base and not on the new code",
          GONE: "it is no longer among the tests",
          STOPS: "its old version passes on the new code, and the new one is skipped or expected to fail"}
_WORD = re.compile(r"(%s|%s|%s) (\S.*)\Z" % (FAILS, GONE, STOPS))


# ------------------------------------------------------------------------------------------ private text

# One entry of the list: the line it stands on, and what finds it in a text.
Entry = collections.namedtuple("Entry", "line finds")
# The list as this project sees it. `why` says why nothing is searched, when there is no entry.
PrivateList = collections.namedtuple("PrivateList", "entries why")


def list_path():
    """The list's place: beside the installation profile, outside every repository."""
    folder = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    return os.path.join(os.path.abspath(folder), *LIST_NAME.split("/"))


def _plain(text):
    """Without letter case and with one form of a path's slashes, so an entry finds each way to write it."""
    return re.sub(r"\\+", "/", text).casefold()


def _entry(number, text):
    if text.startswith("re:"):
        try:
            pattern = re.compile(text[3:].strip(), re.IGNORECASE)
        except re.error:
            raise merge.Refusal("the private list, line %d: not a valid expression" % number) from None
        if pattern.search(""):
            raise merge.Refusal("the private list, line %d: this expression finds everything" % number)
        return Entry(number, lambda raw, _folded: pattern.search(raw) is not None)
    wanted = _plain(text)
    return Entry(number, lambda _raw, folded: wanted in folded)


def read_list(repo):
    """The private list for the project whose main checkout is `repo`. A list that cannot be read is a refusal, and so
    is one inside the repository; no list, or none of its entries for this project, is a reason not to search."""
    path = list_path()
    top = os.path.normcase(os.path.realpath(repo))
    if os.path.normcase(os.path.realpath(path)).startswith(top + os.sep):
        raise merge.Refusal("the private list is inside the repository, where it could be published")
    try:
        with open(path, encoding="utf-8-sig") as handle:
            lines = handle.read().split("\n")
    except FileNotFoundError:
        return PrivateList([], "this machine has no list (%s)" % LIST_PLACE)
    except (OSError, UnicodeError) as exc:
        raise merge.Refusal("the private list (%s) cannot be read: %s" % (LIST_PLACE, type(exc).__name__)) from None
    project, applies, entries, total = os.path.basename(os.path.abspath(repo)).casefold(), True, [], 0
    for number, line in enumerate(lines, 1):
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        if text.startswith("["):
            section = re.fullmatch(r"\[(all|except\s+(\S.*?))\s*\]", text)
            if not section:
                raise merge.Refusal("the private list, line %d: a section is [all] or [except <project folder>]"
                                    % number)
            applies = (section.group(2) or "").casefold() != project
            continue
        entry = _entry(number, text)
        total += 1
        if applies:
            entries.append(entry)
    if entries:
        return PrivateList(entries, None)
    return PrivateList([], "every entry of the list is excepted for this project" if total else "the list is empty")


def _hits(private, text):
    folded = _plain(text)
    return [entry.line for entry in private.entries if entry.finds(text, folded)]


def _texts(data):
    """The lines of a file's bytes, as a reader would see them. UTF-16 text shows once its zero bytes are out."""
    return data.replace(b"\0", b"").decode("utf-8", "replace").split("\n")


def _on_origin(repo, args):
    found = merge.git(["for-each-ref", "--count=1"] + args, repo, check=False)
    return found.returncode == 0 and bool(found.stdout.strip())


def search_commits(repo, private, branch, commits):
    """The hits in what `commits` (shas) add and in the branch's name, one line each. Each commit is looked at by
    itself, since a line that a later commit takes out again is published with the branch all the same."""
    found = []

    def add(numbers, place, public):
        out = ("already on %s, so it is out: taking it out of the branch is not enough, tell the owner" % merge.REMOTE
               if public else "not on %s as last fetched: take it out of the commit before any push" % merge.REMOTE)
        found.extend("private text (entry on line %d of the list): %s; %s" % (n, place, out) for n in numbers)

    if branch:
        add(_hits(private, branch), "the branch's name",
            _on_origin(repo, ["refs/remotes/%s/%s" % (merge.REMOTE, branch)]))
    for commit in commits:
        mine = []
        message = merge.git(["log", "-1", "--no-notes", "--no-show-signature", "--encoding=UTF-8", "--format=%B",
                             commit], repo).stdout.decode("utf-8", "replace")
        for number, line in enumerate(message.split("\n"), 1):
            mine += [([n], "its message, line %d" % number) for n in _hits(private, line)]
        parents = merge.git_text(["rev-list", "--parents", "-n", "1", commit], repo).split()[1:]
        old_tree = parents[0] if parents else merge.git_text(["hash-object", "-t", "tree", "--stdin"], repo,
                                                             input_bytes=b"")
        entries = [e for e in merge.tree_diff(repo, old_tree, commit) if e[1] in merge._REGULAR_MODES + ("120000",)]
        blobs = merge.read_blobs(repo, sorted({sha for e in entries for sha in e[2:4] if sha.strip("0")}))
        for index, (_old, _new, old_id, new_id, _status, raw) in enumerate(entries, 1):
            name = raw.decode("utf-8", "replace")
            in_name = _hits(private, name)
            shown = "file %d of the commit (its name holds a hit)" % index if in_name else merge.show(name)
            if old_id not in blobs:  # a new name
                mine += [([n], "the name of file %d of the commit" % index) for n in in_name]
            before = set(_texts(blobs.get(old_id) or b""))
            for number, line in enumerate(_texts(blobs.get(new_id) or b""), 1):
                if line not in before:
                    mine += [([n], "%s, line %d" % (shown, number)) for n in _hits(private, line)]
        if mine:
            public = _on_origin(repo, ["--contains", commit, "refs/remotes/%s" % merge.REMOTE])
            for numbers, place in mine:
                add(numbers, "commit %s, %s" % (commit[:8], place), public)
    return found


def check_private(repo, branch, commits):
    """Refuse on a hit; else (the list, the sentence on what was searched)."""
    private = read_list(repo)
    if not private.entries:
        return private, "private text: NOT SEARCHED, %s" % private.why
    found = search_commits(repo, private, branch, commits)
    if found:
        more = ["private text: %d more hits" % (len(found) - SHOWN)] if len(found) > SHOWN else []
        raise merge.Refusal(*(found[:SHOWN] + more))
    return private, "private text: no hit for %d entries of the list in %d commit(s)%s" % (
        len(private.entries), len(commits), " and the branch's name" if branch else "; no branch name was given")


def check_message(private, message):
    """The merge commit's own message, which names files and results the branch does not hold."""
    numbers = {n for line in message.split("\n") for n in _hits(private, line)}
    if numbers:
        raise merge.Refusal(*("private text (entry on line %d of the list): the merge commit's message" % n
                              for n in sorted(numbers)))


# ------------------------------------------------------------------------------------------ running tests by name

# Written into the run's folder and loaded into the project's own pytest, whatever its version. It narrows a run to
# some files and writes down each test's name and outcome. It takes its variables out of the environment again, so a
# test that starts pytest itself is not touched.
_PLUGIN_NAME = "atrio_test_names"
_PLUGIN = '''\
import json, os

_ORDER = json.loads(os.environ.pop("ATRIO_TEST_NAMES", "null"))
for _key, _value in (_ORDER["restore"] if _ORDER else {}).items():
    if _value is None:
        os.environ.pop(_key, None)
    else:
        os.environ[_key] = _value
_ROOT = os.path.realpath(os.getcwd())
_FILES = None if not _ORDER or _ORDER["files"] is None else set(_ORDER["files"])
_NAMES = {}


def _write(**line):
    if _ORDER:
        with open(os.path.join(_ORDER["out"], "%d.jsonl" % os.getpid()), "a", encoding="utf-8") as out:
            out.write(json.dumps(line) + "\\n")


def _path(path):
    try:
        return os.path.relpath(os.path.realpath(str(path)), _ROOT).replace(os.sep, "/")
    except ValueError:
        return str(path)


def _file(item):
    return _path(getattr(item, "path", None) or item.fspath)


def _name(item):
    rest = item.nodeid.partition("::")[2]
    for form in (_ROOT.replace("\\\\", "\\\\\\\\"), _ROOT, _ROOT.replace("\\\\", "/")):
        rest = rest.replace(form, "")
    return _file(item) + "::" + rest


def pytest_configure(config):
    config.option.maxfail = 0


def pytest_collection_modifyitems(config, items):
    if _FILES is None:
        return
    marker = _ORDER["marker"]
    keep = [i for i in items if _file(i) in _FILES and (not marker or marker in i.keywords)]
    kept = set(map(id, keep))
    config.hook.pytest_deselected(items=[i for i in items if id(i) not in kept])
    items[:] = keep


def pytest_collection_finish(session):
    for item in session.items:
        _NAMES[item.nodeid] = _name(item)
        _write(test=_name(item), file=_file(item) if type(item).__name__ != "DoctestItem" else None)


def pytest_collectreport(report):
    if report.failed:
        _write(broken=report.nodeid)


def pytest_runtest_logreport(report):
    outcome = "skipped" if hasattr(report, "wasxfail") else report.outcome
    _write(ran=_NAMES.get(report.nodeid, report.nodeid), when=report.when, outcome=outcome)


def pytest_sessionfinish(session, exitstatus):
    _write(end=int(exitstatus))
'''

# One run: the names collected, the test files, the outcome of each test that ran, the files that could not be
# collected, whether pytest came to its end, and the output's last lines.
Names = collections.namedtuple("Names", "tests files outcomes broken ended tail")


def runs_pytest(command):
    return any(re.split(r"[\\/]", word)[-1].lower() in ("pytest", "py.test", "pytest.exe") for word in command)


def run_names(root, folder, command, files=None, marker=None, collect=False):
    """Run the project's required check, a pytest command, in `folder`: only the tests of `files`, or all of them;
    `collect` only lists them."""
    out = tempfile.mkdtemp(prefix="names-", dir=root)
    with open(os.path.join(out, _PLUGIN_NAME + ".py"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(_PLUGIN)
    env = merge._env({"PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"} if command == merge.DEFAULT_CHECK else None)
    restore = {key: env.get(key) for key in ("PYTEST_ADDOPTS", "PYTHONPATH")}
    env["PYTHONPATH"] = os.pathsep.join(filter(None, (out, restore["PYTHONPATH"])))
    env["PYTEST_ADDOPTS"] = " ".join(filter(None, (
        restore["PYTEST_ADDOPTS"], "-p", _PLUGIN_NAME, "--continue-on-collection-errors",
        "--collect-only" if collect else "")))
    env["ATRIO_TEST_NAMES"] = json.dumps({"out": out, "restore": restore, "marker": marker,
                                          "files": None if files is None else sorted(files)})
    argv = [sys.executable if i == 0 and word == merge.PYTHON_ARG else word for i, word in enumerate(command)]
    printed = os.path.join(out, "output.txt")
    try:
        with open(printed, "wb") as sink:
            subprocess.run(argv, cwd=folder, env=env, stdin=subprocess.DEVNULL, stdout=sink,
                           stderr=subprocess.STDOUT, timeout=merge.SUITE_TIMEOUT)
    except subprocess.TimeoutExpired:
        raise merge.Refusal("the old tests timed out after %d s" % merge.SUITE_TIMEOUT) from None
    except OSError as exc:
        raise merge.Refusal("the old tests could not start: %s" % exc) from None
    tests, found, broken, ended, reports = set(), set(), set(), False, collections.defaultdict(list)
    for name in sorted(n for n in os.listdir(out) if n.endswith(".jsonl")):
        with open(os.path.join(out, name), encoding="utf-8") as handle:
            for line in map(json.loads, handle):
                if "test" in line:
                    tests.add(line["test"])
                    if line["file"]:
                        found.add(line["file"])
                elif "ran" in line:
                    reports[line["ran"]].append((line["when"], line["outcome"]))
                elif "broken" in line:
                    broken.add(line["broken"])
                else:
                    ended = line["end"] in (0, 1, 5)  # passed, some failed, none selected
    outcomes = {}
    for test, seen in reports.items():
        kinds = {outcome for _when, outcome in seen}
        outcomes[test] = ("failed" if "failed" in kinds else "skipped" if "skipped" in kinds
                          else "passed" if ("call", "passed") in seen else "failed")
    with open(printed, encoding="utf-8", errors="replace") as handle:
        tail = "\n".join([ln.rstrip() for ln in handle if ln.strip()][-15:])
    return Names(tests, found, outcomes, broken, ended, tail)


# ------------------------------------------------------------------------------------------ the old tests

# What the old tests said: {test function: (word, how many of its cases)}, the sentences on what was done, whether
# they were looked at at all, and the files whose old versions ran.
OldTests = collections.namedtuple("OldTests", "found said looked files")
_CONFIG_PARTS = {"pyproject.toml": None, "setup.cfg": "tool:pytest", "tox.ini": "pytest"}
_ALWAYS = ("conftest.py", "pytest.ini", ".pytest.ini")


def function_of(test):
    """A case's test function: the name without the case's brackets. A review allows a function with its cases."""
    file, _, rest = test.partition("::")
    return "%s::%s" % (file, rest.partition("[")[0])


def is_test_file(path):
    return re.fullmatch(r"test_.*\.py|.*_test\.py", posixpath.basename(path)) is not None


def folder_beside(path):
    """The folder whose tests a file on the test side serves, or None for any other file."""
    parts = path.split("/")
    for index, part in enumerate(parts[:-1]):
        if part in ("tests", "test"):
            return "/".join(parts[:index + 1])
        if part in ("fixtures", "testdata"):
            return "/".join(parts[:index])
    return posixpath.dirname(path) if parts[-1] in _ALWAYS else None


def _pytest_part(name, data):
    """What a project file says to pytest; the whole file when it cannot be read."""
    try:
        text = data.decode("utf-8")
        if name == "pyproject.toml":
            return tomllib.loads(text).get("tool", {}).get("pytest")
        parser = configparser.ConfigParser(interpolation=None, strict=False)
        parser.read_string(text)
        section = _CONFIG_PARTS[name]
        return dict(parser[section]) if parser.has_section(section) else None
    except (UnicodeError, ValueError, AttributeError, configparser.Error):
        return data


def _clone(repo, root, name):
    """A clone that borrows the repository's objects and holds nothing of its own there: nothing to clean up in the
    repository, whatever ends the run."""
    folder = os.path.join(root, name)
    merge.git(["clone", "--quiet", "--shared", "--no-checkout", repo, folder], root)
    for key in ("core.autocrlf", "core.eol", "core.longpaths", "core.symlinks"):
        value = merge.git(["config", "--local", "--get", key], repo, check=False)
        if value.returncode == 0:
            merge.git(["config", key, value.stdout.decode("utf-8").strip()], folder)
    return folder


def _checkout(folder, tree, parent):
    commit = merge.git_text(["-c", "user.name=atrio", "-c", "user.email=atrio@example.invalid", "commit-tree", tree,
                             "-p", parent, "-m", "the old tests' tree"], folder)
    # --force: _put_back filled the index only, and a plain checkout would take the missing files for deleted ones
    merge.git(["checkout", "--quiet", "--force", "--detach", commit], folder)
    return folder


def _merged_tree(repo, root, base, head):
    """The merge result's tree, for a run without the merge tool."""
    folder = _clone(repo, root, "merge")
    merge.git(["checkout", "--quiet", "--detach", base], folder)
    done = merge.git(["-c", "user.name=atrio", "-c", "user.email=atrio@example.invalid", "merge", "--no-ff",
                      "--no-commit", head], folder, check=False)
    if done.returncode != 0:
        raise merge.Refusal("the head does not merge cleanly into %s: rebase it first" % base[:8])
    return merge.git_text(["write-tree"], folder)


def _old_side(folder, base, tree, base_files):
    """(entries of the test side to put back, old test files to run, the changed ones among them). `base_files` are
    the files that hold tests on the base."""
    entries = [(e, e[-1].decode("utf-8", "surrogateescape")) for e in merge.tree_diff(folder, base, tree)]
    listed = merge.git(["ls-tree", "-r", "-z", "--name-only", base], folder).stdout.split(b"\0")
    old_tests = {p for p in (raw.decode("utf-8", "surrogateescape") for raw in listed) if p and is_test_file(p)}
    old_tests |= base_files
    back, run, changed = [], set(), set()
    for entry, path in entries:
        old_id, new_id = entry[2], entry[3]
        there = bool(old_id.strip("0"))
        name, beside = posixpath.basename(path), folder_beside(path)
        if name in _CONFIG_PARTS and beside is None:
            blobs = merge.read_blobs(folder, [sha for sha in (old_id, new_id) if sha.strip("0")])
            if _pytest_part(name, blobs.get(old_id) or b"") == _pytest_part(name, blobs.get(new_id) or b""):
                continue
            beside = posixpath.dirname(path)
        elif path not in old_tests and not is_test_file(path) and beside is None:
            continue
        back.append(entry)
        if path in old_tests and there:
            run.add(path)
            changed.add(path)
        elif beside is not None and not is_test_file(path) and (there or name in _ALWAYS or name in _CONFIG_PARTS):
            # a new data file changes no old test; a new conftest.py or pytest setting can
            run |= {p for p in old_tests if not beside or p.startswith(beside + "/")}
            if there:
                changed.add(path)
    return back, run, changed


def _put_back(folder, tree, back):
    """The tree with the test side as it stood on the base."""
    merge.git(["read-tree", tree], folder)
    lines = b""
    for mode, _new, old_id, _new_id, _status, raw in back:
        lines += b"%s %s\t%s\0" % (mode.encode() if old_id.strip("0") else b"0", old_id.encode(), raw)
    merge.git(["update-index", "-z", "--index-info"], folder, input_bytes=lines)
    return merge.git_text(["write-tree"], folder)


def _few(names):
    names = sorted(names)
    return ", ".join(names[:SHOWN]) + (", and %d more" % (len(names) - SHOWN) if len(names) > SHOWN else "")


def _ended(names, what):
    if not names.ended:
        raise merge.Refusal("the old tests: pytest did not come to its end on %s, so nothing is known of them\n%s"
                            % (what, names.tail))
    return names


def _unsound(outcomes, ran_on_base, wanted):
    """{case: word} for the cases of `wanted` that did not pass in `outcomes` and did on the base. A case with no
    outcome is gone where its file still ran others, and fails where the file could not be read at all."""
    alive = {case.partition("::")[0] for case in outcomes}
    return {case: STOPS if outcomes.get(case) == "skipped"
            else GONE if case not in outcomes and case.partition("::")[0] in alive else FAILS
            for case in wanted if outcomes.get(case) != "passed" and ran_on_base.get(case) == "passed"}


def _docs_only(repo, base, head, config):
    """True when the branch changes docs-class files only, and none on the test side. It has no review that could allow
    a test case to go, such as one that is made for each page, and the suite reads its result."""
    fork = merge.git_text(["merge-base", base, head], repo)
    for entry in merge.tree_diff(repo, fork, head):
        path = entry[-1].decode("utf-8", "surrogateescape")
        try:
            klass = atrio_paths.classify(path, config)
        except atrio_paths.PathError:
            return False
        if klass != "docs" or is_test_file(path) or folder_beside(path) is not None:
            return False
    return True


def check_old_tests(repo, root, base, head, config, tree=None):
    """Hold the base's tests against the merge result `tree` (made here when None), by the project's required check.
    Raises a refusal only when the answer cannot be had; what was found is in the result, for `hold` to judge."""
    command = merge.merge_settings(config).check
    if _docs_only(repo, base, head, config):
        return OldTests({}, ["old tests: not run, the branch changes docs only"], False, set())
    if not runs_pytest(command):
        return OldTests({}, ["old tests: NOT CHECKED, the required check cannot be run for single files (it is not "
                             "a pytest command)"], False, set())
    tree = tree or _merged_tree(repo, root, base, head)
    on_base = _clone(repo, root, "base")
    merge.git(["checkout", "--quiet", "--detach", base], on_base)
    then = run_names(root, on_base, command, collect=True)
    if not then.ended:
        return OldTests({}, ["old tests: NOT CHECKED, the required check cannot be run for single files (pytest did "
                             "not list the tests on the base)"], False, set())
    on_new = _checkout(_clone(repo, root, "new"), tree, base)
    now = _ended(run_names(root, on_new, command, collect=True), "the new code")
    cases = {case: GONE for case in then.tests - now.tests}
    back, files, changed = _old_side(on_new, base, tree, then.files)
    ran, apart = {}, set()
    if files:
        folder = _clone(repo, root, "old")
        _checkout(folder, _put_back(folder, tree, back), base)
        ran = _ended(run_names(root, folder, command, files), "the new code").outcomes
        wanted = {case for case in then.tests if case.partition("::")[0] in files}
        not_green = {case for case in wanted if ran.get(case) != "passed"}
        if not_green:
            again = {case.partition("::")[0] for case in not_green}
            before = _ended(run_names(root, on_base, command, again), "the base").outcomes
            cases.update(_unsound(ran, before, not_green))
            apart = {case for case in not_green if before.get(case) != "passed" and case not in cases}
        # the new versions once more, to see which of them no longer run
        later = _ended(run_names(root, on_new, command, files & now.files), "the new code").outcomes
        for case in wanted:
            if ran.get(case) == "passed" and later.get(case) == "skipped":
                cases.setdefault(case, STOPS)
    found = {}
    for case, word in cases.items():
        found.setdefault(function_of(case), []).append(word)
    found = {name: (min(words, key=(FAILS, GONE, STOPS).index), len(words)) for name, words in found.items()}
    said = ["old tests: %d on the base; %d of them ran in their old versions on the new code, %d passed" % (
        len(then.tests), len(ran), sum(o == "passed" for o in ran.values()))]
    blamed = {name.partition("::")[0] for name in found}
    if changed - blamed:
        said.append("old tests: changed, their old versions pass: %s" % _few(changed - blamed))
    if apart:
        said.append("old tests: not compared, already red or skipped on the base: %s" % _few(
            {function_of(case) for case in apart}))
    if then.broken:
        said.append("old tests: not compared, they cannot be collected on the base: %s" % _few(then.broken))
    return OldTests(found, said, True, files)


def rerun_marked(repo, root, base, tree, command, old):
    """After the integration branch moved on the board only: the old tests that read the checkout (the marker
    CHECKOUT_MARKER) once more on the new result. The rest cannot see a board file. Returns `old` with what they add."""
    if not old.files:
        return old
    folder = _clone(repo, root, "old-again")
    back, _files, _changed = _old_side(folder, base, tree, old.files)
    _checkout(folder, _put_back(folder, tree, back), base)
    ran = _ended(run_names(root, folder, command, old.files, merge.CHECKOUT_MARKER), "the new result").outcomes
    red = {case for case, outcome in ran.items() if outcome != "passed"}
    if not red:
        return old
    on_base = _clone(repo, root, "base-again")
    merge.git(["checkout", "--quiet", "--detach", base], on_base)
    before = _ended(run_names(root, on_base, command, old.files, merge.CHECKOUT_MARKER), "the new base").outcomes
    found = dict(old.found)
    for case, word in _unsound(ran, before, red).items():
        found.setdefault(function_of(case), (word, 1))
    return old._replace(found=found)


def allowed_by(repo, commit, verdict_file):
    """The review's word on old tests: the set of "<word> <test>" in the verdict record's `old_tests`."""
    if not verdict_file:
        return set()
    text = merge.git(["cat-file", "blob", "%s:%s" % (commit, verdict_file)], repo).stdout.decode("utf-8")
    said = (merge.parse_front_matter(text) or {}).get("old_tests", [])
    bad = word_problem(said)
    if bad:
        raise merge.Refusal("the verdict %s: %s" % (verdict_file, bad))
    return set(said)


def word_problem(said):
    """Why the value of a verdict's `old_tests` is not in form, or None."""
    if isinstance(said, list) and all(_WORD.fullmatch(entry) for entry in said):
        return None
    return "old_tests is not a list of \"fails|gone|stops <file>::<test>\", without a case's brackets"


def lines_for(old):
    return ["old test %s %s%s: %s" % (word, name, " (%d cases)" % count if count > 1 else "", _MEANS[word])
            for name, (word, count) in sorted(old.found.items())]


def key_for(old):
    return "old_tests: [%s]" % ", ".join("%s %s" % (word, name) for name, (word, _n) in sorted(old.found.items()))


def hold(old, allowed):
    """Refuse every old test found that the review's word does not cover, by word and by name."""
    open_ones = {name: hit for name, hit in old.found.items() if "%s %s" % (hit[0], name) not in allowed}
    if open_ones:
        raise merge.Refusal(*(lines_for(old._replace(found=open_ones)) + [
            "an old test may change only where the review of this head says so, by name. If it does, its verdict "
            "holds this line: %s" % key_for(old)]))


# ------------------------------------------------------------------------------------------ alone


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(prog="premerge.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("check", choices=("private", "old-tests"))
    parser.add_argument("--branch", help="the branch's name to search (default: the one checked out here)")
    parser.add_argument("--head", default="HEAD", help="the commit to check (default: HEAD)")
    parser.add_argument("--base", help="the commit to hold it against (default: origin's integration branch)")
    parser.add_argument("--repo", help="a folder of the repository (default: the current folder)")
    args = parser.parse_args(argv)
    here, root = os.path.abspath(args.repo or os.getcwd()), None
    try:
        repo = merge.default_repo(here)
        base = args.base or merge._ref(merge.local_integration_branch(repo))
        base, head = (merge.git_text(["rev-parse", "--verify", name + "^{commit}"], here) for name in (base, args.head))
        commits = merge.git_text(["rev-list", "--reverse", "%s..%s" % (base, head)], here).split()
        if not commits:
            merge.say("nothing to check: %s adds no commit to %s" % (head[:8], base[:8]))
            return 0
        if args.check == "private":
            branch = args.branch or merge.git_text(["branch", "--show-current"], here)
            _private, said = check_private(repo, branch, commits)
            merge.say(said)
            return 0
        config = merge.git(["cat-file", "blob", "%s:.claude/atrio.json" % base], here).stdout.decode("utf-8-sig")
        config = atrio_paths.parse_config(config)
        root = tempfile.mkdtemp(prefix="atrio-premerge-")
        old = check_old_tests(repo, root, base, head, config)
        for line in old.said + lines_for(old):
            merge.say(line)
        if old.found:
            merge.say("where the review of %s allows each of them, its verdict holds this line:\n%s" % (
                head, key_for(old)))
        return 2 if old.found else 0
    except merge.Refusal as refusal:
        for reason in refusal.reasons:
            print("REFUSED: %s" % reason, file=sys.stderr)
        return 2
    except (merge.GitError, atrio_paths.ConfigError, OSError, UnicodeError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return 1
    finally:
        if root:
            try:
                shutil.rmtree(root, onexc=merge._force_rm)
            except OSError as exc:
                print("warning: could not remove %s: %s" % (root, exc), file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
