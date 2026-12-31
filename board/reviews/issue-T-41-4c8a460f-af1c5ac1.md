---
brief: T-41
branch: issue/T-41
head: 4c8a460fcff5e4d76d7fc06ec74ef92a936ac11c
round: 1
stage: 2
verdict: FAIL
must_fix: [9]
ceo_only: []
reader: af1c5ac15f9044a07
---

All eight earlier findings are mended. The mends brought in one new must-fix: `own` can say something untrue about whether git holds a page. There is also one should-fix in `/atrio`'s text.

**The earlier findings**
1. **Secret shown from a hook: mended at the root.** The name is now shown only where the first word is surely a program. My PowerShell case gives "no program name". I ran about 40 commands of my own again, and no assignment or key leaked. The last part of a path is still shown where the path begins with a variable (`"$X"/name`). In `sh` that is a program, so this is no finding.
2. **`kubectl` as a role page: mended.** `kubectl`, `systemctl` and `octo` no longer count, while `p-tl` and `cto` do. The adopting page says the same.
3. **Folder without git: mended.** The new sentence in section 1 is right.
4. **Branches without a test: mended.** I took out all six again, the two small ones I had named, and seven checks of the new code. Each of the 15 turned a test red.
5. **`docs/adopting.md` on `standard_version.py`: mended.**
6. **Submodule under `.claude/`: mended.** I tried it with a real submodule, and it is named under point 2.
7. **`own`'s list for "without a trio": mended.** The new sentences leave one gap, finding 10.
8. **`docs/architecture.md` and `docs/INDEX.md`: mended.** Both are now in the ticket's area.

**Must fix**

9. **`own` can say wrongly whether a page has changes that are not committed** (`_committed` in `skills/atrio/atrio_adopt.py`, new since the last head). I saw it go wrong in both directions.
   - **A clean page is called changed.** Input: a role page committed with CRLF line endings, in a checkout with `core.autocrlf=true`, the usual setting of Git for Windows. `git status` shows nothing, but `own` says "held by git, with changes that are not committed". The cause is that `git hash-object` turns CRLF into LF without looking at how git holds the file.
   - **A changed page is called held.** All pages go into one command line. With 900 agents and one of them changed, `own` said only "held by git" for that one; with 200 it was right. When the command fails, its error is swallowed and every page counts as unchanged. `test_own_goes_on_when_git_cannot_hash_the_pages` even holds that answer as the right one.
   - **Why it matters:** the CEO reads this line to know whether git gives a way back.
   - **Mend:**
     - Count a page as unchanged if its hash with or without `--no-filters` equals the committed one.
     - Pass the paths through `--stdin-paths`.
     - Where git gives no answer, say that it could not be asked whether the page has changed.
     - Add a test for the CRLF case, and turn the expectation of the test named above.

**Should fix**

10. **`/atrio` does not say how the mend of point 2 gets into the setup's commit** (`skills/atrio/SKILL.md`, section 1, "Without a trio").
    - The new sentence says "mend it on the CEO's word before the setup". But section 3 says "write nothing but what it names". Section 4, step 9 reports any changed line that is not on the page as a fault, and commits only the page's files.
    - So a mended `CLAUDE.md` may stay uncommitted. The remote then still holds the old text, and every merge is refused.
    - Mend: "put its mend on the page of section 3, so that it is committed with the setup".

**Key results**
1. **The kind in the first lines: true** for each kind I built or read a test for.
2. **What is its own, everything that would stop a move, nothing written: true except for finding 9.** The tests compare all files, git's status and the index before and after.

**The CEO's file, `skills/atrio/SKILL.md`.** I read every sentence changed since `main` again. Apart from finding 10, they agree with what the program does. The new wording in section 8, "the copy's record, `upstream.json`", is clearer than before. If finding 10 is mended, the go is for the new text.

**Old tests.** Since `main`, only the one in `skills/atrio/test_atrio_charter.py` was changed, as the design asks. None was taken out or switched off. No file outside the area was changed.

**What I tried**
- All tests of this task in `test_atrio_adopt.py`: green. So are the charter, version, release-docs and git-environment tests.
- Load: 20,000 files took 1.1 seconds and 900 agents 0.9 seconds.
- A working copy and an untracked repository inside the project. `own` handled both without a fault.
- Joining the branch with `main` as it is now: no conflict.

**Not checked**
- A live `/atrio` session.
- Linux and macOS, and the result of the public check for this head.