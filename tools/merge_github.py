"""What GitHub's public check says about one commit, for `tools/merge.py --on-github` (docs/merge-tool.md, "The check
on GitHub").

`wait` returns only when every run of `.github/workflows/check.yml` for exactly that commit and branch, started by a
push, is completed with success, and so is each of its jobs, the last one among them. Everything else raises: NotGreen
for a check that ended otherwise, NoAnswer when GitHub did not say in time. The questions go to GitHub's public API
through `Asker`: with this machine's read-only token when it has one, else without signing in. The standard library
only.
"""
import http.client
import json
import os
import re
import time
import urllib.error
import urllib.request

API = "https://api.github.com"
WORKFLOW = ".github/workflows/check.yml"
# The job that holds the tests that ran against the tests that exist (tools/check_parts.py).
LAST_JOB = "suite (every test, once)"
# In Claude Code's config folder: one line, a token that may only read what is public.
TOKEN_FILE = os.path.join("atrio", "github-read-token.txt")
# Seconds. GitHub allows 60 unsigned questions an hour for one address, shared with every other reader there: one
# question in 150 s is at most 24 an hour, plus one for each run's jobs.
FIRST_ASK = 60
ASK_EVERY = 150
ASK_TIMEOUT = 30
NO_RUN_LIMIT = 900  # no run for this commit after so long: none is coming
WAIT_LIMIT = 3600  # no end after so long, from the push
SILENT_LIMIT = 5  # this many questions in a row without a readable answer
sleep, clock = time.sleep, time.monotonic

_URL = re.compile(r"(?:https://(?:[^/@\s]+@)?github\.com/|git@github\.com:|ssh://git@github\.com/)"
                  r"([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?")


class NotGreen(Exception):
    """The check ended, and not green."""


class NoAnswer(Exception):
    """GitHub gave no verdict in time."""


class Unread(Exception):
    """One question got no answer that can be read."""


class Limited(Exception):
    """GitHub's limit on questions is used up for `seconds`."""

    def __init__(self, seconds):
        super().__init__("GitHub's limit of questions is used up for %d s" % seconds)
        self.seconds = seconds


def github_repo(url):
    """(owner, name) of a remote's URL on github.com, or None."""
    found = _URL.fullmatch(url)
    if not found or {found.group(1), found.group(2)} & {".", ".."}:
        return None
    return found.group(1), found.group(2)


def _read_token():
    """This machine's read-only token, or None when the file is not one line that can stand in a header. The shape is
    checked here because the standard library's own error for a bad header holds the header's text."""
    folder = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")
    try:
        with open(os.path.join(folder, TOKEN_FILE), encoding="utf-8-sig") as handle:
            found = re.fullmatch(r"[ \t]*([!-~]{1,1000})[ \t]*\n?", handle.read(4096))
    except (OSError, ValueError):
        return None
    return found.group(1) if found else None


class Asker:
    """Asks GitHub's API, for one run of a tool: `ask = Asker(say)`, then `ask(url)` for each question. The token is
    read once, here, and no text that `say` gets or an exception holds may come from it."""

    def __init__(self, say):
        self._say = say
        self._limit_said = False
        self._token = _read_token()
        if self._token is None:
            say("no GitHub read token that can be used on this computer: GitHub is asked without signing in")

    def __call__(self, url):
        """One GET: the JSON object it answers. Raises Limited or Unread."""
        request = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                                       "User-Agent": "atrio-merge-tool"})
        signed = self._token is not None and url.startswith(API + "/")
        if signed:
            # unredirected: urllib hands every other header on to the target of a redirect, whatever its host
            request.add_unredirected_header("Authorization", "Bearer " + self._token)
        try:
            with urllib.request.urlopen(request, timeout=ASK_TIMEOUT) as answer:
                signed = signed and answer.url == url  # past a redirect the question went on without the token
                headers = answer.headers if signed else None
                body = answer.read()
            data = json.loads(body.decode("utf-8"))
        except urllib.error.HTTPError as exc:
            signed = signed and exc.url == url
            wait_for = _limit_seconds(exc)
            about_limit = wait_for is not None or _speaks_of_a_limit(exc)
            exc.close()  # left open, Python may print a warning with its text, which can hold what the server sent
            if signed and (exc.code == 401 or exc.code == 403 and not about_limit):  # 403: the owner's rules, too
                self._token = None
                self._say("GitHub refused the read token (HTTP %d): GitHub is asked without signing in" % exc.code)
                return self(url)
            if signed:
                self._say_limit(exc.headers)
            if wait_for is not None:
                raise Limited(wait_for) from None
            raise Unread("HTTP %d" % exc.code) from None
        except (OSError, http.client.HTTPException, ValueError, RecursionError) as exc:  # recursion: deep nesting
            cause = getattr(exc, "reason", None)  # only a name: the text may hold what the server sent
            raise Unread(type(cause if isinstance(cause, Exception) else exc).__name__) from None
        if signed:
            self._say_limit(headers)
        if not isinstance(data, dict):
            raise Unread("the answer is not an object")
        return data

    def _say_limit(self, headers):
        """Say once which limit GitHub's answer names."""
        limit = headers.get("X-RateLimit-Limit") or ""
        if not self._limit_said and re.fullmatch("[0-9]{1,9}", limit):
            self._limit_said = True
            self._say("GitHub is asked with the read token; its answer names a limit of %s questions an hour" % limit)


def _speaks_of_a_limit(error):
    """Whether a 403's own words are about a limit. GitHub's second limit, on too many questions at once, may name no
    time: the token is good then, and the next question comes no sooner than any other."""
    try:
        return b"rate limit" in error.read(65536).lower()
    except (OSError, http.client.HTTPException, ValueError):
        return False


def _limit_seconds(error):
    """How long a 403 or 429 says to wait, or None when it is not about the limit."""
    if error.code not in (403, 429):
        return None
    try:
        after = error.headers.get("Retry-After")
        if after is not None:
            return max(int(after), 1)
        if error.headers.get("X-RateLimit-Remaining") == "0":
            return max(int(error.headers.get("X-RateLimit-Reset")) - int(time.time()), 1)
    except (TypeError, ValueError):
        return None
    return None


def _listed(payload, key):
    """The list under `key`, whole: a second page would hide a red entry."""
    items = payload.get(key)
    if not isinstance(items, list) or payload.get("total_count") != len(items) or not all(
            isinstance(item, dict) for item in items):
        raise Unread("the list of %s is not whole" % key)
    return items


def runs_of(payload, full_name, sha, branch):
    """The runs of the workflow that a push of `sha` to `branch` started: [(id, completed, conclusion)]."""
    found = []
    try:
        for run in _listed(payload, "workflow_runs"):
            if (run["head_sha"] == sha and run["head_branch"] == branch and run["event"] == "push"
                    and run["path"].split("@")[0] == WORKFLOW
                    and run["repository"]["full_name"].lower() == full_name.lower()
                    and run["head_repository"]["full_name"].lower() == full_name.lower()):
                if not isinstance(run["id"], int):
                    raise Unread("a run without a number")
                found.append((run["id"], run["status"] == "completed", run["conclusion"]))
    except (KeyError, TypeError, AttributeError):
        raise Unread("a run lacks what tells whose it is") from None
    return sorted(found, key=lambda run: run[0])  # by number only: one listed twice must not compare the rest


def bad_jobs(payload, run_id, sha):
    """What keeps this run's jobs from being green, as words; empty when every job succeeded and the last one is
    among them."""
    jobs = _listed(payload, "jobs")
    if not all(job.get("run_id") == run_id and job.get("head_sha") == sha and isinstance(job.get("name"), str)
               for job in jobs):
        raise Unread("the jobs are not this run's")
    bad = ["%s (%s)" % (ascii(job["name"]), ascii(job.get("conclusion")))
           for job in jobs if job.get("status") != "completed" or job.get("conclusion") != "success"]
    if [job["name"] for job in jobs].count(LAST_JOB) != 1:
        bad.append("the job %s is not among its jobs exactly once" % ascii(LAST_JOB))
    return bad


def wait(owner, name, sha, branch, say):
    """Wait for the public check of `sha`, pushed as `branch`. Returns the run's page when it is green."""
    repo = "%s/%s" % (owner, name)
    runs_url = "%s/repos/%s/actions/workflows/check.yml/runs?head_sha=%s&branch=%s&event=push&per_page=100" % (
        API, repo, sha, branch)
    ask = Asker(say)
    start = clock()
    delay, silent, seen = FIRST_ASK, 0, None
    while True:
        sleep(max(min(delay, start + WAIT_LIMIT - clock()), 0))
        delay = ASK_EVERY
        none_there = False  # only a list that was read and holds no run of ours may say that no run is coming
        try:
            runs = runs_of(ask(runs_url), repo, sha, branch)
            none_there = not runs
            if runs:
                page = "https://github.com/%s/actions/runs/%d" % (repo, runs[-1][0])
                if seen != page:
                    say("GitHub's check runs: %s" % page)
                    seen = page
                if all(completed for _id, completed, _c in runs):
                    return _judge(repo, sha, runs, ask)
            silent = 0
        except Limited as limit:
            if clock() + limit.seconds >= start + WAIT_LIMIT:
                raise NoAnswer("%s, past the %d minutes the tool waits" % (limit, WAIT_LIMIT // 60)) from None
            delay = max(limit.seconds, ASK_EVERY)
            say("%s; the tool asks again in %d s" % (limit, min(delay, start + WAIT_LIMIT - clock())))
        except Unread as exc:
            silent += 1
            if silent >= SILENT_LIMIT:
                raise NoAnswer("GitHub did not answer %d times in a row (%s)" % (silent, exc)) from None
        if not seen and none_there and clock() - start >= NO_RUN_LIMIT:
            raise NoAnswer("GitHub started no check for %s within %d minutes" % (sha, NO_RUN_LIMIT // 60))
        if clock() - start >= WAIT_LIMIT:
            raise NoAnswer("GitHub's check did not end within %d minutes%s" % (
                WAIT_LIMIT // 60, " (%s)" % seen if seen else ""))


def _judge(repo, sha, runs, ask):
    """The page of the newest run when every run is green; NotGreen with the failed jobs and the page otherwise."""
    for run_id, _completed, conclusion in runs:
        page = "https://github.com/%s/actions/runs/%d" % (repo, run_id)
        jobs_url = "%s/repos/%s/actions/runs/%d/jobs?filter=latest&per_page=100" % (API, repo, run_id)
        try:
            bad = bad_jobs(ask(jobs_url), run_id, sha)
        except (Unread, Limited) as exc:
            if conclusion == "success":
                raise  # asked again with the runs: a green run whose jobs cannot be read is not green yet
            bad = ["its jobs could not be read: %s" % exc]
        if conclusion != "success" or bad:
            raise NotGreen("GitHub's check of %s is not green: the run ended %s; %s; %s" % (
                sha, ascii(conclusion), "jobs not green: %s" % ", ".join(bad) if bad else "no job is named red",
                page))
    return "https://github.com/%s/actions/runs/%d" % (repo, runs[-1][0])
