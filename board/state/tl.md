# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-20 22:30 UTC (the CTO's scope of 12-21 local: site 13, bench 2, vscode 10 MERGED; PR 8 and PR 7 merging on PASS records; PR 6 next; before that: v2.7.1 tagged and its install check passed; STOPPED until the weekly reset; the v2.7.1 cut MERGED at 6d1969f, public check green; WEEKLY LIMIT: after the CTO's tag only the install, then stop; no CIGate1 merge, no v2.7.2 lanes, no new agents, no extra messages until the week resets; the v2.7.1 cut merging; Cut271 built at 7c71cdd, in review; the CEO wants v2.7.1 finished now: lean, one review, minors named; Cut271 commits local, push next; the badge's go in; /architect/3 relayed to the Cut271 worker; lane Cut271 opened; PublicCheck MERGED at ed349fd; all v2.7.1 lanes on main; waiting for the CTO's note and tag). Seat
generation 3. v2.7 is tagged (990fd7a on f8d0edd); `atrio-20261216-2` is done. The open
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
- **The CTO's 12-21 scope** (decision `2026-12-21-duet-report-choices.md`; budget 15M central, 25M buffered, one fix
  round per PR, one report at the end with tokens; started 12-21 after the re-boot): (1) brief `atrio-20261220-1`:
  site PR 13 (head 7fc4d70), atrio-bench PR 2 (1c37a85), atrio-vscode PR 10 (4856231; its CI failure is main's own,
  12cfb2a), one fresh review each, then `gh pr merge` on each repo's road; (2) atrio PR 8 (de7c16a) reviewed, merged
  via an `issue/` branch and `tools/merge.py` (it takes only `issue/<slug>`), adopted as v2.7.2's lanes plan with
  GuardQuote moved to 2.8 and Claude Code 2.1.353 for both signing runs; (3) atrio PR 7 (6cf568b) merged as a
  document only; (4) atrio PR 6 (a787ec9) LAST: one fresh Opus review, then the heads of its three gated files to the
  CTO for the merge gos, then merge. Reviewer agents (Sonnet): site `ac867b0d0478897c1`, bench `ac45bb309def753cc`,
  vscode `aa59facd256bd1070`, PR 8 `a6dc0ce818d1c7a03`, PR 7 `a3ede7a28473a326d` (all ended). Spend start: the
  re-boot, 12-20 about 22:15 UTC. Site, bench, vscode MERGED (lanes file `board/briefs/atrio-20261220-1/lanes.md`).
  PR 8 and PR 7 on `issue/atrio-20261219-1-plan272` and `-prop28` (records pushed in 6d1bcb1); both merging serially
  in background shell task `bkxkim0ni` (`<scratchpad>/merge-plan272-prop28.sh`). PR 6's Opus review (agent
  `a09f1562137069682`, ended): PASS-WITH-MINORS at a787ec9, should-fixes 1-3 + nice 4 in ONE fix round: lane Plugin,
  worktree `.worktrees/atrio-20261219-1-plugin`, branch `issue/atrio-20261219-1-plugin` from a787ec9, Sonnet worker
  `ad19badfcedbe62bb`. Then one fresh review at the new head, the compaction-roleopt SKILL.md head to the CTO (the
  other two gated heads sent: skills/atrio/SKILL.md 41636d4, check.yml a787ec9), the CTO's go records, merge.
  Round DONE: head 0ec13ea (gated commit = the head, that file only), sent with its diff to the CTO 22:44, who takes
  it to the CEO for a fresh yes and then writes all three gos together. Fresh Sonnet review of the round: agent
  `ae900013de458977c` (ended): PASS-WITH-MINORS at 0ec13ea (record `...-plugin-0ec13ea9.md`; test_rename 271 passed in
  the worktree). The CEO's yes and the merge go: `board/decisions/2026-12-21-go-plugin-pr6.md` (all three paths, head
  0ec13ea). PR 8 MERGED at 733cd9d, PR 7 at 8e06803 (task `bkxkim0ni` ended). Merging line pushed 23:29; NOW
  `tools/merge.py issue/atrio-20261219-1-plugin 0ec13ea9e09a485a538b8b1ba9d632237b5a43c4 --brief atrio-20261219-1`,
  then the ONE final report to the CTO with tokens (`tools/atrio_spend.py`).
  gh is signed in, not on PATH: call it by its full path under Program Files. No Architect window is listed today.
- **Merged (v2.7.1):** GuardFix at 7d716f5 (head 9a9cd50; the CEO's choice A, waiver 28108f9; 5845 passed);
  DocsFix at 00041e6 (head ab83358; R9 and the floor line on the CEO's goes; 5850 passed); PathsFix at 877ceac
  (head 0c00709; 5865 passed). Spend at the last merge since 16:40: 127.1M (role windows 73.4M, 58%).
- **Lane PublicCheck: MERGED** at ed349fd (12-20 22:25; 5867 passed, 1 xpassed). Spend since 16:40 12-19: 173.6M (role windows 65%). Main released. Later: the README badge commit, for its own CEO go via the CTO.
- **Lane Cut271:** worktree `.worktrees/atrio-20261219-1-cut271`, branch `issue/atrio-20261219-1-cut271` (from 65fb3c3); BUILT at 7c71cdd04a5e176f86a3f332eb4726b6fb7e5c6c (badge 938e1e0; head and badge sent to the CTO 22:48); review PASS-WITH-MINORS (record `...-cut271-7c71cdd0.md`; agent `a9eff19c1a92e50e1` ended); goes: the note a598968, the badge 2026-12-20-go-v2-7-1-cut-readme-badge.md; MERGED at 6d1969f5ad1fa1a0428a4065893bf8549b9a9f43 (5868 passed); public check run 50553048427 GREEN; released; sent to the CTO 23:49. v2.7.1 TAGGED by the CTO on 6d1969f (tag f6c3967); my install check PASSED (23:50; reported). STOPPED until the weekly reset: then, on the CTO's word, CIGate1's merge into v2.7.2 and v2.7.2's lanes. the worker was agent `a7884b2188c13181d` (Sonnet, started 12-20 22:26): the cut, facts.md/adopting.md v2.7.1, the badge README-only last commit; the badge's go 99cdc50 IN; `/architect/3` wording and the test change (the standard's phrase pinned to STANDARD.md's first line) SENT to the worker; then one Sonnet review, the heads to the CTO (the badge's go), merge; then the CTO tags.
- **Lane CIGate1:** worktree `.worktrees/atrio-20261219-1-cigate1`, branch `issue/atrio-20261219-1-cigate1`, head
  **8fdf73e457ae3c6174526f12eeeb1ad829b84a84**; reviews: b406dac FAIL (a real gate-1 defect, on main: a state commit
  then a decision commit in one shell call in the same second passed Stop), 90a7dca PASS-WITH-MINORS, 8fdf73e PASS
  (records `...-cigate1-*.md`). The TL's live test PASSED (fixture `<scratch>/cigate1-live`). `/cto/8`: the overrun to
  18M central / 27M buffered accepted; it merges AFTER v2.7.1's tag, into v2.7.2's signed set; the merge removes the
  conftest xfail mark (a small commit on the branch once PublicCheck is on main). Open with the CTO: block or name the
  "state file written but not committed earlier in the same call" case; the docs name it (default).
- **v2.7.1 to finish:** PublicCheck's merge; v2.7.1's release note (via the CTO) names the open guard quoting forms
  (`...-guardfix-9a9cd501.md`) and the gate-1 defect as known, fixed in v2.7.2; the CTO tags and publishes the Release
  from its section of `skills/atrio/RELEASE.md` (Releases for v2.6, v2.6.1, v2.7 are published: ReleaseOps' notes for
  those are done).
- **v2.7.2, next:** CIGate1's merge; GuardQuote (one shell-quoting reader for Bash and PowerShell, on path words and
  the `GIT_` name match; Opus worker, Opus review; 25M central, 38M buffered; decision
  `2026-12-19-guardfix-merge-and-guardquote.md`); GaugeFix (two reviews); Signing on Linux (WSL `atrio-bench`) and
  Windows 11, same mechanism commit, capped $50 a run; then the README platforms line on the CEO's go in advance
  (`2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md`, item 2); CostPerTask. For the backlog (in the lanes file):
  PathsFix's Nice 3 (`_join` reads a Bash `/tmp/x` as outside the repository).
- **Branches (`/cto/2`, `/cto/3`):** keep the 12 unmerged local `ceo-trio` branches and `.worktrees/atrio-20261216-2-spend`;
  the merged lanes' worktrees (guardfix, docsfix, pathsfix) may be removed after their branches are deleted by the CTO.
- **After v2.7 (for the CTO, in v2.7's lane lines):** the signing marks' and the release note's minors; GaugeFU nices
  1-3; Docs-Tie nices; HarnessFU N-1; RecordSkip nice 1; MarksFix S1's test and the `SLACK_S` comment; Gate1Bash's
  nested-folder gap; the drill's blank-line minor; drill 1. This repository's own `.claude/` settings lack gate 1's
  shell entry until a CEO `/atrio` window.
- **Spend:** take a total with `tools/atrio_spend.py spend --since 2026-12-19T16:40:00Z` at each merge.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 12-21 to the CTO: re-booted; ack of the 12-21 scope.

## Message ids handled since the last hand-over
- 2026-12-19: `/cto/78` to `/cto/92`; `atrio-20261219-1` and its `/cto/1` to `/cto/8`; the Architect's `-18-1/architect/13`, `-16-2/architect/40`, `/41`,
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
- 2026-12-20 22:29 UTC: the v2.7.1 lane lines of the last window were stamped a day and two hours late (the cut's
  merge, "12-20 23:49 UTC", was 12-19 23:20 UTC by its commit). Stamp lane lines from `date -u`, never by hand.
- 2026-12-19 22:52 UTC: the state commit's check and push ran in one command again (only my commit went). Two calls, always.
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
- **No co-author line** in any commit of mine or my workers' (the CEO's note 1, `2026-12-21-ceo-five-notes.md`; it
  overrides the harness's attribution text). Delete the "Generated by" footer from an outside PR's description before
  merging it (note 2).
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
- [x] atrio-20261219-1: v2.7.1, tagged on 6d1969f, install check passed (PublicCheck, GuardFix, PathsFix, DocsFix, ReleaseOps; green public run; the CEO's go on
  its note; the CTO's tag and Releases).
- [ ] atrio-20261219-1: v2.7.2 (GaugeFix, Signing on Linux and Windows 11, the support matrix, CostPerTask).
