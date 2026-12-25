---
brief: T-5
branch: issue/T-5
head: 7c0d1976904d564be225170463f271ee54f9d41a
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ae18b1b595293e6ee
---
**What it does.** With `"words": "2.10"` set, a turn's end asks git about the files the role wrote, and asks for the state file only over 200,000 tokens after a commit of the role's own. Without the key nothing changes. Stage 1: right thing, right file, no more than asked. This is lens B: switched off, and faults.

**Must-fix:** none.

**Should-fix**
1. One unreadable checkout switches off the whole of gate 1, for as long as it stays unreadable. `open_work` stops at the first git error, so the other checkouts, the state file and the open boot's reason are not looked at either.
   - Reproduction: write in a worktree, delete its folder under `.git/worktrees`, then write four files in the main checkout with a stop after each. All four turns ended and none of the four files was named. The fault is said once, then only logged.
   - With `boot_gate` on, the open boot's reason was not said in three stops. With one worktree over 3 s, an open file in the main checkout was not named.
   - None of this repository's 81 worktree folders is in that state today. Mend: catch the fault for each checkout, judge the others, then say the fault.
2. The 3 s limit does not hold on Windows when git has started a child process. `subprocess.run` ends git, then waits for the child to close the pipes.
   - Reproduction: `core.fsmonitor` set to a script that sleeps 25 s. The stop hook took 29 s. Ended by me at 15 s (the hook entry's limit), it left its lock file, logged no fault, and the next prompt said nothing.
   - The docs' "slower than 3 seconds [...] is said once" is not true for this case. This repository sets no fsmonitor and has no `.gitattributes`, so I do not expect it here. By reading, gate 3 uses the same git call today. A git that hangs by itself is handled (scenario 3).
3. Three checkouts that stay open hide a fourth for good. The three newest are asked again at each stop, also when already asked about.
   - Reproduction: `docs/mine.md` open in the main checkout, then a write in each of three worktrees, nothing committed. In six stops `docs/mine.md` was never named, neither in a refusal nor in a miss; only `checkouts left` was logged.
   - This follows the ticket's wording, but the docs' "the others wait for a later turn" promises more. Mend: take checkouts not yet asked about first, or say it in the docs.

**Nice to have:** four behaviours that no test held in my run on Windows: the role's own state file counts as open work (it does; I tried it); `--no-renames`; the guard that keeps the newer `own_commit`; a worktree asked again after each write there. `icase` is not held on Windows either; by reading it matters on macOS.

**The contract**
- KR1, no turn ends with own work uncommitted: met, within the ticket's limits; see 1 and 3.
- KR2, no state file asked for below 200,000: met (tests at 199,999, 200,000 and 200,001).
- KR3, the hand-over as strict as today: met; `gate3` is unchanged and its tests pass with the key set.
- A fault lets the turn end: met in every fault tried; for a hanging child only through the hook's time limit (2).
- Without the key all as today: met by my comparison. No old test file is changed.
- Each rule has a test that fails without it: met for the five I took out with success, listed under Tests.
- Docs true: met but for the two sentences in 2 and 3. No machine path, session id or secret in the diff or the commit message.

**My scenarios**, on made-up projects in <scratchpad>
1. Old and new gauge side by side without the key: 28 random stories of 45 steps (four windows, commits, compactions, damaged and older states, broken config, odd paths). 0 differences in answers or written bytes, 83 blocks among them. An early run showed one difference; it was a file time my script had not fixed, and old against old differed too.
2. Fifteen damaged state values with the key: exit 0 each time, never a loop. An unusable entry in `wrote` (empty name, NUL, huge number) keeps the gate off like 1.
3. Git that hangs by itself: 5.5 s and 4.2 s, the turn ends, said once, no git process left over. Git missing: ends. Damaged index: ends. `index.lock` present: still answers rightly.
4. Eight git settings that change what `status` prints, a staged rename, a detached worktree: right each time.
5. Time at a turn's end, 50 worktrees, 1,016 tracked files, on a busy PC, median and maximum: old 0.44 / 0.64 s; new without key 0.42 / 0.84 s; with key and nothing written 0.14 / 0.43 s; one checkout 0.18 / 0.67 s; three 0.80 / 3.08 s. No fault.
6. Linux and macOS by reading: `/private/var`, letter case, a name below a file and separators are handled. The written list uses the clock, not file times. An own file deleted under another letter case or accent form is missed: rare.

**Tests**
- `test_roleopt_turn_end`: 49 passed, 1 skipped (the old-against-new test needs git history, which an export lacks). The guard refused me a checkout in a scratch clone, so I did not run that test; scenario 1 stands in for it.
- `test_roleopt_gate1_shell`: 24 passed. `test_roleopt_state_writes`: 62 passed when run alone.
- Before that, with three of my runs side by side, one gate 4 test failed once (`test_gate_4_lets_a_spawn_through_in_compacting_with_nothing_to_judge[None]`). I did not catch the reason. It passed five times after; the change does not touch gate 4.
- Ten changes to the code, one at a time, without gate 3's tests: five made a test fail (nested repository, three checkouts, the `checkouts left` line, the miss after an unblocked miss, the 3 s limit); five did not (see "Nice to have").

**Assumed:** that the harness lets a turn end when it stops a Stop hook at 15 s.
**Not checked:** a live window with the key (T-8); a real Linux or macOS run; the public check's result; lens A's questions; the full suite.