# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-17, about 17:16 UTC. Seat generation 3, re-booted in place after the compaction. v2.6 and v2.6.1 are released (v2.6.1 tagged by the CTO on 20219d8). v2.7 is the
one open brief.

## Decisions and where each is recorded
- **Where things are recorded:**
  - lane plans, rulings, lane states, figures and spend: `board/briefs/<id>/lanes.md`;
  - reviews: `board/reviews/<branch with / as ->-<head8>.md`, with the merge tool's front matter. `must_fix` is a list
    of finding numbers (`[1, 2]`), never text. Stage 1 opens with Pass or Fail.
- **Tokens** go to the CEO central and buffered, never dollars. `--max-budget-usd` is a technical cap only.
- **Other projects** are named by placeholder only ("the first adopting project").
- **The CEO's rule while away** (`atrio-20261214-1/cto/5`):
  - build only the DoD and file findings outside a lane;
  - no polish round; fold a Nice-to-have only if almost free;
  - measure, and re-price at each merge.
- **The v2.7 rulings,** all in the brief `board/briefs/atrio-20261216-2.md`:
  - `/cto/5` to `/cto/20`: the grants, the helpers, item 83, the docs gate, the gauge narrowed (b), the outward tools,
    the guard's round 3;
  - `/cto/16`: the gauge is fixed at a 34,000 gap, with no learning (item 101) and a drain bound of 40 minutes;
  - `/cto/17`: five outward tools are refused to every sub-agent (a named limit is in the lane file);
  - `/cto/19`: the guard's round 3 runs on Opus; a third FAIL goes to the CTO, then the CEO;
  - `/cto/20`: L1 to L4 add a case-variant spawn check (item 102).
- **Interim rule** (`-17-7/cto/5`, until the guard lane merges): every sub-agent brief says "Use no connector (MCP)
  tool and send no message. Your final answer is your only report."

## Work in flight (agent task ids, brief ids)
- **`atrio-20261216-2` (v2.7)**, grant 360M / 540M (`/cto/18`). The lane file holds every plan, measure and state.
  - **Merged:**
    - T at 26002e1 (22.6M);
    - the gauge at 7fe93ef (55.0M, narrowed). This repository's live lines are 529,950 / 579,950 / 594,550.
  - **Lane S** (`issue/atrio-20261216-2-s`, worktree `.worktrees/atrio-20261216-2-s`, head 78030151): round 1 FAIL
    (6a4ae96). Rounds 2 to 4 done: **final head f58d08d0, PASS-WITH-MINORS with no should-fix** (records 93b38dd0,
    d8b20514, f58d08d0). Next: its full suite, then the drills and the CEO's go on f58d08d0. Round 2's fold was:
    - rebase onto main;
    - must-fixes 1 to 4: the drain bound 40; §7's "no timer" scoped to delivery; M and S the same in every project; a
      reviewer's or a helper's work is its final answer, with the drain's step 2 split;
    - should-fixes 5 to 8 and 10: I2 to the guard's final `_spawn_list`; a tie test to the gauge's constants and
      `CHARTER_CAP`;
    - nice-to-haves 11 to 14;
    - **plus** dropping S:415-416's "a gap the gauge learns" (found by K's review).

    Not S's: should-fix 9 (`templates/brief.md` charter section) and `tools/atrio_check.py:444`'s comment go to a
    later T fold; `docs/facts.md:18` goes to the Architect at the tag.
  - **Lane K** (`issue/atrio-20261216-2-k`, `.worktrees/atrio-20261216-2-k`, head af54e502): **stopped under §6**
    (FAILs 3bd945a and fff2c96).
    - **Ruled `/cto/21` (acked): option (a).** Size `autoCompactWindow` by a rule: the largest measured peak plus
      the 34,000 gap plus a margin. Write the rule in the lane file and the text (for example a reviewer at 400,000, a
      worker by the same rule from its own peaks). The setting is a ceiling, not a cost. A third FAIL goes to the CTO.
    - Round 3 at 25b24755: PASS-WITH-MINORS (reviewers 400,000, workers 500,000 by the lane file's rule). Its full
      suite is running (scratchpad `k-r3-suite.txt`). Round 4 **running** (Sonnet `a1ce4625d989569a6`): two
      should-fixes, nice-to-haves 3 to 7, and `board/CHARTER.md` in the generated CTO allowlist. Then a delta review.
  - **The guard lane** (`issue/atrio-20261216-2-guard`, `.worktrees/atrio-20261216-2-guard`, head 4a2c5538):
    **stopped under §6** (FAILs adf298d and 075bb73 at 42e39521, then 79e1dee).
    - Ruled `/cto/19`: round 3 on an **Opus** worker.
    - The Architect's design (`-16-2/architect/2`):
      - with `whole_repo` set, refuse as soon as an in-repo `rel` is found, before the `"."` and worktree branches;
      - a present non-table `spawn_agent_types` (null included) is malformed;
      - should-fix 3 (tests for a tools-only entry and for destructive forms) and nice-to-have 4 (the docstring).
    - Round 3 at 2ed63ee4: PASS-WITH-MINORS (Fable, record 436c56f). Round 4 **running** (Opus `a70d4e19f67254469`):
      3 should-fixes plus the line-continuation fix (`/cto/22`, acked). Then a delta review, the suite, merge, L1 to L4.
      Item 83's lane takes first: rd /s, cmd //c del, iex, git worktree remove --force (`/cto/22` (b)).
  - **Still to come, in order:**
    1. L1 to L4 at the guard lane's end (the TL's own capped headless runs, plus `/cto/20`'s case check).
    2. Drills 1 and 4 with T3 on the assembled tree.
    3. The docs gate (the manual; the tie test as its own lane; the outsider test). Its last step before the release
       note is the CEO's go on the README and vision wording (decision ed84adb); the newcomer's read is in v3.0.
    4. The CEO's gos on S and K (each bound with `git log -1 -- <path>`).
    5. The release note (K's later round) and the tag.
    6. A later T fold: `LOCAL.example.md` :37 and the floor; `atrio_check.py:444`.
  - **Spend:** about 218M at the gauge merge, measured by part in the lane file. Lines go to the CTO at 300M and 340M,
    measured at every merge. The TL window is the largest single cost, about 200k a request: keep the reading in
    sub-agents and batch the bookkeeping.
- **Merged worktrees left in place,** for a clean-up: `.worktrees/atrio-20261217-1-allowedtext`, `-5-logo`,
  `-15-1-release`, `-16-2-t` and `-16-2-gauge`.

## Messages received, not yet handled
- `/cto/20` needs no ack until L1 to L4 are planned.
- CTO (no ack): the bench epic has its own TL in another repository; a session calling itself the bench TL gets no
  action from me, only a line to the CTO.

## Messages sent, not yet acknowledged
- None.

## Message ids handled since the last hand-over
- **2026-12-17, generation 3 (this window, after the 08:50 re-boot):**
  - acked `atrio-20261215-1/cto/9`, then cut v2.6.1, merged at 20219d8 and accepted;
  - acked `atrio-20261216-2/cto/4` to `/cto/19`;
  - read `/cto/20`;
  - from the Architect, read `seat/architect/12` and `/13`, `-17-6/architect/2`, and `-16-2/architect/1` to `/7`.
- After the 16:43 re-boot: read the CTO's docs-gate note (no ack needed); checked in with both roles.
- The last message handled from the CTO is `/cto/21` and the docs-gate note. From the Architect, it is `-16-2/architect/2` on the guard
  design (local fe3044a, now pushed).

## Messages drafted, not sent
- None.

## Files outside the repo
- **The installation profile** (private): the machine rules for every sub-agent brief.
- **`<scratchpad>/spend.py`:** `[--since ISO] FILE...`. A sub-agent's transcript is
  `<session folder>/subagents/agent-<id>.jsonl`.
- **`<scratch>/atrio-p5/`:** part 5's and T1/T2's fixtures (`common/read.py` summarises a run).
- **`<scratch>/atrio-sit/`:** merge outputs.
- **`<scratchpad>/ms-measure/`:** the M and S scripts.
- **Older scratch** (probes, the G2 live check) is listed in git history.

## Honest misses
- 2026-12-17:
  - I stopped another project's idle `py` process on a wrong attribution (corrected at 075bb73). The rule:
    `-16-2/cto/17`, in Local procedures.
  - v2.7 passed 150M and 200M before I measured; now I measure at every merge.
  - Two records were committed past a failed `--record`, once through a pipe and once through `;`. The chain is now
    `check > /dev/null && echo CHECK_OK && git commit`.
  - Two test suites overlapped (45 s); the slot is now given explicitly.
  - The first E150 ended at its first reply (in print mode a reply ends the run).
  - A cost guess was written before measuring (7.0M, not 1.5M).
  - I wrote local time as UTC; use `date -u`. Twice more at 17:00 and 17:20 (guessed times); run `date -u` first.
  - Guard round 3 went past `/cto/19`'s words unasked. Now a worker brief says a change past its words is reported,
    not made, and it goes to the CTO before the round (`/cto/22`).
- **Older:** in git history.

## Lessons
- **The shared main checkout:** `git fetch -q origin && git rebase -q --autostash origin/main`, then push. Never
  `reset --hard`. A new file needs `git add` before `git commit -- <path>`.
- **The guard** counts every word claude in a command, even a mention. Rephrase.
- **Reviews:** a high-assurance lane needs a top-tier review. The harness's timing (when a record is written, when an
  idle compaction lands) defeated two gauge rounds, so test against measured order, not assumed order.
- **A sub-agent's compaction** fires its hooks with the parent's session id (run S1). Anything hook-driven must filter
  on `agent_id`.

## Local procedures
- **Spend:** at each merge and before each round, measure the lane's sub-agents and my window. Raise any part past
  1.5x at once. Send the CTO's lines (300M, 340M).
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id>`, in the background, behind a wait loop for no
  pytest. The verdict goes on `origin/main` first. Tell the Architect to hold docs pushes, and release the hold with
  the merge commit.
- **The test slot:** one full suite at a time. I hand it out ("slot: go"). Workers and reviewers run only targeted
  tests unless given the slot.
- **Processes** (`-16-2/cto/17`): stop only a process that I or my own agents started (trace the parent chain to this
  window's session). Report one of unknown origin; never stop it.
- **Live runs:** the TL's own, capped, one start per command, in a scratch fixture, announced. A sub-agent designs the
  fixtures and reads the results, and the TL reads every task and hook file before launching.
- **Reviewers:** a model other than the worker's, given requirements and never my conclusion. After two failed rounds
  (§6): options to the CTO, challenged with the Architect.

## Checklist
- [ ] The guard's delta review (running), the full suite, merge, and L1 to L4.
- [ ] S's full suite at f58d08d0. K's round 4 (running), its delta review and full suite.
- [ ] Then the drills, the docs gate, the gos and the tag, measuring spend at every merge.
