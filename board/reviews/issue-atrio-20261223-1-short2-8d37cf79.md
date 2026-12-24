---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short2
head: 8d37cf79c227da220f8943af14be87bf7a865064
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
**Verdict: FAIL.** One must-fix, a single output sentence that can be untrue. The removal logic is sound: I found nothing of the user's that it removes.

**Head read:** 8d37cf79c227da220f8943af14be87bf7a865064 (local and pushed branch both at it).

**What this change does:** after the new links are made, the installer removes each link whose stored target is, as text, one it writes itself, when the installed tree lacks that skill. It names what it removes, and most of what it leaves.
**Stage 1:** pass. Needed, rightly placed, no larger than asked, class right.

**The earlier findings**
- **1 (link through the user's own alias was removed):** mended at the root. Nothing is resolved any more when deciding whether to remove. The mend opened must-fix 1 below.
- **2 (relative target):** mended at the root. A target containing `..` also stays.
- **3 (link into another clone not named):** mended. **4 (`docs/adopting.md`) and 5 (`--old-checkout` help):** mended.

**Must fix**
1. `install.py:211`, `plan_gone`: the note says "is not a link this installer made" about links it did make.
   - **Reproduction:** make a junction `cfg-alias` to the config folder. Run `--config-dir cfg-alias --release v2.3`, drop `extra-skill` from the checkout, then run `--config-dir cfg --from-checkout`. The old skill still runs and the note denies it is ours, while the same run relinks its sibling skills as ours.
   - The same happens when the checkout is reached once through an alias and once directly, then moved to a release. The earlier head removed both links.
   - **Why it matters:** staying is right, because the text cannot be told from a user's own alias. The certainty is wrong, and your brief makes an untrue output a must-fix.
   - **Fix, tried in a copy:** "is not known to be a link this installer made". `test_install.py` still gives 111 passed.
   - **Cost of skipping:** rare, but the user is told a leftover ATRIO skill is not ATRIO's.

**Should fix**
2. `install.py:210`: a link of ours can stay without a word if its target no longer exists. Link the checkout, rename its folder, drop a skill, then run `--from-checkout --replace` without `--old-checkout`: exit 0, the broken link stays, unnamed. No old skill runs, and the earlier head did the same. Smallest fix: also name a broken link whose stored target ends in `skills/<its own name>`.

**Nice to have**
3. `made_for` accepts the config folder as given or as its real path, but the checkout only as given. Accepting the checkout's real path too would remove some links that now only get a note.

**The request, line by line**
- Fault shown on main: met. With main's `install.py`, 15 of the 16 new test cases fail; the other one guards the order.
- No release link stays after the way back: met, except a config folder spelled two ways, where the doubt rule applies (1).
- Output names each removed link, and `--dry-run` names it and touches nothing: met.
- The other way round: met, from checkout to release and between releases both ways.
- Nothing removed that is not ours: met. These all stayed: real folder, real file, link elsewhere, other config folder, second clone, four alias forms, relative and `..` targets, `v2.3.partial`, a non-tag folder, another skill's name.
- In doubt it stays and is named: stays, met; named, **not fully met** (1, 2).
- A removed link never touches its files: met; file hashes unchanged.
- Backup and failed run as today: met. A failed removal is reported and the next run finishes it.
- Windows and Linux: Windows was run. Linux by reading only: the link's text is stored as written, and only the link is unlinked.
- Commit messages and docs: true. Nothing private, no new dependency, no governing path.

**Tests:** `test_install.py`, `test_docs_release_true.py` and `test_manual_numbers.py`: 144 passed (111 + 33). With the earlier head's `install.py`, 6 of the new cases fail, as they should.
**My probes:** 29 passed, 2 failed, 2 skipped; one failure is finding 2, the other my probe's own mistake (it looked for the wrong spelling of a path). A further 3 written to show findings 1 and 2 all failed as expected. They are in `<scratchpad>/rshort2b/probe/`.

**Assumed:** a link stored with exactly the text the installer writes counts as ours, even if made by hand.
**Not checked:** a real Linux run, or real relative symlinks (simulated only).
**Not checked:** the command line as its own process, since its prerequisite check starts `claude`; I called `main()` with that check stubbed.
**Not checked:** `install.ps1`, `tools/test_rehearsal.py` and the full suite.
