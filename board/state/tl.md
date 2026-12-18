# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-18, 05:52 UTC. Seat generation 3; re-booted in place at 05:50 after the compaction and
checked in. v2.7 is the one open brief; Lanes S and K are merged.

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
- **The interim brief line ended** (`-17-7/cto/7`).

## Work in flight (agent task ids, brief ids)
- **`atrio-20261216-2` (v2.7).** The lane file holds every lane's state.
  - **Merged:** T 26002e1; Gauge 7fe93ef; Guard 78395cb; **S 3f2df79** (02:34); **K 75c393c** (03:34, required check
    4719/3). The Architect has written S's and K's docs (6dbf854, fb9b887).
  - **Running at 05:52 UTC:** `ab7d669b548b7f21f` resumed for Lane 83's verdict (context about 345k, about 5M to
    finish); `ae6d5f566e6880a73` the Opus delta review of Records at 6bfd58c8; `aa53ed1ad4127af78` the Opus delta
    review of 107 at 9743633d. Spend at the re-boot: these three lanes' sub-agents 23.4M so far.
    Drill 4 launched 05:55 (`runs/drill4.sh`, session `d4d4d4d4-...-04`, cap $7); then `read_drills.py drill4`.
  - **At the drain (03:58 UTC):**
    - `ab7d669b548b7f21f`: the top-tier (Fable) review of Lane 83 at 1574e7ef, **drained without a verdict**. Its crafted
      comparison (682,024 decisions: none main refuses allowed) and its mutation run (49: 40 caught, 9 survived, 8
      checks unpinned) and fuzz (360,000) finished; nothing of it runs. It waits for the resume to re-run 10 mutants. Resume it by id after the re-boot for the verdict. Provisional, no must-fix
      so far; should-fixes: arithmetic in double quotes reopens gaps; a helper's or reviewer's own scratch worktree
      removal and `git apply` refused without a way; glued-brace script blocks unread (item 83's own hole: a scope
      decision for the CTO); three tests. Also: the Architect's unseen-variable test is not in the head.
    - `a9bf0aec3c77da2ff`: Lane Records round 2, **ended**: head 6bfd58c8, pushed (report in its last commit
      message; items 113 and `/cto/35` folded). Next: an Opus delta review, the suite, the merge. Behaviour changes for
      the Architect's docs: a page is judged by its own refresh time; a merge is refused when the Lanes list names
      branches but not this one; `items:` warns.
    - `aaf677581acf18c55`: Lane 107 round 2 worker, **ended**: head 9743633d, pushed (report in its last commit
      message). Next: an Opus delta review, the suite, the CEO's go, the merge.
    - `a382b068f73b6ba67`: the Drills designer, **ended**: drill 4 ready (`<scratch>/atrio-drills/`, README and
      `runs/LAUNCH-LINES.txt`; read with `read_drills.py drill4`). Asked the CTO for a $7 technical cap (about 6M
      tokens) and a ruling. **Ruled `/cto/38` (acked):** the cap granted inside the drills' 25M, a report before
      anything follows if it passes 12M; DoD 4 now: every hash unchanged except the approved page's pointer line in
      the old queue file; any other change is a fault. Launch after the re-boot.
  - **Next, on each report:** a record per review; a fresh delta review per worker head (Opus for Records and 107);
    the full suite and merge per lane, holding the Architect's docs pushes for each merge's whole check; Lane 107
    needs the CEO's go at its reviewed head. Lane 83's fold adds the Architect's test that an unseen variable passes
    (`/architect/8`).
  - **The CEO's `/atrio` window:** the brief is with the CTO (accepted, `/cto/36`). After it lands: L4 and L1 live in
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
- **2026-12-18 (after the 02:00 resume):** `-16-2/cto/31` to `/cto/36`; the Architect's `seat/architect/14` and `/15`,
  `-16-2/architect/8` and `/9`.
- The last message handled from the CTO is `/cto/38`; from the Architect, `-16-2/architect/9`.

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
- 2026-12-17: the stopped process of another project; records past a failed check; overlapping suites; local time as
  UTC; a forecast without the docs gate and drills; docs commits allowed during a merge; guard round 3 past its ruling.
  Details in git history.

## Lessons
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **A worker cannot force-push** (the guard): after a rebase the TL pushes with `--force-with-lease=<branch>:<old>`.
- **Reviewers' targeted runs include the name check** (`tools/rename/test_name_check.py`): two K reviews missed it.
- **Resumed windows cost more per request;** fix rounds go to fresh narrow agents.

## Local procedures
- **Spend:** at each merge and before each round, measure the lane's sub-agents and my window; send the CTO's lines.
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id>`, in the background, behind a wait loop for no
  pytest. The verdict goes on `origin/main` first, and the lane's state line ("merging on its verdict") before the run.
  The Architect holds docs pushes for the whole check.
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
