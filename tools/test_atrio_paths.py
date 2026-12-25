"""Tests for tools/atrio_paths.py (brief ceo-trio-20261211-1, lane A1)."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_paths as tp  # noqa: E402

# a fixture copy of the config's shape, not the repository's own .claude/atrio.json
REAL_CONFIG = TOOLS / "fixtures" / "atrio_config.json"
CONFIG = {
    "paths": {
        "code": ["skills/**/*.py", "install.ps1", "tools/**"],
        "docs": ["README.md", "NOTICE", "docs/**", "board/**"],
        "ceo_gated": ["skills/atrio/STANDARD.md", "skills/*/SKILL.md", "CLAUDE.md", "LICENSE"],
        "governing": [".claude/**"],
    }
}


@pytest.mark.parametrize("path,expected", [
    # governing: hit, deep hit, case and separator, near miss
    (".claude/atrio.json", "governing"),
    (".claude/a/b/c.md", "governing"),
    (".CLAUDE/atrio.json", "governing"),
    (".claude\\settings.json", "governing"),
    ("claude/atrio.json", "code"),
    (".claudex/atrio.json", "code"),
    # ceo_gated: each pattern, near misses
    ("skills/atrio/STANDARD.md", "ceo_gated"),
    ("skills/atrio/standard.md", "ceo_gated"),
    ("skills/atrio/OTHER.md", "code"),
    ("skills/atrio/SKILL.md", "ceo_gated"),
    ("skills/a/b/SKILL.md", "code"),
    ("skills/SKILL.md", "code"),
    ("CLAUDE.md", "ceo_gated"),
    ("docs/CLAUDE.md", "docs"),
    ("LICENSE", "ceo_gated"),
    ("LICENSE.txt", "code"),
    # code
    ("skills/x.py", "code"),
    ("skills/a/b/c.py", "code"),
    ("skills/x.txt", "code"),
    ("install.ps1", "code"),
    ("install.ps2", "code"),
    ("tools/atrio_paths.py", "code"),
    ("tools/a/b/c.txt", "code"),
    ("toolsx/a.txt", "code"),
    # docs
    ("README.md", "docs"),
    ("README.mdx", "code"),
    ("NOTICE", "docs"),
    ("docs/a/b.md", "docs"),
    ("board/x.md", "docs"),
    ("board/a/b/c.md", "docs"),
    ("boardx/x.md", "code"),
    # in no list
    ("unlisted/file.bin", "code"),
    ("x", "code"),
    (".", "governing"),
    # git names are classed literally: a worktree prefix is not stripped
    (".worktrees/x/docs/payload.py", "governing"),
    (".worktrees/x/board/reviews/fake.md", "governing"),
    (".worktrees/x/README.md", "governing"),
    (".worktrees/x/.claude/atrio.json", "governing"),
    (".claude", "code"),
    (".worktrees/x", "governing"),
])
def test_classify(path, expected):
    assert tp.classify(path, CONFIG) == expected


@pytest.mark.parametrize("bad", ["docs/../.claude/settings.json", "docs\\..\\.claude\\x", "..", "a/.."])
def test_classify_dotdot_raises(bad):
    with pytest.raises(tp.PathError):
        tp.classify(bad, CONFIG)


def test_most_protective_class_wins():
    config = {"paths": {k: ["a/**"] for k in tp.CLASSES}}
    assert tp.classify("a/b", config) == "governing"
    config["paths"]["governing"] = []
    assert tp.classify("a/b", config) == "ceo_gated"
    config["paths"]["ceo_gated"] = []
    assert tp.classify("a/b", config) == "code"
    config["paths"]["code"] = []
    assert tp.classify("a/b", config) == "docs"


def test_todays_config_parses_and_classifies():
    config = tp.load_config(REAL_CONFIG)
    for name, patterns in config["paths"].items():
        for pattern in patterns:
            hit = pattern.replace("**", "d/e").replace("*", "x")
            expected = name
            if name == "code" and pattern == "skills/**/*.py":
                hit = "skills/d/e/f.py"
            assert tp.classify(hit, config) == expected, (name, pattern, hit)
            near = "zz/" + hit
            assert tp.classify(near, config) == "code", near


# -- parsing ---------------------------------------------------------------

def _bad(text):
    with pytest.raises(tp.ConfigError):
        tp.parse_config(text)


def test_parse_good():
    assert tp.parse_config(json.dumps(CONFIG))["paths"]["governing"] == [".claude/**"]


@pytest.mark.parametrize("text", [
    "", "not json", "[]", "null", "{}", '{"paths": null}', '{"paths": []}', '{"paths": "x"}',
    json.dumps({"paths": {k: v for k, v in CONFIG["paths"].items() if k != "governing"}}),
    json.dumps({"paths": {**CONFIG["paths"], "docs": "docs/**"}}),
    json.dumps({"paths": {**CONFIG["paths"], "code": [1]}}),
    json.dumps({"paths": {**CONFIG["paths"], "code": [""]}}),
    json.dumps({"paths": {**CONFIG["paths"], "code": None}}),
])
def test_parse_bad(text):
    _bad(text)


@pytest.mark.parametrize("pattern", [
    ".claude\\**", "/.claude/**", "docs/", "/", "a//b", "./docs/**", "docs/./x", "../x", "a/../b", ".", "..",
])
def test_parse_bad_pattern(pattern):
    _bad(json.dumps({"paths": {**CONFIG["paths"], "governing": [pattern]}}))


def test_load_file_with_bom(tmp_path):
    f = tmp_path / "c.json"
    f.write_bytes(b"\xef\xbb\xbf" + json.dumps(CONFIG).encode())
    assert tp.load_config(f) == CONFIG


def test_errors_are_value_errors():
    assert issubclass(tp.ConfigError, ValueError) and issubclass(tp.PathError, ValueError)


def test_parse_none_raises_config_error():
    _bad(None)


def test_load_missing_file(tmp_path):
    with pytest.raises(tp.ConfigError):
        tp.load_config(tmp_path / "nope.json")


def test_load_file(tmp_path):
    f = tmp_path / "c.json"
    f.write_text(json.dumps(CONFIG), encoding="utf-8")
    assert tp.load_config(f) == CONFIG


# -- to_repo_relative --------------------------------------------------------

@pytest.fixture
def root(tmp_path):
    r = tmp_path / "repo"
    (r / "sub").mkdir(parents=True)
    (r / ".git").mkdir()
    (tmp_path / "outside").mkdir()
    return r


class _Os:
    """`os` for atrio_paths alone, with some functions of os.path replaced: pytest itself keeps the real ones."""

    def __init__(self, **path):
        self.path = _OsPath(path)

    def __getattr__(self, name):
        return getattr(os, name)


class _OsPath:
    def __init__(self, replaced):
        self.__dict__.update(replaced)

    def __getattr__(self, name):
        return getattr(os.path, name)


def _folds(root):
    """True when the disk below `root` takes `.GIT` for its `.git`, as Windows' and macOS's do."""
    return os.path.exists(os.path.join(root, ".GIT"))


def _keep_the_callers_letters(monkeypatch):
    """Make realpath keep the letters it is given, as it does everywhere but on Windows."""
    monkeypatch.setattr(tp, "_REALPATH_SPELLS", False)
    if os.name == "nt":
        monkeypatch.setattr(tp, "os", _Os(realpath=os.path.abspath))


def _abs(root, tail):
    return str(root) + os.sep + tail


def test_inputs_with_odd_separators(root):
    assert tp.to_repo_relative(_abs(root, "a/b.py"), root) == "a/b.py"
    assert tp.to_repo_relative(_abs(root, "a\\b.py"), root) == "a/b.py"
    assert tp.to_repo_relative(_abs(root, "./a//b.py"), root) == "a/b.py"
    assert tp.to_repo_relative(_abs(root, "sub/../a.py"), root) == "a.py"
    assert tp.to_repo_relative(_abs(root, "sub/.."), root) == "."


def test_absolute_inside(root):
    assert tp.to_repo_relative(str(root / "sub" / "f.py"), root) == "sub/f.py"
    assert tp.to_repo_relative(str(root), root) == "."


def test_absolute_outside_and_escape(root):
    assert tp.to_repo_relative(str(root.parent / "outside" / "f"), root) is None
    assert tp.to_repo_relative(_abs(root, "../outside/f"), root) is None
    assert tp.to_repo_relative(_abs(root, "sub/../../f"), root) is None
    assert tp.to_repo_relative(_abs(root, "..\\f"), root) is None
    # a sibling sharing the root's name as a prefix is outside
    (root.parent / "repo2").mkdir()
    assert tp.to_repo_relative(str(root.parent / "repo2" / "f"), root) is None


@pytest.mark.parametrize("bad", ["a/b.py", ".claude/atrio.json", "../x", ".", "", "~/x", "~", "~\\x", None, 5, b"/x"])
def test_non_absolute_or_non_string_raises(root, bad):
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(bad, root)


def test_classify_non_string_raises():
    for bad in (None, 5, b"x"):
        with pytest.raises(tp.PathError):
            tp.classify(bad, CONFIG)


@pytest.mark.skipif(os.name != "nt", reason="Windows path forms")
class TestWindowsForms:
    @pytest.fixture(autouse=True)
    def tree(self, root):
        _checkout(root / ".worktrees" / "x")

    def _gov(self, form, root):
        rel = tp.to_repo_relative(form, root)
        assert rel.lower() == ".claude/atrio.json", form
        assert tp.classify(rel, CONFIG) == "governing"

    def test_extended_length_prefix(self, root):
        plain = str(root / ".worktrees" / "x" / ".claude" / "atrio.json")
        self._gov("\\\\?\\" + plain, root)
        self._gov("//?/" + plain.replace("\\", "/"), root)
        self._gov("\\\\?\\" + plain.upper(), root)

    def test_git_bash_drive_form(self, root):
        plain = str(root / ".worktrees" / "x" / ".claude" / "atrio.json").replace("\\", "/")
        self._gov("/" + plain[0].lower() + plain[2:], root)
        self._gov("/" + plain[0].upper() + plain[2:], root)

    def test_worktree_through_prefix_forms(self, root):
        plain = str(root / ".worktrees" / "x" / ".claude" / "atrio.json")
        for form in ("\\\\?\\" + plain, "/" + plain[0].lower() + plain[2:].replace("\\", "/")):
            rel = tp.to_repo_relative(form, root)
            assert tp.classify(rel, CONFIG) == "governing", form

    def test_extended_length_outside_is_outside(self, root):
        assert tp.to_repo_relative("\\\\?\\" + str(root.parent / "outside" / "f"), root) is None

    @pytest.mark.parametrize("form", ["/tmp/atrio-x/f.txt", "\\tmp\\x\\proj\\.claude\\settings.json", "/tmp"])
    def test_a_drive_less_tmp_is_refused_never_outside(self, root, form):
        # Git Bash's `/tmp` is not mapped: a drive-less path is refused (never None, which would mean "outside")
        with pytest.raises(tp.PathError, match="d:/folder/file"):
            tp.to_repo_relative(form, root)

    def test_a_form_that_works_is_named_in_the_refusal(self, root):
        with pytest.raises(tp.PathError, match="d:/folder/file"):
            tp.to_repo_relative("/xx/f", root)

    @pytest.mark.parametrize("form", [
        "\\\\localhost\\D$\\x\\f", "//localhost/D$/x/f", "\\\\?\\UNC\\localhost\\D$\\x\\f",
        "//?/UNC/localhost/D$/x/f", "\\\\server\\share\\f", "\\\\?\\Volume{1}\\f", "/tmpx/f", "/x", "/",
        "D:rel\\f",
    ])
    def test_unc_and_unplaceable_forms_raise(self, root, form):
        with pytest.raises(tp.PathError):
            tp.to_repo_relative(form, root)


@pytest.mark.parametrize("tail,expected,cls", [
    (".worktrees/x/.claude/atrio.json", ".claude/atrio.json", "governing"),
    (".WORKTREES/X/.CLAUDE/atrio.json", None, "governing"),
    (".worktrees/x/.worktrees/y/.claude/z", ".worktrees/x/.worktrees/y/.claude/z", "governing"),
    (".worktrees/gone/docs/a.md", ".worktrees/gone/docs/a.md", "governing"),
    (".worktrees/x/skills/atrio/SKILL.md", "skills/atrio/SKILL.md", "ceo_gated"),
    (".worktrees/x/board/y.md", "board/y.md", "docs"),
    (".worktrees/x/a.py", "a.py", "code"),
    (".worktrees/x/docs/a.md", "docs/a.md", "docs"),
    (".worktrees/x", ".worktrees/x", "governing"),
    (".worktrees", ".worktrees", "governing"),
])
def test_worktree_target_end_to_end(root, tail, expected, cls):
    _checkout(root / ".worktrees" / "x")
    if expected is None:  # a disk that folds case finds the worktree; elsewhere this is another folder, and none
        expected = ".claude/atrio.json" if _folds(root) else tail
    rel = tp.to_repo_relative(_abs(root, tail), root)
    assert rel.lower() == expected.lower()
    assert tp.classify(rel, CONFIG) == cls


def test_realpath_to_unc_is_refused(root, monkeypatch):
    monkeypatch.setattr(os.path, "realpath", lambda p: "\\\\localhost\\X$\\f" if "esc" in str(p) else str(p))
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, "esc"), root)


@pytest.mark.skipif(os.name != "nt", reason="Windows case rules")
def test_windows_case(root):
    assert tp.to_repo_relative(str(root).upper() + "\\SUB\\F.PY", root).lower() == "sub/f.py"


# -- the closed name set and ASCII folding ------------------------------------

@pytest.mark.parametrize("name", ["docſ/x.py", "NOTıCE", "NOTİCE", "docs/é.md", "board./x.py", "docs /x.md",
                                  "CLAUDE.md.", "CLAUDE.md ", "LICENSE.", "skills/atrio/STANDARD.md.",
                                  "skills/new/SKILL.md::$DATA", "a:b", "a<b", "a?b", "a*b", "tab\tname",
                                  "ctl\x01", "CLAUDE~1/agents/x.md", "CLAUDE~1/settings.json", "docs/notes.md~",
                                  "docs\\payload.py", "docs/./payload.py", "docs//payload.py", "docs/", "",
                                  "./docs/a.md", ".claude\\settings.json", ".claude/agents/r\u00e9viewer.md",
                                  "skills/x\u00e9/SKILL.md", "docs/x~y.md", "~",
                                  ".worktrees/x/.claude/settings.json", ".WORKTREES/x/.claude/settings.json",
                                  ".git/config", "docs/.git/config", ".GIT/hooks/x", "a/.Git/b", ".git",
                                  ".worktrees/x/CLAUDE.md", ".worktrees/x/docs/a.md", ".worktrees", ".Worktrees/x"])
def test_classify_outside_plain_set_is_governing(name):
    assert tp.classify(name, CONFIG) == "governing"


@pytest.mark.parametrize("name", ["docſ/x.py", "NOTıCE", "NOTİCE", "board./x.py", "CLAUDE.md.", "x:y", "é"])
def test_outside_name_set_raises_on_disk_path(root, name):
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, name), root)


@pytest.mark.skipif(os.name != "nt", reason="Windows name rules")
@pytest.mark.parametrize("tail", ["CLAUDE.md.", "CLAUDE.md ", "skills\\new\\SKILL.md::$DATA", "board.\\x.py"])
def test_windows_dot_space_and_stream_names_raise(root, tail):
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(str(root) + "\\" + tail, root)


def test_legal_names_stay_legal(root):
    for name in (".claude/atrio.json", "my file-1_a.md", "a/b.c/d~e!f#g$h%i&j(k)l[m]n{o}p,q;r=s+t@u^v`w'x"):
        assert tp.to_repo_relative(_abs(root, name), root) == name


def test_ascii_fold_is_applied_both_sides():
    assert tp.classify(".CLAUDE/atrio.json", CONFIG) == "governing"
    assert tp.classify("README.MD", CONFIG) == "code"  # docs match with exact case
    assert tp.classify("README.md", CONFIG) == "docs"
    assert tp.classify("Skills/ATRIO/Skill.MD", CONFIG) == "ceo_gated"
    config = {"paths": {**CONFIG["paths"], "docs": ["DOCS/**"]}}
    assert tp.classify("DOCS/a.md", config) == "docs"
    assert tp.classify("docs/a.md", config) == "code"


@pytest.mark.parametrize("name,expected", [
    ("docs/.gitattributes", "code"), ("board/.gitignore", "code"), (".gitmodules", "code"),
    ("docs/.GITIGNORE", "code"), ("docs/a/.GitModules", "code"), ("board/x/.gitignore", "code"),
    ("DOCS/x.py", "code"), ("Docs/a.md", "code"), ("BOARD/x.md", "code"), ("readme.md", "code"),
    ("docs/a.md", "docs"), ("docs/.gitkeep", "docs"), ("board/b/.gitignored", "docs"),
    ("skills/.gitignore", "code"), (".claude/.gitignore", "governing"), ("CLAUDE.MD", "ceo_gated"),
])
def test_git_control_files_and_docs_exact_case(name, expected):
    assert tp.classify(name, CONFIG) == expected


def test_parse_refuses_non_ascii_pattern():
    _bad(json.dumps({"paths": {**CONFIG["paths"], "docs": ["docſ/**"]}}, ensure_ascii=False))


# -- root ------------------------------------------------------------------------

def test_root_must_be_an_existing_directory(root, tmp_path):
    f = tmp_path / "afile"
    f.write_text("x")
    for bad in ("", str(tmp_path / "missing"), str(f), "relative/dir", "~", None, 5):
        with pytest.raises(tp.PathError):
            tp.to_repo_relative(_abs(root, "a.py"), bad)


def test_root_without_git_directory_is_refused(root):
    (root / ".git").rmdir()
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, "a.py"), root)
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, "a.py"), root / "sub")


def test_root_that_is_a_worktree_is_refused(root):
    (root / ".git").rmdir()
    (root / ".git").write_text("gitdir: ../elsewhere\n")
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, "a.py"), root)


def test_main_checkout_root_with_git_dir_is_accepted(root):
    assert tp.to_repo_relative(_abs(root, "a.py"), root) == "a.py"


def test_root_whose_gitdir_is_a_plain_folder_is_refused(root, tmp_path):
    (root / ".git").rmdir()
    plain = tmp_path / "plainfolder"
    plain.mkdir()
    (root / ".git").write_text("gitdir: %s\n" % str(plain).replace("\\", "/"))
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(_abs(root, "a.py"), root)


def test_a_real_submodule_is_accepted_as_root(tmp_path):
    def git(cwd, *args):
        tp.run_git(["-c", "protocol.file.allow=always", "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
                   cwd=cwd, check=True, capture_output=True, timeout=120)
    sub_src, parent = tmp_path / "subsrc", tmp_path / "parent"
    for folder in (sub_src, parent):
        folder.mkdir()
        git(folder, "init", "-q")
        (folder / "f.txt").write_text("x\n")
        git(folder, "add", "f.txt")
        git(folder, "commit", "-q", "-m", "init")
    git(parent, "submodule", "add", "-q", str(sub_src).replace("\\", "/"), "sub")
    inner = parent / "sub"
    assert (inner / ".git").is_file()
    assert (inner / ".git").read_text().startswith("gitdir: ../.git/modules/sub")
    assert tp.to_repo_relative(str(inner / "f.txt"), inner) == "f.txt"


@pytest.mark.skipif(os.name != "nt", reason="Windows path forms")
def test_git_bash_root_form_is_understood(root):
    bash = "/" + str(root)[0].lower() + str(root)[2:].replace("\\", "/")
    assert tp.to_repo_relative(_abs(root, ".claude/x"), bash) == ".claude/x"


# -- config files ---------------------------------------------------------------

def test_load_utf16_raises_config_error(tmp_path):
    f = tmp_path / "c.json"
    f.write_bytes(json.dumps(CONFIG).encode("utf-16"))
    with pytest.raises(tp.ConfigError):
        tp.load_config(f)


def _link(target, link):
    """Directory symlink, or a junction on Windows when symlinks are not permitted."""
    try:
        os.symlink(target, link, target_is_directory=True)
    except (OSError, NotImplementedError):
        if os.name != "nt":
            pytest.skip("symlinks not permitted here")
        subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)],
                       check=True, capture_output=True, timeout=60)


def test_link_cannot_disguise(root, tmp_path):
    _link(root / "sub", root / "link")
    assert tp.to_repo_relative(_abs(root, "link/f.py"), root) == "sub/f.py"
    _link(tmp_path / "outside", root / "esc")
    assert tp.to_repo_relative(_abs(root, "esc/f.py"), root) is None
    (root / ".claude").mkdir()
    _link(root / ".claude", root / "innocent")
    rel = tp.to_repo_relative(_abs(root, "innocent/atrio.json"), root)
    assert tp.classify(rel, CONFIG) == "governing"


# -- place: the name and the worktree it lies in ---------------------------------

def _checkout(folder, main=False):
    """Make `folder` a linked worktree of the repository above it, with the files `git worktree add` writes, or a
    repository of its own (a `.git` folder)."""
    folder.mkdir(parents=True, exist_ok=True)
    if main:
        (folder / ".git").mkdir()
        return
    repo = [above for above in folder.parents if (above / ".git").is_dir()][-1]
    record = repo / ".git" / "worktrees" / "-".join(folder.relative_to(repo).parts)
    record.mkdir(parents=True, exist_ok=True)
    (record / "HEAD").write_text("ref: refs/heads/w\n", encoding="utf-8")
    (record / "commondir").write_text("../..\n", encoding="utf-8")
    (record / "gitdir").write_text((folder / ".git").as_posix() + "\n", encoding="utf-8")
    (folder / ".git").write_text("gitdir: %s\n" % record.as_posix(), encoding="utf-8")


@pytest.mark.parametrize("tail,name,slug", [
    ("tools/a.py", "tools/a.py", None),
    (".worktrees/x/tools/a.py", "tools/a.py", "x"),
    (".worktrees/x/a.py", "a.py", "x"),
    (".worktrees/x/../y/tools/a.py", "tools/a.py", "y"),
    (".worktrees/x/../../tools/a.py", "tools/a.py", None),
    (".worktrees/x/.worktrees/y/tools/a.py", ".worktrees/x/.worktrees/y/tools/a.py", None),      # two levels
    (".worktrees/x/.worktrees/a.py", ".worktrees/a.py", "x"),          # its name is governing
    (".worktrees/x/new/deep/a.py", "new/deep/a.py", "x"),              # folders that are not there yet
    (".worktrees/plain/a.py", ".worktrees/plain/a.py", None),                           # a folder that is no worktree
    (".worktrees/not-there/a.py", ".worktrees/not-there/a.py", None),
    (".worktrees/repo/a.py", ".worktrees/repo/a.py", None),                            # a repository of its own
    (".worktrees/issue/foo/a.py", ".worktrees/issue/foo/a.py", None),                   # a worktree made one level deeper
    (".worktrees/x/inner/a.py", ".worktrees/x/inner/a.py", None),                   # one inside another
    (".worktrees/x/inner/deep/a.py", ".worktrees/x/inner/deep/a.py", None),
    (".worktrees/x/lib/own/a.py", ".worktrees/x/lib/own/a.py", None),               # a repository inside one
    (".worktrees/x/lib/a.py", "lib/a.py", "x"),
    (".worktrees/x", ".worktrees/x", None),
    (".worktrees/a.py", ".worktrees/a.py", None),
    (".worktrees", ".worktrees", None),
    ("sub/.worktrees/x/a.py", "sub/.worktrees/x/a.py", None),
    ("", ".", None),
    ("../outside/a.py", None, None),
])
def test_place_gives_the_name_and_the_slug(root, tail, name, slug):
    trees = root / ".worktrees"
    for folder in ("x", "y", "x/.worktrees/y", "issue/foo", "x/inner"):
        _checkout(trees / folder)
    for folder in ("repo", "x/lib/own"):
        _checkout(trees / folder, main=True)
    (trees / "plain").mkdir()
    assert tp.place(_abs(root, tail), root)[:2] == (name, slug)
    assert tp.to_repo_relative(_abs(root, tail), root) == name
    if name and name.startswith(".worktrees/"):
        assert tp.unsure(name) and tp.classify(name, CONFIG) == "governing"
    else:
        assert name is None or not tp.unsure(name)


@pytest.mark.parametrize("tail,folder", [
    ("tools/a.py", None), (".worktrees/a.py", None), ("../outside/a.py", None),
    (".worktrees/x/a.py", ".worktrees/x"), (".worktrees/issue/foo/a.py", None),
    (".worktrees/x/.worktrees/y/a.py", None),
])
def test_place_gives_the_folder_the_name_is_read_from(root, tail, folder):
    _checkout(root / ".worktrees" / "x")
    found = tp.place(_abs(root, tail), root)[2]
    assert found == (folder and os.path.join(os.path.realpath(root), *folder.split("/")))


def test_only_the_exact_name_of_the_worktrees_folder_gives_a_slug(root):
    _checkout(root / ".WORKTREES" / "x")                               # the disk's own spelling decides
    for tail in (".WORKTREES/x/tools/a.py", ".worktrees/x/tools/a.py"):
        name, slug, folder = tp.place(_abs(root, tail), root)
        assert (name.lower(), slug, folder) == (".worktrees/x/tools/a.py", None, None)
        assert tp.unsure(name) and tp.classify(name, CONFIG) == "governing"


def test_another_spelling_of_a_name_is_the_same_name_where_the_disk_folds_case(root, monkeypatch):
    _keep_the_callers_letters(monkeypatch)
    _checkout(root / ".worktrees" / "x")
    other = str(root.parent / "REPO")
    if not _folds(root):                                               # there it is another folder, outside
        assert tp.to_repo_relative(_abs(other, "sub/a.py"), root) is None
        assert tp.to_repo_relative(_abs(root, "SUB/a.py"), root) == "SUB/a.py"
        return
    assert tp.to_repo_relative(_abs(other, "SUB/New/A.py"), root) == "sub/New/A.py"     # what is not there: as given
    assert tp.to_repo_relative(_abs(root, "SUB/a.py"), other) == "sub/a.py"
    assert tp.place(_abs(other, ".WORKTREES/X/a.py"), root)[:2] == ("a.py", "x")
    (root / ".worktrees").rename(root / "moved")
    (root / "moved").rename(root / ".WORKTREES")
    assert tp.place(_abs(root, ".worktrees/x/a.py"), root) == (".WORKTREES/x/a.py", None, None)


def test_a_name_with_other_letters_is_spelled_as_the_disk_does(tmp_path, monkeypatch):
    _keep_the_callers_letters(monkeypatch)
    project = tmp_path / "Jos\u00e9" / "repo"
    (project / ".git").mkdir(parents=True)
    given = str(tmp_path / "JOS\u00c9" / "repo" / "a.py")
    assert tp.to_repo_relative(given, project) == ("a.py" if _folds(project) else None)
    assert tp._folded("Jose\u0301") == tp._folded("JOS\u00c9")


def test_a_name_below_a_file_is_not_there(root, monkeypatch):
    _checkout(root / ".worktrees" / "x")
    look = tp._lstat

    def lstat(path):  # as Linux and macOS answer; Windows says "not found"
        try:
            return look(path)
        except FileNotFoundError:
            raise NotADirectoryError(path) from None
    monkeypatch.setattr(tp, "_lstat", lstat)
    assert not tp.holds_git(str(root / ".worktrees" / "x" / ".git"))
    assert tp.place(_abs(root, ".worktrees/x/.git/config"), root)[:2] == (".git/config", "x")
    assert tp.classify(".git/config", CONFIG) == "governing"
    assert tp.place(_abs(root, ".worktrees/plain/a.py"), root) == (".worktrees/plain/a.py", None, None)


@pytest.mark.parametrize("blind", [".git", os.path.join("tools", ".git")])
@pytest.mark.parametrize("error", [PermissionError, ValueError])
def test_place_gives_no_slug_when_it_cannot_look(root, monkeypatch, blind, error):
    _checkout(root / ".worktrees" / "x")
    assert tp.place(_abs(root, ".worktrees/x/tools/a.py"), root)[:2] == ("tools/a.py", "x")
    look = tp._lstat

    def lstat(path):
        if path.endswith(os.path.join("x", blind)):
            raise error("no look")
        return look(path)
    monkeypatch.setattr(tp, "_lstat", lstat)
    assert tp.place(_abs(root, ".worktrees/x/tools/a.py"), root) == (".worktrees/x/tools/a.py", None, None)


# -- a linked worktree in the main checkout, outside `.worktrees/` ----------------

def _pointer(folder, target):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / ".git").unlink(missing_ok=True)  # git's own is hidden on Windows, which refuses to write over it
    (folder / ".git").write_text("gitdir: %s\n" % target, encoding="utf-8")


@pytest.mark.parametrize("tail,name", [
    ("docs/in/a.md", "docs/in//a.md"), ("docs/in/skills/x/y.py", "docs/in//skills/x/y.py"),
    ("deep/README.md", "deep//README.md"), ("docs/in/.worktrees/x/a.md", "docs/in//.worktrees/x/a.md"),
    ("docs/in", "docs/in"), ("docs/a.md", "docs/a.md"), ("docs/inner/a.md", "docs/inner/a.md"),
])
def test_a_name_in_a_linked_worktree_elsewhere_is_marked(root, tail, name):
    for folder in ("docs/in", "deep"):
        _checkout(root / folder)
    assert tp.place(_abs(root, tail), root) == (name, None, None)
    assert tp.to_repo_relative(_abs(root, tail), root) == name
    assert tp.unsure(name) == ("//" in name)
    assert (tp.classify(name, CONFIG) == "governing") == ("//" in name)


def _git_directory(folder, linked=False):
    folder.mkdir(parents=True)
    (folder / "HEAD").write_text("ref: refs/heads/m\n", encoding="utf-8")
    if linked:
        (folder / "commondir").write_text("../..\n", encoding="utf-8")


def test_a_git_file_that_shows_no_repository_of_its_own_marks_the_name(root, tmp_path):
    docs = root / "docs"
    _git_directory(root / ".git" / "modules" / "m" / "worktrees" / "t", linked=True)
    _git_directory(tmp_path / "other" / ".git" / "worktrees" / "t", linked=True)
    (tmp_path / "no-head").mkdir()
    _pointer(docs / "relative", "../../.git/worktrees/r")              # worktree.useRelativePaths
    _pointer(docs / "pruned", (root / ".git" / "worktrees" / "gone").as_posix())
    _pointer(docs / "modules-tree", "../../.git/modules/m/worktrees/t")
    _pointer(docs / "others", (tmp_path / "other" / ".git" / "worktrees" / "t").as_posix())
    _pointer(docs / "no-target", "../../.git/modules/gone")
    _pointer(docs / "no-head", (tmp_path / "no-head").as_posix())
    _pointer(docs / "nul-byte", "a\0b")
    (docs / "odd").mkdir()
    (docs / "odd" / ".git").write_text("not a pointer\n", encoding="utf-8")
    for folder in ("relative", "pruned", "modules-tree", "others", "no-target", "no-head", "nul-byte", "odd"):
        assert tp.to_repo_relative(_abs(root, "docs/%s/a.md" % folder), root) == "docs/%s//a.md" % folder


def _junction(target, link):
    """A junction on Windows, a symlink elsewhere; it may lead to a place that is not there."""
    if os.name != "nt":
        return os.symlink(target, link, target_is_directory=True)
    subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True, capture_output=True, timeout=60)


def test_the_roots_own_git_directory_is_no_other_folders(root, tmp_path):
    docs, own = root / "docs", root / ".git"
    for folder in (own, own / "modules"):
        folder.mkdir(exist_ok=True)
        (folder / "HEAD").write_text("ref: refs/heads/m\n", encoding="utf-8")
    _git_directory(own / "worktrees" / "lost")                         # a record without its `commondir`
    _git_directory(own / "worktrees" / "kept", linked=True)
    _git_directory(own / "other" / "modules" / "m")
    _junction(own, tmp_path / "way")
    _pointer(docs / "by-hand", "../../.git")
    _pointer(docs / "full", own.as_posix())
    _pointer(docs / "lost", (own / "worktrees" / "lost").as_posix())
    _pointer(docs / "modules", "../../.git/modules")
    _pointer(docs / "deeper", "../../.git/other/modules/m")
    _pointer(docs / "by-link", (tmp_path / "way").as_posix())
    for folder, target in (("j-root", own), ("j-lost", own / "worktrees" / "lost"),
                           ("j-kept", own / "worktrees" / "kept"), ("j-gone", own / "worktrees" / "gone")):
        (docs / folder).mkdir()
        _junction(target, docs / folder / ".git")
    for folder in sorted(os.listdir(docs)):
        assert tp.to_repo_relative(_abs(root, "docs/%s/a.md" % folder), root) == "docs/%s//a.md" % folder
        assert tp.place_into(_abs(root, "docs/" + folder), root) == "docs/%s//" % folder
    if _folds(root):
        _pointer(docs / "case", "../../.GIT")
        assert tp.to_repo_relative(_abs(root, "docs/case/a.md"), root) == "docs/case//a.md"


def test_a_git_link_to_a_repository_of_its_own_keeps_the_names(root, tmp_path):
    for name, target in (("module", root / ".git" / "modules" / "m"), ("separate", tmp_path / "gitdirs" / "own")):
        _git_directory(target)
        (root / "docs" / name).mkdir(parents=True)
        _junction(target, root / "docs" / name / ".git")
        assert tp.to_repo_relative(_abs(root, "docs/%s/a.md" % name), root) == "docs/%s/a.md" % name


def test_only_the_start_of_a_git_file_is_read(root, tmp_path):
    own = tmp_path / "gitdirs" / "own"
    _git_directory(own)
    space = tp._POINTER_LIMIT - len("gitdir: \n") - len(own.as_posix())
    for more, name in ((0, "docs/in/a.md"), (1, "docs/in//a.md")):  # spaces fill the line
        _pointer(root / "docs" / "in", " " * (space + more) + own.as_posix())
        assert tp.to_repo_relative(_abs(root, "docs/in/a.md"), root) == name
    (root / "docs" / "in" / ".git").write_text("x" * 1000000, encoding="utf-8")
    with pytest.raises(OSError):
        tp._git_dir(str(root / "docs" / "in"))
    assert not tp._is_main_checkout(str(root / "docs" / "in"))


@pytest.mark.parametrize("target", ["//host/share/m", "\\\\host\\share\\m", "/\\host/share/m", "//?/C:/m", "//./C:/m",
                                    "\\\\?\\C:\\m"])
def test_a_network_or_device_name_is_told_by_its_text(root, monkeypatch, target):
    _pointer(root / "docs" / "in", target)
    looked = []

    def seen(look):
        def noted(path):
            looked.append(str(path))
            return look(path)
        return noted
    monkeypatch.setattr(tp, "os", _Os(**{name: seen(getattr(os.path, name))
                                         for name in ("isdir", "isfile", "exists", "realpath")}))
    assert tp.to_repo_relative(_abs(root, "docs/in/a.md"), root) == "docs/in//a.md"
    # every look stays in the project. Only Windows reads a backslash as a separator: elsewhere such a target is a
    # plain file name below docs/in, and a look at it asks no other computer
    tops = [os.path.normcase(top) for top in (str(root), os.path.realpath(root))]
    for path in looked:
        local = os.path.normcase(os.path.normpath(path[4:] if os.name == "nt" and path[:4] == "\\\\?\\" else path))
        assert any(local == top or local.startswith(top + os.sep) for top in tops), path
    assert looked


def test_a_repository_of_its_own_in_the_main_checkout_keeps_its_names(root, tmp_path):
    _checkout(root / "docs" / "own", main=True)
    _git_directory(root / ".git" / "modules" / "docs" / "module")
    _pointer(root / "docs" / "module", "../../.git/modules/docs/module")
    _git_directory(tmp_path / "gitdirs" / "separate")
    _pointer(root / "docs" / "separate", (tmp_path / "gitdirs" / "separate").as_posix())
    for folder in ("own", "module", "separate"):
        name = "docs/%s/a.md" % folder
        assert tp.place(_abs(root, name), root) == (name, None, None)


def test_a_git_name_that_cannot_be_looked_at_marks_the_name(root, monkeypatch):
    _checkout(root / "docs" / "own", main=True)
    assert tp.to_repo_relative(_abs(root, "docs/own/a.md"), root) == "docs/own/a.md"
    look = tp._lstat

    def lstat(path):
        if path.endswith(os.path.join("own", ".git")):
            raise PermissionError("no look")
        return look(path)
    monkeypatch.setattr(tp, "_lstat", lstat)
    assert tp.to_repo_relative(_abs(root, "docs/own/a.md"), root) == "docs/own//a.md"


def test_a_git_file_that_cannot_be_read_marks_the_name(root, monkeypatch):
    _checkout(root / "docs" / "in")
    look = tp._git_dir

    def blind(folder):
        if folder.endswith("in"):
            raise PermissionError("no look")
        return look(folder)
    monkeypatch.setattr(tp, "_git_dir", blind)
    assert tp.to_repo_relative(_abs(root, "docs/in/a.md"), root) == "docs/in//a.md"
    assert tp.to_repo_relative(_abs(root, "docs/a.md"), root) == "docs/a.md"


def _by_git(folder, *lines):
    for args in lines:
        out = tp.run_git(["-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "protocol.file.allow=always"]
                         + args.split(), cwd=str(folder), capture_output=True, text=True, timeout=120)
        assert out.returncode == 0, out.stderr


def test_worktrees_made_by_git_itself(tmp_path):
    project = _git_file_project(tmp_path)                              # its git directory lies elsewhere
    _by_git(project, "commit -q --allow-empty -m x", "worktree add -q docs/in -b a",
            "worktree add -q .worktrees/x -b b")
    assert tp.place(str(project / "docs" / "in" / "a.md"), project)[0] == "docs/in//a.md"
    assert tp.place(str(project / ".worktrees" / "x" / "a.md"), project)[:2] == ("a.md", "x")


def test_worktrees_and_repositories_made_by_git_in_the_main_checkout(tmp_path):
    source, project = tmp_path / "source", tmp_path / "project"
    for folder in (source, project):
        folder.mkdir()
        _by_git(folder, "init -q", "commit -q --allow-empty -m x")
    _by_git(project, "worktree add -q docs/in -b a", "worktree add -q docs/net -b b", "worktree add -q docs/wsl -b c",
            "submodule add -q ../source docs/module", "init -q docs/own",
            "init -q --separate-git-dir ../elsewhere docs/separate")
    _by_git(source, "worktree add -q ../project/docs/others -b a")
    drive, rest = os.path.splitdrive(project.as_posix())
    letter = drive[:1].lower() or "c"
    _pointer(project / "docs" / "net", "//localhost/%s$%s/.git/worktrees/net" % (letter, rest))
    _pointer(project / "docs" / "wsl", "/mnt/%s%s/.git/worktrees/wsl" % (letter, rest))
    names = {"in": "docs/in//a.md", "net": "docs/net//a.md", "wsl": "docs/wsl//a.md", "others": "docs/others//a.md",
             "module": "docs/module/a.md", "own": "docs/own/a.md", "separate": "docs/separate/a.md"}
    moved = tmp_path / "moved"
    for place in (project, moved):
        if place == moved:
            project.rename(moved)
        for folder, name in names.items():
            assert tp.to_repo_relative(str(place / "docs" / folder / "a.md"), place) == name, (place, folder)


def test_a_git_directory_that_git_shares_or_half_forgot_marks_the_name(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    _by_git(project, "init -q", "commit -q --allow-empty -m x", "worktree add -q docs/in -b a")
    (project / ".git" / "worktrees" / "in" / "commondir").unlink()
    _by_git(project, "init -q --separate-git-dir %s docs/x" % os.path.relpath(project / ".git", project))
    assert (project / "docs" / "x" / ".git").is_file()
    for folder in ("in", "x"):
        assert tp.to_repo_relative(str(project / "docs" / folder / "a.md"), project) == "docs/%s//a.md" % folder
    assert tp.to_repo_relative(str(project / "docs" / "a.md"), project) == "docs/a.md"


def test_place_into_names_what_a_folder_would_hold(root, tmp_path):
    for folder in (".worktrees/x", ".worktrees/x/inner", "docs/in"):
        _checkout(root / folder)
    _checkout(root / ".worktrees" / "clone", main=True)
    (root / "docs" / "a.md").write_text("a", encoding="utf-8")
    (root / ".worktrees" / "x" / "docs").mkdir()
    for tail, name in [("docs", "docs/"), ("docs/in/", "docs/in//"), (".worktrees/x", ""),
                       (".worktrees/x/docs", "docs/"),
                       (".worktrees/x/inner", ".worktrees/x/inner/"), (".worktrees/clone", ".worktrees/clone/"),
                       (".worktrees", ".worktrees/"), ("", ""), ("..", None),
                       ("docs/a.md", None), (".worktrees/not-there", None)]:
        assert tp.place_into(_abs(root, tail), root) == name, tail
    with pytest.raises(tp.PathError):
        tp.place_into("docs", root)


def test_place_raises_as_to_repo_relative_does(root):
    for bad in ("tools/a.py", "~/a.py", None, _abs(root, ".worktrees/x/a\x01b")):
        with pytest.raises(tp.PathError):
            tp.place(bad, root)


def test_place_reads_the_slug_after_links_are_followed(root, tmp_path):
    _checkout(root / ".worktrees" / "x")
    (root / ".worktrees" / "x" / "tools").mkdir()
    _link(root, root / ".worktrees" / "back")                          # a "worktree" that is the main checkout
    assert tp.place(_abs(root, ".worktrees/back/sub/a.py"), root)[:2] == ("sub/a.py", None)
    _link(root / "sub", root / ".worktrees" / "x" / "sub")             # a folder of one that is the main checkout's
    assert tp.place(_abs(root, ".worktrees/x/sub/a.py"), root)[:2] == ("sub/a.py", None)
    _link(root / ".worktrees" / "x" / "tools", root / "in")            # and the other way round
    assert tp.place(_abs(root, "in/a.py"), root)[:2] == ("tools/a.py", "x")
    _link(tmp_path / "outside", root / ".worktrees" / "out")
    assert tp.place(_abs(root, ".worktrees/out/a.py"), root) == (None, None, None)


# -- importing under -I --------------------------------------------------------

def test_import_under_isolated_mode():
    code = ("import sys; sys.path.insert(0, sys.argv[1]); import atrio_paths; "
            "print(atrio_paths.classify('.claude/x', {'paths': {'governing': ['.claude/**'], "
            "'ceo_gated': [], 'code': [], 'docs': []}}))")
    out = subprocess.run([sys.executable, "-I", "-c", code, str(TOOLS)],
                         capture_output=True, text=True, timeout=60)
    assert out.stdout.strip() == "governing", out.stderr


def test_isolated_mode_without_caller_path_fails():
    out = subprocess.run([sys.executable, "-I", "-c", "import atrio_paths"],
                         capture_output=True, text=True, cwd=str(TOOLS), timeout=60)
    assert out.returncode != 0


@pytest.mark.real_checkout
def test_every_tracked_path_classes_as_a_plain_match():
    """An independent reading of the config: plain case-insensitive full_match, most protective first."""
    from pathlib import PurePosixPath
    config = tp.load_config(REAL_CONFIG)
    top = tp.run_git(["rev-parse", "--show-toplevel"], cwd=str(TOOLS.parent), capture_output=True, text=True,
                     timeout=60)
    if top.returncode != 0 or os.path.realpath(top.stdout.strip()) != os.path.realpath(str(TOOLS.parent)):
        pytest.skip("not this repository's own checkout")
    out = tp.run_git(["ls-files", "-z"], cwd=str(TOOLS.parent), capture_output=True, timeout=60)
    assert out.returncode == 0
    names = [n.decode("utf-8") for n in out.stdout.split(b"\0") if n]
    assert names
    for name in names:
        expected = "code"
        for cls in tp.CLASSES:
            if any(PurePosixPath(name).full_match(p, case_sensitive=(cls == "docs")) for p in config["paths"][cls]):
                expected = cls
                break
        assert tp.classify(name, config) == expected, name


# -- a `.git` file: a submodule-style project (finding 12) -------------------------

def _git_file_project(tmp_path):
    """A repository whose `.git` is a file `gitdir: ...`, made by git itself (--separate-git-dir)."""
    project = tmp_path / "sub"
    project.mkdir()
    (tmp_path / "gitdirs").mkdir()
    out = tp.run_git(["init", "-q", "--separate-git-dir", str(tmp_path / "gitdirs" / "sub"), str(project)],
                     capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    assert (project / ".git").is_file()
    return project


def test_a_git_file_project_is_a_main_checkout(tmp_path):
    project = _git_file_project(tmp_path)
    assert tp.to_repo_relative(str(project / "docs" / "a.md"), project) == "docs/a.md"
    assert tp.to_repo_relative(str(project), project) == "."


def test_a_linked_worktrees_git_file_is_not_a_main_checkout(tmp_path):
    gitdir = tmp_path / "main" / ".git" / "worktrees" / "w"
    gitdir.mkdir(parents=True)
    (gitdir / "commondir").write_text("../..\n")
    wt = tmp_path / "w"
    wt.mkdir()
    (wt / ".git").write_text("gitdir: %s\n" % gitdir)
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(str(wt), wt)


@pytest.mark.parametrize("text", ["not a pointer\n", "gitdir: ../nowhere\n", "gitdir: .git\n", ""])
def test_a_git_file_without_a_usable_target_is_refused(tmp_path, text):
    (tmp_path / ".git").write_text(text)
    with pytest.raises(tp.PathError):
        tp.to_repo_relative(str(tmp_path), tmp_path)
