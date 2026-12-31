---
brief: T-49
branch: issue/T-49
head: e4e5e0fb3721b4032534b9ecdbb60c6998fa718c
round: 2
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a91a95bece3194160
---

**What it does.** `merge.py` and `premerge.py` now set `sys.dont_write_bytecode` before their first import of a neighbour, in both copies, and a new test starts each of the eleven delivered programs from a copy of its own and finds nothing left behind.

It should be there: it serves the ticket's objective and nothing more. The five changed files are all in the ticket's `area`, none under `not`, and no old test is changed, removed or switched off (16 lines added, none taken away).

All runs below were on Windows, 2026-12-31, 09:09 to 09:17 local, in my own copy of the head.

**Key result 1: true.**
- **Four ways of starting:** each program without arguments, with `--help`, and both again under `-I` — 44 starts, no `__pycache__` in any.
- **A made-up project** (bare remote, main checkout, the eleven committed under `.claude/atrio/tools/`), run from the project's own copy: a docs-only merge, a refused merge, a code merge with a verdict, `premerge.py private`, `record_review.py` and `atrio_check.py`. No compiled folder anywhere, and `git status` in the main checkout was empty after each.
- **The same project without the two lines:** the folder appeared at the first merge, the next `git add -A` committed it, and the following merge was refused. The compiled files hold the machine's path with the user's name.
- **Counted another way,** by reading each program's imports: eight of the eleven import a neighbour and each sets the line before it (`merge.py` 52 before 54, `premerge.py` 22 before 24). `atrio_paths.py`, `atrio_spend.py` and `atrio_meeting.py` import none.

**Key result 2: true for the eleven; "one that is added later" holds only in part (finding 1).**
- With both lines taken away the new test gives 2 failed (`merge.py`, `premerge.py`) and 9 passed; with them, 11 passed.
- Taking the line out of one program at a time, for each of the eight, a start without arguments left the folder for exactly that program. So the test holds every existing line.

**Definition of done.**
- **Both copies the same:** true; `tools/test_skill_copy.py` whole gave 26 passed in 2.8 s.
- **Tests green:** GitHub's public check for this head finished green, 15 of 15 jobs, on Linux, Windows and macOS (07:20 UTC).
- **Docs true:** the line in `docs/notes/project-copy.md` on this rule stays true.

**Finding 1 (should fix).** `test_a_program_of_the_copy_leaves_no_compiled_file` in `tools/test_skill_copy.py` starts each program without arguments, so it sees only imports reached before the arguments are read.
- **Tried:** a copy of `atrio_meeting.py`, which has no line today, with `import atrio_paths` placed after `parse_args` in `main`. Without arguments it exits 2 and leaves nothing, so the test would be green. With `open <folder>` it leaves `__pycache__`.
- **Why it will cost later:** imports inside functions are usual here (`atrio_asks.py:712`, five in `atrio_tasks.py`, `merge.py:1876`). `atrio_spend.py` and `atrio_meeting.py` carry no line and are held by this test alone. The ticket's "also one that is added later" and the design's "it holds for a program that joins later" are true only for an import at the top of the file.
- **Smallest mend:** one sentence in the test's docstring that names this limit. The full mend is a second assertion in the same test: a program of `UNIT` that names a neighbour in any import holds the line.

**A line for `docs/trust.md`, section 1 (no finding).** "**A program that travels is started from a bare copy of its own,** and what it leaves there is looked at. *T-49: two programs left compiled files with the machine's path in a project.*"

**The limit of the mend (no finding).** The line works for the program that is started. An interpreter that only imports one of the eleven still writes that program's compiled file. I found no tracked program that imports a project's copy that way.

**Cost.** One merge is one start, and without cached files a start takes up to about 20 ms longer (`merge.py` 167 against 164 ms, `premerge.py` 182 against 162 ms).

**Not checked.**
- The whole suite on this machine; it rests on GitHub's run. I ran only the new test, the copy test file, five tests of `skills/atrio/test_atrio_adopt.py` by name, and my own scripts.
- Linux and macOS by hand.
- A project that already holds such folders in git (out of scope, T-42).
- A live session.
- `merge.py --on-github`.
- The first reader's findings, which I have not read.