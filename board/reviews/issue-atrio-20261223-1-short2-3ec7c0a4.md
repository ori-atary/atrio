---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short2
head: 3ec7c0a42b260cd30559189064f1c967264c4ecb
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
**Verdict: FAIL** (one must-fix, small; a tried fix is below).
**Head read:** 3ec7c0a42b260cd30559189064f1c967264c4ecb. The local and pushed branch are both at it.

**What this change does:** after the new links are made, the installer removes each link it takes for its own whose skill the installed tree lacks. It names each one, and notes some of the links it leaves.
**Stage 1:** pass. It is needed, in the right place, no larger than asked, and the class is right.

**Must fix**
1. `install.py:170`, `made_for`: a user's own link that goes through the user's own link folder is removed as ours.
   - **Reproduction:** install v2.3 and drop `extra-skill` from the checkout. Make a junction `my-current` to the release folder, and point `<config>/skills/extra-skill` at `my-current/skills/extra-skill`. Run `--from-checkout`: "removed link".
   - The same happens with an alias inside `atrio-releases/` (`latest`), and with an alias of the checkout.
   - **Cause:** `_same(root, r)` resolves links. This breaks "a link to somewhere else stays, in doubt it stays". It also makes the function's own docstring untrue ("a link that reaches one of them through another link is not one we made"). The `chain` test covers only an alias at the last step.
   - **Fix, tried in a copy:** compare checkout roots with `_norm` instead of `_same`, and recognise release folders only by the existing tag-and-parent clause. With this and the fix for 2, `test_install.py` gives 104 passed and all my probes that ran pass. Add the alias case as a test.
   - **Cost of skipping:** rare, the link is named and its files are untouched, but the user's link is gone.

**Should fix**
2. `install.py:161-164`: a relative link target is resolved by text, not by the disk. If `<config>/skills` is itself a link (a dotfiles folder), a user's link `../atrio-releases/v2.3/skills/<name>` leads into the dotfiles folder but is planned for removal. I showed this in a dry run on Windows with a simulated `readlink`, not on real Linux. The installer only makes absolute links, so a relative target should never count as ours.

**Nice to have**
3. A link into another ATRIO clone stays, but is not named when no known tree still has that skill (`plan_gone`, `install.py:196`).
4. `docs/adopting.md:100` says a real folder or a link elsewhere "refuses, exits non-zero". For a skill the installed tree lacks, it now stays, is noted, and the run exits 0.
5. The `--old-checkout` help says links into it "are remade"; they can now also be removed.

**The request, line by line**
- Fault shown on main: met. With main's `install.py`, 8 of the 9 new test cases fail. The ninth guards the order, and fails when I move the removal first.
- No release link stays after the way back: met.
- The output names each link, and `--dry-run` names it and touches nothing: met.
- The other way round: met, from checkout to release and between releases in both directions.
- Nothing removed that is not ours, in doubt it stays and is named: **not met** (1, 2; naming, 3). Real folders, real files, direct links elsewhere and another config folder's links do stay.
- A removed link never touches its files: met. File hashes of the release, the checkout and another project were unchanged.
- Backup and failed run as today: met. `--replace` still backs up, a conflict changes nothing, and a failed removal is reported and finished by the next run. The request's "undo" does not exist: the installer reports and converges on a rerun.
- Windows and Linux: Windows was run. On Linux, by reading, removal uses `os.unlink` on the link only; see 2.
- Commit message and docs: true, except "a link elsewhere stays" (1) and the row in 4. Nothing private, no new dependency, no governing path.

**Tests:** `tools/test_install.py` 104 passed. `test_docs_release_true.py` with `test_manual_numbers.py` 33 passed. My probes at the head: 10 passed, 4 failed (three for 1, one for 2), 1 skipped (no symlink right). They are in `<scratchpad>/rshort2/probe/`.

**Assumed:** a link stored with exactly the path our installer would write counts as ours, even if made by hand.
**Not checked:** a real Linux run.
**Not checked:** the command line as its own process, because its prerequisite check starts `claude`. I called `main()` with that check stubbed.
**Not checked:** `install.ps1`, `tools/test_rehearsal.py` (it uses a stub installer) and the full suite.
