---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-parts
head: 071edd0bdcb4603e868b06d4bc418be3c1297793
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS** on `071edd0bdcb4603e868b06d4bc418be3c1297793`. There is no must-fix. The branch has moved past this commit to `f2c062aabf9c309252af76baf51d5a10ee046596`. That later commit adds two lines to `docs/adopting.md`, a docs-class path, and does not change the verdict.

## What this change does
- **Parts:** the public check runs each system's suite in parts on separate machines, five on Windows and three each on Ubuntu and macOS. `tools/check_parts.py` cuts them by one rule, every N-th test of the sorted names.
- **Last job:** `suite (every test, once)` compares the names of finished tests with a separately collected list. It is also red when any part is not green.

**Stage 1: pass.** It is one small tool plus the workflow, inside the contract's paths. Class high is right.

## Can the check be green when it should not be?

| Case | Result | Basis |
|---|---|---|
| A test did not run | Red | Injected into real reports. Also run 51316982490: all 11 parts green, last job red, the left-out test named on all three systems |
| A test ran twice, in one part or in two | Red | Injected |
| A part, or a whole system, left no report | Red | Injected |
| The list of tests is missing or shortened | Red | Injected |
| A test ends the process with exit 0 | Red, "did not run" | The commit's own test, both forms |
| A test failed | Red: the part exits non-zero, then "Every part is green" fails | By reading; no real run shows it |
| A part is skipped or cancelled, the run is not | Red: `needs.suite.result` is not `success` | By reading |
| The whole run is cancelled | Not green | Run 51316558779: run and last job both read `cancelled` |

**One limit:** the last job compares names, not outcomes. A failed test is caught only through its part's exit code. A process that forced exit 0 after its last test finished would hide a failure. The old check had the same limit, and no Python file at this commit does that outside the tiny suites in `tools/test_check_parts.py`. It is not a finding.

## Does it still mean the same for a merge?
Yes.
- **Same tests, same outcomes:** I compared the reports of run 51331820824 with the run before the cut, 51309840681. On each system all 6269 old tests are there with the same outcome. The 14 new ones are all in `tools/test_check_parts.py`.
- **The merge tool is unchanged:** it does not read the public check and still runs its own suite.
- **The job names changed, and nothing on GitHub depends on them:** `main` has no required checks or rules there.

**Does that run speak for this commit?** `071edd0b` has no run of its own. Run 51331820824 is at `f2c062aa`, all 15 jobs green on the first attempt. The two commits differ only by those two documentation lines. The one test I found that reads that page's real text checks its release number, so I accept the run as evidence.

## Contract

| Line | Result | Evidence |
|---|---|---|
| Ensures 1: times by file | Met | The full table is in the lane file |
| Ensures 2: parts side by side, none by hand | Met | One rule; a test ties the matrix to the tool |
| Ensures 3: last job compares names | Met | The table above. At `071edd0b`, its tool on the real reports gives 6283 tests, each once, per system |
| Ensures 4: a left-out test is red | Met | Run 51316982490; its number is in the lane file |
| Ensures 5: times before and after | Met | Longest job: Windows 1924 to 484 s, macOS 1084 to 410 s, Ubuntu 576 to 289 s. Suite from start to end: 1924 to 502 s |
| Every test still runs | Holds | The comparison above |
| No secret, read rights only | Holds | `contents: read` is unchanged |
| Plugins job unchanged | Holds | The diff does not touch it |
| A red test shows its name | Holds, by reading | The naming script changed only its report path |

The contract's text is the same as in the lane file's first commit, `edacb2c6`.

## Do the earlier findings hold at `071edd0b`?

| Finding | At this commit |
|---|---|
| First review S1: an unfinished test counted as run | Mended; names are written at teardown, and a test holds it |
| First review S2: times missing from the lane file | Done, on `main` |
| First review N1: listing before part 1's tests | Mended; the listing comes after them, with `always()` |
| First review N2: the last job's wiring untested | Mended for `needs`, `if` and the "Every part is green" step |
| First review N3: file tree in `docs/adopting.md` | **Still open here;** `f2c062aa` mends it |
| Second review N1: no test holds the comparison step | **Holds here;** see N1 below |

## Are the pages true?
Yes. The changed lines in `docs/adopting.md`, `docs/architecture.md` and `docs/status-record.md` match the workflow. The file tree in `docs/adopting.md` leaves out the new tool, which is an omission and not a false statement. "In parts since 2026-12-23" is true only if it merges today.

## Must fix
None.

## Should fix
None.

## Nice to have
- **N1. No test holds the comparison step.** `tools/test_check_parts.py`, `test_the_last_job_waits_for_the_parts_and_is_red_when_one_is_not_green`.
  - **Problem:** nothing in the file checks the line `run: python tools/check_parts.py "$RUNNER_TEMP/reports"`, or that `continue-on-error` is absent. A later edit could remove the comparison and the tests would still pass.
  - **Smallest fix:** assert both in that test.
  - **Cost of skipping:** the proof could be switched off unnoticed. It can go to the backlog.
- **N2. The file tree omission in `docs/adopting.md`.** `f2c062aa` already fixes it, so nothing is left to do.

## What I ran
- `tools/test_check_parts.py`, once, on an export of this commit: `14 passed in 13.34s`.
- The commit's `check_parts.py` on the real reports of run 51331820824 (exit 0), then 10 faults put into copies of them. All 10 were reported.
- Read-only questions to GitHub about the runs, jobs, reports and branch rules.
- I found no personal data, machine path, secret or new dependency in the diff or commit messages.
- My copies of the reports and my script are in `<scratchpad>/rev-071edd0b`. I changed nothing in the repository.

## Assumed
- GitHub treats `always()`, `!cancelled()` and `needs.suite.result` as it documents.
- The CEO's go is valid as recorded. `board/decisions/2026-12-23-go-check-in-parts.md` names this commit and `.github/workflows/check.yml`.

## Not checked
- The full suite, or any other test file, on this PC, as ordered.
- A real GitHub run with a failing test in a part, a failed listing, or "Re-run failed jobs".
- N1 by editing the workflow. I read the tests; the second review tried the edit at `f2c062aa`.
- The lane states and state files, as ordered. I only counted that the lane file holds the red run's number once.