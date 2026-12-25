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


def lose(fx, name):
    """Take one object out of the worker's clone; return its id."""
    lost = git(fx.work, "rev-parse", name)
    path = fx.work / ".git" / "objects" / lost[:2] / lost[2:]
    path.chmod(0o600)
    path.unlink()
    return lost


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
    silent(refused(fx, "0" * 40, "the branch's name; already on origin", name="issue/quillfeather"), SECRET)
    assert head


def test_whether_the_branch_is_on_origin_is_asked_of_origin_itself(fx):
    words(fx, SECRET)
    fx.branch("issue/quillfeather", {"docs/a.md": "more\n"})
    # as when another clone pushed it: nothing fetched here knows of it
    git(fx.work, "update-ref", "-d", "refs/remotes/origin/issue/quillfeather")
    code, out = alone(fx)
    assert code == 2 and "the branch's name; already on origin" in out, out
    git(fx.work, "remote", "set-url", "origin", str(fx.root / "nowhere"))
    code, out = alone(fx)
    assert code == 2 and "the branch's name; not known whether it is on origin" in out, out


def test_a_file_object_that_cannot_be_read_refuses(fx):
    words(fx, SECRET)
    git(fx.work, "checkout", "-q", "-B", "issue/docs", "origin/main")
    first = fx.commit({"docs/a.md": "docs\n%s\n" % SECRET}, push=False)
    fx.commit({"docs/a.md": "docs\n"}, push=False)
    lost = lose(fx, first + ":docs/a.md")
    code, out = alone(fx)
    assert code == 2 and "cannot be read here" in out and lost in out, out


def test_a_file_of_the_base_that_cannot_be_read_refuses(fx):
    words(fx, SECRET)
    fx.branch("issue/docs", {"docs/a.md": "docs\n%s\n" % SECRET})
    lost = lose(fx, "origin/main:CLAUDE.md")
    code, out = alone(fx)
    assert code == 2 and "cannot be read here" in out and lost in out, out


@pytest.mark.parametrize("replaced", ["file", "commit", "parents", "base"])
def test_what_git_replace_shows_instead_is_not_what_is_searched(fx, replaced):
    words(fx, SECRET)
    base = fx.branch("issue/docs")
    first = fx.commit({"docs/a.md": "docs\nby %s\n" % SECRET}, "for " + SECRET)
    fx.commit({"docs/a.md": "docs\n"})
    if replaced == "file":
        git(fx.work, "replace", first + ":docs/a.md", base + ":docs/a.md")
    elif replaced == "commit":
        # its parent hides the text too: held against that one, the commit adds nothing
        parent = git(fx.work, "commit-tree", first + "^{tree}", "-m", "parent")
        git(fx.work, "replace", first, git(fx.work, "commit-tree", base + "^{tree}", "-p", parent, "-m", "clean"))
    elif replaced == "parents":  # the commit that holds the text is no longer on the way to the head
        git(fx.work, "replace", "--graft", "HEAD", base)
    else:  # the text looks as if it stood on the base
        git(fx.work, "replace", "origin/main", git(fx.work, "commit-tree", first + "^{tree}", "-m", "base"))
    code, out = alone(fx)
    for place in ("'docs/a.md', line 2; already on origin", "its message, line 1; already on origin"):
        assert code == 2 and "commit %s, %s" % (first[:8], place) in out, out


def test_the_merge_tool_searches_a_commit_that_git_replace_hides(fx):
    words(fx, SECRET)
    base = fx.branch("issue/docs")
    first = fx.commit({"docs/a.md": "docs\nby %s\n" % SECRET})
    head = fx.commit({"docs/a.md": "docs\n", "docs/b.md": "b\n"})
    git(fx.main, "fetch", "-q", "origin")
    git(fx.main, "replace", "--graft", head, base)
    silent(refused(fx, head, "commit %s, 'docs/a.md', line 2" % first[:8]), SECRET)


@pytest.mark.parametrize("listed", [True, False], ids=["listed", "no-list"])
@pytest.mark.parametrize("replaced", ["commit", "file"])
def test_the_original_is_merged_whatever_git_replace_shows(fx, replaced, listed):
    page = "top\n%sbottom\n" % ("line\n" * 9)
    fx.records({"docs/a.md": page})
    if listed:
        words(fx, SECRET)
    head = fx.branch("issue/docs", {"docs/a.md": page.replace("bottom", "bottom of the branch")})
    fx.records({"docs/a.md": page.replace("top", "top of main")})  # both sides changed it: git merges the contents
    # the replacement is made in the main checkout only, and it holds the text
    git(fx.work, "checkout", "-q", "--detach", head + "^")
    other = fx.commit({"docs/a.md": page.replace("bottom", "by " + SECRET)}, push=False)
    git(fx.main, "fetch", "-q", "origin")
    git(fx.main, "fetch", "-q", str(fx.work), "HEAD")
    of = ":docs/a.md" if replaced == "file" else ""
    git(fx.main, "replace", head + of, other + of)
    assert SECRET in git(fx.main, "show", head + ":docs/a.md")
    out = merged(fx, head)
    assert ("no hit for 1 entries" if listed else "NOT SEARCHED") in out
    assert SECRET not in git(fx.remote, "log", "-p", "main")
    assert git(fx.remote, "show", "main:docs/a.md") == \
        page.replace("top", "top of main").replace("bottom", "bottom of the branch").strip()


def test_the_git_calls_of_the_required_check_read_the_originals(fx):
    original = git(fx.main, "rev-parse", "HEAD:docs/a.md")
    git(fx.main, "replace", original, git(fx.main, "rev-parse", "HEAD:skills/atrio/STANDARD.md"))
    assert git(fx.main, "cat-file", "blob", original) == "standard"
    assert tm.mt._own_check(str(fx.main), ["git", "cat-file", "blob", original]) == (0, ["docs"])


def test_grafts_refuse_the_merge_and_the_search_alone(fx):
    fx.branch("issue/docs")
    first = fx.commit({"docs/a.md": "docs\n%s\n" % SECRET})
    head = fx.commit({"docs/a.md": "docs\n", "docs/b.md": "b\n"})
    grafts = [repo / ".git" / "info" / "grafts" for repo in (fx.main, fx.work)]
    for path in grafts:  # the commit that holds the text is no longer on the way to the head
        path.parent.mkdir(exist_ok=True)
        path.write_text("%s %s\n" % (head, fx.origin_main()))
    said = ".git/info/grafts is not empty"
    refused(fx, head, said)  # with no list too
    words(fx, SECRET)
    refused(fx, head, said)
    code, out = alone(fx)
    assert code == 2 and said in out and out.count("REFUSED") == 1, out
    for path in grafts:  # an empty file says nothing: the search goes on, and finds the text
        path.write_text("")
    refused(fx, head, "commit %s, 'docs/a.md', line 2" % first[:8])
    code, out = alone(fx)
    assert code == 2 and "commit %s, 'docs/a.md', line 2" % first[:8] in out, out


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


@pytest.mark.parametrize("data, line", [
    ("\ufeffa\n".encode("utf-16-le") + b"Quillfeather\n", 2),  # plain text put after UTF-16 text
    (b"\xff\xfe\x01\x02Quillfeather", 1),  # no text at all, though it starts like UTF-16
    ("\ufeffa\nQuillfeather\n".encode("utf-16-le"), 2),  # found both ways, told once
    ("a\nQuillfeather\n".encode("utf-16-le"), 2)],  # no mark: its zero bytes are taken out
    ids=["plain-after-utf-16", "binary", "told-once", "no-mark"])
def test_a_plain_name_is_found_whatever_mark_the_file_has(fx, data, line):
    words(fx, SECRET)
    git(fx.work, "checkout", "-q", "-B", "issue/docs", "origin/main")
    (fx.work / "docs" / "w.txt").write_bytes(data)
    fx.commit({}, push=False)
    code, out = alone(fx)
    assert code == 2 and "'docs/w.txt', line %d;" % line in out and out.count("REFUSED") == 1, out


def test_the_target_of_a_link_is_searched(fx):
    words(fx, SECRET)
    fx.branch("issue/docs")
    fx.cacheinfo("120000", "docs/link", "../quillfeather")
    code, out = alone(fx)
    assert code == 2 and "'docs/link', line 1" in out, out


def test_an_expression_is_tried_on_the_text_as_written(fx):
    words(fx, "re:q:\\\\zorvex  plimth\n")
    code, out = local(fx, {"docs/a.md": "docs\nQ:\\zorvex  plimth\n"})
    assert code == 2 and "'docs/a.md', line 2" in out, out


def test_an_expression_is_tried_on_the_folded_form(fx):
    words(fx, "re:q:/zorvex plimth\n")
    code, out = local(fx, {"docs/a.md": "docs\nQ:\\zorvex  plimth\n"})
    assert code == 2 and "'docs/a.md', line 2" in out, out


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


def test_an_expression_with_line_ends_finds_its_line_in_a_crlf_message(fx):
    words(fx, "re:^zorvex$")
    message = fx.root / "message"
    message.write_bytes(b"work\r\n\r\nzorvex\r\n")
    git(fx.work, "checkout", "-q", "-B", "issue/docs", "origin/main")
    git(fx.work, "commit", "-q", "--allow-empty", "--cleanup=verbatim", "-F", str(message))
    code, out = alone(fx)
    assert code == 2 and "its message, line 3" in out, out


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


def test_a_link_that_stands_on_the_base_may_be_copied(fx):
    fx.branch("main")
    fx.cacheinfo("120000", "docs/link", "../quillfeather")
    words(fx, SECRET)
    fx.branch("issue/docs")
    fx.cacheinfo("120000", "docs/link-2", "../quillfeather")
    code, out = alone(fx)
    assert code == 0 and "no hit" in out, out


def test_a_path_that_stands_on_the_base_may_come_back(fx):
    fx.records({"docs/zorvex/plimth.md": "x\n"})
    words(fx, "zorvex/plimth")  # over two names, so neither of them holds it alone
    fx.branch("issue/docs")
    git(fx.work, "rm", "-q", "docs/zorvex/plimth.md")
    fx.commit({})
    fx.commit({"docs/zorvex/plimth.md": "y\n"})
    code, out = alone(fx)
    assert code == 0 and "no hit" in out, out


def test_a_line_the_file_held_before_is_not_added_by_an_edit_beside_it(fx):
    fx.records({"docs/page.md": "by %s\n" % SECRET})
    words(fx, SECRET)
    fx.branch("issue/docs")
    fx.records({"docs/page.md": "nobody\n"})  # main drops the line, so the base does not hold it
    git(fx.work, "fetch", "-q", "origin")
    fx.commit({"docs/page.md": "by %s\nmore\n" % SECRET})
    code, out = alone(fx)
    assert code == 0 and "no hit" in out, out


def test_of_many_hits_twenty_are_shown_and_the_rest_counted(fx):
    words(fx, SECRET)
    code, out = local(fx, {"docs/a.md": "".join("%d %s\n" % (n, SECRET) for n in range(25))})
    assert code == 2 and out.count("REFUSED: private text (entry") == 20 and "private text: 5 more hits" in out, out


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
    (b"ok\nre:zorvex{99999999999999999999}", "the private list, line 2: not a valid expression"),
    (b"ok\nre:" + b"(" * 3000 + b"zorvex" + b")" * 3000, "the private list, line 2: not a valid expression"),
    (b"ok\nre:[[]zorvex", "the private list, line 2: not a valid expression"),  # Python only warns of it
    (b"ok\nzorv\xe9x", "the private list, line 2: not UTF-8"),
    ("\ufeffzorvex\n".encode("utf-16-le"), "the private list, line 1: not UTF-8"),
    ("zorvex\n".encode("utf-16-le"), "the private list, line 1: not UTF-8"),
    (None, "cannot be read: ")], ids=["expression", "finds-everything", "section", "repeat-too-large", "brackets",
                                      "warning", "latin-1", "utf-16", "utf-16-no-mark", "folder"])
def test_a_list_that_cannot_be_used_refuses_without_its_text(fx, data, said):
    path = fx.root / "config" / "atrio" / "private-text.txt"
    if data is None:
        path.mkdir(parents=True)  # a folder where the list should be
    else:
        path.parent.mkdir(parents=True)
        path.write_bytes(data)
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    out = silent(refused(fx, head, said), "only here", "zorvex")
    assert "Traceback" not in out and "Warning" not in out, out


def dead_link(fx, name):
    """A link in the config folder's place `name` whose target is gone."""
    target, place = fx.root / "target", fx.root / "config" / name
    target.mkdir()
    place.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":  # a junction needs no right
        import _winapi
        _winapi.CreateJunction(str(target), str(place))
    else:
        os.symlink(target, place)
    target.rmdir()


@pytest.mark.parametrize("name", ["atrio", ""], ids=["folder", "config-folder"])
def test_a_list_in_a_folder_whose_link_leads_nowhere_is_a_refusal(fx, name):
    dead_link(fx, name)
    code, out = local(fx, {"docs/a.md": "more\n"})
    assert code == 2 and "a link on the way to it leads nowhere" in out, out


def test_a_list_that_is_a_link_to_nowhere_is_a_refusal(fx, monkeypatch):
    dead_link(fx, "atrio/private-text.txt")

    def gone(*_args):  # what opening a file's dead link raises; a junction in its place raises another error
        raise FileNotFoundError
    monkeypatch.setattr(pm, "open", gone, raising=False)
    with pytest.raises(tm.mt.Refusal, match="a link on the way to it leads nowhere"):
        pm.read_list(str(fx.main))


def test_a_utf_8_mark_at_the_start_of_the_list_hides_no_entry(fx):
    words(fx, "\ufeff%s\n" % SECRET)
    code, out = local(fx, {"docs/a.md": "docs\n%s\n" % SECRET})
    assert code == 2 and "entry on line 1 of the list" in out, out


def test_an_unknown_error_in_reading_the_list_is_a_refusal(fx, monkeypatch):
    monkeypatch.setattr(pm, "list_path", lambda: "zorvex\0")  # open() raises ValueError, no OSError
    with pytest.raises(tm.mt.Refusal, match="cannot be read: ValueError"):
        pm.read_list(str(fx.main))


def test_sections_and_expressions(fx):
    words(fx, "[except main-checkout]\nmore\n[except other]\nre:\\bacme-\\d+\n[all]\nzzz\n")
    private = pm.read_list(str(fx.main))
    assert [e.line for e in private.entries] == [4, 6]
    assert pm._hits(private, "see ACME-12") == [4] and pm._hits(private, "xacme-12 more") == []


def test_a_list_inside_the_repository_is_refused_and_only_a_list(fx, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(fx.main))
    assert "this machine has no list" in pm.read_list(str(fx.main)).why
    fx.put(fx.main, "atrio/private-text.txt", SECRET)
    with pytest.raises(tm.mt.Refusal, match="inside the repository"):
        pm.read_list(str(fx.main))


def test_the_merge_message_is_searched_too(fx):
    words(fx, "issue-quill\n")
    head = fx.branch("issue/docs", {"docs/a.md": "more\n"})
    silent(refused(fx, head, "the merge commit's message", brief="issue-quill"), "issue-quill")


def test_the_message_of_a_merge_made_again_is_searched_too(fx, monkeypatch):
    words(fx, "moved on the board only\n")  # words that only the second message holds
    run, _head, seen = tm.moving_merge(fx, monkeypatch, lambda f: f.records({"board/state/tl.md": "moved\n"}))
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(fx.root / "config"))
    with pytest.raises(tm.mt.Refusal, match="the merge commit's message"):
        run()
    assert fx.origin_main() == seen["moved"]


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
