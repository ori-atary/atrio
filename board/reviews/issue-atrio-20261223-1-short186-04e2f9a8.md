---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short186
head: 04e2f9a89e6ff3dd36ac73fe00136f83af6f4adb
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
**Verdict: PASS-WITH-MINORS.** Stage 2, no must-fix. Head read: 04e2f9a89e6ff3dd36ac73fe00136f83af6f4adb (the tip on origin), judged from a2437e54d50bec2f289dd676168326027431f51a.
**What this change does:** `--uninstall` lists the clone's own folders apart, ahead of the "remove it by hand" heading, and says not to delete them. Stage 1: pass; right class, one branch and one test, nothing extra.
**Should fix (not caused by this change)**
1. `install.py:840`: the bad advice remains when `skills` links to another clone's `skills` folder. Repro: link `<config>/skills` to clone 2, then run `--uninstall` from clone 1. Clone 2's source folders appear under "remove it by hand if you do not want it"; following that deletes them. By reading, the same holds when run from a worktree while `skills` links to the main checkout. Smallest fix: if `<config>/skills` is itself a link, give the "do not delete" line for every real folder in it.

**Nice to have**
1. `install.py:838`: if the clone itself sits at `<config>/skills/atrio`, the line names a `skills` link that does not exist. "Do not delete it" is still right there.

**The request, line by line**
- Says the clone's own folders must not be deleted and only the `skills` link may go: **met**, also through a second link and with `skills` linked to a worktree inside the clone.
- The same in the dry run: **met.** The text matched the real run, and neither run changed anything on disk.
- No advice to remove them by hand: **met.** The heading appears only if something else is left, such as a user's own link.
- Every other entry reads as before: **met.** Old and new text were identical for another clone, a release folder, a mixed folder, a foreign link and an empty config.
- Request 186, lines 1 to 5: **still met** as reviewed before; what gets removed did not change. The commit message and the docs on uninstall are true. No private data or machine path in the diff.

**Tests:** `tools/test_install.py -k "uninstall or never_moved"`: `15 passed, 107 deselected`. With the change undone: `2 failed, 13 passed`, both failures being the new test. My 10 scenarios, dry and real on both heads: `<scratchpad>/review186c/scen.py`.
**Assumed:** the earlier review's results hold for the code this change does not touch.
**Not checked:** Linux, macOS and symbolic links; `install.ps1`; the other 107 tests in that file; the worktree case in should-fix 1, only read.
