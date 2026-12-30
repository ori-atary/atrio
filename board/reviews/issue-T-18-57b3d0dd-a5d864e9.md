---
brief: T-18
branch: issue/T-18
head: 57b3d0dd4a47380db30e8383a784c0c582644367
round: 3
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a5d864e9ecea118bc
---

**In short.** Both must-fixes and the should-fix are mended at the root, as the CTO decided at 22:13. Three small should-fixes are left, none of which stops the merge.

**My findings from the last round**

1. **A newer release takes the CEO's change to the standard away: mended.** Section 8 says that `copy --replace` puts the release's standard back and the change is gone. Section 6 names each such line on the page before the yes, for the role and agent pages too.
2. **The plugin's page on `.gitignore`: mended.** "Up to two" is right, since each rule is added only where it is missing.
3. **Where the allowed text holds: mended** as I had proposed it. My own wording was one kind of file short, see 2 below.

**The rest of the commit: section 8, followed to its end**
- **A changed copy of the standard:** the check's line is the one the text quotes, "the project's own copy of the standard: present (differs from its record)". The window tells the CEO and goes on to the commit, so there is no dead end any more. "Stops no merge" is true: the merge tool never calls the check.
- **Any other `FAIL`:** the lines go back first, then comes the report. That is the right order.
- **This repository:** the setup check exits 0 in the main checkout today, so the road is open here.

**Do the tests hold?** I took out nine things, one at a time, and each turned one of the two new tests red:
- the one `FAIL` that may stand
- the putting back
- "nothing stays uncommitted"
- the CEO's files
- the instruction files
- `copy --replace` in section 8
- the lines named in section 6
- the second ignore rule
- the check's own wording

Without a change, all 25 tests of that file pass. No old test was touched in this commit.

**Should fix**

1. **Section 8, step 3, does not say what happens with a file that git ignores.** "The settings" include `.claude/settings.local.json`; the CEO's window of 2026-12-22 (second record) changed that file beside a tracked one. "Commit the changed files by their paths" cannot be followed for it: `git add` refuses an ignored path and suggests forcing it. *Mend:* "that git does not ignore", as in section 4, step 9, and name the others in the record.
2. **The list of places for the allowed text misses governing files outside `.claude/`,** such as `.mcp.json` and `.gitattributes`. `check_invisible_text` reads every governing file. The comment in the new test, "reads all three", has the same gap. *Mend:* "in a governing file" in place of "under `.claude/`".
3. **"Of an agent nothing" is not quite so.** `renewed` in `atrio_adopt.py` also keeps an agent's hook lines. The error is on the safe side. *Mend:* "of an agent only its hook lines".

**Key results.** As before: 1 is true as far as the programs go, and the boot is for the live run. 2 is true.

**Not checked:** anything live, a commit or merge in a made-up project, the check after a changed standard in an armed project by my own hand (I saw that line in the check before arming), Linux and macOS. The whole run is yours, as you said.