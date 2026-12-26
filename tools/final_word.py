"""Record the CEO's final word, read from what the CEO typed (ticket T-29; docs/consults/T-29.md).

Usage, in the main checkout, by the CTO's window:

    final_word.py directive <summary file>                          the word is in this window
    final_word.py directive <summary file> --meeting [--folder DIR] [--session ID]   ... in the meeting window
    final_word.py directive <summary file> --private "<neutral title>"    ... on a private summary (with --meeting too)
    final_word.py answer "<the question>"                           the CEO's clear answer to one clear question

`directive` writes `<records folder>/decisions/<date>-directive-<name>.md`: the summary unchanged, under a header with
the word as typed, its time, the prompt's id and a hash of the summary. It wants all of this, read from the window's
own transcript, and in doubt it writes nothing, because a wrong no costs the CEO one line and a wrong yes starts work
that nobody wanted:
  - the summary stands whole in one answer in the chat, equal but for blanks, set off from other words by lines `---`,
    and no other summary was shown since. A summary is told by a title `Executive summary` or by its part `Now what`;
  - the word is a message marked as typed by a person and not marked as suggested or not typed. Unless its
    `promptSource` is `typed`, the .claude/settings.json of the project, or with --meeting of the meeting's folder,
    switches suggestions off, because a taken-over suggestion cannot be told apart;
  - the whole message is `ship it`, `do it`, `do this`, `do that`, or `ship`/`do` and the summary's name, with
    "ok", "yes", "please" and a full stop, comma or exclamation mark; what the editor adds by itself is left out;
  - it was typed after the summary's answer was finished; `do it`, `do this`, `do that` as the next message, and only
    while the role said nothing else in between: no other answer with text, or with a question to be clicked, that may
    have begun before the word.

What the CEO typed after the word is printed for the CTO to read, and not recorded: with --meeting the CTO never saw it.

With `--private` all of this is wanted of the full summary, whose file lies outside the project, and the record is
neutral: the given title and one line, with the full summary's hash in `summary_sha256`. Nothing that the program
takes from the summary goes into the record, its name or the output.

`answer` records the CEO's next message after the question, unchanged, as `<date>-answer-<question>.md`. It shows that
the message came from the CEO, not that it was clear. It too is refused when another answer may have begun before it.

A second record of the same name on the same day gets a number; the same one again is refused.

Only this window's own file is read, so after `/clear` the summary is shown again. It commits nothing. The marks it
reads are Claude Code's own and not in its docs (docs/harness-facts.md).

Exit codes: 0 written, 1 a git or file fault, 2 refused. Only a written record leaves anything on disk.
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True  # leaves no __pycache__ in the checkout
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import atrio_asks  # noqa: E402 - the whole-file write that never replaces, and the records folder
import atrio_meeting  # noqa: E402
import atrio_paths  # noqa: E402
import atrio_spend  # noqa: E402
import atrio_tasks  # noqa: E402 - the one reader of a record, the seat rules
import record_review  # noqa: E402 - the one check of what may become public

EXIT_OK, EXIT_ERROR, EXIT_REFUSED = 0, 1, 2

# marks of a prompt that the person did not type; the first was seen in the terminal, the others are read by name
NOT_TYPED = ("textNotTyped", "mayNotBeTyped", "hostSaysNotTyped", "mayBeFromLink")
TYPED = "typed"  # the `promptSource` that rules out a taken-over suggestion; only the terminal was seen to write it
SUGGESTIONS = "promptSuggestionEnabled"
CLICKED = "AskUserQuestion"  # the tool that shows the CEO a question: said to them, though it is no text
AUTHORS = "textAuthors"  # spans of a message's text blocks that another author wrote, not the person
# a text block that the editor or the browser tool added, whole
_ADDED = re.compile(r"\s*<(ide_[a-z_]+|browser_instruction)>.*</\1>\s*\Z", re.S)
_SESSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*\Z")
_PART = r"(?:executive[ \t]+summary|now[ \t]+what)(?![a-z0-9])"  # a summary's title, or its last part
# What tells that a text is, or holds, an executive summary: a line whose first letters are those words. In a heading or
# a bold line anything may follow; in a plain line only signs, or a colon, so that "Now what? We wait." stays talk. In
# doubt it is a summary: that costs the CEO one line, the other mistake starts work that nobody wanted.
_SUMMARY = re.compile(r"(?im)^(?:[^a-z\n]*(?:#|\*\*|__)[^a-z\n]*%(part)s"
                      r"|[^a-z\n]*%(part)s(?:[^a-z0-9\n]*$|[*_ \t]*:))" % {"part": _PART})
_SMALL = r"(?:ok|yes|please)\b"
_THREE = ("do it", "do this", "do that")  # the words that may answer what was said last
_EDGE = r"^[ \t]*---[ \t]*$"  # the line that sets a summary off from other words in an answer

# begun: a time before which the answer cannot have begun, done: when its last block was written; typed: when the CEO
# typed; None where the transcript does not say
Answer = collections.namedtuple("Answer", "text begun done")
Message = collections.namedtuple("Message", "text extra typed recorded ident marks by_hand")


class Refusal(Exception):
    """Nothing is written; the message says why, and what to do."""


# ------------------------------------------------------------------------------------------ the transcript


def _sent(millis):
    if isinstance(millis, bool) or not isinstance(millis, (int, float)):
        return None
    try:
        return datetime.datetime.fromtimestamp(millis / 1000, datetime.timezone.utc)
    except (ValueError, OverflowError, OSError):
        return None


def _other_author(holders, blocks):
    """Whether another author is given a part of the person's own words: of a block that the editor did not add."""
    other = False
    for holder in holders:
        spans = holder.get(AUTHORS)
        if spans is None:
            continue
        for span in spans if isinstance(spans, list) else [None]:
            n = span.get("block") if isinstance(span, dict) else None
            if (type(n) is not int or not 0 <= n < len(blocks) or blocks[n].get("type") != "text"
                    or not isinstance(span.get("author"), str)):
                raise Refusal("a message of the CEO's has a form of `%s` that this program does not know" % AUTHORS)
            other = other or not _ADDED.match(blocks[n]["text"])
    return other


def _message(record):
    """The Message of a record that a person sent, or None. A message taken in during a turn is an attachment."""
    if record.get("type") == "user":
        holder, body = record, record.get("message")
        content = body.get("content") if isinstance(body, dict) else None
    elif record.get("type") == "attachment" and isinstance(record.get("attachment"), dict):
        holder = record["attachment"]
        if holder.get("type") != "queued_command" or holder.get("commandMode") != "prompt":
            return None
        content = holder.get("prompt")
    else:
        return None
    origin = holder.get("origin")
    if not isinstance(origin, dict) or origin.get("kind") != "human" or record.get("isMeta"):
        return None
    recorded = atrio_spend.parse_time(record.get("timestamp"))
    if holder is record:
        typed = _sent(record.get("sentAtMs"))
        # the terminal writes a prompt that did not wait without `sentAtMs`, at the time it was typed
        if typed is None and record.get("promptSource") in ("typed", "suggestion_accepted"):
            typed = recorded
        ident = record.get("promptId") or record.get("uuid")
    else:
        typed = atrio_spend.parse_time(holder.get("timestamp"))
        ident = holder.get("source_uuid") or record.get("uuid")
    blocks = [{"type": "text", "text": content}] if isinstance(content, str) else content
    if not isinstance(blocks, list) or not all(isinstance(b, dict) for b in blocks):
        raise Refusal("a message of the CEO's has a form this program does not know")
    texts = [b.get("text") for b in blocks if b.get("type") == "text"]
    if not all(isinstance(t, str) for t in texts):
        raise Refusal("a message of the CEO's has a form this program does not know")
    marks = [m for m in NOT_TYPED if any(h.get(m) not in (None, False) for h in (record, holder))]
    if "suggestion_accepted" in (record.get("promptSource"), holder.get("promptSource")):
        marks.append("suggestion_accepted")
    if _other_author((record, holder), blocks):
        marks.append(AUTHORS)
    return Message("\n".join(t for t in texts if not _ADDED.match(t)), any(b.get("type") != "text" for b in blocks),
                   typed, recorded, str(ident or ""), marks, holder.get("promptSource") == TYPED)


def read_session(path):
    """(the role's answers that said something, the messages a person sent), each in the file's order."""
    answers, messages = collections.OrderedDict(), []
    before = None  # the time of the last record that went to the role: its next answer cannot have begun earlier
    try:
        for n, record in atrio_spend.read_records(path, strict=True):
            if record.get("isSidechain"):
                continue
            if record.get("type") != "assistant":
                message = _message(record)
                if message is not None:
                    messages.append(message)
                if message is not None or record.get("type") == "user":
                    before = atrio_spend.parse_time(record.get("timestamp"))
                continue
            body = record.get("message")
            if not isinstance(body, dict):
                continue
            blocks = body.get("content")
            # a block's time is that of its end, so the answer may have begun as early as `before`
            answer = answers.setdefault(str(body["id"]) if body.get("id") else n,
                                        {"texts": [], "times": [], "begun": before, "said": False})
            answer["times"].append(atrio_spend.parse_time(record.get("timestamp")))
            for block in blocks if isinstance(blocks, list) else []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "text" and isinstance(block.get("text"), str):
                    answer["texts"].append(block["text"])
                    answer["said"] = answer["said"] or bool(block["text"].strip())
                elif block.get("type") == "tool_use" and block.get("name") == CLICKED:
                    answer["said"] = True
    except (OSError, ValueError, MemoryError):
        raise Refusal("the transcript %s cannot be read to its end: run this again" % os.path.basename(path)) from None
    said = [Answer("\n".join(a["texts"]).replace("\r\n", "\n"), a["begun"],
                   None if None in a["times"] else max(a["times"])) for a in answers.values() if a["said"]]
    return said, messages


def own_transcript():
    session = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not _SESSION.match(session):
        raise Refusal("which session this window is cannot be told: run this from the CTO's window")
    root = glob.escape(os.path.join(atrio_spend.config_dir(), "projects"))
    found = glob.glob(os.path.join(root, "*", session + ".jsonl"))
    if len(found) != 1:
        raise Refusal("%s transcript of this session was found, so what the CEO typed cannot be read"
                      % ("no" if not found else "more than one"))
    return found[0]


def meeting_transcripts(project, folder, session):
    """(the meeting window's folder, its transcripts: all of them, or the one `session` names)."""
    folder = os.path.realpath(folder or os.path.join(os.path.expanduser("~"), "atrio-meetings",
                                                     os.path.basename(os.path.realpath(project))))
    mark = atrio_meeting._mark(folder)
    if not mark or os.path.normcase(os.path.realpath(mark[0])) != os.path.normcase(os.path.realpath(project)):
        raise Refusal("%s is no meeting folder of this project: name it with --folder" % folder)
    transcripts = atrio_spend.project_folder(folder)
    found = sorted(glob.glob(os.path.join(glob.escape(transcripts), "*.jsonl"))) if transcripts else []
    if session:
        found = [p for p in found if os.path.basename(p) == session + ".jsonl"]
    if not found:
        raise Refusal("no transcript of %s is there" % ("the session %s" % session if session else "a meeting"))
    return folder, found


# ------------------------------------------------------------------------------------------ the summary and the word


def _plain_words(text):
    return " ".join(text.split()).casefold().rstrip(" .,!")


def summary_name(summary):
    first = next((line for line in summary.split("\n") if line.strip()), "")
    title = re.match(r"(?i)[#>*_ \t-]*executive[ \t]+summary[*_ \t]*:[*_ \t]*(.*)", first)
    return title.group(1).rstrip("*_ \t.\r") if title else ""


def whole(summary):
    """The pattern of the summary standing whole in an answer, between lines `---` or the answer's own ends. Without
    such an edge a later version with only a line added would pass for this one, and the word would lose that line."""
    return re.compile(r"(?:\A|%s)\s*" % _EDGE + r"\s+".join(map(re.escape, summary.split())) + r"\s*(?:%s|\Z)" % _EDGE,
                      re.M)


def _core(said):
    """(the message from its first word on that is not "ok", "yes" or "please", the same without those at its end)"""
    text = _plain_words(said)
    text = text[re.match(r"(?:%s[ .,!]*)*" % _SMALL, text).end():]
    return text, re.sub(r"(?:[ .,!]*\b%s)*[ .,!]*\Z" % _SMALL, "", text)


def said_word(message, name):
    """"any" (counts while no other summary is shown), "next" (only as the next message), "more" (the word and
    something besides), or None."""
    text, core = _core(message.text)
    name = _plain_words(name)
    named = ["ship " + name, "do " + name] if name else []
    words = {w: "any" for w in ["ship it"] + named}
    words.update({w: "next" for w in _THREE})
    if core in words:
        return "more" if message.extra else words[core]
    return "more" if any(re.match(re.escape(w) + r"(?!\w)", text) for w in words) else None


def suggestions_off(window_folder):
    try:
        with open(os.path.join(window_folder, ".claude", "settings.json"), encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except (OSError, ValueError, RecursionError):
        return False
    return isinstance(data, dict) and data.get(SUGGESTIONS) is False


def _none_typed():
    return Refusal("no message marked as typed by a person is in this window. If the CEO did type one, Claude Code "
                   "may have changed its mark: then the CEO takes `%s` out of .claude/atrio.json in an /atrio window, "
                   "and the rule alone holds" % atrio_tasks.WORD_KEY)


def open_showings(answers, summary):
    """The answers that showed the summary whole, with no other summary in them or after them."""
    pattern = whole(summary)
    shown = [n for n, a in enumerate(answers) if pattern.search(a.text)]
    if not shown:
        raise Refusal("the summary's text stands whole in no answer in the chat, set off by a line `---` before and "
                      "after it: show it so, then ask for the final word")
    last_other = max((n for n, a in enumerate(answers) if _SUMMARY.search(pattern.sub("", a.text))), default=-1)
    still = [answers[n] for n in shown if n > last_other and answers[n].done]
    if not still:
        raise Refusal("another summary was shown after this one, or in the same answer: show this one again, alone, "
                      "and ask for the final word")
    return still


def _when(message):
    return message.typed or message.recorded


def _said_since(answers, showing, typed):
    """Whether another answer after `showing` may have begun before `typed`: its first words may stand on the screen
    long before it is finished. Where that time is not known it counts, in doubt."""
    later = answers[next(n for n, a in enumerate(answers) if a is showing) + 1:]
    return any(a.begun is None or a.begun < typed for a in later)


def the_word(answers, messages, summary, window_folder):
    """(the message that is the CEO's final word on `summary`, what the CEO typed after it), or a Refusal that says
    what is missing. `window_folder` is where the window runs whose transcript this is: its settings count."""
    showings = open_showings(answers, summary)
    if not messages:
        raise _none_typed()
    name = summary_name(summary)
    why = None
    for message in sorted(messages, key=lambda m: _when(m) or datetime.datetime.min.replace(
            tzinfo=datetime.timezone.utc), reverse=True):
        kind = said_word(message, name)
        if kind is None:
            continue
        fault = None
        before = [a for a in showings if message.typed and a.done < message.typed]
        if kind == "more":
            fault = ("there is more in the message than the word, so it is no final word for the summary as it "
                     "stands: mend the summary and show it, or ask once for the word alone")
        elif message.typed is None:
            fault = "the transcript does not say when it was typed: ask for the word once more"
        elif not before:
            fault = "it was typed before the summary's answer was finished: ask for the word once more"
        elif kind == "next" and any(
                other is not message and _when(other) is not None and _when(other) > max(a.done for a in before)
                and (other.typed is None or other.typed < message.typed) for other in messages):
            fault = ("`do it`, `do this` and `do that` count only as the CEO's next message after the summary: ask "
                     "for `ship it`")
        elif kind == "next" and _said_since(answers, before[-1], message.typed):
            fault = ("`do it`, `do this` and `do that` count only while nothing else was said since the summary, for "
                     "they may answer what was said last: ask for `ship it`, or `ship` or `do` and the summary's name")
        elif message.marks:
            fault = "it is marked as not typed (%s): ask the CEO to type the word" % ", ".join(message.marks)
        elif not message.by_hand and not suggestions_off(window_folder):
            fault = ('the message is not marked as `typed`, so a suggestion that was taken over cannot be told from '
                     'typed text, unless .claude/settings.json in %s holds "%s": false; that line is set only on the '
                     'CEO\'s yes' % (window_folder, SUGGESTIONS))
        if fault is None:
            return message, [m for m in messages if _when(m) and _when(m) > message.typed]
        why = why or fault
    raise Refusal(why or "no message of the CEO's is the final word (ship it, do it, do this, do that, or ship or do "
                         "and the summary's name): ask once for it")


def the_answer(answers, messages, question):
    """The CEO's next message after the question in the role's last answer."""
    if not messages:
        raise _none_typed()
    if any(_when(m) is None for m in messages):
        raise Refusal("the transcript does not say when a message was typed")
    latest = max(messages, key=_when)
    if latest.typed is None:
        raise Refusal("the transcript does not say when it was typed: ask once more")
    before = [a for a in answers if a.done and a.done < latest.typed]
    if not before:
        raise Refusal("there is no answer of yours before the CEO's message: ask the question, then wait")
    asked = max(before, key=lambda a: a.done)
    if not atrio_tasks._stands_in(question, asked.text.replace("**", "")):
        raise Refusal("the question does not stand word for word, as a whole sentence, in your last answer before the "
                      "CEO's message: ask it again on a line of its own")
    after = [m for m in messages if _when(m) > asked.done]
    if any(m.typed is None for m in after):
        raise Refusal("the transcript does not say when it was typed: ask once more")
    first = min(after, key=lambda m: m.typed)
    if _said_since(answers, asked, first.typed):
        raise Refusal("another answer of yours may have begun before the CEO typed, so the message may answer that: "
                      "ask the question once more, as the last thing you say")
    if first.extra or not first.text.strip():
        raise Refusal("the message holds no text, or more than text, so it cannot be recorded unchanged")
    if first.text.lstrip().startswith("<command-"):
        raise Refusal("the message is a command and no answer: ask once more")
    return first


# ------------------------------------------------------------------------------------------ the record


def _slug(text, fallback):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60].rstrip("-") or fallback


def _without_name(said):
    """The word as a private record holds it: the summary's name is as private as the summary."""
    core = _core(said)[1]
    return said if core in ("ship it",) + _THREE else "%s and its name" % core.split()[0]


def _free_name(folder, stem, same):
    """The first file name free for this record: a mended summary keeps its title. `same` are the fields by which the
    last record of that name would be this one."""
    file, last, number = stem + ".md", None, 1
    while os.path.lexists(os.path.join(folder, file)):
        last, number = file, number + 1
        file = "%s-%d.md" % (stem, number)
    if last is not None:
        try:
            with open(os.path.join(folder, last), "rb") as handle:
                fields = atrio_tasks.read_record(handle.read().decode("utf-8-sig"))[0] or {}
        except (OSError, UnicodeError):
            fields = {}
        if all(fields.get(key) == value for key, value in same.items()):
            raise Refusal("this is recorded already, in %s" % last)
    return file


def write_record(project, kind, name, body, message, marked=(), private=None):
    """Write the record; return its path. Nothing is replaced. `private` is the full summary that stays out of it."""
    today = datetime.date.today().isoformat()
    head = ["---", "date: %s" % today, "by: %s" % atrio_tasks.RECORD_BY, "kind: %s" % kind]
    if kind == "directive":
        word = message.text if private is None else _without_name(message.text)
        head.append("word: %s" % json.dumps(word, ensure_ascii=False))
    if private is not None:
        head += ["private: yes", "summary_sha256: %s" % atrio_tasks.record_hash(private)]
    head += ["typed: %s" % message.typed.isoformat().replace("+00:00", "Z"), "prompt: %s" % message.ident]
    if marked:
        head.append("marked: not typed (%s)" % ", ".join(marked))
    head += ["sha256: %s" % atrio_tasks.record_hash(body), "---"]
    text = "\n".join(head) + "\n" + body
    folder = os.path.join(project, *atrio_asks.records_folder(project).split("/"), "decisions")
    same = {"sha256": atrio_tasks.record_hash(body)}
    if private is not None:
        same["summary_sha256"] = atrio_tasks.record_hash(private)
    file = _free_name(folder, "%s-%s-%s" % (
        today, kind, _slug(name, "summary" if kind == "directive" else "question")), same)
    named = [n for n, line in enumerate([file] + text.split("\n")) if record_review.names_a_user(line)]
    if named:
        raise Refusal("the record would hold this machine's user name, or what may be a path into a user's folder "
                      "(line %s of it; 0 is its name), and the board is public: take it out, show it again and ask "
                      "once more" % ", ".join(map(str, named)))
    path = os.path.join(folder, file)
    try:
        atrio_asks._write(path, text.encode("utf-8"), new=True)
    except FileExistsError:
        raise Refusal("another file took the name %s just now, and no record is replaced: run this again"
                      % file) from None
    except UnicodeEncodeError:
        raise Refusal("the text holds a character that cannot be written as UTF-8") from None
    return path


def window(project):
    """Refuse unless this is the CTO's window, in the main checkout of a project that keeps its records there."""
    try:
        place = atrio_tasks.main_checkout(project, project)
        atrio_tasks.may_make(place.top)
    except atrio_tasks.Stop as why:
        raise Refusal("only the CTO's window records the CEO's word: %s" % why) from None
    branch = atrio_paths.records_place(atrio_asks._config(project) or {})[0]
    if branch is not None:
        raise Refusal("this project keeps its records on the branch %s; this program writes only records kept on the "
                      "integration branch" % branch)


def _neutral(project, summary_file, title):
    """The title of a private directive's record, checked with the place of the summary's file."""
    title = " ".join(title.split())
    if not title:
        raise Refusal("the neutral title is empty")
    inside = os.path.join(os.path.normcase(os.path.realpath(project)), "")
    if os.path.normcase(os.path.realpath(summary_file)).startswith(inside):
        raise Refusal("the file of a private summary lies inside the project, where it would be committed one day: move "
                      "it to the private folder")
    return title


def directive(project, summary_file, meeting=False, folder=None, session=None, private=None):
    window(project)
    title = None if private is None else _neutral(project, summary_file, private)
    with open(summary_file, "rb") as handle:
        try:
            summary = handle.read().decode("utf-8-sig").replace("\r\n", "\n")
        except UnicodeError:
            raise Refusal("the summary file is not UTF-8 text") from None
    if not _SUMMARY.search(summary):
        raise Refusal("the file is no executive summary: it has a title `Executive summary: <name>` or a part "
                      "`Now what`, so that a later one is known as another")
    if re.search(_EDGE, summary, re.M):
        raise Refusal("the summary holds a line `---`, which marks its end in the chat: take that line out, show it "
                      "again and ask for the final word")
    if not meeting:
        message, later = the_word(*read_session(own_transcript()), summary, project)
    else:
        fit = []
        folder, transcripts = meeting_transcripts(project, folder, session)
        for path in transcripts:
            read = read_session(path)
            if any(whole(summary).search(a.text) for a in read[0]):
                fit.append((os.path.basename(path)[:-len(".jsonl")], read))
        if not fit:
            raise Refusal("the summary's text stands whole in no answer of a meeting window, set off by a line `---` "
                          "before and after it: show it so there")
        if len(fit) > 1:
            raise Refusal("more than one meeting showed this summary: name one with --session, of %s"
                          % ", ".join(n for n, _ in fit))
        message, later = the_word(*fit[0][1], summary, folder)
    name = summary_name(summary)
    if title is None:
        return write_record(project, "directive", name, summary, message), later
    if name and re.search(r"(?<!\w)%s(?!\w)" % re.escape(_plain_words(name)), _plain_words(title)):
        raise Refusal("the neutral title holds the summary's name, and the record is public: choose another title")
    body = "# %s\n\nThe directive is held privately.\n" % title
    return write_record(project, "directive", title, body, message, private=summary), later


def answer(project, question):
    window(project)
    question = " ".join(question.split())
    if not question:
        raise Refusal("the question is empty")
    message = the_answer(*read_session(own_transcript()), question)
    body = "## The question\n\n%s\n\n## The CEO's answer\n\n%s\n" % (question, message.text.replace("\r\n", "\n"))
    return write_record(project, "answer", question, body, message, message.marks)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", help="the project root (default: the git root above the current folder)")
    parser = argparse.ArgumentParser(prog="final_word.py", description="Record the CEO's final word, or clear "
                                     "answer, from what the CEO typed.")
    subs = parser.add_subparsers(dest="command", required=True)
    one = subs.add_parser("directive", parents=[common], help="the final word on a summary")
    one.add_argument("summary", help="the file whose text was shown whole in the chat")
    one.add_argument("--meeting", action="store_true", help="the word was typed in the meeting window")
    one.add_argument("--folder", help="with --meeting: the meeting's folder")
    one.add_argument("--session", help="with --meeting: which of its sessions")
    one.add_argument("--private", metavar="TITLE", help="the summary is private: record only this neutral title")
    one = subs.add_parser("answer", parents=[common], help="the answer to one clear question")
    one.add_argument("question")
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return EXIT_OK if exc.code == 0 else EXIT_REFUSED
    project = os.path.abspath(args.project) if args.project else atrio_asks._find_project(os.getcwd())
    try:
        if not project or not os.path.isdir(project):
            raise Refusal("no project folder found")
        later = []
        if args.command == "answer":
            path = answer(project, args.question)
        else:
            path, later = directive(project, args.summary, args.meeting, args.folder, args.session, args.private)
    except (Refusal, atrio_tasks.Stop) as refusal:
        print("REFUSED: %s" % refusal, file=sys.stderr)
        return EXIT_REFUSED
    except (OSError, atrio_paths.ConfigError) as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        return EXIT_ERROR
    print("written, not committed: %s" % path)
    if later:
        print("\nThe CEO typed this after the word: read this before you go on. It is not in the record.")
        for message in sorted(later, key=_when):
            print("\n%s" % "\n".join("  " + atrio_tasks.visible(line) for line in message.text.split("\n")))
            if message.extra:
                print("  (and something that is no text)")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
