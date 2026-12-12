# TL state

Written only by the TL, rewritten in place (STANDARD §8, and now whenever it drifts: audit item 7); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-12, about 17:10 local. The TL window (seat generation 1 since cut-over step 13) re-invoked
`/atrio-tl` in place after the M1 audit changed its skill text (0b0cd69); the guard refused a `.claude/` write naming
the governing path. Brief `atrio-20261212-1` is next: one review, then the merge.

## Decisions and where each is recorded
- Every brief's lane plan, rulings and lane state: `board/briefs/<id>/lanes.md`. Reviews:
  `board/reviews/<branch with / as ->-<head8>.md`.
- **Estimates and grants are in tokens,** central and buffered (`board/decisions/2026-12-12-tokens-and-org-shape.md`);
  measured use is read from the transcripts' usage fields, never estimated.
- Brief 4: accepted and closed by the CTO (ee8e41c). Brief 1: held open (`-1/cto/11`, d477a27) for test 5 (the guard
  re-armed after an in-place compaction) and test 7 (a real typed second claim; met live as B7, below).
- Brief 2: lane T landed (e9bb4ee, the CEO's go e18bf3d); the check and the `merge.py` refactor stay parked at
  c6bf79fa for backlog item 24 (option B, consult `-2-29`). Lane T's leftovers are backlog item 28.
- The live sitting: the CEO approved 12 runs, $12.80 in caps (7ac4f34); V1 to V3 may run in a later sitting.
- Brief `atrio-20261212-1` (fast, the CEO's go bound to 3481050f): land the `/atrio` window's record rule.

## Work in flight (agent task ids, brief ids)
- **`atrio-20261212-1`:** `issue/atrio-window-record` at 3481050f, one commit, `skills/atrio/SKILL.md` (+14), worktree
  `.worktrees/atrio-window-record` made by the `/atrio` window. Next: one fresh reviewer, the record, then
  `tools/merge.py` with the other roles holding pushes and commits; report the merge commit.
- **The live sitting** (brief 2's lanes.md, "The live sitting"): T1, T2, M1a, B7 (and M1b) PASS; B5 not met (the
  governing write after compaction and `--resume` was allowed). B5c (~$0.20) waits for the CEO's yes (`-2/tl/43`).
  P1 to P4 wait for lane P's rebase; V1 to V3 for lane V's plan. Fixtures under the scratch folder (placeholder:
  `<scratch>/atrio-sit/`).
- **Lane P** (brief 2): parked at 5210f91; needs a rebase onto `main` and its live harness made ready.
- **Lane V** (brief 2): no plan yet.

## Messages received, not yet handled
- `atrio-20261212-1/cto/1` acked; its work is in flight above.

## Messages sent, not yet acknowledged
- `-2/tl/43` (B5 not met; B5c recommended): waits for the CEO.

## Message ids handled since the last hand-over
- Brief 4: `-4/cto/46`, `/49` acked; `-4/tl/55` to `/57` sent.
- Brief 1: `-1/cto/10`, `/11` acked; `-1/tl/1` sent.
- Brief 2: `-2/cto/5`, `/6`, `/8` to `/13` acked; `-2/architect/1`, `/4`, `/6` acked; `-2/tl/25` to `/43` sent.
- `atrio-20261212-1/cto/1` acked. Seats: `seat/tl/1` sent; `seat/architect/1` acked.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules carried into every sub-agent brief.
- The sitting's fixtures and a results note, under the scratch folder; the results are copied into brief 2's
  lanes.md (59f3a75), so nothing a fresh session needs lives only there.

## Honest misses
- 2026-12-12: I told the CTO the runbook branch's tests passed on a trial merge, having run only its own test file.
  A trial merge runs the full suite, or the claim names what ran.
- 2026-12-12: my spend figure ($469) counted this window's calls by hand; the CTO's measure was $484.
- 2026-12-12: lane T option C's worker brief said "the hook-arming steps go" without "keep every hook a project
  already has"; the skill then stripped armed role hooks. A removal in a brief names what must stay.
- 2026-12-12: my hold request told the other roles they could commit locally during a merge run; a local commit
  makes the tool's last step fail (exit 4). The Architect caught it.
- 2026-12-12: B7's first try asked a headless session to `sleep`; the harness blocks a bare sleep, so the run tested
  nothing. A wait in a live test waits on a condition (a script on the seat file).

## Lessons
- The main checkout is shared. Sync with `git fetch -q origin && git rebase -q --autostash origin/main`, then push
  (`git pull` can fail with "Cannot rebase onto multiple branches" while another role fetches). Check `git status`
  before acting on any git error; never `reset --hard` there, never remove another process's `index.lock`.
- Every brief: `timeout`, stdin from `/dev/null`, `&&` after every `cd`, a unique scratch folder made and checked
  first, and the guard's allowed git forms (plain `git push -u origin <branch>`; `git add` and `git commit` as
  separate commands).
- Verify a worker's head, merge-commit count and paths with git before the review; compare cherry-picks by patch id.
- `git commit -- <path>` does not take a new file: `git add -- <path>` first.
- A resumed worker keeps its context and is cheaper than a fresh one for a fold; a fresh one is cheaper once the
  context is large.
- In a live test, check the order of events in the transcript's timestamps before calling a result.

## Local procedures
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (the
  suite takes about 14 minutes). Push the verdict record first: the tool reads `origin/main`. Before it, ask the CTO
  and the Architect to hold pushes and commits on main until it lands (a push gives exit 3, a local commit exit 4).
  A go record's `paths` must be bare: quoted items never match.
- **Live runs:** workers and reviewers never start claude. The TL runs each capped `claude -p` itself, in a scratch
  fixture outside the project and its parent, each announced to the CTO, within the CEO's approval. Gauge state in a
  fixture goes to scratch through `ROLEOPT_STATE_DIR`. Cost and tokens from `--output-format json`; a resumed
  session's `total_cost_usd` looks cumulative.
- **Every brief carries:** the desk rule (never `py`, `python` or `python3`; the full interpreter path; never `-`;
  `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`); the public-repo rule; "do not change origin".
- **Never ask the CEO to run a command or edit a file.**
- Review bars: the CEO's guard bar (`board/decisions/2026-12-11-guard-review-bar.md`); the merge tool strictly.
- After two failed rounds on a lane, bring the CTO options challenged with the Architect; no further round without a
  ruling.
- `board/**` is main-only: branches never touch it; roles write it on main, committing only their own paths.

## Checklist
- [ ] `atrio-20261212-1`: reviewer → record → hold → `tools/merge.py` → report the merge commit.
- [ ] B5c on the CEO's yes; then brief 1's test 5 is settled.
- [ ] Lane P rebase and readiness, and lane V's plan, when the CTO orders them (P1 to P4, V1 to V3).
- [ ] At this window's first in-place re-boot after a compaction: record the guard's refusal and the unchanged
  generation in brief 1's lanes.md (`-1/cto/11`). A re-invocation without a compaction does not count.
