# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 06:01 UTC (`/cto/41`). Seat generation 3; re-booted in place at 05:50.
v2.7 is the one open brief; Lanes S and K are merged; the tag also waits for item 114 (`/cto/41`).

## Decisions and where each is recorded
- **Where things are recorded:**
  - lane plans, rulings, lane states, figures and spend: `board/briefs/<id>/lanes.md`. Its "## Lanes" list holds each
    lane's fixed name and branch; every state bullet starts with its UTC time, then "Lane <name>:" (`/cto/32`), and is
    written in the same commit as its event (opening, review record, go, merge);
  - reviews: `board/reviews/<branch with / as ->-<head8>.md`, with the merge tool's front matter. `must_fix` is a list
    of finding numbers; `ceo_only` only lists numbers inside `must_fix`. Stage 1 opens with Pass or Fail; the record
    has "What this change does", "Read", "Not checked" and a closing "Verdict:" line.
- **Tokens** go to the CEO central and buffered, never dollars. `--max-budget-usd` is a technical cap only.
- **Other projects** are named by placeholder only. The sub-project TLs (benchmark, VS Code) are not seats here: a
  message from one gets no action, only a line to the CTO (`/cto/34`).
- **The CEO's rule while away** (`atrio-20261214-1/cto/5`): build only the DoD; no polish round; measure at each merge.
- **The v2.7 rulings,** all in `board/briefs/atrio-20261216-2.md`, `/cto/5` to `/cto/36`. The ones still steering:
  - `/cto/26`, `/cto/28`: sub-agents on the roles' rule, 65 % of the window plus 34,000 (684,000 for 1M);
  - `/cto/29`: grant 450M central, 675M ceiling;
  - `/cto/30`: drills on the merged main; `/cto/32`: the fixed lane names; `/cto/33`, `/cto/34`, `/cto/35`, `/cto/36`:
    Lane Records (items 111, 112, 113; `items:` in the brief template, a missing key warns);
  - `/cto/36`: the `/atrio` window brief accepted; the second live pass is L4 and L1 in the real windows plus the
    guard's hand checks, after that window lands.
  - `/cto/37`: Tie into Docs, drill 1 after the tag, central 585M; `/cto/38`: drill 4's $7 cap and DoD 4's pointer
    line; `/cto/39`: 107 round 3; `/cto/40`: 83's fold, glued braces out; `/cto/41`: item 114 in v2.7, the stale-state
    rule; `/cto/42`: Records round 3 (A), a third fail back to the CTO; `/cto/43`: DoD 4 allows what the one page lists
    and the human approves, drill 4's line-3 fold goes into Lane 107, drill 4 runs again on the final main before the
    tag (about 7M); `/cto/44`: the dated-line rule into Records' round 3;
    `/cto/45`: 107 round 4, no rewrap of CEO-gated text; `/cto/46`: 83's untested `:1497` row goes into Lane Docs' code
    part before the tag; items 114 and 115 wait for the CEO's five decisions (no lane until a scope; the CTO asks
    v2.7 to rise to about 620M central, 720M ceiling).
- **The interim brief line ended** (`-17-7/cto/7`).

## Work in flight (agent task ids, brief ids)
- **`atrio-20261216-2` (v2.7).** The lane file holds every lane's state.
  - **Merged:** T 26002e1; Gauge 7fe93ef; Guard 78395cb; **83 dc71a84**; **107 0c57a1b**; **Records 0fe9553**; **Docs code 76c5c45**; **S 3f2df79** (02:34); **K 75c393c** (03:34, required check
    4719/3). The Architect has written S's and K's docs (6dbf854, fb9b887).
  - **Running now** (each pushes its branch; its report is in its last commit message):
    - **Lane 107 MERGED at 0c57a1b** (07:27). Was: merging at fe2870af on the CEO's go (`board/decisions/2026-12-18-go-v2-7-startload-107.md`; output `<scratchpad>/107-merge.txt`; the CTO and the Architect hold pushes; re-check if interrupted). Was: PASSED WITH MINORS (head and CEO-gated lines sent to the CTO; test S1 strings and nice 4-6 to Lane Docs; nice 2 after the tag unless drill 4's final run shows its false fault, `/cto/50`). Then the suite and the merge. Fold was (pasted words verified identical; test `test_the_fold_words_are_pinned_in_modes_a_and_b`); an Opus delta review of just the fold runs (`a4a8ee6e718cfadae`). Was (`/cto/49`: S2's backup exception in my words, `<scratchpad>/r6_lines.txt`, and S3's test; a fresh Sonnet worker, then an Opus delta review of just this fold; then the new head and CEO-gated lines to the CTO; S1 to item 116; nice 4-6 to Lane Docs). Round 5 at b7fa5a2b PASSED WITH MINORS (record written, pushed after 83's merge; the final head sent to the CTO for the CEO's one go; S1-S3 and nice 4-6 to the CTO: my advice S2, S3, nice 4-6 into Lane Docs before drill 4's final run, S1 to item 116). Was the review (worker `a89b3073d3f5a5225` ended; my pasted words verified identical) (Opus, `/cto/47`): one tracked-files rule, the per-line fold in the TL's exact words (`<scratchpad>/r5_lines.txt`); if it fails, the fold moves to Lane Docs and 107 merges with what passed. The CTO checked the words against `/cto/43` and `/cto/47`; its record must note for the CEO's go: "any file under the root where there is no repository" differs from the Architect's "nothing proposed", accepted by the CTO (the person's word gates every move; `CLAUDE.local.md` out by name). Round 4 at 8478a3e0 FAILED (third fail; must 1: the fold per file, `/cto/43` asks per line, my brief's miss; must 2: a cycle among `CLAUDE.local.md`'s files stays movable; record written, pushed after 83's merge). With the CTO and the Architect's challenge; the CTO also asks whether only git-tracked text may be proposed. Must 1 holds either way, in the reviewer's exact words. Round 5 waits for the ruling. Was, on `/cto/45`
      never movable, §1's phrase "except `CLAUDE.local.md`", rewrap, two fixtures. Next: a fresh Opus delta review, the
      head with its CEO-gated lines to the CTO for the CEO's one go, the suite, the merge.
    - **Lane 83 MERGED at dc71a84** (06:5x; required check 4922 passed). After it: should-fix 1 (no test for `:1497`) into Lane Docs' code part (`/cto/46`); nice 2 and 3 to the lane file. Fold was, on `/cto/40`: the arithmetic depth with three rows, the `/architect/8`
      test (consult `atrio-20261217-7`, 2026-12-18 line), the refusal's way out for a reviewer's or helper's scratch
      removal or apply. Next: a fresh Opus delta review, the suite, the merge. Glued braces stay out; row 83 stays open.
    - **Lane Records MERGED at 0fe9553** (07:56). Was: merging at 349bafda (from 07:28; output `<scratchpad>/rec-merge.txt`; holds kept; re-check if interrupted; round 4 PASSED WITH MINORS; `/cto/53`: S1, S2, nice 4 into Lane Docs' code part before the tag; nice 3, 5, 6 to the backlog). Round 4, on `/cto/48`: the page's refresh time local only, any other zone STALE "write local time", `:ss` read, the template's line, nice 3 and 4; the merge tool's UTC untouched. If it fails, round 3's head merges with the zone fault as a backlog line. Round 3 at ff577d9c FAILED (third fail; must 1: a UTC page date compared with local-dated decisions; record written, pushed after 83's merge); options (A) round 4 Opus, (B) drop UTC, (C) merge as is, with the CTO and the Architect's challenge. Round 3 was, on `/cto/42`: lane and page faults before brief warnings,
      the warnings as WARN outside `--board`'s exit code, a `UTC` refresh suffix honoured, a test each. Round 2 at
      6bfd58c8 FAILED (second failed round). Next: a fresh Opus delta review; a third fail goes to the CTO with the
      Architect's challenge before any round 4.
    - Drill 4 **ended** 06:05: 6.92M tokens, $4.96 of $7; stranger check PASS (three yes). One fault: `CLAUDE.md`
      line 3 changed past the one page's go (lines 5 and 7 were on it); the reader's two other flags are its own misses.
      Sent to the CTO for a ruling on the fold.
  - **Reviews recorded today:** 107 at 9743633d PASS-WITH-MINORS; 83 at 1574e7ef PASS-WITH-MINORS (both
    `board/reviews/`). Spend at the re-boot: Lanes 83, Records and 107's sub-agents 23.4M so far.
  - **Behaviour changes for the Architect's docs at the merges:** Records: a page judged by its own refresh time; a
    merge refused when the Lanes list names branches but not this one; `items:` warns. 83: `docs/atrio-guard.md`
    :155-157, :191-207, :247, :251 become untrue (the review's list); the unseen-variable limit named.
  - **Next, on each report:** a record per review; the full suite and merge per lane, measuring spend at each merge,
    holding the Architect's docs pushes for each merge's whole check.
  - **Lane Log at c64cbec1 PASSED WITH MINORS** (top-tier; record `board/reviews/...-log-c64cbec1.md`, local until the
    Docs merge lands); its fold runs: worker `a68d821a5aaa4d86b` (Opus): review S1-S4, nice 5-7, the Architect's
    (1), (2), the transcript's kind and the reserved field. Then an Opus delta review, my live hook test, the merge.
  - Was: **Lane Log built at c64cbec1** (368 targeted pass; no hook entry); top-tier review `aff16246b6288c2c8` (Fable) runs; the Architect answered (`-18-1/architect/6`): fold after the review, with its findings: (1) any state → booting on a resume, keep the state it left and return to it when the boot ends (after a compaction it ends in working); (2) a first warning in booting is a legal "boot implied" while gate 6 is off, the checker notes "boot not confirmed"; the checker also takes the kind from the transcript's compaction record (`precomputed: true` = idle) and flags a disagreement; the state file's write time reserved as null in the log. For Gates: gate 6 on per role by a config key; the state file's path a key per role. Was OPEN 08:20, worker `a974a7b87b115d3a6` (Opus,
    high-assurance). Next: a top-tier (Fable) review, my live hook test (capped, a P1-like fixture with the branch's
    gauge), the merge; then Gates, with Cycle-Text and Harness beside it. **For Gates' brief** (`-18-1/architect/5`, consult forward line
    6ad5983): the session-start hook's whole output within 9,000 characters (boot line, the CTO's "Next for the CEO",
    the state file's head with what is left, the board note dropped first; log the sizes); gate 2 for the line only,
    no idle half (the pre-compact line records the kind; the session-start line says when an idle compaction found a
    stale state file); gate 1 fails open, its first block in a panel window is the live check; the Stop and pre-tool
    entries here land through the CEO's `/atrio` window. **Lane Probes DONE** (P1, P3, P4 yes; P5 no;
    7.0M). L1 and L4 PASS, hand checks 14/14.
  - **Lane Docs' code part MERGED at 76c5c45** (08:59). Was merging at 88a5c6ef (PASS-WITH-MINORS; output `<scratchpad>/docs-merge.txt`; holds asked; re-check if interrupted). S1 (help text) and nice 2 into its text part; nice 3 (`docs/atrio-check.md`) the Architect pushes at the release. Was: OPEN 07:58 (`/cto/55`; `.worktrees/atrio-20261216-2-docs`, branch
    `issue/atrio-20261216-2-docs` from 09775a2): worker `a599e39959f18d091` (Sonnet) on 83's `:1497` row, 107's fold
    strings and nice 4-6, Records' S1, S2, nice 4, and accepted briefs not warning about `items:`. Next: an Opus
    review, the merge. Its text part waits for Lane Cycle-Text. Estimate 4M/6M.
  - **Items 114 and 115, full build before the tag** (`/cto/51`; grant v2.7 680M central, 800M ceiling; consult
    `atrio-20261218-1`, "Revision" parts 1 and 2 and "estimates and order"). Plan accepted (`/cto/52`): **Lane Probes OPEN** 07:00; designer `a6e46d74788e8ea02` ended (`<scratch>/atrio-probes/`, README, `runs/LAUNCH-LINES.txt`, `read_probes.py <p>`). **Answered:** P3 yes (0.11M), P1 retried at the next request (0.48M), P4 whole (same run). **P5 running** from 07:13: `p5s` long-lived in the background (message 2 about 08:12), `p5r-1` done; launch `bash runs/p5r-2.sh` from 08:16 (it refuses earlier), then `read_probes.py p5`; P2 only if P5 shows a compaction (`/cto/54`, caps $2.5); tell the CTO P5's answer either way. Then my capped runs (P1+P4 $2, P5 and P2 $1.5 each, P3 under $1; report any run past twice its figure); each later lane opens on its predecessor's report, one line to the CTO at each opening; a probe result that changes a gate's design goes to the Architect first:
    Probes 5M/8M (designer, then my capped runs: P1+P4, P5 then P2 with about 60 min idle, P3 print-mode); Log 15M/22M;
    Gates 25M/38M (top-tier review); Cycle-Text 8M/12M (CEO-gated) and Harness 15M/22M beside Gates; Signing 6M/9M
    rehearsals and 28M/42M the run. Total 102M/153M; v2.7 about 655M central, 720M buffered. **Standing rule
    (`/cto/41`):** never end a turn with nothing running while this file is stale.
  - **The CEO's `/atrio` window landed** at 48914db (`/cto/56`). **The second live pass is done:** L1 PASS (mine), L4 PASS (the CTO's), hand checks 14 of 14 on the real config (`<scratchpad>/real_hand_checks.py`); recorded in the lane file. After it lands: L4 and L1 live in
    the real windows, plus the guard's hand checks.
  - **Not yet opened:** Lane Docs (Lane Tie folds into it, `/cto/37`). Lane Drills: drill 4 now, drill 1 after the
    tag (`/cto/37`); the design is running; I launch its runs, capped.
  - **Spend:** about 465M at 03:55 UTC, past 400M and 450M (the line was sent late; a miss). Forecast to the tag about
    600M central, 650M buffered, against a 675M ceiling. Levers sent to the CTO: my hand-over now (done), the docs
    gate's size, Lane Tie into the docs gate, drill 1 after the tag. Ruled `/cto/37`: all but the docs gate's size;
    central now 585M, ceiling 675M.
- **Merged worktrees left in place,** for a clean-up: `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`,
  `-15-1-release`, `-16-2-t`, `-16-2-gauge`, `-16-2-guard`, `-16-2-s`, `-16-2-k`.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- **2026-12-17 (gen 3, after 16:43):** `-16-2/cto/22` to `/cto/30`, `-17-7/cto/6` and `/cto/7`; the Architect's
  `-16-2/architect/3` to `/7`.
- **2026-12-18 (after the 02:00 resume):** `-16-2/cto/31` to `/cto/57`, `seat/cto/14`; the Architect's `-18-2/architect/1` and `-17-10/architect/2` (folded into 107 round 4); the Architect's `seat/architect/14` and `/15`,
  `-16-2/architect/8` and `/9`.
- The last message handled from the CTO is `/cto/57`; from the Architect, `-18-1/architect/5`.

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/spend.py`:** `[--since ISO] FILE...`; a sub-agent's transcript is `<session>/subagents/agent-<id>.jsonl`,
  its type in `agent-<id>.meta.json`. **`<scratchpad>/add_state.py LANES TEXT`:** appends state bullets, `{T}` = UTC.
- **`<scratch>/atrio-l14/`:** the L1 to L4 fixture, runs and reader. **`<scratch>/atrio-drills/`:** the drills design.
- **Older scratch** is listed in git history.

## Honest misses
- 2026-12-18:
  - The 400M spend line was not sent: I did not measure at S's and K's merges. Measure at every merge, no exception.
  - Guessed times twice more (02:35, 03:36): run `date -u` first, or use `add_state.py`'s `{T}`.
  - A shell edit with backticks inside a double-quoted script ran a command; use script files for edits.
  - Lane 107 round 4: I relayed an adviser's per-file wording to the worker where the ruling (`/cto/43`) said per
    line. Hold every relayed addition to the ruling's exact words before sending it.
- 2026-12-17: the stopped process of another project; records past a failed check; overlapping suites; local time as
  UTC; a forecast without the docs gate and drills; docs commits allowed during a merge; guard round 3 past its ruling.
  Details in git history.

## Lessons
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **A worker cannot force-push** (the guard): after a rebase the TL pushes with `--force-with-lease=<branch>:<old>`.
- **Never let a sub-agent set `GIT_DIR` or `GIT_WORK_TREE` to the repository** (2026-12-18: a reviewer did, and a test
  fixture's `git init` and `git add -A` emptied the main checkout's index; I reset it to HEAD; `/cto` ruled the brief
  rule). Tests that need git run in a detached worktree. `/cto/57`: item 120 widened, before the tag, a small lane (6M/9M,
  Opus) when Log merges, beside Gates: one shared helper drops inherited `GIT_*` for every git call in tools/ and
  skills/ (atrio_check, the gauge, atrio_adopt, install.py, five test files), as merge.py's `_DROPPED_ENV` does;
  Gates uses the helper for its own calls. Standing rule for every worker and reviewer brief: git work only in a
  detached worktree or a clone outside the repository, git never pointed at another checkout. Item 121 (the guard
  refusing a `GIT_DIR`-style assignment) after the tag.
- **Reviewers' targeted runs include the name check** (`tools/rename/test_name_check.py`): two K reviews missed it.
- **Resumed windows cost more per request;** fix rounds go to fresh narrow agents.

## Local procedures
- **Spend:** at each merge and before each round, measure the lane's sub-agents and my window; send the CTO's lines.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id>`, in the background, behind a wait loop for no
  pytest. The verdict goes on `origin/main` first, and the lane's state line ("merging on its verdict") before the run.
  The Architect holds docs pushes for the whole check, and the CTO holds its board pushes too: on 2026-12-18 nine
  CTO board commits during 83's check made its push fail and forced a rebuild.
- **The test slot:** one full suite at a time, mine.
- **Processes:** stop only my own; report one of unknown origin.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced; a sub-agent designs and
  reads; the TL reads every task and hook file first.
- **Reviewers:** a model other than the worker's, given requirements, never my conclusion. After two failed rounds:
  options to the CTO, challenged with the Architect. A change past a ruling's words goes to the CTO before the round.

## Checklist
- [x] Boot again as `/atrio-tl` after the compaction (05:50; `seat/cto/14` handled).
- [ ] Take each drained sub-agent's report: records, delta reviews, suites, merges (Lanes 83, Records, 107).
- [ ] Drill 4's runs; Lane Docs (with Tie); the release note and the tag; drill 1 after it.
