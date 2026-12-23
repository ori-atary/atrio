---
brief: atrio-20261223-3
branch: issue/atrio-20261223-3-retro
head: 3bbb7036c0779073c25aa8f32b2b9eea02da6cc5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: ["skills/retro/SKILL.md"]
---

**Verdict: PASS-WITH-MINORS.** M1 and M2 are both gone, and I found no new must-fix.
Head read: `3bbb7036c0779073c25aa8f32b2b9eea02da6cc5`. The branch still stands there. Brief `atrio-20261223-3`, class standard.

## What this change does
It adds `/retro`. `SKILL.md` says how to look back over a period and write each finding in three parts. `collect.py` lists the period's git and board records, and the shipped-skill lists name the new skill. The last round mends M1 and M2, adds counts, size and caps, and says when a clone is shallow or the records branch was never fetched.

## Stage 1, value and placement: pass
The CEO asked for it. The folder and the class are right, and no existing tool does this.

## The two must-fixes, reproduced on both heads
| | At `f2119f4a` | At `3bbb7036` |
|---|---|---|
| **M1**, a subject holding CR, FF, VT, FS, U+0085, U+2028 or U+2029 | `ValueError`, all seven | Listed, all seven |
| **M1**, a signed commit with `log.showSignature=true` | `ValueError` | Listed |
| **M2**, a file's time changed, period reaching today | Index hash `f64a5507` became `fa60b930` | `ea054aa8` before and after; no file in the project changed |

The new tests guard this: run against the old collector, 13 of the 22 fail, including every M1 and M2 test.

## Contract
| Line | Result | Evidence |
|---|---|---|
| Ensures 1: period, a week by default, adjustable, own records | Held | Tests of the default and of `--since`/`--until`. Real run on this repository for 2026-12-16 to 12-22. |
| Ensures 2: three parts per finding | Held | `SKILL.md` §3 and §4. |
| Ensures 3: first run on v2.8 and this week, outside the branch | Held | The page has 10 findings, each with the three parts. |
| Ensures 4: tests for what the program does | Held | 22 tests, all passing. |
| Invariant: no personal data, machine path or other project's internals | Held | I read the full diff and searched it and both commit messages. |
| Invariant: writes nothing but its own page | Held | M2 above; the script writes only `--out`. |

The contract section has not changed since it was first written (`5843088c`).

## Must fix
None.

## Should fix
- **S1. Two pages promise `/retro` in a release that does not hold it.** `docs/adopting.md:87` says the installer links `retro`, and the parts table there and `docs/facts.md:13` list it with no release note. The installer takes the newest tag, `v2.8`, and `git ls-tree v2.8 skills/` shows only three skills.
  - **Fix:** add "from the next release" in these places, or merge just before the next tag.
  - **Cost of skipping:** a new user types `/retro` and finds nothing.

## Nice to have
- **N1. The cap can hide a failed branch** (`collect.py:167-168`). The list is sorted by number of records. With 45 branches reviewed twice and one that failed once, the failed one was not shown. The listing does say "shown 40 of 46 (those with most records)", so it is not silent. Sort branches with a FAIL first.
- **N2. An `--until` in 2100 or later loses commits silently.** The same commit is listed with `--until 2099-01-01` and missing with `2100-01-01`. Refuse it in words, or cap the date at today.
- **N3. The oldest git that works is stated nowhere.** From my knowledge of git's history, a period reaching today needs 2.18 (`status --no-renames`, already there before the mend), and any period now needs 2.15 (`--no-optional-locks`).
- **N4. `docs/status-record.md:39`** says "Built on a branch", which goes stale at the merge.

## Did the mend break anything?
- **Caps:** every capped list says "shown N of M", and the counts at the top are the full ones. The real run gave 42 KB, against 227 KB in full.
- **Old git:** I simulated it by refusing the missing options; no old git was installed. It ends with "cannot collect: ..." and exit 1, with no traceback.
- **Odd projects:** an empty repository, no board, an unborn branch, a linked worktree, a shallow clone, and a records branch fetched or not all work.
- **Same records as before:** on a history with a merge, both versions list the same tags, commits and records. Fifteen git settings, one at a time, did not change the output.

## The first run's page
`<scratch>/atrio-retro-first-run/retro.md`: the citation is right now. Finding 2 credits "GaugeFU 2.75x" to `board/briefs/atrio-20261216-2/lanes.md:379`, and that line holds "2.75x central".

## Tests and checks
- `skills/retro` and `tools/test_build_plugin.py`, on the exported head: `38 passed in 562.14s (0:09:22)`.
- `tools/test_git_env.py`, a selection by name: `63 passed, 12 deselected in 0.67s`. It is beyond the two you named; I ran it because the branch changes that file.
- `git diff --check`: clean. `git merge-tree` against `main`: no conflict.

## Assumed
- The simulated old git answers an unknown option as a real one does.

## Not checked
- Linux and macOS, and the public check's result for this branch.
- The skill run live by a model, and the plugin installed; `tools/plugin_check.py` was not run.
- The full suite, as instructed, and the other 12 tests of `tools/test_git_env.py`.
- The rest of the first run's page beyond that citation.

**One departure from your brief:** I printed the whole of `lanes.md` to get the contract, so the lane states under it came into view, including the lines on this lane's last review. No finding rests on them. I read nothing under `board/state`.
