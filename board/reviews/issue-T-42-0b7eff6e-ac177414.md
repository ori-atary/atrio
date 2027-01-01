---
brief: T-42
branch: issue/T-42
head: 0b7eff6edd8d8851a4e23507bdbce0df86c9e3a2
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ac177414a4133adb2
---

I am the first reader, and this is my fifth reading. I read only this difference and the code around it. Point 14 is gone. In my trials nothing was lost, and every stop could be finished. One small point is new (15).

All trials were in made-up projects on Windows with real git, mostly with the tests' stand-in for the setup check.

**Point 14: gone.** With a file held open during the repair, in `in` and in `back`, the message now says "git checkout failed", names the file, and says to close it and run the same line again. That worked both times.

## What you asked about

**Local settings that git held**
- **Git really killed while writing,** in `in` and in `back`, with 37 and 47 paths half done. I deleted git's lock file, and the same line finished. Afterwards the old state was back file for file and `git status` was clean. At no point that I looked at did both gauges stand in the settings.
- **A line added to them after the move:** `back` kept it in the move's folder and named the place.

**A file that git was told not to look at,** with both marks
- **`in`** now stops before anything changes, names the file and gives the way out. The file's own text stayed where it was, and `back` then closed the move.
- **`back`** still stops only after it has begun (15).

**The changed order in `back`**
- **The local settings held open by another program:** `back` stopped before the record said "backing". Only ATRIO's gauge stood in the settings, and the message said that the same command finishes. It did, file for file.
- **Broken off while it made room,** before the first removal: the next run finished. A file of the user's own that lay in the way was kept and named.
- I also meant to break it off at a second removal, but that trial showed no break, so I do not count it.

**Earlier trials, run again:** git killed with `core.autocrlf=true`, and a clean filter that hides a line. Both still come through.

**Tests:** I took out three parts, and a test for each turned red: the stop where the new commit holds the local settings, the stop at a hidden change, and the line by which the repair knows the move's own settings file. No old test was changed.

## Should fix

**15. `back` does not look for a change that git was told not to see, as `in` now does.**
- **Input:** after the move, `docs/trust.md` is marked `--assume-unchanged` or `--skip-worktree`, and changed.
- **Seen:** `back` begins, puts the old local settings back, and then git refuses the merge with "Please commit your changes or stash them". `git status` calls the project clean, so those words do not lead the CEO to the mark. The text was copied into the move's folder first. With the file moved out of the project, the same line finished.
- **Mend:** ask `_hidden` in `back` too, for the paths of its step, before it makes room.
- **Why it is no must-fix:** nothing is lost, the file is named, and moving it out ends it.

## Not checked
- Linux and macOS, and the public check of this head.
- Whether colleagues are told that this commit takes the local settings file out of git. Their next pull would then remove it from their folders too; I know this from how git works and did not try it.
- The live boot, the whole suite, and two runs of `in` at once.