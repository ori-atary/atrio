---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-parts
head: f5e8fd7c6a72c9e97df6653ca58ee1c8cb7d9cfe
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS** on head `f5e8fd7c6a72c9e97df6653ca58ee1c8cb7d9cfe`. The branch still points there. One contract line, Ensures 1, needs the TL to complete a record on `main` before recording this verdict (S2).

## What this change does
- The public check runs each system's suite in parts on separate machines: 5 on Windows, 3 each on Linux and macOS.
- `tools/check_parts.py` gives each part every N-th test of the sorted names.
- A last job, `suite (every test, once)`, compares the names that ran with a separately collected list. It is red on any difference, or when a part is not green.

**Stage 1: pass.** It follows the consult's parts 2 and 5. It sits in the workflow plus one small tool, as the contract allows, and class high is right.

**Load judged against:** 6279 tests on three systems, with 15 jobs per run.

## Contract
| Line | Result | Evidence |
|---|---|---|
| Ensures 1: times by file, in the lane file | **Held in part** | The measurement is real (run 51309840681). The lane file lists 5 of 50 files, plus totals. See S2. |
| Ensures 2: parts side by side, none chosen by hand | Held | One cutting rule for all systems. Parts hold 2093 tests each on Linux and macOS, and 1255 or 1256 on Windows. |
| Ensures 3: last job compares names, red on missing, twice or a part not run | Held, with one narrow gap (S1) | My injected faults, below. |
| Ensures 4: one test left out is red | Held | In run 51316982490 all 11 parts were green and only the last job was red. It named `tools/test_check_parts.py::test_the_program_exits_red` on all three systems. |
| Ensures 5: times before and after | Held | Longest job per system: Linux 576 to 317 s, Windows 1924 to 472 s, macOS 1084 to 440 s. Whole run: 32.1 to 8.3 min, or 14.7 min on the first attempt, when jobs started later. |
| Invariant: every test still runs | Held | I compared the reports of both runs. All 6269 old tests are there with the same outcome and the same skips; the 10 added are this lane's own. |
| Invariant: no secret or token, read only | Held | `permissions: contents: read` is unchanged. The new actions are GitHub's own `upload-artifact` and `download-artifact`. |
| Invariant: plugins job unchanged | Held | Text identical to `main`. |
| Invariant: a red test shows its name | Held | I ran the workflow's own script on reports with a red test and a setup error; both were named. No real GitHub run with a red test in parts exists yet. |

I saw no change to the contract's text, but I did not compare its earlier versions.

## Must fix
None in the head.

## Should fix
**S1. A test that never finished can count as run.** `tools/check_parts.py`, `_Ran.pytest_runtest_logreport`.
- **Problem:** the name is written after `setup`, before the test body runs. If the last test of a part ends the process with exit code 0, everything is green.
- **Reproduction:** a tiny suite of 7 passing tests plus `def test_zzz(): os._exit(0)`, in 3 parts. The parts exit `[0, 0, 0]` and `problems()` returns `[]`. `pytest.exit('x', returncode=0)` does the same.
- **Not a regression:** the old check would also have been green. No Python file at the head contains `os._exit(0)` or `pytest.exit(`.
- **Smallest fix:** `report.when == "teardown"`, plus one test. I tried it: the unfinished test is then missing from `ran.txt`, while skipped tests and setup errors are still written.
- **Cost of skipping:** the job's claim that every test ran has a hole.

**S2. The lane file lacks 45 of the 50 files' times.** `board/briefs/atrio-20261223-5/lanes.md`.
- **Problem:** Ensures 1 asks for all of them, and §5 makes an unmet ensures line a Must-fix. I did not fail the head for it, because the gap is in a board file on `main` that no commit on this branch can fix.
- **Smallest fix:** paste the table, ready at the reviewer's working folder (seconds, Windows / macOS / Linux).
- **Cost of skipping:** the full times exist only in GitHub artifacts, which expire.

## Nice to have
- **N1. A collection error is not named in part 1.** `.github/workflows/check.yml`, "List the tests that exist". That step fails first, so part 1 shows only "no junit report". The other parts do name the file. Fix: run the listing after the suite step with `if: always() && matrix.part == 1`.
- **N2. No test holds the last job's wiring.** `tools/test_check_parts.py` checks only the matrix. If `if: ${{ !cancelled() }}` were lost, a red part would skip the last job, and GitHub's required checks accept a skipped job. Fix: assert `needs: suite`, the `if`, and the `needs.suite.result` step.
- **N3. The file tree in `docs/adopting.md`** describes the other tools but not `check_parts.py` and its test. Fix: two lines.

## Can it be green although a test did not run?
| Case | Result |
|---|---|
| Part never reports, or a system is missing from the matrix | Red |
| File not collected | Red (exit 2) |
| Name differs between collection and run | Red, both names shown |
| Two tests with one name | Red, "ran more than once" |
| Empty part | Red (pytest exit 5) |
| Process dies mid-part with exit 0 | Red, unless it is the part's last test (S1) |
| "Re-run failed jobs" with an old report left over | Red by reading: the re-run part's own result still counts. Not tried on GitHub. |
| Run cancelled | Not green. In run 51316558779 the last job reads `cancelled`, not `skipped`. |

## Tests
- `tools/test_check_parts.py`, `test_public_check_triggers.py`, `test_docs_release_true.py` and `test_public_check_conftest.py`, on an export of the head: `18 passed in 58.76s`.
- 11 fault cases of my own on a tiny suite, one process at a time.
- GitHub run 51317644320 at this exact head: all 15 jobs green on both attempts.
- The changed pages in `docs/` are true of the workflow, and `facts.md`, `releases.md` and `merge-tool.md` hold no statement this makes false. I found no personal data, machine path or secret in the diff or commit messages.

## Assumed
- GitHub keeps an earlier attempt's artifacts when only failed jobs are re-run.
- The CTO writes the go record for `check.yml` at this head before the merge. The path is CEO-gated; the CEO's yes is CEO-2 in `board/decisions/2026-12-23-yes-to-seven-asks.md`.

## Not checked
- The full suite on this PC, as ordered.
- The other test files that mention the changed files (`test_atrio_templates.py`, `test_atrio_check.py`, `test_merge.py`, the rename tests). I rely on the GitHub run for them.
- The last job's raw log: `gh` would not print it. I used its annotations and the artifacts.
- Behaviour when several branches fill GitHub's 20 places.

**Independence:** my search for the contract also printed the lane states below it, which you had told me not to read. That is how I know what S2 says is recorded. The other results come from GitHub and my own runs.

*Added by the Team lead:* S2 was done before this record: the whole table stands in the lane file. No compaction in the reviewer's transcript.
