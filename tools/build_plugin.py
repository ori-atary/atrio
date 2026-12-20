#!/usr/bin/env python3
"""Build the plugin folders, one per harness, from this repository's own sources, or check them.

    <python> tools/build_plugin.py            write the generated parts of every plugin folder
    <python> tools/build_plugin.py --check    change nothing; exit 1 when a generated part differs from its source,
                                              or when a folder breaks one of the directory's file limits

The plugin folders (HARNESSES): `plugins/claude-code/` (manifest `.claude-plugin/plugin.json`, for Claude Code's
plugin directory) and `plugins/codex/` (manifest `plugin.json` at the folder's root, OpenAI's portable form, for
Codex). Each gets the same generated parts; each keeps its own manifest and README by hand.

One source, nothing kept in sync by hand. `skills/` stays the one place the skills are edited; the plugin folder holds
a generated copy of it, so a skill change made in `skills/` reaches the plugin only through this build, and the check
(run by `tools/test_build_plugin.py` in the suite) fails while the two differ. This is the same rule `tools/` and
`skills/atrio/tools/` already follow (`tools/test_skill_copy.py`).

What is generated in each plugin folder, and from where:
  skills/            a copy of skills/ (every file but caches), files that left skills/ removed
  LICENSE, NOTICE    copies of the repository's own
  the manifest       only its "version", from the `version:` line of skills/atrio/RELEASE.md, so the version the
                     listing shows equals the release tag
What is kept by hand: the rest of each manifest, and each README.md (the listing's description).

The limits checked are the plugin directory's (its pre-submission checklist): at most 512 files, no file over 256 KiB
except images, no symbolic link, no `bin/` folder, no `CLAUDE.md` (a plugin's CLAUDE.md is not loaded).

Files are compared with CRLF folded to LF, so a Windows checkout and a Unix checkout of one file agree. Standard
library only.
"""
import argparse
import json
import os
import re
import shutil
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join("plugins", "claude-code")
MANIFEST = os.path.join(".claude-plugin", "plugin.json")
# One plugin folder per harness: (folder, its manifest inside it).
HARNESSES = ((PLUGIN, MANIFEST), (os.path.join("plugins", "codex"), "plugin.json"))
RELEASE = os.path.join("skills", "atrio", "RELEASE.md")
COPIED_FILES = ("LICENSE", "NOTICE")
SKIP_NAMES = {"__pycache__", ".pytest_cache", ".DS_Store", "Thumbs.db", "desktop.ini"}
MAX_FILES = 512
MAX_BYTES = 256 * 1024
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}


def folded(path):
    with open(path, "rb") as handle:
        return handle.read().replace(b"\r\n", b"\n")


def release_version(repo=REPO):
    with open(os.path.join(repo, RELEASE), encoding="utf-8") as handle:
        found = re.search(r"^version:[ \t]*(\S+)", handle.read(), re.M)
    if not found:
        raise ValueError("%s has no `version:` line" % RELEASE)
    return found.group(1)


def source_files(repo=REPO):
    """{path under skills/: absolute source path} for every file the plugin's copy must hold."""
    root = os.path.join(repo, "skills")
    found = {}
    for here, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES)
        for name in sorted(files):
            if name in SKIP_NAMES or name.endswith(".pyc"):
                continue
            path = os.path.join(here, name)
            found[os.path.relpath(path, root).replace(os.sep, "/")] = path
    return found


def manifest_text(repo=REPO, plugin=PLUGIN, manifest=MANIFEST):
    """The manifest the build would write: the file kept by hand, with "version" set from RELEASE.md."""
    path = os.path.join(repo, plugin, manifest)
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    data["version"] = release_version(repo)
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def plan(repo=REPO, plugin_rel=PLUGIN, manifest=MANIFEST):
    """(writes, removals): writes is [(target, bytes or source path)], removals the copied files whose source is gone."""
    plugin = os.path.join(repo, plugin_rel)
    writes = []
    wanted = source_files(repo)
    for rel, src in wanted.items():
        writes.append((os.path.join(plugin, "skills", *rel.split("/")), src))
    for name in COPIED_FILES:
        writes.append((os.path.join(plugin, name), os.path.join(repo, name)))
    writes.append((os.path.join(plugin, manifest), manifest_text(repo, plugin_rel, manifest).encode("utf-8")))
    removals = []
    copy_root = os.path.join(plugin, "skills")
    for here, dirs, files in os.walk(copy_root):
        dirs[:] = [d for d in dirs if d not in SKIP_NAMES]
        for name in files:
            path = os.path.join(here, name)
            rel = os.path.relpath(path, copy_root).replace(os.sep, "/")
            if rel not in wanted and name not in SKIP_NAMES and not name.endswith(".pyc"):
                removals.append(path)
    return writes, removals


def _content(source):
    return source.replace(b"\r\n", b"\n") if isinstance(source, bytes) else folded(source)


def differences(repo=REPO, harnesses=None):
    """The generated paths (relative to the repository) that differ from their source, or that should be gone."""
    bad = []
    for plugin_rel, manifest in harnesses or present(repo):
        bad.extend(_differences(repo, plugin_rel, manifest))
    return bad


def present(repo=REPO):
    """The harnesses whose plugin folder holds its manifest: a folder not started yet is no difference."""
    return [(p, m) for p, m in HARNESSES if os.path.isfile(os.path.join(repo, p, m))]


def _differences(repo, plugin_rel, manifest):
    writes, removals = plan(repo, plugin_rel, manifest)
    bad = []
    for target, source in writes:
        if not os.path.isfile(target) or folded(target) != _content(source):
            bad.append(os.path.relpath(target, repo).replace(os.sep, "/"))
    bad.extend(os.path.relpath(p, repo).replace(os.sep, "/") + " (its source is gone)" for p in removals)
    return bad


def limit_problems(repo=REPO, harnesses=None):
    """What in the plugin folders breaks one of the directory's file limits."""
    problems = []
    for plugin_rel, _ in harnesses or present(repo):
        problems.extend("%s: %s" % (plugin_rel.replace(os.sep, "/"), p) for p in _limit_problems(repo, plugin_rel))
    return problems


def _limit_problems(repo, plugin_rel):
    plugin = os.path.join(repo, plugin_rel)
    problems, count = [], 0
    for here, dirs, files in os.walk(plugin):
        dirs[:] = [d for d in dirs if d not in SKIP_NAMES]
        rel_here = os.path.relpath(here, plugin).replace(os.sep, "/")
        for d in dirs:
            if d == "bin":
                problems.append("%s/bin: a plugin with a bin/ folder is refused by claude.ai and Cowork" % rel_here)
            if os.path.islink(os.path.join(here, d)):
                problems.append("%s/%s: a symbolic link" % (rel_here, d))
        for name in files:
            if name in SKIP_NAMES or name.endswith(".pyc"):
                continue
            path = os.path.join(here, name)
            rel = os.path.relpath(path, plugin).replace(os.sep, "/")
            count += 1
            if os.path.islink(path):
                problems.append("%s: a symbolic link" % rel)
            if name == "CLAUDE.md":
                problems.append("%s: a plugin's CLAUDE.md is not loaded; put the context in a skill" % rel)
            ext = os.path.splitext(name)[1].lower()
            if ext not in IMAGE_EXTS and os.path.getsize(path) > MAX_BYTES:
                problems.append("%s: %d bytes, over the 256 KiB limit" % (rel, os.path.getsize(path)))
    if count > MAX_FILES:
        problems.append("%d files, over the limit of %d" % (count, MAX_FILES))
    return problems


def build(repo=REPO, out=print, harnesses=None):
    for plugin_rel, manifest in harnesses or present(repo):
        _build(repo, plugin_rel, manifest, out)


def _build(repo, plugin_rel, manifest, out):
    writes, removals = plan(repo, plugin_rel, manifest)
    for target, source in writes:
        data = source if isinstance(source, bytes) else None
        if os.path.isfile(target) and folded(target) == _content(source):
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if data is None:
            shutil.copyfile(source, target)
        else:
            with open(target, "wb") as handle:
                handle.write(data)
        out("written  %s" % os.path.relpath(target, repo).replace(os.sep, "/"))
    for path in removals:
        os.remove(path)
        out("removed  %s" % os.path.relpath(path, repo).replace(os.sep, "/"))
    for here, dirs, files in sorted(os.walk(os.path.join(repo, plugin_rel, "skills")), reverse=True):
        if not dirs and not files:
            os.rmdir(here)


def main(argv):
    parser = argparse.ArgumentParser(description="Build or check the Claude Code plugin folder.")
    parser.add_argument("--check", action="store_true", help="change nothing; exit 1 on a difference or a limit")
    args = parser.parse_args(argv)
    if not args.check:
        build()
    bad, problems = differences(), limit_problems()
    for rel in bad:
        print("differs  %s: run tools/build_plugin.py" % rel)
    for problem in problems:
        print("limit    %s" % problem)
    if bad or problems:
        return 1
    print("plugin folders %s match their sources and the directories' file limits"
          % ", ".join(p.replace(os.sep, "/") for p, _ in present()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
