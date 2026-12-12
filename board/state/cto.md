# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; the M1 audit's item 7 asks for it whenever a piece of work
ends, not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-12, 23:52 local. The CEO accepted the revision's decisions and the guard build (23:25)
and the direction on releases and measurement (about 23:42); briefs -3 and -1 accepted; brief 4 sent. A new CTO window (seat generation 2), opened after the CEO's
`/atrio` window closed; its boot: the guard refused a `.claude/` write naming the governing path. State rebuilt from
the window's record (`.claude/atrio_record_2026-12-12.md`, 2d41b55) and git.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones stand: v2.1 publish, roadmap and vision, vision gaps, public adoption, the guard review bar, the board
  contract and kit, v2.2, nested governing files, instruction files, the import check, `.gitattributes` governing,
  hidden text, live-test approvals, who may start Claude, the ATRIO rebrand and casing, the cut-over gos.
- **2026-12-12, the CEO:** VS Code panel roles (item 12); lane T's go; the guard-delivery road (item 24); tokens, several
  TLs, the knowledge home, a library (items 29 to 32); the 12-run live sitting; a canon per role and a private library;
  the order after M1; the record rule's go (`...-go-atrio-window-record.md`).
- **The M1 audit, in the CEO's `/atrio` window:** "go on all, i accept all decisions" and, on items 12 to 15, "go on
  all". Recorded in the window's own record (2d41b55); applied in 0b0cd69 and 10ca86e. Item 15 in part (item 37).

## Work in flight (brief ids)
- **`atrio-20261212-4`** (the role guard in the settings file, high-assurance): brief sent as `/cto/1` at 23:53. Next: the
  TL's token estimate by part; I bring the CEO the grant in one line; then A and B; C in the CEO's `/atrio` window.
- **`atrio-20261212-3` and `-1`: accepted** 23:52 (merged ca41d9c and 90c4042; the TL's report, lane files a669e76).
- **`atrio-20261212-2`** (consult): design accepted by the CEO (`...-revision-decisions-and-guard.md`). Next briefs: the
  standard's text with the canons; the merge tool's part D with items 22 and 36. Carry into the revision: the record's §9
  and §8 sentences, and the tokens rule (`...-tokens-in-every-project.md`) into §10 and §3 CTO.
- **The CEO's direction on evolution** (`...-evolution-releases-and-measurement.md`): items 39 to 42. Item 40 may be
  time-bound: ask the Architect to confirm the harness's transcript retention from the docs.
- **`ceo-trio-20261211-2`** (adoption readiness): lane T accepted. P and V through the sitting, then R.
- **Item 12:** the Architect's panel window: rows 1 and 2 seen; this CTO window is the panel's second role window.
- **CEO pages:** the status page https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (refreshed 23:30, tokens only); the
  review pack https://claude.ai/artifact/V9HditXqmfneL7sr2g1KuQ.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- `atrio-20261212-4/cto/1` to the TL (23:53).

## Message ids handled since the last hand-over
- `seat/cto/2` acked by the Architect (`seat/architect/2`); `seat/cto/3` sent (a fact, no ack). `-3/tl/1` (hold) acked; the TL's
  all-clear and report handled.
- `seat/cto/2` to the TL: acked with `seat/tl/2` (merge -3, then -1; the prunable worktree re-check).
- Brief 1: CTO to `/11` (next `/12`). Brief 2: CTO to `/cto/13` (next `/14`). `atrio-20261212-1`: `/cto/1` acked.
  `atrio-20261212-2`: `/cto/1`, `/2` acked. `atrio-20261212-3`: `/cto/1` acked.

## Messages drafted, not sent

## Files outside the repo
- The private CEO item's record, in the installation folder's private area; never in this repository.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I: `measure-spend.py`,
  `measure_session.py <key folder> <session id>`, `measure_tokens.py <key folder> <session id> [filter]`.

## Honest misses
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
- [ ] Brief 4 (the guard): send, take the TL's token estimate, bring the CEO the grant in one line.
- [ ] Tell the CEO when to open the `/atrio` window (after parts A and B merge and C is reviewed); write its
  instructions as a file: apply C after the drill, the token rule into the installation profile, its record.
- [ ] Next briefs: the standard's text (with the canons), and the merge tool's part D with items 22 and 36.
- [ ] Item 12: the Architect's three panel rows; then the recipe to the private profile.
- [ ] Brief 2: P and V through the sitting, then R; then its acceptance and the publication recommendation.
- [ ] Audit item 6 (backlog item 34): brief it when its rank comes.
- [ ] The private item's discovery.
