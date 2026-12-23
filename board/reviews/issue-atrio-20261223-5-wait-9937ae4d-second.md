---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-wait
head: 9937ae4d207b4eac0eb8b13adef0439fb26e9391
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

The second of two reviews: only the ways by which something unchecked could reach `main`.

**Second review, lane Wait, brief atrio-20261223-5: by which way could something unchecked reach `main`**

**Verdict: PASS-WITH-MINORS**
**Head read:** 9937ae4d207b4eac0eb8b13adef0439fb26e9391, only the difference from f2c062aabf9c309252af76baf51d5a10ee046596 and the code it connects to. The branch on origin is still at that head.

## Must fix
None. I found no way for a red, refused, withdrawn or different commit to reach `main`. I also found no way to delete a branch the tool did not push, or to send a sign-in. One narrow way for an untested test to pass is S1; the page names it, and it is not open at this head.

## Should fix
**S1. A future test that skips itself on GitHub for its own reason would run nowhere, and the merge would go through.** `tools/merge.py:1401`, `docs/merge-tool.md:177`.
- **How it fails:** only tests marked `needs_claude` run here. `check_parts.py` counts a skipped test as run, so the check stays green.
- **Reproduction:** in a throwaway repository, a branch held a test that is `assert False` under `skipif(os.environ.get('GITHUB_ACTIONS'))`. With the stand-in's green answer, `--on-github` returned 0 and `main` moved. The suite on this PC would have stopped it.
- **Why it is not a must-fix:**
  - Contract line 8 asks for a list from a real run, or the reason a test cannot run here, and the page gives both.
  - I read every skip condition at this head and found none that skips on GitHub's Windows machine but would run here.
  - The asks branch (`issue/atrio-20261223-4-asks1`) showed no new skip in my search, which left out the files that already hold skips.
- **Smallest fix:** one test that holds the suite's skip conditions against a short known list, so a new one must either carry the marker or be added on purpose.
- **Cost of skipping it:** the page's "there were five" goes out of date without anyone noticing.

## Nice to have
- **N1. Two absurd answers end in a traceback, not the plain sentence.** `tools/merge_github.py:74` and `:119`.
  - Very deeply nested JSON gives a RecursionError. The same run listed twice, once with no conclusion and once with `success`, gives a TypeError.
  - Both are safe: nothing was merged and the passing branch was deleted.
  - Fix: catch RecursionError, and sort by run number only.
- **N2. The refusal of `--on-github` with `--local-branch` stands only in `main()`.** `tools/merge.py:2033`.
  - By reading, a direct call `merge(..., local=True, on_github=True)` would publish a private branch's merge result. I found no such caller.
  - Fix: move the check into `_merge`.

## Each way tried

| Way | Result |
|---|---|
| Two runs: older one red or cancelled, newer green | refused |
| Two runs: older one green, newer still going | waits, then stops |
| Re-run begins between the two questions | refused |
| `action_required`, `stale`, `SUCCESS`, or success with status `waiting` | not green |
| Last job listed twice, or a name that only looks like it | refused |
| Red run of another branch beside our green one | ignored; ours merges, correctly |
| Another commit, event, workflow or fork; missing or skipped job; list not whole (paging) | refused (the lane's own tests, which I re-ran) |
| Answer cut short, empty, 204, or not a number | "did not answer", nothing merged |
| Redirect to a renamed repository | counts as no run |
| Redirect to another host | unreadable; no sign-in sent there |
| Verdict withdrawn after green, or during the re-merge | refused |
| Code moved on `main` after green, or was added and undone again | exit 3 |
| Passing branch overwritten or deleted by somebody | only our checked commit can merge; their branch stays |
| Killed at six points, from before the note to after the push to `main` | the next run cleans up and never reuses the old commit |
| Second run, same checkout | busy, with or without the flag |
| Second run, other checkout | refused; the first run's branch is untouched |
| A real lane named `issue/candidate-<slug>` | never overwritten or deleted, and can itself be merged |
| Note file edited to name a lane | nothing deleted |
| Origin rewritten by `insteadOf` or `pushInsteadOf`, or a second push address | refused |
| Sign-in: tokens in the environment, a `.netrc`, a password in origin's address | none sent, none printed |
| A merge message or commit that makes GitHub skip the check (by reading) | no run, so the tool stops |
| Changed workflow file on the branch (by reading) | needs the CEO's go; the last job must still be there and every job green |
| Reviewed branch moved or deleted on origin during the wait (by reading) | not looked at again, the same as today |

## Tests and evidence
- **My own tests:** 43 passed in the Linux container, against throwaway repositories. Some used a real local web server as the stand-in for GitHub.
- **The lane's new test file:** 79 passed there.
- **The two copies of `merge.py`:** equal.
- **Public check 51411290555:** completed with success for exactly this head, 15 of 15 jobs green. I gave GitHub's real answers for it to the module. It read them as green, and as "no run" for another branch or commit.
- **The real try, 51408593831:** its run and jobs also read as green. No `issue/candidate-` branch is on origin now.

My tests are in `<scratchpad>/reviewwait2/test_adv.py`.

## What I assumed
- GitHub's documented meaning of run and job states.
- Whoever can edit this PC's git settings is trusted, as today.

## What I did not check
- The contract point by point, the page as a whole, and undoing parts of the code: the first reviewer's work.
- Anything run on Windows. Kill and Ctrl+C there are by reading only.
- A real push, wait and delete of my own against GitHub.
- The names of the tests GitHub really skipped: its reports need a sign-in, so I rest on the code and the page.
- How GitHub treats skip words in a branch's earlier commits. At worst no run starts, and the tool stops.

## For the record
- The guard refused one of my commands because its script held a `git checkout`. I did not retry it; I used `git archive`, which my role names. So the head came into the container as an archive, not as a git bundle.
- GitHub's 60 unsigned questions for this address were already used up when I first asked. I waited for the reset. A merge run would have waited too, or stopped if the reset lay past its hour.

*Added by the Team lead:* no compaction in the reviewer's transcript.
