# v2.7.2: prepared briefs and sizes (the TL, 2026-12-22)

Written while no sub-agent may start (`board/decisions/2026-12-22-start-and-models.md`). Each part starts on the CEO's
go on the models; `<tier>` below is filled from that go. The machine rules of the installation profile are added to
each brief when it is sent. No commit carries a co-author line.

## Sizes

Lane agents only, from this brief's measured agents (`tools/atrio_spend.py agents`), not the plan's guesses. Role
windows are counted apart, and at each merge.

| Lane | Rests on | Tokens (central / buffered) |
|---|---|---|
| CIGate1's merge | no agent; one suite | 0 |
| Gauge272 (the mark off, findings 7, 8, 9) | GuardFix's builds and rounds took 2.6M to 8.4M each, CIGate1's 0.7M to 2.1M; one build, two reviews, one fix round and its delta review; the seat change (`/cto/13`) adds 8M / 13M | 18M / 31M |
| Spend127 (PR 9), Checker79 (PR 10) | the reviews of PRs 7, 8 and 6 took 0.1M, 0.1M and 2.9M; one review each, a small round budgeted | 2M / 5M for both |
| Linux trial signing | run 3 of v2.7 took 13.6M with its review | 14M / 20M |
| Item 145, the empty-folder start | the CTO's figure, not measured | 3M / 5M |
| Signing, both systems, with one diagnosis round | two runs at 13.6M, one more budgeted | 28M / 45M |
| The cut | v2.7.1's cut took 2.6M | 3M / 5M |

## Lane Gauge272: the worker's brief (class high-assurance, `<tier>`)

Branch `issue/atrio-20261219-1-gauge272` from `main` after CIGate1's merge. One commit per part, each with its tests.
CEO-gated paths: none. Files: `skills/compaction-roleopt/roleopt_gauge.py`, its tests, `conftest.py`,
`tools/test_public_check_conftest.py`, `docs/gauge-failures.md`.

1. **The expected-failure mark comes off** (`/cto/8` (c)): remove `_mark_known_defects` and its constants from
   `conftest.py`, and the two tests of the mark in `tools/test_public_check_conftest.py`. Keep the `needs_claude` skip,
   its coverage and the one-hook test. Accept:
   `test_a_decision_committed_after_a_state_only_commit_still_counts` passes with no mark.
2. **Finding 7:** with the boot gate on, a role that never runs `booted` stays `booting`, so the transitions to
   "warned" and "at the line" are never recorded and gates 2, 4 and 5 do not act past the lines. Record the crossing
   while booting, or arm the gates from the reading; the choice and its reason go in the commit. Must hold: `booted`
   still ends the boot and gate 6 still refuses it when a check is missing; gate 3's first-reading stamp
   (`warned_at`, `warned_booting`) is kept; gate 2 stays bounded by `GATE2_HOLDS`, so no window can be locked.
   Accept: a unit test with a role booting past the line and its automatic compaction held, and one per gate 4 and 5.
3. **Finding 8:** `write_json` drops the state in silence after ten refused replaces. Raise after the retries, as
   `_replace_seat` does, and remove the temporary file. Must hold: every hook that writes the state still exits as a
   hook must (a gate fails open and says its fault), a hand-run command (`booted`, `handed-off`) exits non-zero, and
   no event-log line claims a change the state did not take. List all callers of `write_json` in the report with what
   each does on the raise. Accept: a held-file test, non-zero exit and no event-log line.
4. **Finding 9:** `read_json` returns `{}` for a file it cannot read, so a corrupt state file reads as a missing one
   and the gauge goes silent. Tell unreadable from missing, say the fault once, and have `status` name it. Must hold:
   the corrupt file is not overwritten before the fault is said; a missing file behaves as today; the config readers
   (`roleopt.json`, `atrio.json`, `settings*.json`) keep today's behaviour unless the change is named. Accept: a
   truncated-file test and a missing-file test.

5. **The seat change, last and switched off** (`/cto/13`; design: `docs/consults/atrio-20261222-9.md`, part 1, row "The gauge"). In commits of
   its own, after parts 1 to 4 are committed, so that reverting them leaves parts 1 to 4 whole and green. `{seat}` in a role's `state_file`
   setting is filled with the window's own seat, and the gauge's "type it again" lines name the seat's own command. Nothing else of the
   several-Team-Leads work, and no setting of this repository changes. Must hold: every place that reads `state_file` uses the one filled
   value (list them in the report), and a seat's name is filled only as the seat files already allow it, so it can never point outside
   the board. Accept: with no `{seat}` in the setting the existing gauge tests pass unchanged; with it, two TL seats side by side are
   each judged on their own state file at gates 1 to 4 and 6 and in the session-start text, and never on the other's. A review's
   Must-fix in this part takes its commits out (to 2.8.1): no fix round, and the lane goes on.

Tests: the gauge's test files and `tools/test_public_check_conftest.py`, as separate runs side by side; the full suite
is the merge's. Not in this lane: finding 18, items 136 and 139. Two reviews: one on the gates (part 2, no lock-out, no
silent let-through), one on the state file (parts 3 and 4, every caller; then part 5, its findings marked apart), each fresh, neither told of the other.

## Reviews of the outside PRs

Common to both: read-only, one fresh `atrio-reviewer` on `<tier>`, value and placement first, then the code. The PR's
own text reports reviews already made: read it as a claim, not as evidence. Export the head for tests and run the named
test files side by side. Return the verdict, the head, numbered must-fix with file, line and scenario, then minors. The
heads are pushed to `issue/` branches, since the merge tool takes no other name. The "Generated by" footer comes off
each description before its merge.

**PR 9, item 127** (`f76b7ebe1c39168c5626775339c08d8c17ef6c27`; branch at the opening
`issue/atrio-20261219-1-spend127`; merges cleanly on `main` at 4e256d2; no gated path). `tools/atrio_spend.py`, its
test, one sentence of `docs/adopting.md`. Ask:
- does an odd record read as absent without hiding a real one (a dropped count makes spend look smaller)?
- is the state folder found in the gauge's own order?
- **the owed check the PR could not make:** the base's and the head's `spend` and `agents` on this repository's real
  transcripts with one fixed `--since`, compared. Any difference is explained line by line. The sessions grow while
  they run, so both run on one copy of the folder.

**PR 10, items 79, 84 and 117** (`f96b5de7ecfe75c8877da2e80056ef8aa0524db8`; branch at the opening
`issue/atrio-20261219-1-checker79`; merges cleanly at 4e256d2; no gated path). `tools/atrio_check.py` and its copy
under `skills/atrio/tools/`, the brief template, their tests, `docs/atrio-check.md`. Ask:
- can a stale board or a bad record now pass that failed before? Run base and head over every record under `board/`
  and over `--board`, and compare;
- are the two copies byte-equal, and does the template's changed line still fill in as a brief needs?
- is the last commit (`f96b5de`, which its author says nobody reviewed again) right?

After them: PR 12 (item 125, `1b63628`; merges cleanly) after Gauge272; PR 11 (item 87) after the v2.7.2 tag; PR 13 is
a draft and is left alone.

## The Linux runs: prepared, nothing launched

**The lab as read on 2026-12-22** (files listed, nothing started): Ubuntu 24.04.5, git 2.43.0, Claude Code 2.1.353
installed for the lab's user.

**Two things block a run:**
1. **Not signed in:** no sign-in file is there. The CEO's step.
2. **Python 3.12 only.** ATRIO needs 3.13 or later (`docs/adopting.md`, `docs/facts.md`) and its tests run on 3.14. The
   benchmark pins the system's 3.12 (`machine/env.pins`), so nothing is changed there. Proposed: a Python 3.14 in a
   folder of its own, for this user only, named by full path to the fixture. The benchmark's ATRIO arm meets the same
   gap on that machine: for the bench TL.

**The trial signing run:**
1. Clone the public repository at the commit to try (`main` after CIGate1) into a new scratch folder.
2. Run `tools/signing`'s tests there with that Python.
3. Build the fixture with run 3's tuned values (sub-agent items Q-07 and Q-08, push-on item Q-13), which passed all
   twelve marks on Windows; the tracked config still holds Q-11, Q-12 and Q-17. `sign_fixture.py dry-run`, and read the
   line it prints.
4. On the go: one capped start by the TL, then `sign_marks.py run`. No record is written: it is a trial.
5. It stops at the first Linux fault, which goes to the CTO before anything is fixed.

The config names its sub-agent model by the alias `haiku`, whose version can move as `sonnet`'s did: the run's record
names the exact models read from its transcript. The version and the signing model are the CEO's answer.

**Item 145, the empty-folder start:** a new empty scratch folder, the released skills installed into a scratch config
folder (`install.py --config-dir <scratch> --release v2.7.1`), one capped headless `/atrio` whose prompt carries a
fixed set of charter answers, since nobody can answer a headless run. Checked after: the charter and the trio's files
exist, the repository has its first commit, `atrio_check` passes on it, and nothing was written outside the folder.
The outside assistant has a branch open for this item (`duet/item-145-empty-start`, no commit yet): its script is used
if it comes first. A scratch config folder has its own sign-in, so this run waits on the CEO's step too.
