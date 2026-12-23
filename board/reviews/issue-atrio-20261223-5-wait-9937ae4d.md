---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-wait
head: 9937ae4d207b4eac0eb8b13adef0439fb26e9391
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

The first of two reviews: the whole change.

**Verdict: PASS-WITH-MINORS**, at head `9937ae4d207b4eac0eb8b13adef0439fb26e9391` (`origin` still has the branch there). I read only `f2c062aa..9937ae4d` and the code it connects to.

## Must fix
None.

## Should fix

**S1. `docs/merge-tool.md` keeps three sentences that the flag makes untrue** (ensures 9).
- **Lines 327-328:** "The only thing a refusal changes is the fetched remote-tracking refs". With `--on-github`, a refusal after the push has already made the merge commit public and started a run on GitHub.
- **Line 637:** "Exit 3 and exit 5 changed nothing". The same applies to exit 3.
- **Lines 657-658:** the merge commit names "the suite's literal result line". With the flag it names GitHub's check and the passing branch, with no test count. `docs/status-record.md` takes its count from that message.
- **Fix:** one clause at each place.
- **Cost of skipping:** a reader trusts the "Every refusal" section and thinks a refused run published nothing.

**S2. The tests GitHub skips are not listed by name** (ensures 8).
- The page says "there were five" and gives only the kinds of reason.
- It also says the tests marked `needs_claude` run here, but not that no real test carries that marker today. That step currently selects nothing.
- By reading every skip in the source, I find the same five that `docs/status-record.md` lists as skipped on this PC. They are three file names git refuses, one case-sensitive disk test and one lone-backslash test. So I see no test lost, and this is not a must-fix.
- **Fix:** put the five names in the lane file or the page, and say the marker is unused today. If the worker's report already names them, copy them over.

## Nice to have

- **N1. `tools/merge.py`, `run_tests_github_skips`:** a marked test that skips itself here is refused as "failed here ... (exit 0): 1 skipped". I reproduced this. Today's suite accepts such a skip. It is the safe direction, but the message is wrong and comes only after the whole wait. No test is marked today.
- **N2. `tools/merge_github.py`, `wait`:** nothing is printed while it waits out GitHub's limit, which can last almost an hour. This will happen: this address's limit was already used up when I asked (HTTP 403, "API rate limit exceeded"). One line saying how long it waits would do.
- **N3. The page says "at most 25 questions in an hour".** My worst case gave 30: a green run whose jobs cannot be read near the end. That is still half the limit.
- **N4. Three gaps in the tests.** The code is right in each case, but these changes left the tests I ran for them green:
  - writing the passing branch down only after its push;
  - judging when one of two runs has finished (this would refuse, not merge);
  - removing the look at the tree after the local tests.
- **N5. `test_the_flag_is_refused_with_a_projects_own_required_check` has no stand-in for GitHub or the clock.** If that refusal ever breaks, the test really sleeps and asks the real API, for about 11 minutes. I had to end it.
- **N6. A stale local tracking ref stays** when the passing branch was already gone from `origin`. The main checkout has one now: `refs/remotes/origin/issue/candidate-try-wait-green`. It is harmless.

## What this change does
`--on-github` makes the merge commit first and pushes it to `issue/candidate-<slug>`. It waits for the public check of exactly that commit, then pushes the same commit to `main`. The passing branch is deleted at the end. Without the flag, the suite runs on this PC as before.

**Stage 1: pass.** It meets the brief's aim of merging without loading this PC. The separate module keeps `merge.py` plain, the size fits the task, and class high is right.

## The contract

| Ensures | Result | Evidence |
|---|---|---|
| 1. The flag and its refusals | Met | Tests for all three refusals. Without the flag, the only differences are the clean-up of a written-down branch and one time-out message |
| 2. Earlier checks first, exact commit | Met | `build` runs before the push. `main` equals the commit GitHub was asked about. The message names GitHub |
| 3. What green means | Met | I removed ten of its conditions one at a time, and a test failed each time |
| 4. No sign-in, few questions | Met | Only two plain headers are sent. At most 30 questions an hour (N3) |
| 5. GitHub silent or no end | Met | One sentence that names the spare way |
| 6. The passing branch | Met | Real processes: Ctrl+C and a red check delete it. After `kill -9` the next run removes it. A foreign branch is left alone |
| 7. `main` moved | Met | Board move: merged again with the marked tests. Code move: exit 3. Withdrawn verdict: refused |
| 8. Skipped tests by name | Partly met | See S2 |
| 9. The page | Mostly met | It says what could slip through. See S1 |

**Invariants:**
- No condition for `main` is weaker, beyond the PC-only faults the page names.
- The exit codes are unchanged, and there is no new dependency.
- The lock holds through the wait: a second run got exit 5.
- I saw no change to the contract.

**The copy under `skills/`** is needed, because `test_skill_copy.py` requires it, and it is identical (same blob). With the flag it refuses in one plain sentence, since it has no `merge_github.py` beside it.

**Repository rules:** no governing or CEO-gated path is touched, `check_parts.py` is unchanged, and I found no machine path or secret in the diff or the commit messages.

## Evidence
- **Public check, run 51411290555:** its page shows Success at this head, in 10m 29s.
- **Linux container:** `85 passed, 2 warnings in 144.00s` for `tools/test_merge_github.py` and `tools/test_skill_copy.py`.
- **22 parts undone one at a time:** 18 were caught by a test, 3 survived (N4), and 1 I ended by hand (N5).
- **Real-process runs** with a stand-in for GitHub: kill, busy second run, Ctrl+C, red check, SIGTERM, the copy under `skills/`, and the merge message.
- **`origin` has no `issue/candidate*` branch left.**

## Assumed
- The real try on GitHub (run 51408593831) went as the lane file says.

## Not checked
- The names of the tests skipped in a real GitHub run; the logs were not read.
- The jobs of run 51411290555 through the API, because the limit was used up; I read only the run's web page.
- Anything run on Windows by me, including Ctrl+C there.
- `tools/test_merge.py` and the full suite; I relied on the public check for both.
- The second reviewer's question, beyond what the contract needed.

## For the record
- `lanes.md` holds the lane states below the contract, so I saw them although the brief said not to read them. My findings do not rest on them.
- The guard refused two of my commands: a `git checkout` in a container script, and a clean-up of my scratch folder. I cloned the bundle as the brief says, and left my files in `<scratchpad>` and `/work/reviewwait1`.

*Added by the Team lead:* no compaction in the reviewer's transcript.
