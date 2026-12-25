"""Tests for tools/premerge.py, the search for private text before a merge.

Each works in a made-up project (test_merge.Fixture) with made-up private words, and none reads this machine's list.
"""
import os
import subprocess
import sys
import unicodedata

import pytest

import premerge as pm
import test_merge as tm
from test_merge import git

SECRET = "Quillfeather"
# made-up words: two together, one with an accent, one in Hebrew letters
TWO = "Zorvex Plimth"
ACCENTED = "Zorv\u00e9x"
HEBREW = "\u05d6\u05d5\u05e8\u05d1\u05e7\u05e1"


@pytest.fixture
def fx(tmp_path, monkeypatch):
    monkeypatch.setitem(tm.IDENT, "CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    return tm.Fixture(tmp_path)


def words(fx, text):
    path = fx.root / "config" / "atrio" / "private-text.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def refused(fx, head, *needles, name="issue/docs", brief=tm.BRIEF):
    return tm.refused(fx.run(name, head, brief=brief), fx, fx.origin_main(), *needles)


def merged(fx, head, name="issue/docs"):
    proc = fx.run(name, head)
    out = proc.stdout + proc.stderr
    assert proc.returncode == 0, out
    assert git(fx.remote, "rev-parse", fx.origin_main() + "^2") == head
    return out


def alone(fx):
    proc = subprocess.run([sys.executable, str(tm.TOOLS / "premerge.py"), "private"], cwd=str(fx.work),
                          env=dict(os.environ, **tm.IDENT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", timeout=300)
    return proc.returncode, proc.stdout


def local(fx, files, name="issue/docs", message="work"):
    """A branch that is not pushed yet, searched alone."""
    git(fx.work, "checkout", "-q", "-B", name, "origin/main")
    fx.commit(files, message, push=False)
    return alone(fx)


def silent(out, *texts):
    for text in texts:
        for form in (text, ascii(text)[1:-1]):
            assert form.casefold() not in out.casefold(), "the output holds the private text"
    return out


@pytest.mark.parametrize("files, message, place", [
    ({"docs/a.md": "docs\nby quillFEATHER\n"}, "work", "'docs/a.md', line 2"),
    ({"docs/Quillfeather.md": "x\n"}, "work", "the name of file 1 of the commit"),
    ({"docs/a.md": "more\n"}, "work\n\nfor Quillfeather", "its message, line 3")])
def test_a_private_word_stops_the_merge_and_is_not_printed(fx, files, message, place):
    words(fx, "# made up\nsomething else\n%s\n" % SECRET)
    fx.branch("issue/docs")
    head = fx.commit(files, message)
    silent(refused(fx, head, "private text (entry on line 3 of the list)", head[:8], place, "already on origin"),
           SECRET)


def test_a_line_that_a_later_commit_removes_is_found(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    first = fx.commit({"docs/a.md": "docs\n%s\n" % SECRET})
    head = fx.commit({"docs/a.md": "docs\n"})
    silent(refused(fx, head, "commit %s, 'docs/a.md', line 2" % first[:8]), SECRET)


def test_alone_before_the_push_it_finds_the_branchs_name_and_says_it_is_not_out_yet(fx):
    words(fx, "quill\\feather\n" + SECRET)
    code, out = local(fx, {"docs/a.md": "docs\nquill\\\\feather and quill/feather\n"}, "issue/quillfeather")
    assert code == 2, out
    assert "entry on line 2 of the list): the branch's name; not on origin" in out
    assert "entry on line 1 of the list): commit" in out and "already on" not in out
    # the branch's name is what the caller typed; nothing else may hold the text
    silent(out, SECRET)


def test_the_merge_tool_does_not_print_a_private_branch_name_before_the_search(fx):
    words(fx, SECRET)
    head = fx.branch("issue/quillfeather", {"docs/a.md": "more\n"})
    # a head the branch is not at: the tool's next refusal would print the branch's name
    silent(refused(fx, "0" * 40, "the branch's name", name="issue/quillfeather"), SECRET)
    assert head


@pytest.mark.parametrize("listed, written", [("NFC", "NFD"), ("NFD", "NFC")])
def test_composed_and_decomposed_letters_are_the_same(fx, listed, written):
    words(fx, unicodedata.normalize(listed, ACCENTED) + "\nre:^" + unicodedata.normalize(listed, ACCENTED) + "$\n")
    code, out = local(fx, {"docs/a.md": "docs\n%s\n" % unicodedata.normalize(written, ACCENTED)})
    assert code == 2 and "line 1 of the list): commit" in out and "line 2 of the list): commit" in out, out


@pytest.mark.parametrize("encoding", ["utf-16-le", "utf-16-be"])
@pytest.mark.parametrize("secret", [ACCENTED, HEBREW])
def test_utf_16_with_a_byte_order_mark_is_read(fx, encoding, secret):
    words(fx, secret)
    git(fx.work, "checkout", "-q", "-B", "issue/docs", "origin/main")
    (fx.work / "docs" / "w.txt").write_bytes(("\ufeffa\n%s\n" % secret).encode(encoding))
    fx.commit({}, push=False)
    code, out = alone(fx)
    assert code == 2 and "'docs/w.txt', line 2" in out, out


@pytest.mark.parametrize("listed, written", [
    (TWO, "Zorvex  Plimth"),
    (TWO, "Zorvex\u00a0Plimth"),
    ("Zorvex  Plimth", "Zorvex Plimth"),
    ("Zorvex\u00a0Plimth", "Zorvex Plimth"),
    ("Q:/zorvex", "Q://zorvex"),
    ("Q://zorvex", "Q:\\zorvex"),
    (TWO, "zorvex-plimth"),
    (TWO, "zorvex_plimth"),
    (TWO, "zorvex.plimth")])
def test_blanks_slashes_and_joiners_are_folded(fx, listed, written):
    words(fx, listed)
    code, out = local(fx, {"docs/a.md": "docs\nsee %s here\n" % written})
    assert code == 2 and "'docs/a.md', line 2" in out, out


def test_a_joined_name_is_found_in_a_branch_name_and_a_file_name(fx):
    words(fx, TWO)
    code, out = local(fx, {"docs/zorvex_plimth.md": "x\n"}, "issue/zorvex-plimth")
    assert code == 2 and "the branch's name" in out and "the name of file 1" in out, out


def test_an_expression_with_line_ends_finds_its_line_in_a_crlf_file(fx):
    words(fx, "re:^zorvex$")
    git(fx.work, "checkout", "-q", "-B", "issue/docs", "origin/main")
    (fx.work / "docs" / "w.txt").write_bytes(b"a\r\nzorvex\r\nb\r\n")
    git(fx.work, "-c", "core.autocrlf=false", "add", "docs/w.txt")
    git(fx.work, "commit", "-qm", "work")
    code, out = alone(fx)
    assert code == 2 and "'docs/w.txt', line 2" in out, out


def test_text_that_stands_on_the_base_may_move(fx):
    fx.records({"docs/quillfeather/page.md": "a\nby %s\n" % SECRET})
    words(fx, SECRET)
    fx.branch("issue/docs")
    git(fx.work, "rm", "-q", "-r", "docs/quillfeather")
    # the page moves below the same folder name, its line indented and set beside new ones
    head = fx.commit({"docs/old/quillfeather/page.md": "new\n  by %s\n" % SECRET,
                      "docs/a.md": "docs\nby %s\n" % SECRET})
    out = merged(fx, head)
    assert "private text: no hit for 1 entries of the list in 2 commit(s) and the branch's name" in out


@pytest.mark.parametrize("files, place", [
    ({"docs/new.md": "by %s\nand %s again\n" % (SECRET, SECRET)}, "file 1 of the commit (its name holds"),
    ({"docs/quillfeather/quillfeather-2.md": "x\n"}, "the name of file 1 of the commit")])
def test_beside_text_on_the_base_new_text_still_counts(fx, files, place):
    fx.records({"docs/quillfeather/page.md": "by %s\n" % SECRET})
    words(fx, SECRET)
    if "docs/new.md" in files:  # a new line in a file whose name is old: the name is still not printed
        files, place = {"docs/quillfeather/page.md": "by %s\nand %s again\n" % (SECRET, SECRET)}, \
            "file 1 of the commit (its name holds a hit), line 2"
    fx.branch("issue/docs")
    head = fx.commit(files)
    silent(refused(fx, head, place), SECRET)


def test_a_submodule_with_a_private_name_is_refused_without_the_name(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    head = fx.cacheinfo("160000", "docs/quillfeather")
    # cacheinfo's object stands in for the commit: the search reads no object of a submodule
    silent(refused(fx, head, "the name of file 1 of the commit"), SECRET)


@pytest.mark.parametrize("text", [None, "# nothing\n\n", "[except main-checkout]\nmore\n"])
def test_with_nothing_to_search_for_it_says_so_and_the_merge_goes_on(fx, text):
    if text is not None:
        words(fx, text)
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    out = merged(fx, head)
    assert "private text: NOT SEARCHED" in out and "no hit" not in out
    assert "private" not in git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())


@pytest.mark.parametrize("data, said", [
    (b"ok\nre:(", "the private list, line 2"),
    (b"re:x*", "the private list, line 1"),
    (b"[only here]", "the private list, line 1"),
    (b"\xff\xfe\x00zorvex", "cannot be read: UnicodeDecodeError"),
    (None, "cannot be read: ")])
def test_a_list_that_cannot_be_used_refuses_without_its_text(fx, data, said):
    path = fx.root / "config" / "atrio" / "private-text.txt"
    if data is None:
        path.mkdir(parents=True)  # a folder where the list should be
    else:
        path.parent.mkdir(parents=True)
        path.write_bytes(data)
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    silent(refused(fx, head, said), "only here", "zorvex")


def test_sections_and_expressions(fx):
    words(fx, "[except main-checkout]\nmore\n[except other]\nre:\\bacme-\\d+\n[all]\nzzz\n")
    private = pm.read_list(str(fx.main))
    assert [e.line for e in private.entries] == [4, 6]
    assert pm._hits(private, "see ACME-12") == [4] and pm._hits(private, "xacme-12 more") == []


def test_a_list_inside_the_repository_is_refused(fx, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(fx.main))
    with pytest.raises(tm.mt.Refusal, match="inside the repository"):
        pm.read_list(str(fx.main))


def test_the_merge_message_is_searched_too(fx):
    words(fx, "issue-quill\n")
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    silent(refused(fx, head, "the merge commit's message", brief="issue-quill"), "issue-quill")


def test_a_merge_tool_without_the_search_beside_it_refuses(fx, tmp_path):
    copy = tmp_path / "copy"
    copy.mkdir()
    for name in ("merge.py", "atrio_paths.py"):
        (copy / name).write_bytes((tm.TOOLS / name).read_bytes())
    head = fx.branch("issue/docs", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    proc = subprocess.run([sys.executable, str(copy / "merge.py"), "issue/docs", head, "--repo", str(fx.main),
                           "--brief", tm.BRIEF], env=dict(os.environ, **tm.IDENT), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True, encoding="utf-8", timeout=300)
    tm.refused(proc, fx, before, "needs premerge.py beside it")


def test_alone_it_leaves_nothing_in_the_repository(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    fx.commit({"docs/a.md": "more\n"})
    state = lambda: (git(fx.work, "count-objects", "-v"), git(fx.work, "for-each-ref"),
                     git(fx.work, "status", "--porcelain"))
    before = state()
    code, out = alone(fx)
    assert code == 0 and "no hit" in out, out
    assert before == state()
