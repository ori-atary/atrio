# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-21 23:54 UTC (past the short-step line: draining, no new sub-agent until the re-boot; CIGate1's second merge run going). Seat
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
- **The go is in** (`2026-12-22-go-models-5-6.md`, `/cto/9`, `/cto/10`): workers and helpers Sonnet 5.6 at medium effort,
  reviewers Opus 5.6 at high; state the effort in every spawn; each lane line names the exact model read from the
  agent's transcript. A worker may go to Opus after a failed round.
- **DRAINING since 2026-12-21 23:54 UTC** (told to finish and report): agent `a0b69fe31499bbb4c`, branch `issue/atrio-20261222-6-words28`, items 24 to 31, from
  541f935; agent `a51db67d7a278083b`, the Opus review of `issue/atrio-20261222-6-templates28` at e384ed8. Hand over when both have ended.
- **After the re-boot, in this order:** (1) the short Opus check of Words28's new head (items 24 to 31), then that head to the CTO; (2) when CIGate1 lands:
  Monitor149's merge, "released" to the Architect only between merge runs or at their end, Gauge272's opening, the Linux trial signing.
  Ended (the reviewers of PRs 9 and 10, `a463d535a10320783` and `a3fd840f57f793f54`, have reported).
- **Lane Monitor149** (item 149, `/cto/11`; 4M/8M): PASS-WITH-MINORS at 69d73196335f273bf12a4788865e8ad5ea9685b6, record on
  main, merging line written: READY. Merge it FIRST after CIGate1 (lane C waits on it), then PRs 9 and 10. After the merge: the Architect adds "or in a
  role window that no seat file names" to `docs/atrio-guard.md` (should-fix 1), and a capped live test that a Monitor call
  reaches the hook. Until it is merged no agent uses the Monitor tool to change files or push.
- **2.8, brief `atrio-20261222-6`** (85M/125M; contracts in `board/briefs/atrio-20261222-6/lanes.md`; `/cto/2`: build and review now, merge
  only after v2.7.2's tag; a new head on A must show every gated file's text identical, else it goes back to the CEO).
  - Lane Words28 (A): PASS-WITH-MINORS at 541f935 (record on main); items 24 to 31 of the lane file are being folded. Then a short check of those eight
    by a fresh Opus reviewer (a new head needs its own record), then the head to the CTO TONIGHT, for the CEO in the morning. B needs no new rebase for it.
  - Lane Templates28 (B): head e384ed8cec96114c4553e91fa34c6c7fd57f2334 on A's 541f935, pushed, in its Opus review. On a PASS: its record; it merges after
    A, both after v2.7.2's tag.
  - C (GuardQuote, unlisted tools, `ROLE_MATCHER` with Monitor) after Monitor149. D: the role skills' text with `/cto/3`'s additions, for the `/atrio` window.
  - Size C in its lane file, from Monitor149's measured spend, BEFORE it opens; A (additions included), B and D are sized there.
  - Milestone reports only: the trial signing's result, lane A ready for the CEO, or a stop.
- **CIGate1 is merging** at 8fdf73e (`tools/merge.py`, second run, background shell task `bagfsho2j`, started 23:16 UTC; the first was refused at the
  suite's 3,600 s limit, no test failed). When it ends: its MERGED line, the public check at that commit read, then the next two.
- **Lane Spend127 (PR 9): ready to merge** once the merge tool is free: `issue/atrio-20261219-1-spend127`, head
  f76b7ebe1c39168c5626775339c08d8c17ef6c27; record and merging line are on main.
- **Lane Gauge272: open it from `main` as soon as CIGate1 is merged.** Its worker brief, sizes (18M/31M) and its two
  reviews are in `board/briefs/atrio-20261219-1/v2-7-2-prep.md`: the conftest mark off first, then findings 7, 8, 9, then the seat change (`/cto/13`) in its own commits.
- **Lane Checker79 (PR 10): ready to merge** after Spend127: `issue/atrio-20261219-1-checker79`, head
  1ee5d6a199b12c3ca7aaad9f8783af80c064c434; record and merging line are on main.
- **PR 15** merges as a document (the CTO, 12-22) once its top carries the dated line under "Who decides what" in `docs/consults/atrio-20261222-7.md`.
  Duet is out of usage: our own worker adds that line on its branch, and any small fix to PR 12 or 11, with the usual review (the CTO, 12-22). PRs 13 and 16 wait.
- **After them:** PR 12 (1b63628, `issue/duet-125-git-env-scan`) after Gauge272; PR 11 (`issue/duet-87-merge-deletes-branch`)
  after the v2.7.2 tag; PR 13 (item 17) and PR 15 (item 55) are
  ready: review them after 9, 10 and 12. PR 16 (item 145) is a draft. The "Generated by" footer comes off each before its merge (9 and 10
  are done). The bench TL has atrio-bench 3, the vscode TL atrio-vscode 12.
- **Linux runs, NOTHING LAUNCHED, ruling `/cto/12`:** the lab user's own settings name the benchmark's key, which the harness uses
  before a sign-in. Every lab run sets its config folder variable to `~/atrio-lab/signin` for that run only; the CEO signs in
  there (new steps from the CTO). BEFORE the first launch show, starting no model, that the folder holds a sign-in and that
  no key and no key helper is set in it, in the fixture's settings or in the run's environment (`ANTHROPIC_*` and the like);
  else stop and tell the CTO. Never read or change the lab user's own settings.
  - **The CEO signed in (12-22 01:17 local); my check of the folder and the login shell holds** (lane line 12-21 23:2x UTC). LEFT before the launch:
    the built fixture's settings name no key and no helper; and right after the start, the stream's first event must show the key source as none,
    else stop the run at once. The CTO's go for the trial stands on that; next they expect its result.
  - Order, once that holds and CIGate1 is on main: the trial signing (14M/20M), then nothing more (item 145 runs on 2.8's candidate, `/cto/13`). The first Linux
    fault stops it and goes to the CTO. The trial's lane line goes to the bench TL (faults, tokens).
  - Ready in `~/atrio-lab`: `cpython-3.14.11`, `venv` (pytest), `atrio` (a clone, pull it first). Config:
    `<scratchpad>/sign_config_run3.json` with `subagent_model` as a full id. The launch needs the program's folder on
    PATH, DISABLE_AUTOUPDATER=1, medium effort through the environment (confirm it from the transcript), 2.1.354.
  - Duet's run sheet only with `/cto/12`'s change; its step 3 and A5 pass `-` as a script, which the guard refuses.
  - After the Linux signing run is recorded: remove the scratch folders and the sign-in, tell the CTO.
- **The main checkout:** the CEO's `/atrio` window has edits there. No rebase with autostash until it commits: if behind,
  `git merge --ff-only` before committing, or wait.
- **The definitions name the exact models and efforts now** (checked: a spawn with nothing stated ran Sonnet 5.6, medium).
- **v2.7.2's plan is `docs/proposals/v2-7-2-trimmed.md`,** amended by the go above (2.1.354, not 2.1.353). The order after
  Gauge272: the signing on Linux and Windows 11 on one mechanism commit, the facts page, the README platforms line (go in
  advance, `2026-12-19-go-v2-7-1-readme-floor-and-linux-line.md` item 2), the cut and its note. The note says GuardQuote
  moved to 2.8 and its forms stay open (settle the outside review's three more forms with the CTO first).
  `.github/workflows/check.yml` still installs 2.1.353: gated, the CEO's go at its head.
- **Merged lanes of this brief:** GuardFix 7d716f5, DocsFix 00041e6, PathsFix 877ceac, PublicCheck ed349fd, Cut271
  6d1969f (v2.7.1's tag), Plan272 733cd9d, Prop28 8e06803, Plugin 882976c. For the backlog: PathsFix's Nice 3, the
  plugin's nices 5-6 and its round's minors, Spend127's three nices, CIGate1's open case (named in the docs).
- gh is signed in, not on PATH: call it by its full path under Program Files.
- The terminal has 2.1.354 since 12-22 (the CTO), so the Windows signing no longer waits for it.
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
- 2026-12-21 22:46 UTC to the CTO and the Architect: booted again in place (no reply needed). The Architect holds docs commits until I say released.
- None waiting. `atrio-20261222-6/tl/1` was answered by `architect/1`, acked.

## Message ids handled since the last hand-over
- 2026-12-22 local: the CTO's start, `atrio-20261219-1/cto/9` and `/cto/10`, `/cto/13`, the lab's version note; `atrio-20261222-6/cto/1` to `/cto/3`; `atrio-20261222-6/architect/1`; the night plan (`2026-12-22-the-night-with-the-cto.md`: the CTO decides what is theirs tonight; gated text, v2.7.2's note and tag, and the benchmark's key wait for the CEO).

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
- **Gate 1 counts a spawn as a record too:** the state file is written and pushed after the last spawn or message of a turn.
- **No PowerShell tool, connectors or shipped skills on this checkout** since 2026-12-22 (`atrio-20261222-8`): Bash only.
- **One long test run at a time:** while a merge runs, no agent runs the guard's, `test_atrio_check.py`'s or `test_merge.py`'s tests; say so in each brief.
- **Before recording a verdict,** look in the reviewer's transcript for a compaction (STANDARD §5): `compact_boundary` in its `subagents/agent-*<id>.jsonl`.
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
