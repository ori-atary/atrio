# Lanes of brief atrio-20261223-5: the full check in parts on GitHub, and AGENTS.md

- **Parts** (A1): `issue/atrio-20261223-5-parts`, from `main`. Class high: it decides what a green check means. `check.yml` is CEO-gated: the merge needs the CEO's recorded go for its head.
- **Wait** (A2, the merge tool waits for the check): after Parts is on `main`; the merge road, two reviews. Not open.
- **Agents** (B, `AGENTS.md`): the approved words from pull request 14, with it or after it. Not open.

### Contract: lane Parts
- Serves: 22
- Challenge: running tests side by side on one machine was the smaller road; the consult `docs/consults/atrio-20261222-22-2.md` prefers parts on machines of their own, since many tests start processes and hold locks.
- May touch: `.github/workflows/check.yml`; one small program with its tests under `tools/`, if the parts or the last job need one; the pages in `docs/` that describe the public check. No test is changed to make it fit a part, unless it cannot run apart from another: then the report says which.
- Requires: the consult's part 2 and part 5; each test can run without the others (unverified: step 1 shows it).
- Ensures: 1. The time of each test on the three systems, from one real run on GitHub, summed by file, stands in this file. 2. The suite runs in parts side by side on each system; no part is chosen by hand for one system alone. 3. A last job holds the names of the tests that ran against the names of the tests that exist, for each system, and is red where one is missing, ran twice, or a part did not run. 4. A run in which one test was left out on purpose is red, and its link stands here. 5. The times before and after, from real runs.
- Invariants: every test that runs today runs then; no secret, no token, read rights only; the plugins job stays as it is; a red test still shows its name on the run's page.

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

- 2026-12-23 13:07 UTC Lane Parts: PASS-WITH-MINORS at f2c062aa, record board/reviews/issue-atrio-20261223-5-parts-f2c062aa.md, no compaction, no must-fix, no should-fix. The CEO's go for .github/workflows/check.yml at this head is asked through the CTO (tl/2). Its one nice-to-have (a test that holds the comparison step of the last job) goes to the backlog, or with lane Wait.
- 2026-12-23 12:39 UTC Lane Parts: the narrow mend stands at f2c062aabf9c309252af76baf51d5a10ee046596, pushed; public check 51331820824 green in 8 minutes 26 seconds, 6283 tests, each once, on the three systems. A fresh reviewer reads the round; then the CEO's go for this head is asked through the CTO.
- 2026-12-23 12:15 UTC Lane Parts: PASS-WITH-MINORS at f5e8fd7c, record board/reviews/issue-atrio-20261223-5-parts-f5e8fd7c.md, no compaction. S2 is done: the times of all 50 files stand above. S1 (a test that never finished could count as run) and N1 to N3 are mended before the CEO's go is asked, by a fresh narrow worker; then a fresh review of the small difference.
- 2026-12-23 11:42 UTC Lane Parts BUILT at f5e8fd7c6a72c9e97df6653ca58ee1c8cb7d9cfe, pushed, its public check green (the worker's report). The longest job of each system, before (run 51309840681) and after on quiet machines (run 51317644320): Linux 9.6 to 5.3 minutes in 3 parts, Windows 32.1 to 7.9 in 5, macOS 18.1 to 7.3 in 3; the whole run 32 to 8.3, and 14.7 with other runs beside it, as jobs waited for machines. Test seconds by file before, Windows / macOS / Linux: test_merge 804 / 372 / 124, test_atrio_check 239 / 184 / 143, test_merge_config 94 / 45 / 21, test_rehearsal 90 / 55 / 27, test_roleopt_gates_phase2 82 / 48 / 32, all 1890 / 1059 / 554. One test left out on purpose: red, by the last job alone (https://github.com/ori-atary/atrio/actions/runs/51316982490). 6279 tests, each once, on each system. A fresh reviewer reads it.
- 2026-12-23 10:18 UTC Brief taken (`atrio-20261223-5/tl/1`). Lane Parts opens after the Team lead's hand-over; it measures on GitHub, not on the desk.
- 2026-12-23 10:26 UTC Lane Parts runs, worker a63719315c538462e; step 1 measures on GitHub.
