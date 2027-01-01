"""Put a reader's verdict on record (brief atrio-20261225-1, request 2).

Usage, in the main checkout or a worktree of it, by the window that started the reader:

    record_review.py <agent id>

It writes `<records folder>/reviews/<branch with - for />-<head8>-<first 8 of the id>.md` in the main checkout from
the reader's own last answer, unchanged but for lines added at the end of the header: `reader: <agent id>` (the reader
does not know its own id), and `began:` and `ended:`, when this reading began and when the answer was given, from the
transcript, in UTC. A time that the transcript does not show is left out. It commits nothing. There is no option to give the text or the verdict by
hand, and an answer that nearly fits is not mended: ask the reader again.

The answer is read from the project's sub-agent transcripts, any session. It refuses when the agent was no reader
(the `agentType` in `agent-<id>.meta.json` is not a `sub_agents` entry of `.claude/atrio.json` whose name ends in
`-reviewer`), was compacted, has not ended its last turn, gave an answer that does not begin with a verdict header the
merge tool reads, was sent a later message, named a head that is not its branch's, wrote this machine's user name or
what may be a path into a user's folder (the board is public), or has a record for that head already. Where it cannot
really look it refuses too.

Exit codes: 0 written, 1 a git or file fault, 2 refused. Only a written record leaves anything on disk.
"""
import argparse
import collections
import html
import json
import os
import re
import sys
import tempfile
import unicodedata
import urllib.parse

sys.dont_write_bytecode = True  # it runs from a project's copy too, and leaves no __pycache__ there
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_paths  # noqa: E402
import atrio_spend  # noqa: E402
import merge  # noqa: E402

EXIT_OK, EXIT_ERROR, EXIT_REFUSED = 0, 1, 2

_AGENT_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*\Z")

# A path into a user's folder: one of these folder words with no letter or digit right before it, whatever else stands
# there, then slashes, then a name. In the flattened form (`C--Users-<name>-x`) each sign of a path became a hyphen.
_FOLDER = r"(?:users|home|documents[\W_]{0,3}and[\W_]{0,3}settings|docume~\d)"
_INTO = re.compile(r"(?<![^\W_])" + _FOLDER + r"['\"`]*[/\\](?:[/\\]|\.{1,2}(?=[/\\]))*['\"`]*|(?<=-)" + _FOLDER + "-+",
                   re.IGNORECASE)
_NAME = re.compile(r"[^\s/\\'\"`]*?\w")
_PLACEHOLDER = re.compile(r"(?:<[^<>/\\]*>|&lt;[^<>&/\\]*&gt;|\.{3,}(?!\.)|\u2026|\$\w+|\$\{\w+\}|%\w+%|\{\w+\}|"
                          r"\*+(?!\*))(?!\w)")
_COMMON_NAMES = ("user", "root", "runner", "admin", "home")         # words of any text: not looked for as a name
_SLASHES = str.maketrans("\u2044\u2215\u29f5\u29f9", "////")
_DECODINGS = 10


class Refusal(Exception):
    """No record is written; the message says why."""


# ------------------------------------------------------------------------------------------ the project


def load_config(repo):
    try:
        with open(os.path.join(repo, ".claude", "atrio.json"), encoding="utf-8-sig") as handle:
            return atrio_paths.parse_config(handle.read())
    except (OSError, UnicodeError, atrio_paths.ConfigError) as exc:
        raise Refusal("the main checkout's .claude/atrio.json cannot be read: %s" % exc) from None


def reader_types(config):
    table = config.get("sub_agents")
    names = [n for n in table if n.endswith("-reviewer")] if isinstance(table, dict) else []
    if not names:
        raise Refusal("atrio.json names no sub-agent ending in -reviewer under sub_agents, so no agent can be told "
                      "to be a reader")
    return names


def reviews_folder(config):
    try:
        branch, folder = atrio_paths.records_place(config)
    except atrio_paths.ConfigError as exc:
        raise Refusal(str(exc)) from None
    if branch is not None:
        raise Refusal("this project keeps its records on the branch %s; this program writes only records kept on the "
                      "integration branch" % merge.show(branch))
    return folder + "/reviews"


# ------------------------------------------------------------------------------------------ the reader


def find_transcript(repo, agent):
    folder = atrio_spend.project_folder(repo)
    if folder is None:
        raise Refusal("this project has no transcript folder, so the agent cannot be looked at")
    found, complete = atrio_spend.agent_transcripts(folder)
    if not complete:
        raise Refusal("a transcript folder could not be listed, so the agent cannot be looked at")
    paths = found.get(agent, [])
    if not paths:
        raise Refusal("no transcript of agent %s is in this project" % agent)
    if len(paths) > 1:
        raise Refusal("%d transcripts fit the id %s, so it cannot be told which is the reader's" % (len(paths), agent))
    return paths[0]


def check_reader(transcript, agent, config):
    meta = os.path.join(os.path.dirname(transcript), "agent-%s.meta.json" % agent)
    types = reader_types(config)
    try:
        with open(meta, encoding="utf-8") as handle:
            data = json.load(handle)
    except FileNotFoundError:
        raise Refusal("the file agent-%s.meta.json is missing beside the transcript, so it cannot be told whether "
                      "the agent was a reader" % agent) from None
    except (OSError, ValueError, RecursionError):
        raise Refusal("the file agent-%s.meta.json cannot be read, so it cannot be told whether the agent was a "
                      "reader" % agent) from None
    kind = data.get("agentType") if isinstance(data, dict) else None
    if kind not in types:
        raise Refusal("agent %s was no reader: its type is %s, not %s" % (
            agent, merge.show(kind) if isinstance(kind, str) else "not named", " or ".join(types)))


def check_not_compacted(transcript, agent):
    count, why = atrio_spend.compactions(transcript)
    if count is None:
        raise Refusal("it is not known whether agent %s was compacted: %s" % (agent, why))
    if count:
        raise Refusal("agent %s was compacted %d time%s, so its review does not count: start a new reader" % (
            agent, count, "" if count == 1 else "s"))


def is_queued_message(rec):
    """True for a message that waited while the agent worked: its record is an attachment, not a `user` line."""
    attachment = rec.get("attachment")
    return (rec.get("type") == "attachment" and isinstance(attachment, dict)
            and attachment.get("type") == "queued_command")


def last_answer(transcript, agent):
    """The text of the reader's last message: every text block of it, in order. One message is spread over several
    lines of the transcript, one per block, under one message id."""
    records = []
    try:
        for _, rec in atrio_spend.read_records(transcript, strict=True):
            if rec.get("type") in ("assistant", "user") or is_queued_message(rec):
                records.append(rec)
    except (OSError, ValueError, MemoryError):
        raise Refusal("the transcript of agent %s cannot be read to its end" % agent) from None
    said = [r for r in records if r["type"] == "assistant"]
    if not said:
        raise Refusal("agent %s has given no answer yet: it still works" % agent)
    message = said[-1].get("message")
    ident = message.get("id") if isinstance(message, dict) else None
    if not isinstance(ident, str) or not ident:
        raise Refusal("the last message of agent %s has no id, so it cannot be put together" % agent)
    later = "a later message was sent to agent %s, so this answer is not its last word: wait for the next" % agent
    if is_queued_message(records[-1]):
        raise Refusal(later)
    if records[-1] is not said[-1] or message.get("stop_reason") != "end_turn":
        raise Refusal("agent %s has not ended its turn with an answer: it still works, or it was cut off" % agent)
    begun = next(n for n, r in enumerate(records) if r["type"] == "assistant" and isinstance(r.get("message"), dict)
                 and r["message"].get("id") == ident)
    if any(r["type"] != "assistant" for r in records[begun:]):
        raise Refusal(later)
    texts = []
    for rec in said:
        part = rec.get("message")
        if not isinstance(part, dict) or part.get("id") != ident:
            continue
        blocks = part.get("content")
        if not isinstance(blocks, list) or not all(isinstance(b, dict) for b in blocks):
            raise Refusal("the last message of agent %s has a form this program does not know" % agent)
        for block in blocks:
            if block.get("type") == "text":
                if not isinstance(block.get("text"), str):
                    raise Refusal("the last message of agent %s has a form this program does not know" % agent)
                texts.append(block["text"])
    return "\n".join(texts)


Told = collections.namedtuple("Told", "start messages answers last")


def is_message(rec):
    """Whether somebody sent the reader this: no tool's result, and not the note that wakes it when a command of its
    own has ended."""
    queued = is_queued_message(rec)
    if not queued and rec.get("type") != "user":
        return False
    origin = (rec["attachment"] if queued else rec).get("origin")
    if isinstance(origin, dict) and origin.get("kind") == "task-notification":
        return False
    message = rec.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    return queued or isinstance(content, str) or (isinstance(content, list) and any(
        isinstance(block, dict) and block.get("type") != "tool_result" for block in content))


def told(transcript):
    """What a reader's transcript says about time: its start, the time of each message to the reader, (time, head) of
    each answer that is a verdict, and its last sign. What has no readable time is left out."""
    times, messages, said = [], [], {}
    for _, rec in atrio_spend.read_records(transcript):
        at = atrio_spend.parse_time(rec.get("timestamp"))
        if at is None:
            continue
        times.append(at)
        if is_message(rec):
            messages.append(at)
        message = rec.get("message")
        if rec.get("type") == "assistant" and isinstance(message, dict) and isinstance(message.get("content"), list):
            texts = said.setdefault(str(message.get("id")), [at, []])
            texts[0] = at
            texts[1] += [b["text"] for b in message["content"] if isinstance(b, dict) and b.get("type") == "text"
                         and isinstance(b.get("text"), str)]
    answers = []
    for at, texts in said.values():
        verdict = merge.read_verdict(merge.parse_front_matter("\n".join(texts)))
        if verdict:
            answers.append((at, verdict["head"]))
    return Told(min(times, default=None), messages, answers, max(times, default=None))


def ended_of(fields, times):
    """When the reading on record with this header ended: its line `ended`, and for one from before that line the answer
    in the transcript that names its head. None when neither says it."""
    return atrio_spend.parse_time(fields.get("ended")) or max(
        (at for at, head in times.answers if head == fields.get("head")), default=None)


def began_after(times, ends):
    """When the reading began that follows those which ended at `ends`: with the first message after the last of them,
    and the very first one with the transcript. None when it is not known, or when there is no such message."""
    if None in ends:
        return None
    return min((at for at in times.messages if at > max(ends)), default=None) if ends else times.start


def stamp(at):
    return at.strftime("%Y-%m-%dT%H:%M:%SZ")


# ------------------------------------------------------------------------------------------ the verdict


def check_must_fix(text):
    """Refuse with the mend when it is `must_fix` that keeps the merge tool from reading the header."""
    for line in text.splitlines()[1:]:
        if line == "---":
            return
        if line.startswith("must_fix:") and not re.fullmatch(r"must_fix: +\[ *(?:[0-9]+ *(?:, *[0-9]+ *)*)?\] *", line):
            raise Refusal("must_fix holds the numbers of the must-fixes, like [1, 2], or [] when there is none: ask "
                          "the reader for the same answer with the numbers there and the sentences below the header")


def read_answer(text):
    """The verdict of an answer, read by the merge tool's own two functions."""
    fields = merge.parse_front_matter(text)
    if fields is None:
        if text.startswith("---\n") or text.startswith("---\r\n"):
            check_must_fix(text)
        raise Refusal("the answer does not begin with a verdict header (a first line ---, lines `key: value`, a "
                      "closing ---): ask the reader to begin with the header, with nothing before it")
    for key in ("reader", "began", "ended"):
        if key in fields:
            raise Refusal("the answer's header already holds a `%s` line, which this program writes: ask the reader "
                          "for the same answer without it" % key)
    verdict = merge.read_verdict(fields)
    if verdict is None:
        check_must_fix(text)
        raise Refusal("the merge tool would not count this header: a key is missing or malformed, or the verdict and "
                      "must_fix contradict each other (docs/merge-tool.md, \"Record formats\")")
    return verdict


def is_in(repo, head, base, name):
    """Whether `base` holds `head` already. Only git's own "no", exit code 1, is a no; a fault is not."""
    proc = merge.git(["merge-base", "--is-ancestor", head, base], repo, check=False)
    if proc.returncode not in (0, 1):
        raise Refusal("git cannot tell whether the head %s is in %s already (exit code %d)" % (
            head[:8], name, proc.returncode))
    return proc.returncode == 0


def check_branch(repo, verdict, integration):
    branch, head = verdict["branch"], verdict["head"]
    refs = ("refs/heads/%s" % branch, "refs/remotes/%s/%s" % (merge.REMOTE, branch))
    bases = ("refs/remotes/%s/%s" % (merge.REMOTE, integration), "refs/heads/%s" % integration)
    listing = merge.git_text(["for-each-ref", "--format=%(refname) %(objectname)"] + list(refs + bases), repo)
    at = dict(line.split(" ", 1) for line in listing.splitlines())
    found = merge.git(["rev-parse", "--verify", "--quiet", head + "^{commit}"], repo, check=False)
    if found.returncode != 0 or found.stdout.decode("ascii", "replace").strip() != head:
        raise Refusal("the head %s is no commit of this repository" % head)
    tips = [at[r] for r in refs if r in at]
    if not tips:
        raise Refusal("this repository has no branch %s" % branch)
    if not any(merge.is_ancestor(repo, head, tip) for tip in tips):
        raise Refusal("the head %s is not on the branch %s" % (head[:8], branch))
    if not any(r in at for r in bases):
        raise Refusal("this repository has no branch %s, so it cannot be told whether the head is the branch's own"
                      % integration)
    if any(is_in(repo, head, at[r], integration) for r in bases if r in at):
        raise Refusal("the head %s is in %s already, so it is not the branch's own" % (head[:8], integration))


def _decoded(line):
    """`line` without percent-encoding and other ways to write a sign (`&#47;`, `\u002f`, look-alikes, invisible signs),
    however often it was encoded; None when that has no end in sight."""
    for _ in range(_DECODINGS):
        plain = re.sub(r"\\(?:u00|x)(?:2f|5c)", "/", html.unescape(urllib.parse.unquote(line)), flags=re.IGNORECASE)
        plain = "".join(c for c in unicodedata.normalize("NFKC", plain) if unicodedata.category(c) != "Cf")
        plain = plain.translate(_SLASHES)
        if plain == line:
            return line
        line = plain
    return None


def user_names():
    """The names of this machine's user that can be looked for as a word."""
    names = (os.path.basename(os.path.normpath(os.path.expanduser("~"))), os.environ.get("USERNAME", ""),
             os.environ.get("USER", ""))
    return {n for n in names if len(n) >= 3 and n.lower() not in _COMMON_NAMES}


def names_a_user(line):
    """Whether `line` holds this machine's user name, or what may be a path into a user's folder."""
    plain = _decoded(line)
    if plain is None:
        return True
    for text in (line, plain):
        if any(re.search(r"(?<![^\W_])%s(?![^\W_])" % re.escape(n), text, re.IGNORECASE) for n in user_names()):
            return True
        if any(_NAME.match(text, m.end()) and not _PLACEHOLDER.match(text, m.end()) for m in _INTO.finditer(text)):
            return True
    return False


def check_public(text):
    lines = [n for n, line in enumerate(text.splitlines(), 1) if names_a_user(line)]
    if lines:
        raise Refusal("the answer holds this machine's user name, or what may be a path into a user's folder, on line "
                      "%s, and the board is public: ask the reader for the same answer with <name> in place of the "
                      "name, like /home/<name>/x, and a project's own file under a folder home or users named without "
                      "that folder" % ", ".join(map(str, lines)))


def with_reader(text, agent, verdict, began=None, ended=None):
    """The answer with `reader: <agent>` and the times that are known at the end of its header, as the bytes of the
    record."""
    lines = text.splitlines(keepends=True)
    end = text.splitlines().index("---", 1)
    added = ["reader: %s" % agent] + ["%s: %s" % (key, stamp(at)) for key, at in (("began", began), ("ended", ended)) if at]
    lines[end:end] = [line + ("\r\n" if lines[end - 1].endswith("\r\n") else "\n") for line in added]
    record = "".join(lines)
    if merge.read_verdict(merge.parse_front_matter(record)) != verdict:
        raise Refusal("the record would not read as the answer does")
    try:
        return record.encode("utf-8")
    except UnicodeEncodeError:
        raise Refusal("the answer holds a character that cannot be written as UTF-8") from None


# ------------------------------------------------------------------------------------------ the record


def records_of(folder, agent):
    """(name, header) of each record in `folder` that names this reader, whatever its name."""
    try:
        names = os.listdir(folder)
    except FileNotFoundError:
        return []
    found = []
    for name in names:
        if not name.endswith(".md"):
            continue
        try:
            with open(os.path.join(folder, name), "rb") as handle:
                fields = merge.parse_front_matter(handle.read().decode("utf-8"))
        except UnicodeError:
            continue                  # the merge tool reads no such file either
        if fields and fields.get("reader") == agent:
            found.append((name, fields))
    return found


def write_new(path, data):
    """Write `data` to `path`, which must not exist: whole, or not at all."""
    handle, temporary = tempfile.mkstemp(prefix=".record-", suffix=".tmp", dir=os.path.dirname(path))
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        try:
            # neither call replaces a file: os.rename does on POSIX, so a hard link takes its place there
            (os.rename if os.name == "nt" else os.link)(temporary, path)
        except FileExistsError:
            raise Refusal("the name %s is taken" % os.path.basename(path)) from None
    finally:
        if os.path.lexists(temporary):
            os.unlink(temporary)


def write_in(folder, name, data):
    """Write the new file `name` in `folder`; a folder made for it goes again when the write fails."""
    made, missing = [], folder
    while not os.path.lexists(missing):
        made.append(missing)
        missing = os.path.dirname(missing)
    try:
        os.makedirs(folder, exist_ok=True)
        write_new(os.path.join(folder, name), data)
    except BaseException:
        for path in made:
            try:
                os.rmdir(path)          # only an empty one goes: another run may have written there meanwhile
            except OSError:
                break
        raise


def record(repo, agent):
    """Write the record of `agent`; return (its path, the verdict)."""
    agent = agent[len("agent-"):] if agent.startswith("agent-") else agent
    if not _AGENT_ID.match(agent):
        raise Refusal("%s is no agent id" % merge.show(agent))
    config = load_config(repo)
    reviews = reviews_folder(config)
    integration = config.get("integration_branch", merge.BASE)
    if not atrio_paths.branch_name_ok(integration):
        raise Refusal("atrio.json integration_branch is not a plain branch name")
    transcript = find_transcript(repo, agent)
    check_reader(transcript, agent, config)
    check_not_compacted(transcript, agent)
    text = last_answer(transcript, agent)
    verdict = read_answer(text)
    check_branch(repo, verdict, integration)
    check_public(text)
    folder = os.path.join(repo, *reviews.split("/"))
    earlier = records_of(folder, agent)
    for name, fields in earlier:
        if fields.get("head") == verdict["head"]:
            raise Refusal("a record for this reader and head is there already: %s" % name)
    times = told(transcript)
    ended = next((at for at, head in times.answers[-1:] if head == verdict["head"]), None)
    began = began_after(times, [ended_of(fields, times) for _, fields in earlier])
    data = with_reader(text, agent, verdict, began, ended)
    name = "%s-%s-%s.md" % (verdict["branch"].replace("/", "-"), verdict["head"][:8], agent[:8])
    write_in(folder, name, data)
    return os.path.join(folder, name), verdict


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    parser = argparse.ArgumentParser(prog="record_review.py", description="Write a reader's verdict into the "
                                     "records from the reader's own last answer.")
    parser.add_argument("agent", metavar="agent-id", help="the reader's id")
    args = parser.parse_args(argv)
    try:
        path, verdict = record(os.path.abspath(merge.default_repo(os.getcwd())), args.agent)
    except Refusal as refusal:
        print("REFUSED: %s" % refusal, file=sys.stderr)
        return EXIT_REFUSED
    except (merge.GitError, OSError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return EXIT_ERROR
    print("written, not committed: %s (%s, stage %d)" % (path, verdict["verdict"], verdict["stage"]))
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
