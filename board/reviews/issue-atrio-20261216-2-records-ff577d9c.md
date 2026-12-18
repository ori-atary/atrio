---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-records
head: ff577d9cf0abc59316d3401e567792950f277f62
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
---
# Review: issue/atrio-20261216-2-records at ff577d9c

Lane Records of v2.7, round 3 on `/cto/42` and `/cto/44`: a delta review of 6bfd58c8..ff577d9c, code class. A fresh Opus
reviewer read the head in a detached worktree outside the repository and round 2's code from an export, removed both,
and wrote nothing in the repository. The worker ran on Sonnet. Under `/cto/42` this third FAIL goes to the CTO with the
Architect's challenge before any round 4. Recorded by the TL from the reviewer's report.

**What this change does.**
- `board_faults` gives each record a level, STALE or WARN, and sorts the faults (the page, lane-file gaps) before the
  brief `items:` warnings, keeping the order found within each group.
- `--board` prints the faults, then the warnings, then a closing line; the closing line and the exit code count faults
  only. A board with only warnings prints "ok    board records: none stale (N warnings)" and exits 0.
- The gauge's `board_note` lists the STALE lines (five, then a count), then one line counting the warnings and naming
  `atrio_check.py --board`; on a board with only warnings it shows that line alone, under "board warnings, none of them
  a fault".
- A refresh time followed by `UTC` or `Z` makes the same-day check compare commit times in UTC; with no zone or `local`,
  the machine's clock. The template's `## Refresh time` gains a placeholder line saying so.
- Under `## Refresh time` only a line that begins with a date counts (a leading bullet allowed), as `/cto/44` asks.
- The copies under `skills/atrio/tools/` are byte-equal to `tools/`.

**Stage 1.** Pass: each part is one of `/cto/42`'s three points or `/cto/44`, in the tool that owns the record, as consult
`atrio-20261218-2` advised. No new dependency, no governing path.

**Round 2's findings.** Must fix 1 resolved (a sort mutation shows it is tested). Should fix 2 resolved: on main's board
the head's `--board` gives 24 WARN lines, 0 STALE, exit 0, and the gauge one count line. Should fix 3 resolved only for a
decision dated the page's own day (Must fix 1). `/cto/44` resolved.

**Read.** STANDARD §5 and §6; `/cto/33`, `/cto/35`, `/cto/42`, `/cto/44`; the Lane Records lines; consult
`docs/consults/atrio-20261218-2.md`; the round-2 record; the full delta and around it `board_faults` (the page block,
`tools/atrio_check.py:1281-1326`), `_refresh_of`, `_local_minute`, `_decision_date`, `board_lines`, `run_board`; the
gauge's `board_script` and `board_note`; the new and changed tests.

## Must fix
1. **A UTC refresh time is still compared with the decisions' dates by its UTC date, so a page west of UTC can hide a
   newer decision** (`tools/atrio_check.py:1304-1306`, with `REFRESHED` and `DATED` at `:1198`, `:1200`). Only the minute
   comparison inside `elif day == newest[0]` honours `utc`; `day < newest[0]` and `day == newest[0]` still compare the
   page's UTC date with decision dates that carry no zone and are written in local time, as this repository's are.
   Reproduced at UTC-8: a decision dated `2026-12-17`, committed 2026-12-17 20:00 local (04:00 UTC on the 18th), and a
   page saying `Refreshed: 2026-12-18 03:00 UTC`: the page was written an hour before the decision, but `board_faults`
   returns `[]`; the same moment written `Refreshed: 2026-12-17 19:00 local` returns the STALE line. It hits every adopter
   west of UTC who writes UTC, in the hours each day when the UTC date is ahead of the local one: a newer decision
   passing silently. East of UTC it gives a false STALE line. The commit message says a UTC time "is compared in UTC";
   the date step does not do that, and the new tests use only a decision dated the page's own day. Smallest fix: with a
   clock on the page, compare every decision dated within one day of the page's date by its git time against the page's
   moment, read in the page's zone; keep the date-only rule further away; a test at -8 and +10. The other way: turn a UTC
   page time into the machine's local time once and reuse the existing comparisons (this assumes decision dates are
   local, a convention nobody has written down). The head is still better than 6bfd58c8, where a UTC page was wrong all
   day.

## Should fix
2. **A zone written any other way silently falls back to the machine's clock** (`tools/atrio_check.py:1198`, `:1200`):
   the zone group is case-sensitive and must follow `hh:mm` directly. `03:50Z`, `T03:50Z`, `03:50 UTC` and
   `- 2026-12-18 03:50 UTC` under the heading read as UTC (correct); `03:50 utc`, `03:50:00 UTC` and `03:50 (UTC)` read
   as local; `03:50 UTC+2` reads as UTC (wrong). Each wrong reading is off by the machine's offset. Fix: a case-insensitive
   zone with optional `:ss`; better, an unrecognised suffix after the time gives a STALE line saying the zone cannot be
   read, not a silent guess. A test row each.

## Nice to have
3. **The gauge's warning count is wrong once `--board` hits its 50-line cap** (`roleopt_gauge.py:641`,
   `tools/atrio_check.py:1355`): 10 faults and 100 warnings give "41 board warnings"; 60 faults and 30 warnings show no
   warning line. Take the count from the closing line's "(N warnings)", which should carry it with faults too.
4. **The `board_note` docstring is out of date** (`roleopt_gauge.py:631`): "None when nothing is stale", but a board with
   only warnings now returns a note.

## Not checked
A live hook run of the gauge in a role window; the full suite; `tools/test_merge.py` beyond the lane-line file; the docs
made untrue (`docs/atrio-check.md`, `docs/merge-tool.md`), left to the Architect; real time zones (the tests' clock stub
was used).

## Evidence
- Head: `git rev-parse issue/atrio-20261216-2-records` = `ff577d9cf0abc59316d3401e567792950f277f62`.
- `cmp` of `atrio_check.py`, `atrio_guard.py`, `atrio_paths.py`, `merge.py` under `skills/atrio/tools/` against `tools/`:
  all equal.
- Targeted run in the detached worktree (`test_atrio_check.py`, `test_atrio_check_board.py`, `test_merge_lane_line.py`,
  `test_skill_copy.py`, `compaction-roleopt/test_roleopt_board.py`, `rename/test_name_check.py`): 301 passed.
- The head's tests on 6bfd58c8's code: 14 failed, 44 passed (all six UTC cases, the heading test, the sort, the exit-code
  and WARN tests, the cap test and the three gauge tests fail there; the no-zone test passes, as it guards unchanged
  behaviour).
- Mutations of the head: the sort removed, 2 failed; `_local_minute(stamp, utc)` to `_local_minute(stamp)`, 6 failed (all
  UTC cases); the heading's `DATED.match` back to `DATED.search(...)`, 1 failed (the `/cto/44` test).
- The head's `--board` on main's live board: 24 WARN, 0 STALE, "ok    board records: none stale (24 warnings)", exit 0;
  `board_note` printed "board warnings, none of them a fault:" and "24 board warnings (a brief with no items: line): run
  atrio_check.py --board to see them".
- Probes: the Should fix 2 table; a bold date line under the heading and the template's own placeholder line give None
  (loud); with both forms the `Refreshed:` line wins; a lone date falls back to the page's git time; the Must fix 1
  fixture at -8 returns `[]` for the UTC page and STALE for the same moment written local.
- No machine path, personal data or secret in the diff.

**Verdict:** FAIL, at `ff577d9cf0abc59316d3401e567792950f277f62`.
