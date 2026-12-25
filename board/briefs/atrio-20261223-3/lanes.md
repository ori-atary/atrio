# Lanes of brief atrio-20261223-3

Written by the Team lead. No detail of a guard gap stands here before its fix is merged.

## Lanes

- **GuardFit**: `issue/atrio-20261223-3-guardfit`, from `main`. Items 172 (the two readings) and then 173, one worker: both change `tools/atrio_guard.py`. Class high. The branch stays local until its review has passed and the Team lead has looked for anything private in it.
- **Retro**: `issue/atrio-20261223-3-retro`, from `main`. Item 123. Class standard. May be public.
- **The push check** (item 172, last part): it still fits (`atrio-20261222-22/architect/59`), as a probe of three questions: does git's hook see the roles' pushes from every worktree; does the merge tool's push pass it without a bypass; what does it cost for each push. The engine's own pushes run without git's hooks, so the check neither needs nor counts on them. Arming it is a governing change and waits for the CEO's yes. It opens after GuardFit's first part, or beside it: it shares no code with it.

### Contract: lane GuardFit
- Challenge: most of the guard's refusals in real use stop ordinary work (consult `atrio-20261222-6-2`); tools that the guard does not know are to be judged by their input (consult `atrio-20261222-3`, ruling 1). Smaller road, a longer list of names: refused, a harness update adds tools without notice.
- May touch: `tools/atrio_guard.py`, its shipped copy, its tests, `docs/atrio-guard.md`; for 173 also `tools/atrio_check.py` with its tests. No `.claude/` path, no role skill's hook list.
- Requires: the two consults; the private full answer, named in the worker's brief; the bar of `board/decisions/2026-12-11-guard-review-bar.md`; the reader is frozen but for the two readings.
- Ensures: 1. The worker's own push passes with the quiet flag. 2. A command that begins with a change into an existing folder, by a full literal path and `&&`, is read against that folder alone, where no other change of folder stands in it (2026-12-23: with one exception that keeps the old, stricter reading; the guard's page names it). 3. A replay of the real past commands: none that passed is refused now, every one newly let through is read; both counts go into this file. 4. An unlisted tool whose input names a protected path to write is refused, one that only reads passes, each with a test.
- Invariants: nothing that `main` refuses for a governing path in the live checkout passes; the local settings file stays refused everywhere.

### Contract: lane Retro
- Challenge: the CEO asked for it (`board/decisions/2026-12-18-retro-skill.md`); a page of rules in the CTO's skill would not reach other projects.
- May touch: a new folder `skills/retro/` with its tests, and the lists that name the shipped skills. Its `SKILL.md` is CEO-gated: the merge waits for the CEO's recorded go.
- Ensures: 1. The skill looks back over a period, a week by default, adjustable, and reads the project's own records. 2. Each finding has the three parts: what happened, with its record; why; now what, as a principle or a system solution. 3. Its first run, on v2.8 and this week, gives a page for the CTO, outside the branch. 4. Tests for what a program does in it.
- Invariants: no personal data, machine path or other project's internals; it writes nothing into the project but its own page.

## Lane states

- 2026-12-25 05:07 UTC Merged: the fitted guard, main cc706d37 (GitHub's check, run 51727179772, green; 18 minutes).
- 2026-12-25 04:48 UTC Merging on its verdict: the fitted guard, issue/atrio-20261223-3-guardfit at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7.
- 2026-12-25 03:46 UTC Lane GuardFit is not merged yet: the tool does not take a branch from this PC and a check on GitHub together. Whether the branch may be pushed for it is with the CTO (atrio-20261223-3/tl/1).
- 2026-12-25 03:45 UTC Merging on its verdict: lane GuardFit, issue/atrio-20261223-3-guardfit at c856b77ec5c601db2e70ccd3cfeb338753ab4ef7, taken from this PC (--local-branch), by --on-github.
- 2026-12-25 03:04 UTC Lane GuardFit: the three live checks at c856b77e, one capped headless run of 27 seconds on Sonnet 5.6 in a scratch project, on this PC's ordinary login under the usual rule for a live test (110k tokens, most of them read from the cache). The real input of the hook carries the fields the guard reads, a sub-agent's kind among them; a quiet push passed for the role and for a worker; a built-in tool in no list passed, and a write off the list and a worker's write to a protected path were refused. My step with a connector's tool passed as the guard's page says (a role's connector tools stay outside, a named limit). Not seen live: a refusal of a built-in tool in no list, since none of today writes by a path; the tests hold it. I read the whole difference: nothing private in it. It merges after short piece 186.
- 2026-12-23 13:51 UTC Lane GuardFit: PASS-WITH-MINORS at c856b77e, record board/reviews/issue-atrio-20261223-3-guardfit-c856b77e.md, no compaction: no must-fix, no should-fix; the replay is the same as before. What is left before its merge: my three live checks (the hook's real input, a quiet push, an unlisted tool), a quiet machine, and the road for a branch that has stayed local until now.
- 2026-12-23 12:26 UTC Lane GuardFit: the narrow mend stands at c856b77e, local: S1, S2, N1, N3; the replay unchanged (0 newly refused, the same 230 newly allowed); 3203 tests passed. A fresh reviewer reads the round and runs the two test files that the first review could not finish.
- 2026-12-23 12:04 UTC Lane GuardFit: PASS-WITH-MINORS at e54d13c5, record board/reviews/issue-atrio-20261223-3-guardfit-e54d13c5.md; the reviewer's own replay of 42,620 calls: none newly refused, 230 newly allowed. S1, S2 and N3 are mended before the merge, by a fresh narrow worker, so that the lane's invariant holds to the letter; then a fresh reviewer reads the small difference. The three test files that the loaded machine did not finish run before the merge.
- 2026-12-23 10:21 UTC Lane GuardFit is built, local, at e54d13c5: 203k tokens at its end, two hours and a quarter. Replay of 29,222 past commands: 0 that passed is refused now, 228 newly let through, all read by the builder. Its review comes next.
- 2026-12-23 09:37 UTC Lane Retro: PASS-WITH-MINORS at 3bbb7036, record board/reviews/issue-atrio-20261223-3-retro-3bbb7036.md, no compaction. The merge waits for the CEO's recorded go on skills/retro/SKILL.md. Left for the backlog: S1 (two pages name the skill before the release that holds it: merge close to the next tag, or add the words), N1 to N4. The lane used about 0.4M tokens of context at its four agents' ends, an hour and a half with both reviews.
- 2026-12-23 09:14 UTC Lane Retro is mended at 3bbb7036: both must-fixes gone by its tests, the listing for eight days of this repository 315 lines instead of 1,493. 70k tokens, 31 minutes. A fresh reviewer reads it.
- 2026-12-23 08:39 UTC Lane Retro: FAIL at f2119f4a, two small must-fixes (one unusual commit ends the listing in a traceback; a plain status rewrites the project's index), record board/reviews/issue-atrio-20261223-3-retro-f2119f4a.md. A fresh narrow worker mends both, with S1 to S3 and N1, N5.
- 2026-12-23 08:16 UTC Lane Retro is built at f2119f4a and pushed: 155k tokens at its end, 20 minutes, against two hours guessed; its own and the touched files' tests green (195). A fresh reviewer reads it. The first run's page is outside the branch, for the CTO after the review.
- 2026-12-23 07:56 UTC GuardFit and Retro run, one worker each, from `main` at a8155f5b and its successor; estimates 3M and 4M tokens as in the brief, about two hours each, my guess.
- 2026-12-23 07:22 UTC Brief taken (`atrio-20261223-1/tl/107`). Both lanes open right after the Team lead's window has compacted.
