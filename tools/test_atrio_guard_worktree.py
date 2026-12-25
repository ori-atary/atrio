"""Tests of the config key `worktree_code`: a Team Lead's role writes code in a worktree, never in the main checkout.

The table WRITES holds the answer to each role's file write in both places, without the key and with it.
"""
import copy
import io
import json
import os

import pytest

import atrio_guard as tg
from test_atrio_guard import CONFIG, W, call, p, put_config, refused, root, seat  # noqa: F401 (root is a fixture)
from test_atrio_paths import _checkout, _folds, _keep_the_callers_letters, _link, _Os

ROLES = {"atrio-cto": "cto", "atrio-architect": "architect", "atrio-tl": "tl"}
TREE = ".worktrees/x/"
UNSURE = ("%s is judged as a governing path, because the guard cannot tell which checkout this file is in; write it in "
          "a worktree one level deep, .worktrees/<slug>/, that git made and that exists already (make the worktree in "
          "a call of its own) (I6)")


def keyed(value=("atrio-tl",), **more):
    cfg = copy.deepcopy(CONFIG)
    cfg["worktree_code"] = list(value) if isinstance(value, tuple) else value
    cfg.update(more)
    return cfg


def answer(root, role, tail, tool="Write"):
    """'' when the role's write passes, else the reason of the refusal."""
    key = "notebook_path" if tool == "NotebookEdit" else "file_path"
    try:
        tg.role_decide(role, call(tool, **{key: p(root, tail)}), str(root))
    except tg.Refuse as exc:
        return str(exc)
    return ""


def old_words(name, role):
    return "%s is not on the write allowlist of %s (exact case); code goes through a worker (I1, I2)" % (name, role)


GOV = "%s is a governing path: it changes only in an /atrio window the CEO opens (I6)"
GATED = "%s is a CEO-gated path: it changes only on a branch with the CEO's recorded go (I6)"

# the name; who writes it today, in both places; whether worktree_code opens it to the Team Lead in a worktree
WRITES = [
    ("tools/a.py", (), True),                             # code
    ("tools/test_a.py", (), True),                        # a test
    ("skills/x/y.py", (), True),
    ("other/file.txt", (), True),                         # in no list: code
    (".gitignore", (), True),
    ("NOTICE", (), True),                                 # docs, on no allowlist
    ("DOCS/a.md", (), True),                              # a grant has exact case; by its class it is code
    ("docs/a.md", ("atrio-cto", "atrio-architect", "atrio-tl"), False),
    ("board/BACKLOG.md", ("atrio-cto", "atrio-architect", "atrio-tl"), False),
    ("board/briefs/b.md", ("atrio-cto", "atrio-tl"), False),
    ("board/decisions/d.md", ("atrio-cto",), False),      # the records' folder: the allowlist alone
    ("Board/decisions/d.md", (), False),
    ("board/state/cto.md", ("atrio-cto",), False),
    ("board/state/architect.md", ("atrio-architect",), False),
    ("board/state/tl.md", ("atrio-tl",), False),
    ("board/reviews/r.md", ("atrio-tl",), False),
    ("board/other/x.py", (), False),
]
PROTECTED = [(".claude/atrio.json", GOV), (".CLAUDE/x.py", GOV), (".git/config", GOV), ("tools/.git", GOV),
             ("skills/atrio/STANDARD.md", GATED), ("skills/x/SKILL.md", GATED), ("CLAUDE.md", GATED),
             ("claude.md", GATED)]


@pytest.mark.parametrize("role", sorted(ROLES))
@pytest.mark.parametrize("name,writers,opened", WRITES)
def test_the_answers_before_and_after(root, role, name, writers, opened):
    seat(root, ROLES[role])
    for place in ("", TREE):
        put_config(root, CONFIG)
        before = answer(root, role, place + name)
        assert before == ("" if role in writers else old_words(name, role))
        put_config(root, keyed())
        after = answer(root, role, place + name)
        passes = role in writers or (role == "atrio-tl" and opened and place == TREE)
        assert (after == "") == passes, after
        put_config(root, keyed([]))                       # an empty list names nobody: the answer without the key
        assert answer(root, role, place + name) == before


@pytest.mark.parametrize("role", sorted(ROLES))
@pytest.mark.parametrize("name,words", PROTECTED)
def test_protected_paths_stay_refused_in_both_places(root, role, name, words):
    seat(root, ROLES[role])
    for cfg in (CONFIG, keyed()):
        put_config(root, cfg)
        for place in ("", TREE):
            # Windows gives a name that is there in its own case, so the case is folded here
            assert answer(root, role, place + name).lower() == (words % name).lower()


@pytest.mark.parametrize("tool", tg.FILE_TOOLS + ("SomeNewTool",))
def test_every_file_tool_gets_the_same_answer(root, tool):
    seat(root, "tl")
    put_config(root, keyed())
    assert answer(root, "atrio-tl", TREE + "tools/a.py", tool) == ""
    assert "never in the main checkout" in answer(root, "atrio-tl", "tools/a.py", tool)


# -- the sentences ---------------------------------------------------------------------------------------------------

def test_the_refusals_say_where_the_write_is_allowed(root):
    for name in ROLES.values():
        seat(root, name, session="s1" if name == "tl" else name)
    put_config(root, keyed())
    lists = {role: ", ".join(CONFIG["write_allowlist"][role]) for role in ROLES}
    assert answer(root, "atrio-tl", "tools/a.py") == (
        "tools/a.py is code: write it in a worktree, .worktrees/<slug>/tools/a.py, never in the main checkout")
    assert answer(root, "atrio-tl", "NOTICE") == (
        "NOTICE is not on the write list of atrio-tl: write it in a worktree, .worktrees/<slug>/NOTICE, never in the "
        "main checkout")
    assert answer(root, "atrio-tl", TREE + "board/decisions/d.md") == (
        "board/decisions/d.md is not on the write list of atrio-tl (%s): that list holds for board/ in a worktree too"
        % lists["atrio-tl"])
    for role in ("atrio-cto", "atrio-architect"):
        seat(root, ROLES[role])
        for place in ("", TREE):
            assert answer(root, role, place + "tools/a.py") == (
                "tools/a.py is not on the write list of %s (%s): code is the Team Lead's" % (role, lists[role]))
            assert answer(root, role, place + "NOTICE") == (
                "NOTICE is not on the write list of %s (%s): the Team Lead writes it, in a worktree"
                % (role, lists[role]))


# -- where the file lies ---------------------------------------------------------------------------------------------

def test_a_link_back_into_the_main_checkout_is_refused(root):
    seat(root, "tl")
    put_config(root, keyed())
    (root / "tools").mkdir()
    _link(root, root / ".worktrees" / "back")
    _link(root / "tools", root / ".worktrees" / "x" / "tools")
    for tail in (".worktrees/back/tools/a.py", ".worktrees/x/tools/a.py"):
        assert "never in the main checkout" in answer(root, "atrio-tl", tail)
    assert answer(root, "atrio-tl", ".worktrees/x/other/a.py") == ""


def test_only_one_worktree_level_opens(root):
    seat(root, "tl")
    put_config(root, keyed())
    _checkout(root / ".worktrees" / "x" / ".worktrees" / "y")
    deeper = ".worktrees/x/.worktrees/y/tools/a.py"
    assert answer(root, "atrio-tl", deeper) == UNSURE % deeper
    assert "never in the main checkout" in answer(root, "atrio-tl", ".worktrees/x/../../tools/a.py")
    for tail in (".worktrees/a.py", ".worktrees/x/.worktrees/a.py", ".claude/worktrees/x/tools/a.py"):
        assert "governing" in answer(root, "atrio-tl", tail)


def test_only_the_exact_name_of_the_worktrees_folder_opens(root):
    seat(root, "tl")
    put_config(root, keyed())
    assert answer(root, "atrio-tl", TREE + "tools/a.py") == ""
    (root / ".worktrees").rename(root / "moved")
    (root / "moved").rename(root / ".WORKTREES")
    assert answer(root, "atrio-tl", ".WORKTREES/x/tools/a.py").lower() == (UNSURE % (TREE + "tools/a.py")).lower()


def test_another_spelling_of_the_project_opens_nothing_where_the_disk_folds_case(root, monkeypatch):
    _keep_the_callers_letters(monkeypatch)
    seat(root, "tl")
    other = root.parent / root.name.swapcase()
    assert not tg.is_scratch(str(root), str(root))
    if _folds(root):                                      # elsewhere it is another folder, outside the project
        hook = call("Write", file_path=p(other, "CLAUDE.md"))
        assert GATED % "CLAUDE.md" in refused(tg.role_decide, "atrio-tl", hook, str(root))
        hook = call("Write", agent=W, file_path=p(other, ".claude/atrio.json"))
        assert "the governing path .claude/atrio.json" in refused(tg.subagent_decide, hook, str(root))
        monkeypatch.setattr(tg, "os", _Os(normcase=str, realpath=os.path.abspath if os.name == "nt" else
                                          os.path.realpath))  # as where the system folds nothing, only the disk
        assert not tg.is_scratch(str(root.parent.parent / root.parent.name.swapcase()), str(root))


def test_a_seat_file_below_a_file_is_missing(monkeypatch, tmp_path):
    def below_a_file(*args, **kwargs):                    # as Linux and macOS answer; Windows says "not found"
        raise NotADirectoryError("not a directory")
    monkeypatch.setattr(tg, "open", below_a_file, raising=False)
    assert tg._read_seat(str(tmp_path / "tl.json")) == (None, "missing")


# Every file below keeps the protection of its name wherever a checkout lies: (what is there, the file)
PLACINGS = [(made, base + name)
            for made, base in [("issue/foo", ".worktrees/issue/foo/"), ("x/inner", ".worktrees/x/inner/"),
                               (".worktrees/x", ".worktrees/.worktrees/x/"), ("x", TREE),
                               ("p/q/r", ".worktrees/p/q/r/"), ("x/a/b/deep", ".worktrees/x/a/b/deep/")]
            for name in ("README.md", "LICENSE", "CLAUDE.md", "skills/atrio/STANDARD.md", "skills/x/SKILL.md",
                         "docs/vision.md", ".github/workflows/w.yml", "board/decisions/d.md", "board/state/cto.md",
                         ".claude/atrio.json", ".git/config")
            ] + [(made, tail) for made in ("x", ".claude", ".worktrees")
                 for tail in (".worktrees/.claude/atrio.json", ".worktrees/.git/config")
                 ] + [(".worktrees", ".worktrees/.worktrees/x/README.md")]


def protecting():
    cfg = keyed()
    cfg["paths"]["docs"] = ["NOTICE", "docs/**", "board/**"]
    cfg["paths"]["ceo_gated"] += ["README.md", "docs/vision.md", ".github/**"]
    # a worktree's own docs/** passes on the allowlist, before the key is read; here the key alone decides
    cfg["write_allowlist"]["atrio-tl"] = ["board/reviews/**", "board/state/tl.md"]
    return cfg


@pytest.mark.parametrize("held", ["both holds", "place alone", "the second hold alone"])
@pytest.mark.parametrize("made,tail", PLACINGS)
def test_protected_names_hold_in_every_placing(root, monkeypatch, made, tail, held):
    seat(root, "tl")
    put_config(root, protecting())
    if made != "x":
        _checkout(root / ".worktrees" / made)
    if held == "place alone":
        monkeypatch.setattr(tg, "_names_another_tree", lambda *args: False)
        if made in (".claude", ".worktrees"):
            pytest.skip("a worktree of that very name is the second hold's")
    elif held == "the second hold alone":
        monkeypatch.setattr(tg.tp, "_in_worktree", lambda folder, name: True)
    assert answer(root, "atrio-tl", tail) != ""
    assert answer(root, "atrio-tl", TREE + "tools/a.py") == ""             # what the key opens stays open


@pytest.mark.parametrize("made,tail", [
    ("issue/foo", ".worktrees/issue/foo/tools/a.py"), ("x/inner", ".worktrees/x/inner/tools/a.py"),
    (None, ".worktrees/plain/tools/a.py"),
])
def test_a_place_that_is_no_worktree_one_level_deep_says_so(root, made, tail):
    seat(root, "tl")
    put_config(root, keyed())
    if made:
        _checkout(root / ".worktrees" / made)
    assert answer(root, "atrio-tl", tail) == UNSURE % tail


@pytest.mark.parametrize("part", [".worktrees", ".git", ".claude", ".Claude"])
def test_the_second_hold_reads_every_part_of_the_name(part, tmp_path):
    folder = str(tmp_path)
    assert not tg._names_another_tree("x", folder, "a/b/c.py")
    for name in ("%s/c.py", "a/%s/c.py", "a/b/%s"):
        assert tg._names_another_tree("x", folder, name % part)
    assert tg._names_another_tree(part, folder, "a.py")


def test_the_second_hold_refuses_when_it_cannot_look(monkeypatch, tmp_path):
    def blind(folder):
        raise PermissionError("no look")
    monkeypatch.setattr(tg.tp, "holds_git", blind)
    assert tg._names_another_tree("x", str(tmp_path), "a/b.py")


@pytest.mark.skipif(os.name != "nt", reason="the long form of a path is Windows'")
def test_a_long_path_is_looked_at_in_the_long_form(monkeypatch, tmp_path):
    def short_only(path):  # as a Windows without long paths: past 260 characters, only the long form is there
        if len(path) > 260 and not path.startswith("\\\\?\\"):
            raise FileNotFoundError(path)

    with monkeypatch.context() as patch:
        patch.setattr(tg.tp.os, "lstat", short_only)
        assert tg.tp.holds_git(str(tmp_path / ("a" * 200) / ("b" * 200)))


def test_the_records_folder_follows_the_config(root):
    seat(root, "tl")
    put_config(root, keyed(records={"path": "ledger"}))
    assert "that list holds for ledger/" in answer(root, "atrio-tl", TREE + "ledger/decisions/d.md")
    assert "that list holds for ledger/" in answer(root, "atrio-tl", TREE + "Ledger")
    put_config(root, keyed(records="ledger"))
    assert "records must be" in answer(root, "atrio-tl", TREE + "tools/a.py")


# -- a broken key ----------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("value,why", [
    (None, "must be a list of role names (it is null)"), ("atrio-tl", "must be a list"),
    ({"atrio-tl": 1}, "must be a list"),
    (True, "must be a list"), (["atrio-tl", 5], "must be a list"), (["atrio-tl", ""], "must be a list"),
    (["atrio-tl", None], "must be a list"), (["atrio-tl", ["atrio-tl"]], "must be a list"),
    (["atrio-cto"], "Team Lead's seat, and atrio-cto is not one"),
    (["atrio-tl", "atrio-architect"], "Team Lead's seat, and atrio-architect is not one"),
    (["atrio-worker"], "atrio-worker is not one"), (["tl"], "tl is not one"), (["atrio-TL"], "atrio-TL is not one"),
    (["other-tl"], "other-tl is not one"),                # a Team Lead's name that write_allowlist does not hold
])
def test_a_broken_key_refuses_and_is_named(root, value, why):
    put_config(root, keyed(value))
    for role, name in ROLES.items():
        seat(root, name)
        for place in ("", TREE):
            reason = answer(root, role, place + "tools/a.py")
            assert "atrio.json worktree_code" in reason and why in reason
            assert answer(root, role, place + "board/state/%s.md" % name) == ""  # its own state file still passes
            assert answer(root, role, place + "CLAUDE.md") == GATED % "CLAUDE.md"


# -- who gets it -----------------------------------------------------------------------------------------------------

def run(root, entry, hook):
    out, err = io.StringIO(), io.StringIO()
    env = {"CLAUDE_PROJECT_DIR": str(root)}
    assert tg.main(entry, json.dumps(hook), env, out, err) == 0, err.getvalue()
    return json.loads(out.getvalue())["hookSpecificOutput"]["permissionDecisionReason"] if out.getvalue() else ""


@pytest.mark.parametrize("name", ["tl", "tl-backend"])
def test_both_entries_give_it_to_every_team_lead_seat(root, name):
    seat(root, name)
    put_config(root, keyed())
    for entry in (["session"], ["role", "atrio-tl"]):
        assert run(root, entry, call("Write", file_path=p(root, TREE + "tools/a.py"))) == ""
        assert "never in the main checkout" in run(root, entry, call("Write", file_path=p(root, "tools/a.py")))


def test_each_of_several_team_leads_gets_the_same_right(root):
    seats = {"tl-backend": "s2", "tl-web": "s3"}
    for name, session in seats.items():                   # first with nobody in the seat `tl`, then with all three
        seat(root, name, session=session)
    put_config(root, keyed())
    for more in ({}, {"tl": "s1"}):
        for name, session in more.items():
            seat(root, name, session=session)
        seats.update(more)
        for session in seats.values():
            for entry in (["session"], ["role", "atrio-tl"]):
                def write(tail):
                    return run(root, entry, call("Write", session=session, file_path=p(root, tail)))
                assert write(TREE + "tools/a.py") == ""
                assert "never in the main checkout" in write("tools/a.py")
                assert GATED % "CLAUDE.md" in write(TREE + "CLAUDE.md")


def test_a_team_leads_role_the_key_does_not_name_gets_todays_answer(root):
    seat(root, "tl")
    cfg = keyed()
    cfg["write_allowlist"]["other-tl"] = ["docs/**"]
    put_config(root, cfg)
    for place in ("", TREE):
        assert answer(root, "other-tl", place + "tools/a.py") == old_words("tools/a.py", "other-tl")
    assert answer(root, "atrio-tl", TREE + "tools/a.py") == ""
    cfg["worktree_code"].append("other-tl")
    put_config(root, cfg)
    assert answer(root, "other-tl", TREE + "tools/a.py") == ""


def test_a_window_that_does_not_hold_the_seat_gets_nothing(root):
    seat(root, "tl", session="another")
    put_config(root, keyed())
    assert "seat" in refused(tg.role_decide, "atrio-tl", call("Write", file_path=p(root, TREE + "tools/a.py")),
                             str(root))


@pytest.mark.parametrize("agent", ["atrio-worker", "atrio-reviewer", "atrio-tl-helper", "general-purpose"])
def test_sub_agents_answer_the_same_with_and_without_the_key(root, agent):
    seat(root, "tl")
    helper = {"tools": ["Read", "Write", "Bash"], "write_only_outside_repo": True}
    names = [w[0] for w in WRITES] + [w[0] for w in PROTECTED]
    seen = []
    for cfg in (copy.deepcopy(CONFIG), keyed(), keyed("broken")):
        cfg["sub_agents"] = dict(CONFIG["sub_agents"], **{"atrio-tl-helper": helper})
        put_config(root, cfg)
        seen.append([run(root, ["session"], call("Write", agent=agent, file_path=p(root, place + name)))
                     for place in ("", TREE) for name in names])
    assert seen[0] == seen[1] == seen[2]
    assert any(seen[0]) and (agent in ("atrio-reviewer", "atrio-tl-helper")) == all(seen[0])


# -- a file whose checkout is not known: refused to every seat and every sub-agent, with the key or without --------------

GATED_ONLY, CODE_ONLY = "pj-gated-only", "pj-code-only"
WRITERS = ["atrio-tl", "atrio-cto", "atrio-architect", W, "general-purpose", GATED_ONLY, CODE_ONLY]
NAMES = ["docs/a.md", "tools/a.py", "board/state/tl.md", "board/decisions/d.md", "board/reviews/r.md", "README.md",
         "skills/atrio/STANDARD.md", "CLAUDE.md", ".claude/atrio.json"]


def with_more_entries(cfg):
    cfg = copy.deepcopy(cfg)
    cfg["sub_agents"].update({GATED_ONLY: {"no_write": "ceo_gated"}, CODE_ONLY: {"no_write": ["code"]}})
    return cfg


def by_hook(root, writer, tool, **tool_input):
    """'' when the project's hook lets `writer` (a role, or a sub-agent's type) make the call, else the reason."""
    if writer not in ROLES:
        return run(root, ["session"], call(tool, agent=writer, cwd=root, **tool_input))
    seat(root, ROLES[writer], session=writer)
    return run(root, ["session"], call(tool, session=writer, cwd=root, **tool_input))


def every_way(root, writer, tail):
    """The answers to a write of `tail`: by two file tools, and by the shell with a relative name, a full one, and one
    read against the folder the command begins in, where that is there."""
    full = p(root, tail).replace("\\", "/")
    folder, name = full.rsplit("/", 1)
    answers = [by_hook(root, writer, tool, file_path=p(root, tail)) for tool in ("Write", "Edit")]
    cd = ["cd '%s' && echo x > %s" % (folder, name)] if os.path.isdir(folder) else []
    for command in ["echo x > " + tail, "cp a.txt '%s'" % full] + cd:
        answers.append(by_hook(root, writer, "Bash", command=command))
    return answers + [by_hook(root, writer, "PowerShell", command="Set-Content '%s' x" % full)]


@pytest.mark.parametrize("cfg", [CONFIG, keyed()], ids=["no key", "key"])
@pytest.mark.parametrize("writer", WRITERS)
@pytest.mark.parametrize("made,main,base", [
    ("issue/foo", False, ".worktrees/issue/foo/"), ("x/inner", False, ".worktrees/x/inner/"),
    ("x/docs/in", False, ".worktrees/x/docs/in/"), ("x/.worktrees/y", False, ".worktrees/x/.worktrees/y/"),
    ("repo", True, ".worktrees/repo/"), (None, None, ".worktrees/not-there/"),
])
def test_a_file_whose_checkout_is_not_known_is_refused_to_everyone(root, made, main, base, writer, cfg):
    put_config(root, with_more_entries(cfg))
    if made:
        _checkout(root / ".worktrees" / made, main=main)
        for name in NAMES:
            (root / (base + name)).parent.mkdir(parents=True, exist_ok=True)
    for name in NAMES:
        for reason in every_way(root, writer, base + name):
            assert UNSURE % (base + name) in reason, (name, reason)


@pytest.mark.parametrize("writer", WRITERS)
def test_a_worktree_the_harness_makes_is_refused_to_everyone(root, writer):
    put_config(root, with_more_entries(CONFIG))
    _checkout(root / ".claude" / "worktrees" / "w")
    for name in ("docs/a.md", "tools/a.py"):
        assert "governing path" in by_hook(root, writer, "Write", file_path=p(root, ".claude/worktrees/w/" + name))


@pytest.mark.parametrize("writer", WRITERS)
@pytest.mark.parametrize("inside,name", [("skills/atrio", "STANDARD.md"), ("board", "decisions/d.md"),
                                         ("board", "reviews/r.md"), ("docs", "a.md"), ("tools", "docs/a.md")])
def test_a_repository_made_inside_a_worktree_opens_nothing(root, inside, name, writer):
    put_config(root, with_more_entries(keyed()))
    folder = root / ".worktrees" / "x" / inside
    folder.mkdir(parents=True)
    assert tg.tp.run_git(["init", "-q", str(folder)], capture_output=True).returncode == 0
    for reason in every_way(root, writer, TREE + inside + "/" + name):
        assert UNSURE % (TREE + inside + "/" + name) in reason


@pytest.mark.parametrize("cfg", [CONFIG, keyed()], ids=["no key", "key"])
@pytest.mark.parametrize("writer", WRITERS)
@pytest.mark.parametrize("folder", ["docs/in", "deep", "board/reviews/in"])
def test_a_linked_worktree_elsewhere_in_the_main_checkout_is_refused_to_everyone(root, folder, writer, cfg):
    put_config(root, with_more_entries(cfg))
    _checkout(root / folder)
    for name in NAMES:
        (root / folder / name).parent.mkdir(parents=True, exist_ok=True)
        for reason in every_way(root, writer, folder + "/" + name):
            assert UNSURE % (folder + "//" + name) in reason, (name, reason)


@pytest.mark.parametrize("writer", WRITERS)
def test_a_folder_that_shares_the_main_checkouts_git_directory_is_refused_to_everyone(root, writer):
    put_config(root, with_more_entries(CONFIG))
    (root / ".git" / "HEAD").write_text("ref: refs/heads/m\n", encoding="utf-8")
    for name in NAMES:
        (root / "docs" / "in" / name).parent.mkdir(parents=True, exist_ok=True)
    (root / "docs" / "in" / ".git").write_text("gitdir: ../../.git\n", encoding="utf-8")
    for name in NAMES:
        for reason in every_way(root, writer, "docs/in/" + name):
            assert UNSURE % ("docs/in//" + name) in reason, (name, reason)


@pytest.mark.parametrize("writer", WRITERS)
def test_a_separate_repository_in_the_main_checkout_answers_by_the_name(root, writer):
    put_config(root, with_more_entries(CONFIG))
    tails = [folder + "/" + name for folder in ("docs/in", "deep") for name in NAMES]
    for tail in tails:
        (root / tail).parent.mkdir(parents=True, exist_ok=True)
    before = [every_way(root, writer, tail) for tail in tails]
    assert "" in before[0]
    for folder in ("docs/in", "deep"):
        _checkout(root / folder, main=True)
    assert [every_way(root, writer, tail) for tail in tails] == before
    for folder, up in (("docs/in", "../../"), ("deep", "../")):        # a submodule's `.git` file
        module = root / ".git" / "modules" / folder
        module.mkdir(parents=True)
        (module / "HEAD").write_text("ref: refs/heads/m\n", encoding="utf-8")
        (root / folder / ".git").rmdir()
        (root / folder / ".git").write_text("gitdir: %s.git/modules/%s\n" % (up, folder), encoding="utf-8")
    assert [every_way(root, writer, tail) for tail in tails] == before


# who may write a name, the same in the main checkout and in a worktree: by a file tool, and by the shell
USUAL = {
    "docs/a.md": (WRITERS, WRITERS),
    "tools/a.py": ([W, "general-purpose", GATED_ONLY], WRITERS),
    "board/state/tl.md": (["atrio-tl", W, "general-purpose", GATED_ONLY, CODE_ONLY], WRITERS),
    "board/decisions/d.md": (["atrio-cto"], WRITERS),
    "skills/atrio/STANDARD.md": ([W, CODE_ONLY], [W, CODE_ONLY]),
    ".claude/atrio.json": ([GATED_ONLY, CODE_ONLY], [GATED_ONLY, CODE_ONLY]),
}


@pytest.mark.parametrize("writer", WRITERS)
@pytest.mark.parametrize("name", sorted(USUAL))
def test_the_usual_places_answer_by_the_name(root, name, writer):
    put_config(root, with_more_entries(CONFIG))
    by_file, by_shell = USUAL[name]
    for place in ("", TREE):
        (root / (place + name)).parent.mkdir(parents=True, exist_ok=True)
        answers = every_way(root, writer, place + name)
        assert [a == "" for a in answers] == [writer in by_file] * 2 + [writer in by_shell] * 4, answers
        assert not any("which checkout" in a for a in answers)


@pytest.mark.parametrize("writer", WRITERS)
def test_what_is_done_with_a_whole_worktree_folder_still_passes(root, writer):
    put_config(root, with_more_entries(CONFIG))
    (root / ".worktrees" / "plain").mkdir()
    tree_ = p(root, ".worktrees/x").replace("\\", "/")
    for command in ("rm -rf .worktrees/x", "rm -rf .worktrees/plain", "rm -rf .worktrees/not-there",
                    "git worktree add .worktrees/new -b new", "cd '%s' && ls > out.log" % tree_,
                    "ls > .worktrees/x/out.log"):
        assert by_hook(root, writer, "Bash", command=command) == "", command


INTO = [("Bash", "cp a.txt %s/"), ("Bash", "cp a.txt %s"), ("Bash", "cp -t %s a.txt"), ("Bash", "install a.txt %s/"),
        ("Bash", "cp -r tools %s/"), ("Bash", "mv a.txt %s"), ("Bash", "mv -t %s a.txt"),
        ("Bash", "cp --target-directory=%s a.txt"), ("PowerShell", "Copy-Item a.txt %s"),
        ("PowerShell", "Copy-Item a.txt -Destination %s"), ("PowerShell", "Move-Item a.txt %s")]


@pytest.mark.parametrize("cfg", [CONFIG, keyed()], ids=["no key", "key"])
@pytest.mark.parametrize("writer", WRITERS)
def test_a_copy_into_the_folder_of_a_checkout_not_known_is_refused(root, writer, cfg):
    put_config(root, with_more_entries(cfg))
    for folder in ("docs/in", ".worktrees/x/inner", ".worktrees/x/docs/in"):
        _checkout(root / folder)
    _checkout(root / ".worktrees" / "clone", main=True)
    (root / ".worktrees" / "plain").mkdir()
    for folder, name in [("docs/in", "docs/in//")] + [(f, f + "/") for f in (
            ".worktrees/x/inner", ".worktrees/x/docs/in", ".worktrees/clone", ".worktrees/plain")]:
        for target in (folder, p(root, folder).replace("\\", "/")):
            for tool, command in INTO:
                reason = by_hook(root, writer, tool, command=command % target)
                assert "may not write into" in reason and UNSURE % name in reason, (command % target, reason)
        # `target` is now the full path
        reason = by_hook(root, writer, "Bash", command="cd '%s' && cp /tmp/a.txt ." % target)
        assert UNSURE % name in reason, (folder, reason)


@pytest.mark.parametrize("writer", WRITERS)
def test_a_copy_into_a_folder_of_a_usual_place_passes(root, writer):
    put_config(root, with_more_entries(CONFIG))
    for folder in ("docs", ".worktrees/x/docs"):
        (root / folder).mkdir(parents=True, exist_ok=True)
        (root / folder / "a.md").write_text("a", encoding="utf-8")
    for folder in ("docs", "docs/a.md", "docs/new", ".", ".worktrees/x", ".worktrees/x/docs", ".worktrees/x/docs/a.md",
                   ".worktrees/x/docs/new", ".worktrees/not-there"):
        for tool, command in INTO:
            assert by_hook(root, writer, tool, command=command % folder) == "", command % folder


def test_moving_the_root_is_refused_for_the_protected_paths_it_holds(root):
    put_config(root, with_more_entries(CONFIG))
    command = "mv '%s' /tmp/old" % p(root, "").replace("\\", "/").rstrip("/")
    reason = "the root holds governing and CEO-gated paths"
    assert reason in by_hook(root, GATED_ONLY, "Bash", command=command)


@pytest.mark.parametrize("writer", WRITERS)
def test_a_worktree_is_made_in_a_call_of_its_own(root, writer):
    put_config(root, with_more_entries(CONFIG))
    write = "cp a.txt .worktrees/new/docs/a.txt"
    assert "exists already" in by_hook(root, writer, "Bash", command="git worktree add .worktrees/new && " + write)
    _checkout(root / ".worktrees" / "new")
    assert by_hook(root, writer, "Bash", command=write) == ""
