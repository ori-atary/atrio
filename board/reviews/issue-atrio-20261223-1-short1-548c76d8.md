---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short1
head: 548c76d8330fd807e0c5f671377ec6374a9a54c3
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
---
**Verdict: FAIL** (2 must-fixes, one root cause). Head read: `548c76d8330fd807e0c5f671377ec6374a9a54c3`, also the head of the pushed branch.

**What this change does:** `spend` now ends with a line saying what its total leaves out. `--also-config-dir DIR` adds every project under another config folder, as a line "also N" and in the total.

**Stage 1:** wanted, in the right place, no bigger than asked, class right. The request's own premise is wrong about the signing fixture, and the change took it over unchecked.

**Must fix**
1. **The printed statement is untrue** (`tools/atrio_spend.py:360`, docstring `:35-36`, commit message). It says "sessions started with a config folder of their own (signing and lab runs set one)".
   - The signing fixture sets none for the session: `tools/signing/sign_fixture.py:21` says "for the gauge alone", and `plan()` (`:226`) adds no `CLAUDE_CONFIG_DIR`.
   - Both Windows signing runs of 2026-12-22 (session ids left out here by the Team lead) lie in the user's own config folder, under their fixture's project name.
   - Smallest fix: name signing runs under "started in another directory". Cost of skipping: the reader looks for a folder that does not exist.
2. **A signing run cannot be counted, though the request names it.** Reproduction: `<scratchpad>/rshort1/scen2.py`, a made-up project (1.0M) and a fixture run (14.9M) in the same config folder.
   - `--also-config-dir` exits 2 for the config folder, for the run's transcript folder and for the run's directory. Only a separate `--folder` run, added by hand, works.
   - In the record behind "498.6M against about 537M", 14.9M of the missing 38.5M is such a run.
   - Smallest fix: let the option, or a second one, take a single transcript folder. If the TL reads "such a folder" as config folders only, the request needs a dated change and this finding a waiver.

**Nice to have**
- `:360`: with the option, "sessions started in another directory" are still called left out, but those under the named DIR are counted.
- `:770`: the own-folder guard compares the config folder only. If DIR's `projects` is a junction to the user's own, every project is added (made-up run: 7.5M became 277.5M). Compare `projects` too.
- `:785`: no test covers `if not r["also"]`; removing it leaves all 42 tests green.

**The request, line by line**
- Text and `--json` say plainly what is missing: **not met** (present in both, but wrong about signing runs).
- A known folder can be counted, with its own line and in the total: **met** for a separate config folder, **not met** for a signing run.
- Numbers without the option unchanged: **met**. Base and head match on `spend` with and without `--since`, apart from the new line and JSON keys. `agents` and `measures` are identical.
- A message counts once over all folders: **met** (ids shared across three folders, both orders).
- One odd record never stops a run: **met** (junk lines, wrong types, a directory named `.jsonl`).
- No session id, prompt or path in the text view: **met**. Error messages on stderr repeat the DIR as typed.
- Standard library only: **met**. No governing path, secret or machine path in the diff; no docs page made untrue in those I read.

**Tests**
- `test_atrio_spend.py` 42 passed, `test_git_env.py` 74 passed, `test_docs_release_true.py` 3 passed.
- Change undone in a copy: 6 failed, 36 passed. Of 10 single faults, 9 were caught.

**Assumed:** the lab runs do use their own config folder (from a lane note; that machine was not read).

**Not checked:** the full suite; Linux; the option on real transcripts; whether other real runs lie in the user's own folder.

**To report**
- The guard refused one of my shell searches because its pattern named the program. I did not retry it in the shell; I used the Read and Grep tools.
- I listed file names in the real transcript folder to place the two signing runs. One fault copy, with the home-folder guard removed, also read real transcripts during its test. It wrote nothing, and I saw only its pass/fail line.
