---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-records
head: 349bafda7de593150a8d559774d573c1dce8381b
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-records at 349bafda

Lane Records of v2.7, round 4, the last (`/cto/48`): a delta review of ff577d9c..349bafda, code class. A fresh Opus
reviewer read the head in a detached worktree outside the repository, with round 3's and the head's code exported there;
all of it removed and the worktree list pruned; nothing written in the repository. The worker ran on Sonnet. Recorded by
the TL from the reviewer's report.

**What this change does.**
- **The refresh time is local time only.** The board check reads the page's time as `hh:mm` or `hh:mm:ss` on both forms
  (`Refreshed:` and the first dated line under `## Refresh time`). The word directly after the time passes if it is
  nothing, or `local` in any case with a period or brackets; prose after it is allowed. Any other word gives one STALE
  line, owned by the CTO: the refresh time "…" names a zone; write local time. A page with a zone is not compared
  further. `_local_minute` reads only the machine's clock, with seconds where the page gives them; the UTC reading is
  gone.
- **`--board`'s closing line** carries "(N warnings)" when there are also faults.
- **The gauge** takes its warning count from that closing line (fixing the count past the 50-line cap); `board_note`'s
  docstring is current.
- **The board template's** refresh-time hint says local time.
- **The merge tool** is unchanged; the copies under `skills/atrio/tools/` equal `tools/`.

**Stage 1.** Pass: each part is one of `/cto/48`'s points, round 3's nice-to-haves 3 and 4 included. No new dependency,
no governing path, no private text.

**Round 3's findings.** Must 1 resolved for a zone written directly after a readable time: the tool compares only local
time with local dates, and such a page is STALE before any comparison; other spellings still let the old miss through
(Should fix 1). Should 2 resolved as `/cto/48` worded it. Nice 3 resolved (its own test missing: Should fix 2). Nice 4
resolved.

**Read.** STANDARD §5 and §6; `/cto/33`, `/cto/35`, `/cto/42`, `/cto/44`, `/cto/48`; the Lane Records lines; round 3's
record; the whole delta and around it `board_faults`, `_refresh_of`, `_zone_of`, `_local_minute`, `_decision_date`,
`board_lines`, `run_board` in `atrio_check.py`, the gauge's `board_note`, the new and changed tests.

## Must fix
None.

## Should fix
1. **A zone written anywhere else on the line still passes silently, with round 3's Must 1 effect**
   (`tools/atrio_check.py:1201`, `:1202`, `:1204`). The zone is looked for only in the word directly after a readable
   time; other spellings fall back to the date alone, or pass as local. Reproduced at UTC-8 (a decision
   `2026-12-17-d.md` committed 20:00 local, 04:00 UTC on the 18th; a page written an hour before, its time in UTC): no
   fault for `Refreshed: 2026-12-18 UTC`, `2026-12-18 3:00 UTC`, `2026-12-18  03:00 UTC` (two spaces),
   `2026-12-18 at 03:00 UTC`, `2026-12-18, 03:00 UTC`, `2026-12-18 03:00, UTC`, `2026-12-18 03:00 local UTC`; while
   `2026-12-18 03:00 UTC` gives the zone STALE line and `2026-12-17 19:00 local` gives "older than". Causes: with no
   `[ T]hh:mm` after the date the rest of the line is never read; `LOCAL_WORD`'s punctuation branch (`[.,;:]*`) and its
   `local…` branch accept without looking further. Smallest fix, on the `Refreshed:` line: text after the date that is
   not a readable clock gives STALE "write yyyy-mm-dd hh:mm local time"; a word of punctuation only ends the time and
   the next word is judged the same way; a test row per form. Cost of skipping: a page refreshed in UTC west of UTC can
   hide a newer decision in the evening hours; the template's own spelling is not affected.
2. **No test pins the check's own "(N warnings)" on the FAIL line, which the gauge now depends on**
   (`tools/atrio_check.py:1383-1385`; the gauge test at `skills/compaction-roleopt/test_roleopt_board.py:177` uses a fake
   check). The mutation `_say("FAIL  board records: %d stale" % count)` leaves 122 board and gauge tests passing; the
   gauge would then show no warning line on any board with both faults and warnings. Fix: one assert beside
   `tools/test_atrio_check_board.py:245` that one fault and one brief warning close with
   `FAIL  board records: 1 stale (1 warning)`.

## Nice to have
3. **"names a zone" is said of text that names none** (`tools/atrio_check.py:1314-1316`): `08:30 — after the merge`,
   `08:30 (after the merge)`, `08:30)`, `08:30]`, `08:30 local: after the merge`, `08:30 local-time`, a code span or bold
   after the time, `08:30:5`, `08:301` are STALE as `/cto/48` says, but the reason is false for them; a tab before the
   word is printed raw. Word it `has "<word>" after the time; write local time (nothing after it, or "local")`. The live
   board's `Refreshed: 2026-12-18 08:49 local.` passes.
4. **The clock is not range-checked** (`:1200`, compared as text at `:1330`): `24:00`, `99:99`, `08:30:61` are accepted;
   `Refreshed: 2026-12-18 99:99` is later than every decision of its day. An hour over 23 or minutes or seconds over 59
   give STALE "cannot be read". (`hh:mm` predates this round.)
5. **The guard that stops `locale` or `localhost` passing as `local` is untested** (`:1202`, `(?![\w+\-:])`): removing it
   leaves 122 passing. One row, `" locale"`, in the zone test.
6. **(Older than this round.) Markdown around the line hides it** (`:1201`): `**Refreshed:** 2026-12-18 08:30`,
   `- Refreshed: …` and a code-span date give a false "no Refreshed: line" STALE; `Refreshed: 2026-12-18 **08:30**`
   falls back to the date alone, silently.

## Not checked
A live hook run of the gauge in a role window; the full suite; real time zones (the tests' clock stub and the reviewer's
own were used); the docs made untrue (`docs/atrio-check.md`, `docs/merge-tool.md`), left to the Architect.

## Evidence
- Head: `git rev-parse issue/atrio-20261216-2-records` = `349bafda7de593150a8d559774d573c1dce8381b`.
- `cmp` of `atrio_check.py`, `atrio_guard.py`, `atrio_paths.py`, `merge.py` under `skills/atrio/tools/` against `tools/`:
  all equal. `git diff ff577d9c 349bafda -- tools/merge.py skills/atrio/tools/merge.py tools/test_merge_lane_line.py`:
  0 lines.
- Targeted run in the detached worktree (`test_atrio_check.py`, `test_atrio_check_board.py`, `test_merge_lane_line.py`,
  `test_skill_copy.py`, `compaction-roleopt/test_roleopt_board.py`, `rename/test_name_check.py`): 365 passed.
- The head's two board test files on ff577d9c's code: 47 failed, 75 passed (24 local cases with `:ss`, 20 zone cases,
  the minus-eight case, 2 gauge cases), matching the worker's claim.
- Mutations of the head (122 board and gauge tests): the gauge counting WARN lines again, 2 failed; no zone ever read,
  21 failed; seconds ignored, 24 failed; `LOCAL_WORD` without `re.I`, 16 failed; the zone branch disabled, 21 failed;
  **the FAIL line without "(N warnings)", 122 passed** (Should fix 2); **a glued `local` word accepted, 122 passed**
  (Nice 5).
- Edge probe of `_refresh_of`, both forms: `08:30local`, `08:30 LOCAL)`, `08:30 (local`, `08:30 local.`, a tab then
  `local`, `08:30 local time` pass; `08:30 locale`, a tab then `UTC`, `08:30 utc`, `08:30Z`, `08:30:00Z`, `08:30 GMT+1`
  STALE (a zone); `08:30)`, `08:30]`, `08:30 —…`, `08:30 (after…`, `08:30 local:`, `08:30 local-time` STALE "names a zone"
  (Nice 3); `08:30 local UTC`, `08:30, UTC`, `08:30. UTC`, `08:30 local/UTC` pass silently, and `8:30 UTC`,
  `at 08:30 UTC`, `UTC` after the date alone are read as the date alone (Should fix 1); `08:30:61`, `24:00`, `99:99`
  read as given (Nice 4).
- The STALE zone line names the CTO, whose record the page is (`/cto/33`).
- The head's `--board` on main's live board: 24 WARN, 0 STALE, `ok    board records: none stale (24 warnings)`, exit 0.
- Older output formats: main's `tools/atrio_check.py` has no `--board`, so no released check prints a closing line
  without the count.

**Verdict:** PASS-WITH-MINORS, at `349bafda7de593150a8d559774d573c1dce8381b`.
