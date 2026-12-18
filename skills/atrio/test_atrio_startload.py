"""Tests for atrio_startload.py, /atrio's start-load audit (brief atrio-20261216-2, Lane 107; consult
atrio-20261217-10, part 3: T1 to T8).

Each test builds a project in a temporary folder, with its own user folder and no managed folder, so none reads the
real home. The walk up from the project stops at the temporary folder.
"""
import hashlib
import json
import os
import re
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

    def measure(self):
        return sl.measure(str(self.project), str(self.home), None, str(self.top))

    def report(self):
        lines = []
        sl.report(str(self.project), str(self.home), None, str(self.top), out=lines.append)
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
def world(tmp_path):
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
    assert "only on the CEO's word" in flat
