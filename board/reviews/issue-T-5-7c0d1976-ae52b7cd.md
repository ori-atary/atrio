---
brief: T-5
branch: issue/T-5
head: 7c0d1976904d564be225170463f271ee54f9d41a
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ae52b7cdf77ed21f7
---
**What this change does.** With `"words": "2.10"` in `.claude/roleopt.json`, a turn's end asks for uncommitted work instead of a fresh state file. It asks for the state file only over 200,000 tokens, after a commit of the role's own. Lens A.

**Stage 1:** pass. Right file, behind the switch, nothing beyond the ticket; the class is right.

**Must fix:** none.

**Should fix**
1. **One checkout git cannot read switches off all of gate 1, and gate 6 at the turn's end** (`roleopt_gauge.py:1770`, `1849`). `open_work` raises for the whole look, and the bad entry stays in `wrote`, so every later stop faults too. This is the finding nearest to a must-fix; ticket rule 6 allows the fault itself.
   - Reproduced by deleting a worktree's admin folder: four new open files in the main checkout gave four stops let through, 4 `gate fault` lines and no miss. At 210,000 tokens with a newer own commit, the state file was not asked for.
   - With the boot open and the same broken checkout, the stop passes with the key and is held without it. A git call over 3 seconds takes the same path.
   - Smallest fix: catch the fault per checkout, keep its entry, judge the others, then run the boot and state-file checks and report the fault once.
   - If skipped: the gate can be off for the rest of a session after one spoken line.
2. **A checkout can wait forever** (`:1765`). I wrote a file in the main checkout, then one in each of three worktrees that stayed open. Five stops never named the main file, and logged five `checkouts left` lines. The order is the ticket's, but `gauge-failures.md:300` ("the others wait for a later turn") promises more. Fix: put checkouts with a write not yet asked about first, or correct the sentence.
3. **The text can mislead about an agent's files** (`:1799`). In a worktree where the role's own file was committed and seven agent files were open, it said "work of yours is not committed: ...agent0.py...: commit it on its branch, or take it back". A Team Lead who obeys could revert a running agent's work. Being asked once is a named limit; the wording is not. Fix: add "leave it if an agent is still working there".
4. **Three details no test holds:**
   - the role's own state file being kept in `wrote` (`:1544`): 46 tests pass without it;
   - `--untracked-files=all` (`:1736`): 15 matching tests pass without it, though a repository with `status.showUntrackedFiles=no` then hides new files;
   - `--no-renames` (`:1736`): the same 15 pass without it.

**Nice to have**
5. `:1752`: two spellings of one file, where resolving keeps the letter case (macOS), keep the older time, so a new write may not be asked about. By reading only. Fix: `mine.setdefault(n, p)`.

**Key results**
1. Met, except under a fault (1) or with more than three open checkouts (2).
2. Met: 199,999 and 200,000 do not ask, 200,001 does, no reading does not. An uncommitted state file is still named as open work at any size, which fits key result 1.
3. Met: `gate3` is untouched and its git call has the same arguments. All 35 tests of `test_roleopt_gates.py` (gates 3 and 6) pass with the key set.

**Definition of done**
- A fault lets the turn end: met.
- Today's tests pass without the key, none changed: met for the files I ran; the diff changes no old test file.
- Each rule has a test that fails without it: met for the rules, except the details in 4.

**My scenarios (17, made-up projects)**
- Named: staged only, deleted, renamed and never-committed files. Not named: another role's, another session's or a sub-agent's file.
- Never a loop: six stops, each after a new write, with the flag set from the second on, blocked once. A partly committed worktree is not asked about again until the next write there.
- Above the line: the open file is asked for, then the state file next turn, then its commit, then the turn ends.
- The list survives a compaction. Commits outside the seat's write list do not count.
- A worktree removal that failed halfway on Windows (a file held open) caused no fault.
- One scenario first failed through my own setup (its commit took a staged file along); rewritten, it passed.

**Rules taken out:** 19 variants. 14 made a test fail. Three are in 4. The other two, `literal` and `icase`, fail nothing on Windows; the later same-file check makes `literal` redundant.

**Tests**
- `test_roleopt_turn_end.py`: all 50 passed, in two runs. The first was cut by my time limit after 45 passes; the second ran the last 7. The old-against-new comparison ran, not skipped.
- `test_roleopt_gate1_shell.py` and `test_roleopt_gates_fold.py`, no key: 46 passed.
- `test_roleopt_gates_phase2.py` with the key: 60 passed, 7 failed. All seven assert the old record rule, which the key replaces.

**Docs, commit message, privacy:** true apart from 2. No machine path, session id or secret in the diff. No governing path, no new dependency.

**Assumed:** the harness sets `stop_hook_active` after a block. The gauge's own once-only count holds without it.

**Not checked**
- Lens B's points: speed with 50 worktrees, damaged state files, leftover processes.
- Linux and macOS runs; any live window (T-8).
- The other gauge test files, and 17 parametrised phase 2 cases that my selection dropped.

**Process notes:** the guard refused one command of mine (it read `del` in test text as a shell delete). I used the Write tool, as the brief says. Once I printed the last lines of all task output files instead of only mine; nothing from the others was used.