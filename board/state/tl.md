# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-19, 21:19 UTC (SHORT-STEP LINE passed 21:19: draining, no new sub-agent; running: no sub-agent running (all ended); a background watcher of the public run at bcfba04; PublicCheck fix at bcfba04: review and public run running; CIGate1 ready for v2.7.2). Seat
generation 3. Re-booted in place at 12:12 UTC 12-19. v2.7 is tagged (990fd7a on f8d0edd); `atrio-20261216-2` is done. The open
brief is **`atrio-20261219-1`** (v2.7.1 and v2.7.2; grant 400M central, 550M ceiling, every window counted).

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md` for v2.7, and
  `board/briefs/atrio-20261219-1/lanes.md` for the open brief (its plan and estimates at the top). Each
  "## Lanes" list names each lane with ONE branch per entry (added at the opening, in the same commit); every lane has
  state lines "- <date> <HH:MM> UTC Lane <name>: ...". Reviews in `board/reviews/<branch with / as ->-<head8>.md`
  with the merge tool's front matter: `ceo_only` is `[]` or must-fix NUMBERS, never text.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Messages to the CTO only for events that change a decision:** merges, openings, verdicts, rulings needed,
  overruns; no acks of acks.
- **The CEO's rule while away:** build only the DoD; no polish round; measure at each merge.
- **The open brief's rules** (`atrio-20261219-1`): lean by default; workers near 150k; the economical tier for fixes and pastes; one full suite at each merge; one review per lane, two for GaugeFix; an overrun past 1.5x of a lane is news within the hour; the role windows' share at each merge; signing runs capped $50. `/cto/1`: plan accepted; Releases and remote branch deletion are the CTO's acts (the TL sends notes and lists); `.github/` merges only on the CEO's go at its head; Claude Code in the Linux lab (WSL distro `atrio-bench`) and the GitHub CLI are CEO steps, asked by the CTO.
- **Rulings steering now** (all in the brief): `/cto/60`-`/cto/65` (spend at every merge; workers and reviewers near
  150k context; a fresh narrow agent per step; Sonnet for text and fix rounds, Opus for gate logic and the signing
  checks; targeted tests only; the merge check is the one full run), `/cto/71`, `/cto/78` (after handed-off, work on in
  short steps and start narrow sub-agents; never wait for a compaction), `/cto/79` (caps $50 a run; a miss or a run past
  1.5x is reported before anything follows; another run needs the CTO), `/cto/80`-`/cto/88` (the signing runs and
  their fixes; below).
- **Standing brief rule:** git work only in the lane's worktree, a detached worktree or a clone outside the repo; no
  `GIT_*` variables; never `git stash`; never work around the guard; never name the start program in a shell command;
  stage by name; plain `git push` (the guard refuses `-q` for workers); LOCAL.md's machine rules.

## Work in flight (agent task ids, brief ids)
- **Running:** Lane DocsFix review PASS-WITH-MINORS at 3f00f7e (record `...-docsfix-3f00f7e6.md`); `/cto/6`: fix round BUILT at 73db908246d3bfa3b9db2d6d85abbfeae0b62095 (agent `a72e0781d50cbbbc7`, ended); its delta review PASS-WITH-MINORS (agent `a969a56aa25e834b3`, ended; record to write at the final head). The CEO's go on README 129-130 (record 2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md, 059c95d): PASTED at ab8335829a3800d718857c348114a055a2b3e552 (README-only; 25cbd1d the manual rewrap; agent `a39f4effc3fcc62e5` ended); its check PASS at ab8335829a3800d718857c348114a055a2b3e552 (record `...-docsfix-ab833582.md`); commit and head sent to the CTO 18:40 for the merge go; on it, merge; then one narrow Sonnet check of that delta, the record, and the README commit and head to the CTO for the merge go; the same record gives the go in advance for the platforms line after the Linux signing (v2.7.2 Signing lane). README 129-130 joins on the CEO go the CTO sends (my proposal sent 18:15); then merge (R9 go c40ace0 covers README at 4f1f333). Earlier: built by agent `afd94a41a09af5083` (Sonnet; worktree `.worktrees/atrio-20261219-1-docsfix`; findings 3's test, 6
  outside README, 15, 17, and R9 word for word on the CEO's go 3a04d0e in a README-only commit; started 18:07): on its
  end, tell the CTO the branch and head for R9's merge go. Also Lane PathsFix review FAIL at 72f230e (record `...-pathsfix-72f230e6.md`: Must 1 the `/tmp` mapping bypass, Must 2 `_plain` drops `~`); fix round 1 BUILT at 2b6bfa0 (agent `a6400845c69fb7d33`, ended; the 8.3 case not reproduced on D:); its delta review FAIL (record `...-pathsfix-2b6bfa0e.md`: Must 1, a test calls git outside run_git; all six earlier findings resolved); round 2 BUILT at 0c00709 (agent `a335a442a0ba09af4`, ended; 245 passed); reviewed PASS at 0c0070936b79a06f45ebf5f427b418c452f77eb2 (record `...-pathsfix-0c007093.md`); NEXT merge after GuardFix (merging line, holds, merge.py); it was agent `aecafc8bc7e989fb4` (Sonnet; worktree `.worktrees/atrio-20261219-1-pathsfix`, branch
  `issue/atrio-20261219-1-pathsfix`; findings 12, 13, 14, 20 and the Windows runner's `test_merge` short-path failure;
  started 17:50 UTC; then one Opus review). Also GuardFix's fix round 1 BUILT at 57aefcc94a3001a4f08e35bdd4b60269badbbbf2 (agent `a1076dc4f18e56295`, ended), its Opus delta review FAIL (the second; record `...-guardfix-57aefcc9.md`); `/cto/5`: (A); round 2 BUILT at 9a9cd50 (agent `afeb7a2cb834e526e`, ended); its delta review FAIL (record `...-guardfix-9a9cd501.md`), the THIRD: LANE STOPPED; options A/B/C sent to the CTO 18:20, `/cto/7` (1e632d6): the lane stops; the CEO chose A (d2bdfc7, 2026-12-19-guardfix-merge-and-guardquote.md): MERGE 9a9cd50; the merge tool needs a waiver of Must 1 at that head: waiver ON ORIGIN (28108f9; asked the CTO 18:31 for board/decisions/2026-12-19-waiver-guardfix-must1.md; ); the merging line fd03790 committed 18:33; the CTO holds; the Architect asked to hold; NEXT run tools/merge.py issue/atrio-20261219-1-guardfix 9a9cd50150597d4f32dd3c1757653dcf9ae6b93b --brief atrio-20261219-1 in the background once the merging line is on origin (the CTO's cd8428f was unpushed under it: asked the CTO to push). v2.7.1 note: the open quoting forms named as known and open. GuardQuote in v2.7.2 (Opus worker, Opus review, 25M central, 38M buffered). Before: a THIRD FAIL stops the lane and goes to the CTO (options sent 17:58); the review was started 17:50); the round was (Opus; Must 1-3, Should 4-7 of record `...-guardfix-9a5cc2d1.md`, FAIL; `/cto/4`: Should 6, the Windows drive-root delete, FIXED in this round, never a limit (too big: its size to the CTO first; told to the agent 17:41); a second FAIL goes to the CTO with options; started 17:40 UTC); then a fresh Opus delta review. Earlier: agent `a2797c4f214de9fc5`, the review of 9a5cc2d (started 17:33 UTC; returns a
  verdict, writes nothing; then the record, merging line, merge). Handed over in place at 17:32 UTC.
- **Lane PublicCheck:** branch `issue/atrio-20261219-1-publiccheck`, head **0b6258a** (an empty commit carrying the
  phase-2 report; the workflow change is 91f8137): the workflow writes junit.xml and posts one public annotation per
  failed test (the step "Name the failed tests"), capped at 45, plus "N failed in all". Run **50516914730** READ: Ubuntu fails finding 4's 3 (fixed on GuardFix), Windows 1 (`test_merge` short path, to PathsFix). NEXT for this lane: once GuardFix and PathsFix merge, rebase the workflow branch on main and run it green; then the README badge and limits (CEO-gated), the CEO's go on `.github/` at its head. The workflow merges only on
  the CEO's go at its head (`.github/` is CEO-gated); the README badge and limits are a later phase.
- **Built, waiting for review:** Lane GuardFix at **9a5cc2d1b1115d6ecd6f78b0034a42347accd115** (lane line). NEXT: on the review's end (agent above), ONE fresh Opus review (high-assurance; branch, head, the brief's findings 10, 11, 19, 4; read with
  git archive or a detached worktree), the record, merging line, `tools/merge.py`. Report the Windows drive-rooted
  hole to the CTO for the backlog with the merge.
- **NEXT:** each lane's review (GuardFix: Opus) and merge; PathsFix sized from PublicCheck's first run; DocsFix;
  GaugeFix when a slot is free; Signing after GaugeFix (Linux and Windows 11, same mechanism commit); CostPerTask;
  ReleaseOps (notes for the CTO's Releases for v2.6, v2.6.1, v2.7).
- **Branches (`/cto/2`):** the CTO deleted 30 merged remote branches and 12 `ceo-trio` ones. Locally 16:53: 29 merged worktrees and branches removed; KEPT: `.worktrees/atrio-20261216-2-spend` (an untracked scratch folder, unread) and the 12 unmerged local `ceo-trio` branches (the last refs to their commits; `/cto/3`: kept, to the CEO with the `design/*` set). The four `design/*`, `-20261214-11-standard`, `-20261215-2-readme` remote branches stay (the CTO takes them to the CEO).
- **After v2.7 (for the CTO, in v2.7's lane lines):** the signing marks' and the release note's minors; GaugeFU nices
  1-3; Docs-Tie nices; HarnessFU N-1; RecordSkip nice 1; MarksFix S1's test and the `SLACK_S` comment; Gate1Bash's
  nested-folder gap; the drill's blank-line minor; drill 1. This repository's own `.claude/` settings lack gate 1's
  shell entry until a CEO `/atrio` window.
- **DocsFix MERGED** at 00041e6 (19:32; 5850 passed). **PathsFix MERGED** at 877ceac (20:00; 5865 passed; spend 127.1M, role windows 58%). Main RELEASED 20:00. PublicCheck REBASED and pushed at fdd30c934feba84585821a70920b9da26c80b334 (was 0b6258a); public run 50533127234 READ: 1 failure on both runners, gate 1's test_a_decision_committed_after_a_state_only_commit_still_counts (passes on the desk). Lane CIGate1 OPENED 20:35 (worktree `.worktrees/atrio-20261219-1-cigate1`, branch `issue/atrio-20261219-1-cigate1`), BUILT at b406dac (agent `ac5ac5ca625158a73`, ended; a test race, the gate unchanged); its review FAIL (record `...-cigate1-b406dac3.md`: a real gate-1 defect, on main too, the same-second state-then-decision call); fix round 1 BUILT at 90a7dca (agent `ac88d28f525ae5fe7` ended; live scenario: one Bash call appending to board/state/tl.md, committing it, then writing and committing board/tl/d.md: Stop must block once naming the second commit; the reverse order must not); its delta review PASS-WITH-MINORS (record `...-cigate1-90a7dca1.md`); minors round BUILT at 8fdf73e (agent `ad82cadbdfd3fa8a8` ended); its check PASS at 8fdf73e457ae3c6174526f12eeeb1ad829b84a84 (record `...-cigate1-8fdf73e4.md`); LIVE TEST PASSED 21:12 (fixture <scratch>/cigate1-live: fwd blocked once naming the second commit, rev no block; about 0.26M tokens); READY: merge after v2.7.1's tag (`/cto/8`), removing the conftest xfail mark in the same merge (a small commit on the branch after PublicCheck merges). PublicCheck: `/cto/8` (c) xfail (not strict) of that test in the root conftest.py, PUSHED at 75e1bb94e4bd2070c00e7db632b130bd02a69fd2 (agent `ab1a1c3e03d9c980a` ended); public run 50537561626 GREEN (21:16; 0 failed on both runners); its review FAIL (record `...-publiccheck-75e1bb94.md`: a duplicate conftest hook kills the needs_claude skip); fix round BUILT at bcfba041722d33dd060d585a6bc70e684b904fd0 (agent `a0ed094691c85f7e2` ended); its delta review PASS (record `...-publiccheck-bcfba041.md`; agent `a0141f16ee70ec19c` ended); the public run at bcfba04 watched in the background (gh by full path; run list for the branch gives its id); on GREEN: on both, the head to the CTO for the CEO's go on .github/; on PASS the head to the CTO for the CEO's go on .github/, then merge; the agent was (Sonnet, started 20:43); then the public run again; v2.7.1's note names the defect as known, fixed in v2.7.2. gh: signed in by the CEO, not on this window's PATH: call it by its full path under Program Files. The CTO published the v2.6, v2.6.1, v2.7 Releases (ReleaseOps' notes for those done); then the README badge (CEO-gated) and the .github/ go; ReleaseOps notes; then v2.7.2 (GuardQuote, GaugeFix, Signing, CostPerTask). (PathsFix merge.py ran from 19:32).
- **GuardFix MERGED** at 7d716f5 (19:03; 5845 passed). Spend at that merge since 16:40: 124.3M (role windows 70.6M, 57%).
- **Spend:** v2.7's last total 2,032.6M (at RecordSkip's merge). For the open brief take a total with
  `tools/atrio_spend.py spend --since 2026-12-19T16:40:00Z` at each merge.
- **Older worktrees still present** (briefs -14-8, -14-11, -15-2): not in the deleted list; left.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 21:16 UTC 12-19 to the CTO: PublicCheck green, in review. (Earlier: CIGate1's trade, default name.)

## Message ids handled since the last hand-over
- 2026-12-19: `/cto/78` to `/cto/92`; `atrio-20261219-1` and its `/cto/1` to `/cto/5`; the Architect's `-18-1/architect/13`, `-16-2/architect/40`, `/41`,
  `-18-1/architect/14`, and acks of holds (no ack needed).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/merge-*.sh`** run `tools/merge.py` for a lane (copy one, change branch and head);
  **`<scratchpad>/sign_config_run3.json`** the tuned config; **`<scratchpad>/signing-prep.md`** the signing checklist
  (build, command, marks, levers in its step 5); **`<scratchpad>/marks-branch/`** a scratch export of the marks tool.
- **`<scratch>/atrio-signing-run-20261219`** (run 1), **`<scratch>/atrio-signing-run2-20261219`** (run 2): fixtures,
  streams, marks. **`<scratch>/atrio-drills/`** and older fixtures as before; **`<scratch>/cigate1-live/`** the gate-1 live fixture (`run.sh` rebuilds it with a fresh session id, `check.sh` reads a run).

## Honest misses
- 2026-12-19:
  - 16:54 UTC the push check and the push ran in one command again, with the CTO's b95dda5 in the list; the CTO's own push won the race and carried both, so nothing changed. The check and the push are two calls, always.
  - 13:42 UTC Docs-Text's merge failed its suite after 28 minutes on a test that pins the standard's old sentence: the delta check of a CEO-text paste ran no test. Before a merge, run the test files that read the changed paths (grep the tests for the file name) on the head.
  - 10:38-10:41 UTC Gate1Bash's merge was refused twice before its tests: `ceo_only` written as text in two review
    records, and fixing the record re-dated the verdict past its merging line. After any record fix, a new merging
    line.
  - 11:12 UTC I told the CTO that marks 4 and the push-on "cannot" be exercised headless; they can, by tuning. A paid
    run whose marks are known not to be exercisable is tuned before launch (`/cto/87` retro).
  - 08:55 UTC my push carried the CTO's 12db159: the check and the push ran in one command. Run the check, read it,
    then push in a separate call.
  - 06:31 UTC my hand-over push carried the Architect's local 2905e7c.
  - 02:41-05:57 UTC my window sat idle: a watcher loop matched its own command line. A merge runs only as a
    run_in_background task of its own.
  - Lanes opened without their "## Lanes" entry; board edits left uncommitted in the shared checkout; guessed times in
    lane lines (corrected before pushing).
- 2026-12-18: estimates that did not price calls times context (`/cto/65`); a CEO-gated path not flagged at an opening;
  main merged into issue branches; a push of another role's commit made in the same second.

## Lessons
- **The CTO's board commits push in the command that makes them:** an unpushed CTO commit seen is a race; fetch again
  a few seconds later before asking.
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`; check that the stash is
  empty after. Never `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **Before a push,** `git log origin/main..main` in its own call; if it lists a commit not mine, ask its owner to push.
- **A worker cannot force-push** (the guard): I push with `--force-with-lease=<branch>:<old head>`.
- **A live start** is one plain start command with `-p ... --max-budget-usd N` written out in the shell command.
- **Check each lane's paths against `ceo_gated`** at its opening and before its merge. A CEO-gated text that must
  match code goes on the same branch (`/cto/85`), with a go record in the tool's form (`kind: go`, `paths` a list).
- **Fix rounds go to fresh narrow agents.** Spawn before the short-step line, or carry it into this file.
- **Gate 1:** write the state file LAST in a step (after the lane file and after any sent message): send first, then write and push the state.

## Local procedures
- **Spend** at every merge: estimate, measured spend by round (`tools/atrio_spend.py agents`), rounds, the total
  (`tools/atrio_spend.py spend --since 2026-12-16T00:00:00Z`), the forecast.
- **Merge road:** the verdict and a "merging on its verdict <record>" line on `origin/main` first; holds from the CTO
  and the Architect; `tools/merge.py <branch> <full head> --brief <id>` in the background; my board commits after it;
  "released" to both.
- **Live runs:** mine, capped, one start per command, in a scratch fixture, announced; reported in tokens.
- **Reviewers:** fresh, given requirements, never my conclusion; near 150k context; after two failed rounds, options
  to the CTO.

## Checklist
- [x] v2.7 tagged (990fd7a on f8d0edd); install check passed.
- [ ] atrio-20261219-1: v2.7.1 (PublicCheck, GuardFix, PathsFix, DocsFix, ReleaseOps; green public run; the CEO's go on
  its note; the CTO's tag and Releases).
- [ ] atrio-20261219-1: v2.7.2 (GaugeFix, Signing on Linux and Windows 11, the support matrix, CostPerTask).
