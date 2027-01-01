---
brief: T-42
branch: issue/T-42
head: 0b7eff6edd8d8851a4e23507bdbce0df86c9e3a2
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ad39656e399e178a8
---

Findings 1, 2 and 3 are gone at their root, and the mends broke nothing in what I tried. Two new should-fix points, 5 and 6, both on the way back. The difference touches only the program and its tests, both in the ticket's `area`, and removes no test line.

**Findings 1 to 3**

1. **Gone.** Where git holds `.claude/settings.local.json` and the new commit still holds it, `in` stops with nothing changed and the move still open.
   - With the file taken out of git in the copy, I broke `in` and `back` for real, by a second handle on that file and on a file of the step.
   - The counts at the four stops were 0 old and 0 ours, 0 and 8, 0 and 8, 2 and 0: never both above zero.
   - `back` then gave the old state file for file, and git held the file again.
   - Taking the stop out turned its test red.
2. **Gone for `in`, as I named it.** A change hidden under `skip-worktree` or `assume-unchanged` now stops `in` before the move begins: tree as before, no scratch folder left.
   - The printed way out (marks off, change removed) let `in` finish, and `back` afterwards.
   - Taking the stop out turned its test red.
   - The same mechanism on the way back is finding 5.
3. **Gone.** With `drop_old_pages` and `replace_local` swapped, the new test turns red.

**What the mends could have broken, tried at the new head**

- The real break of git's merge by a held file, with `core.autocrlf=true` and a folder on LF: the same line finished and `back` ended clean. The same three files as before differed from the start; I did not compare their bytes again at this head.
- The way back after a day of use: the same result as at the earlier head.
- The whole road through the command line in the variant `whole`, with the real setup check: on 2.10, eight gauge entries, check passing, `back` file for file. No piece of the made-up secret in any output, in `move.json` or in a commit.
- The new clause by which the repair knows the local settings that `in` wrote: taken out, its test turns red.
- The changed order in `back` does what it says. I let the owner change the local settings after the move and broke `back` right after its record said "backing". Run again, it finished file for file and named the later text it kept aside. With the old order put back in a copy, the second run stopped at that file as "neither as before nor as after".

**New findings**

5. **Should fix: a hidden change begins the way back before anything refuses it.**
   - *Input:* after the move, a file that the way back changes is marked `skip-worktree` and changed.
   - *What goes wrong:* `back` records that it began, puts the old local settings back and keeps a copy; then git refuses the merge. The next run stops until the file is moved out by hand.
   - *What holds:* after that it finished file for file and named the copy. Nothing is lost.
   - *Smallest mend:* ask `_hidden` in `back` too, before the record says "backing", for the paths of the undo that the head holds.
6. **Should fix: no test holds the new order in `back`.** With the old order put back, the 21 tests I picked around the way back stayed green (the new test's twelve cases among them, and the tests of a broken-off way back). Mend: the case I tried above as a test, a changed local settings file in a project whose git held it, broken off at `restore_local`.

**Not checked**

- The whole suite at this head, and the public check.
- Linux and macOS.
- A break between the making of room and the writing of the record in `back`: read only, not tried.
- The new message where git fails in the repair: I read it and saw the plain merge message in a real break, but did not make the repair's own command fail.
- The live boot, which is not mine.