---
brief: T-18
branch: issue/T-18
head: 852f6a61e0219f0127caddd305477f5979d54859
round: 5
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: ac0af5e99feaff462
---

Should-fix 12 is gone, the two other points are true, and the whole change at this head passes with two small should-fixes. The commit changes section 8 of `skills/atrio/SKILL.md` and its test in `skills/atrio/test_atrio_charter.py`, nothing else.

## The three changed sentences

- **"Of an agent the hook lines only": true.** In the armed made-up project I gave the worker's page a hook, another model and a line of its own, then ran `roles --replace`. The hook stayed; the model went back and the line was gone.
- **The allowed text in every governing file: true, and should-fix 12 is gone.** The sentence now names what `governing` and `ceo_gated` in the config name, plus the instruction files. That is exactly what the merge tool checks.
- **A file that git ignores: true, and the window can follow it.** `git add` of an ignored path exits 1 with "The following paths are ignored" (tried in scratch). So the record names such a change and it is not committed. "Nothing that git tracks stays written and uncommitted" fits that.

## The test

It turns red when a changed rule goes. I took five things out one by one, and `test_no_change_of_the_ceos_stays_uncommitted_or_is_lost_unread` failed each time:

- the agent's hook lines (back to "nothing");
- `governing`;
- the ignored file named in the record;
- "the other changed files";
- "that git tracks".

At the head itself the text tests give 67 passed, 1 skipped. No old test was changed, taken out or switched off. No whole run, as asked.

## Should fix

13. **Where git ignores the record itself, "Commit the record" cannot be followed.** `skills/atrio/SKILL.md`, section 8 step 3. In a project with roles of its own whose `.claude/` git ignores, `git add` refuses the record too. Mend: "Commit the record, where git does not ignore it, and the other changed files".
14. **Section 6 still says `roles` "renews each agent whole".** Section 8 now says, rightly, that an agent's hook lines stay. Mend: "renews each agent but for its hook lines".

## Not checked

- Anything live.
- A commit, a push or a merge in a made-up project.
- Linux and macOS.

The key results stand as in my first answer: the first needs the live setup, the second is true in the plain made-up project.