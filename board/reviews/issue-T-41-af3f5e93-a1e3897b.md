---
brief: T-41
branch: issue/T-41
head: af3f5e93b2be342c820f3b5ea43509c2d2bcd958
round: 2
stage: 2
verdict: FAIL
must_fix: [4]
ceo_only: [4]
reader: a1e3897be4fcd3248
---

Findings 1, 2 and 3 are gone at their roots, and the mends broke nothing that I tried. One new must-fix, of the kind the CTO's decision of 2026-12-31 rules on: a page whose header does not end as the program expects has its header shown as text.

**The three findings**
1. **Gone.** I tried five records that cannot vouch for the standard: missing, with conflict marks, a list, without `rules`, and with a number where the fingerprint belongs. In each, `copy --replace` now says that nothing tells whether the project changed its standard, and names two ways out that work: put the record back from git, or `--replace --drop-own`. With the record back, the old sentence comes, `keep` works and `--replace` keeps the standard. The circle is closed.
2. **Gone at the root.** A page's hooks are no longer taken apart. They are one entry with the line where they begin, so no nested key can be read as a command. My input now gives one entry for the page and no word of it.
3. **Gone.** Point 3 is read by the set-up check's own functions, from the places where the check looks. On my input the check passes and `own` names nothing under point 3. The builder's new test holds 22 shapes against the check.

**Against the CTO's decision**
- **Its first point, no value:** true, but for finding 4.
  - My two secret fuzzes from the first reading (about 120 hook commands, odd shapes of settings, 20 forms of a page's header) now show the made-up secret nowhere, not even as a command's first word.
  - With the secret put into `atrio.json`, `roleopt.json`, a settings file, `.mcp.json` and the headers of a role page and an agent on 2.10, the output held names, counts ("1 more", "another value") and line numbers only.
  - I held `own`'s verdict on 194 shapes of `atrio.json` against the merge tool's own: they agree, no value shown, no crash. The two shapes where only `own` speaks are its own "does not list" line.
- **A hook:** file, event, group and hook number, a matcher or type only where made of known words, and whose it is. True.
- **A header:** only the names of the keys that differ, with their line. The text below is shown as before, with its true line number. True.
- **`docs/adopting-existing-roles.md`:** says what the program now does.

**Finding**

4. **Must fix: a header that does not end is shown as the page's text.** `skills/atrio/atrio_adopt.py`, `_headings` and `_difference`, which both find a header's end by `_FRONT`.
   - **Input:** a page under `.claude/` whose header begins with `---` and then has no closing mark, a closing mark that is indented or has four dashes, an opening mark followed by a blank, or a blank line before the opening mark.
   - **What goes wrong, in a project of any kind:** a line of that header that begins with `# ` is printed under "headings:". With `# note <secret>` in an agent's header, the made-up secret stood in the output for all five forms.
   - **What goes wrong on 2.10:** for a page of ATRIO's, each header line that differs is printed whole, as in "here: model: <secret>  (line 3)".
   - **Also:** the hooks of such a header are not listed, so the reader does not learn that something is there.
   - **Why it is a must-fix:** the decision says no value of a page's header, and names the cause: the program guessed. Here it guesses where the header ends.
   - **Smallest mend:** where the first line that is not blank begins with `---` and no header is read, show no heading and no line of that page. Say that its header does not end and that it is to be read there. A test with the made-up secret in each of the five forms, and the closed header as the neighbour.

**Tests.** I took eleven of the new checks out one at a time in a copy, and each turned a test red. They cover:
- the new stop of finding 1;
- the matcher, the type, "another value", the list entries, the header's value and the records' branch being shown;
- the agents' sub-folders and the empty `PreToolUse`;
- the guard's block in a page;
- the config's last checks.

249 tests around `own`, the hooks, `keep`, the merge and the charter are green in my copy on Windows. The tests that went out in these two commits are the branch's own, for the program's name that is no longer shown. Against `main` the one changed old test is still the charter test I named, which the ticket asks for.

**Public.** Nothing personal and no machine path in the two commits or their added lines.

**Not checked.**
- The public check for this head: I could not see its result, and I ran nothing on Linux or macOS.
- The whole suite, and `test_atrio_adopt.py` as a whole file.
- A live `/atrio` window, and any real project.
- `skills/atrio/SKILL.md`, which did not change: I did not read it again.