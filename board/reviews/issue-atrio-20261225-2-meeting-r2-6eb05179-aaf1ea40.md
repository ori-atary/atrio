---
brief: atrio-20261225-2
branch: issue/atrio-20261225-2-meeting-r2
head: 6eb051795bd4d6974d2de53532fe421727ce1e7d
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: aaf1ea40a6e756ffe
---
**What this change does.** A part of a Grep's file pattern now counts as a file name only when it is made of signs that the search tool and the program read alike; any other part counts as every file. A folder that cannot be listed refuses the search, unless it is closed to this user, gone or no folder. `papers/` may not be or lie in a repository, `open` refuses a folder inside another meeting's folder, and the macOS copy names are closed.

**Stage 1:** pass. It mends the fault in the right file, and class high is right. No governing path, dependency, machine path or private text is in the difference.

**Must fix:** none.

**Should fix**
1. `tools/atrio_meeting.py:403`, test at `tools/test_atrio_meeting.py:1368`: no test holds the `casefold()` on the file's name. With `name.lower()` there, all 458 tests still pass, but Grep with `ß*` passes over a `ß.key`, which the real Grep then reads. The head itself refuses it. Fix: add (`ß.env`, `ß*`) to that test. Cost of skipping: a later edit could reopen this unseen.

**Nice to have**
2. `tools/atrio_meeting.py:396` and `:455`: the hint shows the pattern in small letters. After `{README.md,.env}` it offers `readme.md`; that passes, but the real Grep minds capitals (`READ*` did not find `read.md`), so it can find nothing. Fix: show the form as it was typed.
3. `tools/atrio_meeting.py:149`: `.env 2`, `credentials 2.json` and `credentials.old.json` stay open. The docs do not claim them, and they were open before.

**The contract** (what the difference touches)
- Line 1, met: `open` run again renews the folder with papers in it, and refuses a `papers/` that is a repository and a nested folder (also in capitals and through a junction).
- Line 2, met for the refusals I undid; minor 1 is a missing test case, not a missing refusal.
- Line 3, met: a write into a repository at or below `papers/` is refused, a usual note and picture pass. The reader got the summary and never the notes (15 calls: short name, no path, `#x`, a pattern with `../`).
- Line 4, met: a folder that cannot be judged is refused.
- Line 5, met: the hook command from the written settings said "Hands tied: checked", and "Hands NOT tied" once `papers/` held a `.git`.
- Line 6: not touched by this difference; its tests pass.
- Hard lines: none touched. I know of no change to the contract.

**My scenarios, on made-up data**
- *Real Grep beside the program.* 82 patterns went to the program. I ran 20 calls of forms it lets through in the real Grep (among them `backup,2026.key`, `!x,{a,b}`, `sub/.`, `.env/.`, `--no-ignore`, `..`, `x{,y}`, type `py`). None showed a closed file. `#x` read all 18 files in the real Grep; the program refuses it.
- *Random patterns.* 11,000 were judged by the program, and each one it let through was run in a separate ripgrep 15.0.0: 3,943 passed, 0 reached a closed file. The same first 6,000 against 2cb9cd26 gave 107 that did, so the check can see the fault.
- *Types.* Each of the eight known types covers all that ripgrep lists for it.
- *Real Glob.* Patterns that hide a drive (`{C,D}:/...`, `[C]:/...`) and one through a junction found nothing. `.en[v]` and `*env` show the name `.env`, never its text; the docs say that Glob shows names.
- *Folders.* The real Grep read a `.env` at the end of a path of over 300 signs; the program refuses that search. It passes over a folder closed to this user, and the real Grep showed nothing from it.
- *Copy endings.* 184,737 names against 2cb9cd26: none that was closed is open now.
- *Usual searches.* `*.md`, `**/*.py`, `src/*.ts`, `*.{ts,tsx}`, type `py`, and no pattern in a clean folder all pass.

**Did anything open that was closed at 2cb9cd26?** I found nothing.

**Tests:** `tools/test_atrio_meeting.py`: 458 passed, 2 skipped. I undid 12 parts of the change or the code beside it, one at a time: 11 made tests fail, one did not (minor 1).

**Assumed:** the Grep and Glob of my session are those a meeting gets.
**Assumed:** the separate ripgrep reads patterns as the built-in one does; the forms I tried in both agreed.

**Not checked:** a live meeting, and whether Claude Code obeys the settings and the hook (the proof, line 8).
**Not checked:** macOS, Linux, and a Windows with long paths off (only the tests simulate its error).
**Not checked:** the full test suite and the public run (line 7).
**Not checked:** the parts outside this difference, beyond the code it relies on.

**Definition of Done, lines 1 to 6:** met at this head as far as reading can tell, for all that this difference touches; for the rest I rely on the two whole readings at 2cb9cd26.