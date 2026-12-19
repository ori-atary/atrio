# Brief atrio-20261219-1: lanes, plan and states

Written by the TL. The CTO's brief: `board/briefs/atrio-20261219-1.md`. Grant 400M central, 550M ceiling, every
window counted.

## Plan (the TL, 2026-12-19)

Concurrency at most three lanes, to keep the role windows' share down (they were most of v2.7's spend).

*v2.7.1*

| Lane | Findings | Tier | Estimate (central / buffered) |
|---|---|---|---|
| PublicCheck | 2; its first run is the discovery run for 4, 14 and 20 | Sonnet worker, one review | 12M / 18M |
| GuardFix | 10, 11 (item 83), 19, 4 | Opus worker, Opus review | 20M / 30M |
| PathsFix | 12, 13, 14, 20 | Sonnet worker, Opus review | 10M / 15M |
| DocsFix | 3's test, 6, 15, 17 (README lines on the CEO's go) | Sonnet worker, one review | 6M / 9M |
| ReleaseOps | Releases for v2.6, v2.6.1, v2.7; merged and `ceo-trio` branches deleted | needs an authenticated GitHub client | 1M / 2M |

*v2.7.2*

| Lane | Findings | Tier | Estimate (central / buffered) |
|---|---|---|---|
| GaugeFix | 7, 8, 9, 18, items 136 and 139; §8 and A18 wording on the CEO's go | Opus worker, two reviews | 35M / 50M |
| Signing | 1, 16: one run on Windows 11, one on Linux, same mechanism commit; one diagnosis round budgeted | TL, capped $50 a run | 45M / 70M |
| CostPerTask | 5 (item 135's measurement) | a helper, from existing transcripts | 3M / 5M |

Lanes: about 132M central, 200M buffered. The three role windows over the brief: about 200M central, 280M
buffered (to be measured at each merge). Total about 330M central, 480M buffered, inside the grant.

**Order.** PublicCheck and GuardFix first, side by side. PublicCheck's first run on Ubuntu and Windows gives the
real failure list, so PathsFix is sized from it (finding 14 is INFERRED until a Windows runner shows it). DocsFix
next. GaugeFix starts when a v2.7.1 lane has merged and a slot is free. Signing follows GaugeFix's merge.

**Challenges to the CTO.**
1. The Linux lab: this machine has a WSL distro named `atrio-bench`. The Linux run needs Claude Code installed and
   signed in there: a CEO step, unless it is already done.
2. GitHub Releases and branch deletion: no GitHub CLI on this machine. Creating Releases needs an authenticated
   client: the CEO installs and signs in, or the CTO does it as part of the release act. Reading the public check's
   runs needs no sign-in.
3. Releases are a release act like the tag: proposed as the CTO's, with the TL preparing the notes.

## Lanes

- **Lane PublicCheck**: `issue/atrio-20261219-1-publiccheck`, finding 2: a workflow under `.github/` (CEO-gated: his go at its head), Ubuntu and Windows runners, tests that need a signed-in Claude Code marked and skipped publicly.
- **Lane GuardFix**: `issue/atrio-20261219-1-guardfix`, findings 10, 11 (item 83), 19 and 4: `tools/atrio_guard.py` and its copy `skills/atrio/tools/atrio_guard.py`, with tests. No CEO-gated path.
- **Lane PathsFix**: `issue/atrio-20261219-1-pathsfix`, findings 12, 13, 14, 20 and the Windows runner's one failure (`test_merge`'s short temp path). No CEO-gated path.
- **Lane DocsFix**: `issue/atrio-20261219-1-docsfix`, findings 3 (its test), 6 (the parts outside README.md), 15, 17, and the README's platforms line R9 on the CEO's go `board/decisions/2026-12-19-go-v2-7-1-readme-platforms.md` (README.md CEO-gated: that one line only).
- **Lane CIGate1**: `issue/atrio-20261219-1-cigate1`, the one test the public run fails on both runners (gate 1, a decision committed after a state-only commit).

## Lane states
- 2026-12-19 20:39 UTC Lane CIGate1: BUILT at b406dac (Sonnet, about 70k tokens): the test, not the gate: the test rewrites the state file after setting the commit time to now + 1 s, so on a slower runner the write lands at or after the record and the gate rightly says nothing (reproduced with a 1.2 s delay); the fix sets the state file's time before the commit, in the test only. One Opus review running.
- 2026-12-19 20:35 UTC Lane CIGate1: opened from main (46718c4), worktree `.worktrees/atrio-20261219-1-cigate1`; a Sonnet worker finds the cause and fixes it, then one Opus review (gate logic). Estimate 6M central, 9M buffered.
- 2026-12-19 20:35 UTC Lane PublicCheck: run 50533127234 at fdd30c9 READ: both runners fail 1 test, the same one, `skills/compaction-roleopt/test_roleopt_gate1_shell.py::test_a_decision_committed_after_a_state_only_commit_still_counts` (the Stop gate says nothing where it should name the commit); it passes on the desk. To lane CIGate1. Every earlier failure is gone. The annotation step works; the Node 20 deprecation notice stays.
- 2026-12-19 20:02 UTC Lane PublicCheck: rebased on main (877ceac and later) cleanly by a Sonnet worker (about 51k tokens); force-pushed with a lease 0b6258a -> fdd30c9; public run 50533127234 started 20:00 UTC on both runners.
- 2026-12-19 20:00 UTC Lane PathsFix: MERGED at 877ceac (head 0c00709; the required check 5865 passed, 5 skipped in 27 min). Spend since the brief opened: 127.1M (role windows 73.4M, 58%; sub-agents 53.7M). Main released. Next: PublicCheck rebased on main and run again.
- 2026-12-19 19:32 UTC Lane PathsFix: merging on its verdict `board/reviews/issue-atrio-20261219-1-pathsfix-0c007093.md`. `tools/merge.py` at 0c00709; main held.
- 2026-12-19 19:32 UTC Lane DocsFix: MERGED at 00041e6 (head ab83358; the required check 5850 passed, 5 skipped in 28 min). Finding 15's README and manual lines and R9 are on main.
- 2026-12-19 19:03 UTC Lane DocsFix: merging on its verdict `board/reviews/issue-atrio-20261219-1-docsfix-ab833582.md` with the CEO's goes (R9: `board/decisions/2026-12-19-go-v2-7-1-docsfix-readme.md`; the floor line: `board/decisions/2026-12-19-go-v2-7-1-docsfix-readme-floor.md`). `tools/merge.py` at ab83358; main held.
- 2026-12-19 19:03 UTC Lane GuardFix: MERGED at 7d716f5 (head 9a9cd50; the required check 5845 passed, 5 skipped in 29 min). Spend since the brief opened: 124.3M (role windows 70.6M, 57%; sub-agents 53.7M). The open quoting forms go to GuardQuote in v2.7.2 and v2.7.1's note.
- 2026-12-19 18:51 UTC Lane PathsFix: round 2 built at 0c00709 (Sonnet, about 55k tokens) and reviewed PASS (record `board/reviews/issue-atrio-20261219-1-pathsfix-0c007093.md`; Sonnet, about 18k tokens; 1449 passed). Merges after GuardFix.
- 2026-12-19 18:49 UTC Lane PathsFix: delta review of round 1 FAIL at 2b6bfa0 (record `board/reviews/issue-atrio-20261219-1-pathsfix-2b6bfa0e.md`; Opus, about 53k tokens): all six earlier findings resolved (the 8.3 case reproduced on a real short name: passes at the head, fails at 72f230e); Must 1, the new submodule test starts git outside `run_git` and breaks `tools/test_git_env.py`. Fix round 2 (one line and a comment wrap): a fresh Sonnet worker, then a narrow delta review. For the backlog (Nice 3, on main): `_join` reads a Bash `/tmp/x` as outside the repository, and `from_git_bash`'s `/x/...` reading for file tools is unconfirmed live.
- 2026-12-19 18:40 UTC Lane DocsFix: the README paste checked PASS at ab83358 (record `board/reviews/issue-atrio-20261219-1-docsfix-ab833582.md`; Sonnet, about 25k tokens): byte for byte the CEO's text; 25cbd1d a rewrap only; 3269 tests that read the README or the manual passed. Commit and head sent to the CTO for the merge go.
- 2026-12-19 18:32 UTC Lane GuardFix: merging on its verdict `board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md` with the CEO's waiver of Must 1 (`board/decisions/2026-12-19-waiver-guardfix-must1.md`, 28108f9; his choice A, d2bdfc7). `tools/merge.py` at 9a9cd50; the CTO holds main.
- 2026-12-19 18:20 UTC Lane GuardFix: delta review of round 2 FAIL at 9a9cd50 (record `board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md`; Opus, about 87k tokens), the THIRD: the lane STOPS under `/cto/5`. Round 2 closed every drive-root form of the last record; open: Bash's unquoted backslash escapes (`rm -rf \\\<top>`, `rm -rf .cla\ude`, the second also on main), quoted `GIT_` names for a helper, and (on main, every seat) PowerShell's backtick-escaped quote. Options A (merge, a GuardQuote lane in v2.7.2), B (one more round), C (limits) sent to the CTO; A recommended.
- 2026-12-19 18:20 UTC Lane DocsFix: delta review PASS-WITH-MINORS at 73db908 (record `...-docsfix-73db9082.md`; Sonnet, about 23k tokens). The CEO's go on README 129-130 (059c95d): pasted at ab83358 (README-only last commit; 25cbd1d rewraps the manual line); a narrow Sonnet check running; then the commit and head to the CTO for the merge go.
- 2026-12-19 18:16 UTC Lane PathsFix: review FAIL at 72f230e (record `board/reviews/issue-atrio-20261219-1-pathsfix-72f230e6.md`; Opus, about 71k tokens). Must 1: finding 14's `/tmp` mapping lets a file tool write a governing file under a drive's `\tmp` (the guard judged the temp folder, Node writes the current drive); Must 2: the merge test's fix misses the cause, `_plain` drops `~` (reproduced on an 8.3 temp folder). Fix round 1: a fresh Sonnet worker on Musts 1-2, Shoulds 3-4, Nices 5-6; then one Opus delta review.
- 2026-12-19 18:16 UTC Lane DocsFix: fix round built at 73db908 (Sonnet, about 62k tokens): docs/manual.md 27-29 and 220-221, the pinning test in skills/compaction-roleopt/, Should 2. A fresh Sonnet delta review running. README 129-130 waits for the CEO's go.
- 2026-12-19 18:16 UTC Lane DocsFix: review PASS-WITH-MINORS at 3f00f7e (record `board/reviews/issue-atrio-20261219-1-docsfix-3f00f7e6.md`; Sonnet, about 41k tokens). Should 1 is finding 15's floor line. `/cto/6`: a fix round on this branch before the merge, covering `docs/manual.md` 27-29 and 220-221 now and README 129-130 on the CEO's go. Should 2 (the test's comment) rides with it. A fresh Sonnet worker, then one delta review.

- 2026-12-19 18:12 UTC Lane DocsFix: BUILT at 3f00f7e (Sonnet, about 85k tokens, five commits): R9 word for word in 4f1f333 (README.md alone; the last README commit, so the go's head; branch and heads sent to the CTO); finding 3's test (`tools/test_docs_release_true.py`); 6, LOCAL.example.md's seats default to 1,000,000 and 400,000; 15, "all twelve marks and the harness-version check" in docs/releases.md and install.py's uninstall text; 17, models by tier in two docs pages and a scan in the public-words test. Left for the CEO: README line 130 ("cannot hold a role"). A fresh Sonnet review is running.
- 2026-12-19 18:08 UTC Lane PathsFix: BUILT at 72f230e (Sonnet, about 102k tokens, five commits): finding 12, a `.git` file's `gitdir:` pointer is read (a linked worktree and a bad pointer refused); 13, `CLAUDE_CONFIG_DIR` honoured by the start-load check; 14, `/tmp` mapped to the temp folder on Windows and the refusal names a working form; 20, the signing tests' scratch kept outside the repository's parent (a conftest) or skipped with a reason; the Windows runner's merge test compares the long form. Targeted tests pass; not run on Linux or with an 8.3 path. A fresh Opus review is running.
- 2026-12-19 18:07 UTC Lane DocsFix: opened from main, worktree `.worktrees/atrio-20261219-1-docsfix`; a Sonnet worker, then one review. Findings 3's test, 6 (LOCAL.example.md's window defaults; the README's other lines wait for their own go), 15, 17, and R9 word for word (the CEO's go, 3a04d0e). Estimate 6M central, 9M buffered.
- 2026-12-19 17:58 UTC Lane GuardFix: delta review of 57aefcc FAIL, the second (Opus, about 94k tokens; record `...-guardfix-57aefcc9.md`): the PowerShell root delete is fixed for every seat, but on Windows the drive root still goes through Git Bash (`rm -rf \`, `rm -rf '\Projects'`) and `cmd /c rd /s /q \` for TL, worker and helper (also on main); helper env forms real git obeyed; a narrow PowerShell `/w/x` misread. To the CTO with options (`/cto/4`): (A) one more narrow Opus round, about 6M/9M, recommended; (B) merge with the gap as a v2.7 finding; (C) a wider destructive-target lane, about 15M. Agent tokens so far about 0.55M (builds 211k, 140k; reviews 107k, 94k).
- 2026-12-19 17:50 UTC Lane GuardFix: fix round 1 BUILT at 57aefcc (Opus, about 140k tokens): Must 1-3 closed (git grep pager prefixes and O-clusters, `--output` prefixes, bare `--abbrev` a flag, every `git` after `-exec`/`xargs` judged); Should 4, a helper's git with a GIT_* or PAGER assignment refused (fails closed on a mere mention); Should 5, the reason's folder; **Should 6 FIXED** (`/cto/4`): PowerShell names starting with one `\` or `/` read from the session drive's root, so `Remove-Item -Recurse -Force \` is refused for every seat (a lone backslash in Bash stays a continuation); Should 7 and `-C` into a planted config named as limits. Guard tests 3090 passed, 1 skipped; the new tests fail at 9a5cc2d. A fresh Opus delta review is running.
- 2026-12-19 17:49 UTC Lane PublicCheck: the Windows job of run 50516914730 fails exactly 1 test, `tools/test_merge.py::test_a_killed_holder_frees_the_lock_at_once_and_the_next_run_cleans_up_after_it` (the runner's short 8.3 temp path `RUNNER~1` against its long form); finding 14 (`/tmp` on Python 3.13+) does not fail there. So the public check's whole failure list is finding 4's three (fixed on GuardFix) and this one (to PathsFix).
- 2026-12-19 17:49 UTC Lane PathsFix: opened from main, worktree `.worktrees/atrio-20261219-1-pathsfix`; a Sonnet worker, then one Opus review. Findings 12, 13, 14, 20 and the Windows runner's failure. Re-sized from the discovery run: 6M central, 9M buffered (was 10M/15M).
- 2026-12-19 17:40 UTC Lane GuardFix: review of 9a5cc2d FAIL (Opus, about 107k tokens; record `...-guardfix-9a5cc2d1.md`): three bypasses of the helper's allow list, each confirmed with real git (`git grep --open=rm` deleted a file; `git branch --abbrev newb` made a branch; a second `git` after `find -exec` unread). Should-fixes: env assignments such as GIT_PAGER; the "read as" folder; on Windows a lone `\` removal of the drive root passes for every seat (also on main); a shell started by xargs unparsed. A fresh Opus fix round (round 1) is running: Must 1-3 and Should 4-7 (6 and 7 as limits where code does not fit).
- 2026-12-19 17:39 UTC Lane PublicCheck: phase 2 at 0b6258a (workflow change 91f8137; Sonnet, about 61k tokens): one public annotation per failed test. Run 50516914730, read by the TL without sign-in: **Ubuntu fails exactly 3 tests**, the three of finding 4 (`test_atrio_guard_helpers`: the two `rm -rf` continuation cases and the `//server/share` case), all three fixed on GuardFix. Nothing else fails on Linux, so finding 20 (a clone under /tmp) is not exercised by the runner's layout. The Windows job is still running. Note: the actions' Node 20 deprecation.
- 2026-12-19 17:30 UTC Lane GuardFix: BUILT at 9a5cc2d (Opus, about 211k tokens, five commits): finding 10, a helper's git is an allow list of read-only forms (global options and -c/--config-env/--exec-path, --output, aliases, git through xargs or find -exec refused); finding 11, PowerShell braces split outside quotes (item 83 closed in docs/atrio-guard.md); finding 4, a lone backslash is no root on Linux and the reasons name the root read, the UNC case platform-aware (Linux reasoned and simulated, not run); finding 19, near-misses in the profile's values block refuse, `sub_agents` keys case-folded. Guard tests 3041 passed, 1 skipped. Left for the backlog: Windows drive-rooted names (`\Projects\x\.claude`) skipped on Python 3.13+ (a real hole); PowerShell `Remove-Item \` on Linux; escaped Bash names on Linux; the gauge's reading of the same block; the reviewer's deny list. Its Opus review waits for the TL's hand-over (the short-step line reached; no new sub-agent).
- 2026-12-19 17:23 UTC Lane PublicCheck: phase 1 built at aad2d88 (Sonnet, about 79k tokens): `.github/workflows/check.yml` (ubuntu-latest and windows-latest, Python 3.14, contents: read, no secrets), a `needs_claude` marker with a public skip (no test needs it today), the desk's full suite 5646 passed. The first run (actions run 50514404270) FAILED on both runners; the failing names need sign-in. Phase 2 (a fresh Sonnet worker): one public annotation per failed test, then the failure list per OS. Notes: the actions' Node 20 deprecation; pytest unpinned.
- 2026-12-19 16:50 UTC Lane PublicCheck: opened from main, worktree `.worktrees/atrio-20261219-1-publiccheck`; a Sonnet worker. Its first run on the branch is the discovery run (the real failures on Ubuntu and Windows, for findings 4, 14 and 20). Estimate 12M central, 18M buffered.
- 2026-12-19 16:50 UTC Lane GuardFix: opened from main, worktree `.worktrees/atrio-20261219-1-guardfix`; an Opus worker (guard logic), then one Opus review. Estimate 20M central, 30M buffered.
