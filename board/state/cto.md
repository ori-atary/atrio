# CTO state

Written only by the CTO, rewritten in place (STANDARD §8; the M1 audit's item 7 asks for it whenever a piece of work
ends, not only at the 60 % line); history is in git. This file is public: name a file outside the repository by a
placeholder, never a machine path, and never another project's internals.

Last event covered: 2026-12-13 04:11 local. Brief 4's code is on main (A 6a95529, B ddb624b, S 3fd4af7 on the CEO's go);
part C's files are final at 1313c31 (hashes checked); live tests 1 and 2 PASS; the window's instructions wait only for
the flake's fix (brief -3) and lane A2/B2 to merge, then READY. The CEO set the 2027 launch direction overnight.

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
- **2026-12-13, overnight, the CEO:** the 2027 launch, the two workstreams and P1 to P4 (`...-launch-2027-and-platforms.md`);
  CI, a per-project standard copy, a runner credential, the context line in percent
  (`...-ci-standard-copy-credential-and-percent.md`); the go on lane S (`...-go-compaction-roleopt-resume.md`); part
  C's fourth round (`...-part-c-round-4.md`).
- **The M1 audit, in the CEO's `/atrio` window:** "go on all, i accept all decisions" and, on items 12 to 15, "go on
  all". Recorded in the window's own record (2d41b55); applied in 0b0cd69 and 10ca86e. Item 15 in part (item 37).

## Work in flight (brief ids)
- **`atrio-20261212-4`** (83M granted, 124M ceiling): A, B, S merged; A2/B2 PASS-WITH-MINORS at e2dac4d7, waits for -3;
  part C final at 1313c31 (patch 26f458db..., APPLY.md 66713f52..., drill 97893934..., checked); live tests 1 and 2
  PASS (1.46M tokens). Rulings to `/cto/13` in the brief. Item 33 closes on live test 1b plus the window's record.
- **`atrio-20261213-3`** (the flake, fast, 3M): fix at adb242ac, its review running; merges first, then A2/B2.
- **The `/atrio` window:** `board/briefs/atrio-20261212-4/atrio-window.md` is DRAFT; mark READY when -3 and A2/B2
  have landed, then give the CEO the one line to paste (`/atrio`, then: "Follow board/briefs/atrio-20261212-4/atrio-window.md").
- **Consults accepted:** `atrio-20261213-1` (platforms and plugin; 9.4M of 18.5M) and `atrio-20261213-2` (percent; 6.4M of
  12M). Next TL briefs, after brief 4: the merge tool's part D with item 22; P1 (item 48, A13 first, CI item 50); P2
  (item 49, with the validate allowance as a guard-code lane); item 54 (the gauge's window).
- **Directions to carry:** items 39 to 56; the Duet boundary (requests only through the CEO; tell the CEO before any
  move in `docs/`); `docs/facts.md` is the public source (latest aa35d4b, 79d6448).
- **CEO pages:** status https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (01:17); the review analysis
  https://claude.ai/artifact/9k3NSoZATeA2ZFSxSZ2pNo.

## Messages received, not yet handled

## Messages sent, not yet acknowledged
- None open.

## Message ids handled since the last hand-over
- `seat/cto/2` acked by the Architect (`seat/architect/2`); `seat/cto/3` sent (a fact, no ack). `-3/tl/1` (hold) acked; the TL's
  all-clear and report handled.
- `seat/cto/2` to the TL: acked with `seat/tl/2` (merge -3, then -1; the prunable worktree re-check).
- `atrio-20261212-4`: CTO `/1` to `/13` acked (next `/14`); TL to `/tl/32` handled. `atrio-20261213-1`: CTO `/1` to `/3`.
  `atrio-20261213-2`: CTO `/1` to `/3`. `atrio-20261213-3`: CTO `/1`. Earlier for brief 4: CTO `/1` to `/4`; TL `/tl/1` (estimate), `/tl/3` (B5c) handled; Architect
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
- Measure a brief's use at each merge, the TL window included; never only at acceptance (brief 4 ran 2.1x unseen).
- Price a long brief's TL window at its real late context (about 400k a request), not 200k.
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
- [ ] Mark the window READY when -3 and A2/B2 land; give the CEO the line; after the window, accept brief 4 (item 33).
- [ ] Accept brief -3 on the TL's report.
- [ ] Next briefs: part D with item 22; P1 (item 48); P2 (item 49); item 54. Status note to the CEO at each milestone.
- [ ] Refresh the CEO's status page when the window is ready.
- [ ] Brief 2: P and V (V's Linux half now in item 48), then R.
- [ ] The private item's discovery.
