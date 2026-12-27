"""Tests for tools/atrio_asks.py, the CEO's asks as files (item 179). Each test builds a throwaway project; every
amount of money and every word of "his" here is invented."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_asks as aa  # noqa: E402
import atrio_check as ck  # noqa: E402
import atrio_log  # noqa: E402
import merge  # noqa: E402
import test_atrio_check_board as tb  # noqa: E402  (put, init, commit)

put = tb.put
ASKS = "board/decisions/asks"
PAGE = ("# Board\n\n## Decisions waiting\n\nEverything that needs the CEO.\n\n%s\nAnswered: an old one, in a line of its "
        "own.\n\n## Next for the CEO\n\n## Refresh time\n\n2026-12-23 09:00\n")


@pytest.fixture(autouse=True)
def _no_session(monkeypatch, tmp_path):
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))


@pytest.fixture
def project(tmp_path):
    root = tmp_path / "proj"
    for part in ("objects", "refs"):  # the least that git takes for a repository, with no commit yet
        (root / ".git" / part).mkdir(parents=True)
    put(root, ".git/HEAD", "ref: refs/heads/main\n")
    config = {"paths": {"code": [], "docs": ["board/**"], "ceo_gated": [], "governing": [".claude/**"]},
              "write_allowlist": {"demo-cto": ["board/**"], "demo-tl": []}}
    put(root, ".claude/atrio.json", json.dumps(config))
    put(root, "board/BOARD.md", PAGE % "")
    return root


def run(root, capsys, *args):
    code = aa.main(list(args) + ["--project", str(root)])
    got = capsys.readouterr()
    return code, got.out + got.err


def text(root, n):
    return (root / ASKS / ("CEO-%d.md" % n)).read_text(encoding="utf-8")


def page(root):
    return (root / "board/BOARD.md").read_text(encoding="utf-8")


def ask(n, kind="decision", state="open", rev=1, short=None, blocks="no", private="no", more="", closed=""):
    hidden = private == "yes"
    title = aa.PRIVATE_TITLE if hidden else {"decision": "May we do thing %d?" % n, "input": "Tell us thing %d." % n,
                                             "action": "Do thing %d." % n}[kind]
    options = {"decision": "- A: Yes. It goes out.\n- B: No.", "input": "Your own words.", "action": "- A: Done."}[kind]
    parts = {"Why it matters": "It matters. A lot.", "Options": options,
             "Recommended": "Nothing." if kind == "input" else "A: it is ready.",
             "Waits for it": "The release waits.", "Goes on without it": "Nothing."}
    if hidden:
        parts = dict.fromkeys(parts, "Private.")
        parts["Options"] = "- A: Private.\n- B: Private."
        short = "private"
    head = ["---", "kind: ask", "id: CEO-%d" % n, "rev: %d" % rev, "short: %s" % (short or "thing %d" % n),
            "type: %s" % kind, "state: %s" % state, "request: none", "blocks: %s" % blocks, "private: %s" % private,
            "asked: 2026-12-23 09:50"] + ([closed] if closed else []) + ["---", "# %s" % title]
    return "\n".join(head + ["\n## %s\n%s" % p for p in parts.items()]) + "\n" + more


def filed(root, capsys, *asks):
    for n, body in asks:
        put(root, "%s/CEO-%d.md" % (ASKS, n), body)
    assert run(root, capsys, "check", "--write")[0] == 0


def message(entries, project_name="demo", count=None, seen=1):
    body = "".join(entries)
    return "CEO answers (%s): %d of %d open\n%s" % (
        project_name, len(entries) if count is None else count, seen, body)


def answers(root, msg):
    put(root.parent, "answers.txt", msg)
    return str(root.parent / "answers.txt")


def snap(root):
    return tb.snap(root.parent)


# -- 1: the six commands

def test_there_are_the_six_commands_and_no_others():
    subs = next(a for a in aa._parser()._actions if a.dest == "command")
    assert sorted(subs.choices) == ["check", "close", "line", "new", "reopen", "take"]
    assert aa.main(["run", "--project", "."]) == 2


def test_line_says_none_then_blocking_first_then_by_number_and_leaves_closed_ones_out(project, capsys):
    assert run(project, capsys, "line") == (0, "Open asks: none.\n")
    closed = ask(3, state="answered", closed="closed: 2026-12-23 10:00", more="\n## Answer\nChoice: B\n")
    filed(project, capsys, (1, ask(1)), (2, ask(2, blocks="yes")), (3, closed), (10, ask(10)))
    assert run(project, capsys, "line")[1] == "Open asks: CEO-2 thing 2 (blocks work); CEO-1 thing 1; CEO-10 thing 10.\n"


def test_an_ask_that_cannot_be_read_is_never_left_out_of_the_line(project, capsys):
    put(project, ASKS + "/CEO-4.md", "no front matter here\n")
    assert run(project, capsys, "line")[1] == "Open asks: CEO-4 (cannot be read).\n"


def test_new_takes_the_number_after_the_highest_closed_ones_too_and_never_overwrites(project, capsys):
    closed = ask(7, state="withdrawn", closed="closed: 2026-12-23 09:37", more="\n## Answer\nNot needed.\n")
    filed(project, capsys, (7, closed))
    code, out = run(project, capsys, "new", "input", "which hours suit you")
    assert code == 0 and ASKS + "/CEO-8.md" in out and out.rstrip().endswith("Open asks: CEO-8 which hours suit you.")
    assert "- CEO-8 r1 (no request): which hours suit you, not written yet." in page(project)
    code, out = run(project, capsys, "check")
    assert code == 1 and "template line in angle brackets" in out
    before = text(project, 8)
    with pytest.raises(FileExistsError):
        aa._write(str(project / ASKS / "CEO-8.md"), "other", new=True)
    assert text(project, 8) == before and not list((project / ASKS).glob("*.tmp"))
    assert run(project, capsys, "new", "decision", "one two three four five six seven")[0] == 1


@pytest.mark.parametrize("line, n", [
    ("CEO-1 to CEO-40 are answered.", 41), ("CEO-35 to 40 are answered.", 36), ("CEO-35-40", 36),
    ("Answered: CEO-12, **CEO-40** and _CEO-7_.", 41), ("The next is CEO-41.", 42), ("NEXT IS CEO-41", 42),
    ("CEO-41 is answered; the next is CEO-41.", 42), ("The next\nis **CEO-41**.", 42),
    ("The ask he answers next is CEO-41.", 42), ("CEO-35-CEO-40 are answered.", 41), ("The post-CEO-40 work.", 41),
    ("See 2026-12-20-CEO-40.md", 41), ("see ceo-40", 41), ("CEO-40a", 1), ("CEO-9999", 10000),
    ("- CEO-3: 2027 prices, may we publish them?", 4), ("- CEO-3: 1500 words or fewer?", 4),
    ("Answered: CEO-3, 2026.", 4), ("Fixed for CEO-3, 8104f2a.", 4), ("CEO-3 to 2026-12-23 it waited.", 4),
    ("The brief atrio-ceo-2026-12-11 is done.", 1), ("The brief atrio-ceo-20261211 is done.", 1),
    ("The brief atrio-ceo-20261211-2 is done.", 1), ("atrio-ceo-20261211-2, CEO-40 and CEO-7", 41),
    ("The CEO has 40 asks.", 1)])
def test_new_takes_a_number_above_every_one_the_page_holds(project, capsys, line, n):
    put(project, "board/BOARD.md", PAGE % "" + "\n" + line + "\n")
    code, out = run(project, capsys, "new", "decision", "a new one")
    assert code == 0 and "written %s/CEO-%d.md" % (ASKS, n) in out, out


BESIDE = [chr(c) for c in range(32, 127)] + ["\t", "\n", "\r\n", "\ufeff", "\u00a0", "\u00e9", "\u05d0", "\u2013", "\u2014",
                                             "\u2019", "\u4e00", "\U0001f600"]


def test_a_number_counts_whatever_stands_before_it_unless_a_digit_or_a_letter_follows():
    wrong = [(b, name, a) for b in BESIDE for a in BESIDE for name in ("CEO-40", "ceo-40", "Ceo-40")
             if (40 in aa._used_numbers("x" + b + name + a + "x")) == a.isalpha() and not a.isdigit()]
    assert not wrong
    assert all(aa._used_numbers("CEO-40%dx" % d) == [] and aa._used_numbers("CEO-40%d" % d) == [400 + d] for d in range(10))


@pytest.mark.parametrize("name, body, n", [
    ("CEO-2.md", ask(2, more="\nIt follows CEO-50.\n"), 51), ("CEO-2.md", ask(2, more="\nIt follows CEO-35 to ceo-50.\n"), 51),
    ("CEO-2.md", ask(2).replace("id: CEO-2", "id: CEO-50"), 51), ("old-ceo-50.txt", "no ask\n", 51),
    ("notes.txt", b"\xff\xfe CEO-50 \xe9", 51), ("ceo-2026-12-11.md", "no ask\n", 2)])
def test_new_counts_the_names_and_the_whole_text_of_the_files_in_the_asks_folder(project, capsys, name, body, n):
    put(project, ASKS + "/CEO-1.md", ask(1))
    (project / ASKS / name).write_bytes(body if isinstance(body, bytes) else body.encode("utf-8"))
    code, out = run(project, capsys, "new", "decision", "a new one")
    assert code == 0 and "written %s/CEO-%d.md" % (ASKS, n) in out, out


def test_new_names_its_number_where_the_page_says_which_is_next(project, capsys):
    note = "note: this ask is CEO-%d; bring the page's line"
    assert note % 1 not in run(project, capsys, "new", "decision", "a new one")[1]
    put(project, "board/BOARD.md", PAGE % "An ID is never reused; the next is CEO-41.\n")
    assert note % 42 in run(project, capsys, "new", "decision", "another one")[1]
    assert note % 43 in run(project, capsys, "new", "decision", "a third one")[1]


@pytest.mark.parametrize("kind, letters", [("decision", "AC"), ("decision", "BA"), ("decision", "BC"), ("action", "B")])
def test_options_with_a_gap_or_another_order_are_a_fault(kind, letters):
    options = "\n".join("- %s: Words." % x for x in letters)
    old = "- A: Yes. It goes out.\n- B: No." if kind == "decision" else "- A: Done."
    body = ask(1, kind).replace(old, options).replace("A: it is ready.", "%s: it is ready." % letters[0])
    said = [m for _, m in aa.Ask(body, 1).faults]
    assert len(said) == 1 and said[0].startswith("## Options: "), said


def test_private_in_any_case_makes_a_private_ask(project, capsys):
    assert run(project, capsys, "new", "decision", "Private")[0] == 0
    assert "private: yes" in text(project, 1) and "short: private" in text(project, 1)


@pytest.mark.parametrize("kind", ["decision", "input", "action"])
def test_a_new_private_ask_holds_the_form_and_names_the_private_file(project, capsys, kind):
    code, out = run(project, capsys, "new", kind, "private")
    assert code == 0 and os.path.join("private", "asks", "demo", "CEO-1.md") in out
    assert run(project, capsys, "check") == (0, "ok    asks: no fault\n")
    assert "- CEO-1 r1 (no request): %s. So what: private." % aa.PRIVATE_TITLE in page(project)


def test_the_bullets_are_the_forms_and_other_lines_stay(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2, "input")), (3, ask(3, "action", blocks="yes")))
    lines = page(project).split("\n")
    assert [e for e in lines if e.startswith("- CEO")] == [
        "- CEO-3 r1 (no request): Do thing 3. Recommended: Done. So what: It matters, A lot; it is ready; The "
        "release waits.",
        "- CEO-1 r1 (no request): May we do thing 1? Options: (A) Yes, It goes out, (B) No. Recommended: Yes, It goes "
        "out. So what: It matters, A lot; it is ready; The release waits.",
        "- CEO-2 r1 (no request): Tell us thing 2. So what: It matters, A lot; The release waits."]
    assert "Everything that needs the CEO." in lines and "Answered: an old one, in a line of its own." in lines


def test_bullets_with_no_file_are_kept_while_the_asks_are_moved(project, capsys):
    put(project, "board/BOARD.md", PAGE % "- CEO-1 (no request): a hand bullet.\n- CEO-2: another.\n")
    code, out = run(project, capsys, "new", "decision", "the first one")
    assert code == 0 and "CEO-3.md" in out and "note: the board's bullets name CEO-1, CEO-2" in out
    assert "- CEO-1 (no request): a hand bullet." in page(project) and "- CEO-2: another." in page(project)
    put(project, ASKS + "/CEO-1.md", ask(1))
    run(project, capsys, "check", "--write")
    assert "a hand bullet" not in page(project) and "- CEO-2: another." in page(project)
    code, out = run(project, capsys, "check")
    assert code == 1 and "the bullet CEO-2 has no file" in out


def test_a_hand_line_that_begins_with_an_id_and_is_no_bullet_stays(project, capsys):
    note = "- CEO-1 and CEO-2 wait for the same release."
    put(project, "board/BOARD.md", PAGE % (note + "\n- **CEO-1** (no request): a hand bullet.\n"))
    filed(project, capsys, (1, ask(1)))
    assert note in page(project) and "a hand bullet" not in page(project) and "- CEO-1 r1" in page(project)


def test_crlf_files_stay_crlf(project, capsys):
    for rel, body in ((ASKS + "/CEO-1.md", ask(1)), ("board/BOARD.md", PAGE % "")):
        (project / rel).parent.mkdir(parents=True, exist_ok=True)
        (project / rel).write_bytes(body.replace("\n", "\r\n").encode("utf-8"))
    assert run(project, capsys, "take", answers(project, message(["CEO-1 r1: A\n"])), "--write")[0] == 0
    for rel in (ASKS + "/CEO-1.md", "board/BOARD.md"):
        raw = (project / rel).read_bytes()
        assert raw.count(b"\n") == raw.count(b"\r\n") > 0


# -- 2: the answers message

def test_without_write_take_changes_nothing_and_says_what_would_happen(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    path = answers(project, message(["CEO-1 r1: B\n> Not yet.\n", "CEO-2 r2: A\n"], seen=2))
    before = snap(project)
    code, out = run(project, capsys, "take", path)
    assert snap(project) == before and code == 1
    assert "CEO-1: would be answered: B (No.)" in out and "  > Not yet." in out and "CEO-2: refused" in out


def test_his_words_are_recorded_unchanged_the_message_as_the_panel_copies_it(project, capsys):
    filed(project, capsys, (1, ask(1)), (3, ask(3, rev=2, more="\n## Changes\n- r2 (09:00): B is new.\n")),
          (7, ask(7, "input")))
    words = "> Two  spaces and a trailing one. \n> \n> ## not a heading\n> שלום <ok> \"q\"\n"
    msg = message(["CEO-1 r1: A\n", "CEO-3 r2: B\n" + words, "CEO-7 r1: words\n> Mornings.\n"], seen=3)
    code, out = run(project, capsys, "take", answers(project, msg), "--write")
    assert code == 0, out
    assert "## Answer\nChoice: B, No.\n" + words in text(project, 3)
    assert "## Answer\nChoice: A, Yes. It goes out.\n" in text(project, 1)
    assert "## Answer\nChoice: his own words.\n> Mornings.\n" in text(project, 7)
    assert all("state: answered" in text(project, n) and "\nclosed: 2" in text(project, n) for n in (1, 3, 7))
    assert out.rstrip().endswith("Open asks: none.") and "- CEO" not in page(project)
    assert run(project, capsys, "check")[0] == 0


BAD = [("CEO-9 r1: A\n", "CEO-9: refused: CEO-9 does not exist"),
       ("CEO-2 r1: A\n", "CEO-2 is closed: overtaken 2026-12-23 10:00: Settled by CEO-1."),
       ("CEO-3 r1: A\n", "the ask is at r2 and the answer is for r1: - r2 (09:00): B is new."),
       ("CEO-4 r1: C\n", "CEO-4: refused: C is no option of this ask"),
       ("CEO-5 r1: A\n", "CEO-5: refused: A is no option of this ask"),
       ("CEO-4 r1: words\n", 'no line that begins with "> "'),
       ("CEO-4 r1: a\n", "its line is not"),
       ("CEO-4 r1: A\nand also this\n", "does not begin with"),
       ("CEO-6 r1: A\n", "does not hold the form")]


@pytest.mark.parametrize("entry, reason", BAD, ids=[r for _, r in BAD])
def test_a_bad_entry_is_refused_with_its_reason_and_the_others_are_taken(project, capsys, entry, reason):
    closed = ask(2, state="overtaken", closed="closed: 2026-12-23 10:00", more="\n## Answer\nSettled by CEO-1.\n")
    filed(project, capsys, (1, ask(1)), (2, closed), (3, ask(3, rev=2, more="\n## Changes\n- r2 (09:00): B is new.\n")),
          (4, ask(4)), (5, ask(5, "input")))
    put(project, ASKS + "/CEO-6.md", ask(6).replace("## Goes on without it", "## Else"))
    before = {n: text(project, n) for n in (2, 3, 4, 5, 6)}
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: A\n", entry])), "--write")
    assert code == 1 and reason in out, out
    assert {n: text(project, n) for n in before} == before and "state: answered" in text(project, 1)


def test_an_id_given_twice_takes_neither(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    before = text(project, 1)
    msg = message(["CEO-1 r1: A\n", "CEO-2 r1: A\n", "CEO-1 r1: B\n"])
    code, out = run(project, capsys, "take", answers(project, msg), "--write")
    assert out.count("CEO-1: refused: given twice") == 2 and text(project, 1) == before
    assert "state: answered" in text(project, 2)


@pytest.mark.parametrize("msg, reason", [
    (message(["CEO-1 r1: A\n"], count=2), "was it cut"),
    (message(["CEO-1 r1: A\n"], project_name="other"), 'for the project "other"'),
    ("CEO-1 r1: A\n", "the first line is not"),
    (message(["> words\n", "CEO-1 r1: A\n"], count=1), "before the first entry"),
    (message(["hello\n", "CEO-1 r1: A\n"], count=1), "is no entry")])
def test_of_a_cut_or_foreign_message_nothing_is_taken(project, capsys, msg, reason):
    filed(project, capsys, (1, ask(1)))
    path = answers(project, msg)
    before = snap(project)
    code, out = run(project, capsys, "take", path, "--write")
    assert code == 1 and reason in out and snap(project) == before, out


def test_words_against_the_letter_are_left_open_with_hold(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    path = answers(project, message(["CEO-1 r1: A\n> No, do not.\n", "CEO-2 r1: A\n"]))
    before = text(project, 1)
    assert run(project, capsys, "take", path, "--write", "--hold", "CEO-1")[0] == 0
    assert text(project, 1) == before and "state: answered" in text(project, 2)
    assert "- CEO-1 r1" in page(project)


def test_a_flag_that_names_no_entry_writes_nothing(project, capsys):
    filed(project, capsys, (1, ask(1)))
    path = answers(project, message(["CEO-1 r1: A\n> My hours.\n"]))
    before = snap(project)
    code, out = run(project, capsys, "take", path, "--write", "--private", "CEO-11")
    assert code == 1 and "does not hold" in out and snap(project) == before


def test_an_engine_job_is_named_and_not_run(project, capsys):
    filed(project, capsys, (1, ask(1).replace("asked: 2026-12-23 09:50", "asked: 2026-12-23 09:50\njob: demo-1/2")))
    out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: A\n"])), "--write")[1]
    assert "atrio_engine.py start demo-1 --answer 2 <word>" in out


@pytest.mark.parametrize("flags", [[], ["--write"]], ids=["shown", "written"])
def test_an_option_changed_without_a_new_rev_is_not_answered(project, capsys, flags):
    tb.init(project)
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    tb.commit(project, "ask", "2026-12-23T10:00:00")
    put(project, ASKS + "/CEO-1.md", ask(1).replace("- B: No.", "- B: Delete it."))
    path = answers(project, message(["CEO-1 r1: B\n", "CEO-2 r1: A\n"], seen=2))
    before = text(project, 1)
    code, out = run(project, capsys, "take", path, *flags)
    assert code == 1 and "CEO-1: refused" in out and "raise rev or commit" in out, out
    assert text(project, 1) == before and ("state: answered" in text(project, 2)) == bool(flags)


def slipped(project, capsys):
    """CEO-1 committed, then one option changed with no new rev."""
    tb.init(project)
    filed(project, capsys, (1, ask(1)))
    tb.commit(project, "ask", "2026-12-23T10:00:00")
    put(project, ASKS + "/CEO-1.md", ask(1).replace("- B: No.", "- B: Delete it."))
    return text(project, 1)


def broken_git(monkeypatch, how):
    def answer(args, **_):
        if isinstance(how, Exception):
            raise how
        return subprocess.CompletedProcess(args, how, b"", b"fatal")

    monkeypatch.setattr(aa.atrio_paths, "run_git", answer)


@pytest.mark.parametrize("how", [subprocess.TimeoutExpired("git", 10), FileNotFoundError("git"), 128, 0],
                         ids=["timeout", "absent", "exit-128", "no-reply"])
@pytest.mark.parametrize("command", ["take", "close"])
def test_where_git_does_not_answer_nothing_is_written_without_the_flag(project, capsys, monkeypatch, how, command):
    slipped(project, capsys)
    broken_git(monkeypatch, how)
    put(project.parent, "why.txt", "Yes.\n")
    path = answers(project, message(["CEO-1 r1: B\n"]))
    args = ["take", path, "--write"] if command == "take" else [
        "close", "CEO-1", "answered", "--from", str(project.parent / "why.txt")]
    before = snap(project)
    code, out = run(project, capsys, *args)
    assert code == 1 and "git did not answer" in out and "--not-compared" in out and snap(project) == before, out
    code, out = run(project, capsys, "take", path)
    assert out.count("git did not answer") == 1 and snap(project) == before, out
    code, out = run(project, capsys, *args, "--not-compared")
    assert code == 0 and "note: git did not answer" in out and "state: answered" in text(project, 1), out


def test_an_ask_never_committed_goes_on_with_its_line(project, capsys):
    filed(project, capsys, (1, ask(1)))  # no commit at all
    note = "never committed at this revision, so nothing to compare with: CEO-%d\n"
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: A\n"])), "--write")
    assert code == 0 and note % 1 in out and "state: answered" in text(project, 1), out
    tb.init(project)
    filed(project, capsys, (2, ask(2)))
    tb.commit(project, "ask", "2026-12-23T10:00:00")
    filed(project, capsys, (3, ask(3)))  # beside one that is committed
    path = answers(project, message(["CEO-2 r1: A\n", "CEO-3 r1: A\n"], seen=2))
    code, out = run(project, capsys, "take", path)
    assert code == 0 and note % 3 in out and "git did not answer" not in out, out


@pytest.mark.parametrize("harm", ["ask", "folder", "tree", "commit", "elsewhere", "branch"])
def test_a_damaged_repository_is_no_answer_and_not_never_committed(project, capsys, harm):
    slipped(project, capsys)

    def said(*args):
        return aa.atrio_paths.run_git(args, cwd=project, capture_output=True, text=True, check=True).stdout.strip()

    name = {"ask": "HEAD:%s/CEO-1.md" % ASKS, "folder": "HEAD:" + ASKS, "tree": "HEAD^{tree}", "commit": "HEAD"}.get(harm)
    if name:
        found = said("rev-parse", name)
        thing = project / ".git/objects" / found[:2] / found[2:]
        thing.chmod(0o644)
        thing.unlink()
    else:
        put(project, ".git/" + said("symbolic-ref", "HEAD"), "1" * 40 + "\n" if harm == "elsewhere" else "")
    path, before = answers(project, message(["CEO-1 r1: B\n"])), text(project, 1)
    code, out = run(project, capsys, "take", path, "--write")
    assert code == 1 and "git did not answer" in out and "never committed" not in out and text(project, 1) == before, out


def test_asks_in_a_project_below_the_git_root_are_compared(project, capsys):
    tb.init(project.parent)
    shutil.rmtree(project / ".git")
    filed(project, capsys, (1, ask(1)))
    tb.commit(project.parent, "ask", "2026-12-23T10:00:00")
    path = answers(project, message(["CEO-1 r1: B\n"]))
    assert "note:" not in run(project, capsys, "take", path)[1]
    put(project, ASKS + "/CEO-1.md", ask(1).replace("- B: No.", "- B: Delete it."))
    assert "CEO-1: refused" in run(project, capsys, "take", path)[1]


def test_an_ask_that_changes_while_git_answers_is_not_answered(project, capsys, monkeypatch):
    changed = slipped(project, capsys)
    put(project, ASKS + "/CEO-1.md", ask(1))
    real = aa.atrio_paths.run_git

    def meanwhile(*args, **kwargs):
        done = real(*args, **kwargs)
        put(project, ASKS + "/CEO-1.md", changed)
        return done

    monkeypatch.setattr(aa.atrio_paths, "run_git", meanwhile)
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: B\n"])), "--write")
    assert code == 1 and "CEO-1: not written: its file changed" in out and text(project, 1) == changed, out


def test_close_answered_refuses_a_changed_option_and_the_other_ends_do_not(project, capsys):
    before = slipped(project, capsys)
    put(project.parent, "why.txt", "Yes.\n")
    args = ["--from", str(project.parent / "why.txt")]
    code, out = run(project, capsys, "close", "CEO-1", "answered", *args)
    assert code == 1 and "rev did not" in out and text(project, 1) == before, out
    assert run(project, capsys, "close", "CEO-1", "withdrawn", *args)[0] == 0


def test_a_private_file_that_cannot_be_read_stops_before_the_first_write(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    kept = project.parent / "config/atrio/private/asks/demo/CEO-2.md"
    kept.parent.mkdir(parents=True)
    kept.write_bytes(b"\xff\xfe not UTF-8")
    path = answers(project, message(["CEO-1 r1: A\n", "CEO-2 r1: A\n> Mine.\n"], seen=2))
    before = snap(project)
    code, out = run(project, capsys, "take", path, "--write", "--private", "CEO-2")
    assert code == 1 and "cannot read" in out and "answered" not in out and snap(project) == before, out


def rewritten(project, n=1):
    put(project, "%s/CEO-%d.md" % (ASKS, n), ask(n).replace("It matters. A lot.", "Rewritten meanwhile."))
    return text(project, n)


def test_an_ask_that_changes_while_take_runs_is_not_overwritten(project, capsys, monkeypatch):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    real, seen = aa._answer_of, {}

    def meanwhile(one, *args):
        if one.n == 1:
            seen["new"] = rewritten(project)
        return real(one, *args)

    monkeypatch.setattr(aa, "_answer_of", meanwhile)
    path = answers(project, message(["CEO-1 r1: A\n> Up to $40.\n", "CEO-2 r1: A\n"], seen=2))
    code, out = run(project, capsys, "take", path, "--write", "--private", "CEO-1")
    assert [e for e in out.split("\n") if e.startswith("CEO-")] == [
        "CEO-1: not written: its file changed while this command ran; read it and run again",
        "CEO-2: answered: A (Yes. It goes out.)"] and code == 1, out
    assert text(project, 1) == seen["new"] and "state: answered" in text(project, 2)
    assert not (project.parent / "config").exists() and "- CEO-1 r1" in page(project)


def test_an_ask_that_changes_after_the_private_words_is_not_overwritten(project, capsys, monkeypatch):
    filed(project, capsys, (1, ask(1)))
    real, seen = aa._write, {}

    def meanwhile(path, body, **how):
        real(path, body, **how)
        if how.get("secret"):
            seen["new"] = rewritten(project)

    monkeypatch.setattr(aa, "_write", meanwhile)
    path = answers(project, message(["CEO-1 r1: A\n> Mine.\n"]))
    code, out = run(project, capsys, "take", path, "--write", "--private", "CEO-1")
    assert code == 1 and "CEO-1: not written: its file changed" in out, out
    assert text(project, 1) == seen["new"]


def test_close_does_not_overwrite_an_ask_that_changes_meanwhile(project, capsys, monkeypatch):
    filed(project, capsys, (1, ask(1)))
    real, seen = aa._answer_of, {}

    def meanwhile(*args):
        seen["new"] = rewritten(project)
        return real(*args)

    monkeypatch.setattr(aa, "_answer_of", meanwhile)
    put(project.parent, "why.txt", "Yes.\n")
    code, out = run(project, capsys, "close", "CEO-1", "answered", "--from", str(project.parent / "why.txt"))
    assert code == 1 and "CEO-1: not written: its file changed" in out, out
    assert text(project, 1) == seen["new"]


@pytest.mark.parametrize("args", [["take"], ["take", "--write"], ["close"]], ids=["take", "take-write", "close"])
def test_an_answers_file_inside_the_project_is_refused(project, capsys, args):
    filed(project, capsys, (1, ask(1)))
    put(project, "board/answers.txt", message(["CEO-1 r1: A\n"]))
    path = str(project / "board" / "answers.txt")
    before = snap(project)
    command = ["close", "CEO-1", "answered", "--from", path] if args == ["close"] else ["take", path] + args[1:]
    code, out = run(project, capsys, *command)
    assert code == 1 and "inside the project" in out and snap(project) == before, out


def test_digits_of_another_script_are_no_id(project, capsys):
    filed(project, capsys, (10, ask(10)))
    before = text(project, 10)
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1\u0660 r1: A\n"])), "--write")
    assert code == 1 and "refused" in out and text(project, 10) == before, out
    put(project.parent, "why.txt", "Gone.\n")
    code, out = run(project, capsys, "close", "CEO-1\u0660", "withdrawn", "--from", str(project.parent / "why.txt"))
    assert code == 1 and "is not an ID" in out and text(project, 10) == before, out


# -- 3: the whole proof

def test_the_whole_proof_five_open_three_answered_two_left(project, capsys):
    for short in ("one", "two", "three", "four", "five"):
        assert run(project, capsys, "new", "decision", short)[0] == 0
        n = len(list((project / ASKS).glob("*.md")))
        put(project, "%s/CEO-%d.md" % (ASKS, n), ask(n, short=short))
    assert run(project, capsys, "check", "--write")[0] == 0
    msg = message(["CEO-1 r1: A\n", "CEO-3 r1: B\n> His own words,\n> two lines.\n", "CEO-4 r1: A\n"], seen=5)
    path = answers(project, msg)
    assert run(project, capsys, "take", path)[0] == 0
    code, out = run(project, capsys, "take", path, "--write")
    assert code == 0 and out.rstrip().endswith("Open asks: CEO-2 two; CEO-5 five."), out
    assert [n for n in range(1, 6) if "state: answered" in text(project, n)] == [1, 3, 4]
    assert "> His own words,\n> two lines.\n" in text(project, 3)
    assert [e.split()[1] for e in page(project).split("\n") if e.startswith("- CEO")] == ["CEO-2", "CEO-5"]
    assert run(project, capsys, "check") == (0, "ok    asks: no fault\n")
    # then: a changed rev, a closed ID, an unknown one, one given twice, a cut message, another project's
    filed(project, capsys, (2, ask(2, rev=2, short="two", more="\n## Changes\n- r2 (11:00): sharper.\n")))
    before = snap(project)
    for entries, extra, reason in (
            (["CEO-2 r1: A\n"], {}, "at r2"), (["CEO-1 r1: B\n"], {}, "is closed: answered"),
            (["CEO-8 r1: A\n"], {}, "does not exist"), (["CEO-5 r1: A\n", "CEO-5 r1: B\n"], {}, "given twice"),
            (["CEO-5 r1: A\n"], {"count": 2}, "was it cut"),
            (["CEO-5 r1: A\n"], {"project_name": "atrio"}, "nothing is taken")):
        path = answers(project, message(entries, **extra))
        before = snap(project)
        code, out = run(project, capsys, "take", path, "--write")
        assert code == 1 and reason in out, out
        after = snap(project)
        assert {k: v for k, v in after.items() if ASKS.split("/")[-1] in k} == \
            {k: v for k, v in before.items() if ASKS.split("/")[-1] in k}


# -- 4: money and private words

@pytest.mark.parametrize("words", ["Up to $40.", "Spend 30 euros.", "\u20aa12 is fine", "USD 7 a month",
                                   "5 pounds", "a few dollars"])
def test_money_is_not_written_before_the_cto_says_where(project, capsys, words):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    path = answers(project, message(["CEO-1 r1: A\n> %s\n" % words, "CEO-2 r1: A\n"]))
    before = text(project, 1)
    code, out = run(project, capsys, "take", path, "--write")
    assert code == 1 and "may name an amount of money" in out and "--plain CEO-1 where they are fit" in out
    assert text(project, 1) == before and "state: answered" in text(project, 2)
    assert not (project.parent / "config").exists()


# Every spelling that a review of this program named, and those of each rule beside them.
@pytest.mark.parametrize("words", [
    # a number and a code, on either side, joined or not, in any case
    "up to 500 usd", "500 nis", "500USD", "500NIS", "500 eur", "500 ils", "usd500", "CHF 40", "Usd 70", "usd: 500",
    "usd=500", "500 AUD", "CAD 500", "GBP 70", "500,- eur", "7k usd", "5kusd", "70 PLN", "70 SGD", "HKD 70", "Rs 500",
    "500rs", "70 usds", "70 USDs",
    # a size before the code, joined to it or to the number or to neither
    "up to 70 kUSD a month", "70 KUSD", "70 kEUR", "70 KNIS", "70 MNIS", "70 KILS", "70 MILS", "1.2 MUSD",
    "1.2 mnEUR", "2 bnUSD", "70kUSD", "70 k USD", "70 k\u20aa", "a few kUSD", "9600baud", "70k AUD", "70 KAUD",
    # signs
    "500 \u20ac", "\xa370", "\u20aa70", "70k$", "500 us$", "US$70", "$ 70", "set $PY first",
    # words, with a number
    "50 cents", "20 quid", "5 pounds", "70 euro", "70euros", "70-dollar cap", "Euro 500 at most", "EURO 500",
    "euro: 500", "agorot 70", "70 agorot", "5kpounds", "70 keuro", "70 eurocents", "petrodollars",
    # words, with a number in words or none
    "up to fifty euro", "twenty euro", "up to ten euro", "a couple of euro", "a thousand euro", "fifty usd",
    "fifty quid", "a few bucks", "one buck", "some shekels", "a pound", "in dollars", "hundreddollars", "hundredeuro",
    "fiftyquid", "tencents", "thousandusd", "hundrednis", "twentyfiveeuros",
    # honest sentences that cost one --plain
    "the nis file", "the euro sign in the page", "see usd and chf in the list", "a quid pro quo", "per cent",
    "my 2 cents: go", "the nis2 directive", "read page 3 nis folder", "5 eur-lex pages", "pound the table",
    "\u05de\u05e9\u05e7\u05dc",
    # Hebrew: the shekel and its short forms
    "70 \u05e9\u05e7\u05dc", "\u05d1\u05e9\u05e7\u05dc\u05d9\u05dd", "70\u05e9\u05e7\u05dc", "70 \u05e9\"\u05d7",
    "70 \u05e9\u05f4\u05d7", "500 \u05e9'\u05d7", "500 \u05e9''\u05d7", "70 \u05e9\u05f3\u05d7",
    "70 \u05e9\u201d\u05d7", "70 \u05e9\u05d7", "\u05d0\u05dc\u05e3\u05e9\u05d7",
    # Hebrew: the dollar and the euro
    "500 \u05d3\u05d5\u05dc\u05e8", "70 \u05d3\u05d5\u05dc'",
    "\u05d7\u05de\u05d9\u05e9\u05d9\u05dd \u05d3\u05d5\u05dc\u05e8", "\u05de\u05d0\u05d4 \u05d3\u05d5\u05dc\u05e8",
    "\u05d0\u05dc\u05e4\u05d9\u05d9\u05dd \u05d3\u05d5\u05dc\u05e8",
    "\u05d7\u05de\u05e9 \u05de\u05d0\u05d5\u05ea \u05d3\u05d5\u05dc\u05e8", "\u05d3\u05d5\u05dc\u05e8 70",
    "\u05db\u05de\u05d4 \u05d3\u05d5\u05dc\u05e8\u05d9\u05dd", "\u05d4\u05d3\u05d5\u05dc\u05e8",
    "\u05de\u05d0\u05d4\u05d3\u05d5\u05dc\u05e8", "500 \u05d9\u05d5\u05e8\u05d5", "\u05d9\u05d5\u05e8\u05d5 70",
    "\u05d0\u05dc\u05e3\u05d9\u05d5\u05e8\u05d5", "70 \u05d0\u05d9\u05e8\u05d5", "\u05d0\u05d9\u05e8\u05d5 70",
    "\u05d0\u05dc\u05e3\u05d0\u05d9\u05e8\u05d5",
    # Hebrew: cent, agorot and pound
    "70 \u05e1\u05e0\u05d8", "\u05e1\u05e0\u05d8\u05d9\u05dd", "\u05de\u05d0\u05d4\u05e1\u05e0\u05d8",
    "70 \u05d0\u05d2\u05d5\u05e8\u05d5\u05ea", "\u05d0\u05d2\u05d5\u05e8\u05d4", "70 \u05d0\u05d2'",
    "70 \u05e4\u05d0\u05d5\u05e0\u05d3", "\u05d1\u05e4\u05d0\u05d5\u05e0\u05d3\u05d9\u05dd",
    "70 \u05dc\u05d9\u05e8\u05d5\u05ea", "\u05dc\u05d9\u05e8\u05d4", "70 \u05dc\u05d9\u05e9\"\u05d8"])
def test_any_word_code_or_sign_of_a_currency_is_held(words):
    assert aa._money("CEO-1", [words])


# "up to 500", "5k" and "5 grand" are the named limits: a number with no currency beside it.
@pytest.mark.parametrize("words", [
    "Yes, go on.", "up to 500", "5k", "5 grand", "run 6M tokens", "3 pounding tests", "a compound of 5",
    "details 5 and 6", "3 eurozone pages", "European", "a neuron", "20 percent", "the centre", "5 recent ones",
    "a century", "buckets", "in France", "liquid", "a hyena", "Denis and Tunis", "tennis", "cadence 5", "audit 7",
    "the mils and the baud rate", "Mrs Levi", "3 RSS feeds", "make 5 \u05d0\u05d9\u05e8\u05d5\u05e2\u05d9\u05dd",
    "\u05de\u05e9\u05d7\u05e7", "\u05e9\u05d7\u05d5\u05e8", "\u05e0\u05d9\u05d5\u05e8\u05d5\u05df",
    "\u05e0\u05d5\u05d9\u05e8\u05d5\u05df", "'\u05d2\u05d3\u05d5\u05dc'",
    "5 \u05e1\u05e0\u05d8\u05d9\u05de\u05d8\u05e8", "\u05d0\u05d2'\u05e0\u05d3\u05d4"])
def test_words_that_name_no_currency_pass(words):
    assert not aa._money("CEO-1", [words])


def test_private_keeps_the_words_outside_the_project_and_plain_writes_them(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    path = answers(project, message(["CEO-1 r1: A\n> Up to $40.\n", "CEO-2 r1: A\n> A $5 example.\n"]))
    code, out = run(project, capsys, "take", path, "--write", "--private", "CEO-1", "--plain", "CEO-2")
    assert code == 0, out
    assert "$40" not in text(project, 1) and aa.PRIVATE_WORDS in text(project, 1) and "Choice: A" in text(project, 1)
    assert "> A $5 example." in text(project, 2)
    kept = project.parent / "config/atrio/private/asks/demo/CEO-1.md"
    assert "r1: A\n> Up to $40.\n" in kept.read_text(encoding="utf-8")
    assert all(b"$40" not in p.read_bytes() for p in project.rglob("*") if p.is_file())


def test_a_private_ask_never_shows_his_words_or_choice_and_its_private_file_grows(project, capsys):
    kept = project.parent / "config/atrio/private/asks/demo/CEO-1.md"
    put(project.parent, "config/atrio/private/asks/demo/CEO-1.md", "# CEO-1\n\nThe question itself.\n")
    filed(project, capsys, (1, ask(1, private="yes")))
    path = answers(project, message(["CEO-1 r1: B\n> Something of his.\n"]))
    assert run(project, capsys, "take", path, "--write")[0] == 0
    body = text(project, 1)
    assert "## Answer\nPrivate. 2" in body and "Something" not in body and "r1: B" not in body
    assert "The question itself." in kept.read_text(encoding="utf-8")
    assert "r1: B\n> Something of his.\n" in kept.read_text(encoding="utf-8")
    assert run(project, capsys, "check")[0] == 0


# -- close

@pytest.mark.parametrize("state, source, shown", [
    ("answered", "Yes, go on.\n", "## Answer\n> Yes, go on.\n"),
    ("answered", "> Yes, go on.\n", "## Answer\n> Yes, go on.\n"),
    ("withdrawn", "No longer wanted.\n", "## Answer\nNo longer wanted.\n"),
    ("overtaken", "Settled by a release.\n", "## Answer\nSettled by a release.\n")])
def test_close_records_the_answer_part_and_takes_the_bullet_down(project, capsys, state, source, shown):
    filed(project, capsys, (1, ask(1)))
    put(project.parent, "why.txt", source)
    code, out = run(project, capsys, "close", "CEO-1", state, "--from", str(project.parent / "why.txt"))
    assert code == 0 and out.rstrip().endswith("Open asks: none."), out
    assert "state: %s" % state in text(project, 1) and text(project, 1).endswith(shown)
    assert "- CEO-1" not in page(project) and run(project, capsys, "check")[0] == 0
    before = text(project, 1)
    code, out = run(project, capsys, "close", "CEO-1", state, "--from", str(project.parent / "why.txt"))
    assert code == 1 and "is closed" in out and text(project, 1) == before


def test_close_holds_money_back_too(project, capsys):
    filed(project, capsys, (1, ask(1)))
    put(project.parent, "why.txt", "It costs $12.\n")
    args = ["close", "CEO-1", "withdrawn", "--from", str(project.parent / "why.txt")]
    code, out = run(project, capsys, *args)
    assert code == 1 and "amount of money" in out and "state: open" in text(project, 1)
    assert run(project, capsys, *args, "--private", "CEO-1")[0] == 0
    assert "$12" not in text(project, 1) and "private folder" in text(project, 1)


# -- the seat

def seat(root, body):
    put(root, ".claude/atrio/seats/cto.json", body)


@pytest.mark.parametrize("body, session, ok", [
    (json.dumps({"session_id": "mine"}), "mine", True), (json.dumps({"session_id": "mine"}), "other", False),
    (json.dumps({"session_id": "mine"}), None, False), ("not json", "mine", False)])
def test_a_command_that_writes_refuses_another_session(project, capsys, monkeypatch, body, session, ok):
    filed(project, capsys, (1, ask(1)))
    seat(project, body)
    if session:
        monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)
    put(project.parent, "why.txt", "Gone.\n")
    path = answers(project, message(["CEO-1 r1: A\n"]))
    before = snap(project)
    assert run(project, capsys, "line")[0] == 0 and run(project, capsys, "take", path)[0] == 0
    if ok:
        assert run(project, capsys, "take", path, "--write")[0] == 0
        return
    for args in (["new", "input", "x"], ["take", path, "--write"], ["check", "--write"],
                 ["close", "CEO-1", "withdrawn", "--from", str(project.parent / "why.txt")]):
        assert run(project, capsys, *args)[0] == 1, args
    assert snap(project) == before


def test_a_worktree_is_not_written(tmp_path, capsys):
    root = tmp_path / ".worktrees" / "lane"
    (root / ".git").mkdir(parents=True)
    assert run(root, capsys, "new", "input", "x")[0] == 1 and not (root / "board").exists()


# -- check

@pytest.mark.parametrize("change, reason", [
    (lambda t: t.replace("blocks: no\n", ""), "blocks: absent"),
    (lambda t: t.replace("## Waits for it\nThe release waits.\n", ""), "## Waits for it: absent"),
    (lambda t: t.replace("The release waits.", ""), "empty"),
    (lambda t: t.replace("id: CEO-1", "id: CEO-2"), "name is not its ID"),
    (lambda t: t.replace("state: open", "state: answered"), "without closed:"),
    (lambda t: t.replace("state: open", "state: answered"), "without its Answer"),
    (lambda t: t.replace("A: it is ready.", "C: it is ready."), "an option's letter"),
    (lambda t: t.replace("rev: 1", "rev: 2"), '"- r2 (time): what changed"'),
    (lambda t: t.replace("private: no", "private: yes"), "a private ask shows nothing")])
def test_check_names_what_is_wrong(project, capsys, change, reason):
    filed(project, capsys, (1, ask(1)))
    put(project, ASKS + "/CEO-1.md", change(ask(1)))
    code, out = run(project, capsys, "check")
    assert code == 1 and reason in out, out


def test_a_closed_ask_needs_its_end_and_is_judged_no_further(project, capsys):
    assert run(project, capsys, "new", "decision", "made by mistake")[0] == 0
    put(project.parent, "why.txt", "Made by mistake.\n")
    assert run(project, capsys, "close", "CEO-1", "withdrawn", "--from", str(project.parent / "why.txt"))[0] == 0
    assert run(project, capsys, "check") == (0, "ok    asks: no fault\n")


def test_check_names_bullets_that_differ_and_write_mends_them(project, capsys):
    filed(project, capsys, (1, ask(1)))
    put(project, "board/BOARD.md", page(project).replace("May we", "Shall we"))
    code, out = run(project, capsys, "check")
    assert code == 1 and "bullets differ" in out
    assert run(project, capsys, "check", "--write")[0] == 0 and "May we" in page(project)


def test_check_names_a_change_without_a_new_rev(project, capsys):
    tb.init(project)
    filed(project, capsys, (1, ask(1)))
    tb.commit(project, "ask", "2026-12-23T10:00:00")
    put(project, ASKS + "/CEO-1.md", ask(1, short="other words"))
    assert "rev did not" not in run(project, capsys, "check")[1]
    put(project, ASKS + "/CEO-1.md", ask(1).replace("- B: No.", "- B: Never."))
    code, out = run(project, capsys, "check")
    assert code == 1 and "rev did not" in out, out
    put(project, ASKS + "/CEO-1.md", ask(1, rev=2, more="\n## Changes\n- r2 (10:05): B is firmer.\n")
        .replace("- B: No.", "- B: Never."))
    assert "rev did not" not in run(project, capsys, "check")[1]


# -- 5 and 6: the board's check, the merge tool, the record check

def board(root, capsys):
    code = ck.main(["--project", str(root), "--board"])
    return code, capsys.readouterr().out


def test_the_board_check_gives_the_reminder_and_the_faults(project, capsys):
    filed(project, capsys, (1, ask(1, blocks="yes")))
    code, out = board(project, capsys)
    assert code == 0 and "asks  Open asks: CEO-1 thing 1 (blocks work).\n" in out.replace("\r", ""), out
    put(project, ASKS + "/CEO-1.md", ask(1).replace("blocks: no\n", ""))
    code, out = board(project, capsys)
    assert code == 1 and "STALE  board/decisions/asks/CEO-1.md:1: front matter: blocks: absent (owner: CTO)" in out


def test_without_the_folder_or_the_program_the_board_check_says_nothing_of_asks(project, capsys, monkeypatch):
    put(project, "board/BOARD.md", PAGE % "- CEO-1: an old bullet.\n")
    code, out = board(project, capsys)
    assert code == 0 and "ask" not in out.lower(), out
    put(project, ASKS + "/CEO-1.md", "broken\n")
    monkeypatch.setattr(ck, "atrio_asks", None)
    code, out = board(project, capsys)
    assert code == 0 and "ask" not in out.lower(), out


def test_a_copy_of_the_check_without_the_program_runs_as_before(project, tmp_path):
    copy = tmp_path / "copy"
    copy.mkdir()
    for name in ("atrio_check.py", "atrio_paths.py", "merge.py", "atrio_guard.py"):
        shutil.copy2(TOOLS / name, copy / name)
    put(project, ASKS + "/CEO-1.md", "broken\n")
    done = subprocess.run([sys.executable, "-I", str(copy / "atrio_check.py"), "--board", "--project", str(project)],
                          capture_output=True, text=True, timeout=60)
    assert done.returncode == 0 and "ask" not in done.stdout.lower(), done.stdout + done.stderr


def test_a_failure_of_the_program_does_not_fail_the_board_check(project, capsys, monkeypatch):
    put(project, ASKS + "/CEO-1.md", ask(1))

    def broken(_project):
        raise RuntimeError("boom")

    monkeypatch.setattr(aa, "reminder", broken)
    monkeypatch.setattr(aa, "check_faults", broken)
    code, out = board(project, capsys)
    assert code == 0 and "asks  " not in out and "could not be checked (RuntimeError)" in out, out


def test_the_two_new_folders_disturb_neither_the_merge_tool_nor_the_board_check(project, capsys):
    tb.init(project)
    put(project, "board/decisions/2026-12-23-go.md", "---\nkind: direction\ndate: 2026-12-23\n---\n# x\n")
    tb.commit(project, "base", "2026-12-23T08:00:00")
    records = merge.load_records(str(project), "HEAD")
    before = board(project, capsys)
    put(project, ASKS + "/CEO-1.md", ask(1).replace("kind: ask", "kind: ask\ndate: 2027-01-01"))
    put(project, "board/decisions/requests/179.md", "---\nkind: go\ndate: 2027-01-01\n---\n")
    run(project, capsys, "check", "--write")
    tb.commit(project, "asks", "2027-01-01T08:00:00")
    assert merge.load_records(str(project), "HEAD") == records
    code, out = board(project, capsys)
    assert code == before[0] == 0, out
    assert [e for e in out.splitlines() if "stale" in e] == [e for e in before[1].splitlines() if "stale" in e]


REQUEST = ("---\nkind: request\nrequest: 179\nstate: in work\nasked: 2026-12-23\nbriefs: [atrio-20261222-22]\n"
           "private: no\n---\n# One list\n## What was asked\n> one list\n## Why\nSo.\n## Done when\nThen.\n"
           "## Result\nNothing yet.\n")


def test_the_record_check_knows_an_ask_and_a_request(tmp_path, capsys):
    put(tmp_path, "CEO-1.md", ask(1))
    put(tmp_path, "179.md", REQUEST)
    for name, label in (("CEO-1.md", "an ask to the CEO"), ("179.md", "a request's file")):
        assert ck.main(["--project", str(tmp_path), "--record", str(tmp_path / name)]) == 0
        assert "holds the form of " + label in capsys.readouterr().out
    put(tmp_path, "180.md", REQUEST.replace("state: in work", "state: soon"))
    assert ck.main(["--project", str(tmp_path), "--record", str(tmp_path / "180.md")]) == 1
    out = capsys.readouterr().out
    assert "state: is not one of" in out and "not its request's number, 179.md" in out


def test_a_decision_file_of_kind_request_keeps_its_form():
    assert ck.record_form("---\nkind: request\ndate: 2026-12-23\n---\n# x\n> y\n") == "decision"


# -- how far a decision reaches (brief atrio-20261223-6)

def reaching(n, reach, undo, more_parts="", private="no"):
    body = ask(n, private=private).replace("asked: 2026-12-23 09:50", "reach: %s\nundo: %s\nasked: 2026-12-23 09:50"
                                           % (reach, undo))
    return body + more_parts


FULL = "\n## The options in full\nA:\n- For: it goes out.\n- Against: nothing.\n- Means: a release.\n- Costs: an hour.\n"
FULL += FULL.split("full\n")[1].replace("A:", "B:", 1)


@pytest.mark.parametrize("reach, undo, extra, fault", [
    ("piece", "easy", "", None),
    ("project", "easy", "", "## The options in full: absent"),
    ("part", "no", "", "## The options in full: absent"),
    ("outside", "costly", FULL, None),
    ("wide", "easy", "", "reach: 'wide' is not a value"),
    ("part", "maybe", "", "undo: 'maybe' is not a value"),
])
def test_reach_and_undo_are_judged_and_a_big_one_needs_the_options_in_full(reach, undo, extra, fault):
    faults = [m for _, m in aa.Ask(reaching(1, reach, undo, extra), 1).faults]
    assert (faults == []) if fault is None else any(fault in m for m in faults), faults


def full(**said):
    """The options in full of A and B; a word given as None is left out, any other text stands under it."""
    words = {(letter, word): "so it is." for letter in "AB" for word in aa.FULL_WORDS}
    words.update({(key[0], key[1:]): value for key, value in said.items()})
    return "\n## The options in full\n" + "".join("%s:\n%s" % (letter, "".join(
        "- %s: %s\n" % (word, words[letter, word]) for word in aa.FULL_WORDS if words[letter, word] is not None))
        for letter in "AB")


@pytest.mark.parametrize("extra, fault", [
    (full(), None),
    (full().replace("- For:", "- **For:**").replace("A:\n", "### A\n").replace("B:\n", "- **B:** later\n"), None),
    ("\n## The options in full\nA: For: x. Against: y. Means: z. Costs: 1.\nB: For: x. Against: y. Means: z. Costs: 1.\n",
     None),
    (full(BFor=None), "option B says nothing under For:"),
    (full(AAgainst=None), "option A says nothing under Against:"),
    (full(BMeans=""), "option B says nothing under Means:"),
    (full(ACosts=""), "option A says nothing under Costs:"),
    (full().split("B:")[0], "option B says nothing under For:, Against:, Means:, Costs:"),
])
def test_the_options_in_full_say_four_things_of_each_option(extra, fault):
    text = reaching(1, "project", "easy", extra)
    assert set(aa.Ask(text, 1).options()) == {"A", "B"}
    faults = [m for _, m in aa.Ask(text, 1).faults]
    assert faults == ([] if fault is None else ["## The options in full: " + fault])


def test_options_in_full_with_nothing_in_them_name_every_option():
    faults = [m for _, m in aa.Ask(reaching(1, "project", "easy", "\n## The options in full\nnothing here\n"), 1).faults]
    assert faults == ["## The options in full: option %s says nothing under For:, Against:, Means:, Costs:" % letter
                      for letter in "AB"]


def test_a_private_ask_has_neither_key_nor_the_part():
    assert aa.Ask(ask(1, private="yes"), 1).faults == []
    faults = [m for _, m in aa.Ask(reaching(1, "piece", "easy", private="yes"), 1).faults]
    assert any("a private ask has no reach:" in m for m in faults)


def test_an_open_ask_without_the_keys_is_warned_of_by_its_check_alone(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, reaching(2, "piece", "easy")))
    code, out = run(project, capsys, "check")
    assert code == 0 and "CEO-1.md:1: no reach and no undo," in out and "CEO-2.md:1: no" not in out
    assert aa.check_faults(str(project)) == []


def test_a_project_without_the_two_keys_is_not_warned(project, capsys):
    filed(project, capsys, (1, ask(1)), (2, ask(2)))
    code, out = run(project, capsys, "check")
    assert code == 0 and "WARN" not in out, out


def test_seven_of_fifteen_answered_give_the_log_seven_lines(project, capsys):
    filed(project, capsys, *[(n, ask(n)) for n in range(1, 16)])
    tb.init(project)
    tb.commit(project, "asks", "2026-12-23T10:00:00+00:00")
    before = sum(e.tracked for e in atrio_log.load(str(project))[0])
    file = answers(project, message(["CEO-%d r1: A\n" % n for n in range(1, 8)], seen=15))
    assert run(project, capsys, "take", file, "--write")[0] == 0
    entries, _ = atrio_log.load(str(project))
    assert before == 0 and sum(e.tracked for e in entries) == 7
    assert "Open asks: CEO-8 " in run(project, capsys, "line")[1]


BIG = reaching(1, "project", "easy", full())


EXACT = BIG + "\n## For exactly\nThis door.\n"
# every part that counts, with one change of it in EXACT
COUNTED = {"title": ("do thing 1?", "do thing one?"), "Why it matters": ("It matters. A lot.", "It matters less."),
           "Options": ("- B:", "- B: not"), "Recommended": ("A: it is ready.", "B: it is ready."),
           "Waits for it": ("The release waits.", "All of it waits."),
           "Goes on without it": ("## Goes on without it\nNothing.", "## Goes on without it\nThe rest."),
           "The options in full": ("- Costs: so it is.", "- Costs: a week."), "For exactly": ("This door.", "Each door."),
           "reach": ("reach: project", "reach: outside"), "undo": ("undo: easy", "undo: no")}


def test_the_table_of_changes_holds_every_part_that_counts():
    assert set(COUNTED) == {"title", *aa.SAID_PARTS, *aa.SAID_KEYS}


@pytest.mark.parametrize("old, new", list(COUNTED.values()), ids=list(COUNTED))
def test_a_change_of_what_the_ceo_reads_needs_a_new_rev(project, capsys, old, new):
    tb.init(project)
    filed(project, capsys, (1, EXACT))
    tb.commit(project, "ask", "2026-12-23T10:00:00")
    assert aa.check_faults(str(project)) == []
    assert old in EXACT
    put(project, ASKS + "/CEO-1.md", EXACT.replace(old, new, 1))
    assert ("%s/CEO-1.md" % ASKS, 1, aa.SLIP) in aa.check_faults(str(project))
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: A\n"])))
    assert code == 1 and "CEO-1: refused" in out and "raise rev or commit" in out, out


# -- a closed ask is brought back

def said_in(root, words):
    put(root.parent, "said.txt", words)
    return str(root.parent / "said.txt")


def closed_ask(project, capsys, state, words, private="no", more=""):
    """CEO-1, filed, closed by the program and committed."""
    tb.init(project)
    filed(project, capsys, (1, ask(1, private=private, more=more)))
    assert run(project, capsys, "close", "CEO-1", state, "--from", said_in(project, words))[0] == 0
    tb.commit(project, "closed", "2026-12-26T12:00:00+00:00")
    return text(project, 1)


@pytest.mark.parametrize("state", ["answered", "withdrawn", "overtaken"])
@pytest.mark.parametrize("more", ["", "\n## Changes\n- r1 (2026-12-23 09:50): asked.\n"])
def test_a_closed_ask_is_open_again_with_the_reason_and_how_it_had_ended(project, capsys, monkeypatch, state, more):
    words = "> Take B,\n> for <the two of us>.\n\n> Later more." if state == "answered" else "Nobody asks for it now.\n- the shop is closed"
    was = closed_ask(project, capsys, state, words, more=more)
    monkeypatch.setattr(aa, "_now", lambda: "2026-12-27 10:00")
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "The shop\nopens again.\n"))
    assert code == 0 and "CEO-1: open again at r2" in out, out
    assert ("what he decided stands until he decides anew" in out) == (state == "answered")
    now = aa.Ask(text(project, 1), 1)
    then = aa.Ask(was, 1)
    assert now.faults == [] and now.is_open() and now.keys["rev"] == "2" and "closed" not in now.keys
    assert "Answer" not in now.parts and now.title == then.title
    assert {k: v for k, v in now.parts.items() if k != "Changes"} == {
        k: v for k, v in then.parts.items() if k not in ("Changes", "Answer")}
    lines = now.parts["Changes"].split("\n")
    at = 1 if more else 0
    assert lines[at] == "- r2 (2026-12-27 10:00): brought back: The shop opens again."
    assert lines[at + 1] == "  It had ended: %s, %s." % (state, then.keys["closed"])
    assert [line[4:] for line in lines[at + 2:]] == then.parts["Answer"].split("\n")
    assert all(line.startswith("  > ") for line in lines[at + 2:])
    assert "- CEO-1 r2 (no request): May we do thing 1?" in page(project) and "Open asks: CEO-1 thing 1." in out
    assert run(project, capsys, "check")[0] == 0
    # and closed and brought back once more: nothing of the first time is lost, and an answer still stands
    assert run(project, capsys, "close", "CEO-1", "withdrawn", "--from", said_in(project, "Gone."))[0] == 0
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "Back."))
    assert code == 0 and ("what he decided stands until he decides anew" in out) == (state == "answered"), out
    again = aa.Ask(text(project, 1), 1)
    assert again.keys["rev"] == "3" and again.parts["Changes"].startswith(now.parts["Changes"] + "\n- r3 (")


def test_an_answer_to_the_ask_as_it_was_before_it_came_back_is_refused(project, capsys):
    closed_ask(project, capsys, "withdrawn", "Gone.")
    assert run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "It matters again."))[0] == 0
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: B\n"])), "--write")
    assert code == 1 and "the ask is at r2 and the answer is for r1: - r2 (" in out and "brought back: It matters" in out


@pytest.mark.parametrize("ident, words, state, said", [
    ("CEO-1", "Back.", "open", "CEO-1 is not closed"), ("CEO-7", "Back.", "open", "CEO-7 does not exist"),
    ("7", "Back.", "open", "is not an ID"), ("CEO-1", " \n", "withdrawn", "is empty: the file holds why it is brought back"),
    ("CEO-1", "It costs 500 dollars.", "withdrawn", "may name an amount of money")])
def test_what_cannot_be_brought_back_is_refused_and_nothing_is_written(project, capsys, ident, words, state, said):
    if state == "open":
        filed(project, capsys, (1, ask(1)))
    else:
        closed_ask(project, capsys, state, "Gone.")
    source = said_in(project, words)
    before = snap(project)
    code, out = run(project, capsys, "reopen", ident, "--from", source)
    assert code == 1 and said in out and snap(project) == before, out


def test_a_closed_ask_that_would_not_hold_the_form_when_open_is_left_as_it_is(project, capsys):
    was = closed_ask(project, capsys, "withdrawn", "Gone.").replace("short: thing 1", "short: ")
    put(project, ASKS + "/CEO-1.md", was)
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "Back."))
    assert code == 1 and "would not hold the form of an open ask (front matter: short: absent)" in out
    assert text(project, 1) == was


@pytest.mark.parametrize("old, new, said", [
    (r"closed: .*\n", "", "a closed ask without closed:"),
    (r"closed: .*", "closed: 2026-12-26", "closed: is not a time"),
    (r"\n## Answer[\s\S]*", "", "a closed ask without its Answer part"),
    (r"rev: 1\n", "", "rev: is not a number"),
    (r"rev: 1", "rev: x", "rev: is not a number"),
], ids=["no-closed", "a-day-alone", "no-answer", "no-rev", "a-wrong-rev"])
def test_a_closed_ask_whose_record_has_a_gap_is_refused_and_left_as_it_is(project, capsys, old, new, said):
    was = closed_ask(project, capsys, "answered", "> Yes.")
    put(project, ASKS + "/CEO-1.md", re.sub(old, new, was, count=1))
    source, before = said_in(project, "Back."), snap(project)
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", source)
    assert code == 1 and "CEO-1's file cannot be opened as it stands (%s" % said in out and snap(project) == before, out


def test_only_how_an_ask_had_ended_may_hold_angle_brackets(project):
    line = "\n  > <what is at stake>"
    assert aa.Ask(ask(1, more="\n## Changes\n- r1 (2026-12-23 09:50): asked." + line + "\n"), 1).faults == []
    for part in ("It matters. A lot.", "The release waits."):
        assert any("template line" in m for _, m in aa.Ask(ask(1).replace(part, part + line), 1).faults), part


def test_a_reason_with_a_template_line_is_named_as_the_place_to_mend(project, capsys):
    was = closed_ask(project, capsys, "withdrawn", "Gone.")
    source = said_in(project, "<the reason here>")
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", source)
    assert code == 1 and "mend the ask, or the reason in %s" % source in out and text(project, 1) == was, out


@pytest.mark.parametrize("name, private, kept", [
    ("_open_text", [], False), ("_open_text", ["--private", "CEO-1"], False), ("_write", ["--private", "CEO-1"], True)],
    ids=["public", "before-the-private-words", "after-them"])
def test_reopen_does_not_overwrite_an_ask_that_changes_meanwhile(project, capsys, monkeypatch, name, private, kept):
    was = closed_ask(project, capsys, "withdrawn", "Gone.")
    changed = was.replace("Gone.", "Gone for good.")
    real = getattr(aa, name)

    def meanwhile(*args, **more):
        out = real(*args, **more)
        put(project, ASKS + "/CEO-1.md", changed)
        return out

    source = said_in(project, "It matters again.")
    monkeypatch.setattr(aa, name, meanwhile)
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", source, *private)
    assert code == 1 and "CEO-1: not written: its file changed" in out, out
    assert text(project, 1) == changed
    assert Path(aa.private_file(str(project), 1)).exists() is kept


def test_reopen_keeps_the_line_endings_of_the_file(project, capsys):
    was = closed_ask(project, capsys, "withdrawn", "Gone.")
    path = project / ASKS / "CEO-1.md"
    path.write_bytes(was.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8"))
    assert run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "Back."))[0] == 0
    now = path.read_bytes()
    assert b"brought back: Back.\r\n" in now and now.count(b"\n") == now.count(b"\r\n")


def test_a_private_ask_comes_back_and_shows_neither_the_reason_nor_the_end(project, capsys):
    closed_ask(project, capsys, "answered", "> the hidden answer", private="yes")
    code, out = run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "the hidden reason"))
    assert code == 0 and run(project, capsys, "check")[0] == 0
    now = aa.Ask(text(project, 1), 1)
    assert re.fullmatch(r"- r2 \(.{16}\): brought back: Private\.", now.parts["Changes"]) and now.faults == []
    assert not any(word in out + text(project, 1) + page(project) for word in ("hidden", "had ended"))
    kept = Path(aa.private_file(str(project), 1)).read_text(encoding="utf-8")
    assert "the hidden answer" in kept and "the hidden reason\nIt had ended: answered, " in kept


def test_a_private_reason_of_a_public_ask_stands_in_the_private_folder(project, capsys):
    closed_ask(project, capsys, "withdrawn", "Gone.")
    source = said_in(project, "It costs 500 dollars.")
    assert run(project, capsys, "reopen", "CEO-1", "--from", source, "--private", "CEO-1")[0] == 0
    assert "brought back: The reason stands in the private folder." in text(project, 1) and "500" not in text(project, 1)
    assert "500 dollars" in Path(aa.private_file(str(project), 1)).read_text(encoding="utf-8")


def test_an_ask_opened_by_hand_at_its_old_rev_is_named_and_its_old_answer_refused(project, capsys):
    was = closed_ask(project, capsys, "withdrawn", "Gone.")
    by_hand = re.sub(r"closed: .*\n", "", was.replace("state: withdrawn", "state: open")).split("\n## Answer")[0]
    put(project, ASKS + "/CEO-1.md", by_hand)
    code, out = run(project, capsys, "check", "--write")
    assert code == 1 and "CEO-1.md:1: " + aa.BACK in out, out
    code, out = run(project, capsys, "take", answers(project, message(["CEO-1 r1: B\n"])), "--write")
    assert code == 1 and "CEO-1: refused: " + aa.BACK in out and aa.Ask(text(project, 1), 1).is_open()
    code, out = run(project, capsys, "close", "CEO-1", "answered", "--from", said_in(project, "> Yes."))
    assert code == 1 and "CEO-1: refused: " + aa.BACK in out and aa.Ask(text(project, 1), 1).is_open()
    put(project, ASKS + "/CEO-1.md", was)  # what the message says: as it was committed, then reopen
    assert run(project, capsys, "reopen", "CEO-1", "--from", said_in(project, "Back."))[0] == 0
    assert run(project, capsys, "check")[0] == 0
