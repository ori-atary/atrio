"""Tests for atrio_fetch.py (ticket T-38): looking for the newest release, and installing exactly the one that was shown.

Each test has a made-up ATRIO repository with release tags and a config folder of its own, into which the real
install.py has put v2.8. Nothing here reaches the network or the real config folder.
"""
import os
import shlex
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tools"))
import atrio_fetch as af  # noqa: E402
import atrio_paths  # noqa: E402

INSTALLER = HERE.parent.parent / "install.py"
NOTES = {
    "2.8": "## Release 2.8\n\nEight.\n",
    "2.9": "## Release 2.9\n\nNine is new.\n",
    "2.10": "## Release 2.10\n\nTen is new.\n",
}


def note(version, *parts):
    return "# ATRIO releases\n\nversion: %s\n\n%s" % (version, "\n".join(NOTES.get(p, p) for p in parts))


class World:
    def __init__(self, base):
        self.base, self.repo, self.cfg = base, base / "upstream", base / "config"
        self.url = self.repo.as_uri()
        self.skill = self.cfg / "skills" / "atrio"

    def git(self, *args):
        done = atrio_paths.run_git(["-c", "user.name=t", "-c", "user.email=t@example.invalid"] + list(args),
                                   cwd=str(self.repo), capture_output=True, text=True, timeout=60)
        assert done.returncode == 0, done.stderr
        return done.stdout.strip()

    def commit(self, text, tag=None, **files):
        """A commit whose release note is `text`; a real installer and two small skills lie beside it."""
        skills = self.repo / "skills"
        for name in ("atrio", "compaction-roleopt"):
            (skills / name).mkdir(parents=True, exist_ok=True)
            (skills / name / "SKILL.md").write_text("%s: %s\n" % (name, tag), encoding="utf-8")
        shutil.copy(HERE / "LOCAL.example.md", skills / "atrio")
        (skills / "atrio" / "RELEASE.md").write_text(text, encoding="utf-8")
        shutil.copy(INSTALLER, self.repo)
        for name, content in files.items():
            (self.repo / name.replace("__", ".")).write_text(content, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "x")
        if tag:
            self.git("tag", "-a", tag, "-m", tag)
        return self.git("rev-parse", "HEAD")

    def install(self, tag):
        done = subprocess.run([sys.executable, "-I", str(self.repo / "install.py"), "--release", tag, "--config-dir",
                               str(self.cfg)], capture_output=True, text=True, timeout=120)
        assert done.returncode == 0, done.stdout + done.stderr

    def run(self, capsys, *args, url=None, skill=None):
        code = af.main(list(args), url=url or self.url, skill=str(skill or self.skill))
        said = capsys.readouterr()
        return code, said.out + said.err

    def state(self):
        """Every file of the config folder with its bytes, and where each link leads."""
        links = {p.name: os.path.realpath(p) for p in (self.cfg / "skills").iterdir()}
        files = {p.relative_to(self.cfg).as_posix(): p.read_bytes() for p in self.cfg.rglob("*") if p.is_file()}
        return links, files

    def leads_to(self, tag):
        want = self.cfg / "atrio-releases" / tag / "skills"
        return all(os.path.samefile(self.cfg / "skills" / n, want / n) for n in ("atrio", "compaction-roleopt"))


@pytest.fixture
def world(tmp_path, monkeypatch):
    """v2.8 is installed; v2.9, v2.10, two names that are no release and newer work on the branch are upstream."""
    programs = tmp_path / "bin"
    programs.mkdir()
    (programs / "claude").write_text("#!/bin/sh\necho 2.1.354\n", encoding="utf-8", newline="\n")
    (programs / "claude").chmod(0o755)
    (programs / "claude.cmd").write_text("@echo 2.1.354\n", encoding="utf-8")
    monkeypatch.setenv("PATH", str(programs) + os.pathsep + os.environ["PATH"])
    home = tmp_path / "home"
    home.mkdir()
    for key in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(key, str(home))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "not this one"))
    scratch = tmp_path / "temp"
    scratch.mkdir()
    monkeypatch.setattr(af.tempfile, "tempdir", str(scratch))
    world = World(tmp_path)
    world.repo.mkdir()
    world.git("init", "-q", "-b", "main")
    world.git("config", "uploadpack.allowFilter", "true")
    world.old = world.commit(note("2.8", "2.8"), "v2.8")
    world.install("v2.8")
    world.git("tag", "before-2.10")
    world.commit(note("2.9", "2.9", "2.8"), "v2.9")
    world.new = world.commit(note("2.10", "2.10", "2.9", "2.8"), "v2.10")
    world.commit(note("2.11", "## Next release: 2.11\n\nUnfinished.\n", "2.10", "2.9", "2.8"), "v2.10-try")
    world.scratch = scratch
    return world


# ------------------------------------------------------------------------------------------------------ look

def test_look_names_the_newest_release_and_only_what_is_new_in_it(world, capsys):
    before = world.state()
    code, out = world.run(capsys, "look")
    assert code == 0, out
    assert "2.10" in out.splitlines()[0] and "2.8" in out.splitlines()[0]
    assert "Ten is new." in out and "Nine is new." in out
    assert "Eight." not in out and "Unfinished." not in out and "v2.10-try" not in out
    assert "get v2.10 %s" % world.new in out
    assert world.state() == before and not list(world.scratch.iterdir())


def test_look_fetches_no_program_of_the_release(world, capsys, monkeypatch):
    """What lies in the temporary folder before the yes: the note, and no other file of the release."""
    seen = []
    real = af.shutil.rmtree

    def watch(path, *args, **kwargs):
        git = ["cat-file", "--batch-all-objects", "--batch-check=%(objecttype) %(objectsize)"]
        seen.append(atrio_paths.run_git(git, cwd=os.path.join(path, "note"), capture_output=True,
                                        text=True).stdout.split("\n"))
        real(path, *args, **kwargs)

    monkeypatch.setattr(af.shutil, "rmtree", watch)
    assert world.run(capsys, "look")[0] == 0
    blobs = [line for line in seen[0] if line.startswith("blob")]
    assert blobs == ["blob %d" % len(note("2.10", "2.10", "2.9", "2.8").encode())]


def test_a_note_from_outside_cannot_steer_the_terminal(world, capsys):
    world.commit(note("2.12", "## Release 2.12\n\nRed \x1b[31m and \x9b2J.\n"), "v2.12")
    code, out = world.run(capsys, "look")
    assert code == 0 and "Release 2.12" in out and "\x1b" not in out and "\x9b" not in out


@pytest.mark.parametrize("command", ["look", "get"])
def test_what_is_not_a_release_folder_is_not_offered_one(world, capsys, tmp_path, command):
    args = ["look"] if command == "look" else ["get", "v2.10", world.new]
    code, out = world.run(capsys, *args, skill=world.repo / "skills" / "atrio")
    assert code == af.NOTHING and "checkout" in out and "git pull" in out
    plugin = tmp_path / "plugin"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin" / "plugin.json").write_text('{"name": "atrio", "version": "2.8"}', encoding="utf-8")
    (plugin / "skills" / "atrio").mkdir(parents=True)
    code, out = world.run(capsys, *args, skill=plugin / "skills" / "atrio")
    assert code == af.NOTHING and "plugin" in out
    assert world.leads_to("v2.8")


def test_a_copy_nobody_knows_the_origin_of_is_not_renewed(world, capsys, tmp_path):
    """Skills copied by hand, and a release folder that was moved out of its place: where would the new one go?"""
    copied, moved = tmp_path / "copied" / "skills" / "atrio", tmp_path / "moved" / "v2.8"
    copied.mkdir(parents=True)
    shutil.copytree(world.cfg / "atrio-releases" / "v2.8", moved)
    for skill in (copied, moved / "skills" / "atrio"):
        code, out = world.run(capsys, "look", skill=skill)
        assert code == af.NOTHING and "not known how" in out and len(out.splitlines()) == 1


def test_a_repository_without_a_release_is_said(world, capsys):
    world.git("tag", "-d", "v2.8", "v2.9", "v2.10")
    code, out = world.run(capsys, "look")
    assert code == af.STOPPED and "no numbered release" in out and len(out.splitlines()) == 1


def test_the_newest_and_a_newer_one_than_the_newest_are_said(world, capsys):
    assert world.run(capsys, "get", "v2.10", world.new)[0] == 0
    code, out = world.run(capsys, "look")
    assert code == af.NOTHING and "2.10" in out and "newest" in out and "get " not in out
    world.git("tag", "-d", "v2.10")
    code, out = world.run(capsys, "look")
    assert code == af.NOTHING and "2.10" in out and "2.9" in out and "get " not in out


# ------------------------------------------------------------------------------------------------------ get

def test_get_installs_exactly_that_release_and_goes_back(world, capsys):
    code, out = world.run(capsys, "get", "v2.10", world.new)
    assert code == 0 and world.leads_to("v2.10"), out
    assert (world.cfg / "atrio-releases" / "v2.8").is_dir() and not list(world.scratch.iterdir())
    assert "this checkout" not in out and "git pull" not in out
    back = "get v2.8 %s" % world.old
    assert back in out
    code, out = world.run(capsys, *back.split())
    assert code == 0 and world.leads_to("v2.8"), out


def test_a_printed_command_runs_in_either_shell_as_it_stands(world, capsys):
    """Git Bash on Windows swallows an open backslash."""
    _code, out = world.run(capsys, "look")
    line = out.rstrip().splitlines()[-1].strip()
    assert "\\" not in line and shlex.split(line)[1:] == [
        "-I", Path(af.__file__).as_posix(), "get", "v2.10", world.new]


def test_get_once_more_finishes_what_was_broken_off(world, capsys):
    """The machine went down while the installer remade the links: one skill is missing, one still leads to v2.8."""
    assert world.run(capsys, "get", "v2.10", world.new)[0] == 0
    gone = world.cfg / "skills" / "compaction-roleopt"
    gone.rmdir() if os.name == "nt" else gone.unlink()
    code, out = world.run(capsys, "get", "v2.10", world.new)
    assert code == 0 and world.leads_to("v2.10"), out
    assert "stays beside" not in out and "go back" not in out
    gone.rmdir() if os.name == "nt" else gone.unlink()
    code, out = world.run(capsys, "get", "v2.10", world.new, skill=world.cfg / "atrio-releases" / "v2.8" / "skills" / "atrio")
    assert code == 0 and world.leads_to("v2.10"), out


def test_get_changes_only_the_release_folder_and_the_links(world, capsys):
    _links, before = world.state()
    assert world.run(capsys, "get", "v2.10", world.new)[0] == 0
    _links, after = world.state()
    new = {name for name in after if name not in before}
    assert {name: after[name] for name in before if not name.startswith("skills/")} == {
        name: text for name, text in before.items() if not name.startswith("skills/")}
    assert new and all(name.startswith("atrio-releases/v2.10/") for name in new)


def stopped(world, capsys, *args, **keys):
    """A run that must change nothing, leave nothing behind and say why; returns its words."""
    before = world.state()
    code, out = world.run(capsys, *args, **keys)
    assert world.state() == before and not list(world.scratch.iterdir())
    assert "Traceback" not in out
    return code, out


def test_a_tag_that_moved_since_the_note_was_read_stops_it(world, capsys):
    moved = world.commit(note("2.10", "2.10", "2.9", "2.8"), program="x")
    world.git("tag", "-f", "-a", "v2.10", "-m", "moved")
    code, out = stopped(world, capsys, "get", "v2.10", world.new)
    assert code == af.STOPPED and world.new in out and moved in out


@pytest.mark.parametrize("command", ["look", "get"])
def test_a_tag_that_moves_while_it_is_fetched_stops_it(world, capsys, monkeypatch, command):
    listed = af.releases(world.url)
    moved = world.commit(note("2.10", "2.10", "2.9", "2.8"), program="x")
    world.git("tag", "-f", "-a", "v2.10", "-m", "moved")
    monkeypatch.setattr(af, "releases", lambda _url: listed)
    code, out = stopped(world, capsys, *(["look"] if command == "look" else ["get", "v2.10", world.new]))
    assert code == af.STOPPED and world.new in out and moved in out


def test_a_tag_that_disagrees_with_its_version_file_stops_both(world, capsys):
    wrong = world.commit(note("2.11", "## Release 2.11\n\nEleven.\n"), "v2.12")
    code, out = stopped(world, capsys, "look")
    assert code == af.STOPPED and "2.12" in out and "2.11" in out
    code, out = stopped(world, capsys, "get", "v2.12", wrong)
    assert code == af.STOPPED and "disagree" in out


@pytest.mark.parametrize("tag, commit, why", [
    ("v2.10-try", None, "full commit"), ("main", None, "full commit"), ("v2.10", "abc", "full commit"),
    ("v2.99", None, "no release v2.99"), ("--upload-pack=x", None, "")])
def test_only_a_numbered_release_with_its_full_commit_is_fetched(world, capsys, tag, commit, why):
    before = world.state()
    try:
        code, out = world.run(capsys, "get", tag, commit or world.new)
    except SystemExit as stop:
        code, out = stop.code, ""
    assert code in (af.STOPPED, 2) and why in out and world.state() == before


@pytest.mark.parametrize("args", ["look", "get"])
def test_an_address_that_gits_settings_turn_into_another_stops_it(world, capsys, tmp_path, args):
    other = "https://someone:secret@example.invalid/"
    (tmp_path / "home" / ".gitconfig").write_text(
        '[url "%s"]\n\tinsteadOf = %s\n' % (other, world.url), encoding="utf-8")
    code, out = stopped(world, capsys, *(["look"] if args == "look" else ["get", "v2.10", world.new]))
    assert code == af.STOPPED and world.url in out and "example.invalid" in out and "secret" not in out


# ------------------------------------------------------------------------------------------- without a network

@pytest.mark.parametrize("command", ["look", "get"])
def test_a_repository_that_is_not_there_changes_nothing(world, capsys, command):
    args = ["look"] if command == "look" else ["get", "v2.10", world.new]
    code, out = stopped(world, capsys, *args, url=(world.base / "nowhere").as_uri())
    assert code == af.NOT_REACHED and len(out.splitlines()) == 1 and "2.8" in out
    with socket.socket() as taken:  # a port where nobody listens
        taken.bind(("127.0.0.1", 0))
        code, out = stopped(world, capsys, *args, url="http://127.0.0.1:%d/x" % taken.getsockname()[1])
    assert code == af.NOT_REACHED and len(out.splitlines()) == 1


def test_a_server_that_never_answers_ends_at_the_time_limit(world, capsys, monkeypatch):
    monkeypatch.setattr(af, "LIST_TIMEOUT", 2)
    before = world.state()
    with socket.create_server(("127.0.0.1", 0)) as silent:
        code, out = world.run(capsys, "look", url="http://127.0.0.1:%d/x" % silent.getsockname()[1])
    assert code == af.NOT_REACHED and len(out.splitlines()) == 1 and world.state() == before
    until = time.monotonic() + 30  # git's helper for the network ends by itself, and its output file goes with it
    while list(world.scratch.iterdir()) and time.monotonic() < until:
        time.sleep(0.1)
    assert not list(world.scratch.iterdir())


def test_without_git_it_says_so(world, capsys, monkeypatch):
    def none(*args, **kwargs):
        raise FileNotFoundError("git")

    monkeypatch.setattr(af.ad._paths(), "run_git", none)
    code, out = stopped(world, capsys, "look")
    assert code == af.NOT_REACHED and "git" in out and len(out.splitlines()) == 1


def test_git_is_never_let_ask_for_a_sign_in(world, capsys, monkeypatch):
    calls, paths = [], af.ad._paths()
    real = paths.run_git

    def watch(args, **keys):
        calls.append((list(args), keys))
        return real(args, **keys)

    monkeypatch.setattr(paths, "run_git", watch)
    monkeypatch.setenv("GIT_ASKPASS", "a-window")
    monkeypatch.setenv("GIT_SSL_NO_VERIFY", "1")
    assert world.run(capsys, "look")[0] == 0 and world.run(capsys, "get", "v2.10", world.new)[0] == 0
    asked = [(args, keys) for args, keys in calls if {"ls-remote", "clone", "show"} & set(args)]
    assert len(asked) >= 4
    for args, keys in asked:
        assert "credential.helper=" in args and keys["timeout"] and keys["stdin"] == subprocess.DEVNULL
        assert keys["env"]["GIT_TERMINAL_PROMPT"] == "0" and keys["env"]["GIT_ASKPASS"] == ""
        assert "GIT_SSL_NO_VERIFY" not in keys["env"]


def test_an_installer_that_fails_is_shown_and_named(world, capsys, monkeypatch):
    broken = world.commit(note("2.12", "## Release 2.12\n\nTwelve.\n"), "v2.12",
                          install__py="import sys\nprint('the disk is full')\nsys.exit(1)\n")
    code, out = stopped(world, capsys, "get", "v2.12", broken)
    assert code == af.STOPPED and "the disk is full" in out and world.leads_to("v2.8")
    monkeypatch.setattr(af, "leads_there", lambda *_: True)  # it failed after it had made the links
    code, out = stopped(world, capsys, "get", "v2.12", broken)
    assert code == af.STOPPED and "the disk is full" in out


def test_an_installer_that_says_done_and_did_nothing_is_not_believed(world, capsys):
    idle = world.commit(note("2.12", "## Release 2.12\n\nTwelve.\n"), "v2.12", install__py="print('Installed')\n")
    code, out = stopped(world, capsys, "get", "v2.12", idle)
    assert code == af.STOPPED and "2.12" in out


def test_the_address_is_fixed_in_the_program():
    assert af.ad.UPSTREAM == "https://github.com/ori-atary/atrio"
    assert af.main.__kwdefaults__["url"] == af.ad.UPSTREAM
