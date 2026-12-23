#!/usr/bin/env python3
"""retro: list a period's records with their paths, so the reader opens what matters instead of hunting for it.

    python collect.py [<repo>] [--days 7 | --since YYYY-MM-DD] [--until YYYY-MM-DD] [--all-commits] [--out FILE]

Days are UTC and both ends are counted; without --since the period is the --days days that end at --until (today).
It collects and counts; it judges nothing. It reads git (every local and remote-tracking branch, as last fetched)
and the record files of this checkout (or of origin/<records branch> where .claude/atrio.json names one). It ends
with what it did not read. Standard library only; it writes nothing but --out.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone

# Running git: a copy of the ATRIO unit's rule (tools/atrio_paths.py, "running git"), which this skill cannot import
# because it is installed on its own. No inherited variable may point git at another repository than the one named
# by `-C`. tools/test_git_env.py in the ATRIO repository holds this copy equal to its home.
GIT_DROPPED_ENV = ("GIT_DIR", "GIT_WORK_TREE", "GIT_IMPLICIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                   "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_GRAFT_FILE",
                   "GIT_NO_REPLACE_OBJECTS", "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE", "GIT_PREFIX",
                   "GIT_CONFIG", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_COUNT", "GIT_NAMESPACE")


def git_env(env=None):
    """A copy of `env` (default os.environ) without the variables of GIT_DROPPED_ENV, in any letter case."""
    return {k: v for k, v in (os.environ if env is None else env).items() if k.upper() not in GIT_DROPPED_ENV}


def run_git(args, cwd=None, env=None, **kwargs):
    """Run `git *args` in `cwd` (or with `-C` in args) with git_env(env); other keywords go to subprocess.run."""
    import subprocess  # as in the home copy, so the two read the same
    return subprocess.run(["git"] + list(args), cwd=cwd, env=git_env(env), **kwargs)


# Commit subjects that may tell of a miss. A pointer for the reader, never a finding.
TROUBLE = re.compile(r"\b(revert\w*|fail\w*|miss(ed|es)?|wrong\w*|lost|broke\w*|refus\w*|again|late|overr[au]n\w*|"
                     r"mistake\w*|mend\w*|fix(ed|es)?|stopped|blocked|held)\b", re.I)
LANE_LINE = re.compile(r"^- (\d{4}-\d{2}-\d{2})\b")
WIDTH = 220


def git(repo, *args):
    done = run_git(["-C", repo, "-c", "core.quotePath=false"] + list(args), capture_output=True, encoding="utf-8",
                   errors="replace")
    if done.returncode != 0:
        raise RuntimeError("git %s: %s" % (args[0], done.stderr.strip()))
    return done.stdout


def records_place(repo):
    """(branch or None, folder, note or None) from the key `records` of .claude/atrio.json; `board` without one."""
    try:
        with open(os.path.join(repo, ".claude", "atrio.json"), encoding="utf-8-sig") as fh:
            records = json.load(fh).get("records") or {}
        return records.get("branch"), str(records.get("path") or "board").strip("/"), None
    except (OSError, ValueError, AttributeError):
        return None, "board", ".claude/atrio.json was not read: the records folder is taken to be board/"


def kind_of(rel, folder):
    """The kind of a record from its path under the records folder."""
    parts = rel[len(folder) + 1:].split("/")
    if parts[-1].startswith("retro"):
        return "retro inputs"
    if parts[0] == "briefs":
        return "lane files" if parts[-1] == "lanes.md" else "briefs"
    return {"decisions": "decisions", "reviews": "reviews", "state": "state files"}.get(parts[0], "other records")


def header(text):
    """The `key: value` lines between the two `---` lines at the top."""
    lines = text.splitlines()
    out = {}
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() == "---":
                break
            key, sep, value = line.partition(":")
            if sep:
                out[key.strip()] = value.strip()
    return out


def title(text):
    return next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), "")


def cut(text):
    return text if len(text) <= WIDTH else text[:WIDTH - 3] + "..."


def collect(repo, since, until, all_commits=False):
    """The listing as a list of text lines."""
    branch, folder, note = records_place(repo)
    span = ["--since=%sT00:00:00Z" % since, "--until=%sT23:59:59Z" % until]
    log = ["log", "--branches", "--remotes", "--tags"] + span
    commits = []
    for line in git(repo, *log, "--date=format-local:%Y-%m-%d", "--format=%h%x09%cd%x09%p%x09%s").splitlines():
        sha, day, parents, subject = line.split("\t", 3)
        commits.append((sha, day, len(parents.split()) > 1, subject))
    out = ["# Records of %s to %s (UTC)" % (since, until), ""]

    out += ["## Tags made in the period"]
    tags = git(repo, "for-each-ref", "--sort=creatordate", "--format=%(creatordate:iso-strict)%09%(refname:short)",
               "refs/tags").splitlines()
    out += ["- %s %s" % (name, when[:10]) for when, name in (t.split("\t", 1) for t in tags)
            if since.isoformat() <= when[:10] <= until.isoformat()] or ["- none"]

    days = {}
    for c in commits:
        days[c[1]] = days.get(c[1], 0) + 1
    out += ["", "## Commits: %d (read one with `git show <hash>`)" % len(commits)]
    out += ["- by day (the machine's zone): " + (", ".join("%s %d" % d for d in sorted(days.items())) or "none")]
    shown = [c for c in commits if all_commits or c[2] or TROUBLE.search(c[3])]
    out += ["- %s %s %s%s" % (c[0], c[1], "[merge] " if c[2] else "", cut(c[3])) for c in shown]

    # ------------------------------------------------------------- the record files the period touched
    touched = set(git(repo, *log, "--name-only", "--format=", "--", folder).splitlines())
    loose = set()
    if not branch and until >= datetime.now(timezone.utc).date():
        entries = git(repo, "status", "--porcelain", "-z", "--untracked-files=all", "--no-renames", "--",
                      folder).split("\0")
        loose = {e[3:] for e in entries if e}
    groups, unread, texts = {}, [], {}
    for rel in sorted((touched | loose) - {""}):
        try:
            if branch:
                texts[rel] = git(repo, "show", "origin/%s:%s" % (branch, rel))
            else:
                with open(os.path.join(repo, rel), encoding="utf-8-sig", errors="replace") as fh:
                    texts[rel] = fh.read()
        except (OSError, RuntimeError):
            unread.append(rel)
            continue
        groups.setdefault(kind_of(rel, folder), []).append(rel)

    rounds = {}
    for rel in groups.get("reviews", []):
        h = header(texts[rel])
        rounds.setdefault(h.get("branch") or rel, []).append((h.get("verdict", "no verdict line"), rel))
    again = sorted(((b, r) for b, r in rounds.items() if len(r) > 1 or any(v == "FAIL" for v, _ in r)),
                   key=lambda x: (-len(x[1]), x[0]))
    out += ["", "## Branches reviewed more than once, or failed (records touched in the period)"]
    out += ["- %s: %d record(s): %s" % (b, len(r), ", ".join("%s %s" % x for x in r)) for b, r in again] or ["- none"]

    lane_lines = []
    for rel in groups.get("lane files", []):
        for number, line in enumerate(texts[rel].splitlines(), 1):
            m = LANE_LINE.match(line)
            if m and since.isoformat() <= m.group(1) <= until.isoformat():
                lane_lines.append("- %s:%d %s" % (rel, number, cut(line[2:])))
    out += ["", "## Lane lines dated in the period"] + (lane_lines or ["- none"])

    for kind in ("decisions", "briefs", "lane files", "reviews", "retro inputs", "state files", "other records"):
        out += ["", "## %s: %d" % (kind.capitalize(), len(groups.get(kind, [])))]
        for rel in groups.get(kind, []):
            h = header(texts[rel])
            extra = " ".join(x for x in (h.get("verdict", ""), title(texts[rel])) if x)
            out.append("- %s%s%s" % (rel, " (not committed)" if rel in loose else "",
                                     ": " + cut(extra) if extra else ""))

    out += ["", "## Not read by this listing",
            "- session transcripts and measured spend; where the project has a spend tool, run it",
            "- the diffs of commits, and the body of any record beyond its title, header and dated lane lines",
            "- commits shown: %d of %d (merges and subjects that may tell of a miss; --all-commits lists all)"
            % (len(shown), len(commits)),
            "- record files that no commit of the period touched; anything outside %s/" % folder,
            "- branches not fetched to this machine, the hosting site's pull requests, issues and check runs"]
    if branch:
        out.append("- uncommitted records; the records are read from origin/%s" % branch)
    out += ["- touched but not in this checkout: %s" % rel for rel in unread]
    if note:
        out.append("- " + note)
    return out


def main(argv):
    p = argparse.ArgumentParser(prog="collect.py", description="List a period's records (see the file's head).")
    p.add_argument("repo", nargs="?", default=".")
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--since", type=date.fromisoformat)
    p.add_argument("--until", type=date.fromisoformat)
    p.add_argument("--all-commits", action="store_true")
    p.add_argument("--out")
    a = p.parse_args(argv)
    until = a.until or datetime.now(timezone.utc).date()
    since = a.since or until - timedelta(days=max(a.days, 1) - 1)
    if since > until:
        print("the period is empty: --since is after --until", file=sys.stderr)
        return 2
    try:
        top = git(a.repo, "rev-parse", "--show-toplevel").strip()
        text = "\n".join(collect(top, since, until, a.all_commits)) + "\n"
        if a.out:
            with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            print("written: %s" % a.out)
        else:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(errors="backslashreplace")
            sys.stdout.write(text)
    except (OSError, RuntimeError) as e:
        print("cannot collect: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
