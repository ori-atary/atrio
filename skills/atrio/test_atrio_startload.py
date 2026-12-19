"""Tests for atrio_startload.py, /atrio's start-load audit (brief atrio-20261216-2, Lane 107; consult
atrio-20261217-10, part 3: T1 to T8).

Each test builds a project in a temporary folder, with its own user folder and no managed folder, so none reads the
real home. The walk up from the project stops at the temporary folder.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atrio_startload as sl  # noqa: E402


class World:
    def __init__(self, base):
        self.top = base
        self.project = base / "work" / "proj"
        self.home = base / "home"
        self.project.mkdir(parents=True)
        self.home.mkdir()

    def write(self, path, text):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
        return path

    managed = None  # a folder holding the managed policy CLAUDE.md, when a test sets one

    def measure(self):
        return sl.measure(str(self.project), str(self.home), self.managed, str(self.top))

    def report(self):
        lines = []
        sl.report(str(self.project), str(self.home), self.managed, str(self.top), out=lines.append)
        return "\n".join(lines)

    def transcript(self, entries, name="a.jsonl"):
        folder = self.home / ".claude" / "projects" / sl.project_folder_name(str(self.project))
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / name
        path.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
        return path

    def memory(self, text):
        folder = self.home / ".claude" / "projects" / sl.project_folder_name(str(self.project)) / "memory"
        return self.write(folder / "MEMORY.md", text)


@pytest.fixture
def world(tmp_path, monkeypatch):
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)  # the machine's own setting must not reach a test
    return World(tmp_path)


def hook(name, stdout, event="SessionStart"):
    return {"type": "attachment", "attachment": {"type": "hook_success", "hookName": name, "hookEvent": event,
                                                 "stdout": stdout}}


USER = {"type": "user", "message": {"role": "user", "content": "hi"}}


def counted(data, label):
    return [i for i in data["files"] if i.label == label or i.label.startswith(label)]


def test_t1_threshold_is_above_not_at(world):
    world.write(world.project / "CLAUDE.md", "a" * 27000)
    data = world.measure()
    assert data["tokens"] == 10000
    assert "no proposal" in world.report()
    assert "PROPOSAL" not in world.report()
    world.write(world.project / "CLAUDE.md", "# Big\n" + "a" * 26995)
    data = world.measure()
    assert data["chars"] == 27001 and data["tokens"] == 10001
    assert "PROPOSAL" in world.report()


def test_t2_imports_four_hops_and_not_in_code(world):
    p = world.project
    world.write(p / "CLAUDE.md", "root @a.md\n```\n@fenced.md\n```\nand `see @span.md here` and `x` @@bad\n")
    for here, there in (("a", "b"), ("b", "c"), ("c", "d"), ("d", "e")):
        world.write(p / (here + ".md"), "x @%s.md\n" % there)
    world.write(p / "e.md", "end")
    world.write(p / "fenced.md", "fenced")
    world.write(p / "span.md", "span")
    names = {Path(i.path).name for i in world.measure()["files"]}
    assert names == {"CLAUDE.md", "a.md", "b.md", "c.md", "d.md"}


def test_t3_a_file_imported_twice_is_counted_once(world):
    p = world.project
    world.write(p / "CLAUDE.md", "@one.md\n@two.md\n")
    world.write(p / "one.md", "@shared.md\n")
    world.write(p / "two.md", "@shared.md\n")
    world.write(p / "shared.md", "s" * 100)
    paths = [Path(i.path).name for i in world.measure()["files"]]
    assert paths.count("shared.md") == 1


def test_t4_agents_md_only_without_a_claude_file_on_the_walk(world):
    world.write(world.project / "AGENTS.md", "agents rules")
    world.write(world.top / "work" / "CLAUDE.md", "ancestor")
    names = [Path(i.path).name for i in world.measure()["files"]]
    assert "CLAUDE.md" in names and "AGENTS.md" not in names
    (world.top / "work" / "CLAUDE.md").unlink()
    names = [Path(i.path).name for i in world.measure()["files"]]
    assert names == ["AGENTS.md"]
    world.write(world.project / ".claude" / "CLAUDE.md", "nested one")
    names = [Path(i.path).name for i in world.measure()["files"]]
    assert "AGENTS.md" not in names
    world.write(world.project / "CLAUDE.local.md", "local")
    assert len(world.measure()["files"]) == 2


def test_t5_memory_index_limits(world):
    world.memory("".join("line %d\n" % n for n in range(300)))
    memory = world.measure()["memory"]
    assert memory.lines == 200 and memory.text.endswith("line 199\n")
    world.memory("".join("x" * 299 + "\n" for _ in range(100)))
    memory = world.measure()["memory"]
    assert memory.chars == 25000


def test_t6_rules_with_paths_are_not_counted(world):
    rules = world.project / ".claude" / "rules"
    world.write(rules / "scoped.md", "---\npaths:\n  - src/**\n---\nbody")
    world.write(rules / "sub" / "plain.md", "---\ndescription: x\n---\nbody")
    world.write(rules / "top.md", "body")
    world.write(world.home / ".claude" / "rules" / "mine.md", "body")
    names = sorted(Path(i.path).name for i in world.measure()["files"])
    assert names == ["mine.md", "plain.md", "top.md"]
    assert "scoped.md" in world.report()  # listed as on demand


def test_t7_start_hooks_from_the_transcript(world):
    big = json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": "z" * 12000}})
    world.transcript([hook("SessionStart:startup", big), hook("SessionStart:clear", "plain text"),
                      hook("SessionStart:compact", "c" * 70), hook("SessionStart:resume", "r" * 70), USER,
                      hook("SessionStart:compact", "q" * 500),
                      hook("UserPromptSubmit", "prompt line", event="UserPromptSubmit"),
                      hook("UserPromptSubmit", "second", event="UserPromptSubmit")])
    data = world.measure()
    assert [h[1] for h in data["starts"]] == [2000, 10]
    assert data["prompt"][1] == len("prompt line")
    assert data["chars"] == 2000 + 10 + len("prompt line")
    world.transcript([hook("SessionStart:startup", "s" * 40), USER, hook("SessionStart:clear", "late" * 10)])
    assert [h[1] for h in world.measure()["starts"]] == [40]  # a start hook after the first prompt is not a start load
    for size, loaded in ((10000, 10000), (10001, 2000)):  # at the cap loaded whole, one over it a preview
        exact = json.dumps({"hookSpecificOutput": {"additionalContext": "e" * size}})
        world.transcript([hook("SessionStart:startup", exact), USER])
        assert world.measure()["starts"][0][1] == loaded


def test_the_total_is_the_sum_of_files_memory_and_hooks(world):
    world.write(world.project / "CLAUDE.md", "a" * 100)
    world.memory("m" * 50)
    world.transcript([hook("SessionStart:startup", "h" * 20), USER,
                      hook("UserPromptSubmit", "p" * 7, event="UserPromptSubmit")])
    data = world.measure()
    assert data["chars"] == 177 and data["tokens"] == sl.tokens(177)


def test_t7_no_transcript_reads_not_measured(world):
    world.write(world.project / "CLAUDE.md", "abc")
    assert "hooks: not measured" in world.report()
    world.transcript([hook("SessionStart:compact", "only compact"), USER])
    assert "hooks: not measured" in world.report()


def test_t7_the_newest_qualifying_transcript_is_read(world):
    old = world.transcript([hook("SessionStart:startup", "o" * 100), USER], "old.jsonl")
    new = world.transcript([hook("SessionStart:startup", "n" * 300), USER], "new.jsonl")
    os.utime(old, (1000, 1000))
    os.utime(new, (2000, 2000))
    assert world.measure()["starts"][0][1] == 300


def snapshot(root):
    out = {}
    for folder, _, files in os.walk(root):
        for name in files:
            path = os.path.join(folder, name)
            out[path] = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    return out


def test_t8_report_order_marker_and_no_writes(world):
    world.write(world.project / "CLAUDE.md", "".join("# H%d\n%s\n" % (n, "w" * 60) for n in range(130)))
    world.write(world.project / ".claude" / "rules" / "big.md", "b" * 9000)
    world.write(world.project / ".claude" / "rules" / "small.md", "s" * 30)
    before = snapshot(world.top)
    text = world.report()
    assert snapshot(world.top) == before
    sizes = [int(m.group(1)) for m in re.finditer(r"^\s+(\d+)  ", text, re.M)]
    assert sizes == sorted(sizes, reverse=True) and len(sizes) == 3
    assert "past the docs' guidance of 200 lines" in text
    assert "CEO's word" not in text  # at or under the threshold: nothing is proposed


def test_proposal_names_sections_and_stops_at_the_threshold(world):
    sections = "".join("## Rule %d\n%s\n" % (n, ("rule body %d " % n) * 700) for n in range(4))
    world.write(world.project / "CLAUDE.md", "# Top\nshort opening\n" + sections)
    data = world.measure()
    assert data["tokens"] > sl.THRESHOLD_TOKENS
    text = world.report()
    assert "PROPOSAL" in text and "'Rule " in text and "docs/start-rules/rule-" in text
    assert "Applies only on the CEO's word" in text
    chosen, projected, _ = sl.proposal(data["files"], data["tokens"])
    assert chosen and projected <= sl.THRESHOLD_TOKENS


def test_tokens_round_up_and_a_missing_file_is_nothing(world):
    assert sl.tokens(0) == 0 and sl.tokens(1) == 1 and sl.tokens(27) == 10 and sl.tokens(28) == 11
    assert world.measure()["tokens"] == 0


def test_main_prints_and_exits_zero(world, capsys):
    world.write(world.project / "CLAUDE.md", "hello")
    assert sl.main(["--project", str(world.project), "--home", str(world.home), "--managed", str(world.top / "none"),
                    "--walk-top", str(world.top)]) == 0
    assert "TOTAL" in capsys.readouterr().out
    assert sl.main(["--project", str(world.top / "missing")]) == 2


def test_the_audit_text_ties_to_the_script():
    """SKILL.md states the script, the threshold and the ratio; they equal the script's constants."""
    text = (HERE / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    flat = re.sub(r"\s+", " ", text)
    assert "atrio_startload.py" in flat
    threshold = re.search(r"Above ([\d,]+) estimated tokens \(not at it\)", flat)
    assert threshold and int(threshold.group(1).replace(",", "")) == sl.THRESHOLD_TOKENS
    ratio = re.search(r"characters divided by ([\d.]+), to the next whole number", flat)
    assert ratio and sl.Fraction(ratio.group(1)) == sl.CHARS_PER_TOKEN
    start = flat.index("**the start load,**")
    paragraph = flat[start:flat.index("**No role skill", start)]  # the paragraph of section 1, run in every mode
    assert "in every mode" in paragraph and "atrio_startload.py" in paragraph
    assert "only on the CEO's word" in paragraph or "applies only on the CEO's word" in paragraph
    assert "the project's main checkout" in paragraph
    assert "that git tracks" in paragraph and "when git cannot answer" in paragraph  # the script's privacy rule
    assert "never from `CLAUDE.local.md`" in paragraph
    for heading in ("6. **Show the CEO one page:**", "5. **The one page, then the writes.**"):  # modes A and B
        page = flat[flat.index(heading):][:900]
        assert "start load's total and any proposal" in page


def _skill_flat(path=None):
    text = (path or HERE / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    return re.sub(r"\s+", " ", text)


def _fold_slices(flat):
    a6 = flat[flat.index("6. **Show the CEO one page:**"):flat.index("7. **On go, this window applies")]
    a7 = flat[flat.index("7. **On go, this window applies"):flat.index("8. **A fresh Opus reviewer")]
    b5 = flat[flat.index("5. **The one page, then the writes.**"):flat.index("- **A re-run,**")]
    return a6, a7, b5


def check_the_fold_words(flat):
    a6, a7, b5 = _fold_slices(flat)
    for words in ("each line it will change", "as it is and as it will be"):
        assert words in a6
    for words in ("git status --porcelain --ignored", "git diff", "the backup below aside",
                  "the backup aside, as a fault", "any other changed line or file"):
        assert words in a7
    for words in ("each line it will change", "git status --porcelain --ignored", "git diff",
                  "any other changed line or file"):
        assert words in b5


def test_the_fold_words_are_pinned_in_modes_a_and_b():
    """The per-line page, the record-and-compare and the backup exception stay in the steps that state them."""
    check_the_fold_words(_skill_flat())


def test_the_user_and_the_managed_file_are_counted(world):
    world.write(world.project / "CLAUDE.md", "p" * 10)
    world.write(world.home / ".claude" / "CLAUDE.md", "u" * 20)
    world.write(world.top / "managed" / "CLAUDE.md", "m" * 30)
    world.managed = str(world.top / "managed")
    data = world.measure()
    by_label = {i.label: i.chars for i in data["files"]}
    assert by_label == {"instruction file": 10, "user instruction file": 20, "managed policy file": 30}
    assert data["chars"] == 60


def test_rules_imports_are_followed(world):
    world.write(world.project / ".claude" / "rules" / "r.md", "see @../../extra.md\n")
    world.write(world.project / "extra.md", "e" * 40)
    names = [(Path(i.path).name, i.label) for i in world.measure()["files"]]
    assert ("extra.md", "import") in names


def test_the_proposal_stops_at_the_threshold_and_not_before(world):
    body = "".join("## Rule %d\n%s\n" % (n, ("rule body %d " % n) * 700) for n in range(6))
    world.write(world.project / "CLAUDE.md", "# Top\nopening\n" + body)
    data = world.measure()
    chosen, projected, available = sl.proposal(data["files"], data["tokens"])
    assert projected <= sl.THRESHOLD_TOKENS and 0 < len(chosen) < available
    assert projected + chosen[-1][0] > sl.THRESHOLD_TOKENS  # the last move was needed


def test_the_guidance_mark_is_past_200_lines_not_at_it(world):
    world.write(world.project / "CLAUDE.md", "l\n" * 200)
    world.write(world.home / ".claude" / "CLAUDE.md", "l\n" * 201)
    text = world.report()
    marks = [line for line in text.splitlines() if "past the docs' guidance" in line]
    assert len(marks) == 1 and "user instruction file" in marks[0]


def test_the_proposal_draws_only_from_the_project(world):
    big = "# Big\n" + "".join("## S%d\n%s\n" % (n, "x " * 3000) for n in range(3))
    world.write(world.top / "work" / "CLAUDE.md", big)  # an ancestor folder's file
    world.write(world.home / ".claude" / "CLAUDE.md", big)
    world.write(world.top / "managed" / "CLAUDE.md", big)
    world.managed = str(world.top / "managed")
    world.write(world.project / "CLAUDE.md", "# Mine\n## Own\n" + "y " * 3000 + "\n@imp.md\n")
    world.write(world.project / "imp.md", "# Imported\n" + "z " * 3000)
    text = world.report()
    proposal = text[text.index("PROPOSAL"):]
    moves = [line for line in proposal.splitlines() if line.startswith("  - '")]
    assert moves and all(str(world.project) in line for line in moves)
    assert any("imp.md" in line for line in moves)  # an import of a project file is the project's to move
    foreign = [line for line in proposal.splitlines() if "not this project's to move" in line]
    assert len(foreign) == 3
    assert any("managed policy file" in line for line in foreign)


def test_a_counted_file_is_not_also_listed_on_demand(world):
    world.write(world.project / ".claude" / "CLAUDE.md", "nested")
    world.write(world.project / "sub" / "CLAUDE.md", "sub")
    text = world.report()
    assert "on demand, not counted: subfolder instruction file: %s" % (world.project / "sub" / "CLAUDE.md") in text
    assert "on demand, not counted: subfolder instruction file: %s" % (world.project / ".claude" / "CLAUDE.md") \
        not in text
    assert sum(1 for i in world.measure()["files"] if i.path.endswith("CLAUDE.md")) == 1


def test_the_memory_folder_is_found_by_its_exact_name_only(world):
    other = world.home / ".claude" / "projects" / sl.project_folder_name(str(world.project)).swapcase() / "memory"
    world.write(other / "MEMORY.md", "not mine")
    if os.path.isdir(world.home / ".claude" / "projects" / sl.project_folder_name(str(world.project))):
        pytest.skip("a case-insensitive disk resolves both names to one folder")
    assert world.measure()["memory"] is None
    assert "memory: no folder found" in world.report()


def test_an_import_is_labelled_plainly(world):
    world.write(world.project / "CLAUDE.md", "@a.md\n")
    world.write(world.project / "a.md", "a")
    text = world.report()
    assert "import, hop 1:" in text and "(import, hop" not in text


def test_skill_and_agent_definitions_are_listed_not_counted(world):
    world.write(world.project / ".claude" / "skills" / "x" / "SKILL.md", "s" * 500)
    world.write(world.project / ".claude" / "agents" / "w.md", "a" * 500)
    assert world.measure()["tokens"] == 0
    text = world.report()
    assert "on demand, not counted: skill definition:" in text and "on demand, not counted: agent definition:" in text


def test_two_sections_with_one_title_get_two_pointers(world):
    world.write(world.project / "CLAUDE.md", "# Top\n" + "".join("## Same\n%s\n" % ("w " * 3000) for _ in range(6)))
    data = world.measure()
    chosen, _, _ = sl.proposal(data["files"], data["tokens"])
    pointers = sorted(c[5].split(": ")[1] for c in chosen)
    assert pointers == ["docs/start-rules/same-2.md", "docs/start-rules/same.md"]


def _big(title):
    return "# %s\n" % title + "".join("## S%d\n%s\n" % (n, "x " * 3000) for n in range(3))


def _proposal_lines(text):
    return [line for line in text[text.index("PROPOSAL"):].splitlines()]


def test_an_import_from_outside_the_project_is_never_proposed(world):
    """A per-user file the project imports is not the project's to move, even though the project file holds the
    import; a shared import (also imported by the user's own file) is the same."""
    personal = world.write(world.home / "personal" / "prefs.md", _big("Prefs"))
    shared = world.write(world.home / "personal" / "shared.md", _big("Shared"))
    world.write(world.home / ".claude" / "CLAUDE.md", "@%s\n" % shared.as_posix())
    world.write(world.project / "CLAUDE.md", "# Mine\n## Own\n" + "y " * 3000 + "\n@%s\n@%s\n" % (
        personal.as_posix(), shared.as_posix()))
    text = world.report()
    lines = _proposal_lines(text)
    moves = [line for line in lines if line.startswith("  - '")]
    assert moves and not any("prefs.md" in line or "shared.md" in line for line in moves)
    foreign = [line for line in lines if "not this project's to move" in line]
    named = [line for line in foreign if "prefs.md" in line]
    assert len(named) == 1 and "drop or narrow the import in" in named[0]
    assert str(world.project / "CLAUDE.md") in named[0]
    shared_lines = [line for line in foreign if "shared.md" in line]
    assert shared_lines and str(world.project / "CLAUDE.md") in shared_lines[0]
    assert str(world.home / ".claude" / "CLAUDE.md") in shared_lines[0]


def test_claude_local_md_is_never_proposed(world):
    world.write(world.project / "CLAUDE.md", "# Mine\n## Own\n" + "y " * 5000 + "\n")
    world.write(world.project / "CLAUDE.local.md", _big("Local"))
    text = world.report()
    lines = _proposal_lines(text)
    assert not any(line.startswith("  - '") and "CLAUDE.local.md" in line for line in lines)
    assert any("not this project's to move" in line and "CLAUDE.local.md" in line for line in lines)


def _git(world, *args):
    return sl.atrio_paths.run_git(["-C", str(world.project)] + list(args), capture_output=True, check=True)


def _repository(world):
    if shutil.which("git") is None:
        pytest.skip("git is not installed")
    _git(world, "init", "-q")


def _moves(lines):
    return [line for line in lines if line.startswith("  - '")]


def _kept(lines):
    return [line for line in lines if "not this project's to move" in line]


def test_a_tracked_file_over_the_threshold_is_proposed(world):
    _repository(world)
    world.write(world.project / "CLAUDE.md", "# Mine\n@docs/kept.md\n@docs/more.md\n")
    world.write(world.project / "docs" / "kept.md", _big("Kept"))
    world.write(world.project / "docs" / "more.md", _big("More"))
    _git(world, "add", "CLAUDE.md", "docs/kept.md", "docs/more.md")
    data = world.measure()
    assert data["tokens"] > sl.THRESHOLD_TOKENS and isinstance(data["git"], set)
    moves = _moves(_proposal_lines(world.report()))
    assert any("kept.md" in line for line in moves)


def test_an_untracked_file_the_tracked_claude_md_imports_is_not_proposed(world):
    _repository(world)
    world.write(world.project / "CLAUDE.md", _big("Mine") + "@notes.md\n")
    world.write(world.project / "notes.md", _big("Notes"))
    _git(world, "add", "CLAUDE.md")
    lines = _proposal_lines(world.report())
    assert _moves(lines) and not any("notes.md" in line for line in _moves(lines))
    assert any("notes.md" in line for line in _kept(lines))


def test_a_file_git_ignores_under_the_root_is_never_proposed(world):
    _repository(world)
    world.write(world.project / ".gitignore", "mine/\n")
    world.write(world.project / "mine" / "notes.md", _big("Notes"))
    world.write(world.project / "docs" / "kept.md", _big("Kept"))
    world.write(world.project / "CLAUDE.md", "# Mine\n@mine/notes.md\n@docs/kept.md\n")
    _git(world, "add", ".gitignore", "CLAUDE.md", "docs/kept.md")
    lines = _proposal_lines(world.report())
    assert any("kept.md" in line for line in _moves(lines))
    assert not any("notes.md" in line for line in _moves(lines))
    assert any("notes.md" in line for line in _kept(lines))


def test_a_cycle_and_a_self_import_reached_from_claude_local_md_are_not_proposed(world):
    """Two untracked files importing each other and one importing itself, all reached only through CLAUDE.local.md,
    stay put: a file git does not track is never the project's to move, however it is reached."""
    _repository(world)
    world.write(world.project / "CLAUDE.md", _big("Mine"))
    world.write(world.project / "CLAUDE.local.md", "@me/ring_one.md\n@me/selfie.md\n")
    world.write(world.project / "me" / "ring_one.md", _big("One") + "@ring_two.md\n")
    world.write(world.project / "me" / "ring_two.md", _big("Two") + "@ring_one.md\n")
    world.write(world.project / "me" / "selfie.md", _big("Self") + "@selfie.md\n")
    _git(world, "add", "CLAUDE.md")
    lines = _proposal_lines(world.report())
    assert _moves(lines)
    for name in ("ring_one.md", "ring_two.md", "selfie.md"):
        assert not any(name in line for line in _moves(lines)), name
        assert any(name in line for line in _kept(lines)), name


def test_a_tracked_claude_local_md_is_not_proposed(world):
    _repository(world)
    world.write(world.project / "CLAUDE.md", _big("Mine") + "@docs/claude.LOCAL.md\n")  # the name rule ignores case
    world.write(world.project / "CLAUDE.local.md", _big("Local"))
    world.write(world.project / "docs" / "claude.LOCAL.md", _big("Cased"))
    _git(world, "add", "CLAUDE.md", "CLAUDE.local.md", "docs/claude.LOCAL.md")
    lines = _proposal_lines(world.report())
    assert _moves(lines) and not any("claude.local.md" in line.lower() for line in _moves(lines))
    assert any("CLAUDE.local.md" in line for line in _kept(lines))
    assert any("claude.LOCAL.md" in line for line in _kept(lines))


def test_a_git_variable_in_the_environment_does_not_change_what_is_tracked(world, monkeypatch):
    _repository(world)
    other = world.top / "other"
    other.mkdir()
    sl.atrio_paths.run_git(["-C", str(other), "init", "-q"], capture_output=True, check=True)
    world.write(world.project / "CLAUDE.md", _big("Mine") + _big("More"))
    _git(world, "add", "CLAUDE.md")
    monkeypatch.setenv("GIT_DIR", str(other / ".git"))  # another repository, which tracks nothing
    monkeypatch.setenv("GIT_WORK_TREE", str(other))
    monkeypatch.setenv("GIT_INDEX_FILE", str(other / "index"))
    assert _moves(_proposal_lines(world.report()))  # the project's own index still answers


def test_with_no_repository_a_file_under_the_root_is_proposed_but_not_claude_local_md(world):
    if sl._repository_at_or_above(str(world.project)):
        pytest.skip("the test folder sits inside a repository")
    world.write(world.project / "mine" / "notes.md", _big("Notes"))
    world.write(world.project / "CLAUDE.md", "# Mine\n@mine/notes.md\n")
    world.write(world.project / "CLAUDE.local.md", _big("Local"))
    assert world.measure()["git"] is None
    lines = _proposal_lines(world.report())
    assert any("notes.md" in line for line in _moves(lines))
    assert not any("CLAUDE.local.md" in line for line in _moves(lines))
    assert any("CLAUDE.local.md" in line for line in _kept(lines))


def _raises(error):
    def run(*args, **kwargs):
        raise error
    return run


def _exits(code, stderr):
    def run(args, **kwargs):
        return subprocess.CompletedProcess(args, code, b"", stderr)
    return run


@pytest.mark.parametrize("stub", [
    _raises(FileNotFoundError("git")),
    _raises(subprocess.TimeoutExpired(["git"], 20)),
    _exits(128, b"fatal: detected dubious ownership in repository"),
    _exits(128, b"fatal: not a git repository (or any of the parent directories): .git"),  # yet a .git is there
])
def test_when_git_cannot_answer_nothing_is_proposed(world, monkeypatch, stub):
    (world.project / ".git").mkdir()
    world.write(world.project / "CLAUDE.md", _big("Mine") + "@docs/kept.md\n")
    world.write(world.project / "docs" / "kept.md", _big("Kept"))
    monkeypatch.setattr(sl.subprocess, "run", stub)
    assert world.measure()["git"] == sl.GIT_FAILED
    lines = _proposal_lines(world.report())
    assert not _moves(lines)
    assert "  git could not answer, so nothing is proposed: only a file git tracks is the project's to move" in lines
    assert any("kept.md" in line for line in _kept(lines)) and any("CLAUDE.md" in line for line in _kept(lines))


def test_only_paths_under_the_root_reach_git(world, monkeypatch):
    """Git is asked once, from the root, with no path at all: so a file outside the root (an ancestor folder's
    CLAUDE.md, a user's import) never reaches it and cannot turn into a git error for the rest."""
    calls = []

    def run(args, **kwargs):
        calls.append((list(args), kwargs))
        return subprocess.CompletedProcess(args, 0, b"CLAUDE.md\0docs/kept.md\0docs/more.md\0", b"")

    outside = world.write(world.home / "personal" / "prefs.md", "p" * 100)
    world.write(world.top / "work" / "CLAUDE.md", "an ancestor folder's file")
    world.write(world.project / "CLAUDE.md", "# Mine\n@docs/kept.md\n@docs/more.md\n@%s\n" % outside.as_posix())
    world.write(world.project / "docs" / "kept.md", _big("Kept"))
    world.write(world.project / "docs" / "more.md", _big("More"))
    monkeypatch.setenv("GIT_DIR", "elsewhere")
    monkeypatch.setattr(sl.subprocess, "run", run)
    lines = _proposal_lines(world.report())
    assert len(calls) == 1
    args, kwargs = calls[0]
    assert args == ["git", "ls-files", "-z"] and kwargs["cwd"] == str(world.project)
    assert kwargs["timeout"] == 20 and kwargs["env"]["LC_ALL"] == "C"
    assert not set(kwargs["env"]) & set(sl.atrio_paths.GIT_DROPPED_ENV)
    assert any("kept.md" in line for line in _moves(lines))
    assert any("prefs.md" in line for line in _kept(lines))


def test_each_numbered_step_of_mode_a_begins_its_own_line():
    text = (HERE / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    start = text.index("## 2. Mode A")
    body = text[start:text.index("\n## 3.", start)]
    steps = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. \*\*", body, re.M)]
    assert steps == list(range(1, len(steps) + 1)) and len(steps) >= 7
    assert not re.search(r"\S[ ]+\d+\. \*\*", body), "a step marker sits mid-line"


def test_claude_config_dir_moves_the_user_files_rules_and_memory(world, monkeypatch):
    config = world.top / "elsewhere"
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(config))
    world.write(config / "CLAUDE.md", "u" * 20)
    world.write(config / "rules" / "mine.md", "r" * 10)
    folder = config / "projects" / sl.project_folder_name(str(world.project))
    world.write(folder / "memory" / "MEMORY.md", "m" * 30)
    # the same files under `<home>/.claude` are not read once the variable names another folder
    world.write(world.home / ".claude" / "CLAUDE.md", "x" * 500)
    world.write(world.home / ".claude" / "rules" / "other.md", "x" * 500)
    data = world.measure()
    assert [i.chars for i in counted(data, "user instruction file")] == [20]
    assert [i.chars for i in counted(data, "user rule")] == [10]
    assert data["memory"] is not None and data["memory"].chars == 30


def test_without_claude_config_dir_the_home_folder_is_used(world):
    world.write(world.home / ".claude" / "CLAUDE.md", "u" * 20)
    assert [i.chars for i in counted(world.measure(), "user instruction file")] == [20]
