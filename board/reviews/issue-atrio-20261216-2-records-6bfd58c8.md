---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-records
head: 6bfd58c832cdc8adbd6fdbfafb6bedb059d4904d
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261216-2-records at 6bfd58c8

Lane Records of v2.7, round 2: a delta review of 8170a12b..6bfd58c8, code class. A fresh Opus reviewer read the head
from a `git archive` export and a detached worktree outside the repository (removed after) and wrote nothing in the
repository. The worker ran on Sonnet. Recorded by the TL from the reviewer's report.

**What this change does.**
- `atrio_check --board` finds the page's refresh time in its `Refreshed:` line, or else in the first dated line under the
  template's `## Refresh time` heading. On the page's own day it compares that time with the latest git time of every
  decision dated that day (before, the newest decision by name).
- A brief with no `items:` line is a warning under `--record` (exit 0), with no date cutoff; under `--board` it is still a
  `STALE` line owned by the CTO. The brief template gains `items: [<backlog item ids>]`.
- `_find_agent` (item 113) skips any entry that has `tools` (a helper, as `docs/atrio-guard.md:79` defines one) and
  prefers a name ending in `-reviewer`.
- The merge tool dates the verdict by author time (`%at`) with one minute of slack, and refuses the merge when the
  `## Lanes` list names branches but not this one.
- The gauge's limit for the board check drops from 15 s to 5 s.
- The copies under `skills/atrio/tools/` are byte-equal to `tools/`.

**Stage 1.** Pass: each part serves `/cto/33`, `/cto/35` or `/cto/36` point 3, in the tool that owns that record. No new
dependency, no governing or CEO-gated path.

**Round 1's must-fixes.**
1. Fixed: on the page's day every decision dated that day is checked by its git time against the page's clock
   (`tools/atrio_check.py:1300-1316`); round 1's fixtures 1 and 2 are tests and pass.
2. Fixed as `/cto/35` rules: the template carries `items:`, the rule is a WARN under `--record`, `ITEMS_FROM` is gone, the
   gauge still shows the line. It brings a new fault (Must fix 1).
3. Fixed: `_refresh_of` reads the template's heading form, tested on the real template file.

Should-fixes 4, 5 and 6 fixed; nice-to-haves 7, 8 and 9 done; 10 (docs made untrue) stays for the Architect at the
merge. Item 113 and `/cto/36` point 3: correct (three helper entries beside a short reviewer entry give FAIL on the
reviewer's own entry).

**Read.** STANDARD §5 and §6; `/cto/33` to `/cto/36`; backlog items 111 to 113; the Lane Records lines in the lane file;
the round-1 record; the full delta and the callers of `check_lane_line` (`tools/merge.py:1521`, `:1601`); `lane_list` and
`_ISSUE_BRANCH`; the gauge's `board_note`; the `sub_agents` entries in `.claude/atrio.json`; `docs/atrio-guard.md` on
helpers.

## Must fix
1. **The brief warnings now hide the TL's lane gaps from the gauge** (`tools/atrio_check.py:1320-1338`, with
   `skills/compaction-roleopt/roleopt_gauge.py:643`). With the cutoff gone, every older brief without `items:` is a
   `STALE` line; these rank with real faults, in folder order, so lane-file gaps fall among them, and the gauge prints
   only the first five lines and counts the rest. In this repository the head's `--board` on main gives 24 STALE lines,
   all from closed briefs (`atrio-20261212-1` to `ceo-trio-20261211-3`); a missing state line in
   `atrio-20261216-2/lanes.md` would sort near line 18, which the gauge only counts ("and 20 more"). Reproduced: six
   briefs without `items:` plus one lane with no state line put the gap at line 7, and `board_note` showed four old-brief
   lines and "and 20 more". This defeats `/cto/33` point 3 for the TL's lane records, the record this lane exists to
   enforce, from the merge on and in every adopting project with older briefs. Smallest fix: in `board_faults`, page and
   lane-file faults before the `items:` warnings (one sort key), with a test where a lane gap sits behind six such
   warnings. Adding `items:` to the 24 closed briefs would clear this repository only.

## Should fix
2. **`--board` still calls a warning a failure** (`tools/atrio_check.py:1334`, `:1361`): a brief with no `items:` prints
   as `STALE` and counts toward "FAIL  board records: N stale", exit 1, against `/cto/35`'s "a warning, not a failure, in
   every project". Today `--board` prints "FAIL ... 24 stale" with no real fault on the board. Fix: print them as `WARN`
   and leave them out of the exit code, or a CTO ruling.
3. **A refresh line written in UTC is read as local time** (`REFRESHED`, `:1198`; the comparison at `:1312`): the regex
   drops any zone after the clock, and `_local_minute` turns commit times into the machine's zone. Reproduced at UTC+2: a
   page saying "Refreshed: 2026-12-18 03:50 UTC" with a decision committed at 03:45 UTC is reported stale; west of UTC
   the same mismatch hides a newer decision. The template names no zone; this repository writes "local" on its page and
   "UTC" in its lane files. Fix: honour a `UTC` suffix, or "local" in the template's refresh line; a test.

## Nice to have
4. `tools/test_atrio_check_board.py:298` does not fill the template: it asserts the `items:` line is there, then checks
   `tc._brief()` with `items: [1]` added. Fill the real template's placeholders and check that.
5. `_refresh_of` (`tools/atrio_check.py:1236`) takes the first date anywhere under `## Refresh time`: "next refresh due
   2026-12-20" would count as the refresh.

## Not checked
A live hook run of the gauge in a role window; the full suite; `tools/test_merge.py` beyond the lane-line file; the docs
made untrue (`docs/merge-tool.md`, `docs/atrio-check.md`), left to the Architect.

## Evidence
- Head: `git rev-parse origin/issue/atrio-20261216-2-records` = `6bfd58c832cdc8adbd6fdbfafb6bedb059d4904d`.
- `cmp` of the four files under `skills/atrio/tools/` against `tools/`: all equal.
- Targeted tests in the export (`test_atrio_check.py`, `test_atrio_check_board.py`, `test_merge_lane_line.py`,
  `test_merge_config.py`, `rename/test_name_check.py`, `test_release_payload_words.py`,
  `compaction-roleopt/test_roleopt_board.py`): 2 failed, 321 passed; both failures "git lists no file under skills/",
  for want of a checkout. The same two files in a detached worktree at the head: 56 passed.
- The head's `--board` on main's live board: 24 `STALE` lines, all brief `items:` lines, then "FAIL  board records:
  24 stale", exit 1.
- Lane-gap fixture: the gap at line 7 of 7; `board_note` shows 5 lines plus "and N more".
- UTC fixture (`_stamp` stubbed to 03:45 UTC, offset 2:00): the page reported "refreshed 2026-12-18 03:50, older than ...".
- The head's `lane_list` on main's lane file names every remote `issue/atrio-20261216-2-*` branch: the new refusal blocks
  none of the existing lanes.
- No machine path, personal data or sub-project name in the delta or its commit message; no governing path in
  `main...head`.

**Verdict:** FAIL, at `6bfd58c832cdc8adbd6fdbfafb6bedb059d4904d`.
