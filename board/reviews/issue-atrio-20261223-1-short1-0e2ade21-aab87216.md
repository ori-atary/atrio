---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short1
head: 0e2ade2135a2f9abce8f4652af4afdbcb51c9742
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: aab87216baee6214e
---
**Verdict: PASS-WITH-MINORS.** The mend itself has no finding. The minors are those of the verdict on 94f9464f, which still holds: the difference does not touch `spend_report`, `_file_key` or `_same`, so its one should-fix and its nice-to-haves stay open.

**What this change does:** all seven file searches in `tools/atrio_spend.py` go through one helper, `_glob_in`. It gives the folder to `glob` as `root_dir` and joins it in front of the matches.
**Stage 1:** passes. It mends the cause in the right file, no bigger than needed, and the class is right.

**The request, line by line**
- **A bracketed folder in other letter case is found: met, in a simulation.** I made name matching letter-exact on a disk that ignores case, as on a Mac. For `LAB [1]` typed as `lab [1]`, the old code found 0 sessions and the new code 9. In the same simulation the old test file fails 1 of 51 (`test_a_file_is_read_once_whatever_leads_to_it`); the new one passes all 52.
- **No folder or session name is part of a pattern: met.** No other `glob` call is left, and the patterns hold only `*`, `*.json`, `*.jsonl` and `subagents`.
- **Same files, same order: met.** I compared 11 made-up folders (brackets, braces, `[!a]`, accents, a hidden folder, hidden files), plus a link, a broken link, a missing folder, a file given as a folder, relative folders, `.`, the empty name and long-path spellings. 288 command-line runs of old and new gave the same output and exit code.
- **One test fails on every system without the mend: met.** It fails here with the old tool file, and also with any one of the seven searches put back or only the session id put back into the pattern. It checks the patterns, not the disk, so it should fail the same way on Linux and macOS (reasoned, not run).

**Two differences, neither a finding**
- Seat, state and `measures` folders were not escaped before, so one under a name like `LAB [1]` was read as empty on every system. They are now read. This follows from the request; the commit message does not mention it.
- The internal `path` of a row can keep a typed `/` where the old code wrote `\`. The files and their order are the same, and it is not printed.

**Also checked:** `root_dir` is safe for the stated minimum, Python 3.13. There is no new dependency, governing path, machine path or secret in the difference or the commit message, and the message is true.
**Tests:** `test_atrio_spend.py` at the head: 52 passed. With the old tool file: 1 failed, 51 passed.
**Assumed:** the simulation matches names as macOS does.
**Not checked:** a real Mac or Linux, the public run, the full suite, real transcripts.