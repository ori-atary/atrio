# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-21 22:21 UTC (the go on the models; PRs 9 and 10 in review; CIGate1 still merging; the lab's Python in). Seat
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
- **THE GO IS IN** (`2026-12-22-go-models-5-6.md`, `/cto/9`, `/cto/10`): workers and helpers Sonnet 5.6 at medium effort,
  reviewers Opus 5.6 at high; state the effort in every spawn; each lane line names the exact model read from the
  transcript. Signing runs: Claude Code 2.1.354, the role on Opus 5.6 medium, the fixture's sub-agent by full model id.
- **PR 9 REVIEWED, ready to merge** (`issue/atrio-20261219-1-spend127`, head f76b7ebe1c39168c5626775339c08d8c17ef6c27; its merging
  line is on main): run `tools/merge.py` once CIGate1 is out of it. **Running:** review of PR 10,
  agent `a3fd840f57f793f54` (`issue/atrio-20261219-1-checker79`, head f96b5de). Footers already removed.
- **CIGate1 is merging** at 8fdf73e on its standing PASS (`tools/merge.py`, background shell task `bsx1y48a9`, about 30
  min). When it ends: its MERGED line, the public check read, "released".
- **DRAINING since 2026-12-21 22:22 UTC** (short-step line, 281k): both reviewers told to finish and report; no new sub-agent before
  `handed-off`. Hand over in place when both have reported, or at 330k, or 40 minutes after that time.
- **NEXT, after the hand-over:** when CIGate1 lands, open lane Gauge272 from the new `main` (its worker brief is in `v2-7-2-prep.md`; Sonnet 5.6,
  medium). Merge PRs 9 and 10 on their verdicts. Then PR 12 after Gauge272; PR 11 after the v2.7.2 tag; PR 13 is a draft.
- **Linux runs, nothing launched:** Python 3.14.11 is in the lab (`~/atrio-lab/cpython-3.14.11`). Waiting on the CEO: Claude
  Code 2.1.354 (its installer starts the program: not mine) and his sign-in. Before a launch check the version and set
  DISABLE_AUTOUPDATER=1: its 2.1.353 was most likely a hand install on 12-19 (the CTO; not confirmed), not an auto-update. The CTO says when the CEO is done. Trial 14M/20M; item 145 3M/5M.
- **Before that:**
- The CTO's 12-21 scope (`2026-12-21-duet-report-choices.md`) is DONE and
  reported once (23:56 UTC): brief `atrio-20261220-1` (site 13 at 6a0692b, bench 2 at 188d9ec, vscode 10 at 5ce905e;
  `board/briefs/atrio-20261220-1/lanes.md`); atrio PR 8 merged at 733cd9d (lane Plan272), PR 7 at 8e06803 (Prop28),
  PR 6 at 882976c (lane Plugin, after one fix round, on the go `2026-12-21-go-plugin-pr6.md`). Spend since the
  re-boot, every window counted: 24.2M (past the 15M central, inside the 25M buffered; role windows 82%).
- **v2.7.2's plan is `docs/proposals/v2-7-2-trimmed.md`** (on main since 733cd9d): GuardQuote moved to 2.8; Claude
  Code 2.1.353 for both signing runs (the TL installs it on the Windows signing machine; the CEO signs in inside the
  Linux lab); the v2.7.2 note says GuardQuote's three forms stay known and open (settle the outside review's three
  more forms with the CTO before the note). Lanes, on the CTO's word: CIGate1's merge, GaugeFix (two reviews),
  Signing on Linux (WSL `atrio-bench`) and Windows 11, the README platforms line (go in advance,
  `2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md` item 2), CostPerTask, the cut.
- **Lane CIGate1:** worktree `.worktrees/atrio-20261219-1-cigate1`, branch `issue/atrio-20261219-1-cigate1`, head
  **8fdf73e457ae3c6174526f12eeeb1ad829b84a84**; reviews b406dac FAIL, 90a7dca PASS-WITH-MINORS, 8fdf73e PASS (records
  `...-cigate1-*.md`); the TL's live test PASSED (fixture `<scratch>/cigate1-live`). `/cto/8`: 18M central / 27M
  buffered accepted; it merges into v2.7.2 and its merge removes the conftest xfail mark (a small commit on the
  branch). Open with the CTO: block or name the "state file written but not committed earlier in the same call" case.
- **Merged lanes of this brief:** GuardFix 7d716f5, DocsFix 00041e6, PathsFix 877ceac, PublicCheck ed349fd, Cut271
  6d1969f (v2.7.1 tagged on it, tag f6c3967, install check passed), Plan272, Prop28, Plugin. For the backlog (lanes
  file): PathsFix's Nice 3; the plugin's nices 5-6 and the round's minors (two long lines; an output folder that
  contains the repository is allowed).
- gh is signed in, not on PATH: call it by its full path under Program Files.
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
- 2026-12-21 22:21 UTC to the CTO: the lab's Python is in; 2.1.354 and the sign-in are the CEO's, with the lines to paste.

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
- [x] The CTO's 12-21 scope: atrio-20261220-1 (site 13, bench 2, vscode 10) and atrio PRs 8, 7, 6 merged; accepted.
- [ ] atrio-20261219-1: v2.7.2 per docs/proposals/v2-7-2-trimmed.md (CIGate1, GaugeFix, Signing on Linux and Windows 11, the support matrix, CostPerTask).
