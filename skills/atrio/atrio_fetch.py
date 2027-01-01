"""Brings the newest ATRIO release onto this machine, in two steps with the CEO's yes between them (docs/consults/T-38.md).

    atrio_fetch.py look                  names the newest release and what is new in it; changes nothing
    atrio_fetch.py get <tag> <commit>    installs exactly that release; `look` prints both values. An older tag goes back

`look` loads the list of the release tags and the text of the newest note, and no program of that release. `get` clones
that one tag into a temporary folder, and the release's own install.py does the rest. The old release stays beside it.

How it is known to be ours: the address stands in the program and nothing may turn it into another; what is installed
is the commit whose note was read; the installer holds the tag against the release's own version.

Limits:
- Whoever can push a tag to that address reaches each machine whose CEO says yes, as at a first install by hand.
- Ended while the installer remakes the links, a skill can be missing. `get` again finishes it; is /atrio itself gone,
  the lines for a first install in docs/adopting.md do.
- Ended while the installer copies the release, a folder `<tag>.partial` stays in `atrio-releases`. The installer names it
  and stops until it is removed by hand.

Exit 0 done, or a newer release is there; 1 stopped; 2 a wrong command line; 3 nothing to fetch here; 4 the releases
could not be reached. Standard library only.
"""
import argparse
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(os.path.abspath(__file__))))
import atrio_adopt as ad  # noqa: E402

DONE, STOPPED, NOTHING, NOT_REACHED = 0, 1, 3, 4
TAG = re.compile(r"v([0-9]{1,6})\.([0-9]{1,6})(?:\.([0-9]{1,6}))?")
COMMIT = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")
NOTE = "skills/atrio/RELEASE.md"
RELEASES = "atrio-releases"  # the installer's folder in the config folder
BY_HAND = "docs/adopting.md in ATRIO's repository"
LIST_TIMEOUT, CLONE_TIMEOUT, INSTALL_TIMEOUT = 30, 300, 300


class Stop(Exception):
    """(the exit code, the sentence)"""


def number(tag):
    """v2.10 as (2, 10, 0), or None for a name that is no release."""
    found = TAG.fullmatch(tag)
    return tuple(int(part or 0) for part in found.groups()) if found else None


def plain(text):
    """The text without the signs that steer a terminal: it comes from outside and is printed."""
    return "".join(c if c in "\n\t" or c.isprintable() else "?" for c in text.replace("\r\n", "\n"))


def git(args, url, limit, cwd=None):
    """What git prints. It never waits for a person: no prompt, no sign-in window, a time limit. The output goes into
    a file, because a helper of git's that outlives the limit would hold a pipe open."""
    env = {k: v for k, v in os.environ.items() if k.upper() != "GIT_SSL_NO_VERIFY"}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_ASKPASS="", GCM_INTERACTIVE="never")
    quiet = ["-c", "credential.helper=", "-c", "http.%s.sslVerify=true" % url, "-c", "http.lowSpeedLimit=1",
             "-c", "http.lowSpeedTime=%d" % limit]
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        try:
            done = ad._paths().run_git(quiet + args, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                       timeout=limit)
        except subprocess.TimeoutExpired:
            raise Stop(NOT_REACHED, "no answer within %d seconds" % limit) from None
        except OSError as fault:
            raise Stop(NOT_REACHED, "git could not be run (%s)" % fault) from None
        err.seek(0)
        said = [line for line in err.read().decode("utf-8", "replace").splitlines() if line.strip()]
        if done.returncode != 0:
            raise Stop(NOT_REACHED, "git says: %s" % plain(said[-1] if said else "exit %d" % done.returncode))
        out.seek(0)
        return out.read().decode("utf-8", "replace")


def releases(url):
    """{tag: commit} of the numbered releases at `url`, which git's own settings must leave as it is."""
    real = git(["ls-remote", "--get-url", url], url, LIST_TIMEOUT).strip()
    if real != url:
        raise Stop(STOPPED, "an `insteadOf` entry in git's settings on this machine turns ATRIO's address %s into another "
                            "one, so what comes from there is not known to be ATRIO. Take that entry out, or bring "
                            "the release by a clone (%s)" % (url, BY_HAND))  # its value may hold a password
    found = {}
    for line in git(["ls-remote", "--tags", url], url, LIST_TIMEOUT).splitlines():
        commit, _, name = line.partition("\trefs/tags/")
        tag, peeled = name.removesuffix("^{}"), name.endswith("^{}")
        if number(tag) and COMMIT.fullmatch(commit) and (peeled or tag not in found):
            found[tag] = commit  # of an annotated tag the line with ^{} names the commit
    return found


def _writable(function, path, _fault):
    os.chmod(path, stat.S_IWRITE)  # git's own files are read-only, and Windows then refuses to remove them
    function(path)


class Folder:
    """A temporary folder that is gone afterwards, whatever happened."""

    def __enter__(self):
        self.path = tempfile.mkdtemp(prefix="atrio-fetch-")
        return self.path

    def __exit__(self, *_fault):
        try:
            shutil.rmtree(self.path, onexc=_writable)
        except OSError:
            print("The temporary folder %s could not be removed; it can go." % self.path)


def moved(tag, was, now):
    return Stop(STOPPED, "the release %s moved: it was %s and is %s now. `look` shows what stands there now: read its note "
                         "again before you take it" % (tag, was, now))


def clone(url, tag, commit, to, *how):
    """The one tag at `url` in the folder `to`, which must hold exactly `commit`."""
    git(["clone", "-q", "--template=", "--depth", "1", "--single-branch", "--branch", tag, *how, url, to], url,
        CLONE_TIMEOUT)
    came = git(["rev-parse", "refs/tags/%s^{commit}" % tag], url, LIST_TIMEOUT, to).strip()
    if came != commit:
        raise moved(tag, commit, came)


def news(text, tag, here):
    """The sections of the note of `tag` for what is newer than the release `here`."""
    said = re.search(r"^version:[ \t]*(\S+)", text, re.M)
    if not said or said.group(1) != tag[1:]:
        raise Stop(STOPPED, "the release %s and its own note disagree: the note says version %s" % (
            tag, said.group(1) if said else "nothing"))
    kept = []
    for part in re.split(r"^(?=## )", text, flags=re.M)[1:]:
        named = re.search(r"(?<![\d.])\d+\.\d+(?:\.\d+)?(?![\d.]*\d)", part.partition("\n")[0])
        of = number("v" + named.group()) if named else None
        if of and of <= number(here):
            break
        kept.append(part.strip())
    return "\n\n".join(kept) or "Its note has no section for it."


def up(path, steps):
    for _ in range(steps):
        path = os.path.dirname(path)
    return path


def as_installed(cfg):
    """The config folder by the name its links were made with: the installer knows its own links by their text alone."""
    try:
        links = [os.path.join(cfg, "skills", name) for name in sorted(os.listdir(os.path.join(cfg, "skills")))]
    except OSError:
        return cfg
    for link in links:
        try:
            named = up(os.readlink(link).removeprefix("\\\\?\\"), 4)  # <config>/atrio-releases/<tag>/skills/<name>
            if os.path.samefile(named, cfg):
                return named
        except OSError:
            continue  # no link, or one that leads nowhere
    return cfg


def installed(skill):
    """(the config folder, the tag and the commit that this machine runs, the program in its own release folder)."""
    how, commit = ad.origin(skill)
    if how.startswith("plugin"):
        raise Stop(NOTHING, "ATRIO runs here as a plugin, and the plugin's own update renews it")
    if how.startswith("checkout"):
        raise Stop(NOTHING, "ATRIO runs here from a checkout of its repository, %s: a git pull there renews it" %
                   os.path.dirname(os.path.dirname(skill)))
    cfg = as_installed(up(skill, 4))
    program = os.path.join(cfg, RELEASES, os.path.basename(up(skill, 2)), "skills", "atrio", "atrio_fetch.py")
    runs = os.path.realpath(os.path.join(cfg, "skills", "atrio"))  # another release, after a `get` back or broken off
    if up(runs, 3) == up(skill, 3):
        how, commit = ad.origin(runs)
    tag = how.removeprefix("release ")
    # Held here, where both are final: from a marker that is damaged nothing is taken over.
    if not number(tag) or not COMMIT.fullmatch(str(commit)) or os.path.basename(up(skill, 3)) != RELEASES:
        raise Stop(NOTHING, "it is not known how ATRIO came onto this machine, so nothing is fetched. Install it from a "
                            "clone, as at a first install (%s)" % BY_HAND)
    return cfg, tag, commit, program


def to_type(what, program, *words):
    """The line to type, with what it is for. It names the program in its own release folder: the skills link may lead to
    a release without it. With open slashes, because Git Bash swallows a backslash."""
    words = [word.replace(os.sep, "/") for word in (sys.executable, "-I", program, *words)]
    line = " ".join('"%s"' % word if " " in word else word for word in words)
    return "%s%s:\n  %s" % (what, " (in PowerShell with `& ` before it)" if line.startswith('"') and os.name == "nt" else "",
                            line)


def look(url, here, program):
    found = releases(url)
    if not found:
        raise Stop(STOPPED, "there is no numbered release at %s" % url)
    tag = max(found, key=number)
    if number(tag) <= number(here):
        raise Stop(NOTHING, "this machine has ATRIO %s, %s" % (here[1:], "the newest release" if tag == here else
                                                              "and the newest release is %s" % tag[1:]))
    with Folder() as folder:
        to = os.path.join(folder, "note")
        clone(url, tag, found[tag], to, "--bare", "--filter=blob:none")
        text = git(["show", "%s:%s" % (found[tag], NOTE)], url, LIST_TIMEOUT, to)
        fresh = news(plain(text), tag, here)
    print("ATRIO %s is out; this machine has %s. Nothing has changed here.\n\n%s\n" % (tag[1:], here[1:], fresh))
    print(to_type("To install exactly this release", program, "get", tag, found[tag]))


def leads_there(cfg, tag):
    """Does each skill of the release stand in the config folder, as a link into that release?"""
    skills = os.path.join(cfg, RELEASES, tag, "skills")
    try:
        names = [n for n in os.listdir(skills) if os.path.isfile(os.path.join(skills, n, "SKILL.md"))]
        return bool(names) and all(os.path.samefile(os.path.join(cfg, "skills", n), os.path.join(skills, n))
                                   for n in names)
    except OSError:
        return False


def get(url, cfg, here, old, program, tag, commit):
    if not number(tag) or not COMMIT.fullmatch(commit):
        raise Stop(STOPPED, "`get` takes a release such as v2.10 and its full commit, as `look` prints them")
    now = releases(url).get(tag)
    if now != commit:
        raise moved(tag, commit, now) if now else Stop(STOPPED, "there is no release %s at %s; `look` names the newest" % (
            tag, url))
    with Folder() as folder:
        to = os.path.join(folder, "atrio")
        clone(url, tag, commit, to)
        try:
            done = subprocess.run([sys.executable, "-I", os.path.join(to, "install.py"), "--release", tag,
                                   "--config-dir", cfg], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, timeout=INSTALL_TIMEOUT)
            said, code = plain(done.stdout.decode("utf-8", "replace")).rstrip(), done.returncode
        except subprocess.TimeoutExpired:
            said, code = "It did not end within %d seconds." % INSTALL_TIMEOUT, None
    if code != 0 or not leads_there(cfg, tag):
        print(said)
        raise Stop(STOPPED, "the installer of %s did not finish; its own words stand above. Clear what they name first; "
                            "then the same command goes on from there" % tag)
    print("ATRIO %s is installed%s. Close this window, open a new one and type /atrio there.\n"
          "Your projects keep their own rules and programs until you run /atrio in them. Only the gauge is new in all of "
          "them at once.\nA project set up before 2.10 reads its rules from this machine: see the release note." % (
              tag[1:], "; %s stays beside it" % here[1:] if tag != here else ""))
    if tag != here:
        print(to_type("To go back", program, "get", here, old))


def main(argv=None, *, url=ad.UPSTREAM, skill=ad.HERE):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    steps = parser.add_subparsers(dest="step", required=True)
    steps.add_parser("look", help="names the newest release and what is new in it")
    step = steps.add_parser("get", help="installs exactly that release")
    step.add_argument("tag")
    step.add_argument("commit")
    a = parser.parse_args(argv)
    here = None
    try:
        cfg, here, old, program = installed(os.path.realpath(skill))
        if a.step == "look":
            look(url, here, program)
        else:
            get(url, cfg, here, old, program, a.tag, a.commit)
    except Stop as stop:
        code, why = stop.args
        if code == NOT_REACHED:
            why = "The releases of ATRIO could not be reached, so %s stays as it is: %s" % (here[1:], why)
        print("%s%s." % (why[0].upper(), why[1:].rstrip(".")))
        return code
    return DONE


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
