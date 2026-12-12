# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; the M1 audit's item 7 asks for it whenever a piece of work
ends, not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-12, about 23:30 local. A new CTO window (seat generation 2), opened after the CEO's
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
- **`atrio-20261212-3`** (name map): PASS-WITH-MINORS at 3f80a346. The TL merges it first (`seat/tl/2`, acked).
- **`atrio-20261212-1`** (record rule): PASS-WITH-MINORS at 3481050f; the CEO's go is bound to that head. Merged after
  `-3`. On each merge report: accept on the board.
- **`atrio-20261212-2`** (consult): the revision's design is in (`docs/consults/atrio-20261212-2.md`, 6f817fe; about
  5.5M of 21M tokens). Waiting for the CEO: its three section 8 decisions (the TL seat as one skill plus a typed name;
  no re-test when the base moved only on the board; the canon beside the standard, CEO-gated, read at boot), and
  whether to build 5.4's settings-hook role guard now (item 33; a governing patch in an `/atrio` window, lock-out drill
  first), which makes B5c optional. Carry into the revision: the record's §9 sentence (a governing window writes its own
  record) and its §8 sentence (the CTO's own failed guard test goes to the CEO).
- **`ceo-trio-20261211-2`** (adoption readiness): lane T accepted (c1b098e). P and V through the sitting, then R.
- **`ceo-trio-20261211-1`** (guards): accepted (1dfde78), item 33 its named escape. B5c waits for the CEO's yes.
- **Item 12:** the Architect's window is the panel's first role window; it owes rows for a message arriving, an idle
  notice and its first compaction point. My `seat/cto/2` to it asked for its idle notice, as that test.
- **CEO pages:** the status page https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (last 07:20; refresh owed); the
  review pack https://claude.ai/artifact/V9HditXqmfneL7sr2g1KuQ.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- `seat/cto/2` to the Architect (sent about 23:25, idle notice asked).

## Message ids handled since the last hand-over
- `seat/cto/2` to the TL: acked with `seat/tl/2` (merge -3, then -1; the prunable worktree re-check).
- Brief 1: CTO to `/11` (next `/12`). Brief 2: CTO to `/cto/13` (next `/14`). `atrio-20261212-1`: `/cto/1` acked.
  `atrio-20261212-2`: `/cto/1`, `/2` acked. `atrio-20261212-3`: `/cto/1` acked.

## Messages drafted, not sent

## Files outside the repo
- The private CEO item's record, in the installation folder's private area; never in this repository.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I: `measure-spend.py`,
  `measure_session.py <key folder> <session id>`, `measure_tokens.py <key folder> <session id> [filter]`.

## Honest misses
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
- [ ] Accept `-3` and `-1` on the TL's merge reports.
- [ ] Put to the CEO: the revision's three decisions, the settings-hook role guard now (or B5c), with recommendations.
- [ ] Refresh the CEO's status page.
- [ ] Item 12: the Architect's three panel rows; then the recipe to the private profile.
- [ ] Brief 2: P and V through the sitting, then R; then its acceptance and the publication recommendation.
- [ ] Audit item 6 (backlog item 34): brief it when its rank comes.
- [ ] The private item's discovery.
