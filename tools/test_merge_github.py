"""Tests for `tools/merge.py --on-github` and `tools/merge_github.py` (brief atrio-20261223-5, lane Wait).

GitHub is a stand-in that answers for the commit the tool really pushed to a local bare remote. No test goes to the
network beyond a server on this computer, and no test waits: the clock is the stand-in's. No test reads this machine's
token: `no_machine_list` points the config folder elsewhere, and TOKEN is made up.
"""
import email.message
import gc
import io
import json
import os
import sys
import threading
import traceback
import urllib.error
import warnings
from http.server import BaseHTTPRequestHandler
from socketserver import TCPServer
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import merge as mt  # noqa: E402
import merge_github as mg  # noqa: E402
import test_merge as tm  # noqa: E402  (its helpers; importing the module collects none of its tests here)
import test_public_check_triggers as triggers  # noqa: E402  (works out the workflow's rule)

git, verdict_text, Fixture, BRIEF = tm.git, tm.verdict_text, tm.Fixture, tm.BRIEF
REAL_ASKER = mg.Asker
PASSING = "issue/candidate-tree"
PAGE = "https://github.com/o/r/actions/runs/7"


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


no_machine_list = tm.no_machine_list  # autouse: these runs never read this machine's private list


@pytest.fixture
def clock(monkeypatch):
    clock = Clock()
    monkeypatch.setattr(mg, "clock", clock)
    monkeypatch.setattr(mg, "sleep", clock.sleep)
    return clock


def a_run(sha, branch=PASSING, **changes):
    run = {"id": 7, "head_sha": sha, "head_branch": branch, "event": "push", "path": mg.WORKFLOW,
           "status": "completed", "conclusion": "success", "repository": {"full_name": "o/r"},
           "head_repository": {"full_name": "o/r"}}
    run.update(changes)
    return run


def a_job(sha, name, **changes):
    job = {"run_id": 7, "head_sha": sha, "name": name, "status": "completed", "conclusion": "success"}
    job.update(changes)
    return job


def listed(key, items):
    return {"total_count": len(items), key: items}


class GitHub:
    """`runs(sha)` and `jobs(sha)` give the answers; `asked` holds every question's address."""

    def __init__(self, sha_of, runs=None, jobs=None):
        self.sha_of = sha_of
        self.runs = runs or (lambda sha: listed("workflow_runs", [a_run(sha)]))
        self.jobs = jobs or (lambda sha: listed("jobs", [a_job(sha, "suite (a part)"), a_job(sha, mg.LAST_JOB)]))
        self.asked = []
        self.sha = None

    def __call__(self, url):
        self.asked.append(url)
        self.sha = self.sha_of()
        return self.jobs(self.sha) if "/jobs?" in url else self.runs(self.sha)


def passing_on_origin(fx, name=PASSING):
    return git(fx.remote, "for-each-ref", "--format=%(objectname)", "refs/heads/" + name)


@pytest.fixture
def on_github(tmp_path, monkeypatch, clock):
    """A fixture whose origin counts as GitHub, a docs branch on it, and the stand-in."""
    fx = Fixture(tmp_path)
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(mt, "github_origin", lambda repo: ("o", "r"))
    monkeypatch.setattr(mt, "run_required_check", lambda *_a: pytest.fail("the suite ran on this computer"))
    monkeypatch.setattr(mt, "run_tests_github_skips", lambda path: "none is marked needs_claude")
    fx.head = fx.branch("issue/tree", {"docs/new.md": "new\n"})
    fx.github = GitHub(lambda: passing_on_origin(fx))
    monkeypatch.setattr(mg, "Asker", lambda say: fx.github)
    fx.go = lambda: mt.merge(str(fx.main), "issue/tree", fx.head, BRIEF, on_github=True)
    return fx


def nothing_left(fx):
    assert passing_on_origin(fx) == "", "the passing branch is still on origin"
    assert mt.read_passing(str(fx.main)) == []
    assert fx.worktrees() == 1


def not_merged(fx, *needles):
    before = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        fx.go()
    text = str(caught.value)
    assert fx.origin_main() == before, "a refusal changed origin's main"
    nothing_left(fx)
    for needle in needles:
        assert needle in text, text
    return text


# ------------------------------------------------------------------------------------- green


def test_green_takes_exactly_the_checked_commit_to_main(on_github, capsys):
    fx = on_github
    base = fx.origin_main()
    assert fx.go() == mt.EXIT_OK
    merged = fx.origin_main()
    assert merged == fx.github.sha, "main is not the commit GitHub was asked about"
    assert git(fx.remote, "rev-list", "--parents", "-n1", merged).split()[1:] == [base, fx.head]
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    assert "Required check: GitHub's public check (.github/workflows/check.yml), on the passing branch " + PASSING \
        in message, message
    assert PAGE in capsys.readouterr().out
    nothing_left(fx)
    assert "head_sha=%s&branch=%s&event=push" % (merged, PASSING) in fx.github.asked[0]


def test_the_merge_message_is_searched_for_private_text_before_it_goes_out(on_github, monkeypatch):
    fx = on_github
    fx.put(fx.root, "config/atrio/private-text.txt", "on the passing branch\n")  # words of this road's message only
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(fx.root / "config"))
    not_merged(fx, "private text (entry on line 1 of the list): the merge commit's message")
    assert fx.github.asked == [], "the merge commit was pushed"


REAL_SKIPPED = mt.run_tests_github_skips


@pytest.mark.parametrize("body,merges", [("pass", True), ("assert False", False)])
def test_the_tests_github_skips_run_here_on_the_merge_result(on_github, monkeypatch, body, merges):
    fx = on_github
    monkeypatch.setattr(mt, "run_tests_github_skips", REAL_SKIPPED)
    fx.head = fx.branch("issue/tree", {"tools/test_signed_in.py": "import pytest\n\n\n@pytest.mark.needs_claude\n"
                                       "def test_signed_in():\n    %s\n" % body})
    fx.records({"board/reviews/v.md": verdict_text("issue/tree", fx.head)})
    if merges:
        assert fx.go() == mt.EXIT_OK
        nothing_left(fx)
    else:
        not_merged(fx, "the tests GitHub skips", "1 failed")


def test_a_marked_test_that_skips_here_is_not_called_failed(on_github, monkeypatch):
    fx = on_github
    monkeypatch.setattr(mt, "run_tests_github_skips", REAL_SKIPPED)
    fx.head = fx.branch("issue/tree", {"tools/test_signed_in.py": "import pytest\n\n\n@pytest.mark.needs_claude\n"
                                       "def test_signed_in():\n    pytest.skip('not here either')\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/tree", fx.head)})
    text = not_merged(fx, "none passed here", "1 skipped")
    assert "failed" not in text, text


def test_a_local_test_that_changes_the_tree_is_refused(on_github, monkeypatch):
    def dirty(path):
        (Path(path) / "docs" / "new.md").write_text("changed by a test\n", encoding="utf-8")
        return "1 passed"
    monkeypatch.setattr(mt, "run_tests_github_skips", dirty)
    not_merged(on_github, "the tests run here changed tracked files")


def test_the_tool_waits_while_the_run_is_missing_or_going(on_github):
    fx = on_github
    states = [[], [{"status": "queued", "conclusion": None}], [{"status": "in_progress", "conclusion": None}], [{}]]
    fx.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, **c) for c in states.pop(0)])
    assert fx.go() == mt.EXIT_OK
    assert states == []


def test_the_tool_waits_for_the_second_of_two_runs(on_github):
    fx = on_github
    second = [{"status": "in_progress", "conclusion": None}, {}]
    fx.github.runs = lambda sha: listed("workflow_runs", [a_run(sha), a_run(sha, id=8, **second.pop(0))])
    answer = fx.github.jobs
    fx.github.jobs = lambda sha: (
        listed("jobs", [a_job(sha, mg.LAST_JOB, run_id=8)]) if "/runs/8/" in fx.github.asked[-1] else answer(sha))
    assert fx.go() == mt.EXIT_OK
    assert second == []


# ------------------------------------------------------------------------------------- not green


@pytest.mark.parametrize("conclusion", ["failure", "cancelled", "skipped", "timed_out", "neutral", None])
def test_a_run_that_did_not_succeed_is_refused_with_its_failed_jobs_and_page(on_github, conclusion):
    fx = on_github
    fx.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, conclusion=conclusion)])
    fx.github.jobs = lambda sha: listed("jobs", [a_job(sha, "suite (windows, 2 of 5)", conclusion="failure"),
                                                 a_job(sha, mg.LAST_JOB)])
    text = not_merged(on_github, "is not green", "'suite (windows, 2 of 5)' ('failure')", PAGE)
    assert "--on-github" not in text, "a red check must not point to another road"


@pytest.mark.parametrize("jobs,needle", [
    (lambda sha: [a_job(sha, "suite (a part)")], "is not among its jobs"),
    (lambda sha: [], "is not among its jobs"),
    (lambda sha: [a_job(sha, mg.LAST_JOB, conclusion="skipped")], "'skipped'"),
    (lambda sha: [a_job(sha, mg.LAST_JOB), a_job(sha, "plugins", conclusion="failure")], "'plugins' ('failure')"),
    (lambda sha: [a_job(sha, mg.LAST_JOB, status="in_progress", conclusion=None)], "jobs not green"),
])
def test_a_green_run_with_jobs_that_are_not_all_green_is_refused(on_github, jobs, needle):
    on_github.github.jobs = lambda sha: listed("jobs", jobs(sha))
    not_merged(on_github, needle, PAGE)


def test_a_run_that_was_made_on_linux_alone_is_refused(on_github):
    name = triggers.last_job_name("push", "refs/heads/issue/a", "A change")
    on_github.github.jobs = lambda sha: listed("jobs", [a_job(sha, name)])
    not_merged(on_github, "is not among its jobs", PAGE)


def test_the_merge_commit_as_pushed_is_checked_in_full_and_on_main_again_on_linux(on_github):
    fx = on_github
    assert fx.go() == mt.EXIT_OK
    message = git(fx.remote, "log", "-1", "--format=%B", fx.origin_main())
    assert triggers.last_job_name("push", "refs/heads/" + PASSING, message) == mg.LAST_JOB
    assert triggers.last_job_name("push", "refs/heads/main", message) != mg.LAST_JOB


def test_one_red_run_among_two_is_refused(on_github):
    on_github.github.runs = lambda sha: listed("workflow_runs", [
        a_run(sha, id=6, conclusion="failure"), a_run(sha)])
    on_github.github.jobs = lambda sha: listed("jobs", [a_job(sha, mg.LAST_JOB, run_id=6)])
    not_merged(on_github, "is not green", "runs/6")


@pytest.mark.parametrize("changes", [
    {"head_sha": "a" * 40}, {"head_branch": "main"}, {"event": "pull_request"}, {"event": "workflow_dispatch"},
    {"path": ".github/workflows/other.yml"}, {"repository": {"full_name": "x/r"}},
    {"head_repository": {"full_name": "fork/r"}},
])
def test_a_run_of_something_else_counts_as_no_run(on_github, clock, changes):
    on_github.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, **changes)])
    not_merged(on_github, "started no check", "without --on-github")
    assert mg.NO_RUN_LIMIT <= clock.now < mg.NO_RUN_LIMIT + mg.ASK_EVERY


@pytest.mark.parametrize("runs,jobs", [
    (lambda sha: {}, None),
    (lambda sha: {"total_count": 2, "workflow_runs": [a_run(sha)]}, None),
    (lambda sha: listed("workflow_runs", [{"head_sha": sha}]), None),
    (lambda sha: listed("workflow_runs", ["text"]), None),
    (lambda sha: listed("workflow_runs", [a_run(sha, repository=None)]), None),
    (lambda sha: listed("workflow_runs", [a_run(sha, id="7")]), None),
    (None, lambda sha: {}),
    (None, lambda sha: {"total_count": 101, "jobs": [a_job(sha, mg.LAST_JOB)]}),
    (None, lambda sha: listed("jobs", [a_job("a" * 40, mg.LAST_JOB)])),
    (None, lambda sha: listed("jobs", [a_job(sha, mg.LAST_JOB, run_id=8)])),
    (None, lambda sha: listed("jobs", [a_job(sha, None)])),
])
def test_an_answer_that_cannot_be_read_is_not_green(on_github, runs, jobs):
    if runs:
        on_github.github.runs = runs
    if jobs:
        on_github.github.jobs = jobs
    not_merged(on_github, "did not answer %d times" % mg.SILENT_LIMIT, "without --on-github")


def test_one_run_listed_twice_with_two_ends_is_not_green(on_github):
    on_github.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, conclusion=None), a_run(sha)])
    not_merged(on_github, "is not green")


def test_a_red_run_stays_red_when_its_jobs_cannot_be_read(on_github):
    on_github.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, conclusion="failure")])
    on_github.github.jobs = lambda sha: {}
    not_merged(on_github, "is not green", "could not be read", PAGE)


# ------------------------------------------------------------------------------------- no answer


def test_github_out_of_reach_stops_with_the_spare_way(on_github, monkeypatch):
    monkeypatch.setattr(mg, "Asker", REAL_ASKER)
    monkeypatch.setattr(mg, "API", "http://127.0.0.1:9")
    text = not_merged(on_github, "did not answer", "run the same command without --on-github")
    assert "\n" not in text


def test_a_run_with_no_end_stops_after_the_stated_time(on_github, clock):
    on_github.github.runs = lambda sha: listed("workflow_runs", [a_run(sha, status="in_progress", conclusion=None)])
    not_merged(on_github, "did not end within 60 minutes", PAGE, "without --on-github")
    assert clock.now == mg.WAIT_LIMIT
    # well under GitHub's 60 unsigned questions an hour, which other readers on the same address share
    assert len(on_github.github.asked) <= 30


def limited(seconds):
    def runs(_sha):
        raise mg.Limited(seconds)
    return runs


def test_a_used_up_limit_is_waited_out(on_github, clock, capsys):
    fx = on_github
    answers = [limited(700), lambda sha: listed("workflow_runs", [a_run(sha)])]
    fx.github.runs = lambda sha: answers.pop(0)(sha)
    assert fx.go() == mt.EXIT_OK
    assert clock.now == mg.FIRST_ASK + 700
    assert "the tool asks again in 700 s" in capsys.readouterr().out


def test_a_limit_that_outlasts_the_wait_stops_at_once(on_github, clock):
    on_github.github.runs = limited(4000)
    not_merged(on_github, "limit of questions", "without --on-github")
    assert clock.now == mg.FIRST_ASK


def test_a_limit_late_in_the_wait_for_a_run_is_not_read_as_no_run(on_github, clock):
    fx = on_github
    empty = lambda sha: listed("workflow_runs", [])  # noqa: E731
    answers = [empty] * 6 + [limited(150), lambda sha: listed("workflow_runs", [a_run(sha)])]
    fx.github.runs = lambda sha: answers.pop(0)(sha)
    assert fx.go() == mt.EXIT_OK
    assert clock.now > mg.NO_RUN_LIMIT


class Answer(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *_exc):
        return False


def test_with_no_token_file_a_question_is_sent_without_signing_in(monkeypatch):
    seen = []
    for name in ("GH_TOKEN", "GITHUB_TOKEN"):
        monkeypatch.setenv(name, "not-a-real-token")
    monkeypatch.setattr(mg.urllib.request, "urlopen",
                        lambda request, timeout: seen.append((request, timeout)) or Answer(b'{"a": 1}'))
    assert mg.Asker(print)(mg.API + "/repos/o/r") == {"a": 1}
    (request, timeout), = seen
    assert sorted(k.lower() for k, _v in request.header_items()) == ["accept", "user-agent"]
    assert request.get_method() == "GET" and timeout == mg.ASK_TIMEOUT


@pytest.mark.parametrize("body", [b"<html>", b"[1]", b"\xff", b"[" * 200000], ids=["html", "list", "bytes", "deep"])
def test_a_body_that_is_not_a_json_object_is_unread(monkeypatch, body):
    monkeypatch.setattr(mg.urllib.request, "urlopen", lambda request, timeout: Answer(body))
    with pytest.raises(mg.Unread):
        mg.Asker(print)(mg.API)


@pytest.mark.parametrize("code,headers,expected", [
    (429, {"Retry-After": "90"}, mg.Limited),
    (403, {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "0"}, mg.Limited),
    (403, {"X-RateLimit-Remaining": "7"}, mg.Unread),
    (404, {}, mg.Unread),
    (502, {"Retry-After": "90"}, mg.Unread),
])
def test_an_error_answer_is_the_limit_or_unread(monkeypatch, code, headers, expected):
    def fail(request, timeout):
        sent = email.message.Message()
        for key, value in headers.items():
            sent[key] = value
        raise urllib.error.HTTPError(request.full_url, code, "no", sent, io.BytesIO())
    monkeypatch.setattr(mg.urllib.request, "urlopen", fail)
    with pytest.raises(expected):
        mg.Asker(print)(mg.API)


# ------------------------------------------------------------------------------------- the read token

TOKEN = "MadeUpToken_0123456789_forTheseTestsOnly"
UNSIGNED = "without signing in"


def no_token_in(*texts):
    """Neither the token nor any eight characters of it in a row."""
    for text in texts:
        for start in range(len(TOKEN) - 7):
            assert TOKEN[start:start + 8] not in text, "a part of the token stands in a text"


@pytest.fixture
def token_file(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "token-config"))
    path = tmp_path / "token-config" / "atrio" / "github-read-token.txt"
    path.parent.mkdir(parents=True)
    path.write_text(TOKEN + "\n", encoding="utf-8")
    return path


@pytest.fixture
def server():
    """Starts web servers on this computer. `answer(path, auth)` gives (code, headers, body), or raw bytes to send;
    `server.asked` holds each question's path and Authorization header."""
    started = []

    def start(answer):
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                auth = self.headers.get("Authorization")
                self.server.asked.append((self.path, auth))
                given = answer(self.path, auth)
                if isinstance(given, bytes):
                    self.wfile.write(given)
                    return
                code, headers, body = given
                body = json.dumps(body).encode("utf-8")
                self.send_response(code)
                for name, value in dict(headers, **{"Content-Length": str(len(body))}).items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *_args):
                pass

        made = TCPServer(("127.0.0.1", 0), Handler)  # an HTTPServer looks its own name up, which is slow
        made.asked = []
        made.url = "http://127.0.0.1:%d" % made.server_address[1]
        threading.Thread(target=made.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True).start()
        started.append(made)
        return made

    yield start
    for made in started:
        made.shutdown()
        made.server_close()


def as_api(monkeypatch, made):
    monkeypatch.setattr(mg, "API", made.url)
    return made


def limits(_path, auth):
    return 200, {"X-RateLimit-Limit": "5000" if auth else "60"}, {"a": 1}


def test_the_token_is_sent_and_the_limit_of_the_answer_is_said_once(token_file, server, monkeypatch):
    api, said = as_api(monkeypatch, server(limits)), []
    ask = mg.Asker(said.append)
    assert ask(api.url + "/x") == ask(api.url + "/y") == {"a": 1}
    assert api.asked == [("/x", "Bearer " + TOKEN), ("/y", "Bearer " + TOKEN)]
    assert len(said) == 1 and "a limit of 5000 questions an hour" in said[0], said
    no_token_in(*said, repr(ask), str(ask))


@pytest.mark.parametrize("content", [
    None, b"", b"\n", b"  \n", b"one\ntwo\n", b"\none\n", b"two words\n", b"a\x0bb\n", b"a\x00b", b"\xff\xfea\x00",
    "t\u00f6ken\n".encode("utf-8"), b"a" * 5000,
], ids=["missing", "empty", "newline", "blank", "two lines", "blank first", "words", "control", "nul", "utf-16",
        "not ascii", "long"])
def test_a_file_that_holds_no_token_counts_as_not_there(token_file, server, monkeypatch, content):
    if content is None:
        token_file.unlink()
    else:
        token_file.write_bytes(content)
    api, said = as_api(monkeypatch, server(limits)), []
    ask = mg.Asker(said.append)
    assert ask(api.url + "/x") == ask(api.url + "/y") == {"a": 1}
    assert api.asked == [("/x", None), ("/y", None)]
    assert len(said) == 1 and UNSIGNED in said[0], said


@pytest.mark.parametrize("content", [TOKEN, TOKEN + "\r\n", "\ufeff" + TOKEN + "\n", " " + TOKEN + " \n"],
                         ids=["no newline", "windows", "byte order mark", "spaces"])
def test_the_ways_an_editor_saves_one_line_all_give_the_token(token_file, content):
    token_file.write_bytes(content.encode("utf-8"))
    assert mg._read_token() == TOKEN


def test_the_token_is_looked_for_under_the_home_folder(token_file, tmp_path, monkeypatch):
    monkeypatch.delenv("CLAUDE_CONFIG_DIR")
    monkeypatch.setattr(mg.os.path, "expanduser", lambda path: str(tmp_path / "home") if path == "~" else path)
    assert mg._read_token() is None
    (tmp_path / "home" / ".claude" / "atrio").mkdir(parents=True)
    token_file.rename(tmp_path / "home" / ".claude" / "atrio" / "github-read-token.txt")
    assert mg._read_token() == TOKEN


@pytest.mark.parametrize("code", [401, 403])
def test_a_refused_token_is_said_once_and_not_sent_again(token_file, server, monkeypatch, code):
    api = as_api(monkeypatch, server(lambda path, auth: (code, {"X-RateLimit-Limit": "60"}, {}) if auth
                                     else limits(path, auth)))
    said = []
    ask = mg.Asker(said.append)
    assert ask(api.url + "/x") == ask(api.url + "/y") == {"a": 1}
    assert api.asked == [("/x", "Bearer " + TOKEN), ("/x", None), ("/y", None)]
    assert len(said) == 1 and "refused" in said[0] and UNSIGNED in said[0], said
    no_token_in(*said)


def test_a_used_up_limit_is_no_refusal_of_the_token(token_file, server, monkeypatch):
    api = as_api(monkeypatch, server(lambda _path, _auth: (403, {"Retry-After": "90"}, {})))
    ask = mg.Asker(lambda _text: None)
    for _ in range(2):
        with pytest.raises(mg.Limited):
            ask(api.url + "/x")
    assert [auth for _path, auth in api.asked] == ["Bearer " + TOKEN] * 2


def test_a_limit_that_names_no_time_is_no_refusal_of_the_token(token_file, server, monkeypatch):
    words = {"message": "You have exceeded a secondary rate limit. Please wait a few minutes."}
    api, said = as_api(monkeypatch, server(lambda _path, _auth: (403, {}, words))), []
    ask = mg.Asker(said.append)
    for _ in range(2):
        with pytest.raises(mg.Unread) as caught:
            ask(api.url + "/x")
        assert str(caught.value) == "HTTP 403"
    assert [auth for _path, auth in api.asked] == ["Bearer " + TOKEN] * 2
    assert said == []


@pytest.mark.parametrize("code", [200, 401])
def test_past_a_redirect_nothing_is_said_of_the_token(token_file, server, monkeypatch, code):
    """The question went on without it, so neither the limit nor the refusal is about the token."""
    api, said = as_api(monkeypatch, server(lambda path, _auth: (302, {"Location": "/new"}, {}) if path == "/x"
                                           else (code, {"X-RateLimit-Limit": "60"}, {}))), []
    ask = mg.Asker(said.append)
    if code == 200:
        assert ask(api.url + "/x") == {}
    else:
        with pytest.raises(mg.Unread):
            ask(api.url + "/x")
    assert api.asked == [("/x", "Bearer " + TOKEN), ("/new", None)]
    assert said == []


def test_a_line_that_cannot_be_said_is_not_read_as_github_silent(token_file, server, monkeypatch):
    api = as_api(monkeypatch, server(limits))

    def closed(_text):
        raise OSError("the output is closed")
    with pytest.raises(OSError):
        mg.Asker(closed)(api.url + "/x")


def test_a_redirect_to_another_server_does_not_get_the_token(token_file, server, monkeypatch):
    other = server(limits)
    api = as_api(monkeypatch, server(lambda path, _auth: (302, {"Location": other.url + path}, {})))
    assert mg.Asker(lambda _text: None)(api.url + "/x") == {"a": 1}
    assert api.asked == [("/x", "Bearer " + TOKEN)]
    assert other.asked == [("/x", None)]


def test_an_address_that_is_not_the_api_does_not_get_the_token(token_file, monkeypatch):
    sent = []
    monkeypatch.setattr(mg.urllib.request, "urlopen", lambda request, timeout: sent.append(
        request.get_header("Authorization")) or Answer(b"{}"))
    monkeypatch.setattr(Answer, "headers", {}, raising=False)
    monkeypatch.setattr(Answer, "url", "", raising=False)
    ask = mg.Asker(lambda _text: None)
    for url in ("https://api.github.com/repos/o/r", "http://api.github.com/repos/o/r", "https://github.com/o/r",
                "https://api.github.com.example.com/x", "https://api.github.com@example.com/x",
                "https://api.github.com:444/x"):
        ask(url)
    assert sent == ["Bearer " + TOKEN] + [None] * 5


@pytest.mark.parametrize("answer", [
    lambda _path, auth: b"what is %s\r\n\r\n" % (auth or "").encode("ascii"),
    lambda _path, auth: (500, {"X-Echo": auth or ""}, {"message": auth}),
    lambda _path, auth: (404, {"X-RateLimit-Limit": auth or ""}, {"message": auth}),
    lambda _path, auth: (302, {"Location": "file:///" + (auth or "")}, {}),
    lambda _path, auth: (302, {"Location": "http://[%s]/" % (auth or "").split()[-1]}, {}),
    lambda _path, auth: (200, {}, [auth]),
], ids=["not http", "500", "404", "redirect", "broken address", "list"])
def test_an_error_never_holds_the_token(token_file, server, monkeypatch, answer):
    """Also when the server sends the token back in its answer."""
    api, said = as_api(monkeypatch, server(answer)), []
    with warnings.catch_warnings(record=True) as warned:
        warnings.simplefilter("always")
        with pytest.raises(mg.Unread) as caught:
            mg.Asker(said.append)(api.url + "/x")
        text = "".join(traceback.format_exception(caught.type, caught.value, caught.tb))
        texts = [str(caught.value), repr(caught.value), text]
        del caught
        gc.collect()  # an error that was left open warns when it goes
    assert api.asked[0][1] == "Bearer " + TOKEN
    assert not [str(w.message) for w in warned if "HTTPError" in str(w.message)]
    no_token_in(*texts, *said, *(str(w.message) for w in warned))


@pytest.mark.parametrize("refused", [False, True], ids=["taken", "refused"])
def test_a_merge_with_a_token_leaves_it_nowhere(on_github, token_file, server, monkeypatch, capfd, refused):
    fx = on_github

    def answer(path, auth):
        return (401, {}, {}) if auth and refused else (200, limits(path, auth)[1], fx.github(path))
    api = as_api(monkeypatch, server(answer))
    monkeypatch.setattr(mg, "Asker", REAL_ASKER)
    environments = []
    monkeypatch.setattr(mt, "run_tests_github_skips", lambda _path: environments.append(dict(os.environ)) or "1 passed")
    assert fx.go() == mt.EXIT_OK
    assert api.asked[0][1] == "Bearer " + TOKEN
    out, err = capfd.readouterr()
    assert out.count("GitHub refused the read token") == refused
    assert out.count("a limit of 5000 questions an hour") == (not refused)
    no_token_in(out, err, git(fx.remote, "log", "--all", "--format=%B"), repr(environments))
    for path in list(fx.main.rglob("*")) + list(fx.remote.rglob("*")):
        assert not path.is_file() or TOKEN.encode() not in path.read_bytes(), "the token stands in a file"


# ------------------------------------------------------------------------------------- the passing branch


def test_ctrl_c_in_the_wait_takes_the_passing_branch_away(on_github):
    fx = on_github

    def stop(_sha):
        assert passing_on_origin(fx)
        raise KeyboardInterrupt
    fx.github.runs = stop
    before = fx.origin_main()
    with pytest.raises(KeyboardInterrupt):
        fx.go()
    assert fx.origin_main() == before
    nothing_left(fx)


def a_left_branch(fx, name=PASSING):
    """A passing branch a killed run left: on origin, and written down in the main checkout."""
    sha = git(fx.main, "rev-parse", "HEAD")
    mt.push_passing(str(fx.main), str(fx.main), name, sha)
    return sha


@pytest.mark.parametrize("flag", [False, True])
def test_the_next_run_takes_away_what_a_killed_run_left(on_github, monkeypatch, flag):
    fx = on_github
    a_left_branch(fx, "issue/candidate-old")
    monkeypatch.setattr(mt, "run_required_check", lambda *_a: "1 passed in 0.01s")
    assert mt.merge(str(fx.main), "issue/tree", fx.head, BRIEF, on_github=flag) == mt.EXIT_OK
    assert passing_on_origin(fx, "issue/candidate-old") == ""
    nothing_left(fx)


def test_the_passing_branch_is_written_down_before_its_push(on_github, monkeypatch):
    repo = str(on_github.main)
    sha = git(on_github.main, "rev-parse", "HEAD")
    real, written = mt.git, []

    def spy(args, *rest, **kwargs):
        if args[0] == "push":
            written.append(mt.read_passing(repo))
        return real(args, *rest, **kwargs)
    monkeypatch.setattr(mt, "git", spy)
    mt.push_passing(repo, repo, PASSING, sha)
    assert written == [[(PASSING, sha)]]


def test_a_branch_the_tool_did_not_push_is_never_overwritten_or_deleted(on_github):
    fx = on_github
    theirs = fx.branch(PASSING, {"docs/theirs.md": "theirs\n"})
    before = fx.origin_main()
    with pytest.raises(mt.Refusal) as caught:
        fx.go()
    assert "could not push the passing branch" in str(caught.value) and "without --on-github" in str(caught.value)
    assert passing_on_origin(fx) == theirs and fx.origin_main() == before
    assert fx.github.asked == [] and mt.read_passing(str(fx.main)) == []


def test_a_written_down_branch_that_holds_another_commit_now_is_left(on_github):
    fx = on_github
    a_left_branch(fx, "issue/candidate-old")
    theirs = fx.branch("issue/candidate-old", {"docs/theirs.md": "theirs\n"})
    mt.drop_passing(str(fx.main), *mt.read_passing(str(fx.main))[0])
    assert passing_on_origin(fx, "issue/candidate-old") == theirs
    assert mt.read_passing(str(fx.main)) == []


def test_a_delete_that_fails_stays_written_down_and_does_not_fail_the_merge(on_github, capsys):
    fx = on_github
    hook = fx.remote / "hooks" / "update"
    hook.write_text('#!/bin/sh\ncase "$1$3" in refs/heads/issue/candidate-*0000000000000000000000000000000000000000) '
                    'exit 1;; esac\n', encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    assert fx.go() == mt.EXIT_OK
    assert "is still on origin" in capsys.readouterr().err
    assert mt.read_passing(str(fx.main)) == [(PASSING, fx.origin_main())]
    hook.unlink()
    assert fx.go() == mt.EXIT_OK  # already merged
    nothing_left(fx)


def test_only_the_tools_own_shape_is_read_from_the_file(on_github):
    repo = str(on_github.main)
    good = [PASSING, "a" * 40]
    mt.write_passing(repo, [["main", "a" * 40], ["issue/tree", "a" * 40], [PASSING, "main"], good])
    assert mt.read_passing(repo) == [tuple(good)]
    Path(mt._passing_path(repo)).write_text("not json", encoding="utf-8")
    assert mt.read_passing(repo) == []


# ------------------------------------------------------------------------------------- what moved meanwhile


def moving(fx, move):
    def runs(sha):
        move()
        return listed("workflow_runs", [a_run(sha)])
    fx.github.runs = runs


def test_a_board_move_during_the_wait_is_merged_again_with_the_marked_tests(on_github, monkeypatch):
    fx = on_github
    moving(fx, lambda: fx.records({"board/state/tl.md": "moved\n"}))
    marked = []
    monkeypatch.setattr(mt, "run_marked_tests", lambda path, sha, base: marked.append(sha) or "2 passed")
    assert fx.go() == mt.EXIT_OK
    merged, checked = fx.origin_main(), fx.github.sha or ""
    message = git(fx.remote, "log", "-1", "--format=%B", merged)
    assert marked == [git(fx.remote, "rev-parse", merged + "^1")]
    assert "Marked tests on the new base: 2 passed" in message, message
    assert PAGE in message and ", commit " in message, message
    assert merged != checked
    nothing_left(fx)


def test_a_code_move_during_the_wait_is_exit_3(on_github):
    fx = on_github
    moving(fx, lambda: fx.records({"tools/race.py": "x = 1\n"}))
    assert fx.go() == mt.EXIT_PUSH_REJECTED
    assert git(fx.remote, "log", "-1", "--format=%s", fx.origin_main()) == "records"
    nothing_left(fx)


def test_a_verdict_withdrawn_during_the_wait_is_refused(on_github):
    fx = on_github
    fx.head = fx.branch("issue/tree", {"tools/code.py": "x = 1\n"})
    fx.records({"board/reviews/v.md": verdict_text("issue/tree", fx.head)})
    moving(fx, lambda: fx.records({"board/reviews/v.md": verdict_text("issue/tree", fx.head, "FAIL", must_fix=[1])}))
    with pytest.raises(mt.Refusal, match="refuse the merge"):
        fx.go()
    assert git(fx.remote, "log", "-1", "--format=%s", fx.origin_main()) == "records"
    nothing_left(fx)


def test_records_that_changed_on_their_own_branch_are_not_named_wrongly(on_github, monkeypatch):
    fx = on_github
    monkeypatch.setattr(mt, "records_before_push", lambda repo, built, *_a: built._replace(verdict_file="other.md"))
    not_merged(fx, "records changed during the wait")


# ------------------------------------------------------------------------------------- the flag


def test_the_flag_is_refused_with_a_local_branch(tmp_path):
    fx = Fixture(tmp_path)
    head = fx.branch("issue/tree", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    tm.refused(fx.run("issue/tree", head, extra=("--on-github", "--local-branch")), fx, before,
               "does not go with --local-branch")


def test_a_direct_call_cannot_publish_a_local_branch(on_github):
    fx = on_github
    with pytest.raises(mt.Refusal, match="does not go with --local-branch"):
        mt.merge(str(fx.main), "issue/tree", fx.head, BRIEF, local=True, on_github=True)
    assert fx.github.asked == [] and passing_on_origin(fx) == ""


def test_the_flag_is_refused_where_origin_is_not_on_github(tmp_path):
    fx = Fixture(tmp_path)
    head = fx.branch("issue/tree", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    tm.refused(fx.run("issue/tree", head, extra=("--on-github",)), fx, before, "one repository on github.com")
    assert passing_on_origin(fx) == ""


def test_the_flag_is_refused_with_a_projects_own_required_check(tmp_path, monkeypatch, clock):
    # should the refusal break: no real wait and no real question
    monkeypatch.setattr(mg, "Asker", lambda _say: pytest.fail("GitHub was asked"))
    config = json.loads(json.dumps(tm.REAL_CONFIG))
    config["required_check"] = ["{python}", "-c", "pass"]
    fx = Fixture(tmp_path, config=config)
    for key, value in tm.IDENT.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(mt, "github_origin", lambda repo: ("o", "r"))
    head = fx.branch("issue/tree", {"docs/new.md": "new\n"})
    before = fx.origin_main()
    with pytest.raises(mt.Refusal, match="names its own required_check"):
        mt.merge(str(fx.main), "issue/tree", head, BRIEF, on_github=True)
    assert fx.origin_main() == before and passing_on_origin(fx) == ""


@pytest.mark.parametrize("url", [
    "git@github.com:o/r.git", "ssh://git@github.com/o/r", "https://github.com/o/r.git", "https://github.com/o/r/",
    "https://user@github.com/o/r",
])
def test_a_github_url_names_its_repository(url):
    assert mg.github_repo(url) == ("o", "r")


@pytest.mark.parametrize("url", [
    "https://example.com/o/r", "https://github.com.example.com/o/r", "git@example.com:o/r", "/tmp/remote.git",
    "http://github.com/o/r", "https://github.com/o", "https://github.com/o/r/x", "https://github.com/../r",
    "git@work-alias:o/r",
])
def test_another_url_is_not_github(url):
    assert mg.github_repo(url) is None


def test_every_url_of_origin_must_be_that_one_repository(tmp_path):
    fx = Fixture(tmp_path)
    repo = str(fx.main)
    git(fx.main, "remote", "set-url", "origin", "https://github.com/o/r.git")
    assert mt.github_origin(repo) == ("o", "r")
    git(fx.main, "remote", "set-url", "--push", "origin", "git@github.com:o/r.git")
    assert mt.github_origin(repo) == ("o", "r")
    for other in ("git@github.com:o/other.git", str(fx.remote)):
        git(fx.main, "remote", "set-url", "--push", "origin", other)
        with pytest.raises(mt.Refusal):
            mt.github_origin(repo)


def test_the_names_the_tool_looks_for_stand_in_the_workflow():
    text = (TOOLS.parent / mg.WORKFLOW).read_text(encoding="utf-8")
    assert "'%s'" % mg.LAST_JOB in text
    assert "      - 'issue/**'\n" in text and mt.PASSING_PREFIX.startswith("issue/")
