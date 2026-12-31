---
brief: T-41
branch: issue/T-41
head: 520e49f3c61df08025613f644886806ea46b1c37
round: 1
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: af1c5ac15f9044a07
---

Both sentences are true for what they name. The one in the guide leaves out one case, a small should-fix that can wait. No line of the program changed, and all earlier findings stay mended.

**`skills/atrio/SKILL.md`, section 1, step 1 (the CEO's file): true, and better than before.**
- "Names, places and numbers of lines, never a value and never a line of a page" is what `own` gives. The old wording left out the names.
- "Of a value that may be a secret only where it stands" closes the point I had named for the CEO's go: the window no longer shows such a value to the CEO. It may still read the value itself when it opens the file.
- The other sentences were only wrapped anew. I compared them, and no word of them changed.

**`docs/adopting-existing-roles.md`, point 4: true, with a gap.** A gauge is looked for in the settings files only, and one whose hooks stand in a page is not named under point 4. Both are so in the program.

**Should fix**

20. **The guide sends the reader to a list that does not hold every page.**
    - **Where:** `docs/adopting-existing-roles.md`, point 4: "look at the lines with `hooks:` in the first list".
    - **What goes wrong:** the first list holds role pages, their hand-over pages, agents and commands. A gauge whose hooks stand in another skill, say `.claude/skills/x/SKILL.md`, is not in it. In my last round such a skill appeared only under point 3, as "a hook in .claude/skills/x/SKILL.md: arm stops there".
    - **How bad:** little. The skill is still named, one point higher, and nothing is called clean that is not.
    - **Mend:** "look at the lines with `hooks:` in the first list, and at the skills named under point 3". T-42 changes this page anyway, so it can be done there. It needs no new head now.

**Key results.** Both are true, as at the last head.

**Old tests.** None was changed in this step. No file outside the area was changed.

**What I tried**
- I read both changes against the program and against what I had seen it print at the last head.
- Joining with `main` as it is now: no conflict.

**Not checked**
- I ran no tests for this step, since only wording changed.
- The result of the public check for this head.
- A live `/atrio` session.