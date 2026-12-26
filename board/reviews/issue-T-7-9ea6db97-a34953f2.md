---
brief: T-7
branch: issue/T-7
head: 9ea6db97dc43d37a74bef6bc1d87123fc039b335
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a34953f25a540021a
---
**What the difference does; stage 1: pass.** It adds one line to `KNOWN` in `tools/test_known_skips.py` and nothing else. That is the right file, and class risky is right.
**Must fix:** none. **New findings in the difference:** none. **Still open from b4c355ec, by reading:** (1, should fix) `open_unread_said` never drops a mended checkout, so a second break is not said; (2, should fix) the older "nothing is said" limit in `docs/gauge-failures.md`, reported there as not always true; (3, nice to have) with the key, no test holds that gate 3's refusal has no percent.
**A listed skip is right.** The test skips only when `git show` cannot read the old gauge at commit 98223786, as in a shallow clone or an export; always running it would fail there for no fault of the gauge. The `suite` job in `check.yml` has `fetch-depth: 0`, and that commit is on the public main, so the test runs on all three systems. `needs_claude` would be wrong. Two older old-against-new tests are listed the same way.
**The line is the one asked for, in its place.** With it taken out, the list's test fails and prints exactly this tuple as `new:`. It stands in order between `gates_phase2` and `turn_end`. **The message is true,** each sentence checked against the test, the list and `check.yml`.
**The first commit, read quickly:** nothing to refuse. The gauge at the test's base commit is the same as at d273cfa8. I found no machine path, user name, session id, new dependency or governing path.
**My scenarios:** full clone, the comparison ran and passed; clone of depth 1, 1 skipped with its reason; head merged in scratch with main at 20847a15, no conflict, and the list's test gave 2 passed.
**Tests (Windows, full clone of the head, no failure, no skip):** known_skips, release_payload_words, name_check and hand_over 84 passed; git_env, atrio_profile, check_parts, manual_numbers and two tests over all tracked files 142; all tests marked `real_checkout` in `skills` and `tools` 49 (some counted above too); build_plugin, charter and templates 151.
**Assumed:** the two earlier reviews hold for the gauge's behaviour; I did not repeat their scenarios.
**Not checked:** the public run of this head; Linux and macOS, except by reading; the gauge's other test files; the rest of the suite on the merged tree; any live window (T-8).