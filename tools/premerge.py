"""What a merge must not let through, checked before it: text on this machine's private list.

    python tools/premerge.py private [--branch NAME] [--head SHA] [--base SHA] [--repo DIR]

`merge.py` runs it by itself. Run it alone before every push of a branch: what is pushed to a public repository is
public from then on, merged or not. `--head` is the commit checked out here by default, `--base` origin's integration
branch as last fetched.

It searches what the commits add (lines, file names, messages) and the branch's name. A hit names the list's line and
the place, never the text. Exit codes: 0 no hit, or not searched (the output says which), 1 an error, 2 a hit or a list
that cannot be used. docs/merge-tool.md is the page on it. The standard library only.
"""
import argparse
import collections
import functools
import os
import re
import sys
import unicodedata
import warnings

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge  # noqa: E402

LIST_NAME = "atrio/private-text.txt"
LIST_PLACE = "%s in the Claude Code config folder" % LIST_NAME
SHOWN = 20
# A push sends the objects themselves, never what `git replace` shows in their place here.
ORIGINALS = ("--no-replace-objects",)

# One entry of the list: the line it stands on, and what finds it in a text.
Entry = collections.namedtuple("Entry", "line finds")
# The list as this project sees it. `why` says why nothing is searched, when there is no entry.
PrivateList = collections.namedtuple("PrivateList", "entries why")


def _git(args, repo, **kw):
    return merge.git(list(ORIGINALS) + args, repo, **kw)


def _git_text(args, repo, **kw):
    return merge.git_text(list(ORIGINALS) + args, repo, **kw)


def list_path():
    """The list's place: beside the installation profile, outside every repository."""
    folder = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    return os.path.join(os.path.abspath(folder), *LIST_NAME.split("/"))


def _form(text):
    """One way to write what reads the same: composed letters, forward slashes, one after a drive letter, and one space
    for any run of blanks, the no-break space among them."""
    text = unicodedata.normalize("NFC", text)
    text = re.sub(r"\\+", "/", text)
    text = re.sub(r"(?<![A-Za-z])([A-Za-z]:)/{2,}", r"\1/", text)
    return re.sub(r"\s+", " ", text)


def _folded(text):
    """`_form` without letter case."""
    return _form(text).casefold()


def _entry(number, text):
    if text.startswith("re:"):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("error")  # printed, a warning or a traceback shows paths, which may be listed
                pattern = re.compile(unicodedata.normalize("NFC", text[3:].strip()), re.IGNORECASE)
                everything = pattern.search("")
        except Exception:  # whatever it is: a number too large and too many brackets are no re.error
            raise merge.Refusal("the private list, line %d: not a valid expression" % number) from None
        if everything:
            raise merge.Refusal("the private list, line %d: this expression finds everything" % number)
        # as written and as folded: an expression may ask for backslashes or two spaces
        return Entry(number, lambda raw, _low: any(map(pattern.search, (unicodedata.normalize("NFC", raw),
                                                                         _form(raw)))))
    # where the list has a space, a name joined by a dash, an underscore or a dot is the same name
    wanted = re.compile("[ _.-]".join(map(re.escape, _folded(text).split(" "))))
    return Entry(number, lambda _raw, low: wanted.search(low) is not None)


def _dead_link(path):
    """Whether `path`, or a folder above it, is a link that leads nowhere."""
    while not os.path.lexists(path) and os.path.dirname(path) != path:
        path = os.path.dirname(path)
    return os.path.lexists(path) and not os.path.exists(path)


def read_list(repo):
    """The private list for the project whose main checkout is `repo`. A list that cannot be read is a refusal, and so
    is one behind a link that leads nowhere, or inside the repository; no list, or none of its entries for this project,
    is a reason not to search."""
    path = list_path()
    try:
        with open(path, "rb") as handle:
            lines = handle.read().splitlines()
        inside = os.path.normcase(os.path.realpath(path)).startswith(
            os.path.normcase(os.path.realpath(repo)) + os.sep)
    except FileNotFoundError:
        if _dead_link(path):
            raise merge.Refusal("the private list (%s) cannot be read: a link on the way to it leads nowhere"
                                % LIST_PLACE) from None
        return PrivateList([], "this machine has no list (%s)" % LIST_PLACE)
    except Exception as exc:
        raise merge.Refusal("the private list (%s) cannot be read: %s" % (LIST_PLACE, type(exc).__name__)) from None
    if inside:
        raise merge.Refusal("the private list is inside the repository, where it could be published")
    project, applies, entries, total = os.path.basename(os.path.abspath(repo)).casefold(), True, [], 0
    for number, line in enumerate(lines, 1):
        text = line.decode("utf-8-sig", "replace").strip()
        if "\0" in text or "\ufffd" in text:  # another encoding: its entries would never match
            raise merge.Refusal("the private list, line %d: not UTF-8 text; save the list as UTF-8" % number)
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
    low = _folded(text)
    return [entry.line for entry in private.entries if entry.finds(text, low)]


def _lines(data):
    """The lines of a file's bytes, [(number, text)]. Every file is read as UTF-8 without its zero bytes, which shows
    the ASCII letters of UTF-16 too. One that starts with a UTF-16 mark is also read as UTF-16: both, since the mark
    proves nothing about the bytes after it."""
    marked = data[:2] in (b"\xff\xfe", b"\xfe\xff")
    texts = [data[2 if marked else 0:].replace(b"\0", b"").decode("utf-8-sig", "replace")]
    if marked:
        texts.append(data.decode("utf-16", "replace"))
    return [(number, line.rstrip("\r")) for text in texts for number, line in enumerate(text.split("\n"), 1)]


def _read(repo, shas):
    """The contents of files by object id. One that cannot be read is a refusal: taken as empty, it would pass."""
    blobs = merge.read_blobs(repo, sorted(set(shas)), ORIGINALS)
    lost = [sha for sha, data in blobs.items() if data is None]
    if lost:
        raise merge.Refusal("private text: %d file object(s) cannot be read here, so the search is not complete; the "
                            "first is %s" % (len(lost), lost[0]))
    return blobs


def _standing(repo, base):
    """What stands on `base`, read once and only when something was hit: (its lines, its paths, the names of its files
    and folders), all folded."""
    lines, paths, parts, blobs = set(), set(), set(), []
    for record in _git(["ls-tree", "-r", "-z", base], repo).stdout.split(b"\0")[:-1]:
        meta, _, raw = record.partition(b"\t")
        mode, _kind, sha = meta.decode("ascii").split()
        name = raw.decode("utf-8", "replace")
        paths.add(_folded(name))
        parts.update(map(_folded, name.split("/")))
        if mode in merge._REGULAR_MODES + ("120000",):
            blobs.append(sha)
    for data in _read(repo, blobs).values():
        lines.update(_folded(line).strip() for _number, line in _lines(data))
    return lines, paths, parts


def _new_in_name(private, name, standing):
    """The entries that a path's name brings in: not those where the whole path, or each part that holds the entry,
    is a name on the base already (a file that only moved)."""
    found = _hits(private, name)
    if not found:
        return []
    _lines_there, paths, parts = standing()
    if _folded(name) in paths:
        return []
    new = []
    for number in found:
        holding = [part for part in name.split("/") if number in _hits(private, part)]
        if not holding or any(_folded(part) not in parts for part in holding):
            new.append(number)
    return new


def search_commits(repo, private, branch, commits, base):
    """The hits in what `commits` (shas) add and in the branch's name, one line each. Each commit is looked at by
    itself, since a line that a later commit takes out again is published with the branch all the same. A line or a
    file's name that stands on `base` is not new, so it is no hit."""
    found = []
    standing = functools.cache(lambda: _standing(repo, base))

    out = "already on %s, so it is out: taking it out of the branch is not enough, tell the owner" % merge.REMOTE

    def add(numbers, place, state):
        found.extend("private text (entry on line %d of the list): %s; %s" % (n, place, state) for n in numbers)

    named = _hits(private, branch or "")
    if named:
        # origin itself is asked: what was fetched last may not know the branch
        there, _why = merge.origin_has_branch(repo, branch)
        add(named, "the branch's name", {
            True: out,
            False: "not on %s: rename the branch before any push" % merge.REMOTE,
            None: "not known whether it is on %s, which could not be asked: find out before any push" % merge.REMOTE,
        }[there])
    for commit in commits:
        mine = []
        message = _git(["log", "-1", "--no-notes", "--no-show-signature", "--encoding=UTF-8", "--format=%B", commit],
                       repo).stdout.decode("utf-8", "replace")
        for number, line in enumerate(message.split("\n"), 1):
            mine += [(n, "its message, line %d" % number) for n in _hits(private, line.rstrip("\r"))]
        parents = _git_text(["rev-list", "--parents", "-n", "1", commit], repo).split()[1:]
        old_tree = parents[0] if parents else _git_text(["hash-object", "-t", "tree", "--stdin"], repo, input_bytes=b"")
        # every entry that is there afterwards, a submodule too: it has a name, and no blob to read
        entries = [e for e in merge.tree_diff(repo, old_tree, commit, ORIGINALS) if e[1] != merge._ABSENT]
        files = merge._REGULAR_MODES + ("120000",)
        blobs = _read(repo, [sha for e in entries for mode, sha in zip(e[:2], e[2:4]) if mode in files])
        for index, (_old, _new, old_id, new_id, _status, raw) in enumerate(entries, 1):
            name = raw.decode("utf-8", "replace")
            # a name that holds an entry is never printed, new or not
            shown = "file %d of the commit (its name holds a hit)" % index if _hits(private, name) else merge.show(name)
            if not old_id.strip("0"):  # a new name
                mine += [(n, "the name of file %d of the commit" % index)
                         for n in _new_in_name(private, name, standing)]
            # not among the blobs: no file on that side, or a submodule
            before = {line for _number, line in _lines(blobs.get(old_id, b""))}
            for number, line in _lines(blobs.get(new_id, b"")):
                if line in before:
                    continue
                hits = _hits(private, line)
                if hits and _folded(line).strip() not in standing()[0]:
                    mine += [(n, "%s, line %d" % (shown, number)) for n in hits]
        if mine:
            public = _git_text(["for-each-ref", "--count=1", "--contains", commit, "refs/remotes/%s" % merge.REMOTE],
                               repo)
            state = out if public else ("not on %s as last fetched: take it out of the commit before any push"
                                        % merge.REMOTE)
            for n, place in dict.fromkeys(mine):  # a line read both ways is one hit
                add([n], "commit %s, %s" % (commit[:8], place), state)
    return found


def check_private(repo, branch, head=None, base=None):
    """Refuse on a hit; else (the list, the sentence on what was searched). Searched are the branch's name and, with
    `head` and `base`, the commits between them."""
    private = read_list(repo)
    if not private.entries:
        return private, "private text: NOT SEARCHED, %s" % private.why
    commits = _git_text(["rev-list", "--reverse", "%s..%s" % (base, head)], repo).split() if head else []
    found = search_commits(repo, private, branch, commits, base)
    if found:
        more = ["private text: %d more hits" % (len(found) - SHOWN)] if len(found) > SHOWN else []
        raise merge.Refusal(*(found[:SHOWN] + more))
    return private, "private text: no hit for %d entries of the list in %d commit(s)%s" % (
        len(private.entries), len(commits), " and the branch's name" if branch else "; no branch name was given")


def check_message(private, message):
    """The merge commit's own message, which names the branch and records that no commit of the branch holds."""
    numbers = {n for line in message.split("\n") for n in _hits(private, line)}
    if numbers:
        raise merge.Refusal(*("private text (entry on line %d of the list): the merge commit's message" % n
                              for n in sorted(numbers)))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(prog="premerge.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("check", choices=("private",))
    parser.add_argument("--branch", help="the branch's name to search (default: the one checked out here)")
    parser.add_argument("--head", default="HEAD", help="the commit to check (default: HEAD)")
    parser.add_argument("--base", help="the commit to hold it against (default: origin's integration branch)")
    parser.add_argument("--repo", help="a folder of the repository (default: the current folder)")
    args = parser.parse_args(argv)
    here = os.path.abspath(args.repo or os.getcwd())
    try:
        repo = merge.default_repo(here)
        base = args.base or merge._ref(merge.local_integration_branch(repo))
        base, head = (_git_text(["rev-parse", "--verify", name + "^{commit}"], here) for name in (base, args.head))
        branch = args.branch or merge.git_text(["branch", "--show-current"], here)
        merge.say(check_private(repo, branch, head, base)[1])
        return 0
    except merge.Refusal as refusal:
        for reason in refusal.reasons:
            print("REFUSED: %s" % reason, file=sys.stderr)
        return 2
    except (merge.GitError, OSError, UnicodeError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
