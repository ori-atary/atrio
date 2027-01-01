---
brief: T-57
branch: issue/T-57
head: 9805bbbceb5abe38f37fb0ed9c8477fc60e691cb
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: aac4ba9b428da51cc
---
**About `round: 2`:** I wrote it as you asked. I am the same reader looking again after the mend, not a second independent reader. My page uses "2" for the second reader, so do not count this answer as one.

**What changed since 9440eeb5:** one commit. The question to git in `finished` now has `--full-history`, its docstring says why, and the pull-request test holds the case of a task that was opened again. No other file changed, and the branch still merges cleanly with `main`.

**Finding 1: gone at its root.**
- Git now also looks at the work behind a merge whose tickets equal those of its first parent. That was the cause, and it is mended in the one place that asks.
- The extended test is red with the program of 9440eeb5, at the new moment: 48 hours ago, while T-1 was open. It is green at this head.
- In round 1 I tried this same option on made-up histories where states go back and forth: 0 of 928 moments wrong, against 13 without it.

**Finding 2:** no code was needed. Its sentence in the ticket's result is not there yet, so it is still to be written.

**Did the mend break anything? I found nothing.**
- All 61 tests of `tools/test_atrio_status.py` pass at this head.
- On this repository's own history, the option picks the same tickets as the program did before T-57, at all 6,331 moments I compared in round 1. So "says what it said before" still holds here.
- With the option, git would also see a ticket change that a task branch made and took back. Rule 6 of `docs/architecture.md` excludes that, and `docs/notes/status.md` already says that the program rests on it.
- No old test was changed in this commit. The test it extends is this task's own, and its earlier moments are all still there except one: 50 hours became 48 and 52, because a commit now stands at 50.

**Key result 1:** true, now also for a task that was opened again between two requests.

**New findings:** none.

**Not checked:** how long the git question takes with the option (my timing did not run), a project on a real host with a protected branch, Linux and macOS, and the whole test suite.