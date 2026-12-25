---
brief: T-24
branch: issue/T-24-r2
head: ecb8745332c5a0bf09e971dccf5d72ece63aada5
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a8e73fc38033ca589
---
**What this change does:** `merge_github.Asker` replaces `ask`. It reads a one-line read-only token once per run and signs the questions to GitHub's API with it. With no usable file, or a refused token, it asks unsigned.
**Stage 1:** pass. Right file, no more than asked, class risky is right. The code holds under lens B; the FAIL rests on one sentence in the docs.

**Must fix**
1. `docs/merge-tool.md`, "Reading the answer": "With a read-only token the limit is the token's own" is false. GitHub counts the 5,000 an hour per user account, over all its tokens and signed-in programs.
   - How it fails: another program signed in to the same account uses the limit up and a merge waits. The reader makes a second token, as the text suggests, and nothing changes.
   - Fix: "the limit is that of the token's account, shared with everything else signed in to it". The first commit's message says the same.
   - Basis: my knowledge of GitHub's rate-limit docs, not looked up here (no outside address allowed). Please confirm. If I am wrong, this falls and the verdict is PASS-WITH-MINORS.

**Should fix**
2. `Asker.__call__`: a signed 403 that is about a limit but names no time is taken for a refused token. GitHub's docs, as I know them, allow this for the secondary limit and ask for at least a minute's wait.
   - Reproduction: a stand-in answers 403 with no limit headers. Base asks at 60, 210, 360 s; head at 60, 60, 210, 360 s.
   - Head also says "GitHub refused the read token", which is not so, and drops the token for the rest of the run. The docs' "a 403 that is not about the limit" does not hold for this case. No merge is judged wrongly.
   - Fix: read the 403's message before closing it. When it speaks of a rate limit, keep the token and wait, with no part of the body in any text.

**Nice to have**
3. The docs' line for scripts does not say that `Asker` returns the JSON object, raises `Limited` (with `.seconds`) or `Unread`, and never waits itself. The paragraph above it says "it waits".
4. `_say_limit` runs inside the `try`: a `say` that raises an `OSError` (closed output) is reported as `Unread`, as if GitHub had not answered.
5. No test on the branch lets the token run out in the middle of a wait, or at the jobs question. Mine did, and it works.

**The contract**
- Key result 1, limit of 5,000 shown: met on the stand-in (one line, once a run). The real address is the Team Lead's run.
- Key result 2, no file or a refused token runs as today with one line: met for no file, 401 and 403, at the start and mid-wait. Finding 2 is the exception in timing.
- Token in no message, log, error, record or test: met in what I ran (made-up token only); lens A judges it in full.
- Token to `https://api.github.com` only, not to a redirect's target: met; the tests fail without either rule.
- Common list: tests green in the parts I ran; "docs true" not met (1); merge and clean-up come later.
- Proof 2 (no file, empty, two lines, 401, redirect to another host, an error's text): each has a test.

**My scenarios** (29 cases, all passed; real HTTP stand-in on this machine, made-up clock)
- No file; 401 or 403 from the start; 401 mid-wait at the runs or the jobs question: right end, one "without signing in" line.
- Red job or red, cancelled or unfinished conclusion, signed and after a fallback: always NotGreen. A whole merge whose token ran out at the jobs question, with a red job: refused, nothing on `main`, passing branch gone.
- Token's limit used up for 1,200 s: next question 1,200 s later. Token refused, then the address limit used up for 900 s: 900 s waited. A limit past the hour: stops after one question.
- An answer that names no limit: green as normal, no limit line. 500, 404, garbage, a silent server, a redirect loop: NoAnswer after five questions, no hang.
- `Asker(print)(url)` from a script in another folder, as a process of its own: works as documented, limit said once.

**Rules taken out** (12, each in a copy): each made at least one test fail. Keep a refused token; 403 no refusal; limit as refusal; no fallback; an `Asker` per question; limit said each time; silent without a file; silent refusal; limit said when unsigned; redirected header; error left open; any address signed.

**Tests:** `test_merge_github.py` in parts, none failed: 55, 14, 14, 12 and 7 passed (parts overlap a little). Seven more ("a run of something else") passed in a call that then hit its two-minute limit.

**Linux and macOS, by reading only:** the config folder is found as in the repository's other tools; a folder in the file's place is an `OSError` and counts as no file. Nothing found.
**Assumed:** `wait` is called once per merge (read in `merge.py`), so one `Asker` serves the run.
**Not checked:** GitHub's real answers and docs; the public run of this head; the Team Lead's own script; the rest of `test_merge_github.py` (mostly the passing branch and URL shapes); the full suite; proxies and the other lens A ways.