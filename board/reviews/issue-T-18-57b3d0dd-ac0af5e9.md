---
brief: T-18
branch: issue/T-18
head: 57b3d0dd4a47380db30e8383a784c0c582644367
round: 4
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ac0af5e99feaff462
---

Must-fix 11 is mended at its root, and the whole change at this head passes with one small should-fix. The commit changes three files, all in `area`: `skills/atrio/SKILL.md`, `plugins/claude-code/README.md` and `skills/atrio/test_atrio_charter.py`.

## Must-fix 11: gone

The ticket's decision of 27 December, 22:13, settles what I left open: a CEO's change to the copied standard stays, and the check may say FAIL on it. Section 8 now says so, and the window can follow it to the end. I tried each step in the armed made-up project:

- **Before the change:** the check exits 0.
- **After one added line in `.claude/atrio/STANDARD.md`:** exactly one `FAIL` line, "the project's own copy of the standard: present (differs from its record)". That is the line section 8 lets stand.
- **"Stops no merge":** true by reading. Nothing in the merge tool, the private-text search, the guard, the tickets' program or the review recorder calls the check or reads the standard's record. I ran no merge.
- **Section 6, a newer release:** `drift` says `FAIL` on the changed standard, as the text says. `copy` without `--replace` stops and names it. `copy --replace` puts the release's standard back byte for byte, and the check exits 0 again.
- **Any other `FAIL`:** the change is put back before the report, so nothing stays written and uncommitted. This is an instruction and no program holds it.

## The rest of the commit

- **The allowed text for the CEO's files and the instruction files:** true against the merge tool, which checks governing files, the CEO's files and instruction files (should-fix 12 is about the part it leaves out).
- **The plugin's page, two ignore rules:** true. The board step adds the seat rule, and section 4 step 1 adds the one for the local settings where git does not ignore them yet.
- **The new tests:** each turns red when its rule goes. I took nine things out one by one:
  - the one `FAIL` line that may stand;
  - the taking back on any other `FAIL`;
  - "Nothing stays written and uncommitted";
  - the `ceo_gated` place;
  - the instruction file;
  - `copy --replace` in step 1;
  - section 6's page of lines that would go;
  - the check's own name for the line, in `atrio_check.py`;
  - the second ignore rule on the plugin's page.
- **No old test** was changed, taken out or switched off.
- **Tests:** the text tests and those that read the two pages give 86 passed, 1 skipped in a copy of this head. No whole run, as asked.

## Should fix

12. **The allowed-text sentence leaves out governing files outside `.claude/`.** `skills/atrio/SKILL.md`, section 8 step 2, names three places; the merge tool also checks `.mcp.json`, `.worktreeinclude` and `.gitattributes` wherever they lie. A change there with another sign would stop every merge, as in the first finding. Mend: add the three names, or say "a governing file".

## Not checked

- Anything live.
- A commit, a push or a merge in a made-up project.
- How a window finds the CEO's own lines in role and agent pages before the yes in section 6. The text names no command for it; git's history and the records hold them, and I did not walk that with real commits.
- Linux and macOS.

The key results stand as in my first answer: the first needs the live setup, the second is true in the plain made-up project.