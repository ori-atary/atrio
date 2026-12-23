---
brief: atrio-20261223-5
branch: issue/atrio-20261223-5-wait
head: 8817faeee290a9e013b5a21812296b19f73b02b3
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---

**Verdict: PASS-WITH-MINORS**, at head `8817faeee290a9e013b5a21812296b19f73b02b3`. `origin` still has the branch there. I read only `9937ae4d207b4eac0eb8b13adef0439fb26e9391..8817faee` and the code it connects to. This replaces my provisional answer; the checks that waited are done.

## Must fix
None.

## Should fix
None.

## Nice to have
- **N1. The skip list claims a little too much** (`tools/test_known_skips.py:4`, `docs/merge-tool.md:189`: "every place the suite can skip", "a changed condition").
  - **How it fails:** each of these left the list's test green:
    - a changed helper behind a listed condition (`_bash()` returning nothing on GitHub);
    - `add_marker('skip')`, with the name as text;
    - a test defined only under an `if`;
    - `collect_ignore`.
  - None of these hides a test at this head.
  - **Fix:** name them in the docstring beside "returns early", and write "every written skip" on the page.
  - **Cost of skipping:** an author may trust the list for a case it cannot see.
- **N2. The advice to mark a test `needs_claude` stretches that marker** (`tools/test_known_skips.py:106-107`, `pytest.ini:7`).
  - **How it fails:** a test marked for another reason is skipped on all GitHub runners, and also on a computer without Claude Code, with the wrong reason given.
  - **Fix:** one sentence in `pytest.ini`.
- **N3. Any attribute named `.skip` counts, also in ordinary code.** A tool with `return args.skip` turned the check red. The message still says what to do, and there is no such case today.
- **N4. "At most 30 questions" holds for one run only** (`docs/merge-tool.md:156`). I counted 30 in the worst case with one run, and 35 with two runs of the same commit. Both are under 60. The comment at `tools/merge_github.py:20-21` still says 24 plus the jobs.
- **N5. A marked test that skips here passes unseen when another marked test passes.** This is by reading. Today's suite accepts a skip in the same way, so nothing is weaker, and no test is marked today.
- **N6. `docs/merge-tool.md:189` is 184 characters long**, in a page mostly wrapped at 120.

## What this change does
It answers the two reviews' minor points: true sentences on the page, small fixes in the tool, more tests, and a list that every new written skip must join.

**Stage 1: pass.** The size fits the task, and class high is right.

## The brief's questions
- **A new way to `main`, or a weaker condition:** none found. The tool's code changes are one message, one printed line, two safer error paths and one refusal moved deeper.
- **The road without the flag:** unchanged. The new check in `_merge` acts only when both flags are set.
- **A small effect of the moved refusal:** `--on-github --local-branch` now takes the run lock first. It can answer "busy" (exit 5), and it cleans up an old passing branch before it refuses. This is harmless.
- **The skip test:**
  - **Right at this head:** my own search found 30 real skip places, and the list has 30.
  - **Worth its size:** yes. It turned red for the second reviewer's kind of example (a skip on `GITHUB_ACTIONS`).
  - **Fair to an author:** yes. It prints the exact line to add or take out.
- **The page:** true, apart from the wording in N1 and N4. The five skipped tests it names are exactly the five in this head's Windows reports.

## Earlier points

| Point | Answer | Test fails with the fix undone |
|---|---|---|
| First S1, three untrue sentences | Answered | Page only |
| First S2, names of the skipped tests | Answered, matches the reports | Page only |
| First N1, "failed" for a skipped test | Answered | Yes |
| First N2, silent wait | Answered | Yes |
| First N3, 25 questions | Answered, see N4 | Page only |
| First N4, three test gaps | Answered | Yes, all three |
| First N5, the test that really waited | Answered | Yes, in 2.3 s with no real question |
| First N6 | Left out on purpose | Not applicable |
| Second S1, a test that runs nowhere | Answered for written skips, see N1 | Yes: 6 of 6 changed skips caught |
| Second N1, two tracebacks | Answered | Yes, both |
| Second N2, refusal only in `main()` | Answered | Yes, two tests |

## The contract
- **Ensures 1, 4, 5 and 6:** met. This round's changes there are tested.
- **Ensures 2, 3 and 7:** still met. Their logic is unchanged, except that runs are now sorted by number only.
- **Ensures 8:** met now; it was partly met before.
- **Ensures 9:** met, with the wording points above.
- **Invariants:** no weaker condition, no changed exit code apart from the "busy" case above, and no new dependency. The lock is still held through the wait.
- **The contract itself:** I saw no change to it.
- **Repository rules:** no governing path is touched. The two copies of `merge.py` are identical. I found no machine path or secret in the diff or the commit messages.

## Evidence
- **Public check 51421518235:** success for exactly this head, 15 of 15 jobs. Its Windows reports show 6371 tests, 0 failures, 0 errors and 5 skipped.
- **Linux container, at the head:**
  - `tools/test_known_skips.py`: `2 passed in 0.64s`
  - `tools/test_skill_copy.py`: `6 passed, 2 warnings in 2.38s`
  - `tools/test_merge_github.py`: `86 passed, 2 warnings in 74.44s`
- **Nine fixes undone one at a time:** each made its test fail, for the right reason.
- **Eleven edits tried against the skip list:** six changed skips caught, four gaps confirmed (N1), one false alarm (N3).

## Assumed
- The public check's reports are what its runners really ran.

## Not checked
- `tools/test_merge.py` and the full suite by me; I rely on the public check.
- Anything run on Windows by me.
- A real push, wait and delete against GitHub.
- The "busy" answer with both flags set; that is by reading only.

## For the record
- **I overlapped with another lane's tests.** The container was free when I looked before my first batch. When my second batch started, that lane's `tools/test_atrio_task.py` was running. My script listed it but did not stop, so my short checks (about 10 seconds) ran beside it. If one of its timing tests failed then, that may be why.
- I downloaded the run's reports with the signed-in `gh`, into `<scratchpad>/reviewwait3`; your brief named only the run's page. I sent no unsigned question to GitHub's API.
- `lanes.md` holds the lane states below the contract, so my search showed them to me. My findings do not rest on them.
- My files are still in `<scratchpad>/reviewwait3` and `/work/reviewwait3`. No process of mine is running.

*Added by the Team lead:* no compaction in the reviewer's transcript.
