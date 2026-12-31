---
brief: T-41
branch: issue/T-41
head: a2f36d79686a6bb2c2e8c4466e0d200509d94ef5
round: 1
stage: 2
verdict: FAIL
must_fix: [1, 2, 3, 4, 5, 6]
ceo_only: [1]
reader: af1c5ac15f9044a07
---

`drift` now says first which kind a project is. `own` lists what is the project's and what would stop a move. `keep` records a CEO's own change to the standard, so that a newer release does not take it away unseen. The change belongs here and follows the design. The faults are at its edges.

**Key results**
1. **The kind in the first lines: not true yet.** Each kind I built was named correctly, except in findings 2 and 3.
2. **What is its own, everything that would stop a move, nothing written: not true yet.** Nothing was written in the builder's tests, which compare files, git's status and the index. Findings 1 and 6 break the rest.

**Definition of done, the lines that can be met now**
- "Can't be brought to 2.10 yet is told so, with the reason": true for old words and for roles of its own.
- The release note begins with 2.8, T-35 and the way back: true.

**Must fix**

1. **`own` can print a secret from a hook** (`_program` in `skills/atrio/atrio_adopt.py`).
   - Input: a PowerShell hook, `$env:API_KEY='q7Zp/MADEUPSECRETxx'; ./notify.ps1`. Output: `another's, program MADEUPSECRETxx`.
   - Why: only `NAME=` counts as an assignment. Any other first word is cut at its last `/`, and the rest is taken for the program's name. Many keys hold a `/`. `${env:X}='a/b'`, `$t='a/b'` and `A[0]=a/b` leak in the same way.
   - The test has this form only without a `/`, so it stays green. PowerShell is the default hook shell on Windows without Git Bash (`docs/harness-facts.md`).
   - Mend: give no name where the first word holds a `=`, checked before the cut at `/`. Add the case with a `/` to the test.

2. **A skill named `kubectl` counts as a Team Lead's page** (`_is_role`, a bare `endswith`). So do `systemctl` and `octo`.
   - A project with only that skill is "with roles of its own", so `/atrio` refuses to set it up.
   - A project on 2.10 that adds such a skill becomes "a mix (missing: the part "This project" in .claude/skills/kubectl/SKILL.md)". `/atrio` then no longer offers it a newer release.
   - Mend: the ending must be the whole name or follow a hyphen or underscore. Test `kubectl` beside `p-tl`. Say the same in `docs/adopting-existing-roles.md`.

3. **`/atrio`'s new first step fails in a folder without git** (`skills/atrio/SKILL.md`, section 1, step 1).
   - `drift` and `own` both end with exit 2 and `no git project found`. No kind is said, and the page does not say what to do.
   - The same page supports this case: section 0 takes the current folder, and section 4 runs `git init`.
   - Mend: one sentence in step 1. Without a git repository, skip both commands; the folder has no trio unless a role is found by looking.

4. **Six new branches are held by no test.** I took each out, and the tests chosen for that part stayed green. `docs/trust.md`, part 1, asks for a red test.
   - `.claude/settings.json` that cannot be read (point 3)
   - a malformed `allowed_text` (point 2)
   - a file under `.claude/` that is not UTF-8 (point 2)
   - the project's own `governing` and `ceo_gated` patterns (point 2)
   - `records` that cannot be read (point 5)
   - the line "changed, and the change is not recorded" in `own`

   Without one of the first five, `own` can say "none of the six things" where something stands in the way. Mend: one more case each in `THE_SIX`, and one assertion for the last.

5. **`docs/adopting.md`, the file list, is now untrue.** It says that `standard_version.py` is "for the tests only". `atrio_adopt.py` now reads the machine's words with it. The program's own head was corrected, but this line was not.

6. **A git submodule under `.claude/` stops every merge, and `own` does not name it.**
   - Tried with a submodule at `.claude/skills/shared`. `own` says "none of the six things that are looked for". The merge tool's own check refuses: "its index entry is not a blob".
   - Why: `_refused_files` skips whatever is not a regular file.
   - Mend: name each index entry of mode 160000 whose class is governing or CEO-gated.

**Should fix**

7. **For "without a trio", `/atrio` does not say what to do with `own`'s list.** An agent with a long dash or a `CLAUDE.md` with an import is listed there. The page tells the window to show that list only for the kinds it does not move. The project is then set up, and every merge is refused. Mend: one sentence in that bullet, to show the list and mend point 2 before the setup.

8. **Two pages outside the ticket's area are behind.** The Architect should take them or widen the area.
   - `docs/architecture.md` lists the program's commands without `own` and `keep`.
   - `docs/INDEX.md` still describes the old adopting page ("in order, what it keeps, how to go back").

**The CEO's file, `skills/atrio/SKILL.md`.** I read each changed sentence. Apart from findings 3 and 7, they agree with what the program does. Sections 6 and 8 match `keep`, `--replace` and `--drop-own`. The go should wait, since findings 3 and 7 change this text.

**Old tests.** One was changed: `test_no_change_of_the_ceos_stays_uncommitted_or_is_lost_unread` in `skills/atrio/test_atrio_charter.py`. The design asks for it, because the sentence that one `FAIL` line may stand goes. None was removed or switched off. No file outside the area was changed.

**What I tried**
- About 40 hook commands of my own, and made-up projects with odd settings.
- The builder's test against the real merge tool: the clean project merged, the other two were refused.
- Breaking the code in 18 places: 10 turned a test red. Six are finding 4. The last two are small: no test has a `PreToolUse` hook in the local settings as a harmless neighbour, and leaving out a changed call of the shared gauge in point 4 is not held either.
- Load: 20,000 files and 200 uncommitted agents took 11 seconds, since git is asked once for each uncommitted page. That is acceptable.

**Not checked**
- A live `/atrio` session.
- Linux and macOS, and the result of the public check for this head.
- The whole of `test_atrio_adopt.py` in one run. My selection was cut off at 110 seconds with no failure up to there. I then ran the merge tests and those for the project's own standard separately, and they were green.