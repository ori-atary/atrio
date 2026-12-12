# TL state

Written only by the TL, rewritten in place (STANDARD §8, and whenever it drifts); history is in git.
This file is public: name a file outside the repository by a placeholder, never a machine path.

Last event covered: 2026-12-12, about 23:55 local. The TL booted in a new window (seat generation 2) after the CEO's
`/atrio` window closed; the guard refused a `.claude/` write naming the governing path. Both waiting merges landed:
`atrio-20261212-3` at `ca41d9c`, then `atrio-20261212-1` at `90c4042`, each with the suite green.

## Decisions and where each is recorded
- Every brief's lane plan, rulings and lane state: `board/briefs/<id>/lanes.md`. Reviews:
  `board/reviews/<branch with / as ->-<head8>.md`.
- **Estimates and grants are in tokens,** central and buffered (`board/decisions/2026-12-12-tokens-and-org-shape.md`);
  measured use is read from the transcripts' usage fields, never estimated.
- Brief `ceo-trio-20261211-1` (the guards): accepted by the CTO (1dfde78). Brief 4: accepted and closed (ee8e41c).
- Brief 2: lane T landed (e9bb4ee) and accepted (c1b098e); the check and the `merge.py` refactor stay parked at
  c6bf79fa for backlog item 24 (option B, consult `-2-29`). Lane T's leftovers are backlog item 28.
- Brief `atrio-20261212-3` (name map): merged `ca41d9c`. Brief `atrio-20261212-1` (the `/atrio` record rule): merged
  `90c4042`. Both wait for the CTO's product acceptance; their Nice findings are in their lane files, ranked by the
  CTO (3c6a058).
- The live sitting: the CEO approved 12 runs, $12.80 in caps (7ac4f34); V1 to V3 may run in a later sitting.

## Work in flight (agent task ids, brief ids)
- No sub-agents running. No branch waiting for a merge.
- **The live sitting** (brief 2's lanes.md, "The live sitting"): T1, T2, M1a, B7 (and M1b) PASS; B5 not met. B5c
  (~$0.20) waits for the CEO's yes (`-2/tl/43`). P1 to P4 wait for lane P's rebase; V1 to V3 for lane V's plan.
- **Lane P** (brief 2): parked at 5210f91; needs a rebase onto `main` and its live harness made ready.
- **Lane V** (brief 2): no plan yet.

## Messages received, not yet handled
- None.

## Messages sent, not yet acknowledged
- `-2/tl/43` (B5 not met; B5c recommended): waits for the CEO.

## Message ids handled since the last hand-over
- Seats: `seat/cto/2`, `seat/architect/2` acked; `seat/tl/2` sent.
- `atrio-20261212-3/tl/1` (hold, to the CTO) and `/tl/2` (hold, to the Architect): both acked; all-clear sent.

## Messages drafted, not sent

## Files outside the repo
- The installation profile (private): machine rules carried into every sub-agent brief.
- The sitting's fixtures and a results note, under the scratch folder (placeholder `<scratch>/atrio-sit/`); the
  results are copied into brief 2's lanes.md (59f3a75).

## Honest misses
- 2026-12-12: I told the CTO the runbook branch's tests passed on a trial merge, having run only its own test file.
  A trial merge runs the full suite, or the claim names what ran.
- 2026-12-12: lane T option C's worker brief said "the hook-arming steps go" without "keep every hook a project
  already has"; the skill then stripped armed role hooks. A removal in a brief names what must stay.
- 2026-12-12: my hold request told the other roles they could commit locally during a merge run; a local commit
  makes the tool's last step fail (exit 4). The Architect caught it.
- 2026-12-12: B7's first try asked a headless session to `sleep`; the harness blocks a bare sleep, so the run tested
  nothing. A wait in a live test waits on a condition (a script on the seat file).
- 2026-12-12: the previous TL window's state file was not rewritten after the reviews of briefs -1 and -3, so this
  window rebuilt them from git. Rewrite the state file after each recorded verdict, not only at hand-over.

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
- A merge-tool scratch worktree left "prunable" after a lost run: confirm `origin/main` holds no merge from it, then
  `git worktree prune` (the tool never prunes other entries itself).

## Local procedures
- **Merge road:** `tools/merge.py <branch> <full head> --brief <id> --repo <main checkout>`, in the background (the
  suite takes 12 to 17 minutes). Push the verdict record first: the tool reads `origin/main`. Before it, ask the CTO
  and the Architect to hold pushes and commits on main, wait for both acks, and check `main` equals `origin/main`
  (a push gives exit 3, a local commit exit 4). The TL's own board edits wait in the working tree until the run ends.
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
- [ ] The CTO's product acceptance of `atrio-20261212-1` and `-3`; their worktrees and branches may then go.
- [ ] B5c on the CEO's yes.
- [ ] Lane P rebase and readiness, and lane V's plan, when the CTO orders them (P1 to P4, V1 to V3).
- [ ] At this window's first in-place re-boot after a compaction: record the guard's refusal and the unchanged
  generation (2) in brief `ceo-trio-20261211-1`'s lanes.md. A re-invocation without a compaction does not count.
