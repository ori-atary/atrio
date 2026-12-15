---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-standard
head: 9d42ddc17009572039b64249e46d1576305be059
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-standard at 9d42ddc1

- **Brief:** `atrio-20261214-11`, lane S (the standard's text, v2.6). Class: standard. `STANDARD.md` is CEO-gated.
- **Head read:** `9d42ddc17009572039b64249e46d1576305be059`, two commits on e4eb1f2.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-15. It read the whole standard.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
- The standard at v2.6, in force since 2026-12-15.
- A new section, §15 "Handoffs": four rules and an eleven-row table.
- The handoff parts in their homes:
  - §3: the CTO's briefs and the consult's answer;
  - §4: steps 1, 2, 4, 5, 7 and 8;
  - §5: the reviewer's brief and two output items;
  - §7: the "hold" kind.
- Brief-building in §4 steps 1 and 2.
- The three habits in §13 rule 3, §8 and §4 step 5.

**Stage 1:** pass. Each part sits in a home its consult names.

## Fidelity
Every passage the consults give as text is word for word, with four departures:
- **The worker's one sentence on the two halves** (:174-175): carries consult -10's decision and nothing more.
- **The eleventh row** (:570): from -11-tl-1 §3, placed as it says.
- **The "The check." label** (:185): kept in front of -12's sentence; only the form differs.
- **"; handoffs, §15" on the first line:** harmless, and the prefix `tools/rehearsal.py` reads still matches.

Where -11-tl-1 overrides -10, it was followed.

## Must fix
None.

## Should fix
1. **`STANDARD.md`:196, "in the lane brief":** the term is defined nowhere. The text now has "a worker's brief" and "the
   lane file"; consult -10 puts the challenge in the lane file. Fix: "in the lane file". **Folded.**
2. **The order of merges:** §15 rule 4 and §4 step 1 describe the templates and `--record`, which are not on main
   yet (§11: no tool described as live before it merges). Fix: S merges after the record lane and together with
   lane T, as the lane state already plans. **Held by the order.**
3. **:526 and :534 against :223-225 and :572:** §14 rule 2's "accepted" row names only the backlog with the cost; §4
   step 8 and §15 put them in the brief's last part too. This is consult text, **for the CTO.**

## Nice to have (consult text, for the CTO)
4. §15 rule 2 (:556): an answer "opens with the answer itself", but §5 Output (:306-311) puts the verdict last.
5. §15 row :567 gives a consult's request as "CTO: a brief". §4 step 1 (:187-195) has no `kind: consult`.
6. Overlaps: §3 Architect (:135-137) and §15 rule 2; the worker's sentence (:174-175), :177 and :207.

## Evidence
- `git diff e4eb1f2 9d42ddc`, and two comparison scripts. Step 1, without the worker's own sentence, equals the
  consult; so does §15, without the new row. Every other quoted sentence is found as written.
- No section is renumbered. Every § reference resolves, and §15 is reachable.
- This repository's role skills do not list §15. They are governing files: the CEO's next `/atrio` window (item 76).
- Docs made untrue: `skills/atrio/RELEASE.md`:14 (lane T), `docs/facts.md`:18 (the Architect), and the README
  badge and line 700 (the CEO's text).

## Tests
- `test_rehearsal`, `test_rename`, `test_install` and `skills/atrio/test_atrio_templates.py`: `424 passed`.
- Full suite: `3009 passed, 3 skipped`.

## Not checked
- Whether lane T's templates and the record lane's forms match these words.
- Anything live.
