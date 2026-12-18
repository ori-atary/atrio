"""Tests of tools/atrio_spend.py on made-up transcript folders (brief atrio-20261216-2, backlog item 122)."""
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

_spec = importlib.util.spec_from_file_location("atrio_spend", Path(__file__).with_name("atrio_spend.py"))
S = importlib.util.module_from_spec(_spec)
sys.modules["atrio_spend"] = S
_spec.loader.exec_module(S)


def asst(mid, ts, i=0, o=0, cc=0, cr=0, uuid=None, content=None):
    return {"type": "assistant", "timestamp": ts, "uuid": uuid or ("u-" + mid),
            "message": {"id": mid, "usage": {"input_tokens": i, "output_tokens": o,
                                             "cache_creation_input_tokens": cc, "cache_read_input_tokens": cr},
                        "content": content or []}}


def user(text, ts="2026-12-16T09:00:00.000Z"):
    return {"type": "user", "timestamp": ts, "message": {"content": text}}


def write(path, recs, extra_lines=()):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
        for line in extra_lines:
            f.write(line + "\n")


class Base(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.root = Path(self._t.name)
        self.folder = self.root / "transcripts"
        self.folder.mkdir()


class FolderName(unittest.TestCase):
    def test_rule(self):
        self.assertEqual(S.folder_name("C:\\work\\proj"), "C--work-proj")
        self.assertEqual(S.folder_name("C:\\work\\proj-b\\.worktrees\\probe-win"),
                         "C--work-proj-b--worktrees-probe-win")
        self.assertEqual(S.folder_name("/home/a b/proj_x"), "-home-a-b-proj-x")

    def test_project_folder_found_and_missing(self):
        with tempfile.TemporaryDirectory() as t:
            proj = os.path.abspath(os.path.join(t, "my proj"))
            d = os.path.join(t, "cfg", "projects", S.folder_name(proj))
            os.makedirs(d)
            self.assertEqual(S.project_folder(proj, os.path.join(t, "cfg")), d)
            self.assertIsNone(S.project_folder(os.path.join(t, "other"), os.path.join(t, "cfg")))


class Counting(Base):
    def test_streamed_message_counts_once_with_largest_fields(self):
        write(self.folder / "s1.jsonl", [
            asst("m1", "2026-12-16T10:00:00Z", i=5, o=2, cc=100, cr=1000, uuid="a"),
            asst("m1", "2026-12-16T10:00:01Z", i=5, o=40, cc=100, cr=1000, uuid="b"),
            asst("m2", "2026-12-16T10:01:00Z", i=1, o=3, cc=0, cr=50),
        ])
        rows = S.scan_folder(str(self.folder))
        self.assertEqual(len(rows), 1)
        t = rows[0]["tokens"]
        self.assertEqual(t, {"input_tokens": 6, "output_tokens": 43, "cache_creation_input_tokens": 100,
                             "cache_read_input_tokens": 1050})
        self.assertEqual(rows[0]["messages"], 2)

    def test_message_met_in_another_file_counts_once(self):
        write(self.folder / "a.jsonl", [asst("m1", "2026-12-16T10:00:00Z", i=10, o=5)])
        write(self.folder / "b.jsonl", [asst("m1", "2026-12-16T10:00:00Z", i=10, o=9),
                                        asst("m3", "2026-12-16T10:00:02Z", i=1, o=1)])
        rows = {r["session"]: r for r in S.scan_folder(str(self.folder))}
        self.assertEqual(S.total(rows["a"]["tokens"]), 10 + 9)      # the larger value, in the first file
        self.assertEqual(S.total(rows["b"]["tokens"]), 2)

    def test_since_filter(self):
        write(self.folder / "s.jsonl", [asst("m1", "2026-12-15T23:59:59Z", i=100),
                                        asst("m2", "2026-12-16T00:00:00.500Z", i=7),
                                        asst("m3", "2026-12-17T00:00:00Z", i=3)])
        since = S.parse_time("2026-12-16")
        r = S.scan_folder(str(self.folder), since)[0]
        self.assertEqual(r["tokens"]["input_tokens"], 10)
        self.assertEqual(S.iso(r["first"]), "2026-12-16T00:00:00Z")
        self.assertEqual(S.iso(r["last"]), "2026-12-17T00:00:00Z")
        self.assertEqual(S.scan_folder(str(self.folder))[0]["tokens"]["input_tokens"], 110)

    def test_since_with_zone_and_unreadable(self):
        self.assertEqual(S.parse_time("2026-12-16T12:00:00+02:00"), datetime(2026, 12, 16, 10, tzinfo=timezone.utc))
        self.assertIsNone(S.parse_time("yesterday"))
        self.assertIsNone(S.parse_time(None))

    def test_record_without_timestamp_is_dropped_only_when_since_is_given(self):
        rec = asst("m1", "x", i=4)
        del rec["timestamp"]
        write(self.folder / "s.jsonl", [rec])
        self.assertEqual(S.scan_folder(str(self.folder))[0]["tokens"]["input_tokens"], 4)
        self.assertEqual(S.scan_folder(str(self.folder), S.parse_time("2020-01-01"))[0]["messages"], 0)

    def test_malformed_lines_skipped(self):
        write(self.folder / "s.jsonl", [asst("m1", "2026-12-16T10:00:00Z", i=2)],
              extra_lines=["{not json", "[1,2]", '"text"', ""])
        r = S.scan_folder(str(self.folder))[0]
        self.assertEqual(r["tokens"]["input_tokens"], 2)

    def test_empty_folder(self):
        self.assertEqual(S.scan_folder(str(self.folder)), [])
        groups, grand = S.spend_report([], {}, ["tl"])
        self.assertEqual(S.total(grand), 0)
        self.assertIn("TOTAL", S.spend_text(None, groups, grand, {"seat_files": 0, "state_files": 0}))

    def test_empty_file(self):
        (self.folder / "e.jsonl").write_text("", encoding="utf-8")
        self.assertEqual(S.total(S.scan_folder(str(self.folder))[0]["tokens"]), 0)


class Seats(Base):
    def setUp(self):
        super().setUp()
        self.seats = self.root / "seats"
        self.seats.mkdir()
        (self.seats / "tl.json").write_text(json.dumps({"session_id": "tl-now", "replaced": ["tl-old"]}))
        (self.seats / "cto.json").write_text(json.dumps({"session_id": "cto-now", "replaced": []}))
        (self.seats / "broken.json").write_text("{")
        self.state = self.root / "state"
        self.state.mkdir()
        (self.state / "cto-older.json").write_text(json.dumps({"seat": "cto", "role": None}))
        (self.state / "tl-oldest.json").write_text(json.dumps({"role": "atrio-tl"}))
        (self.state / "stranger.json").write_text(json.dumps({"seat": "nonesuch"}))
        (self.state / "tl-old.json").write_text(json.dumps({"seat": "cto"}))   # the seat file wins

    def test_seat_map(self):
        m, counts = S.load_seats(str(self.seats), str(self.state))
        self.assertEqual(m["tl-now"]["seat"], "tl")
        self.assertEqual(m["tl-old"], {"seat": "tl", "source": "seat_file"})
        self.assertEqual(m["cto-older"], {"seat": "cto", "source": "state_file"})
        self.assertEqual(m["tl-oldest"]["seat"], "tl")
        self.assertNotIn("stranger", m)
        self.assertEqual(counts, {"seat_files": 3, "state_files": 2})

    def test_split_by_seat_subagents_and_other(self):
        write(self.folder / "tl-now.jsonl", [asst("a1", "2026-12-16T10:00:00Z", i=100)])
        write(self.folder / "tl-now" / "subagents" / "agent-x1.jsonl",
              [user("Build the thing\nmore"), asst("a2", "2026-12-16T10:05:00Z", i=10)])
        write(self.folder / "tl-old.jsonl", [asst("a3", "2026-12-16T10:00:00Z", i=1000)])
        write(self.folder / "cto-now.jsonl", [asst("a4", "2026-12-16T10:00:00Z", i=5)])
        write(self.folder / "cto-now" / "subagents" / "agent-y9.jsonl", [asst("a5", "2026-12-16T10:05:00Z", i=20)])
        write(self.folder / "stray.jsonl", [asst("a6", "2026-12-16T10:00:00Z", i=7)])
        write(self.folder / "stray" / "subagents" / "agent-z.jsonl", [asst("a7", "2026-12-16T10:05:00Z", i=3)])
        m, counts = S.load_seats(str(self.seats), None)
        groups, grand = S.spend_report(S.scan_folder(str(self.folder)), m, ["cto", "tl"])
        self.assertEqual(S.total(groups["tl"]["main"]), 1100)
        self.assertEqual(S.total(groups["tl"]["sub"]), 10)
        self.assertEqual(S.total(groups["cto"]["main"]), 5)
        self.assertEqual(S.total(groups["cto"]["sub"]), 20)
        self.assertEqual(S.total(groups["other"]["main"]), 7)
        self.assertEqual(S.total(groups["other"]["sub"]), 3)
        self.assertEqual(S.total(grand), 1145)
        self.assertEqual(len(groups["tl"]["sessions"]), 2)
        self.assertEqual(groups["tl"]["subagents"], 1)
        text = S.spend_text("2026-12-16T00:00:00Z", groups, grand, counts)
        self.assertIn("TOTAL", text)
        self.assertIn("tl", text)
        self.assertNotIn("$", text)

    def test_agents_view(self):
        write(self.folder / "tl-now" / "subagents" / "agent-x1.jsonl",
              [user("  Build   the thing, a very long first line " + "x" * 200 + "\nline two"),
               asst("a2", "2026-12-16T10:05:00Z", i=10, o=5), asst("a2", "2026-12-16T10:06:00Z", i=10, o=9),
               asst("a9", "2026-12-16T09:00:00Z", i=99)])
        write(self.folder / "cto-now" / "subagents" / "agent-y9.jsonl", [asst("a5", "2026-12-16T10:07:00Z", i=20)])
        m, _ = S.load_seats(str(self.seats), None)
        rows = S.scan_folder(str(self.folder), S.parse_time("2026-12-16T10:00:00Z"))
        ag = S.agents_rows(rows, m)
        self.assertEqual([a["agent"] for a in ag], ["x1", "y9"])
        self.assertEqual(ag[0]["total"], 19)
        self.assertEqual(ag[0]["first"], "2026-12-16T10:05:00Z")
        self.assertEqual(ag[0]["last"], "2026-12-16T10:06:00Z")
        self.assertEqual(len(ag[0]["prompt"]), 80)
        self.assertTrue(ag[0]["prompt"].startswith("Build the thing, a very long"))
        self.assertEqual([a["agent"] for a in S.agents_rows(rows, m, "tl")], ["x1"])
        self.assertEqual([a["agent"] for a in S.agents_rows(rows, m, "cto-n")], ["y9"])
        self.assertIn("total 0.0M over 2 sub-agent(s)", S.agents_text(None, ag))


class Cli(Base):
    def run_cli(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = S.main(list(args))
        return code, buf.getvalue()

    def test_spend_json_exact_and_text_in_m(self):
        project = self.root / "proj"
        (project / ".claude" / "atrio" / "seats").mkdir(parents=True)
        (project / ".claude" / "atrio" / "seats" / "tl.json").write_text(json.dumps({"session_id": "s1"}))
        write(self.folder / "s1.jsonl", [asst("m1", "2026-12-16T10:00:00Z", i=1, o=2, cc=3, cr=1_500_000)])
        common = ("spend", "--project", str(project), "--folder", str(self.folder), "--config-dir", str(self.root),
                  "--since", "2026-12-16")
        code, out = self.run_cli(*common, "--json")
        self.assertEqual(code, 0)
        d = json.loads(out)
        self.assertEqual(d["total_tokens"], 1_500_006)
        self.assertEqual(d["seats"]["tl"]["main"]["cache_read_input_tokens"], 1_500_000)
        code, out = self.run_cli(*common)
        self.assertIn("1.5M", out)

    def test_missing_folder_and_bad_since(self):
        self.assertEqual(self.run_cli("spend", "--project", str(self.root / "none"), "--config-dir", str(self.root))[0], 2)
        self.assertEqual(self.run_cli("spend", "--folder", str(self.folder), "--since", "soon")[0], 2)


def tool_use(name, **inp):
    return {"type": "tool_use", "name": name, "input": inp}


class Measures(Base):
    def make(self):
        cmd = lambda text, ts: {"type": "user", "timestamp": ts, "message": {"content": text}}
        recs = [cmd("<command-name>/atrio-tl</command-name>", "2026-12-16T10:00:00Z"),
                asst("b1", "2026-12-16T10:00:01Z", cr=10000),
                asst("b2", "2026-12-16T10:00:02Z", cr=12000, content=[tool_use("SendMessage", to="x")]),
                asst("w1", "2026-12-16T10:01:00Z", cr=13000, content=[tool_use("Bash", command="git commit -m x")]),
                asst("w2", "2026-12-16T10:02:00Z", cr=15000, content=[tool_use("Skill", skill="atrio-tl-oldtonew")]),
                asst("w3", "2026-12-16T10:03:00Z", cr=16000,
                     content=[tool_use("Bash", command="python roleopt handed-off")]),
                {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-16T10:04:00Z",
                 "compactMetadata": {"preTokens": 16000, "trigger": "auto"}},
                asst("c1", "2026-12-16T10:05:00Z", cr=11000),
                asst("c2", "2026-12-16T10:05:30Z", cr=11500, content=[tool_use("SendMessage", to="x")]),
                asst("c3", "2026-12-16T10:06:00Z", cr=12500),
                dict(asst("side", "2026-12-16T10:07:00Z", cr=99999), isSidechain=True)]
        write(self.folder / "role.jsonl", recs, extra_lines=["garbage"])
        write(self.folder / "plain.jsonl", [asst("p1", "2026-12-16T10:00:00Z", cr=5)])   # no role command

    def test_collect_and_text(self):
        self.make()
        R = S.collect_measures(str(self.folder), "2026-12-17")
        self.assertEqual(list(R), ["tl"])
        b = R["tl"]
        self.assertEqual(b["sessions"], 1)
        self.assertEqual(b["reqs"], 8)          # the sidechain line is skipped
        self.assertEqual(len(b["hos"]), 1)
        self.assertEqual(len(b["boots"]), 2)
        self.assertEqual([x["kind"] for x in b["boots"]], ["new", "compact"])
        self.assertEqual(b["boots"][0]["load"], 12000)   # context at the check-in plus output
        text = S.measures_text(R)
        self.assertIn("== tl: 1 sessions, 8 requests", text)
        self.assertIn("hand-overs n 1", text)
        self.assertIn("== model", text)
        self.assertEqual(S.measures_json(R)["weights"], {"read": 0.1, "write": 2.0, "output": 5.0})

    def test_no_data(self):
        self.assertEqual(S.measures_text(S.collect_measures(str(self.folder))).splitlines()[-1],
                         "model: not enough data")

    def test_cli(self):
        self.make()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(S.main(["measures", "--folder", str(self.folder), "--json"]), 0)
        self.assertEqual(json.loads(buf.getvalue())["roles"]["tl"]["sessions"], 1)


if __name__ == "__main__":
    unittest.main()
