---
brief: T-42
branch: issue/T-42
head: eb0e67ea42ec95cccc5d2f594a42ebefa2e021bc
round: 2
stage: 2
verdict: FAIL
must_fix: [10, 11, 12]
ceo_only: []
reader: a7e53f803cccf6009
---

Findings 1 to 8 are gone at their roots, but the new part that puts a half-done merge right stops honest projects: where git holds a changed file with CRLF inside, `in` stops twice and `back` never ends. I read only the diff since `877f3519` and the code it touches. New findings are numbered from 10; finding 9 is not in this branch, as you said.

**The mends, each tried again with my first-round trials at this head**
1. **Local settings in the commit:** gone. `in` stops and says how to take the file out, also with the real check.
2. **A file where a folder comes:** gone. `docs/notes` was saved, and `back` brought it back.
3. **An ignored `.claude/settings.json`:** gone both ways.
   - Still ignored in the copy: `in` stops.
   - Held by git from now on: it needs the answer "looked through, no secret". Its own `permissions` were kept, the guard's hook was there, and the real setup check in the project exited 0.
4. **A page answered "stays":** gone. `in` stops for the one deleted in the copy and for the ignored one that the commit would write over.
5. **Compiled files that git holds:** gone. `git status` was clean after `back`.
6. **Checks without a test:** gone. I took each out again, and each turned a test red.
7. **Pages:** gone. The four pages and the gauge skill's section 4 say what is so.
8. **File modes:** mended with `secret=True`; a test holds it. Not seen by me on Linux or macOS.

**The part that puts a half-done merge right (`_settle`)**
- **Broken off before each change:** before each of 10 (`in`) and 8 (`in`, whole `.claude/` ignored) single changes, and before 65 and 59 in `back`, of whose index lines I took about one in seven.
- **Git's merge left half done:** 14 ways each for `in` and for `back`, in two shapes of project: all paths written, one, half, random sets, and the index already new.
- **Result:** every run finished or went back to the old state, file for file, and two gauges never stood side by side.
- **A wrong yes:** none found. A third text in a changed file, a page of the CEO's own at a new path, and a late file where the board's folder comes each stopped it with nothing written. It removes a file only when its bytes equal what git holds.

**Must fix**

10. **`in` stops twice and `back` never ends where git holds a changed file with CRLF inside.**
    - Where: `_hashes` asks `git hash-object --stdin-paths`, which turns line ends without looking at the index. Git itself leaves such a file alone, so `git status` is clean.
    - Input: `core.autocrlf` true or input, and `.gitignore` and `docs/trust.md` committed with CRLF inside. The move changes `.gitignore` in every project.
    - Seen: `in` passed every check, then stopped before the merge with "neither as before the move nor as after it". `back` stopped with the same words.
    - Following the advice to move the files out: `in` stopped again after git's merge, still saying "Nothing was written", and passed at the third run. `back` stopped five times running and stayed at `backing`, because its first step writes the files back and its next one refuses them.
    - The first head passed this project; the mend brought the fault.
    - Mend: take the file's id without filters as well, and accept either. Add a test with CRLF inside the blob; the present line-end test has LF inside.

11. **The stop "a folder lies where the file ... was" is never reached.**
    - Where: `restore_files` reads the path before it asks whether a folder lies there, and reading a folder raises first.
    - Input: the ignored file `docs/notes` of finding 2, and after the move a committed `docs/notes/later.md`.
    - Seen on Windows: `back` ended in a bare "Permission denied", followed by "The same command finishes what was begun". That is not so: the state stays at `backing`, and nothing says to move the folder away.
    - No test holds the stop: taken out, six picked tests stayed green.
    - Mend: ask for the folder before reading, with a test.

12. **Two new checks in the part that may remove files have no test.**
    - The second `_settle` after git's merge ("git may only warn where it cannot remove a file"): taken out, 11 picked tests stayed green.
    - The stop for a file that git does not hold on a folder the step makes: taken out, 13 stayed green. It works; my late `journal` file was refused by it.
    - `docs/trust.md` asks two tests for each refusal.
    - The other 30 new checks I took out each turned a test red.

**Old tests:** none was changed in what it asks, taken out or switched off. The helpers gained the third project, and the fixture now switches off git's global and system settings.

**Ticket and area:** all 13 changed files are in the area as it now stands on `main`. The key results and the definition of done are unchanged.

**Safe to publish:** nothing private in the five new commits or their messages.

**Lines for the page (no finding)**
- Section 9, step 4: a page or file that git ignored and that goes into the commit gets the CEO's look first, like a settings file. A page's header may hold a secret too, and the new stop's advice "or commit it" leads there.
- Section 9, step 5: `in` now also prints "stays:" for each hook that is not ATRIO's; "what they will see" does not name it.

**Not checked**
- Linux and macOS: file modes, and a changed path that is a symbolic link. Read in the code only: `_hashes` follows a link, while git holds the link's own text.
- The whole suite and the public check at this head.
- The live boot.
- Each taken-out check against the whole test file: I ran the tests that touch it and searched the rest by text.