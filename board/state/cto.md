# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; the M1 audit's item 7 asks for it whenever a piece of work
ends, not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-13, 00:27 local. Since the boot (23:19, seat generation 2, a new window in the VS Code
panel): briefs -3 and -1 accepted; the CEO accepted the revision's decisions, the guard build and B5c (23:25), the
direction on releases and measurement (23:42), the grant for brief 4 (00:12) and the direction for ATRIO in a company
(00:25). Brief 4's workers are building.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones stand: v2.1 publish, roadmap and vision, vision gaps, public adoption, the guard review bar, the board
  contract and kit, v2.2, nested governing files, instruction files, the import check, `.gitattributes` governing,
  hidden text, live-test approvals, who may start Claude, the ATRIO rebrand and casing, the cut-over gos.
- **2026-12-12, the CEO:** VS Code panel roles (item 12); lane T's go; the guard-delivery road (item 24); tokens, several
  TLs, the knowledge home, a library (items 29 to 32); the 12-run live sitting; a canon per role and a private library;
  the order after M1; the record rule's go (`...-go-atrio-window-record.md`).
- **2026-12-12 and 13, the CEO, in this window:** the revision's three decisions and the guard built now
  (`...-revision-decisions-and-guard.md`); budgets in tokens in every project (`...-tokens-in-every-project.md`);
  releases, the README-only adoption test and measurement (`...-evolution-releases-and-measurement.md`); brief 4's
  grant, 83M central and 124M ceiling (`2026-12-13-grant-atrio-20261212-4.md`); ATRIO in a company, a Lead trio
  after M3 (`2026-12-13-atrio-in-a-company.md`).
- **The M1 audit, in the CEO's `/atrio` window:** "go on all, i accept all decisions" and, on items 12 to 15, "go on
  all". Recorded in the window's own record (2d41b55); applied in 0b0cd69 and 10ca86e. Item 15 in part (item 37).

## Work in flight (brief ids)
- **`atrio-20261212-4`** (the settings-file role guard, high-assurance; 83M granted, 124M ceiling): lanes A (Opus) and
  B (Sonnet) building since 00:20; lane S (the gauge skill's resume line, CEO-gated: the CEO's go at its head) after
  B's review; part C prepared as a reviewed patch file for the CEO's `/atrio` window. B5c met (37e97c9): a compaction
  alone keeps the skill's guard; `--resume` drops it. Rulings `/cto/2` to `/4` in the brief.
- **The `/atrio` window** (the CEO asked to be told when it is ready): after A and B merge and C is reviewed. Its
  instruction file lists: the lock-out drill; part C; the local settings' SessionStart matcher to also match
  `resume`; the tokens rule and the transcript-retention fact into the installation profile; its own record.
- **`atrio-20261212-2`** (consult): design accepted. Next briefs: the standard's text with the canons; the merge tool's
  part D with items 22 and 36. Carry into the revision: the record's §9 and §8 sentences; the tokens rule into §10 and
  §3 CTO.
- **Direction to carry:** items 39 to 47 (releases, baseline, the wheel's signals, the bench with three arms, the
  capability map, the evidence block, ATRIO in a company, an on-ramp, the outside first impression).
- **`ceo-trio-20261211-2`** (adoption readiness): lane T accepted. P and V through the sitting, then R.
- **Item 12:** the panel: rows 1 and 2 seen; this CTO window is the panel's second role window; row 3 at a compaction.
- **CEO pages:** status https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (refreshed 23:30; refresh at brief 4's
  merges); the outside review's analysis https://claude.ai/artifact/9k3NSoZATeA2ZFSxSZ2pNo; the review pack
  https://claude.ai/artifact/V9HditXqmfneL7sr2g1KuQ.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- None. `seat/cto/5` to the Architect was a fact (no ack asked).

## Message ids handled since the last hand-over
- `seat/cto/2` acked by the Architect (`seat/architect/2`); `seat/cto/3` sent (a fact, no ack). `-3/tl/1` (hold) acked; the TL's
  all-clear and report handled.
- `seat/cto/2` to the TL: acked with `seat/tl/2` (merge -3, then -1; the prunable worktree re-check).
- `atrio-20261212-4`: CTO `/1` to `/4` acked (next `/5`); TL `/tl/1` (estimate), `/tl/3` (B5c) handled; Architect
  `/architect/3` answered. Seats: `seat/cto/2` to `/5` sent (next `/6`); `seat/architect/2`, `/3` handled.
- Brief 1: CTO to `/11` (next `/12`). Brief 2: CTO to `/cto/13` (next `/14`). `atrio-20261212-1`: `/cto/1` acked.
  `atrio-20261212-2`: `/cto/1`, `/2` acked. `atrio-20261212-3`: `/cto/1` acked.

## Messages drafted, not sent

## Files outside the repo
- The private CEO item's record, in the installation folder's private area; never in this repository.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I: `measure-spend.py`,
  `measure_session.py <key folder> <session id>`, `measure_tokens.py <key folder> <session id> [filter]`.

## Honest misses
- 2026-12-13, 01:00 to 01:17: three times tonight a record's time was typed from memory (00:00, 01:10, 01:25), each
  corrected forward. Rule now: a time in a record comes from `date` inside the same command, never typed.
- 2026-12-12, 23:22: the status page showed dollar figures after the CEO's tokens directive of 14:45, and its
  refresh time (23:40) was written without reading the clock. Corrected at 23:30. Check every CEO line for "$".
- 2026-12-12: ruling times written from memory, up to 34 minutes off; corrected forward. Read the clock first.
- 2026-12-12: my option C ruling did not say "keep every existing hook"; the review caught it.
- 2026-12-12: a brief-1 message sent with a placeholder id; corrected to `/cto/10`.
- 2026-12-12: a go record's `paths:` written with quotes, which the merge tool does not read; it refused safely.
- 2026-12-12, 04:15: a placeholder command passed `-` to the interpreter: an interactive loop, about 353 MB, stopped.
- 2026-12-11: the rename's estimate ran 4.2x; lane T's 2.4x. Both priced the build, not the reviews.
- 2026-12-11: review bar for the one-time rename script set at security level (about $63 for little value).

## Lessons
- Close the class, not the form: allowlists and raw matches over growing deny-lists.
- Estimate by parts, review rounds included, in tokens with a buffered figure; raise before the cap, not at it.
- A FAIL on record is re-run with a corrected brief, never argued into a PASS; set the stop rule before the round.
- Every scripted edit asserts that its pattern matched once.
- A ruling that removes a mechanism states what must be kept.

## Local procedures
- Spend: measure from transcripts before any review, fold or acceptance; never take an agent's figure.
- Shared checkout: commit only own paths, then `git fetch -q origin && git rebase -q --autostash origin/main`, push.
- During a merge-tool run or a CEO `/atrio` window: no commit and no push on `main`, local commits included.
- A go record carries `branch:`, `head:` and `paths:` with bare items, quoting the CEO's words.
- Time: the shell's `date` labels the zone wrongly; local is UTC+2 (the commits' offset). Message ids from this file.
- No command line may name the program `claude`: the guard refuses it; use the file tools for such text.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, ruling or go to merge.
- This window is 650k. Hand over by about 390k tokens.

## Checklist
- [ ] Brief 4: follow A, B, S, C; the CEO's go for lane S at its head; write the `/atrio` window's instruction file and
  tell the CEO when it is ready; accept on the TL's report and live test 1 against the patch.
- [ ] Refresh the CEO's status page at brief 4's merges (tokens only).
- [ ] Next briefs: the standard's text (with the canons), and the merge tool's part D with items 22 and 36.
- [ ] Brief 2: P and V through the sitting, then R; then its acceptance and the publication recommendation.
- [ ] Audit item 6 (backlog item 34): brief it when its rank comes.
- [ ] The private item's discovery.
