---
brief: T-41
branch: issue/T-41
head: 48a6a461ff2dfe6cceb594add7f49dd37a2c58fb
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: af1c5ac15f9044a07
---

Findings 16 to 19 are gone at their root, and I found nothing new. `own` now names a page's lines by their numbers only, so there is no text left from which it could show or guess anything.

**The four findings**

16. **Values of a header that is not recognised: mended.** I tried ten ways of writing a header, among them a blank or a tab behind the dashes, no end, four dashes and a doubled byte order mark. No value, line, heading or key showed in any of them.
17. **The word `hooks:` taken for a hook or a gauge: mended.** For a role page with the word in its description, `own` gives the line where it stands and nothing more. No page is called a gauge any more.
18. **`drift` quoting a damaged values file: mended.** I put 32 odd values into each of the 11 keys, 352 cases in all. None showed its value.
19. **The reason for `records`: mended.** It names the `issue/` branch too.

**Does it do what the cut says?** Yes, no more and no less.
- **Pages:** each has its path, its length, how git holds it and where `hooks:` stands. On 2.10 come the numbers of the lines that are not ATRIO's text, those under "This project" apart, and how many of ATRIO's lines are missing.
- **The numbers are right.** I changed a role page at random 1,500 times and checked them each time by another way than the program's. None was wrong.
- **Settings hooks** stay as they were decided before.
- **"A hook in ...: arm stops there"** is what the setup check itself says, as the decision allows. It also comes for an agent that only has the word in its description, because `arm` really stops there.

**A limit that follows from the cut.** If Claude Code reads a header that the setup check does not recognise, a hook in it is not under point 3. For a role page, an agent or a command, the line with `hooks:` is still named in the list of pages. This is no finding.

**The CEO's file, `skills/atrio/SKILL.md`, section 1, step 1.** The new sentence is true: `own` gives places and numbers, and the window opens the file there and shows what matters. The sentence on `drift` was only turned round and says the same as before. The CEO should know one thing for the go: a secret on such a line is then seen by the window that opens the file. The CTO decided it so.

**Key results**
1. **The kind in the first lines: true.**
2. **Named with its place, everything that would stop a move, nothing written: true** in its new wording, for all I tried.

**Docs.** `docs/adopting-existing-roles.md` and the head of the program say what the program does now.

**Old tests.** Since `main`, still only the one in `skills/atrio/test_atrio_charter.py` was changed, as the design asks. The tests that went in this step were made in this task, for code that is gone. No file outside the area was changed.

**What I tried**
- The tests of pages, hooks, settings, the six points, nothing written, `drift`, the kinds and the values file, with the charter tests: all green.
- The new code broken in 11 places: a test turned red each time.
- Joining with `main` as it is now: no conflict.

**Not checked**
- A live `/atrio` session.
- Linux and macOS, and the result of the public check for this head.
- Load again: this step adds only a word search in each page.