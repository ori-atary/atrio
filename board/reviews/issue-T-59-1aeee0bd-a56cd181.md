---
brief: T-59
branch: issue/T-59
head: 1aeee0bda42c407b5e10062808370df27601ee3f
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a56cd1817a12a5fc4
began: 2027-01-01T23:08:47Z
ended: 2027-01-01T23:10:53Z
---
**What changed since 2e3cd767:** three things in the intake page, and their tests.
- The sentence at the head of "Hard rules" now speaks of all the project's files and commits, no longer of three places.
- Where nobody can tell whether the project is public, it begins "This project may be public".
- A line in the project file says "not demanded" only where that is known. Else it says that this is an Unknown under "Hard rules".

**My earlier findings**
- **1 and 4, must-fix, of the same kind: still gone.** The sentence still stands there in every case, and now it also covers tickets, designs, notes and commit messages.
- **2, should-fix: gone.**
- **3, should-fix: open,** on the CTO's list (`skills/atrio/SKILL.md`, section 4, step 6).

**New findings:** none. The two pages now say the same of something on offer where nobody said whether it must be used, so neither line reads as a permission.

**Tests:** the three text tests are green at this head (100 passed). With the intake page of 2e3cd767, two turn red, and both are the right ones. Only the wording of these two was changed, and both came in with this same task. The change joins with `main` without a conflict, and no file lies outside `area`.

**Not checked**
- The public check was still queued when I looked.
- How a real session follows the text: that is the live try.
- I read only these two commits. The CTO's lines in the ticket, which I read for the reason of the change, name some of what the second reader found. So on those points my reading is not independent of theirs.