"""final_word.py (ticket T-29) over made-up transcripts: each refusal stands beside the near miss that passes."""
import json
import os
import shutil
import sys
from datetime import datetime, timedelta, timezone

import pytest

import atrio_guard
import atrio_meeting
import atrio_paths
import atrio_spend
import atrio_tasks as at
import final_word as fw
import test_atrio_tasks as tickets

SID = "aaaa-1111"
START = datetime(2026, 1, 5, 10, 0, 0, tzinfo=timezone.utc)
SUMMARY = """# Executive summary: Label the shelves

## What
**Objective:** Make the shelves easy to find.

**Key results:** (1) Every shelf has a label. (2) A visitor finds a book in a minute.

## So what
Visitors stop asking.

## Now what
The work starts with the floor plan.
"""
PATHS = {name: ["%s/**" % name] for name in atrio_paths.CLASSES}
OTHER = "# Executive summary: Paint the walls\n\n## Now what\nBuy paint.\n"


def stamp(seconds):
    return (START + timedelta(seconds=seconds)).isoformat().replace("+00:00", "Z")


def ms(seconds):
    return int((START + timedelta(seconds=seconds)).timestamp() * 1000)


# -- the records of a transcript, each at a time in seconds --------------------------------------------------------

def said(at_, text, ident=None, **more):
    """One block of an answer of the role."""
    return dict({"type": "assistant", "timestamp": stamp(at_), "message": {
        "id": ident or "msg_%s" % at_, "content": [{"type": "text", "text": text}]}}, **more)


def typed(at_, text, blocks=None, kind="human", entry="claude-vscode", **more):
    """A message as the panel writes it: sent at `at_`."""
    content = blocks if blocks is not None else [{"type": "text", "text": text}]
    record = {"type": "user", "timestamp": stamp(at_ + 1), "sentAtMs": ms(at_), "promptSource": "sdk",
              "entrypoint": entry, "promptId": "p%s" % at_, "origin": {"kind": kind},
              "message": {"role": "user", "content": content}}
    record.update(more)
    return {k: v for k, v in record.items() if v is not None}


def queued(at_, text, delivered, kind="human", **more):
    """A message that was typed at `at_` while the role worked, and taken into the turn at `delivered`."""
    attachment = {"type": "queued_command", "commandMode": "prompt", "origin": {"kind": kind},
                  "timestamp": stamp(at_), "source_uuid": "q%s" % at_, "prompt": [{"type": "text", "text": text}]}
    attachment.update(more)
    return {"type": "attachment", "timestamp": stamp(delivered), "entrypoint": "claude-vscode",
            "attachment": attachment}


def tool_result(at_):
    """What a tool gave back; the role's next answer begins after it."""
    return {"type": "user", "timestamp": stamp(at_), "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": "t", "content": "done"}]}}


SHOWN = said(10, "I believe I understand.\n\n---\n\n" + SUMMARY + "\n---\n\nShall we do this?")


# -- the project ---------------------------------------------------------------------------------------------------

@pytest.fixture(scope="session")
def made(tmp_path_factory):
    root = tmp_path_factory.mktemp("made-word") / "project"
    root.mkdir()
    for args in (["init", "-q"], ["-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q",
                                  "--allow-empty", "-m", "x"]):
        assert atrio_paths.run_git(args, cwd=str(root), capture_output=True, timeout=30).returncode == 0
    return root


class World:
    def __init__(self, tmp_path, made):
        self.root = tmp_path / "project"
        shutil.copytree(made / ".git", self.root / ".git")
        self.config = tmp_path / "cfg"
        self.put("papers/summary.md", SUMMARY)

    def put(self, where, text):
        path = self.root.joinpath(*where.split("/"))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        return path

    def transcript(self, records, session=SID, cwd=None):
        folder = self.config / "projects" / atrio_spend.folder_name(str(cwd or self.root))
        folder.mkdir(parents=True, exist_ok=True)
        (folder / (session + ".jsonl")).write_bytes(
            "".join(json.dumps(r) + "\n" for r in records).encode("utf-8"))

    def records(self):
        folder = self.root / "board" / "decisions"
        return sorted(folder.iterdir()) if folder.is_dir() else []

    def run(self, capsys, *args):
        code = fw.main(list(args) + ["--project", str(self.root)])
        got = capsys.readouterr()
        return code, got.out + got.err


@pytest.fixture
def world(tmp_path, monkeypatch, made):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "cfg"))
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", SID)
    return World(tmp_path, made)


def directive(world, capsys, *records, **kw):
    world.transcript(list(records), **kw)
    return world.run(capsys, "directive", str(world.root / "papers" / "summary.md"))


def written(world, capsys, *records, **kw):
    code, out = directive(world, capsys, *records, **kw)
    assert code == 0, out
    [path] = world.records()
    return path.read_bytes().decode("utf-8")


def refused(world, capsys, why, *records, **kw):
    code, out = directive(world, capsys, *records, **kw)
    assert code == 2 and why in out, out
    assert world.records() == []
    return out


# -- the word ------------------------------------------------------------------------------------------------------

def test_the_record_holds_the_summary_unchanged_and_the_word_as_typed(world, capsys):
    text = written(world, capsys, SHOWN, typed(20, "Ship it."))
    [path] = world.records()
    assert path.name.endswith("-directive-label-the-shelves.md")
    assert atrio_guard._DIRECTIVE_NAME.match(path.name)  # so the guard lets nobody write one by hand
    fields, body = at.read_record(text)
    assert body == SUMMARY
    assert (fields["kind"], fields["word"], fields["prompt"], fields["typed"]) == (
        "directive", '"Ship it."', "p20", stamp(20))
    assert at.record_of(str(world.root), path.name) == (SUMMARY, None)


@pytest.mark.parametrize("words", ["ship it", "SHIP IT", "Ship it.", "ok, ship it", "Yes. Ship it, please.",
                                   "please do it", "do this", "Do that.", "ship Label the shelves",
                                   "do label the shelves", "ok ship it\n", "Ship it!", "ok! ship it!!", "Yes! Do it."])
def test_the_contract_words_pass(world, capsys, words):
    written(world, capsys, SHOWN, typed(20, words))


@pytest.mark.parametrize("words", ["maybe we should do this", "do not ship it", "sounds good", "yes", "ok",
                                   "ship this", "ship Label the floor", "lets ship it", "shipit",
                                   "<pasted_content>ship it</pasted_content>", "/ship it", "!ship it", "ok? ship it",
                                   "no. ship it", "not, ship it"])
def test_talk_is_no_word(world, capsys, words):
    refused(world, capsys, "no message of the CEO's", SHOWN, typed(20, words))


@pytest.mark.parametrize("words", ["Ship it. But leave out the second point.", "ship it?", "ship it?!", "ship it!?", "do it, and paint too",
                                   "ship it\n<pasted_content>and the walls</pasted_content>"])
def test_more_in_the_message_is_no_word_for_the_summary_as_it_stands(world, capsys, words):
    refused(world, capsys, "there is more in the message", SHOWN, typed(20, words))


def test_what_the_editor_adds_is_no_part_of_the_message_and_a_picture_is(world, capsys):
    editor = [{"type": "text", "text": "<ide_opened_file>a.py was opened</ide_opened_file>"},
              {"type": "text", "text": "ship it"},
              {"type": "text", "text": "<browser_instruction>x</browser_instruction>"}]
    refused(world, capsys, "there is more in the message", SHOWN,
            typed(20, None, blocks=editor + [{"type": "image", "source": {}}]))
    written(world, capsys, SHOWN, typed(20, None, blocks=editor))


@pytest.mark.parametrize("record", [
    typed(20, "ship it", kind="peer"),
    typed(20, "ship it", kind="task-notification"),
    typed(20, "ship it", origin=None),
    queued(20, "ship it", 21, kind="peer"),
    said(20, "ship it"),
    typed(20, "ship it", isSidechain=True),
    {"type": "user", "timestamp": stamp(20), "message": {"content": [
        {"type": "tool_result", "tool_use_id": "t", "content": "ship it"}]}},
])
def test_the_word_of_another_is_none(world, capsys, record):
    refused(world, capsys, "no message of the CEO's", SHOWN, typed(5, "What about the shelves?"), record)


def test_without_any_mark_the_refusal_names_the_way_out(world, capsys):
    out = refused(world, capsys, "no message marked as typed", SHOWN, typed(20, "ship it", origin=None))
    assert at.WORD_KEY in out and "/atrio" in out
    written(world, capsys, SHOWN, typed(20, "ship it"))


# -- the summary ---------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("shown", [
    SUMMARY.replace("in a minute", "in an hour"),
    SUMMARY.replace("with the floor plan.", ""),
    "The summary is in papers/summary.md. Shall we do this?",
    SUMMARY.replace("with the floor plan.", "with the floor plan. And the roof."),
])
def test_the_summary_was_not_shown_whole(world, capsys, shown):
    refused(world, capsys, "stands whole in no answer", said(10, shown), typed(20, "ship it"))


def test_a_summary_in_a_tool_call_was_not_shown(world, capsys):
    call = {"type": "assistant", "timestamp": stamp(10), "message": {"id": "m", "content": [
        {"type": "tool_use", "id": "t", "name": "Write", "input": {"content": SUMMARY}}]}}
    refused(world, capsys, "stands whole in no answer", call, typed(20, "ship it"))


def test_blanks_do_not_matter(world, capsys):
    shown = SUMMARY.replace("Objective:** Make", "Objective:**\n  Make").replace("\n\n", "\n\n\n")
    written(world, capsys, said(10, shown.replace("\n", "\r\n")), typed(20, "ship it"))


@pytest.mark.parametrize("second", [OTHER, "## Now what\nBuy paint instead.", "**Now what:** buy paint.",
                                    SUMMARY + "\n" + OTHER,
                                    "# **Executive summary: P**", "### **Now what**", "## 4 Now what", "**Now what.**",
                                    "## Now what?", "## **4. Now what**:", "__Now what?__", "> ### 2) _Now what_ ##",
                                    "4.1 Now what", "**Now what** Buy paint.", "## Now what happens next",
                                    "- **Executive summary**", "Executive summary", "Executive summary: P",
                                    "**2. Executive summary** of the paint"])
def test_another_summary_in_between(world, capsys, second):
    refused(world, capsys, "another summary was shown", SHOWN, typed(15, "and the walls?"), said(17, second),
            typed(20, "ship it"))


@pytest.mark.parametrize("talk", ["Now what? The walls wait.", "- Now what? The walls wait.",
                                  "Then we ask: now what?", "The part `Now what` is short.",
                                  "An executive summary follows tomorrow.", "Now whatever you like."])
def test_talk_that_only_names_the_words_is_no_summary(world, capsys, talk):
    written(world, capsys, SHOWN, typed(12, "and the walls?"), said(14, talk), typed(20, "ship it"))


def test_an_answer_that_is_no_summary_and_the_same_one_again(world, capsys):
    written(world, capsys, SHOWN, typed(12, "and the walls?"), said(14, "Now what? The walls wait."),
            said(16, SUMMARY), typed(20, "ship it"))


@pytest.mark.parametrize("more", ["The report is left out.", "- The report is left out.", "**Later:** the report."])
def test_a_version_with_only_a_line_added_is_another_summary(world, capsys, more):
    longer = "---\n\n" + SUMMARY + "\n" + more + "\n\n---\n\nLike this?"
    refused(world, capsys, "another summary was shown after this one", SHOWN, said(15, longer), typed(20, "ship it"))
    refused(world, capsys, "stands whole in no answer", said(15, longer), typed(20, "ship it"))
    refused(world, capsys, "stands whole in no answer", said(15, SUMMARY + "\n" + more), typed(20, "ship it"))
    refused(world, capsys, "stands whole in no answer", said(15, more + "\n\n" + SUMMARY), typed(20, "ship it"))
    written(world, capsys, said(15, SUMMARY + "\n---\n" + more), typed(20, "ship it"))


def test_a_summary_that_holds_the_line_that_ends_it_is_refused(world, capsys):
    text = SUMMARY.replace("## So what", "---\n\n## So what")
    world.put("papers/summary.md", text)
    refused(world, capsys, "a line `---`", said(10, text), typed(20, "ship it"))


def test_a_file_that_is_no_summary_is_refused(world, capsys):
    world.put("papers/summary.md", "Label the shelves.\n")
    refused(world, capsys, "is no executive summary", said(10, "Label the shelves."), typed(20, "ship it"))


def test_ship_it_counts_after_a_question_and_do_it_does_not(world, capsys):
    between = (SHOWN, typed(15, "who labels them?"), said(17, "The Team Lead."))
    refused(world, capsys, "only as the CEO's next message", *between, typed(20, "do it"))
    written(world, capsys, *between, typed(20, "ship it"))


def test_do_it_counts_as_the_next_message_of_the_ceo(world, capsys):
    written(world, capsys, SHOWN, typed(13, "a report", kind="task-notification"), typed(20, "do it"))


ASKS = "The Team Lead asks to delete the old plan. Shall I?"


@pytest.mark.parametrize("words", ["do it", "do this", "Do that."])
def test_do_it_after_another_answer_of_the_role_is_no_word(world, capsys, words):
    """It may answer what was said last."""
    between = (SHOWN, typed(12, "a report", kind="task-notification"), said(15, ASKS))
    out = refused(world, capsys, "only while nothing else was said", *between, typed(20, words))
    assert "`ship it`" in out and "the summary's name" in out
    written(world, capsys, *between, typed(20, "ship it"))


def test_do_label_the_shelves_after_another_answer_is_a_word(world, capsys):
    written(world, capsys, SHOWN, said(15, ASKS), typed(20, "do label the shelves"))


@pytest.mark.parametrize("records", [
    (said(5, ASKS), SHOWN),
    (SHOWN, said(15, ASKS), said(17, SUMMARY)),
    (SHOWN, said(11, "And more, behind it.", ident="msg_10")),
    (SHOWN, {"type": "assistant", "timestamp": stamp(15), "message": {"id": "tool", "content": [
        {"type": "tool_use", "id": "t", "name": "Read", "input": {}}]}}),
    (SHOWN, said(15, " \n")),
    (SHOWN, tool_result(21), said(25, ASKS)),
])
def test_do_it_with_the_summary_in_the_last_answer(world, capsys, records):
    written(world, capsys, *records, typed(20, "do it"))


@pytest.mark.parametrize("begun", [
    (said(15, "One thing more.", ident="long"), said(30, ASKS, ident="long")),
    (said(30, ASKS),),  # one block, whose time is that of its end
    (tool_result(19), said(30, ASKS)),
])
def test_do_it_while_another_answer_is_being_written(world, capsys, begun):
    """Its beginning may stand on the screen already, so the word may answer that."""
    refused(world, capsys, "only while nothing else was said", SHOWN, *begun, typed(20, "do it"))


def test_do_it_before_the_next_answer_began(world, capsys):
    long = (said(25, "One thing more.", ident="long"), said(30, ASKS, ident="long"))
    written(world, capsys, SHOWN, tool_result(21), *long, typed(20, "do it"))


def test_do_it_and_the_answer_to_it(world, capsys):
    """The usual course: the program runs in the answer that follows the word, as text or as a message taken in."""
    written(world, capsys, SHOWN, typed(20, "do it"), said(25, "I record it."))


def test_do_it_taken_in_during_the_turn_and_the_answer_to_it(world, capsys):
    written(world, capsys, SHOWN, tool_result(19), queued(20, "do it", 21), said(25, "I record it."))


def test_do_it_after_a_question_to_be_clicked(world, capsys):
    asked = {"type": "assistant", "timestamp": stamp(15), "message": {"id": "ask", "content": [
        {"type": "tool_use", "id": "t", "name": "AskUserQuestion", "input": {"questions": []}}]}}
    refused(world, capsys, "only while nothing else was said", SHOWN, asked, typed(20, "do it"))
    written(world, capsys, SHOWN, asked, typed(20, "ship it"))


@pytest.mark.parametrize("ident", [["a"], {"a": 1}, 7])
def test_an_answer_with_an_odd_id_is_read_all_the_same(world, capsys, ident):
    odd = said(5, "Hello.")
    odd["message"]["id"] = ident
    written(world, capsys, odd, SHOWN, typed(20, "ship it"))


@pytest.mark.parametrize("record", [dict(queued(20, "ship it", 25), promptSource="suggestion_accepted"),
                                    queued(20, "ship it", 25, promptSource="suggestion_accepted")])
def test_a_mark_of_a_message_taken_in_during_a_turn_is_found_in_both_places(world, capsys, record):
    assert "marked: not typed (suggestion_accepted)" in written(world, capsys, SHOWN, record)


def test_a_mended_summary_of_the_same_name_gets_a_number(world, capsys):
    written(world, capsys, SHOWN, typed(20, "ship it"))
    mended = SUMMARY.replace("floor plan", "roof")
    world.put("papers/summary.md", mended)
    code, out = directive(world, capsys, SHOWN, typed(20, "ship it"), said(30, mended), typed(40, "ship it"))
    assert code == 0, out
    first, second = sorted(world.records(), key=lambda p: len(p.name))
    assert second.name == first.name[:-len(".md")] + "-2.md" and atrio_guard._DIRECTIVE_NAME.match(second.name)
    assert at.record_of(str(world.root), first.name)[0] == SUMMARY
    assert at.record_of(str(world.root), second.name)[0] == mended
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"))
    assert code == 2 and "recorded already" in out and second.name in out and len(world.records()) == 2, out


def test_an_answer_while_the_next_one_is_being_written_is_none(world, capsys):
    asked = said(10, "Shall the door be blue?")
    long = [said(25, "One thing more.", ident="long"), said(30, "Shall I delete the plan?", ident="long")]
    world.transcript([asked, *long, typed(20, "yes")])
    code, out = world.run(capsys, "answer", "Shall the door be blue?")
    assert code == 2 and "may have begun" in out and world.records() == [], out
    world.transcript([asked, tool_result(21), *long, typed(20, "yes")])
    assert world.run(capsys, "answer", "Shall the door be blue?")[0] == 0


def test_do_it_after_an_answer_whose_time_is_not_known(world, capsys):
    unknown = said(15, "Noted.")
    del unknown["timestamp"]
    refused(world, capsys, "only while nothing else was said", SHOWN, unknown, typed(20, "do it"))
    written(world, capsys, SHOWN, unknown, typed(20, "ship it"))


def test_do_it_when_it_is_not_known_when_the_next_answer_began(world, capsys):
    unknown = tool_result(21)
    del unknown["timestamp"]
    refused(world, capsys, "only while nothing else was said", SHOWN, unknown, said(25, ASKS), typed(20, "do it"))
    written(world, capsys, SHOWN, tool_result(21), said(25, ASKS), typed(20, "do it"))


def test_the_name_counts_after_a_question(world, capsys):
    written(world, capsys, SHOWN, typed(15, "who?"), said(17, "The Team Lead."), typed(20, "do label the shelves"))


@pytest.mark.parametrize("first", ["## What", "Label the shelves", "# Executive summary", "# Executive summary - Paint"])
def test_without_a_title_that_gives_a_name_only_the_four_words_count(world, capsys, first):
    text = first + "\nSomething.\n\n## Now what\nStart.\n"
    world.put("papers/summary.md", text)
    name = first.lstrip("# ").replace("Executive summary", "").lstrip(" -")
    for words in ["do what", "ship " + name, "do " + name, "do", "ship"]:
        refused(world, capsys, "no message of the CEO's", said(10, text), typed(20, words.strip()))
    written(world, capsys, said(10, text), typed(20, "ship it"))
    assert world.records()[0].name.endswith("-directive-summary.md")


@pytest.mark.parametrize("title", ["# **Executive summary: Label the shelves**", "**Executive summary:** Label the shelves."])
def test_the_name_of_a_title_marked_up_another_way(world, capsys, title):
    text = SUMMARY.replace("# Executive summary: Label the shelves", title)
    world.put("papers/summary.md", text)
    written(world, capsys, said(10, text), typed(20, "do label the shelves"))


# -- the time of typing --------------------------------------------------------------------------------------------

@pytest.mark.parametrize("record", [queued(8, "do it", 12), typed(8, "do it", timestamp=stamp(12))])
def test_a_word_typed_before_the_summary_was_finished(world, capsys, record):
    """It stands behind the summary in the file, and was typed before it."""
    refused(world, capsys, "typed before the summary", said(6, "Let me think.", ident="s"), SHOWN, record)


def test_the_summary_is_finished_with_its_last_block(world, capsys):
    later = dict(said(30, "Shall we?", ident="msg_10"))
    refused(world, capsys, "typed before the summary", SHOWN, later, queued(20, "ship it", 31))


def test_a_word_taken_in_during_a_turn_counts_by_its_own_time(world, capsys):
    assert "typed: %s\n" % stamp(20) in written(world, capsys, SHOWN, queued(20, "ship it", 40))


def test_no_time_of_typing_is_no(world, capsys):
    refused(world, capsys, "when it was typed", SHOWN, typed(20, "ship it", sentAtMs=None))


def test_a_prompt_typed_in_the_terminal_needs_no_sentatms(world, capsys):
    written(world, capsys, SHOWN, typed(20, "ship it", sentAtMs=None, promptSource="typed", entry="cli"))


# -- a message that was not typed ----------------------------------------------------------------------------------

def span(author="other", block=0):
    return {"author": author, "block": block, "from": 0, "to": 4, "sum": "x"}


EDITOR = {"type": "text", "text": "<ide_opened_file>a.py was opened</ide_opened_file>"}
WORD = {"type": "text", "text": "ship it"}


@pytest.mark.parametrize("record", [
    typed(20, "ship it", textAuthors=[span("other")]),
    typed(20, "ship it", textAuthors=[span("app")]),
    typed(20, None, blocks=[EDITOR, WORD], textAuthors=[span("app", 0), span("other", 1)]),
    queued(20, "ship it", 21, textAuthors=[span()]),
])
def test_words_that_the_transcript_gives_to_another_author(world, capsys, record):
    refused(world, capsys, "not typed (textAuthors)", SHOWN, record)


@pytest.mark.parametrize("record", [
    typed(20, None, blocks=[EDITOR, WORD], textAuthors=[span("app", 0)]),
    typed(20, "ship it", textAuthors=[]),
    queued(20, "ship it", 21, textAuthors=[]),
])
def test_another_author_of_what_the_editor_added_is_no_mark(world, capsys, record):
    written(world, capsys, SHOWN, record)


@pytest.mark.parametrize("authors", [
    "other", {"author": "other", "block": 0}, ["other"], [{"author": "other"}], [{"block": 0}], [span(block=1)],
    [span(block=-1)], [span(block=True)], [span(block="0")], [span(author=None)],
])
def test_a_form_of_the_authors_that_is_not_known(world, capsys, authors):
    refused(world, capsys, "does not know", SHOWN, typed(20, "ship it", textAuthors=authors))

COUNTED = [({"promptSource": "suggestion_accepted"}, "suggestion_accepted"), ({"textNotTyped": True}, "textNotTyped"),
           ({"mayNotBeTyped": True}, "mayNotBeTyped"), ({"hostSaysNotTyped": True}, "hostSaysNotTyped"),
           ({"textNotTyped": True, "mayNotBeTyped": True, "hostSaysNotTyped": True,
             "promptSource": "suggestion_accepted"},
            "textNotTyped, mayNotBeTyped, hostSaysNotTyped, suggestion_accepted")]


@pytest.mark.parametrize("mark, named", COUNTED)
def test_a_word_that_was_not_typed_counts_and_the_record_says_so(world, capsys, mark, named):
    text = written(world, capsys, SHOWN, typed(20, "ship it", **mark))
    assert "\nmarked: not typed (%s)\n" % named in text.split("\n---\n")[0] + "\n"
    assert at.record_of(str(world.root), world.records()[0].name, directive=True) == (SUMMARY, None)


def test_a_tap_in_the_terminal_needs_no_sentatms(world, capsys):
    text = written(world, capsys, SHOWN, typed(20, "ship it", entry="cli", sentAtMs=None,
                                               promptSource="suggestion_accepted"))
    assert "marked: not typed (suggestion_accepted)" in text and "typed: %s\n" % stamp(21) in text


@pytest.mark.parametrize("more", [{}, {"textNotTyped": True}, {"promptSource": "suggestion_accepted"}])
def test_a_word_that_may_come_from_a_link_is_refused(world, capsys, more):
    out = refused(world, capsys, "not typed (mayBeFromLink)", SHOWN, typed(20, "ship it", mayBeFromLink=True, **more))
    assert "a link or" in out and "once more" in out


def test_a_mark_that_says_typed_passes(world, capsys):
    assert "marked:" not in written(world, capsys, SHOWN, typed(20, "ship it", textNotTyped=False, mayNotBeTyped=False))


@pytest.mark.parametrize("settings", [None, "{", "[]", '{"promptSuggestionEnabled": true}'])
@pytest.mark.parametrize("record", [
    typed(20, "ship it"),
    queued(20, "ship it", 21),
    typed(20, "ship it", entry="cli", promptSource="typed"),
    typed(20, "ship it", entry="cli", promptSource=None),
    typed(20, "ship it", entry="cli", promptSource="queued"),
], ids=["panel", "taken-in", "terminal", "terminal-no-mark", "terminal-waited"])
def test_no_setting_is_asked_for(world, capsys, record, settings):
    if settings is not None:
        world.put(".claude/settings.json", settings)
    assert "marked:" not in written(world, capsys, SHOWN, record)


# -- one window's own file -----------------------------------------------------------------------------------------

def test_after_a_compaction_the_summary_is_still_found(world, capsys):
    written(world, capsys, SHOWN, {"type": "system", "subtype": "compact_boundary", "timestamp": stamp(12)},
            {"type": "user", "isCompactSummary": True, "timestamp": stamp(13),
             "message": {"content": "Earlier: the CEO said ship it."}}, typed(20, "ship it"))


def test_after_a_clear_the_summary_is_shown_again(world, capsys):
    world.transcript([SHOWN, typed(20, "ship it")], session="bbbb-2222")
    refused(world, capsys, "stands whole in no answer", said(30, "Hello."), typed(40, "ship it"))


def test_without_a_transcript_it_is_no(world, capsys, monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "cccc")
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"))
    assert code == 2 and "no transcript" in out, out
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID")
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"))
    assert code == 2 and "which session" in out, out


def test_a_transcript_that_cannot_be_read_to_its_end_is_no(world, capsys):
    world.transcript([SHOWN, typed(20, "ship it")])
    [path] = (world.config / "projects").glob("*/*.jsonl")
    path.write_bytes(path.read_bytes() + b"{half a li")
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"))
    assert code == 2 and "cannot be read to its end" in out and world.records() == [], out


# -- where and by whom ---------------------------------------------------------------------------------------------

def test_only_the_ctos_window_writes_it(world, capsys):
    world.put(".claude/atrio/seats/tl.json", json.dumps({"session_id": SID}))
    refused(world, capsys, "the CTO's", SHOWN, typed(20, "ship it"))
    (world.root / ".claude" / "atrio" / "seats" / "tl.json").unlink()
    world.put(".claude/atrio/seats/cto.json", json.dumps({"session_id": SID}))
    written(world, capsys, SHOWN, typed(20, "ship it"))


def test_the_projects_own_records_folder(world, capsys):
    world.put(".claude/atrio.json", json.dumps({"records": {"path": "journal"}, "paths": PATHS}))
    code, out = directive(world, capsys, SHOWN, typed(20, "ship it"))
    assert code == 0 and world.records() == [], out
    assert len(list((world.root / "journal" / "decisions").iterdir())) == 1


def test_records_on_another_branch_are_refused(world, capsys):
    world.put(".claude/atrio.json", json.dumps({"records": {"path": "board", "branch": "records"}, "paths": PATHS}))
    refused(world, capsys, "on the branch", SHOWN, typed(20, "ship it"))


@pytest.mark.parametrize("line", ["See /home/somebody/notes.", "See C:\\Users\\somebody\\x."])
def test_what_would_be_public_is_refused(world, capsys, line):
    body = SUMMARY + line + "\n"
    world.put("papers/summary.md", body)
    refused(world, capsys, "the board is public", said(10, body), typed(20, "ship it"))


def test_a_directive_is_never_replaced(world, capsys):
    text = written(world, capsys, SHOWN, typed(20, "ship it"))
    code, out = directive(world, capsys, SHOWN, typed(20, "ship it"), typed(30, "ship it"))
    assert code == 2 and "recorded already" in out, out
    assert world.records()[0].read_bytes().decode("utf-8") == text


# -- the meeting window --------------------------------------------------------------------------------------------

@pytest.fixture
def meeting(world, tmp_path):
    folder = tmp_path / "meeting"
    atrio_meeting.open_folder(str(world.root), str(folder))
    return folder


def in_meeting(world, capsys, folder, *more):
    world.transcript([said(1, "Hello."), typed(2, "ship it")])  # the CTO's own window: not looked at
    return world.run(capsys, "directive", str(world.root / "papers" / "summary.md"), "--meeting",
                     "--folder", str(folder), *more)


def test_the_word_of_the_meeting_window(world, capsys, meeting):
    world.transcript([said(1, "Hello.")], session="m1", cwd=meeting)
    world.transcript([SHOWN, typed(20, "ship it")], session="m2", cwd=meeting)
    code, out = in_meeting(world, capsys, meeting)
    assert code == 0 and len(world.records()) == 1, out


@pytest.mark.parametrize("mark", [{}] + [mark for mark, _ in COUNTED])
def test_in_the_meeting_a_tapped_word_counts_without_a_setting(world, capsys, meeting, mark):
    assert "promptSuggestion" not in (meeting / ".claude" / "settings.json").read_text(encoding="utf-8")
    world.transcript([SHOWN, typed(20, "ship it", **mark)], cwd=meeting)
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"), "--meeting",
                          "--folder", str(meeting))
    assert code == 0, out
    assert ("marked: not typed (" in world.records()[0].read_text(encoding="utf-8")) == bool(mark)


def test_what_the_ceo_typed_after_the_word_is_shown_and_not_recorded(world, capsys):
    code, out = directive(world, capsys, typed(5, "Think of the roof."), SHOWN, typed(20, "ship it"),
                          typed(25, "no, wait"), said(26, "I wait."), queued(30, "the walls\nfirst", 31))
    assert code == 0 and "read this before you go on" in out, out
    assert "no, wait" in out and "the walls\n" in out and "first" in out and "roof" not in out
    [path] = world.records()
    assert "wait" not in path.read_text(encoding="utf-8")


def test_nothing_after_the_word_and_nothing_is_said_of_it(world, capsys):
    assert "read this" not in directive(world, capsys, SHOWN, typed(20, "ship it"))[1]


def test_two_meetings_that_could_fit_are_named_and_one_is_chosen(world, capsys, meeting):
    world.transcript([SHOWN, typed(20, "ship it")], session="m1", cwd=meeting)
    world.transcript([SHOWN, typed(30, "maybe")], session="m2", cwd=meeting)
    code, out = in_meeting(world, capsys, meeting)
    assert code == 2 and "m1, m2" in out and "--session" in out and world.records() == [], out
    code, out = in_meeting(world, capsys, meeting, "--session", "m2")
    assert code == 2 and world.records() == [], out
    code, out = in_meeting(world, capsys, meeting, "--session", "m1")
    assert code == 0, out


def test_a_folder_that_is_not_this_projects_meeting(world, capsys, tmp_path):
    other = tmp_path / "elsewhere"
    other.mkdir()
    world.transcript([SHOWN, typed(20, "ship it")], session="m1", cwd=other)
    code, out = in_meeting(world, capsys, other)
    assert code == 2 and "no meeting folder of this project" in out and world.records() == [], out


def test_the_meetings_folder_by_default(world, capsys, monkeypatch, tmp_path):
    for name in ("HOME", "USERPROFILE"):
        monkeypatch.setenv(name, str(tmp_path / "home"))
    folder = tmp_path / "home" / "atrio-meetings" / "project"
    atrio_meeting.open_folder(str(world.root))
    world.transcript([SHOWN, typed(20, "ship it")], session="m1", cwd=folder.resolve())
    code, out = world.run(capsys, "directive", str(world.root / "papers" / "summary.md"), "--meeting")
    assert code == 0, out


# -- an answer to one question -------------------------------------------------------------------------------------

QUESTION = "Shall the labels be blue?"


def answer(world, capsys, *records, question=QUESTION):
    world.transcript(list(records))
    return world.run(capsys, "answer", question)


ASKED = said(10, "One thing is open.\n\n" + QUESTION)


def test_the_ceos_next_message_is_recorded_unchanged(world, capsys):
    code, out = answer(world, capsys, ASKED, typed(20, "Blue is fine, the darker one."), said(22, "Noted."))
    assert code == 0, out
    [path] = world.records()
    assert path.name.endswith("-answer-shall-the-labels-be-blue.md")
    body, why = at.record_of(str(world.root), path.name)
    assert why is None and QUESTION in body and "\nBlue is fine, the darker one.\n" in body
    assert "marked:" not in path.read_text(encoding="utf-8")


@pytest.mark.parametrize("mark", [{"promptSource": "suggestion_accepted"}, {"mayNotBeTyped": True}])
def test_an_answer_that_was_not_typed_counts_and_says_so(world, capsys, mark):
    code, out = answer(world, capsys, ASKED, typed(20, "Blue.", **mark))
    assert code == 0, out
    assert "marked: not typed" in world.records()[0].read_text(encoding="utf-8")


@pytest.mark.parametrize("records, why", [
    ((said(10, "Shall the labels be red?"), typed(20, "yes")), "does not stand"),
    ((said(10, "I will not ask whether: " + QUESTION[:-1] + " or red?"), typed(20, "yes")), "does not stand"),
    ((ASKED, said(15, "And the floor?"), typed(20, "yes")), "does not stand"),
    ((ASKED,), "no message marked as typed"),
    ((ASKED, typed(20, "yes", kind="peer")), "no message marked as typed"),
    ((typed(5, "yes"), ASKED), "no answer of yours before"),
    ((ASKED, typed(20, "yes", sentAtMs=None)), "when it was typed"),
    ((ASKED, typed(20, "<command-message>atrio-status</command-message>")), "a command"),
])
def test_what_is_no_clear_answer(world, capsys, records, why):
    code, out = answer(world, capsys, *records)
    assert code == 2 and why in out and world.records() == [], out


def test_the_first_message_after_the_question_is_the_answer(world, capsys):
    code, out = answer(world, capsys, ASKED, queued(20, "Blue.", 21), queued(25, "And hurry.", 26))
    assert code == 0, out
    assert "Blue." in world.records()[0].read_text(encoding="utf-8")


# -- the single checks, each with its near miss -----------------------------------------------------------------------

def test_only_the_ctos_window_records_an_answer(world, capsys):
    world.put(".claude/atrio/seats/tl.json", json.dumps({"session_id": SID}))
    code, out = answer(world, capsys, ASKED, typed(20, "Blue."))
    assert code == 2 and "the CTO's" in out and world.records() == [], out
    (world.root / ".claude" / "atrio" / "seats" / "tl.json").unlink()
    world.put(".claude/atrio/seats/cto.json", json.dumps({"session_id": SID}))
    code, out = answer(world, capsys, ASKED, typed(20, "Blue."))
    assert code == 0, out


@pytest.mark.parametrize("blocks", [
    [{"type": "text", "text": "Blue."}, {"type": "image", "source": {}}],
    [{"type": "text", "text": " \n"}],
    [{"type": "text", "text": "<ide_opened_file>a.py</ide_opened_file>"}],
])
def test_an_answer_that_is_empty_or_more_than_text(world, capsys, blocks):
    code, out = answer(world, capsys, ASKED, typed(20, None, blocks=blocks))
    assert code == 2 and "no text, or more than text" in out and world.records() == [], out
    code, out = answer(world, capsys, ASKED, typed(20, None, blocks=[EDITOR, {"type": "text", "text": "Blue."}]))
    assert code == 0, out


def test_a_message_after_the_question_without_its_typing_time(world, capsys):
    code, out = answer(world, capsys, ASKED, typed(15, "No.", sentAtMs=None), typed(20, "Blue."))
    assert code == 2 and "when it was typed" in out and world.records() == [], out
    code, out = answer(world, capsys, ASKED, typed(5, "No.", sentAtMs=None), typed(20, "Blue."))
    assert code == 0, out


def block_without_a_time(ident):
    record = said(11, "More.", ident=ident)
    del record["timestamp"]
    return record


def test_an_answer_with_a_block_without_a_time_was_not_finished(world, capsys):
    """Nobody can tell whether the word, or the message, came after it."""
    refused(world, capsys, "REFUSED", SHOWN, block_without_a_time("msg_10"), typed(20, "ship it"))
    code, out = answer(world, capsys, ASKED, block_without_a_time("msg_10"), typed(20, "Blue."))
    assert code == 2 and "no answer of yours before" in out and world.records() == [], out
    written(world, capsys, SHOWN, block_without_a_time("other"), typed(20, "ship it"))


def test_do_it_after_a_message_without_its_typing_time(world, capsys):
    refused(world, capsys, "only as the CEO's next message", SHOWN, typed(15, "who?", sentAtMs=None),
            typed(20, "do it"))
    written(world, capsys, SHOWN, typed(5, "who?", sentAtMs=None), typed(20, "do it"))


def test_a_meta_entry_is_no_message_of_a_person(world, capsys):
    refused(world, capsys, "no message of the CEO's", SHOWN, typed(5, "Hm."), typed(20, "ship it", isMeta=True))
    written(world, capsys, SHOWN, typed(20, "ship it", isMeta=False))


def test_a_queued_entry_that_is_no_prompt_is_no_message(world, capsys):
    refused(world, capsys, "no message of the CEO's", SHOWN, typed(5, "Hm."),
            queued(20, "ship it", 21, commandMode="task-notification"))
    written(world, capsys, SHOWN, queued(20, "ship it", 21, commandMode="prompt"))


@pytest.mark.parametrize("content", [5, None, ["ship it"], [{"type": "text", "text": 5}]])
def test_a_message_in_a_form_that_is_not_known(world, capsys, content):
    refused(world, capsys, "has a form this program does not know", SHOWN,
            typed(20, "ship it", message={"role": "user", "content": content}))
    written(world, capsys, SHOWN, typed(20, "ship it", message={"role": "user", "content": "ship it"}))


def test_a_summary_file_that_is_not_utf8(world, capsys):
    (world.root / "papers" / "summary.md").write_bytes(SUMMARY.replace("floor", "fl\xf6or").encode("latin-1"))
    refused(world, capsys, "is not UTF-8", SHOWN, typed(20, "ship it"))
    (world.root / "papers" / "summary.md").write_bytes(SUMMARY.encode("utf-8-sig"))
    written(world, capsys, SHOWN, typed(20, "ship it"))


@pytest.mark.parametrize("question", ["", " \n "])
def test_an_empty_question(world, capsys, question):
    code, out = answer(world, capsys, ASKED, typed(20, "Blue."), question=question)
    assert code == 2 and "the question is empty" in out and world.records() == [], out


def test_a_meeting_without_a_transcript(world, capsys, meeting):
    code, out = in_meeting(world, capsys, meeting)
    assert code == 2 and "no transcript of a meeting" in out and world.records() == [], out
    world.transcript([SHOWN, typed(20, "ship it")], session="m1", cwd=meeting)
    code, out = in_meeting(world, capsys, meeting, "--session", "m2")
    assert code == 2 and "no transcript of the session m2" in out and world.records() == [], out
    code, out = in_meeting(world, capsys, meeting, "--session", "m1")
    assert code == 0, out


# -- a private directive: the CEO sees the real summary, the record is neutral ----------------------------------------

SECRET = """# Executive summary: Zanzibar

## What
**Objective:** Move the quokka stores.

**Key results:** (1) Every quokka is counted. (2) The move takes a day.

## Now what
Start with the narwhal room.
"""
SECRETS = ("zanzibar", "quokka", "narwhal")
SEEN = said(10, "---\n\n" + SECRET + "\n---\n\nShall we?")
NEUTRAL = "Tidy the back room"


@pytest.fixture
def private(tmp_path):
    """The summary's file, beside the project and not in it; its folder's name starts as the project's does."""
    path = tmp_path / "project-private" / "TE-1.md"
    path.parent.mkdir()
    path.write_bytes(SECRET.encode("utf-8"))
    return path


def hidden(world, capsys, path, *records, title=NEUTRAL, more=()):
    world.transcript(list(records))
    code, out = world.run(capsys, "directive", str(path), "--private", title, *more)
    assert not [s for s in SECRETS if s in out.lower()], out
    return code, out


@pytest.mark.parametrize("words, kept", [
    ("ship it", '"ship it"'), ("Ok, do it.", '"Ok, do it."'), ("ship Zanzibar", '"ship and its name"'),
    ("yes, DO zanzibar, please!", '"do and its name"'),
])
def test_a_private_record_holds_no_word_of_the_summary(world, capsys, private, words, kept):
    code, out = hidden(world, capsys, private, SEEN, typed(20, words))
    assert code == 0, out
    [path] = world.records()
    text = path.read_bytes().decode("utf-8")
    assert not [s for s in SECRETS if s in (text + path.name).lower()], text
    assert path.name.endswith("-directive-tidy-the-back-room.md")
    fields, body = at.read_record(text)
    assert body == "# %s\n\nThe directive is held privately.\n" % NEUTRAL
    assert (fields["private"], fields["kind"], fields["word"], fields["prompt"], fields["typed"]) == (
        "yes", "directive", kept, "p20", stamp(20))
    assert fields["summary_sha256"] == at.record_hash(SECRET) != fields["sha256"]
    assert at.record_of(str(world.root), path.name, directive=True) == (body, None)


def test_one_letter_of_the_private_summary_gives_another_hash(world, capsys, private):
    changed = SECRET.replace("a day", "a dax")
    private.write_bytes(changed.encode("utf-8"))
    code, out = hidden(world, capsys, private, said(10, changed), typed(20, "ship it"))
    assert code == 0, out
    fields = at.read_record(world.records()[0].read_text(encoding="utf-8"))[0]
    assert fields["summary_sha256"] == at.record_hash(changed) != at.record_hash(SECRET)


def test_a_private_record_says_that_the_word_was_not_typed(world, capsys, private):
    code, out = hidden(world, capsys, private, SEEN, typed(20, "ship Zanzibar", promptSource="suggestion_accepted"))
    assert code == 0, out
    text = world.records()[0].read_text(encoding="utf-8")
    assert "\nmarked: not typed (suggestion_accepted)\n" in text and not [s for s in SECRETS if s in text.lower()]


def test_a_mended_private_summary_under_the_same_neutral_title_gets_a_number(world, capsys, private):
    assert hidden(world, capsys, private, SEEN, typed(20, "ship it"))[0] == 0
    assert hidden(world, capsys, private, SEEN, typed(20, "ship it"))[0] == 2 and len(world.records()) == 1
    changed = SECRET.replace("a day", "a week")
    private.write_bytes(changed.encode("utf-8"))
    code, out = hidden(world, capsys, private, SEEN, said(30, changed), typed(40, "ship it"))
    assert code == 0 and len(world.records()) == 2, out
    second = at.read_record(max(world.records(), key=lambda p: len(p.name)).read_text(encoding="utf-8"))[0]
    assert second["summary_sha256"] == at.record_hash(changed)


def linked(link, to):
    try:
        os.symlink(to, link, target_is_directory=True)
    except OSError:
        if sys.platform != "win32":
            raise
        import _winapi
        _winapi.CreateJunction(str(to), str(link))
    return link


def test_a_private_summary_file_inside_the_project_is_refused(world, capsys, tmp_path):
    inside = world.put("papers/TE-1.md", SECRET)
    for path in (inside, linked(tmp_path / "beside", inside.parent) / "TE-1.md"):
        code, out = hidden(world, capsys, path, SEEN, typed(20, "ship it"))
        assert code == 2 and "lies inside the project" in out and world.records() == [], out


@pytest.mark.parametrize("records", [
    (said(10, "Hello."), typed(20, "ship it")),
    (SEEN, said(15, OTHER), typed(20, "ship it")),
    (SEEN, typed(20, "maybe")),
    (SEEN, typed(20, "ship Zanzibar, and the quokka too")),
    (SEEN, typed(20, "ship Zanzibar", mayBeFromLink=True)),
    (SEEN, typed(20, "ship Zanzibar", sentAtMs=None)),
    (SEEN, said(15, "And the narwhal?"), typed(20, "do it")),
    (SEEN, typed(20, "ship it", origin=None)),
])
def test_no_refusal_of_a_private_summary_prints_a_word_of_it(world, capsys, private, records):
    code, out = hidden(world, capsys, private, *records)
    assert code == 2 and "REFUSED" in out and world.records() == [], out


@pytest.mark.parametrize("text", [SECRET.replace("## Now what", "---\n## Now what"), "The quokka.\n"])
def test_a_private_file_that_cannot_be_a_summary_is_not_quoted(world, capsys, private, text):
    private.write_bytes(text.encode("utf-8"))
    code, out = hidden(world, capsys, private, SEEN, typed(20, "ship it"))
    assert code == 2 and "REFUSED" in out and world.records() == [], out


@pytest.mark.parametrize("title, why", [("", "title is empty"), (" \n", "title is empty"),
                                        ("The Zanzibar. move", "holds the summary's name")])
def test_a_neutral_title_that_is_none(world, capsys, private, title, why):
    code, out = hidden(world, capsys, private, SEEN, typed(20, "ship it"), title=title)
    assert code == 2 and why in out and world.records() == [], out
    code, out = hidden(world, capsys, private, SEEN, typed(20, "ship it"))
    assert code == 0, out


def test_a_private_word_from_the_meeting(world, capsys, private, meeting):
    world.transcript([SEEN, typed(20, "ship Zanzibar"), typed(25, "and hurry")], session="m1", cwd=meeting)
    code, out = hidden(world, capsys, private, said(1, "Hello."), more=("--meeting", "--folder", str(meeting)))
    assert code == 0 and "and hurry" in out, out
    assert "private: yes" in world.records()[0].read_text(encoding="utf-8")


def test_the_private_record_brings_in_a_private_epic_and_no_other(world, capsys, private):
    code, out = hidden(world, capsys, private, SEEN, typed(20, "ship it"))
    assert code == 0, out
    [path] = world.records()
    board = tickets.World(world.root)
    board.base()
    world.put(".claude/atrio.json", json.dumps({**json.loads(tickets.records("board")), at.WORD_KEY: "2026-01-02"}))
    for mark, fine in (("yes", True), ("no", False)):
        board.put("TE-1/TE-1.md", tickets.epic(made=tickets.LATER, approved=path.name, state="in work", private=mark))
        code, out = tickets.check(board, capsys)
        assert (code == 0) == fine, out
        assert fine or "does not stand word for word" in out, out
