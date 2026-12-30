---
brief: T-18
branch: issue/T-18
head: 583dbefa23bbbba12b7c5decff7925a7b0d80a34
round: 2
stage: 2
verdict: FAIL
must_fix: [1, 2]
ceo_only: []
reader: a5d864e9ecea118bc
---

I am still the first reader; `round: 2` stands for my second look, as asked.

**In short.** All my findings that belong to this task are mended at the root. Two small things are left: a CTO decision that came after this commit, and one sentence that the change makes untrue. Both are a matter of a few lines.

**My earlier findings**

| | State |
|---|---|
| 1. The CEO's own change of the rules | Mended. Step 1 asks first what the CEO came for and leads to the new section 8, with or without `roles.json`. A test holds it. |
| 2. Three untrue docs sentences | Mended, and the other rows changed in `docs/architecture.md` are right. |
| 3. Three refusals without a test | Mended. I took each out again, and each time its own new test turned red. |
| 4. Broken off after arming | Mended: the check, then on at step 9, with the list and the push shown for a yes. |
| 5. No models in an older profile | Mended: "where it names none, ask". |
| 6. The second file on a plugin install | Mended. |
| 7. The meeting and a `BOARD.md` at the root | Not this task's, still for the CTO's list. |
| 8. The 34,000 in `/compaction-roleopt` | Mended: a wrong number turns the test red. |

**Must fix**

1. **A newer release takes away the CEO's change to a project's copied standard, and the text does not say so.** The CTO decided this in the ticket on 2026-12-27 at 22:13, after this commit.
   - *Where:* `skills/atrio/SKILL.md`, sections 6 and 8. Section 8 names the standard first among what may change, and then warns only of `roles --replace`.
   - *Tried:* in a made-up project I added a line to `.claude/atrio/STANDARD.md`. `roles --replace` left it there. `copy --replace`, which is step 1 of section 6, removed it, and its output says only `copied`.
   - *Mend, as decided:* one sentence in section 8 that `copy --replace` puts the release's standard back. In section 6, the page before the yes names each such line that would go. Add both to the test of the road.
   - The check says FAIL on such a standard from then on. The CTO allows that, so it is no finding.

2. **`plugins/claude-code/README.md` says too little about `.gitignore`.** It lists "one ignore rule in `.gitignore` for the roles' seat files", under "Nothing here is hidden".
   - *What is so:* since this change, section 4, step 1 also adds `.claude/settings.local.json` there when git does not ignore it yet. The old text did not.
   - *Mend:* name both rules in that line.

**Should fix**

3. **Section 8 limits the allowed text to files under `.claude/`, and that is too narrow.** `check_invisible_text` in `tools/merge.py` also checks every CEO-gated file and every instruction file. In this repository the standard is `skills/atrio/STANDARD.md`, outside `.claude/`, and `CLAUDE.md` is checked in every project. One long dash in either stops every later merge. *Mend:* "under `.claude/`, in a file of the CEO's and in an instruction file". *Read in the code, not run.*

**The changes that did not come from me**
- The allowed signs in the text equal the merge tool's default, and a test holds that each is named.
- The narrowed exception in the made-up project's test is stricter than before.
- The head of `atrio_adopt.py` and the sentence in `/compaction-roleopt` read right.
- All changed files are in the wider `area`, none is under `not`. No further old test was taken out or weakened.

**Key results.** Unchanged: 1 is true as far as the programs go, and the boot is for the live run. 2 is true, now for a plugin install too.

**Runs at this head**
- `skills/atrio`, with the plugin build, docs and skill-copy tests: 399 passed, 1 skipped. This was run anew after the interruption.
- Seven breaks in the mended places: seven red.

**Not checked:** a live session, arming by my own hand, a commit or merge in a made-up project, `tools/plugin_check.py`, Linux and macOS, the whole suite.

**Your question:** No. I read the ticket once, at the start, and that part was not in it yet; before I answered I had seen only the line in T-41 that the old audit went there.