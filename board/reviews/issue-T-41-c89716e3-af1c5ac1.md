---
brief: T-41
branch: issue/T-41
head: c89716e381834ecb6f5c3c500304958f0333c1ff
round: 1
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: af1c5ac15f9044a07
---

Both mends are right, and I found nothing new that is wrong.

**The two changes**
- **Finding 20: mended.** The guide now also points to the pages named under point 3. A skill that is no role page appears there when it holds a hook, so a gauge in such a skill can be found.
- **An attribute's value is no longer shown.** The merge tool's reason quotes what the attribute is set to, and `own` passed that on. This went against the promise "never a value". I had seen that quote in the code in an earlier round and had not reported it. `own` now says only `'CLAUDE.md' has the attribute filter set: ...`. The file, the attribute and the reason are all still there.

**Does the test go red without the change?** Yes. I took the change out in a copy, and both cases failed, `filter` and `working-tree-encoding`.

**What I tried**
- **Values of my own:** a plain value, brackets and a colon inside it, quotes, a letter outside ASCII, and both attributes on one file in a subfolder. No part of a value showed.
- **Neighbours:** an attribute that is taken away (`-filter`, `!filter`) and one of another kind (`text`) are not named, as it should be.
- **A folder named like the tool's own sentence:** the file's path is then cut short, but no value shows. Nobody has such a name, so this is no finding.
- **Tests:** those of the attributes, of what stands in the way, and of no value and no word shown: all green.
- **Joining with `main` as it is now:** no conflict.

**Key results.** Both are true, as at the last head. This mend makes the second one hold for the merge tool's reasons on attributes too.

**The CEO's file, `skills/atrio/SKILL.md`,** did not change in this step.

**Old tests.** None was changed in this step; one new test came in. No file outside the area was changed.

**Not checked**
- The other tests again, since nothing else in the program changed.
- The result of the public check for this head.
- A live `/atrio` session.