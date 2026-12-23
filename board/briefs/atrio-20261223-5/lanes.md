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

## Lane states

- 2026-12-23 10:18 UTC Brief taken (`atrio-20261223-5/tl/1`). Lane Parts opens after the Team lead's hand-over; it measures on GitHub, not on the desk.
- 2026-12-23 10:26 UTC Lane Parts runs, worker a63719315c538462e; step 1 measures on GitHub.
