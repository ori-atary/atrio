---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short1
head: 94f9464f15837ce53a1cb78da8be51fbbd73df4e
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
**Verdict: PASS-WITH-MINORS** (no must-fix). Head read: `94f9464f15837ce53a1cb78da8be51fbbd73df4e`, also the head of the pushed branch as last fetched.

**What this change does:** `spend` says in text and `--json` what its total leaves out. `--also-folder DIR` adds one project's transcript folder and `--also-config-dir DIR` a whole other config folder. Each gets a line "also N" and is in the total. Each file is read once.

**Stage 1:** passes: wanted, in the right place, no bigger than asked, class right.

**The earlier findings**
- **548c76d8, 1 (untrue words about signing runs): mended at the root.** The words match `sign_fixture.py:21`. The first commit's message keeps the old claim, and the second corrects it.
- **548c76d8, 2 (a signing run could not be counted): mended.**
- **7fea749e, 1 (a `subagents` folder counted twice): mended at the root.** Its cases now give 50.0M and 64.0M, in both orders and four spellings. All 120 orders of five options give 87.0M.
- **Neighbours opened by the last mend:** Should fix 1 and the first Nice to have. Neither gives a wrong total in any run I made.
- **7fea749e's two nice-to-haves: mended,** each with a test that fails when the line is removed.

**Should fix**
1. **"nothing new, what it holds was read already" can be untrue** (`tools/atrio_spend.py`, `spend_report`, `nothing_new`).
   - Reproduction, `<scratchpad>/rshort1c/scen.py`, "raised value": the added folder holds a known message id with a larger usage. The total rises from 50.0M to 57.0M, yet the output says "nothing new".
   - The total is right by the largest-value rule; only the sentence is wrong. It needs a transcript copied in the middle of a message, so I did not make it a must-fix. By the letter of your "untrue output" rule you may.
   - Smallest fix: do not set `nothing_new` when a re-met id raised a count, or say "no new message".

**Nice to have**
- `_file_key`: using the plain path as the key leaves all 51 tests green, because the message-id rule already covers other spellings. The disk identity adds one risk: on a file system with repeating file numbers, a whole file would be dropped silently, even without the options (reasoned, not reproduced). `key = path` is smaller and safer.
- `_same`: the own-folder guard misses a network spelling. `--also-config-dir` with the `\\localhost\<drive>$` form of the own config folder was accepted, and 50.0M became 964.0M. Compare by file identity there.
- Two behaviours are right but untested: a folder with only messages before `--since` is not called "read already", and `--also-folder` on a config folder that holds a top-level `.jsonl` is refused.

**The request, line by line**
- Output says plainly what is missing, with and without the options, text and JSON: **met**.
- Both kinds of folder can be named, each with its own line and in the total: **met** (50.0M + 14.0M + 23.0M = 87.0M).
- Numbers without the options unchanged: **met**. On 60 random projects, `spend` (text and JSON), `agents` and `measures` equal the base, apart from the new line and keys.
- A message counts once over all folders: **met**. The same 60 projects with five overlapping options match a separate count.
- One odd record never stops a run: **met**. No session id, prompt or path in the text view: **met**. Standard library only: **met**.
- No governing path, secret or machine path in the diff or commit messages. No docs page that names the tool is made untrue.

**Tests**
- `test_atrio_spend.py` 51 passed; `test_git_env.py` 74 passed; `test_docs_release_true.py` 3 passed.
- Change undone in a copy: 15 failed, 36 passed.
- Of 14 single faults, 9 were caught. The 5 missed: two on the file key and two behind the untested behaviours above; the last is a guard that a second guard repeats.

**Assumed:** lab runs use a config folder of their own, as the corrected request says.

**Not checked:** the full suite; Linux and macOS; the options on real transcripts; whether the gap from 498.6M to about 537M now closes.

**To report:** I counted file-name shapes in this project's real transcript folder, without opening a file. All 871 transcripts lie where the tool looks. A transcript nested deeper under `subagents/` would be missed without a word, but none exists there.
