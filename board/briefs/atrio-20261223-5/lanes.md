# Lanes of brief atrio-20261223-5: the full check in parts on GitHub, and AGENTS.md

- **Parts** (A1): `issue/atrio-20261223-5-parts`, from `main`. Class high: it decides what a green check means. `check.yml` is CEO-gated: the merge needs the CEO's recorded go for its head.
- **Wait** (A2, the merge tool waits for the check): `issue/atrio-20261223-5-wait`, from Parts' reviewed head f2c062aa (`atrio-20261223-5/cto/2`). Class high, the merge road: two reviews.
- **Agents** (B, `AGENTS.md`): the approved words from pull request 14, with it or after it. Not open.

### Contract: lane Parts
- Serves: 22
- Challenge: running tests side by side on one machine was the smaller road; the consult `docs/consults/atrio-20261222-22-2.md` prefers parts on machines of their own, since many tests start processes and hold locks.
- May touch: `.github/workflows/check.yml`; one small program with its tests under `tools/`, if the parts or the last job need one; the pages in `docs/` that describe the public check. No test is changed to make it fit a part, unless it cannot run apart from another: then the report says which.
- Requires: the consult's part 2 and part 5; each test can run without the others (unverified: step 1 shows it).
- Ensures: 1. The time of each test on the three systems, from one real run on GitHub, summed by file, stands in this file. 2. The suite runs in parts side by side on each system; no part is chosen by hand for one system alone. 3. A last job holds the names of the tests that ran against the names of the tests that exist, for each system, and is red where one is missing, ran twice, or a part did not run. 4. A run in which one test was left out on purpose is red, and its link stands here. 5. The times before and after, from real runs.
- Invariants: every test that runs today runs then; no secret, no token, read rights only; the plugins job stays as it is; a red test still shows its name on the run's page.

### Contract: lane Wait
- Serves: 22
- Challenge: a longer time limit was the smaller road; it keeps this PC busy for hours at each merge, and the PC is taken by timed runs for days.
- May touch: `tools/merge.py`, `tools/test_merge.py` or a new test file beside it, one small new module under `tools/` if it keeps `merge.py` plain, `docs/merge-tool.md` and pages in `docs/` that a change makes untrue. Not `.github/**` (a commit there ends the CEO's go), not `.claude/**`, not `tools/check_parts.py`.
- Requires: the consult's part 2 (`docs/consults/atrio-20261222-22-2.md`); a branch named `issue/...` starts the public check as it is (unverified: the try shows it).
- Ensures:
  1. **A flag, `--on-github`,** makes the tool wait for the public check in place of running the suite here. Without it nothing changes: the desk's run stays the spare way. It is refused with `--local-branch`, with a project's own `required_check`, and where origin is not on GitHub.
  2. Every check of today before the suite comes first. Then the merge commit is made, before the check, and pushed to a passing branch `issue/candidate-<slug>`; exactly that commit goes to `main` when the check is green. Its message says that the check was GitHub's.
  3. **Green means:** the run of `.github/workflows/check.yml` for exactly this commit and this branch, started by its push, is completed with success, and its last job, which adds the parts up, is among its jobs with success. Anything else (failed, cancelled, skipped, no run, a run of another commit, an answer that cannot be read) is not green, and nothing reaches `main`. A red check names the failed jobs and the run's page.
  4. The result is read without signing in: no token is read, asked for or sent. The questions stay well under GitHub's 60 an hour, also with other readers on the same address.
  5. GitHub not answering, or no end within a stated time: the tool stops with one plain sentence that names the spare way.
  6. The passing branch is deleted at every end, a refusal and Ctrl+C included; one left by a killed run is taken away by the next run. A branch that is not the tool's own is never deleted or overwritten.
  7. `main` moved meanwhile: on the board only, today's re-merge with the marked tests; on anything else, as today, exit 3. The records are read again directly before the push, as today.
  8. The tests that GitHub skips and this PC would run are listed by name from a real run; the tool runs them here, or the report says why it cannot.
  9. `docs/merge-tool.md` says how it works now, with what it could let through: a fault that shows on this PC only.
- Invariants: no weaker condition for `main`; every refusal and exit code of today stays; no new dependency; the run lock is held through the wait.
- Tests: with a stand-in for GitHub's answers, each case of 3, 5, 6 and 7. One real try of push, wait, read and delete against GitHub, with nothing pushed to `main`; one with GitHub made unreachable. The whole suite runs on GitHub by the branch's own push, never here.
- The way to `main`: Parts and Wait go in one merge run, on a quiet PC, with today's tool. The asks program goes after them, as the first merge through the new road.

### Lane Parts: the time of each test file before the change
Seconds, Windows / macOS / Linux, summed by file, from run 51309840681.

| File | Windows | macOS | Linux |
|---|---|---|---|
| `tools.test_merge` | 804.4 | 371.6 | 123.6 |
| `tools.test_atrio_check` | 239.4 | 184.5 | 142.5 |
| `tools.test_merge_config` | 94.2 | 44.6 | 21.2 |
| `tools.test_rehearsal` | 89.8 | 54.8 | 27.0 |
| `skills.compaction-roleopt.test_roleopt_gates_phase2` | 81.7 | 47.5 | 32.4 |
| `tools.test_merge_lane_line` | 70.8 | 33.6 | 12.3 |
| `skills.compaction-roleopt.test_roleopt_state_writes` | 48.5 | 35.0 | 22.2 |
| `skills.atrio.test_atrio_adopt` | 46.2 | 32.1 | 21.8 |
| `tools.test_install` | 38.0 | 11.0 | 1.9 |
| `tools.rename.test_rename` | 35.5 | 16.5 | 1.3 |
| `skills.compaction-roleopt.test_roleopt_seats` | 34.4 | 39.3 | 28.2 |
| `skills.compaction-roleopt.test_roleopt_differential` | 27.3 | 24.6 | 14.4 |
| `skills.compaction-roleopt.test_roleopt_late_reading` | 25.8 | 16.1 | 10.6 |
| `tools.test_atrio_guard` | 23.7 | 9.7 | 6.4 |
| `skills.compaction-roleopt.test_roleopt_gates` | 23.6 | 13.3 | 9.3 |
| `skills.compaction-roleopt.test_roleopt_gate1_shell` | 23.4 | 13.7 | 10.0 |
| `tools.signing.test_signing_marks` | 23.0 | 10.4 | 2.0 |
| `skills.compaction-roleopt.test_roleopt_cycle` | 22.3 | 14.6 | 12.0 |
| `tools.test_atrio_guard_helpers` | 17.7 | 5.6 | 2.7 |
| `tools.signing.test_signing_build` | 15.5 | 4.8 | 1.2 |
| `skills.compaction-roleopt.test_roleopt_gates_fold` | 14.3 | 8.0 | 6.0 |
| `skills.compaction-roleopt.test_roleopt_lines` | 12.3 | 11.1 | 6.6 |
| `skills.compaction-roleopt.test_roleopt_health` | 10.5 | 7.3 | 5.6 |
| `skills.compaction-roleopt.test_roleopt_seat_state` | 10.0 | 6.2 | 3.9 |
| `skills.compaction-roleopt.test_roleopt_board` | 9.8 | 8.9 | 7.9 |
| `skills.compaction-roleopt.test_roleopt_named_seats` | 7.3 | 6.0 | 4.6 |
| `tools.test_atrio_guard_forms` | 6.8 | 3.2 | 1.7 |
| `skills.compaction-roleopt.test_roleopt_gauge` | 6.7 | 7.4 | 4.9 |
| `tools.test_git_env` | 5.2 | 2.8 | 1.9 |
| `tools.test_atrio_governing` | 3.6 | 1.6 | 0.8 |
| `tools.test_atrio_check_board` | 3.6 | 1.5 | 0.4 |
| `skills.atrio.test_atrio_templates` | 3.0 | 1.9 | 1.4 |
| `tools.rename.test_name_check` | 2.6 | 2.7 | 1.4 |
| `tools.rename.test_real_files` | 2.5 | 3.0 | 1.6 |
| `tools.test_atrio_paths` | 1.6 | 0.6 | 0.2 |
| `skills.atrio.test_atrio_startload` | 1.4 | 0.7 | 0.1 |
| `skills.compaction-roleopt.test_roleopt_profile_contract` | 0.8 | 0.6 | 0.6 |
| `tools.signing.test_signing_tables` | 0.7 | 0.8 | 0.5 |
| `skills.roadmap-page.scripts.test_roadmap_page` | 0.6 | 0.6 | 0.2 |
| `skills.compaction-roleopt.test_roleopt_stable_copy` | 0.4 | 0.5 | 0.2 |
| `tools.test_public_check_conftest` | 0.4 | 0.2 | 0.2 |
| `tools.test_atrio_spend` | 0.3 | 0.2 | 0.1 |
| `tools.test_build_plugin` | 0.2 | 0.1 | 0.0 |
| `tools.test_release_payload_words` | 0.2 | 0.1 | 0.0 |
| `skills.atrio.test_atrio_charter` | 0.1 | 0.1 | 0.1 |
| `tools.test_skill_copy` | 0.0 | 0.0 | 0.0 |
| `tools.test_atrio_profile` | 0.0 | 0.0 | 0.0 |
| `skills.compaction-roleopt.test_manual_numbers` | 0.0 | 0.0 | 0.0 |
| `tools.test_docs_release_true` | 0.0 | 0.0 | 0.0 |
| `tools.test_public_check_triggers` | 0.0 | 0.0 | 0.0 |

## Lane states

- 2026-12-25 02:03 UTC Lane Wait MERGED at f6500bc05978b6d8c27aad881e6b231112a01d68: 6366 passed, 5 skipped, 1 h 25 min 38 s on this PC, the last merge that needs its whole suite here. The brief's lanes are done.
- 2026-12-25 00:35 UTC Lane Wait: Merging on its verdict board/reviews/issue-atrio-20261223-5-wait-8817faee.md, head 8817faeee290a9e013b5a21812296b19f73b02b3, the last merge whose suite runs on this PC.
- 2026-12-25 00:35 UTC Lane Parts is merged at 421210c6941b89df2a417ea719bdd6171693692b (6278 passed, 5 skipped, 1:07:45 on this PC beside other work).
- 2026-12-24 23:25 UTC Lane Parts: the merge run of 21:54 UTC was refused at 23:24, the suite reached its limit of 90 minutes, main unchanged: the PC had no free memory from about 22:30 to 23:19 (hidden browsers of short piece 73). Merging again on its verdict, same head f2c062aabf9c309252af76baf51d5a10ee046596, same go.
- 2026-12-24 21:51 UTC Lane Parts: Merging on its verdict board/reviews/issue-atrio-20261223-5-parts-071edd0b.md, the CEO's go board/decisions/2026-12-23-go-check-in-parts.md, no hold of the Architect's; head f2c062aabf9c309252af76baf51d5a10ee046596. The engine's tests on this PC have ended. Then lane Wait in a run of its own.
- 2026-12-24 00:37 UTC Lane Parts NOT merged: its merge run (23:04 to 00:35 UTC) ended with exit 2, "the required check (the full suite) timed out after 5400 s"; nothing changed on main. Concluded, not proven: too much beside it on the PC, the four kill-test processes in the container and another project's tests. The verdict and the go stand. Again after the counted hour, on the CTO's word, with nothing of ours beside it; then lane Wait.
- 2026-12-23 23:03 UTC Lane Parts: Merging on its verdict board/reviews/issue-atrio-20261223-5-parts-071edd0b.md, the CEO's go board/decisions/2026-12-23-go-check-in-parts.md, no hold of the Architect's; head f2c062aabf9c309252af76baf51d5a10ee046596. The freeze and the practice are over (`/bench/84`). Then lane Wait in a run of its own.
- 2026-12-23 21:57 UTC Lane Parts: PASS-WITH-MINORS at 071edd0b, the last commit that is not docs, record board/reviews/issue-atrio-20261223-5-parts-071edd0b.md, no compaction (reviewer a1ad2be255d6fa8a5). N1 (no test holds the comparison step) goes to the backlog list; N2 is mended at f2c062aa. The pages say "in parts since 2026-12-23": if the merge falls on a later day, the date is corrected on main after it. The merge run waits for the freeze and the practice (`/cto/3`).
- 2026-12-23 21:16 UTC Lane Parts and lane Wait: the CTO gives no second go record (cto/3), since the CEO's yes names the branch of Parts. A fresh reader confirms the review of Parts at 071edd0b, then two runs, one after the other, both after the engine's freeze and its practice.
- 2026-12-23 21:15 UTC Lane Parts: the merge run was refused at 21:14 UTC, nothing changed: its verdict names f2c062aa, the tool wants the last commit that is not docs, 071edd0b. The CTO is asked for a go that names lane Wait's branch at that same commit; then both go in one run.
- 2026-12-23 21:13 UTC Lane Parts: Merging on its verdict board/reviews/issue-atrio-20261223-5-parts-f2c062aa.md, head f2c062aabf9c309252af76baf51d5a10ee046596, with the CEO's go (board/decisions/2026-12-23-go-check-in-parts.md). Not in one run with lane Wait after all: the go names the branch of lane Parts, and the merge tool rightly takes a go for its own branch only. Lane Wait follows in a run of its own; it then changes no gated file.
- 2026-12-23 20:41 UTC Lane Wait: PASS-WITH-MINORS at 8817faee, record board/reviews/issue-atrio-20261223-5-wait-8817faee.md, no compaction; nine fixes undone one at a time, each made its test fail. Left for the backlog: N1 to N6. Its merge run, together with Parts, needs a quiet machine for about an hour and a half: after the engine's freeze, asked of the bench first.
- 2026-12-23 19:54 UTC Lane Wait's mend is complete at 8817faeee290a9e013b5a21812296b19f73b02b3, the public check green (run 51421518235); a fresh reviewer reads the difference from 9937ae4d.
- 2026-12-23 19:29 UTC Lane Wait's mend is half done at a973a31ad2a5f129f7f33898c9dfbaa1659a1dc5 (the page: what the flag makes public, the five skipped tests by name); the test that holds the list of skips and the small code points are left for a fresh worker, stopped for the Team lead's hand-over.
- 2026-12-23 19:21 UTC Lane Wait: both reviews of 9937ae4d are PASS-WITH-MINORS, no must-fix, no compaction (board/reviews/issue-atrio-20261223-5-wait-9937ae4d.md and -second.md): no way found for a red, refused, withdrawn or other commit to reach main. One small mend with their minor points, above all a test that holds the list of skips, so that no later test runs nowhere; then a fresh review of the difference.
- 2026-12-23 19:19 UTC Lane Wait, first review at 9937ae4d: PASS-WITH-MINORS, no must-fix; three sentences of docs/merge-tool.md are untrue under the flag, the names of the tests that GitHub skips are to be written down, and small points. The second review runs; then one small mend with both reviews' points and a fresh look at it.
- 2026-12-23 19:02 UTC Lane Wait BUILT at 9937ae4d207b4eac0eb8b13adef0439fb26e9391, pushed; the public check of that head is green (run 51411290555, ten and a half minutes). A real try on GitHub: a passing branch was pushed, waited for, read without signing in, green and deleted (run 51408593831); with GitHub out of reach it stopped and deleted its branch. No branch of the tries is left. A breach: the worker ran its whole test file on this PC for about 13 minutes against its brief; the bench is told. Two fresh reviewers read it: one the whole, one only the ways by which something unchecked could reach main.
- 2026-12-23 18:13 UTC Lane Wait opened on Parts' reviewed head f2c062aa (atrio-20261223-5/cto/2), one worker; contract above. Its suite runs on GitHub, on this PC only single tests by name. The order: Parts and Wait in one merge run on a quiet PC with today's tool, then the asks program as the first merge through GitHub's check. Estimate: 2M tokens, about three hours to a reviewed head.
- 2026-12-23 13:07 UTC Lane Parts: PASS-WITH-MINORS at f2c062aa, record board/reviews/issue-atrio-20261223-5-parts-f2c062aa.md, no compaction, no must-fix, no should-fix. The CEO's go for .github/workflows/check.yml at this head is asked through the CTO (tl/2). Its one nice-to-have (a test that holds the comparison step of the last job) goes to the backlog, or with lane Wait.
- 2026-12-23 12:39 UTC Lane Parts: the narrow mend stands at f2c062aabf9c309252af76baf51d5a10ee046596, pushed; public check 51331820824 green in 8 minutes 26 seconds, 6283 tests, each once, on the three systems. A fresh reviewer reads the round; then the CEO's go for this head is asked through the CTO.
- 2026-12-23 12:15 UTC Lane Parts: PASS-WITH-MINORS at f5e8fd7c, record board/reviews/issue-atrio-20261223-5-parts-f5e8fd7c.md, no compaction. S2 is done: the times of all 50 files stand above. S1 (a test that never finished could count as run) and N1 to N3 are mended before the CEO's go is asked, by a fresh narrow worker; then a fresh review of the small difference.
- 2026-12-23 11:42 UTC Lane Parts BUILT at f5e8fd7c6a72c9e97df6653ca58ee1c8cb7d9cfe, pushed, its public check green (the worker's report). The longest job of each system, before (run 51309840681) and after on quiet machines (run 51317644320): Linux 9.6 to 5.3 minutes in 3 parts, Windows 32.1 to 7.9 in 5, macOS 18.1 to 7.3 in 3; the whole run 32 to 8.3, and 14.7 with other runs beside it, as jobs waited for machines. Test seconds by file before, Windows / macOS / Linux: test_merge 804 / 372 / 124, test_atrio_check 239 / 184 / 143, test_merge_config 94 / 45 / 21, test_rehearsal 90 / 55 / 27, test_roleopt_gates_phase2 82 / 48 / 32, all 1890 / 1059 / 554. One test left out on purpose: red, by the last job alone (https://github.com/ori-atary/atrio/actions/runs/51316982490). 6279 tests, each once, on each system. A fresh reviewer reads it.
- 2026-12-23 10:18 UTC Brief taken (`atrio-20261223-5/tl/1`). Lane Parts opens after the Team lead's hand-over; it measures on GitHub, not on the desk.
- 2026-12-23 10:26 UTC Lane Parts runs, worker a63719315c538462e; step 1 measures on GitHub.
