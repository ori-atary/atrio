"""The suite in parts, and the proof that the parts are the whole suite: on the public check (.github/workflows/check.yml)
and, for a merge, on this computer (run_here, which tools/merge.py calls).

As a pytest plugin (`-p tools.check_parts`) it keeps one part of the collected tests and writes down names:

    --part K/N        run part K of N: every N-th test of the sorted names, so any new test falls into a part by itself
    --ran-names FILE  the name of each test once it has finished (a skipped test counts), written one by one

As a program (`python tools/check_parts.py FOLDER`), the check's last job, it holds the two against each other for each
system of PARTS. FOLDER has one folder per part, `report-<system>-<part>`, with `ran.txt` in each and `all-out.txt` in
the first. It asks for every system of PARTS; with `--only SYSTEM` for that one alone, as the check's small run does.
`all-out.txt` is what a plain collection of pytest prints, made without this plugin, so a fault in the
plugin cannot also hide the test it dropped.
"""
import argparse
import collections
import contextlib
import subprocess
import sys
import time
from pathlib import Path

# The systems and the number of parts of each; the workflow's matrix says the same (test_check_parts.py). A machine
# runs two parts side by side, because the suite mostly waits for the programs that it starts.
PARTS = {"ubuntu-latest": 6, "windows-latest": 10, "macos-latest": 6}

_SHOWN = 20
_HERE = "here"  # this computer's name in the reports' folders
_TICK_S = 0.2


def _part(text):
    k, _, n = text.partition("/")
    k, n = int(k), int(n)
    if not 1 <= k <= n:
        raise ValueError(text)
    return k, n


def pytest_addoption(parser):
    parser.addoption("--part", type=_part, help="run part K of N of the collected tests, as K/N")
    parser.addoption("--ran-names", help="file for the names of the tests that run")


class _Ran:
    def __init__(self, path):
        self.path = Path(path)
        self.path.write_text("", encoding="utf-8")

    def pytest_runtest_logreport(self, report):
        if report.when == "teardown":
            # only a finished test counts; appended at once, so a run that dies halfway leaves the rest missing
            with self.path.open("a", encoding="utf-8") as out:
                out.write(report.nodeid + "\n")


def pytest_configure(config):
    if config.getoption("--ran-names"):
        config.pluginmanager.register(_Ran(config.getoption("--ran-names")))


def pytest_collection_modifyitems(config, items):
    part = config.getoption("--part")
    if not part:
        return
    k, n = part
    keep = set(sorted(item.nodeid for item in items)[k - 1::n])
    config.hook.pytest_deselected(items=[item for item in items if item.nodeid not in keep])
    items[:] = [item for item in items if item.nodeid in keep]


def _names(path):
    """The names in a file, or None where there is no file."""
    try:
        return Path(path).read_text(encoding="utf-8").split("\n")[:-1]
    except FileNotFoundError:
        return None


def _collected(path):
    """The names that a plain collection of pytest printed into a file, or None where there is no file. With -q it
    prints one name on each line, then an empty line."""
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return None
    return [name for name in text.partition("\n\n")[0].split("\n") if name]


def problems(folder, parts=PARTS):
    """What is wrong with the parts' reports, one line each; empty when every test ran once on every system."""
    found = []
    for system, count in parts.items():
        ran = collections.Counter()
        for k in range(1, count + 1):
            names = _names(Path(folder) / ("report-%s-%d" % (system, k)) / "ran.txt")
            if names is None:
                found.append("%s: part %d of %d did not run" % (system, k, count))
            else:
                ran.update(names)
        exists = _collected(Path(folder) / ("report-%s-1" % system) / "all-out.txt")
        if not exists:
            found.append("%s: no list of the tests that exist" % system)
            continue
        for what, names in (("did not run", set(exists) - set(ran)),
                            ("ran more than once", {name for name, times in ran.items() if times > 1}),
                            ("ran and is not in the list of tests", set(ran) - set(exists))):
            found += ["%s: %s: %s" % (system, what, name) for name in sorted(names)[:_SHOWN]]
            if len(names) > _SHOWN:
                found.append("%s: %s: %d more" % (system, what, len(names) - _SHOWN))
    return found


def sign_turns():
    """tools/signing/sign_turns.py, whose Tree ends a program with all that it started. Loaded only for run_here: as a
    plugin this file runs in a tree that may lack it."""
    folder = str(Path(__file__).resolve().parent / "signing")
    if folder not in sys.path:
        sys.path.append(folder)
    import sign_turns
    return sign_turns


def run_here(command, folder, env, reports, parts, limit):
    """Run `command`, a call of pytest, in `folder` in `parts` parts side by side, with a collection of its own beside
    them, each with its output in a file under `reports`. The cut is made by the folder's own copy of this file, the
    judging by this one. The collection is pytest's alone, so a fault in the folder's copy hides no test from the
    judge. Every part runs to its end, also when another is red.

    Returns ([(part, exit code, its non-blank lines)], what is wrong with the whole, the number of tests). TimeoutError
    when `limit` seconds pass first, KeyboardInterrupt on a stop from outside. At every end each part is ended with all
    that it started; what could not be seen gone is said."""
    st = sign_turns()
    first = Path(reports) / ("report-%s-1" % _HERE)
    jobs = {}  # name: (its options, the file for its output, the names it has finished)
    for k in range(1, parts + 1):
        report = first.with_name("report-%s-%d" % (_HERE, k))
        report.mkdir(parents=True)
        jobs["part %d of %d" % (k, parts)] = (
            ["-p", "tools.check_parts", "--part", "%d/%d" % (k, parts), "--ran-names", str(report / "ran.txt")],
            report / "out.txt", report / "ran.txt")
    listing = "the list of the tests"
    jobs[listing] = (["--collect-only"], first / "all-out.txt", None)

    running, codes, stays, late = {}, {}, [], []

    def end(name):
        try:
            left = running.pop(name).end()
        except OSError:  # one that cannot be looked at keeps no other back
            left = True
        if left:
            stays.append(name)

    with st.stops_noted() as came:
        try:
            for name, (options, out, _) in jobs.items():
                # the list is read from what it prints, so in one encoding; the tests keep the environment as it is
                its = dict(env, PYTHONIOENCODING="utf-8") if name == listing else env
                with out.open("wb") as output:  # a file, never a pipe: a full pipe would hold the part up
                    running[name] = st.Tree(command + options, cwd=folder, env=its,
                                            stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.STDOUT)
            looked = time.monotonic()
            until = looked + limit
            while running and not came:
                for name, tree in list(running.items()):
                    if tree.proc.poll() is not None:
                        codes[name] = tree.proc.returncode
                        end(name)  # at once: once it is collected, the system may give its number to another program
                if time.monotonic() >= until:
                    late = list(running)
                    break
                if time.monotonic() - looked >= st.SCAN_S:
                    for tree in running.values():
                        with contextlib.suppress(OSError, subprocess.SubprocessError):  # a missed look ends no run
                            tree.look()
                    looked = time.monotonic()
                time.sleep(_TICK_S)
        finally:
            for name in list(running):
                end(name)
            if stays:
                stays = ["programs of %s may still run: end them by hand" % ", ".join(stays)]
                print("warning: " + stays[0], file=sys.stderr)
    if came:
        raise KeyboardInterrupt(came[0])
    if late:
        raise TimeoutError("; ".join(
            ["%s (last finished: %s)" % (name, ((_names(jobs[name][2]) if jobs[name][2] else None) or ["none"])[-1])
             for name in late] + stays))
    ends = []
    for name, (_, out, _) in jobs.items():
        lines = [line.strip() for line in out.read_text(encoding="utf-8", errors="replace").splitlines() if line.strip()]
        ends.append((name, codes[name], lines))
    _, code, lines = ends.pop()
    found = ["%s (exit %d): %s" % (listing, code, " | ".join(lines[-3:]))] if code else []
    return ends, found + problems(reports, {_HERE: parts}) + stays, len(_collected(jobs[listing][1]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Hold the tests that ran against the tests that exist.")
    parser.add_argument("folder", help="the folder with one report folder per part")
    parser.add_argument("--only", choices=list(PARTS), help="ask for this system alone")
    asked = parser.parse_args(argv)
    folder, parts = asked.folder, {asked.only: PARTS[asked.only]} if asked.only else PARTS
    found = problems(folder, parts)
    for line in found:
        # GitHub shows an ::error line on the run's page
        print("::error::" + line.replace("%", "%25"))
    if found:
        return 1
    for system, count in parts.items():
        total = len(_collected(Path(folder) / ("report-%s-1" % system) / "all-out.txt"))
        print("%s: %d tests, each ran once, in %d parts" % (system, total, count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
