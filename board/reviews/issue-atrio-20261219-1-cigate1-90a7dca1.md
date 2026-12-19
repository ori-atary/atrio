---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-cigate1
head: 90a7dca1dcd273cf9264d1fda5404d7e1892247f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-cigate1 at 90a7dca1

The delta review of fix round 1 over b406dac (record `...-cigate1-b406dac3.md`). A fresh Opus reviewer, read from
exports outside the repository, removed after.

**What the change does:** in `shell_record`, once the walk finds a counting commit, `committed(sfile)` (3 s timeout)
asks whether the state file on disk is its committed copy; if so the record is timed at the end of the call. A failing
git call leaves the commit's time. The test uses real commit times, with three variants. `docs/gauge-failures.md` says
how the record is timed. STANDARD.md untouched.

**Must 1 of the last record resolved:** state then decision in one call blocks, fast and with a 1.2 s delay; decision
then state is no record; several commits in one call; CRLF with `core.autocrlf`; no state file; a failing status call;
the status call only when a record is found; a state write after the decision commit not blocked.

**Should fix**
1. Still missed, on the base too: a state file written but not committed earlier in the same call, in the decision's
   committer second (`roleopt_gauge.py:1307-1313`): the record stays at `max(ct, start)`. Inputs: `sed -i` on the state
   file then `git add` and `git commit` of a decision; the state file staged and the commit naming the decision only;
   the state file untracked. Smallest fix: name it under "Not seen" in `docs/gauge-failures.md:219-223` and the
   docstring. Blocking it instead adds needless blocks to the covered case: a trade for the CTO.

**Nice**
2. `docs/gauge-failures.md:222-223` says the change adds no needless block; a state file rewritten after the commit with
   the same bytes reads clean and now blocks. Say "a state file changed after the commit".
3. The new `git status` takes git's optional index lock (`roleopt_gauge.py:953`); another window committing at that
   moment could meet `index.lock`. Add `--no-optional-locks` for this call.

**Earlier findings:** Should 2 and Nice 3 resolved. Cost: worst case 3 s more, inside the hook's 15 s. STANDARD §8 gate
1 stays true. No personal data, machine path, secret, dependency or governing path.

**Evidence:** `skills/compaction-roleopt` at the head 513 passed, 20 skipped; the new tests against b406dac's gauge
2 failed of 4, three runs; the gate-1 file at the head 24 passed, five runs; probes 3 failed (Should 1), 6 passed (the
base 7 failed, 2 passed). Not checked: a CI run; Linux file times; a real `index.lock` collision.
