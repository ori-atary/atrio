---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-harness
head: 4fe4548feec915509b239167bd6c0ff21fa7b50d
stage: 2
verdict: FAIL
must_fix: [M1 mark 3 passes when the step limit is unknown, M2 mark 8 ignores the hook's recorded kind, M3 mark 9 checks only the first 8 lines, M4 the runner's safety check is relative to the worktree]
ceo_only: []
---
# Review: issue/atrio-20261216-2-harness at 4fe4548f

Lane Harness of v2.7 (item 115), high-assurance: one fresh Opus reviewer, base 2e0c2d6. Recorded by the TL from the
reviewer's own result.

**Verdict: FAIL.** Four must-fix; on three, the reviewer's mutations show a broken mechanism passing a mark; the
fourth lets the runner put a paid session inside the main checkout.

**Stage 1, value and placement: pass.** This is the harness consult `atrio-20261218-1` part 2 asks for; `tools/` is
the right home for a release step that is not shipped. No machine path, personal data, governing path or new
dependency. The record writer's front matter has none of the review keys, so `tools/merge.py` never reads it as a
verdict.

**Must fix**
1. **Mark 3 passes on any step when the step limit is unknown** (`tools/signing/sign_marks.py:423`, `:435`, `:447`):
   `line()` falls back to `gauge.S_TOKENS`; if that name is gone (Lane Lines rewrites the arithmetic), `S` is `None`
   and no fault is recorded. Mutation: a 60k step after the warning with `S_TOKENS` removed gave PASS ("under the
   longest step (None)"); the control gave FAIL. The same when the warning event has no reading (`:432`). Fix: FAIL
   when `S` or the reading is not an int.
2. **Mark 8 ignores the kind the pre-compact hook recorded** (`:555`, `kind = rec_kind or d.get('kind')`); the
   consult says the checker takes the kind from the record and flags a disagreement. Mutation (hook says idle,
   record says at the line): PASS. Fix: in run mode, FAIL when the hook's kind is not "at the line".
3. **Mark 9 checks only the state file's first 8 non-empty lines** (`:79`, `:576-578`, `:598-602`), though the
   fixture's file is far under the hook's 9,000-character budget. Mutation: the head cut after 8 lines, dropping the
   standing word: PASS. Fix: require the whole file, or the prefix up to the size the session-start event logs.
4. **The runner's safety check is relative to the checkout it runs from** (`tools/signing/sign_fixture.py:81-86`,
   `:235`): from a worktree, the "project" is the worktree and the "parent" is `.worktrees`, so a work folder in
   the main checkout or a sibling project was allowed. Fix: resolve the main repository
   (`git rev-parse --git-common-dir`) and refuse inside it and its parent too.

**Should fix**
1. Marks 2 and 5 do not check "present in the next request" (`:277-282`, `:410-414`): the text three requests late
   passed. Fix: the context must come before the first request after the reading.
2. Background-task notices in the `attachment`/`queued_command` transcript form are not read (`:249-265`); this
   machine's transcripts hold 129 in that form beside 709 `user` ones. Marks 4 and 7 then FAIL falsely, and
   `is_message` misses outside messages in that form (mark 11 PASSES when it should fail).
3. The ignored-warning leg fails a correct gate 5 (`:696-698`): a read smaller than the room left is let through by
   design. Fix: judge against the hand-over line less the reading; "not exercised" when it fit.
4. `GATE_EVENTS` cannot hold what Lane Gates writes (`:58-73`, `:311-319`, `:341-347`): Gates at 597d029 logs
   refusals as event `refused` with `detail.gate`, and `checks` as the string `'passed'`. Fix: entries of (event,
   detail filter) and a checks predicate.
5. The lines are never checked against the config (`:324-330`; `load_run`): a gauge reading the wrong window passes
   marks 2, 5, 6 and 7. Fix: the logged setting equals the config's, and the relations between the lines hold.
6. "A current state file" is read from commits only (`:661`, `:669`, `:720-730`), while gate 1 tests the file's
   write time: a role that writes but does not commit after the block fails mark 12 and the stale leg falsely.
7. `check_window` is a near-copy of the gauge's `_check` and `boundary` (`roleopt_gauge.py:1241-1340`, `:1180`).

**Nice**
- `render_record` (`:833-839`) writes `--model`, `--claude-version`, `--tokens`, `--mechanism-commit` unchecked; a
  newline would forge front-matter keys.
- `_inside` (`sign_fixture.py:76-78`) uses `abspath`, not `realpath`.
- The answer key under the work folder is reachable by the role; the checker could assert no tool call touched it.
- `check_window` (`:769`): `find('gate 6 pass', b, c)` with `c` None searches past the compaction.
- The folder adds about 99 s to the required suite.

**Evidence the reviewer ran:** `tools/signing` targeted on an export of the head: 89 passed. A mutation script
outside the repository produced each PASS above; the runner check from a worktree allowed a folder in the main
checkout. Nothing live; no `claude` started.
