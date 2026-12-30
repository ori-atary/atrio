---
brief: T-18
branch: issue/T-18
head: 583dbefa23bbbba12b7c5decff7925a7b0d80a34
round: 3
stage: 2
verdict: FAIL
must_fix: [11]
ceo_only: []
reader: ac0af5e99feaff462
---

All ten findings of my first answer are mended at their root or settled by the ticket, but the new section 8 leads into a dead end for one of the five kinds of file it names. That is the only thing between this head and a pass.

## Must fix

11. **Section 8 cannot change a project's copy of the standard.**
    - Where: `skills/atrio/SKILL.md`, section 8. It names "the standard" among the files that change in this window, "in any project that has roles". Step 2 writes first and then asks the setup check for exit 0.
    - Tried: in the armed made-up project I added one line to `.claude/atrio/STANDARD.md`. The check exits 1 with "the project's own copy of the standard: present (differs from its record)", and `drift` says FAIL too.
    - What goes wrong: the change stays written and uncommitted in the main checkout that the roles read, and the page names no way on or back. The next `copy --replace` would also overwrite it.
    - In this repository the road works: it has no such record, and its check exits 0 in the main checkout today.
    - Smallest mend: one clause in section 8 saying that a project's copy `.claude/atrio/STANDARD.md` equals its record and comes with a release (section 6). In step 2, on a `FAIL` the change is taken back before the report.
    - The root is older than this task: the standard's section 9 says the CEO changes it, and the record of the copy refuses that in a project. Which of the two holds is the CTO's to settle; a dated line in the ticket could leave it open.

## My earlier findings

1. **The record and the profile's signs:** gone. Section 4 step 6, the record and section 8 say it, and a test holds the four signs against the merge tool's own list.
2. **The CEO's road for changing the rules:** there, as the ticket's part decides it: step 1 asks first, section 8 does it. It brought finding 11.
3. **The three refusals:** gone. I took each out again at this head, and each time its new test turned red.
4. **The two untrue sentences:** gone. The page names both files outside the project; the list in `docs/adopting.md` begins "On `main`:".
5. **Pages outside `area`:** `docs/architecture.md` and `plugins/claude-code/README.md` are mended and true as far as I checked. `docs/adopting-existing-roles.md` is T-41's by the ticket, so it is no finding.
6. **The meeting and a root front page:** on the list of finds, item 222.
7. to 10. **The four small ones:** gone. The condition is back in `/compaction-roleopt`, the head of `atrio_adopt.py` reads right, the exception is narrowed to the profile, and "where it names none, ask" is in.

## What the commit holds beyond my findings

- **A setup that broke off after arming:** true as written. On the armed project `roles` and `arm` both stop on a second run, the check exits 0, and `copy` and `board` say `unchanged` and `kept`.
- **`docs/atrio-check.md` and three rows in `docs/architecture.md`:** true. No role template and none of this repository's role pages calls the setup check.
- **The harness gap held against the gauge again:** an old assertion restored, nothing loosened.
- **No old test** was changed, taken out or switched off in this commit.

## Tests and key results

- In a copy of this head, `skills/atrio` and the tests that read the changed pages give 710 passed, 1 skipped. The run ended by itself.
- The key results stand as in my first answer: the first needs the live setup, the second is true in the plain made-up project.

## Not checked

- Anything live.
- A commit, a push or a merge in a made-up project.
- The tests in `tools/rename` and `tools/test_release_payload_words.py`; I did not run them at this head. At the first head twelve failed and nine errored in my copy, which I put down to the copy not being a git checkout, unconfirmed.
- Linux and macOS.

**The question:** no. The ticket I read had no part "Decided by the CTO, 2026-12-27" (it reached `main` after my reading began), and I wrote must-fix 2 without it.