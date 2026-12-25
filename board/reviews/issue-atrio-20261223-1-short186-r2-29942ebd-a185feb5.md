---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short186-r2
head: 29942ebdcf8840fdd49f1555387483d9aed10cca
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a185feb57ad2c2490
---
**The old verdict holds at this head.** The minors are the old ones, still open; I found no new one. Stage 1: pass, the right class and nothing extra.
**What this change does:** it is the reviewed uninstall change rebased onto main, plus one line in the list of known skips.
**Same change as before: yes.** `git range-diff` from both merge-bases (286f4439, 5c3ac6d9) marks all three old commits `=`. The added and removed lines against main are the same as then, except for the new list line.
**What main took in: no effect on the branch.** Between the merge-bases `install.py`, `install.ps1`, `tools/test_install.py` and the installer passages this branch edits did not change. Main's edits to `docs/adopting.md` are elsewhere in that page. Under `skills/` only `skills/atrio/tools/merge.py` changed, and no skill folder came or went. Main's commits after 5c3ac6d9 touch only `board/`.
**The added line: right and honest.** The test skips only where the file system tells `atrio` from `Atrio`. GitHub's Windows runner uses NTFS, which by default does not, so the test should run there, as it did here on Windows. It should skip on the Ubuntu runner. So it does not "run nowhere", and the list is its right place, not the mark `needs_claude`. The commit message is true. No private data or machine path in the diff.
**Should fix (carried, not caused by this change):** 1. `install.py`, `--uninstall`: the "remove it by hand" advice remains when `skills` links to another clone's `skills` folder.
**Nice to have (carried):** 1. `install.py`, `--uninstall`: with the clone itself at `<config>/skills/atrio`, the line names a `skills` link that does not exist.
**Tests:** at the exported head on Windows 11, `tools/test_known_skips.py`: `2 passed in 0.80s`; with the new line taken out: `1 failed, 1 passed`, naming exactly this skip. `tools/test_install.py` with `ATRIO_PUBLIC_CHECK=1`, as the workflow sets it: `122 passed in 103.14s`, none skipped.
**Assumed:** the runner's temporary folder has the Windows default, no case-sensitive folders.
**Assumed:** the old review's findings on the unchanged code; I did not repeat its scenarios or reproduce the two carried minors.
**Not checked:** the public run of this head on GitHub; Linux and macOS; the rest of the suite.