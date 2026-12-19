# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-19, 13:44 UTC (Docs-Text merging again, task bgyug7xp2; holds asked). Seat generation 3.
Re-booted in place at 12:12 UTC 12-19. v2.7 (`atrio-20261216-2`) is the one open brief.

## Decisions and where each is recorded
- **Records:** lane plans, rulings, lane states, figures and spend in `board/briefs/atrio-20261216-2/lanes.md`. Its
  "## Lanes" list names each lane with ONE branch per entry (added at the opening, in the same commit); every lane has
  state lines "- <date> <HH:MM> UTC Lane <name>: ...". Reviews in `board/reviews/<branch with / as ->-<head8>.md`
  with the merge tool's front matter: `ceo_only` is `[]` or must-fix NUMBERS, never text.
- **Tokens** to the CEO central and buffered, never dollars; `--max-budget-usd` is a technical cap only.
- **Messages to the CTO only for events that change a decision:** merges, openings, verdicts, rulings needed,
  overruns; no acks of acks.
- **The CEO's rule while away:** build only the DoD; no polish round; measure at each merge.
- **LEAN TO THE TAG (the CTO, 11:39 UTC 12-19; the CEO has about 8% of his weekly usage left):** only LedgerText's
  merge, run 3, drill 4, the release note, the tag. No optional reviews, no polishing, minors after the tag; Sonnet
  wherever the class allows; to the CTO only results and real decisions. If run 3 fails: report and STOP.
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
- **Running:** none at the hand-over. LedgerText BUILT at **88963c6** (Sonnet, about 58k tokens; the ledger item says to
  start the sub-agent now with the Agent tool, not a background shell command, not deferred; 177 signing tests;
  report in its last commit). Review PASS WITH MINORS 11:27 UTC (record `...-ledgertext-88963c66.md`); run 2's diagnosis DONE (lane line 11:26: no product fault; marks 5/6 and the stale leg are the marks', the prompt line beats gate 1). **`/cto/89`:** fold onto LedgerText: step 2 BUILT at 2c27c42, delta review PASS WITH MINORS (record `...-ledgertext-2c27c425.md`); fix round BUILT at 873ff73 (184 tests; the prompt's last line tied to the DONE end; a test); short delta check PASS (record `...-ledgertext-873ff73f.md`); MERGED at 5015adc 12:03 UTC (5646 passed); released. RUN 3 PASSED (12:13 lane line: 14 PASS, 0 FAIL, the ignored-warning leg NOT EXERCISED; 13.5M). **`/cto/90`:** it signs v2.7 after the release road's ONE strong-tier reviewer (docs/releases.md step 1: the handed-over state file, the summary, the first steps after the boot; not `secret/`); then `sign_marks.py record` under board/reviews/ naming the leg "unproven live, unit tests only"; no fourth run. SIGNED 12:18 UTC: reviewer PASS-WITH-MINORS, record `board/reviews/signing-v2.7-run3-20261219.md` (minors after the tag, lane line). DRILL 4'S FINAL RUN CLEAN (12:30 lane line: 11.16M; `/cto/43` fold works; reported). `/cto/91`: accepted; stranger check PASSED (12:31 lane line). RELEASE NOTE: review of 8ab1f7d PASS WITH MINORS (record), delta check PASS WITH MINORS (record `...-releasenote-8a4aee04.md`); MERGED at 8148f29 (13:11 lane line; 0.30M; released to both). WAITING: the CEO's go on the note's text (the CTO asks him); a change he asks for is a short follow-up lane before the tag; the tag is the CTO's. DOCS-TEXT NOW (`/cto/92`, before the tag; the tag on its merge commit): delta check of 98ea3f3 PASS (record `...-docs-text-98ea3f3b.md`, merging line 13:13). merge REFUSED at 13:42 (a stale test pin of the old gate 1 sentence; lane line); the fix BUILT at 839f172 (one assertion in skills/atrio/test_atrio_templates.py; 79 passed; the detached fix worktree removed); delta check PASS (record `...-docs-text-839f1723.md`, merging line 13:44) ; MERGING again since 13:45 UTC (background task `bgyug7xp2`; holds asked), a new record and merging line, holds, `<scratchpad>/merge-docstext.sh` (tools/merge.py issue/atrio-20261216-2-docs-text 98ea3f3b897f1ceaa1dd7f38818211264ff5ab39 --brief atrio-20261216-2), the head now 839f172342042ee66f0ff90cc19d2ab85218d760). On EXIT 0: lane line, released, the full merge commit to the CTO. The CEO's GO on the note is recorded (the CTO). The TAG IS THE CTO'S (docs/releases.md step 4: no TL creates or pushes a tag); the CTO asked me to tag at 13:19 and I declined, offering step 5's scratch-clone install check after the CTO pushes the tag. After the tag: the minors in the lane lines, drill 1.; lane OPENED (12:31): worktree `.worktrees/atrio-20261216-2-releasenote`, Sonnet worker; then one fresh review, merge, the note to the CTO for the CEO's go, the tag (the CTO's). Docs-Text after: its record's `ceo_only` fixed to [] at 12:31 (the go record carries the content); still check whether the docs-only heads after 6ffa01e need a new verdict, then a new merging line. Then the release note to the CTO, the tag (the CTO's). S1 pasted on Docs-Text at **98ea3f3b** (verified; sent to the CTO 12:07). Then merge, run 3 (mark 6 accepts an early hand-over with the drain empty or complete; mark 5 STAYS strict, so the workload asks the role to work on to the line; leg_stale counts only the final stop; the prompt's last line no longer overrides a gate; the review's minors); then one delta review over both, one merge, run 3.
- **NEXT, in order:**
  1. **Run 2's diagnosis** (`/cto/81` form, agreed by the CTO 11:22): one narrow helper, about 1.5M, on run 2's fixture
     `<scratch>/atrio-signing-run2-20261219` (marks in its `marks.json`): marks 5 and 6 (no event at the hand-over
     line; handed-off before the line: the role handed over early) and mark 12 with the stale-state check (gate 1
     blocked twice at the end, one block per stop, yet the turn ended stale). For each: product, harness or mark, and
     what run 3 needs (a code lane, a config value, or nothing). Its answer goes to the CTO first; run 3 waits.
  2. **LedgerText:** on the worker's end, read its head and commit message; a fresh Opus review (fast class); record;
     merge on PASS (no CEO-gated path). Estimate 0.5M/0.8M.
  3. **Run 3, the run that can sign** (`/cto/87`, `/cto/88`; 12M/18M, cap $50): after LedgerText merges and run 2's
     fixes, build a NEW fixture from main with `--config <scratchpad>/sign_config_run3.json` (`subagent_items`
     Q-07/Q-08, `push_on_item` Q-13, `appendix_tokens` unchanged; `sign_config.json` itself unchanged); print the line
     with `sign_fixture.py command --model opus --max-budget-usd 50`; announce; launch it as ONE plain shell command,
     run in the background; score with `sign_marks.py run --work <W> --claude-version <from the stream's init>`; a
     reviewer, the record. Risk (a), readings shifting more than about 12k, accepted. Owed live: `tool_use_id`
     across the pre- and post-tool hooks; a post-tool hook on a failing shell call.
  4. **Docs-Text** (AFTER LedgerText's merge: a Sonnet paste of S1, the standard's gate 1 sentence, exactly as on the
     wording page, STANDARD.md only, onto this branch; its new head to the CTO; the CEO's go is in the Docs-Text go
     record) (branch `issue/atrio-20261216-2-docs-text`, head **98ea3f3b** (S1 on it): the CEO's go covers R1-R7, V1-V6,
     the helpers lines and the manual's M1/M2; go record `board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md`,
     in the tool's form). Merges with or after the tag. Before its merge: fix `...-docs-text-6ffa01ec.md`'s
     `ceo_only` (text → numbers or `[]`), and check whether the docs-only heads after 6ffa01e need a new verdict.
  5. **Drill 4's final run** (10M/14M) on the final main (`<scratch>/atrio-drills/`, `prepare.sh` with FORCE=1, a new
     RUN_UUID). **The tag waits for:** a signing run that passes, the docs gate, drill 4's final run. Drill 1 after.
- **Signing so far:** run 1 (08:46-08:54, 10.3M): with the merged tool 11 PASS, 2 FAIL (gate 1's), 2 NOT EXERCISED.
  Run 2 (11:10-11:21, 12.0M, fixture from 4544098): 9 PASS, 4 FAIL (marks 5, 6, 12, stale state), 2 NOT EXERCISED;
  gate 1 now blocks on shell commits. Lane lines 08:55 to 11:21.
- **Merged today:** RecordSkip 2e2c679, GaugeFU 870831c, Docs-Tie 52c65c6, HarnessFU b5ce880, **MarksFix 9627ab9**
  (0.42M vs 2.5M), **Gate1Bash 4544098** (0.55M vs 5M; its SKILL.md under the CEO's go
  `2026-12-19-go-v2-7-gate1bash-skill-and-manual.md`). This repository's own `.claude/` settings lack the shell
  entry: its windows keep the old gate 1 until a CEO `/atrio` window after the tag.
- **Backlog after the tag** (in the lane lines, for the CTO): GaugeFU nices 1-3; Docs-Tie nices; HarnessFU N-1;
  RecordSkip nice 1; MarksFix S1's test and the `SLACK_S` comment; Gate1Bash's nested-folder gap;
  `test_roleopt_named_seats.py::test_the_repository_config_stays_off` fails in a skills-only copy; STANDARD §8's gate 1
  wording (the Architect's A19, with the CTO).
- **Spend:** last total 2,032.6M (every window since 12-16 19:15, at RecordSkip's merge); take a new total with
  `tools/atrio_spend.py spend --since 2026-12-16T00:00:00Z` at the next merge. To the tag: run 3 12M/18M, drill 4
  10M/14M, the lanes' rest about 3M, plus my window.
- **Merged worktrees for a clean-up:** `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`, `-15-1-release`, and
  `-16-2-` `t`, `gauge`, `guard`, `s`, `k`, `83`, `107`, `records`, `docs`, `log`, `gitenv`, `spend`, `harness`, `gates`,
  `cycle-text`, `lines`, `item128`, `gaugefu`, `harnessfu`, `docs-tie`, `recordskip`, `marksfix`, `gate1bash`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- 13:44 UTC 12-19 to the CTO and the Architect: hold main, Docs-Text merging again at 839f172.

## Message ids handled since the last hand-over
- 2026-12-19: `/cto/78` to `/cto/92`; the Architect's `-18-1/architect/13`, `-16-2/architect/40`, `/41`,
  `-18-1/architect/14`, and acks of holds (no ack needed).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/merge-*.sh`** run `tools/merge.py` for a lane (copy one, change branch and head);
  **`<scratchpad>/sign_config_run3.json`** the tuned config; **`<scratchpad>/signing-prep.md`** the signing checklist
  (build, command, marks, levers in its step 5); **`<scratchpad>/marks-branch/`** a scratch export of the marks tool.
- **`<scratch>/atrio-signing-run-20261219`** (run 1), **`<scratch>/atrio-signing-run2-20261219`** (run 2): fixtures,
  streams, marks. **`<scratch>/atrio-drills/`** and older fixtures as before.

## Honest misses
- 2026-12-19:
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
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`; check that the stash is
  empty after. Never `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **Before a push,** `git log origin/main..main` in its own call; if it lists a commit not mine, ask its owner to push.
- **A worker cannot force-push** (the guard): I push with `--force-with-lease=<branch>:<old head>`.
- **A live start** is one plain start command with `-p ... --max-budget-usd N` written out in the shell command.
- **Check each lane's paths against `ceo_gated`** at its opening and before its merge. A CEO-gated text that must
  match code goes on the same branch (`/cto/85`), with a go record in the tool's form (`kind: go`, `paths` a list).
- **Fix rounds go to fresh narrow agents.** Spawn before the short-step line, or carry it into this file.
- **Gate 1:** write the state file LAST in a step (after the lane file and after any sent message).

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
- [x] MarksFix merged at 9627ab9; Gate1Bash merged at 4544098.
- [x] Run 2's diagnosis; LedgerText merged; run 3 SIGNED; drill 4 final clean; the release note merged at 8148f29.
- [ ] Docs-Text's merge (with or after the tag); drill 4's final run; the tag; drill 1 after it.
