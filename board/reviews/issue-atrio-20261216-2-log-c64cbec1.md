---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-log
head: c64cbec1256798949ba74c3f60055e6e5a05430a
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261216-2-log at c64cbec1

Lane Log of v2.7 (item 114, `/cto/51`, `/cto/52`), high-assurance: a fresh top-tier (Fable) review of the whole lane
against main at efb161e. The worker ran on Opus. Recorded by the TL from the reviewer's report.

**An incident during this review.** The reviewer ran the targeted tests in an export with `GIT_DIR` pointing at this
repository, so the differential test could find its base commit. The fixtures of `tools/rename/test_name_check.py`
(`make()`, lines 118-125) run `git init -q` and `git add -A` in a temporary folder, and under that variable they acted
on the real repository: the main checkout's index was emptied (520 files staged as deleted) and `.git/config` rewritten.
HEAD, the working tree, every branch, the tags and the reflog were untouched. The TL reset the index to HEAD at 08:55 UTC
(`git reset`, no paths), before a running merge reached its merge step; the index again lists all 519 files, nothing
staged; `.git/config`'s keys are normal. Follow-ups: those fixtures inherit `GIT_DIR` (a backlog finding, outside this
lane), and reviewer briefs now forbid pointing `GIT_DIR` or `GIT_WORK_TREE` at the repository. The run's
`tools/rename/test_name_check.py` result is not evidence.

**What this change does.** One field, `cycle`, in each session's gauge state, six values, changed only in `set_cycle()`.
Each change, each crossing of a line and each compaction is appended as one JSON line to
`<state folder>/<session id>.events.jsonl`. The pre-compact hook records the compaction's kind from the age of the
newest prompt or post-tool hook. Two new commands: `booted` (booting to working, no checks yet) and `check` (the last
cycle's marks, always exit 0). `status` shows the state. No hook entry is added.

**Stage 1.** Pass: the consult's step 3, in the gauge where the state and the hooks already live; the class is right;
it records and blocks nothing.

**Read.** `git diff main...c64cbec1` (four files, +815 −9), both commits and their messages, and the connected code
(`run`, `_run`, `_run_core`, `Lock`, `write_json`, `report_fault`, `used_tokens`, `main`); the consult's part 1, part 2's
marks and checker paragraphs, its forward line of 2026-12-18; `/cto/51`, `/cto/52`; the lane lines; the idle-compaction
and hook-input rows of `docs/harness-facts.md`; STANDARD §5 and §6. The branch has not moved. Load judged against: every
hook call of every role window on this machine; two to ten cycles a window a day; parallel tool calls of one session.

## Must fix
None.

## Should fix
1. **A resume loses the state it interrupts, and `check` then reports a hand-over as missing**
   (`skills/compaction-roleopt/roleopt_gauge.py:844`, `:881-884`, `:1199-1203`). Boot, `booted`, warning, hand-over line,
   `handed-off`, then a session-start with source `resume`, a reading, a compaction: the resume sets `cycle` to `booting`
   while the gauge's `handed_off` flag stays true; the next reading moves it to `warned` and `at the line`, logging both
   crossings again; `check` starts the cycle at the resume and prints "4 the hand-over: missing", "2 marks missing".
   Fix: on a resume keep the state that was left and return to it when the boot ends; `check` does not start a cycle at a
   resume. Fold before Lane Gates reads the field (gate 2 would hold a compaction for a role that did hand over).
2. **A compaction with no session-start after it leaves the state at `compacting` for good** (`:881`). `booted`, a
   pre-compact hook (a cancelled or failed `/compact`), then readings over the warning and the line: both texts are said,
   neither crossing is logged, and `handed-off` logs `unexpected` (compacting to handed off). Rare today; gate 2's hold
   makes it the normal path. The table needs a way out of `compacting` (not "any reading": an idle compaction's waking
   prompt hook runs before its session-start).
3. **Two fail-open guards and one kind rule have no test.** `_compaction`'s own guard (`:942`: narrowing it passes all 29
   tests; without it a handed-off window with an odd hook time loses its summary brief); `check`'s catch-all (`:1181`: a
   `detail` that is a string, or a line of 200,000 brackets, reaches it; no test does); `:689` (counting the pre-compact
   and session-start times in the kind passes all tests). Three short tests in `test_roleopt_cycle.py`.
4. **Until roles run `booted`, every cycle's `check` ends in "1 mark missing"** (`:1276`): mark 7 ("the boot again") is
   counted as missing even in an incomplete cycle. Say "booted not run (roles do not run it yet)" and leave it out of the
   count while gate 6 is off.

## Nice to have
5. `:670`: a pre-log session whose first event is a resume logs `unexpected` from `working`, a state nobody recorded;
   skip it when the earlier state was not known.
6. `:1094`: `booted` in a window holding no role writes a state file and a log line with `role: null`; the first typed
   role command then logs no `boot`. Refuse when the state has no role.
7. `:1208`: one odd line (a `detail` that is not an object) makes `check` print only "could not read the log"; skip
   that line instead.
8. `:1265` and the test file's `:292`: no test pins the "N tries" text, nor that a fault first met at pre-compact is said
   at the next session-start.
9. `:1164`: a prefix matching two logs takes the last by name, not the newest (eight hex characters: unlikely).
10. A state file that cannot be replaced (read-only) appends one `warning` line per reading over the warning; base
    repeats its warning text in the same fault; worth a comment.

On the worker's two open decisions: a resume from `working` logging `unexpected` is a design question and noise; from
`warned`, `at the line` or `handed off` it is finding 1. One `unexpected` booting to warned per cycle until roles run
`booted` is expected for this lane; finding 4 is its visible side. The two changed tests are honest
(`test_roleopt_board.py` picks `*.json` because the log sits beside the state file; `test_roleopt_differential.py` allows
the three new state keys and still compares every output).

## Not checked
A live role window (the TL's test); non-Windows append behaviour; whether a prompt hook fires for a local slash command
within the 54 idle minutes (which would mislabel an idle compaction as at the line); whether real windows report their
true `--autocompact` setting to the gauge (on legacy numbers the band reads 589,550 to 613,550, so a real compaction near
617,000 would print "OUT OF the band"); the full suite; the name check (its run was the faulty one above).

## Evidence
- Tests at the head (export): 368 passed, no skips; the differential test ran against its base.
- Hook output, head against main at efb161e: a 32-step cycle scenario, every exit code, stdout and stderr equal once the
  script's own path is masked; a pre-compact matrix of 204 crafted states and inputs (half with an unwritable log),
  0 differ, 0 non-zero exits (all six states; odd `cycle`, `seen`, `lines`, `reading`; NaN, infinity, a future clock; a
  missing, folder or numeric transcript path).
- Faults: log path a folder, or the log read-only: every hook exits 0, output equals base plus one fault line said once,
  pre-compact output unchanged, the state still moves, `status` shows the fault; state folder cannot be made: head equals
  base on all four hooks; transcript unreadable at pre-compact: exit 0, empty output; an infinite hook time in a
  handed-off window: the brief kept (312 characters), the fault kept in the state.
- Concurrency: 27 calls of one session at once (hooks, two `booted`, one `handed-off`): exit codes all 0, 16 log lines,
  all whole JSON, one `warning`, one `hand-over line`, the from/to chain unbroken, no leftover files.
- Timing on a 199 MB log (median ms, head / base): post-tool no change 64-77 / 64-71; prompt 66-69 / 62-66; post-tool
  with an append 65-71 / 62-63; pre-compact 65-67 / 62-63; session-start 67-70 / 61-69; pre-compact with a 300 MB
  transcript 73 / 59. Hooks never read the log; `check` on that log took 3.1 s.
- The kind: 60 s and 1,799 s give at the line; 1,801 s and 3,240 s give idle; a prompt hook between pre-compact and
  session-start leaves the kind idle; two tries both read idle. Fits the facts page (idle pre-compact hooks ran 53:56 to
  53:59 after the last request; in-turn ones under two minutes).
- The log: twelve fields on every line; 364 to 533 bytes a line in scratch, about 600 to 700 with real paths; no prompt or
  custom-instruction text in the log or state. An at-the-line cycle writes six or seven lines, an idle one two or three;
  ten cycles a day is about 70 lines, near 50 KB; hook calls that change nothing write nothing.
- `check`: 13 corrupt logs and 6 argument forms all exit 0; on copies of three real windows' states: "state not yet
  logged", "no event log for session", and after one compaction "incomplete: the log starts in the middle of this cycle".
- Mutations: 40 against `test_roleopt_cycle.py`, 35 killed; the five survivors are findings 3 and 8.
- Hygiene: `git diff --check` clean; no line over 120 characters; no machine path, personal data or secret; no new
  import; all four paths code class; no governing path.

**Verdict:** PASS-WITH-MINORS, at `c64cbec1256798949ba74c3f60055e6e5a05430a`.
