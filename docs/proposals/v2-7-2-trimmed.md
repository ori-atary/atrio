# Proposal: a trimmed v2.7.2, holding only what the benchmark needs

**Status:** a proposal, not a build. Nothing here changes a file outside this one. The CTO adopts it into the board,
changes it, or turns it down. Written 2026-12-20 from `main` at `a23b727`, for brief `atrio-20261219-1`. Updated
2026-12-21 to the CEO's choices of that day, recorded by the CTO in `board/decisions/2026-12-21-duet-report-choices.md`:
GuardQuote moves to 2.8, and one Claude Code version, 2.1.353, serves both signing runs and the benchmark.

**The aim (the CEO's):** v2.7.2 holds only what the benchmark needs, so the team can build product sooner.

**Sources read for it.** The brief `board/briefs/atrio-20261219-1.md` (findings 1 to 20 with their fixes, and rulings
`/cto/7` and `/cto/8`); its `lanes.md` (the TL's plan and lane states); the request
`board/decisions/2026-12-19-request-v2-7-1.md`; the CEO's choice `board/decisions/2026-12-19-guardfix-merge-and-guardquote.md`;
`docs/releases.md`; `skills/atrio/RELEASE.md` (release 2.7.1); `board/BACKLOG.md` items 134 to 143. For what the
benchmark needs, the public `atrio-bench` repository at `5ae5bcf`: `configs/arms/atrio.json`,
`board/plans/next-brief.md` section 4, `runbooks/chainswe.md` lines 24 to 32 and 100 to 104, and
`machine/05-cc-cli.sh` line 7.

## What the benchmark needs from ATRIO, read from its own repository

1. **Which ATRIO it runs.** The ATRIO arm freezes "the release tag the CEO names as ATRIO's launch candidate (after
   v2.8 and backlog items 142 and 143)" (`configs/arms/atrio.json`, `atrio_tag`). So the benchmark does not run
   v2.7.2. What it needs from v2.7.2 is what v2.8 will stand on.
2. **ATRIO checked end to end on Linux, not "tests only"** (`next-brief.md` section 4): install in a fresh Ubuntu 24.04
   container; each hook fires in a headless session and the guard refuses a planted write outside the repository; the
   gauge's lines appear at the set thresholds; a role past its line writes its state file and boots again in place; a
   busy role is resumed by the driver after a compaction (gate 1); the three roles run headless to a merge.
3. **One Claude Code version, pinned.** The benchmark's machine pinned 2.1.345 (`machine/05-cc-cli.sh` line 7), and
   v2.7 was signed on 2.1.346 (`docs/releases.md` line 75). The CEO settled it on 2026-12-21: Claude Code 2.1.353 for
   both v2.7.2 signing runs and the benchmark, which moves its pin from 2.1.345 (`2026-12-21-duet-report-choices.md`,
   point 3).
4. **Its own cost per task.** The benchmark measures the cost per task on each arm in its smoke run, replacing its
   guesses (`runbooks/chainswe.md` line 188), and reads the window size from the frozen tag (`configs/arms/atrio.json`,
   `autocompact_window`).

## Keep: what v2.7.2 holds

| Item | Why it stays | What the benchmark needs from it | Size, tokens (central / buffered) |
|---|---|---|---|
| **Lane CIGate1's merge** (branch `issue/atrio-20261219-1-cigate1`, head `8fdf73e`) | Built and reviewed PASS (record `board/reviews/issue-atrio-20261219-1-cigate1-8fdf73e4.md`), and the TL's capped live test passed (`lanes.md`, 2026-12-19 entry marked 21:12). It is a gauge change, so it merges after the v2.7.1 tag into the signed set and takes the test's expected-failure mark off (`/cto/8` (b), (c)). v2.7.1's note names the defect as "fixed in v2.7.2" (`RELEASE.md`). | The benchmark's resume row rests on gate 1 (`next-brief.md` section 4, "Resume after a compaction"). | 2M / 3M (GUESS: a merge, the mark's removal, one full suite, one narrow check; the lane is already built) |
| **Findings 7, 8 and 9: the gauge's silent faults** | Each turns a gate or the gauge off with nothing said. Checked on `main` at `a23b727`: finding 7's condition is still in gate 2 (`roleopt_gauge.py` lines 1395 to 1396); `write_json` (line 300) still drops a lost write after its retries; `read_json` (line 291) still returns an empty state for a file it cannot read, so a corrupt file reads as a missing one. | 7: the benchmark drives roles through boots headless; a role that never runs `booted` turns gates 2, 4 and 5 off, under the rows "the hand-over cycle" and "resume". 9: a corrupt state file silences the gauge, and the "gauge" row could not tell silence from no reading. 8 is Windows-only (the retry is for a Windows reader holding the file), so the benchmark's Linux runs do not hit it; the Windows signing run on the same commit can, and a lost state write would undermine that record. | 20M / 30M (GUESS: the TL's GaugeFix lane was 35M / 50M for findings 7, 8, 9, 18 and items 136, 139; three of its six parts, with both its reviews kept because it is the gauge) |
| **Finding 1: the signing, Linux and Windows 11 on one mechanism commit, and the support matrix** | `docs/releases.md` step 1: a release that changes the gauge is signed again. CIGate1 and findings 7 to 9 change it. The Linux signing has never run (the brief's weak spots). | The benchmark's whole Linux row (point 2 above). A Linux signing record is the first time a role cycle is seen on Linux. | 45M / 70M (the TL's Signing estimate in `lanes.md`, one diagnosis round budgeted) |
| **Finding 16: the narrow signature** | One line on the facts page; it rides with the signing. | Point 3 above: the benchmark pins one Claude Code version, and it should be a signed one. Both signing runs use 2.1.353, the version the benchmark moves to (the CEO's choice, 2026-12-21). | Inside the signing |
| **The cut: version 2.7.2 and its note** | `docs/releases.md` step 2. The note must also say what moved out of v2.7.2 (below). v2.7.1's note promises the guard's three open forms "fixed in v2.7.2", so v2.7.2's note says plainly that they stay known and open, that GuardQuote moved to 2.8, and why (the CEO's choice, 2026-12-21, point 1). | None directly. | 5M / 8M (the TL's estimate for the v2.7.1 cut, `lanes.md`, 2026-12-20 entry marked 22:26) |

Kept lanes: about **72M central, 111M buffered.**

## What leaves v2.7.2: GuardQuote to 2.8, the rest to the backlog

| Item | Why it goes | What the benchmark needs from it | Size, tokens (central / buffered) |
|---|---|---|---|
| **Lane GuardQuote**: one shell-quoting reader for the guard (Bash `\X` escapes and quote rules, PowerShell backtick escapes, quoted `GIT_` names). **Decided: it moves to 2.8's backlog** (the CEO's choice, 2026-12-21, point 1, replacing his choice "A" of 2026-12-19 that placed it in v2.7.2) | The benchmark scores task acceptance, not the guard's reach. Its one guard check is that the guard refuses a planted write outside the repository (`next-brief.md` section 4, "Hooks"), a plain form the guard already reads. The open forms are escaped spellings no benchmark step needs. v2.7.1's published note says those forms are "fixed in v2.7.2", so v2.7.2's note says plainly that they stay known and open, and why. | None. | 25M / 38M (the record of 2026-12-19), now in 2.8 |
| **Finding 18: the smaller gauge faults** (a 600 KB line under `limit=1`, a legacy "60%" `hand_off_at`, the stale-lock race and a skipped gate, gate 4 unbounded while booting, a torn event-log line, `handed-off` with no role, a session id with `../`) | Each is narrow. None is known to sit on the benchmark's path: the driver resumes sessions by id and the profile is written fresh. | Not known. **Trigger:** if a signing run or the benchmark's Linux check shows one of them, it comes back to the CTO before the tag. | With items 136 and 139: about 15M / 20M (GUESS: the GaugeFix estimate less the kept part) |
| **Items 136 and 139** (a role not left waiting after `handed-off`; gate 5's refusal text) | Texts and a flag, not faults. The benchmark's driver resumes roles itself. Both change the gauge, so the release that carries them is signed again: if v2.8 changes the gauge for item 142, they can ride there under one signing. | None. | In the line above |
| **Item 135's per-seat cost** (and finding 5's per-seat part) | The benchmark measures its own cost per task on each arm (point 4 above). One condition: if item 135 leads to a new default window in the profile, it must land before the benchmark's frozen tag, because the benchmark reads the window from that tag. | Not from v2.7.2. | 3M / 5M (the TL's CostPerTask estimate) |
| **Item 134 and finding 15's §8 wording** | `/cto/6` keeps STANDARD §8 lines 469 to 471 as they are. Item 134 is CEO-gated standard text; it fits with item 142's standard wording in v2.8, one go on one text. | None. | Not sized here |

v2.7.2 as first planned held about **115M central, 174M buffered** of lanes. GuardQuote (25M / 38M) moves to 2.8;
the backlog items above take about **18M central, 25M buffered**; v2.7.2 keeps about **72M central, 111M buffered**.

## The whole cost, with the role windows

The lane figures above leave out the role windows. On v2.7.1 they took 113.0M of 173.6M, about 65%
(`lanes.md`, 2026-12-20 entry marked 22:25). If that share held (GUESS; item 142 aims to cut it):

- **Trimmed v2.7.2:** about 206M central, 317M buffered. With the 173.6M already recorded, about 380M: inside the
  grant's 400M central.
- **v2.7.2 as first planned:** about 329M central. With the 173.6M, about 503M: past the central 400M, inside the
  550M ceiling.

The spend after that 22:25 entry (the v2.7.1 cut and its tag) is not in `lanes.md`, so both totals are low by that
amount.

## The order of work

1. **Before the signing, the CEO's step:** Claude Code 2.1.353 installed and signed in inside the benchmark's Linux lab
   (`/cto/1` (a); his step in `2026-12-21-duet-report-choices.md`, point 6). The scope (GuardQuote to 2.8) and the
   version (2.1.353) are decided.
2. **CIGate1 merges** onto `main`, the expected-failure mark removed, the public check green.
3. **The trimmed gauge lane (findings 7, 8, 9)** from `main` after CIGate1: one test per finding as the brief's
   acceptance says, two reviews, merged.
4. **The signing:** one run on Linux in the benchmark's lab and one on Windows 11, on the same mechanism commit and the
   same Claude Code version, 2.1.353. A run that does not sign goes to the CTO and is diagnosed first (`docs/releases.md`).
5. **The facts page:** the support matrix per OS (signed, tests only, untested; macOS untested), citing both records
   and naming the signed Claude Code version. The Architect's docs line.
6. **The cut and its note,** naming what moved to the backlog and the guard's three open forms as known defects; the
   CEO's go on the note; the CTO's tag.

## One question for the CTO before adoption

The benchmark runs a tag after v2.8. If items 142 and 143 change the gauge, its hooks, their setup text or §8, then
v2.8 is signed again on both systems (`docs/releases.md` step 1), and v2.7.2's signatures do not carry to the
benchmark's tag. v2.7.2's Linux signing still pays in that case: it is the first Linux cycle, with its diagnosis round,
so v2.8's signing starts from a run that has passed once. If v2.8 changes none of the mechanism, v2.8 stands on
v2.7.2's signatures and v2.7.2 is the benchmark's signed base. This proposal does not know which; the 2.8 design
(Piece D) should say whether it touches the mechanism.

## Definition of Done

v2.7.2 is tagged on a commit that holds CIGate1 and findings 7, 8 and 9, with the expected-failure mark gone and the
public check green on Ubuntu and Windows at that commit; two records under `board/reviews/`, `result: SIGNED`, one
Linux and one Windows 11, on the same mechanism commit and on Claude Code 2.1.353, the version the benchmark pins;
`docs/facts.md` carries the support matrix per OS citing both records and naming that version; the note names every
item moved out of v2.7.2, says GuardQuote moved to 2.8, and names the guard's three open forms as known and open; the Architect's docs line is given; the
CEO gave his go on the note before the tag.

## What this proposal did not check

- Finding 7 was checked by reading the gate's condition on `main`, not by a run. Findings 8 and 9 were read in the code,
  not run.
- The token sizes marked GUESS are scaled from the TL's lane estimates, not measured.
- Whether CIGate1's branch rebases cleanly on today's `main` was not tried.
- An outside read-only review of v2.7.1 (2026-12-20, held by the CEO) reports three further guard forms that v2.7.1's
  note does not list, and a note line on the `/tmp` mapping and linked worktrees that says more than the tests show.
  They are not in this repository's records, so this proposal does not size them. They bear on GuardQuote's size when
  it is planned, and on whether v2.7.2's note should correct v2.7.1's wording.
