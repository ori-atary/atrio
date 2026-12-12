# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; audit item 7 asks for it whenever a piece of work ends,
not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-12, 16:46 local. The CEO's M1 `/atrio` audit is done (record
`.claude/atrio_record_2026-12-12.md`, 75d3934); the holds on `main` are lifted. Rewritten in place for audit item 7.

## Decisions and where each is recorded (`board/decisions/`)
- Earlier ones stand: v2.1 publish, roadmap and vision, vision gaps, public adoption, the guard review bar, the board
  contract and kit, v2.2, nested governing files, instruction files, the import check, `.gitattributes` governing,
  hidden text, live-test approvals, who may start Claude, the ATRIO rebrand and casing, the cut-over gos.
- **2026-12-12, the CEO:** VS Code panel roles (`...-vscode-panel-roles.md`, item 12); lane T's go (`...-go-atrio-
  skill-lane-t.md`, paths bare since e18bf3d); the guard-delivery road (`...-guard-delivery-road.md`, item 24: a
  tracked copy per project, armed by `/atrio`; installer or plugin delivers); estimates in tokens, several TLs, the
  Architect's knowledge home, a library (`...-tokens-and-org-shape.md`, items 29 to 32); the 12-run live sitting
  (`...-live-sitting-approved.md`); a canon per role and a private library (`...-role-canon-and-library.md`); the
  order after M1 (`...-order-after-m1.md`); the record rule's go (`...-go-atrio-window-record.md`).
- Grants are now stated in tokens (central and buffered); the harness caps live runs only in dollars.

## Work in flight (brief ids)
- **`ceo-trio-20261211-4`, the rename: accepted** 05:12 (ee8e41c, `retro.md`). Closed.
- **`ceo-trio-20261211-1`, the guards: held open** (`/cto/11`). Test 7 met by run B7 (`-2/tl/42`). Test 5 not met:
  run B5b found a governing write allowed after a compaction plus a resume (item 33, P0). B5c (~$0.20, a fresh
  session, write after the compaction, no resume) waits for the CEO's yes.
- **`ceo-trio-20261211-2`, adoption readiness (~$110 of $200 at 07:20):** lane T merged (e9bb4ee); live checks T1 and
  T2 PASS (`/tl/39`): **accept lane T on the board** (not yet written). The sitting goes on: P1 to P4 once lane P is
  rebased; V1 to V3 once lane V has a plan and harness. R and V remain.
- **`atrio-20261212-1`** (fast): land the window-record rule, `issue/atrio-window-record` at 3481050f; the CEO's go is
  recorded; the TL reviews and merges (acked).
- **`atrio-20261212-2`** (consult): the Architect designs the next revision of the standard; its token estimate
  comes first, then the grant.
- **The M1 audit's items for me:** 6 (the CEO's page as a board file plus a cap check: a TL brief, rank it), 8 (done:
  the measuring scripts are in the private folder), 9 (tidy the backlog: finished items out, rank order, the TL's
  old finding ranked). **For the CEO, in the audit window:** items 12 to 15 (boot test wording, §13 in role rules,
  each role commits its own state file, one home for the governing-path list), all S, my recommendation yes.
- **CEO pages:** the status page https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (last 07:20; refresh after the
  audit); the review pack https://claude.ai/artifact/V9HditXqmfneL7sr2g1KuQ.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- None. `atrio-20261212-2/cto/1` acked with the estimate; `/cto/2` granted 21M, ceiling 31M (f280905).
  `atrio-20261212-3/cto/1` (17:06, the name-check history fix; main fails the name check since 75d3934, so every
  merge is refused until it lands) acked; then the TL re-runs `atrio-20261212-1` on its go at 3481050f.
- Brief 1 accepted 16:50 (1dfde78, cost corrected at a141f41). Backlog tidied (107c17a).
- **The revision's design is in** (`docs/consults/atrio-20261212-2.md`, 6f817fe; about 5.5M of 21M tokens). Put to
  the CEO: its three section 8 decisions (TL seat as one skill plus a typed name; no re-test when the base moved only
  on the board; the canon beside the standard, CEO-gated, read at boot), and building 5.4's settings-hook role guard
  for today's three seats now (item 33; a governing patch in an `/atrio` window, lock-out drill first), which makes
  B5c optional. Still open with the CEO: audit items 12 to 15.

## Message ids handled since the last hand-over
- Brief 4: CTO `/1` to `/49`; TL to `/tl/57`; Architect to `/architect/11`. Closed.
- Brief 1: CTO to `/11` (next `/12`); TL `/tl/1`.
- Brief 2: CTO `/1` to `/4` (old scheme), `/cto/5` to `/13` (next `/14`); TL to `/tl/43`; Architect to `/architect/7`.
- `atrio-20261212-1`: CTO `/1` (acked). `atrio-20261212-2`: CTO `/1` (sent).
- Seat check-ins `seat/architect/1` and `seat/tl/1`; the audit window's pointer (16:45).

## Messages drafted, not sent

## Files outside the repo
- The private CEO item's record, in the installation folder's private area; never in this repository.
- Measuring scripts, in the installation folder's private area, each run with <PY> -I:
  - `measure-spend.py`: the old TL window (pre-rename transcript folder), calls times price, by brief;
  - `measure_session.py <key folder> <session id>`: one session and its sub-agents, calls times price;
  - `measure_tokens.py <key folder> <session id> [description filter]`: tokens per sub-agent from usage fields.

## Honest misses
- 2026-12-12: ruling times written from memory, up to 34 minutes off; corrected forward. Read the clock first.
- 2026-12-12: my option C ruling did not say "keep every existing hook"; the review caught it. A ruling that removes
  a mechanism states what must be kept.
- 2026-12-12: I sent a brief-1 message with a placeholder id; corrected to `/cto/10`.
- 2026-12-12: a go record's `paths:` written with quotes, which the merge tool does not read; it refused safely.
- 2026-12-12, 04:15: a placeholder command passed `-` to the interpreter: an interactive loop, about 353 MB, stopped.
- 2026-12-11: the rename's estimate ($120) ran 4.2x; lane T's ($20) 2.4x. Both priced the build, not the reviews.
- 2026-12-11: review bar for the one-time rename script set at security level (about $63 for little value).

## Lessons
- Close the class, not the form: allowlists and raw matches over growing deny-lists.
- Estimate by parts, review rounds included, in tokens with a buffered figure; raise before the cap, not at it.
- A FAIL on record is re-run with a corrected brief, never argued into a PASS; set the stop rule before the round.
- Every scripted edit asserts that its pattern matched once.

## Local procedures
- Spend: measure from transcripts before any review, fold or acceptance; never take an agent's figure.
- Shared checkout: commit only own paths, then pull with rebase and push; verify with a fetch. A pull that says
  "cannot rebase onto multiple branches" is another window's fetch racing: check status, then push.
- During a merge-tool run or a CEO `/atrio` window: no commit and no push on `main`, local commits included.
- A go record carries `branch:`, `head:` and `paths:` with bare items, quoting the CEO's words.
- Time: run `date` before writing any time. Message ids: numbered from this file, never a placeholder.
- No command line may name the program `claude`: the guard refuses it; use the file tools for such text.
- Fencing: check `.claude/atrio/seats/cto.json` names this session before a brief, ruling or go to merge.
- If this window re-boots in place: note the guard's refusal and the unchanged generation, and send both to the TL
  for brief 1's test 5.
- This window is 650k; the gauge reads 967k until lane P lands. Hand over by about 390k tokens.

## Checklist
- [ ] Accept lane T on the board (T1, T2 PASS).
- [ ] Audit items 6 and 9: rank item 6; tidy the backlog.
- [ ] Bring audit items 12 to 15 and B5c to the CEO.
- [ ] The Architect's estimate, then the consult's grant.
- [ ] Brief 2: P and V through the sitting, then R; then its acceptance and the publication recommendation.
- [ ] Brief 1: closes when test 5 is met.
- [ ] Refresh the CEO's page after the audit.
- [ ] The private item's discovery.
