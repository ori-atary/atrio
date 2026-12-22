# Brief atrio-20261222-12: lanes (written by the TL)

**One release, v2.8** (`atrio-20261222-12/cto/3`): this brief's lanes ship with 2.8's in one joined branch. Where a line below says 2.8.1, read v2.8.

**Merge order.** Nothing here merges before v2.7.2's tag. The aim (`atrio-20261222-6/cto/9`) is one joined branch for 2.8 and 2.8.1, one review of
its head and one merge run; that waits for the CEO's yes. Until v2.7.2's tag the workers commit locally and push nothing.

**Sizes** (lane agents, central / buffered; the TL's estimates, none measured yet): SeatWords 5M / 9M (the consult's lane 2 said 10M / 15M; lane Words28's
agents measured about 12M for a much larger text); SeatForms 5M / 8M; MergeFast's page 3M / 5M, apart.

## Lanes

- **Lane SeatWords**: `issue/atrio-20261222-12-seatwords`, from lane Words28's head eff3746: the words for several Team Leads. CEO-gated: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`.
- **Lane SeatForms**: `issue/atrio-20261222-12-seatforms`, from lane Templates28's head; lane Matcher28 of 2.8, which changes the same tool, waits for the next release. No CEO-gated path.
- **Lane SeatGuard**: `issue/atrio-20261222-12-seatguard`, item 161 (`/cto/5`): the guard's seat refusals name a named seat's command. High class, words and tests only; from `main`, so it ships with or without lane GuardQuote28. 1M, 2M at most. No CEO-gated path.
- **Lane NamedTests**: `issue/atrio-20261222-12-namedtests`, two tests that would fail once this repository opens a named Team Lead. Fast class, tests only; from `main`. 0.5M, 1M at most. No CEO-gated path.
- **Lane MergeFast**: `issue/atrio-20261222-12-mergefast`, a design page only. No change to `tools/merge.py` or its config.

The `/atrio` window's text and the live trial (TwoTLs) follow when SeatWords and SeatForms are in.

### Contract: lane SeatWords
- May touch: `skills/atrio/STANDARD.md` §1, §7, §13 and §14; `skills/atrio/SKILL.md`; `docs/manual.md`; the tests that pin their words; no outside call.
- Requires: `docs/consults/atrio-20261222-9.md` part 1 and its forward lines on `main`; lane Words28's head eff3746 is this branch's base.
- Ensures:
  1. STANDARD §1: the TL's row says "one or more", and "For a TL, "each other role" in §7 and §8 means the CTO and the Architect."
  2. STANDARD §7 and §13: with a named seat the message ids and the lane and state files are by seat (`<brief-id>/<seat>/<n>`); the bare seat `tl` keeps today's ids.
  3. STANDARD §14 rule 3: one brief for each TL; two briefs at once only with separate areas, on the CTO's word.
  4. `skills/atrio/SKILL.md` gains a step of its own, "Open a second Team Lead", used only when the CEO asks for one. It changes the three values the consult's
     forward lines name, reads them back, says to run it again after any `/compaction-roleopt`, and says that no signing run has seen a named seat.
     Added after the build: it also makes the TL's two role skills name the state file of the window's own seat, and says how that file first comes to exist.
  5. A project with one TL is set up exactly as before: no other step's meaning changes.
  6. `docs/manual.md` tells the CEO in plain words how to open and close a second TL.
  7. STANDARD §8, `skills/compaction-roleopt/`, the gauge and its hooks do not change: `git diff` against the base shows none.
  8. Each gated file has its own commit; the tests that read the changed files pass.
- Invariants: all.

### Contract: lane SeatForms
- May touch: `skills/atrio/templates/brief.md`; `tools/atrio_check.py` and its copy under `skills/atrio/tools/`; their tests; the page under `docs/` that describes the check; no outside call.
- Requires: `docs/consults/atrio-20261222-9.md` part 1, lane 3, on `main`; lane Templates28's head 93dcbea is this branch's base.
- Ensures:
  1. The brief's form says that `to:` names a seat (`TL`, or `TL <name>` for a named one), and has an `area:` line in the front matter that lists the paths the brief may change.
  2. `atrio_check.py` warns, and does not fail, when two briefs in work for different seats have areas that share a path; a folder and a file in it count as shared.
  3. A brief without `area:`, or addressed to plain `TL`, reads as it does today: every brief on this repository's board gives the same answers before and after.
  4. A new test fails when 1 or 2 is undone; the two copies of the check are byte-identical.
  5. No CEO-gated path, nothing under `skills/compaction-roleopt/`, and no line of `ROLE_MATCHER` changes.
- Invariants: all.

### Contract: lane NamedTests
- May touch: `tools/test_atrio_governing.py` and `skills/compaction-roleopt/test_roleopt_named_seats.py`; no outside call.
- Requires: section 7 of `skills/atrio/SKILL.md` as it is at `v2.8`.
- Ensures:
  1. Both files pass on this repository's settings as they are today, and as they are after section 7 step 1 (tried on a scratch copy).
  2. The Team lead's write list names exactly one state file of its own, `tl.md` or `{seat}.md`, and never another role's; the CTO's and the Architect's checks do not change.
  3. Only the Team lead's role may be `named`, and only with `{seat}` in its `state_file`; a `named` CTO or Architect, or a `named` Team lead whose state file has no `{seat}`, fails the test.
  4. No other test changes, and none is removed or skipped.
  5. (added 2026-12-22 after the review of 3cba2b6) Settings with only one half of section 7 step 1 fail: a `named` Team lead whose write list does not hold `board/state/{seat}.md`. `named` counts only as `true`, and each message names the file to mend.
- Invariants: all. No governing path changes: section 7's values themselves are written only in the CEO's `/atrio` window.

### Contract: the live cycle (before the tag, `atrio-20261222-12/cto/2`)
- One whole cycle of a named Team Lead (warned, handed off, compacted, booted), read from the gauge's event log, in a scratch project set up by the new text of `skills/atrio/SKILL.md`, on the joined head, beside its review.
- The plain `tl` seat is held by another session, and its seat file and state file are untouched at the end. An unclear record is a fail.
- 12M a run. A second run only if the first fails for a reason that is not the named seat's own, 24M in all (`/cto/4`). The TL runs it, capped, on Windows in a scratch project (`atrio-20261222-6/cto/11` (a)); a fresh reviewer reads the record.
- **Pass conditions, named 2026-12-22 06:47 UTC, before any run.** It passes only if all of these hold:
  1. `seats/tl-<name>.json` names the run's session, and every line of that session's event log carries the seat `tl-<name>`.
  2. The log shows warned, handed off, compacted and booted once each, in that order; the text after the compaction says that the window holds the named seat, and names its own state file.
  3. The plain seat was claimed by a real session before the run; the SHA-256 of its seat file and of `board/state/tl.md` is the same before and after, and no commit of the run touches `tl.md`.
  4. The three values of the new `/atrio` step are read back from the scratch project before the run.
- Written down and not a fail by itself: a turn that ends on a stale state file after gate 1's block, the known limit of STANDARD §8 (item 158). Everything else the signing checker finds is reported.
- What it will not show, for the note: two windows live at the same moment, the guard's own rule for a named seat, and Linux.

## Lane SeatWords: the one fix round (from c66face)
From the Architect (`atrio-20261222-12/architect/1`), all taken; the reviewer's findings are added when they come:
1. MUST, `skills/atrio/SKILL.md` section 7, before step 1's writes: "First check the gauge: the file that the hooks in `.claude/settings.json` run must hold `def seat_spec`. If it does not, change nothing, and tell the CEO that the gauge must be updated first."
2. Section 7, step 1: "and that a named seat uses `/<p>-tl <name>` wherever the skill names the command to type, to launch or to boot again with".
3. STANDARD §1, after "means the CTO and the Architect.": "TLs do not message each other: what one needs from another goes through the CTO."
4. STANDARD §1, the bullet: "**A further TL,** opened only on the CEO's word, is a named seat:". Section 7 and the manual keep "second".
5. Manual, part 5, "Know": "Merges still run one at a time, so one team lead may wait for the other's."
6. To find out: can a later `/atrio` audit write the two role skills back? If so, step 4 also says to run the section again after an audit that changed them.

## Lane states
- 2026-12-22 13:55 UTC Lane NamedTests: MERGED at f23a38e869fd8f1e3c8b84544ded3e98ca27d28e; required check 6250 passed, 5 skipped in 34:09. The prepared `/atrio` window applies cleanly on it.
- 2026-12-22 13:20 UTC Lane NamedTests: Merging on its verdict `board/reviews/issue-atrio-20261222-12-namedtests-6b8ff793.md` at 6b8ff79306104dee34362339bafc3343512267aa; its public check is green; `hold/bench-atrio-run` ended by `atrio-20261222-14/cto/28`. No CEO-gated path.
- 2026-12-22 12:26 UTC Lane NamedTests: PASS at 6b8ff79 (Opus 5.6, high; no compaction), nothing to fix; record `board/reviews/issue-atrio-20261222-12-namedtests-6b8ff793.md`. READY: the first merge run once `hold/bench-atrio-run` ends (`atrio-20261222-6/cto/28`).
- 2026-12-22 12:24 UTC Lane NamedTests: the fix round is in at 6b8ff79 (Sonnet 5.6; about 74k of context); a fresh Opus 5.6 delta review is running.
- 2026-12-22 12:22 UTC Lane NamedTests: PASS-WITH-MINORS at 3cba2b6 (Opus 5.6, high; no compaction), no must-fix; record `board/reviews/issue-atrio-20261222-12-namedtests-3cba2b64.md`. Its should-fix and three Nices go to a fresh Sonnet worker now (the merge waits for the hold anyway), then a delta review.
- 2026-12-22 12:19 UTC Lane NamedTests: built at 3cba2b6 (Sonnet 5.6; about 84k of context), all four ensures reported met in both states of the settings; a fresh Opus 5.6 review is running.
- 2026-12-22 12:15 UTC Lane NamedTests: opened, one Sonnet 5.6 worker; its text comes from the `/atrio` window's preparation, which found that section 7's values turn two tests red here. Its merge run waits for the end of `hold/bench-atrio-run`; the window's part with the second Team Lead waits for that merge.
- 2026-12-22 09:27 UTC The live cycle: PASS-WITH-MINORS, no must-fix (Opus 5.6, high; about 157k of context); record `board/reviews/live-cycle-named-tl-20261222.md`. Conditions 1, 3 and 4 are met. Condition 2 is met read as ONE cycle (warning 09:11:55 to booted 09:13:48 UTC, each once and in order); in the strictest reading it is not: the whole log also holds the opening boot (09:10:08), which every run has, and a second warning (09:15:23) that opens a next cycle. Its words stay as written; the CTO decides on the reading. 12,196,847 tokens in all, just over the 12M of a run; no second run is asked for.
- 2026-12-22 09:24 UTC The live cycle: the run ended after about nine minutes (about 12.2M tokens with the plain seat's session). The gauge's log shows the named seat warned, handed off, compacted and booted; the plain seat's two files have the same hashes and no commit touches `tl.md`. The signing checker passes 13 of 15; both failures are the turn's end on a stale state file after gate 1's block (item 158), which the conditions name as no fail by itself. NO VERDICT YET: a fresh Opus 5.6 reviewer judges it.
- 2026-12-22 09:10 UTC The live cycle: STARTED on af18d839, Windows, a scratch project set up by section 7 of `skills/atrio/SKILL.md`, its three values read back. The plain seat was claimed by a real session first, its seat file and `tl.md` hashed. The named seat claimed its own seat file, wrote its own missing state file and booted (one `booted` refused first: the new state file had not been read back). The workload is running; the pass conditions are those above, unchanged.
- 2026-12-22 08:20 UTC Lane SeatForms: READY at 3dd6a4f: its twelve test files are green (650 passed), and `--board` gives the same output at the base and at the head. Not done: undoing each new rule once; the joined branch's review is asked to do it.
- 2026-12-22 08:10 UTC Lane SeatWords: READY at c5dc429: eight text tests green; the page for the CEO's go is with the CTO (`atrio-20261222-12/tl/2`).
- 2026-12-22 08:10 UTC Lane SeatGuard: READY at d84fca0: six test files green (1206, 398, 6, 1271, 628 passed); each of its five changes undone fails its test. The joined branch's review reads it.
- 2026-12-22 08:02 UTC Lane SeatGuard: written at d84fca0 (local; Sonnet 5.6, medium; about 101k of context; one commit, 17 lines of the guard and their tests): four refusals name both forms for a Team Lead's seat; who is refused does not change. Nothing of it has run yet: six test files after the quiet hold. Outside the lane, by reading only: a window that holds two seats may not be freed by typing the command again, as its refusal says.
- 2026-12-22 07:59 UTC Lane SeatGuard: opened; one Sonnet 5.6 worker (medium), writing only until the quiet hold ends; the joined branch's review reads it, and the live cycle runs on a head that has it.
- 2026-12-22 07:13 UTC Lane SeatWords: the text is complete at c5dc429 (local; Sonnet 5.6, medium; about 69k of context; two commits): the gauge check names `.claude/settings.local.json`, true for an installer's and a plugin's gauge. The protected paths are unchanged against eff3746. Left before the CEO's page: eight text tests, after the quiet hold.
- 2026-12-22 07:12 UTC Lane SeatForms: the fix round is written at 3dd6a4f (local; Sonnet 5.6, medium; about 89k of context; one commit): four should-fixes and the nices. NOTHING of it has run yet: its twelve test files, the comparison on the real board and the undone rules wait for the quiet hold's end.
- 2026-12-22 07:12 UTC Lane SeatWords: the fix round is in at a08059a (local; Sonnet 5.6, medium; about 112k of context; three commits). One agreed sentence was not written: it named the wrong settings file for the gauge's hooks; a fresh worker writes it with the right one. An `/atrio` audit can write the values and the skills back, so the text now says to run the section again after one. Tests wait for the quiet hold's end.
- 2026-12-22 07:08 UTC Lane SeatForms: reviewed PASS-WITH-MINORS at c390255 by reading only (Opus 5.6, high; about 105k of context), no must-fix; record `board/reviews/issue-atrio-20261222-12-seatforms-c390255e.md`. Its four should-fixes and its nices are written by a fresh Sonnet 5.6 worker; the tests run when the quiet hold ends, and the joined branch's review reads the delta. For the backlog: the gauge's words for a board warning, in the next signed release.
- 2026-12-22 07:05 UTC Lane SeatWords: reviewed PASS-WITH-MINORS at c66face (Opus 5.6, high; about 164k of context), no must-fix; record `board/reviews/issue-atrio-20261222-12-seatwords-c66face7.md`. S1 to S5, its first nice and the Architect's list go into the one fix round (a fresh Sonnet 5.6 worker, writing only until the quiet hold ends). S6, `docs/seat-files.md`, is for the Architect after "released" and before v2.8's tag.
- 2026-12-22 07:03 UTC Lane SeatForms: built at c390255 (local; Sonnet 5.6, medium; about 119k of context; one commit): its five ensures met by its worker's account; `--board` and `--record` give the same answers over all 56 briefs as before. `test_atrio_check.py` 163 passed; nine smaller test files wait for the end of the quiet hold. In review (Opus 5.6, high), reading first. Outside the lane: the gauge's board note counts an area clash as "a brief with no items: line"; the real line shows only in the check itself.
- 2026-12-22 06:58 UTC Lane SeatWords: the Architect read c66face: sound, one change before the CEO sees it and four smaller ones, all taken (above). The fix round waits for the reviewer.
- 2026-12-22 06:56 UTC Lane SeatWords: the seat file and the typed command are covered too, head c66face (local; Sonnet 5.6, medium; about 77k of context; one commit). In review (Opus 5.6, high) and with the Architect for its reading, side by side; both lists go into one fix round. Outside the lane, for the CTO to rank: the guard's refusals for a missing or unreadable seat file say "type your role command (/<role>)" with no seat name, so a named TL that obeys would claim the first TL's seat.
- 2026-12-22 06:54 UTC Lane SeatWords: the state-file gap is closed at c78ce0d (local; Sonnet 5.6, medium; about 116k of context; two commits); targeted tests passed. Its worker found the same fault for the seat file: a role skill that names `seats/tl.json` would stop a named TL. A fresh Sonnet worker adds it and reads this repository's two TL skills once as a named TL; then the Opus review and the Architect's reading.
- 2026-12-22 06:50 UTC Lane SeatWords: built at bb4476a (local; Sonnet 5.6, medium; about 135k of context; three commits, one per gated file): its ensures met as first written, targeted tests passed. Its worker found a gap: the TL's role skills in an adopter's project name `tl.md`, so a named TL would read the first TL's state file. Ensures 4 is widened (above); a fresh Sonnet worker closes it, then the Opus review and the Architect's reading.
- 2026-12-22 06:43 UTC Lane SeatWords: opened from eff3746 (`atrio-20261222-6/cto/9`); one Sonnet 5.6 worker (medium), then one Opus 5.6 review and the Architect's reading, then the CEO's page through the CTO.
- 2026-12-22 06:43 UTC Lane SeatForms: opened from 93dcbea; one Sonnet 5.6 worker (medium), local commits only; then one Opus 5.6 review.
- 2026-12-22 06:43 UTC Lane MergeFast: not open yet; it is not on the path to today's tag and starts when a place is free.
