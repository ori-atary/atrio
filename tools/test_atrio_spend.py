"""Tests of tools/atrio_spend.py on made-up transcript folders (brief atrio-20261216-2, backlog item 122)."""
import contextlib
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from unittest import mock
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
        env = mock.patch.dict(os.environ)                  # no test reads the machine's own gauge folder
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("ROLEOPT_STATE_DIR", None)
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.root = Path(self._t.name)
        self.folder = self.root / "transcripts"
        self.folder.mkdir()


BOUNDARY = {"type": "system", "subtype": "compact_boundary", "isSidechain": True, "compactMetadata": {}}
SECRET = "made-up words that must never be printed"


class Compacted(Base):
    def agent(self, aid, recs, extra=(), project="p1", session="s1", sub=""):
        path = self.root / "cfg" / "projects" / project / session / "subagents" / sub / ("agent-%s.jsonl" % aid)
        write(path, recs, extra)
        return path

    def run_cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = S.main(["compacted", "--config-dir", str(self.root / "cfg")] + list(args))
            except SystemExit as e:
                code = e.code
        return code, out.getvalue().splitlines(), err.getvalue()

    def test_never_and_compacted_with_their_counts(self):
        self.agent("a0", [user(SECRET)])
        self.agent("a1", [user(SECRET), BOUNDARY], sub="workflows/w1")
        self.agent("a2", [BOUNDARY, user(SECRET), BOUNDARY], project="p2")
        self.assertEqual(self.run_cli("a0")[:2], (0, ["a0: never compacted"]))
        self.assertEqual(self.run_cli("agent-a1")[:2], (1, ["a1: compacted 1 time"]))
        self.assertEqual(self.run_cli("a2")[:2], (1, ["a2: compacted 2 times"]))

    def test_the_words_in_a_message_are_no_compaction(self):
        self.agent("a0", [user('"subtype":"compact_boundary"')])
        self.assertEqual(self.run_cli("a0")[0], 0)

    def test_several_ids_one_line_each_and_the_worst_code(self):
        self.agent("a0", [user(SECRET)])
        self.agent("a1", [BOUNDARY])
        code, lines, _ = self.run_cli("a1", "a0")
        self.assertEqual((code, len(lines)), (1, 2))
        code, lines, _ = self.run_cli("a1", "--path", "gone", "a0")
        self.assertEqual((code, len(lines)), (2, 3))
        self.assertEqual(lines[1], "gone: not known, no transcript found")

    def test_not_known_cases_say_which_and_never_never(self):
        self.agent("bad", [user(SECRET)], extra=['{"type": "system", "subt'])
        self.agent("list", [user(SECRET)], extra=["[1]"])
        self.agent("empty", [])
        self.agent("bytes", [user(SECRET)]).write_bytes(b'{"type":"user","x":"\xff"}\n')
        self.agent("late", [BOUNDARY], extra=["{broken"])
        self.agent("two", [user(SECRET)])
        self.agent("two", [user(SECRET)], project="p2")
        (self.root / "cfg" / "projects" / "p1" / "s1" / "subagents" / "agent-dir.jsonl").mkdir()
        for aid, why in (("bad", "to its end"), ("list", "to its end"), ("empty", "is empty"),
                         ("bytes", "to its end"), ("late", "to its end"), ("two", "2 transcripts fit"),
                         ("dir", "no transcript found"), ("*", "no transcript found")):
            code, lines, _ = self.run_cli(aid)
            self.assertEqual(code, 2, aid)
            self.assertEqual(len(lines), 1, aid)
            self.assertIn("not known", lines[0], aid)
            self.assertIn(why, lines[0], aid)
            self.assertNotIn("never", lines[0], aid)
            self.assertNotIn(SECRET, lines[0], aid)

    def test_a_file_that_cannot_be_opened(self):
        path = self.agent("a0", [user(SECRET)])
        real = open

        def deny(p, *args, **kw):
            if str(p) == str(path):
                raise PermissionError(13, "denied", str(p))
            return real(p, *args, **kw)

        with mock.patch("builtins.open", deny):
            code, lines, _ = self.run_cli("a0")
        self.assertEqual((code, lines), (2, ["a0: not known, its transcript cannot be read"]))

    def test_a_folder_that_cannot_be_listed(self):
        self.agent("a0", [user(SECRET)])
        self.agent("x", [user(SECRET)], project="locked")
        real = os.scandir

        def deny(p="."):
            if str(p).endswith("locked"):
                raise PermissionError(13, "denied", str(p))
            return real(p)

        with mock.patch("os.scandir", deny):
            code, lines, _ = self.run_cli("a0")
        self.assertEqual((code, lines), (2, ["a0: not known, a transcript folder could not be listed"]))

    def test_no_config_folder_and_no_id(self):
        self.assertEqual(self.run_cli("a0")[:2], (2, ["a0: not known, no transcript found"]))
        self.assertEqual(self.run_cli()[0], 2)

    def test_path_only_when_asked_and_project_narrows(self):
        proj = str(self.root / "proj")
        path = self.agent("a0", [user(SECRET)], project=S.folder_name(os.path.abspath(proj)))
        self.agent("a0", [BOUNDARY], project="other")
        code, lines, _ = self.run_cli("a0")
        self.assertEqual(code, 2)
        self.assertNotIn(str(self.root), lines[0])
        self.assertEqual(self.run_cli("a0", "--project", proj)[:2], (0, ["a0: never compacted"]))
        code, lines, _ = self.run_cli("a0", "--project", proj, "--path")
        self.assertEqual(lines, ["a0: never compacted [%s]" % path])

    def test_it_only_reads(self):
        path = self.agent("a0", [BOUNDARY])
        before = (path.read_bytes(), path.stat().st_mtime_ns, sorted(map(str, self.root.rglob("*"))))
        self.run_cli("a0")
        self.assertEqual((path.read_bytes(), path.stat().st_mtime_ns, sorted(map(str, self.root.rglob("*")))), before)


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


# ---------------------------------------------------------------- backlog item 127 (Lane Spend's minors)

class WrongTypes(Base):
    """S1: a valid JSON line with a field of the wrong type reads as absent; it never stops a run (rule 3)."""

    def make(self):
        cmd = {"type": "user", "timestamp": "2026-12-16T10:00:00Z",
               "message": {"content": "<command-name>/atrio-tl</command-name>"}}
        odd = [
            {"type": "user", "timestamp": "2026-12-16T10:00:00Z", "message": "x"},
            {"type": "user", "timestamp": "2026-12-16T10:00:00Z", "message": ["x"]},
            {"type": "assistant", "timestamp": "2026-12-16T10:00:00Z", "message": "x"},
            {"type": "assistant", "timestamp": "2026-12-16T10:00:00Z", "message": {"id": "o1", "usage": "5"}},
            {"type": "assistant", "timestamp": "2026-12-16T10:00:00Z",
             "message": {"id": "o2", "usage": {"input_tokens": "5", "output_tokens": 2.5,
                                                "cache_read_input_tokens": True}}},
            {"type": "assistant", "timestamp": 1765879200, "uuid": 7,
             "message": {"id": 9, "usage": {"input_tokens": 3}, "content": 5}},
            {"type": "assistant", "timestamp": "2026-12-16T10:00:00Z",
             "message": {"id": "o3", "usage": {"cache_read_input_tokens": 4},
                         "content": [{"type": "tool_use", "name": "Bash", "input": "git commit"},
                                     {"type": "tool_use", "name": "Skill", "input": ["x"]}, "text", 5]}},
            {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-16T10:00:00Z",
             "compactMetadata": "auto"},
            {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-16T10:00:00Z",
             "compactMetadata": {"preTokens": "16000", "precomputed": 1}},
        ]
        write(self.folder / "s1.jsonl", [cmd, asst("v1", "2026-12-16T10:00:01Z", i=10, o=1, cr=1000)] + odd +
              [asst("v2", "2026-12-16T10:00:02Z", i=20, o=2, cr=2000)])
        write(self.folder / "s1" / "subagents" / "agent-a1.jsonl",
              [{"type": "user", "timestamp": "2026-12-16T10:00:00Z", "message": "x"}] + odd +
              [user("Find the files"), asst("v3", "2026-12-16T10:00:03Z", i=7)])

    def run_cli(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = S.main(list(args) + ["--folder", str(self.folder), "--project", str(self.root / "proj"),
                                        "--config-dir", str(self.root / "cfg"), "--state-dir", str(self.root / "st")])
        return code, buf.getvalue()

    def test_spend_counts_the_valid_records_and_reads_odd_ones_as_absent(self):
        self.make()
        code, out = self.run_cli("spend", "--json")
        self.assertEqual(code, 0)
        d = json.loads(out)
        # v1 + v2 + v3, plus o3's cache read (its usage is of the right type), listed in both files and counted
        # once. The message with id 9 is not counted: neither its id nor its uuid is a string.
        self.assertEqual(d["total"], {"input_tokens": 37, "output_tokens": 3, "cache_creation_input_tokens": 0,
                                      "cache_read_input_tokens": 3004})
        code, out = self.run_cli("spend", "--since", "2026-12-16")
        self.assertEqual(code, 0)
        self.assertIn("TOTAL", out)

    def test_agents_and_measures_run(self):
        self.make()
        code, out = self.run_cli("agents", "--json")
        self.assertEqual(code, 0)
        ag = json.loads(out)["agents"]
        self.assertEqual([a["agent"] for a in ag], ["a1"])
        self.assertEqual(ag[0]["prompt"], "Find the files")     # a "message" that is a string holds no prompt
        for extra in ((), ("--json",)):
            code, out = self.run_cli("measures", *extra)
            self.assertEqual(code, 0)
        R = S.collect_measures(str(self.folder))
        self.assertEqual(R["tl"]["reqs"], 4)     # v1, the id-9 message, o3, v2; the odd usages hold no input
        self.assertEqual([c["pre"] for c in R["tl"]["compacts"]], [0, 0])

    def test_odd_values_in_measures_requests(self):
        """A request with valid input but a string output, and a hand-over whose closing request has a numeric time."""
        recs = [{"type": "user", "timestamp": "2026-12-16T10:00:00Z",
                 "message": {"content": "<command-name>/atrio-tl</command-name>"}},
                asst("r1", "2026-12-16T10:00:01Z", i=100, content=[tool_use("SendMessage", to="x")]),
                asst("r2", "2026-12-16T10:00:02Z", i=200, content=[tool_use("Skill", skill="atrio-tl-oldtonew")]),
                asst("r3", "2026-12-16T10:00:03Z", i=300)]
        recs[1]["message"]["usage"]["output_tokens"] = "5"
        recs[3]["message"]["usage"]["output_tokens"] = "7"
        recs.append(asst("r3", "2026-12-16T10:00:04Z", i=300))             # r3 streams on, its output a string too
        recs[4]["message"]["usage"]["output_tokens"] = "9"
        recs.append(dict(asst("r4", "x", i=400, content=[tool_use(
            "Bash", command="python roleopt handed-off && git commit -m x")]), timestamp=1765879200))
        write(self.folder / "w.jsonl", recs)
        R = S.collect_measures(str(self.folder), "2026-12-17")
        self.assertEqual(R["tl"]["reqs"], 4)
        self.assertEqual(len(R["tl"]["hos"]), 1)
        self.assertIsNone(R["tl"]["hos"][0]["ts"])
        self.assertEqual([x["load"] for x in R["tl"]["boots"]], [100])    # the string output reads as 0
        self.assertEqual(len(R["tl"]["steps"]), 2)
        self.assertEqual(R["tl"]["steps_cut"], R["tl"]["steps"])          # no readable time: before the cutoff
        self.assertEqual(S.collect_measures(str(self.folder), datetime(2026, 12, 17))["tl"]["steps_cut"],
                         R["tl"]["steps"])                                # a datetime with no zone is UTC
        self.assertIn("hand-overs n 1", S.measures_text(R))
        self.assertEqual(self.run_cli("measures")[0], 0)

    def test_odd_lines_that_raised_outside_the_fields(self):
        write(self.folder / "s.jsonl", [
            asst("h1", "2026-12-16T10:00:00Z", i=10 ** 400, o=3),               # an impossible value reads as 0
            asst("z1", "9999-12-31T23:00:00-10:00", i=4),                       # past year 9999 in UTC: no time
            dict(asst("n1", "2026-12-16T10:00:00Z", i=5), message=dict(asst("x", "t", i=5)["message"], id=9),
                 uuid="u-n1"),                                                  # an id that is not a string: the uuid
        ], extra_lines=["[" * 200000 + "]" * 200000])
        for view in ("spend", "agents", "measures"):
            for extra in ((), ("--json",)):
                self.assertEqual(self.run_cli(view, *extra)[0], 0, (view, extra))
        code, out = self.run_cli("spend", "--json")
        self.assertEqual(json.loads(out)["total"]["input_tokens"], 9)
        self.assertEqual(json.loads(out)["total"]["output_tokens"], 3)
        self.assertEqual(self.run_cli("spend", "--since", "2026-12-16")[0], 0)
        self.assertIsNone(S.parse_time("0001-01-01T00:30:00+01:00"))

    def test_text_views_escape_what_the_output_cannot_encode(self):
        write(self.folder / "s" / "subagents" / "agent-q.jsonl",          # json.dumps writes the lone surrogate escaped
              [user("hi \ud800 there \u05e9"), asst("q1", "2026-12-16T10:00:01Z", i=3)])
        code, out = self.run_cli("agents")
        self.assertEqual(code, 0)
        self.assertIn("hi \\ud800 there", out)
        raw = io.BytesIO()
        cp = io.TextIOWrapper(raw, encoding="cp1252")
        with contextlib.redirect_stdout(cp):
            S._emit("prompt \u05e9")
        cp.flush()
        self.assertEqual(raw.getvalue().strip(), b"prompt \\u05e9")

    def test_a_context_that_never_grows_is_not_modelled(self):
        cmd = {"type": "user", "timestamp": "2026-12-16T10:00:00Z",
               "message": {"content": "<command-name>/atrio-tl</command-name>"}}
        flat = lambda mid, ts, tools=(): asst(mid, ts, cr=1000, content=[tool_use(*t) for t in tools])
        recs = [cmd, flat("a", "2026-12-16T10:00:01Z", [("SendMessage",)]), flat("b", "2026-12-16T10:00:02Z"),
                flat("c", "2026-12-16T10:00:03Z", [("Skill",)]), flat("h", "2026-12-16T10:00:04Z", [("Bash",)]),
                {"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-16T10:00:05Z",
                 "compactMetadata": {"preTokens": 1000}},
                flat("d", "2026-12-16T10:00:06Z", [("SendMessage",)]), flat("e", "2026-12-16T10:00:07Z"),
                flat("f", "2026-12-16T10:00:08Z")]
        recs[3]["message"]["content"][0]["input"] = {"skill": "atrio-tl-oldtonew"}
        recs[4]["message"]["content"][0]["input"] = {"command": "python roleopt handed-off"}
        write(self.folder / "w.jsonl", recs)
        R = S.collect_measures(str(self.folder))
        self.assertTrue(R["tl"]["hos"] and R["tl"]["work"] and len(R["tl"]["boots"]) == 2)   # the model has its data
        self.assertEqual(S.measures_text(R).splitlines()[-1],
                         "model: the context does not grow (growth per request 0.0k)")

    def test_the_helpers(self):
        self.assertEqual([S._count(x) for x in (5, 0, -1, "5", 2.5, True, None, [1], 2 ** 63, 2 ** 63 - 1)],
                         [5, 0, 0, 0, 0, 0, 0, 0, 0, 2 ** 63 - 1])
        self.assertEqual([S._obj(x) for x in ({"a": 1}, "x", None, [1])], [{"a": 1}, {}, {}, {}])
        self.assertEqual([S._stamp(x) for x in ("t", 5, None)], ["t", None, None])


class StateFolder(Base):
    """S2: the default state folder is the gauge's: ROLEOPT_STATE_DIR first, then <config folder>/roleopt-state."""

    def test_rule(self):
        self.assertEqual(S.state_folder("given", "cfg", {"ROLEOPT_STATE_DIR": "env"}), "given")
        self.assertEqual(S.state_folder(None, "cfg", {"ROLEOPT_STATE_DIR": "env"}), "env")
        self.assertEqual(S.state_folder(None, "cfg", {}), os.path.join("cfg", "roleopt-state"))
        self.assertEqual(S.state_folder(None, None, {"CLAUDE_CONFIG_DIR": "c2"}), os.path.join("c2", "roleopt-state"))

    def spend(self, env, *extra):
        write(self.folder / "old-tl.jsonl", [asst("m1", "2026-12-16T10:00:00Z", i=100)])
        state = self.root / "gauge-state"
        state.mkdir(exist_ok=True)
        (state / "old-tl.json").write_text(json.dumps({"seat": "tl"}))
        (state / "elsewhere.json").write_text(json.dumps({"seat": "architect"}))   # another project's session
        env = {k: v.replace("{state}", str(state)) for k, v in env.items()}
        buf = io.StringIO()
        with mock.patch.dict(os.environ, env):
            if "ROLEOPT_STATE_DIR" not in env:
                os.environ.pop("ROLEOPT_STATE_DIR", None)
            with contextlib.redirect_stdout(buf):
                code = S.main(["spend", "--json", "--folder", str(self.folder), "--project", str(self.root / "proj"),
                               "--config-dir", str(self.root / "cfg")] + list(extra))
        self.assertEqual(code, 0)
        return json.loads(buf.getvalue())

    def test_the_variable_is_read(self):
        d = self.spend({"ROLEOPT_STATE_DIR": "{state}"})
        self.assertEqual(S.total(d["seats"]["tl"]["main"]), 100)
        self.assertEqual(d["seat_sources"], {"seat_files": 0, "state_files": 1})   # not the other project's
        self.assertNotIn("architect", d["seats"])

    def test_without_the_variable_the_session_is_other(self):
        d = self.spend({})
        self.assertEqual(S.total(d["seats"]["other"]["main"]), 100)

    def test_the_option_wins(self):
        d = self.spend({"ROLEOPT_STATE_DIR": str(self.root / "nowhere")}, "--state-dir", str(self.root / "gauge-state"))
        self.assertEqual(S.total(d["seats"]["tl"]["main"]), 100)


class Nices(Base):
    """The seven nice-to-haves of the Lane Spend review."""

    def test_state_files_of_other_projects_are_not_counted(self):
        state = self.root / "state"
        state.mkdir()
        (state / "here.json").write_text(json.dumps({"seat": "tl"}))
        (state / "elsewhere.json").write_text(json.dumps({"seat": "architect"}))
        (state / "deep.json").write_text("[" * 200000 + "]" * 200000)      # nested too deep to decode: skipped
        m, counts = S.load_seats(None, str(state), {"here", "deep"})
        self.assertEqual(m, {"here": {"seat": "tl", "source": "state_file"}})
        self.assertEqual(counts, {"seat_files": 0, "state_files": 1})
        self.assertEqual(len(S.load_seats(None, str(state))[0]), 2)     # without sessions, as before

    def role(self, name, times):
        recs = [{"type": "user", "timestamp": times[0],
                 "message": {"content": "<command-name>/atrio-tl</command-name>"}}]
        recs += [asst("%s%d" % (name, n), ts, cr=1000 * (n + 1),
                      content=[tool_use("Bash", command="git commit -m x")]) for n, ts in enumerate(times)]
        write(self.folder / (name + ".jsonl"), recs)

    def test_measures_first_and_last_are_min_and_max(self):
        self.role("a", ["2026-12-17T10:00:00Z", "2026-12-17T11:00:00Z"])
        self.role("b", ["2026-12-16T08:00:00Z", "2026-12-16T09:00:00Z"])     # older, but later in name order
        R = S.collect_measures(str(self.folder))
        self.assertEqual((R["tl"]["first"], R["tl"]["last"]), ("2026-12-16T08:00:00Z", "2026-12-17T11:00:00Z"))
        self.assertIn("2026-12-16T08:00 .. 2026-12-17T11:00", S.measures_text(R))

    def test_cutoff_is_read_as_a_time(self):
        self.role("a", ["2026-12-16T21:30:00Z", "2026-12-16T22:30:00Z", "2026-12-16T23:30:00Z"])
        # 2026-12-17T00:00+02:00 is 22:00 UTC: as text it sorted after every request of the 16th
        cut = S.collect_measures(str(self.folder), "2026-12-17T00:00:00+02:00")["tl"]["steps_cut"]
        self.assertEqual(len(cut), 1)
        self.assertEqual(len(S.collect_measures(str(self.folder), "2026-12-17")["tl"]["steps_cut"]), 3)
        with self.assertRaises(ValueError):
            S.collect_measures(str(self.folder), "soon")
        self.assertEqual(len(S.collect_measures(str(self.folder), "  ")["tl"]["steps_cut"]), 0)   # blank: no cutoff

    def test_cutoff_and_since_on_the_command_line(self):
        self.role("a", ["2026-12-16T21:30:00Z"])
        base = ["measures", "--folder", str(self.folder)]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(S.main(base + ["--cutoff", "soon"]), 2)
            self.assertEqual(S.main(base + ["--since", "2026-12-16"]), 2)
            self.assertEqual(S.main(base + ["--cutoff", "2026-12-17"]), 0)
        self.assertIn("unreadable --cutoff", err.getvalue())
        self.assertIn("--since does not apply to measures", err.getvalue())

    def test_named_compaction_output(self):
        self.assertEqual(S.COMPACT_OUT_TOKENS, 23_000)

    def test_docstring_says_what_may_be_tracked(self):
        self.assertIn("only the `spend` text view", S.__doc__)
        self.assertIn("followed by its own sub-agents", S.__doc__)


class TotalsOnValidInput(Base):
    """The fixes change nothing for valid input: the totals equal a count written from rule 1 alone."""

    def test_grand_total_equals_an_independent_count(self):
        import random
        rng = random.Random(127)
        files = {}
        for s in range(6):
            files["s%d.jsonl" % s] = []
            for a in range(rng.randint(0, 3)):
                files["s%d/subagents/agent-%d.jsonl" % (s, a)] = []
        names = sorted(files)
        ids = ["m%d" % n for n in range(60)]
        for _ in range(400):
            mid = rng.choice(ids)
            rec = asst(mid, "2026-12-%02dT%02d:00:00Z" % (rng.randint(15, 18), rng.randint(0, 23)),
                       i=rng.randint(0, 50), o=rng.randint(0, 500), cc=rng.randint(0, 5000), cr=rng.randint(0, 90000),
                       uuid="u%d" % rng.randint(0, 10 ** 9))
            if rng.random() < 0.1:
                rec["message"].pop("id")                         # counts by its uuid
            files[rng.choice(names)].append(rec)
        for name, recs in files.items():
            write(self.folder / name, recs)
        for since in (None, "2026-12-17"):
            st = S.parse_time(since) if since else None
            want = {}
            for recs in files.values():
                for r in recs:
                    if st and S.parse_time(r["timestamp"]) < st:
                        continue
                    key = r["message"].get("id") or r["uuid"]
                    cur = want.setdefault(key, dict.fromkeys(S.FIELDS, 0))
                    for f in S.FIELDS:
                        cur[f] = max(cur[f], r["message"]["usage"][f])
            expect = {f: sum(v[f] for v in want.values()) for f in S.FIELDS}
            _, grand = S.spend_report(S.scan_folder(str(self.folder), st), {}, ["tl"])
            self.assertEqual(grand, expect)

if __name__ == "__main__":
    unittest.main()
