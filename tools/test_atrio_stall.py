"""Tests of tools/atrio_stall.py on made-up transcript folders (backlog item 17). No Claude Code session is started."""
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import atrio_stall as st  # noqa: E402

NOW = datetime(2026, 12, 21, 12, 0, tzinfo=timezone.utc)


def at(minutes_ago):
    return (NOW - timedelta(minutes=minutes_ago)).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def user(ago, content="Review lane G", **more):
    return dict({"type": "user", "timestamp": at(ago), "message": {"role": "user", "content": content}}, **more)


def result(ago, tid):
    return user(ago, [{"type": "tool_result", "tool_use_id": tid, "content": "ok"}])


def reply(ago, *blocks, mid="m1", stop=None):
    return {"type": "assistant", "timestamp": at(ago), "uuid": "u-%s-%s" % (mid, ago),
            "message": {"id": mid, "role": "assistant", "content": list(blocks), "stop_reason": stop}}


def use(tid="t1", name="Bash", **inp):
    return {"type": "tool_use", "id": tid, "name": name, "input": inp}


def say(text="done"):
    return {"type": "text", "text": text}


def notice(ago, agent, status="completed"):
    return user(ago, "<task-notification>\n<task-id>%s</task-id>\n<status>%s</status>\n</task-notification>"
                % (agent, status))


class World:
    def __init__(self, root):
        self.project = root / "proj"
        self.folder = root / "transcripts"
        self.folder.mkdir(parents=True)
        self.project.mkdir()

    def write(self, path, recs, raw=()):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(r) + "\n" for r in recs) + "".join(x + "\n" for x in raw), encoding="utf-8")
        stamps = [r["timestamp"] for r in recs if isinstance(r.get("timestamp"), str)]
        when = datetime.fromisoformat(max(stamps).replace("Z", "+00:00")) if stamps else NOW
        os.utime(path, (when.timestamp(), when.timestamp()))
        return path

    def agent(self, name, *recs, sid="s1", raw=()):
        return self.write(self.folder / sid / "subagents" / ("agent-%s.jsonl" % name), recs, raw)

    def main(self, *recs, sid="s1"):
        return self.write(self.folder / (sid + ".jsonl"), recs)

    def run(self, capsys, *args):
        code = st.main(["--folder", str(self.folder), "--project", str(self.project), *args], now=NOW)
        return code, capsys.readouterr().out

    def rows(self, capsys, *args):
        code, out = self.run(capsys, "--json", *args)
        return code, {r["agent"]: r for r in json.loads(out)["sub_agents"]}


@pytest.fixture
def w(tmp_path):
    return World(tmp_path)


# ------------------------------------------------------------------------------------------ silent, and doing what

def test_a_hung_command_is_reported_with_what_it_was_doing(w, capsys):
    w.agent("aaa", user(40), reply(35, use(command="cat > notes.md\n", timeout=600000), stop="tool_use"))
    code, out = w.run(capsys)
    assert code == 1
    assert "1 sub-agent(s) silent for 20 min or more" in out
    assert "SILENT   aaa  35 min  under s1  Review lane G" in out
    assert "open call: Bash, 35 min, asked for a limit of 10 min: cat > notes.md\n" in out
    assert "Silent is not proof of hung" in out and "permission prompt" in out


def test_the_threshold_is_twenty_minutes_and_can_be_moved(w, capsys):
    w.agent("aaa", user(30), reply(20, use(command="x")))
    w.agent("bbb", user(30), reply(19, use(command="x")))
    code, rows = w.rows(capsys)
    assert (code, rows["aaa"]["state"], rows["bbb"]["state"]) == (1, "silent", "working")
    code, rows = w.rows(capsys, "--minutes", "45")
    assert (code, rows["aaa"]["state"]) == (0, "working")


def test_a_command_with_no_limit_says_so(w, capsys):
    w.agent("aaa", reply(30, use(command="python x.py")))
    assert "Bash, 30 min, asked for no time limit: python x.py" in w.run(capsys)[1]


def test_waiting_for_the_model_has_no_open_call(w, capsys):
    w.agent("aaa", user(50), reply(45, use()), result(44, "t1"))
    code, out = w.run(capsys)
    assert code == 1 and "most likely waiting for the model" in out and "open call" not in out


def test_only_the_parallel_call_without_a_result_is_open(w, capsys):
    w.agent("aaa", reply(45, use("t1", command="one")), reply(45, use("t2", command="two")), result(44, "t1"))
    _, rows = w.rows(capsys)
    assert [c["what"] for c in rows["aaa"]["calls"]] == ["two"]


def test_a_call_from_an_earlier_reply_or_before_a_new_message_is_not_open(w, capsys):
    w.agent("aaa", reply(50, use("t1", command="old"), mid="m1"), reply(45, use("t2", command="new"), mid="m2"))
    w.agent("bbb", reply(50, use("t1", command="old")), user(45, "go on"))
    _, rows = w.rows(capsys)
    assert [c["what"] for c in rows["aaa"]["calls"]] == ["new"]
    assert rows["bbb"]["calls"] == [] and rows["bbb"]["state"] == "silent"


def test_a_sub_agent_waiting_for_its_own_is_named_so(w, capsys):
    w.agent("aaa", reply(30, use(name="Agent", description="look it up")))
    assert "open call: Agent, 30 min, waiting for its own sub-agent: look it up" in w.run(capsys)[1]


def test_any_entry_counts_as_activity(w, capsys):
    w.agent("aaa", reply(60, use(command="x")), {"type": "progress", "timestamp": at(3)})
    code, rows = w.rows(capsys)
    assert code == 0 and rows["aaa"]["state"] == "working"


# ------------------------------------------------------------------------------------------ ended, or may have

@pytest.mark.parametrize("stop", ["end_turn", "stop_sequence", "max_tokens", "refusal"])
def test_a_final_stop_reason_is_an_end(w, capsys, stop):
    w.agent("aaa", user(50), reply(45, say(), stop=stop))
    code, rows = w.rows(capsys)
    assert code == 0 and rows["aaa"]["state"] == "ended"


def test_an_interrupted_agent_has_ended(w, capsys):
    w.agent("aaa", reply(45, use()), user(44, [{"type": "text", "text": "[Request interrupted by user for tool use]"}]))
    assert w.rows(capsys)[1]["aaa"]["state"] == "ended"


def test_a_reply_with_no_stop_reason_is_unclear_and_listed(w, capsys):
    w.agent("aaa", user(50), reply(45, say("The verdict: PASS")))
    code, out = w.run(capsys)
    assert code == 0
    assert "UNCLEAR  aaa" in out and "it may have finished" in out


@pytest.mark.parametrize("status", ["completed", "failed", "killed", "stopped"])
def test_the_parents_notice_settles_it(w, capsys, status):
    w.agent("aaa", user(50), reply(45, say()))
    w.agent("bbb", user(50), reply(45, use(command="x")))
    w.main(notice(44, "aaa", status), {"type": "attachment", "timestamp": at(43), "attachment": {
        "type": "queued_command", "commandMode": "task-notification",
        "prompt": notice(0, "bbb", status)["message"]["content"]}})
    code, rows = w.rows(capsys)
    assert code == 0 and {r["state"] for r in rows.values()} == {"ended"}


def test_two_notices_in_one_entry_are_both_read(w, capsys):
    for a in ("aaa", "bbb"):
        w.agent(a, reply(45, use()))
    both = "\n".join(notice(0, a, "killed")["message"]["content"] for a in ("aaa", "bbb"))
    w.main(user(44, both))
    assert {r["state"] for r in w.rows(capsys)[1].values()} == {"ended"}


def test_a_foreground_agents_result_settles_it_and_a_launch_does_not(w, capsys):
    w.agent("aaa", reply(45, say()))
    w.agent("bbb", reply(45, use()))
    w.main(user(44, "x", toolUseResult={"status": "completed", "agentId": "aaa"}),
           user(44, "x", toolUseResult={"status": "async_launched", "agentId": "bbb"}))
    code, rows = w.rows(capsys)
    assert (code, rows["aaa"]["state"], rows["bbb"]["state"]) == (1, "ended", "silent")


def test_an_agent_resumed_after_its_notice_can_be_silent_again(w, capsys):
    w.agent("aaa", reply(90, say(), stop="end_turn"), user(60, "one more"), reply(59, use(command="x"), mid="m2"))
    w.main(notice(89, "aaa"))
    code, rows = w.rows(capsys)
    assert code == 1 and rows["aaa"]["state"] == "silent"


def test_a_quoted_notice_or_one_with_no_end_is_no_end(w, capsys):
    w.agent("aaa", reply(45, use()))
    text = notice(0, "aaa")["message"]["content"]
    w.main(user(44, "the log said: " + text), user(43, text.replace("<status>completed</status>", "")))
    assert w.rows(capsys)[1]["aaa"]["state"] == "silent"


def test_a_notice_quoted_in_another_agents_result_is_no_end(w, capsys):
    w.agent("bbb", reply(45, use()))
    inner = notice(0, "bbb")["message"]["content"]
    other = inner.replace("bbb", "ccc") + "\n"
    for words in ("it said ", "the tag </result> closes it; ", "<result>x</result> ", other, "</result> " + other):
        w.main(user(44, "<task-notification>\n<task-id>aaa</task-id>\n<status>completed</status>\n<result>%s%s"
                        "</result>\n</task-notification>" % (words, inner)))
        assert w.rows(capsys)[1]["bbb"]["state"] == "silent", words


def test_the_latest_notice_and_the_latest_stamp_count_whatever_the_order(w, capsys):
    w.agent("aaa", reply(45, use()))
    w.main(notice(44, "aaa"), notice(80, "aaa"))
    w.agent("bbb", reply(5, use()), reply(45, use()))
    rows = w.rows(capsys)[1]
    assert (rows["aaa"]["state"], rows["bbb"]["state"]) == ("ended", "working")


def test_a_notice_still_in_the_queue_is_an_end(w, capsys):
    w.agent("aaa", reply(45, use()))
    w.main({"type": "queue-operation", "operation": "enqueue", "timestamp": at(44),
            "content": notice(0, "aaa", "killed")["message"]["content"]})
    assert w.rows(capsys)[1]["aaa"]["state"] == "ended"


def stamped(seconds, rec):
    return dict(rec, timestamp=(NOW - timedelta(minutes=45) + timedelta(seconds=seconds)).isoformat())


def test_five_seconds_of_slack_for_a_last_reply_only(w, capsys):
    w.agent("late", stamped(4, reply(0, say())))
    w.agent("later", stamped(8, reply(0, say())))
    w.agent("resumed", stamped(3, user(0, "one more")))
    w.main(*(stamped(0, notice(0, a)) for a in ("late", "later", "resumed")))
    rows = w.rows(capsys)[1]
    assert [rows[a]["state"] for a in ("late", "later", "resumed")] == ["ended", "unclear", "silent"]


def test_a_message_after_the_last_reply_puts_the_agent_back_to_work(w, capsys):
    queued = {"type": "attachment", "timestamp": at(40), "attachment": {"type": "queued_command", "prompt": "more"}}
    w.agent("aaa", reply(45, say(), stop="end_turn"), queued)
    w.agent("bbb", reply(45, say()), user(40, "more"))
    w.agent("ccc", reply(45, say(), stop="end_turn"), dict(queued, attachment={"type": "hook_additional_context"}))
    rows = w.rows(capsys)[1]
    assert [rows[a]["state"] for a in ("aaa", "bbb", "ccc")] == ["silent", "silent", "ended"]


def test_a_reply_split_over_entries_keeps_its_open_call(w, capsys):
    w.agent("aaa", reply(45, use(command="x")), reply(45, say()))
    w.agent("bbb", reply(45, use(command="x")), reply(45, say(), stop="end_turn"))
    w.agent("ccc", reply(45, say(), stop="pause_turn"))
    w.agent("ddd", reply(45, use(command="x")), user(44, "a note", isMeta=True))
    rows = w.rows(capsys)[1]
    assert {r["state"] for r in rows.values()} == {"silent"}
    assert [len(rows[a]["calls"]) for a in ("aaa", "bbb", "ccc", "ddd")] == [1, 1, 0, 1]


def test_a_nested_agents_notice_is_in_its_parents_own_transcript(w, capsys):
    w.agent("outer", reply(50, use(name="Agent")), notice(5, "inner"), reply(4, use(command="y"), mid="m2"))
    w.agent("inner", reply(40, say()))
    code, rows = w.rows(capsys)
    assert code == 0 and rows["inner"]["state"] == "ended" and rows["outer"]["state"] == "working"


# ------------------------------------------------------------------------------------------ what is looked at

def test_old_agents_are_counted_and_not_judged(w, capsys):
    w.agent("aaa", reply(25 * 60, use()))
    code, out = w.run(capsys)
    assert code == 0 and "1 older than 24 h (not judged)" in out
    assert w.run(capsys, "--hours", "48")[0] == 1


def test_old_by_its_entries_though_the_file_was_touched(w, capsys):
    p = w.agent("aaa", reply(25 * 60, use()))
    os.utime(p, (NOW.timestamp(), NOW.timestamp()))
    assert w.rows(capsys)[1]["aaa"]["state"] == "older"


def test_parent_by_seat_and_by_session_prefix(w, capsys):
    seats = w.project / ".claude" / "atrio" / "seats"
    seats.mkdir(parents=True)
    (seats / "tl.json").write_text(json.dumps({"session_id": "s1", "replaced": ["s0"]}), encoding="utf-8")
    for sid in ("s0", "s1", "x9"):
        w.agent("of-" + sid, reply(30, use()), sid=sid)
    assert set(w.rows(capsys, "--parent", "tl")[1]) == {"of-s0", "of-s1"}
    assert set(w.rows(capsys, "--parent", "x")[1]) == {"of-x9"}
    assert "under tl s1" in w.run(capsys)[1]
    assert w.run(capsys, "--parent", "nobody")[0] == 2


def test_a_deeper_folder_is_read_too(w, capsys):
    w.write(w.folder / "s1" / "subagents" / "runs" / "r1" / "agent-deep.jsonl", [reply(30, use())])
    assert w.rows(capsys)[1]["deep"]["state"] == "silent"


def test_the_task_comes_from_the_meta_file_when_there_is_one(w, capsys):
    p = w.agent("aaa", user(40), reply(35, use()))
    meta = {"agentType": "atrio-reviewer", "description": "Lane G, stage 1"}
    p.with_suffix(".meta.json").write_text(json.dumps(meta), encoding="utf-8")
    assert "atrio-reviewer: Lane G, stage 1" in w.run(capsys)[1]


def test_no_folder_is_not_all_clear(tmp_path, capsys):
    assert st.main(["--project", str(tmp_path), "--config-dir", str(tmp_path)]) == 2
    assert "no transcript folder" in capsys.readouterr().err


@pytest.mark.parametrize("bad", ["0", "-5", "nan", "inf", "soon", "1440"])
def test_a_bad_threshold_is_a_usage_error(w, bad):
    with pytest.raises(SystemExit) as e:
        st.main(["--folder", str(w.folder), "--minutes", bad, "--hours", "24"])
    assert e.value.code == 2


# ------------------------------------------------------------------------------------------ odd files

def test_odd_entries_do_not_stop_the_run_or_hide_the_agent(w, capsys):
    odd = [{"type": "assistant", "message": 5}, {"type": "user", "message": {"content": [7, {"type": "tool_result"}]}},
           {"type": "attachment", "attachment": "x"}, {"type": "assistant", "message": {"content": [{"type": "tool_use",
            "id": 3, "name": None, "input": "x"}]}, "timestamp": 12}, {"toolUseResult": [1]}]
    w.agent("aaa", user(40), *odd, reply(35, use(command="x", timeout="soon")), raw=["{half a li", "[1]", ""])
    with open(w.folder / "s1" / "subagents" / "agent-aaa.jsonl", "ab") as fh:
        fh.write(b"\xff\xfe\n")
    (w.folder / "s1" / "subagents" / "agent-aaa.meta.json").write_text("{", encoding="utf-8")
    code, rows = w.rows(capsys)
    assert code == 1 and rows["aaa"]["calls"][0]["asked_minutes"] is None


def test_a_line_or_a_stamp_that_cannot_be_read_hides_nothing(w, capsys):
    early = {"type": "system", "timestamp": "0001-01-01T00:00:00+05:00"}
    w.agent("aaa", user(40), early, reply(35, use(command="x")), raw=["[" * 200000])
    w.agent("bbb", reply(35, use(command="x")))
    w.main(early, notice(34, "bbb"))
    code, rows = w.rows(capsys)
    assert (code, rows["aaa"]["state"], rows["bbb"]["state"]) == (1, "silent", "ended")


def test_a_stamp_in_the_future_is_not_believed(w, capsys):
    late = "9999-12-31T23:59:59Z"
    p = w.agent("aaa", reply(45, use()), {"type": "system", "timestamp": late})
    then = (NOW - timedelta(minutes=45)).timestamp()
    os.utime(p, (then, then))
    w.main(dict(notice(0, "aaa"), timestamp=late))
    code, rows = w.rows(capsys)
    assert code == 1 and rows["aaa"]["minutes"] == 45


def test_a_file_that_cannot_be_opened_is_unclear_not_silent(w, capsys, monkeypatch):
    w.agent("aaa", user(40))

    def locked(path):
        raise PermissionError(13, "locked")
    monkeypatch.setattr(st, "entries", locked)
    _, rows = w.rows(capsys)
    assert rows["aaa"]["state"] == "unclear" and "PermissionError" in rows["aaa"]["why"]


@pytest.mark.parametrize("which", ["transcripts", "s1", "subagents", "runs"])
def test_a_folder_that_cannot_be_listed_is_not_all_clear(w, capsys, monkeypatch, which):
    w.write(w.folder / "s1" / "subagents" / "runs" / "agent-aaa.jsonl", [user(5)])
    assert w.run(capsys)[0] == 0

    def closed(real):
        def call(path="."):
            if os.path.basename(path) == which:
                raise PermissionError(13, "no")
            return real(path)
        return call
    monkeypatch.setattr(os, "listdir", closed(os.listdir))
    monkeypatch.setattr(os, "scandir", closed(os.scandir))
    assert w.run(capsys)[0] == 2


def test_an_empty_file_is_judged_by_its_age(w, capsys):
    p = w.agent("aaa")
    old = (NOW - timedelta(minutes=30)).timestamp()
    os.utime(p, (old, old))
    code, rows = w.rows(capsys)
    assert code == 1 and rows["aaa"]["minutes"] == 30


def test_the_run_changes_no_file(w, capsys):
    w.agent("aaa", user(40), reply(35, use()))
    w.main(notice(90, "aaa"))

    def state():
        return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in w.folder.rglob("*") if p.is_file()}
    before = state()
    w.run(capsys)
    assert state() == before


def test_the_command_line_on_any_code_page(tmp_path):
    """Run as the TL runs it: a real process, the folder found from the project, a prompt cp1252 cannot write."""
    w = World(tmp_path)
    cfg = tmp_path / "cfg"
    folder = cfg / "projects" / st.atrio_spend.folder_name(os.path.abspath(w.project))
    when = datetime.now(timezone.utc) - timedelta(minutes=30)
    rec = dict(reply(0, use(command="echo \u05e9\u05dc\u05d5\u05dd \x1b[31m")), timestamp=when.isoformat())
    w.write(folder / "s1" / "subagents" / "agent-aaa.jsonl", [rec])
    done = subprocess.run([sys.executable, st.__file__, "--project", str(w.project), "--config-dir", str(cfg)],
                          capture_output=True, env=dict(os.environ, PYTHONIOENCODING="cp1252"), timeout=60)
    assert done.returncode == 1, done.stderr
    assert b"SILENT   aaa  30 min" in done.stdout and b"\\u05e9" in done.stdout and b"\x1b" not in done.stdout
