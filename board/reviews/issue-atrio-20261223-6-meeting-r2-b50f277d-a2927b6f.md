---
brief: atrio-20261223-6
branch: issue/atrio-20261223-6-meeting-r2
head: b50f277d5775ac5bb4ded546697ae02749a7c8d7
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a2927b6ffa917a935
---
**No must-fixes. The verdict on 49ef4708 holds at this head.** Stage 1: pass; the one new line is in the right place and class standard fits.
- **Minors carried over:** the two should-fixes and three nice-to-haves of the review at 49ef4708 are still open, because that code is unchanged.
- **New nice-to-have** (`skills/roadmap-page/scripts/test_roadmap_page.py:507`): by reading, nothing holds the "fail, not skip" choice. If that line became a plain `pytest.skip`, the listed entry would stay `'not node'` and `tools/test_known_skips.py` would stay green. Smallest fix: one test that hides node, sets `ATRIO_PUBLIC_CHECK` and expects a failure. Cost of skipping: a later edit could turn these tests into silent skips on GitHub.

**Same change: yes.** `git range-diff` from both merge-bases (5da3b3cc, 5c3ac6d9) marks all six commits `=`. The two diffs of `skills/roadmap-page` have the same patch-id, and every file there is identical at both heads. The only addition is one line in `tools/test_known_skips.py`.
**What main took in since: nothing that changes what the branch does.** Main did not touch `skills/roadmap-page`, `conftest.py` or `pytest.ini`. It changed the workflow, the installer, and the merge, spend and check-parts tools. The workflow now cuts the suite into parts, test by test; the page tests use only their own temporary folder. Main's two files since the merge-base are board files, and a trial merge has no conflict.
**The added line: right and honest.** It names the file, the function `draw`, `skip` and the condition `not node`, as the list's own reader finds them. On main, `.github/workflows/check.yml:50` sets `ATRIO_PUBLIC_CHECK: '1'` for the whole `suite` job, the only job that runs these tests. That job installs no node itself and relies on the runner's own, so a runner without node turns red.
**Tests, on an export of the head:** `tools/test_known_skips.py`: `2 passed in 0.78s`. `test_roadmap_page.py`: `179 passed in 8.87s`, none skipped.
**Node hidden from PATH:** without the variable, `136 passed, 43 skipped`; with `ATRIO_PUBLIC_CHECK=1`, `43 failed, 136 passed`.
**Repository rules:** no machine path, personal data or co-author line found in the added lines or commit messages; no new dependency, no governing path.
**Assumed:** the review at 49ef4708 is sound; I did not judge the page's code again.
**Not checked:** the public run at this head (the TL reads it), any browser (none was started), and the full suite.