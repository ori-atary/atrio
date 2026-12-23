---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-parts
head: f2c062aabf9c309252af76baf51d5a10ee046596
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS** on head `f2c062aabf9c309252af76baf51d5a10ee046596`. The branch still points there. There is no must-fix and one nice-to-have.

## What this change does
- **S1:** a test's name is now written only once the test has finished, not after its setup.
- **N1:** part 1 runs its tests first and then lists all tests, even when its own tests failed.
- **N2:** two new tests hold the order in part 1 and the wiring of the last job.
- **N3:** `docs/adopting.md` names the tool and its tests.

**Stage 1: pass.** The change is small, sits in the right place and stays inside the contract's paths. Class high is right.

## Are the first review's findings mended?
I undid each code mend in my own copy of the head and ran `tools/test_check_parts.py` each time.

| Finding | Mended | With the mend undone |
|---|---|---|
| S1: unfinished test counted as run | Yes | `2 failed, 12 passed`: both cases of `test_a_test_that_ends_the_run_and_exits_green_did_not_run` |
| N1: listing order | Yes | `1 failed, 13 passed`: `test_part_1_lists_the_tests_after_it_ran_its_own` |
| N1: the listing's `always()` | Yes | `1 failed, 13 passed`: the same test |
| N2: the last job's `if`, `needs`, or "Every part is green" step (three separate runs) | Yes | `1 failed, 13 passed` each time: `test_the_last_job_waits_for_the_parts_and_is_red_when_one_is_not_green` |
| N3: file tree | Yes, two true lines | No test; it is documentation |

## Listing after part 1's tests
**Can it hide a test?** Not through one fault. Each part has its own checkout, so the other parts still run what part 1 may have changed. I tried this on a tiny suite in two parts, each in its own folder:

| Case | Last job |
|---|---|
| A part 1 test deletes a test file | Red: "ran and is not in the list of tests" |
| A part 1 test adds a test file | Red: "did not run" |
| A part 1 test breaks a file, so the listing exits 2 | Red, as in the first case; part 1 is red too |
| A test's teardown ends the process with exit 0 | Red: "did not run" |

A test stays hidden only if two things go wrong together: the cut drops it from every part, and a part 1 test also removes it before the listing.

**Can a failed listing leave the last job green?** No.
- pytest writes a shortened `all.txt` even when a file cannot be collected. The step then exits 2, part 1 is red, and "Every part is green" turns the last job red.
- If the listing process dies with exit 0, there is no `all.txt`, and the job is red with "no list of the tests that exist".

**On GitHub:** in run 51331820824, the names that ran equal the listed names on all three systems, 6283 each. Against the earlier head's list, made before the tests ran, the only difference is this round's 4 new tests.

## Contract
| Line | Result | Evidence |
|---|---|---|
| Ensures 1: times by file | Met | The full table now stands in `lanes.md` on `main`. |
| Ensures 2: parts side by side | Met | The cut and the matrix are unchanged in this round. |
| Ensures 3: last job compares names | Met | The S1 gap is closed; see the cases above. |
| Ensures 4: one test left out is red | Met, from the first review | Run 51316982490. The comparison is unchanged. |
| Ensures 5: times before and after | Met, from the first review | At this head the whole run took about 8.4 minutes. |
| Every test still runs | Holds | The name comparison above. |
| No secret, read rights only | Holds | `permissions: contents: read` is unchanged. |
| Plugins job unchanged | Holds | This round does not touch it, and its three jobs are green. |
| A red test shows its name | Holds | The naming step is unchanged. A file that cannot be collected now reaches it in part 1 too (by reading). |

I saw no change to the contract's text, but I did not compare its earlier versions.

## Must fix
None.

## Should fix
None.

## Nice to have
**N1. No test holds the comparison step itself.** `tools/test_check_parts.py`, `test_the_last_job_waits_for_the_parts_and_is_red_when_one_is_not_green`.
- **Problem:** I replaced `run: python tools/check_parts.py "$RUNNER_TEMP/reports"` in the last job with `run: "true"`, and got `14 passed`. Adding `continue-on-error: true` to that job also gave `14 passed`. After either edit, a left-out test would no longer turn the check red.
- **Smallest fix:** assert that the `run:` line is in the job and that `continue-on-error` is not.
- **Cost of skipping:** a later edit could switch the proof off unnoticed. The head itself is right, so this can go to the backlog.

## Tests
- The four named test files, on an export of the head: `22 passed in 102.54s`.
- 9 edits to my copy: 6 undid a mend and all were caught. The other 3 passed: the two in N1, and `|| true` on the listing. That last one is harmless in the cases I tried, because the name comparison or a red part still catches it.
- 8 cases on the tiny suite, including a plain one with no fault. A skipped test and a failed setup still count as run.
- GitHub run 51331820824 at this exact head: all 15 jobs green on the first attempt.
- I found no personal data, machine path, secret or new dependency in this round's changes or commit messages.

## Assumed
- The CEO's go for `.github/workflows/check.yml`, a CEO-gated path, is recorded for this head before the merge.
- GitHub treats `always()`, `!cancelled()` and `needs.suite.result` as it documents.

## Not checked
- The full suite on this PC, as ordered.
- A real GitHub run with a failed listing or a red test in a part.
- "Re-run failed jobs" on GitHub.
- The rest of `main...<head>` beyond the tool, the workflow and the lines in `docs/` that mention them. I rely on the first review for it.

I changed nothing in the repository.
*Added by the Team lead:* no compaction in the reviewer's transcript.
