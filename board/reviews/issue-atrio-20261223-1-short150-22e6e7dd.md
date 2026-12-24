---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short150
head: 22e6e7dd2d533534e08af9272c3397a6b0ffcffd
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
**Verdict: PASS-WITH-MINORS**
Head read: `22e6e7dd2d533534e08af9272c3397a6b0ffcffd` (one commit; the branch still points at it).

**What this change does:** `tools/atrio_spend.py` gets a fourth view, `compacted <agent id> ...`. It prints one line per id and exits 0 (never compacted), 1 (compacted at least once) or 2 (not known).
**Stage 1:** pass. It is needed, it sits in the tool that already reads compactions, and it is no more than was asked. Class standard fits.

**Must fix:** none.

**Should fix**
1. `docs/INDEX.md:32` still lists only `spend`, `agents`, `measures`, under a question about tokens. A Team Lead who looks there for the reviewer check does not find the command. Fix: one row for it. If skipped, the command stays hard to find.

**Nice to have**
2. `tools/atrio_spend.py`, `main`: `compacted a0 --json` prints plain text and exits 0, though the help promises JSON. `--parent` is ignored in silence too, and by reading so are `--cutoff`, `--seats-dir` and `--state-dir`, while `--since` is refused. Fix: refuse them the same way.
3. `agent_transcripts`: `os.walk` does not follow symbolic links. A second transcript with the same id behind a linked project folder would be missed, and the one found answers alone. A Windows junction is followed: I got "2 transcripts fit". The symbolic-link case is from reading only, since this machine refused to make the link.
4. `compactions`: a file of valid JSON that is no transcript (`{"hello": 1}`) gives "never compacted", exit 0. Fix: ask for at least one user or assistant record.
5. The guard against a forged second line (`repr` of an unprintable id) works, but no test holds it: with it removed, all 45 tests still pass.

**The request, line by line**
1. One command, one plain line: **met** ("never compacted", "compacted 1 time", "compacted 2 times").
2. Exit code tells three cases apart: **met** (0, 1, 2, seen from real processes).
3. "Not known" covers each case and names it: **met**, but for the contrived file in point 4. Checked: no transcript, two that fit, empty or blank file, cut last line, zero bytes, byte-order mark, 200,000-deep nesting, a non-object line, a file and a folder really denied by Windows permissions. A compaction followed by a cut line also gives "not known".
4. Several ids, one line each, worst code: **met** (`once nobody clean` gives 2 and three lines).
5. Only reads, no content, no path unless asked: **met**. My planted private words never appeared, and paths came only with `--path`.
- Must stay: **met**. The merge tool, review records, standard and role texts are not in the diff. Eleven calls of the older views, `--json` and error cases included, gave the same standard output and exit codes on main and on the head.
- Left open: **met**. It is a new word of the standing tool, with the line reader and the compaction test shared, not written twice. The choice is stated in the commit message.

**Commit message and docs:** the statements I checked are true. No secret, machine path, session id, new dependency or governing path in the diff.

**Tests**
- `tools/test_atrio_spend.py` on the head: 45 passed.
- With main's version of the tool under the new tests: 8 failed, 37 passed.
- Seven single faults injected: six caught, one not (point 5).
- My own scenario: about 50 calls on made-up transcripts, in `<scratchpad>/review150/scen.py`.

**Assumed:** a sub-agent's compaction is written as `compact_boundary` in its own `agent-<id>.jsonl`. The repository's facts page records that entry only for role windows, and all made-up data rests on this. If it were false, the command would wrongly say "never", so one look at a sub-agent known to have been compacted is worth making.

**Not checked**
- Any real transcript, and the time a search over all real projects takes.
- Linux, macOS, and Python versions other than 3.14.
- The full test suite.
- The guard refused one of my commands, which removed a link in my scratch folder. I dropped that step.
