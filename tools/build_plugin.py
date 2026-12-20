#!/usr/bin/env python3
"""Build the plugins, one per harness, from this repository's own sources, or check their sources.

    <python> tools/build_plugin.py [--out DIR] [--zip]   build every plugin into DIR/<harness>/ (default
                                                          dist/plugins, which git ignores); --zip also writes
                                                          DIR/atrio-<harness>-plugin-<version>.zip beside each
    <python> tools/build_plugin.py --check                change nothing in the repository: exit 1 when a tracked
                                                          plugin source is wrong, or when a plugin built into a
                                                          temporary folder breaks one of the directory's file limits

What is tracked, per harness, in plugins/<harness>/: the manifest, the README (the listing's description), LICENSE
and NOTICE (copies of the repository's own, held equal by the check), and, for Claude Code, the icon. Nothing else:
the skills are never tracked there. `skills/` stays the one place the skills are edited.

What a build adds, in DIR/<harness>/: a copy of skills/ (every file but caches), and the manifest's "version" set
from the `version:` line of skills/atrio/RELEASE.md, so the version a listing shows equals the release tag. A build
starts from an empty DIR/<harness>/.

The harnesses (HARNESSES): Claude Code, `plugins/claude-code/` with `.claude-plugin/plugin.json`, for Claude Code's
plugin directory; Codex, `plugins/codex/` with `plugin.json` at its root (OpenAI's portable form), experimental:
packaging only.

The limits checked are the plugin directory's (its pre-submission checklist): at most 512 files, no file over 256 KiB
(images included), no symbolic link, no `bin/` folder, no `CLAUDE.md` (a plugin's CLAUDE.md is not loaded).

Files are compared with CRLF folded to LF, so a Windows checkout and a Unix checkout of one file agree. Standard
library only. The release step that runs this is in docs/releases.md.
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join("plugins", "claude-code")
MANIFEST = os.path.join(".claude-plugin", "plugin.json")
# One plugin per harness: (its tracked source folder, its manifest inside it).
HARNESSES = ((PLUGIN, MANIFEST), (os.path.join("plugins", "codex"), "plugin.json"))
OUT = os.path.join("dist", "plugins")
RELEASE = os.path.join("skills", "atrio", "RELEASE.md")
COPIED_FILES = ("LICENSE", "NOTICE")
SKIP_NAMES = {"__pycache__", ".pytest_cache", ".DS_Store", "Thumbs.db", "desktop.ini"}
MAX_FILES = 512
MAX_BYTES = 256 * 1024


def folded(path):
    with open(path, "rb") as handle:
        return handle.read().replace(b"\r\n", b"\n")


def harness_name(plugin_rel):
    return os.path.basename(os.path.normpath(plugin_rel))


def release_version(repo=REPO):
    with open(os.path.join(repo, RELEASE), encoding="utf-8") as handle:
        found = re.search(r"^version:[ \t]*(\S+)", handle.read(), re.M)
    if not found:
        raise ValueError("%s has no `version:` line" % RELEASE)
    return found.group(1)


def _walk(root):
    """{relative path with /: absolute path} for every file under root, caches left out."""
    found = {}
    for here, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES)
        for name in sorted(files):
            if name in SKIP_NAMES or name.endswith(".pyc"):
                continue
            path = os.path.join(here, name)
            found[os.path.relpath(path, root).replace(os.sep, "/")] = path
    return found


def source_problems(repo=REPO):
    """What is wrong in the tracked plugin sources: a missing manifest, a version that is not the release's, a
    LICENSE or NOTICE that differs from the repository's, or a generated folder (skills/) kept in the source."""
    problems = []
    version = release_version(repo)
    for plugin_rel, manifest in HARNESSES:
        shown = plugin_rel.replace(os.sep, "/")
        path = os.path.join(repo, plugin_rel, manifest)
        try:
            with open(path, encoding="utf-8") as handle:
                data = json.load(handle)
        except (OSError, ValueError) as e:
            problems.append("%s: no readable manifest %s (%s)" % (shown, manifest.replace(os.sep, "/"), e))
            continue
        if data.get("version") != version:
            problems.append("%s: the manifest's version %s is not the release's %s (skills/atrio/RELEASE.md)"
                            % (shown, data.get("version"), version))
        for name in COPIED_FILES:
            copy = os.path.join(repo, plugin_rel, name)
            if not os.path.isfile(copy) or folded(copy) != folded(os.path.join(repo, name)):
                problems.append("%s/%s differs from the repository's %s: copy it over" % (shown, name, name))
        if os.path.exists(os.path.join(repo, plugin_rel, "skills")):
            problems.append("%s/skills: the skills are built, never kept in the source (tools/build_plugin.py)" % shown)
    return problems


def manifest_text(repo, plugin_rel, manifest):
    """The manifest a build writes: the tracked one, with "version" set from RELEASE.md."""
    with open(os.path.join(repo, plugin_rel, manifest), encoding="utf-8") as handle:
        data = json.load(handle)
    data["version"] = release_version(repo)
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def out_problem(repo, out):
    """Why out may not be built into, or None. Inside the repository only dist/ is allowed: a build removes
    out/<harness> first, so any other folder in the repository would lose tracked files."""
    def within(base, path):
        try:
            return os.path.commonpath([base, path]) == base
        except ValueError:  # another drive
            return False
    def norm(path):
        return os.path.normcase(os.path.realpath(path))
    out_n = norm(out)
    if within(norm(repo), out_n) and not within(norm(os.path.join(repo, "dist")), out_n):
        return ("%s is inside the repository and not under dist/: a build removes its output folders, "
                "so it would delete tracked files" % out)
    return None


def build(repo=REPO, out=None, zip_it=False, say=print):
    """Build every plugin into out/<harness>/ (out defaults to dist/plugins). Returns {harness: built folder}."""
    out = os.path.abspath(out or os.path.join(repo, OUT))
    refused = out_problem(repo, out)
    if refused:
        raise ValueError(refused)
    built = {}
    version = release_version(repo)
    for plugin_rel, manifest in HARNESSES:
        name = harness_name(plugin_rel)
        target = os.path.join(out, name)
        shutil.rmtree(target, ignore_errors=True)
        for rel, src in _walk(os.path.join(repo, plugin_rel)).items():
            _copy(src, os.path.join(target, *rel.split("/")))
        for rel, src in _walk(os.path.join(repo, "skills")).items():
            _copy(src, os.path.join(target, "skills", *rel.split("/")))
        with open(os.path.join(target, manifest), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(manifest_text(repo, plugin_rel, manifest))
        built[name] = target
        say("built    %s (%d files)" % (target, len(_walk(target))))
        if zip_it:
            archive = os.path.join(out, "atrio-%s-plugin-%s.zip" % (name, version))
            with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as handle:
                for rel, path in _walk(target).items():
                    handle.write(path, rel)
            say("zipped   %s" % archive)
    return built


def _copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def limit_problems(folder):
    """What in a built plugin folder breaks one of the directory's file limits."""
    problems, count = [], 0
    for here, dirs, files in os.walk(folder):
        rel_here = os.path.relpath(here, folder).replace(os.sep, "/")
        for d in dirs:
            if d == "bin":
                problems.append("%s/bin: a plugin with a bin/ folder is refused by claude.ai and Cowork" % rel_here)
            if os.path.islink(os.path.join(here, d)):
                problems.append("%s/%s: a symbolic link" % (rel_here, d))
        dirs[:] = [d for d in dirs if d not in SKIP_NAMES]
        for name in files:
            if name in SKIP_NAMES or name.endswith(".pyc"):
                continue
            path = os.path.join(here, name)
            rel = os.path.relpath(path, folder).replace(os.sep, "/")
            count += 1
            if os.path.islink(path):
                problems.append("%s: a symbolic link" % rel)
            if name == "CLAUDE.md":
                problems.append("%s: a plugin's CLAUDE.md is not loaded; put the context in a skill" % rel)
            if os.path.getsize(path) > MAX_BYTES:
                problems.append("%s: %d bytes, over the 256 KiB limit" % (rel, os.path.getsize(path)))
    if count > MAX_FILES:
        problems.append("%d files, over the limit of %d" % (count, MAX_FILES))
    return problems


def check(repo=REPO):
    """Every problem: the sources', then each plugin's once built into a temporary folder."""
    problems = source_problems(repo)
    if problems:
        return problems
    scratch = tempfile.mkdtemp(prefix="atrio-plugin-build-")
    try:
        for name, folder in build(repo, scratch, say=lambda _: None).items():
            problems.extend("%s (built): %s" % (name, p) for p in limit_problems(folder))
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return problems


def main(argv):
    parser = argparse.ArgumentParser(description="Build the plugins, or check their sources.")
    parser.add_argument("--check", action="store_true", help="change nothing; exit 1 on a problem")
    parser.add_argument("--out", help="the output folder (default dist/plugins, which git ignores)")
    parser.add_argument("--zip", action="store_true", help="also write one zip per plugin, a release asset")
    args = parser.parse_args(argv)
    if args.check:
        problems = check()
        for problem in problems:
            print("problem  %s" % problem)
        if problems:
            return 1
        print("plugin sources are right, and each built plugin keeps the directory's file limits")
        return 0
    refused = out_problem(REPO, os.path.abspath(args.out)) if args.out else None
    if refused:
        print("refused  %s" % refused)
        return 1
    problems = source_problems()
    for problem in problems:
        print("problem  %s" % problem)
    if problems:
        return 1
    for name, folder in build(out=args.out, zip_it=args.zip).items():
        for problem in limit_problems(folder):
            print("limit    %s: %s" % (name, problem))
            problems.append(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
