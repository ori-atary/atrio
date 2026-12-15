---
brief: atrio-20261214-11
branch: issue/atrio-20261214-11-record
head: c2b022cce15a1bb5dc60c4349b86621479f8df31
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-11-record at c2b022cc

- **Brief:** `atrio-20261214-11`, the record lane (`--record`). Class: standard.
- **Head read:** `c2b022cce15a1bb5dc60c4349b86621479f8df31`, a delta from `a8616035` (FAIL:
  `issue-atrio-20261214-11-record-a8616035.md`) in two commits.
- **Reviewer:** a fresh `atrio-reviewer` on Opus, 2026-12-15.
- **Verdict: PASS-WITH-MINORS.**

## What this change does
It folds:
- the first review's M1, M2 and S1 to S3;
- the drill's F3, F5 and F7;
- lane T's Should-fix 2.
In effect:
- decision quotes are looser;
- records are decoded as strict UTF-8, and a BOM is one fault;
- parts end only at the forms' own labels;
- legacy names are allowed;
- "Not authorised:" may wrap;
- a new placeholder rule, applied to the acceptance block too.
**Stage 1:** pass.

## The items
All nine are fixed. Seventeen mutations of the fixes are each caught; the only untested parts are Should-fix 3.

## Must fix
None.

## Should fix (all folded)
1. **`tools/atrio_check.py:758`, `:821`, `:850`, with `:766`:** an id cut short at a dash passes. Front matter
   `t-20261201` with the title `# Brief t-20261201-1:` in `t-20261201-1.md` holds the form, because `\b` in the title
   pattern accepts a longer id. Lane files and consults are the same.
2. **`:647`:** single-word template placeholders pass (`<fact>`, `<unit>`). **Folded in lane T** (multi-word
   placeholders).
3. **`:647` and `:557`:** three parts of the placeholder rule are untested: the front matter, the heading, and the
   lookbehind.
Also folded, from the second drill (N2): `--caps` does not see a root front page.

## Nice to have
- **`:631`:** `~~~` fences, indented fences and double-backtick spans are not taken out before the placeholder rule.

## Evidence
- **Placeholders:** 90 plants in lane T's filled templates; 81 fail, and the 9 that pass are Should-fix 2. Honest
  prose passes (`<file>`, `a <= b`, links, `<br>`, a fence).
- **Real records:** across 267 records, 65 held at a8616035 and 72 hold now, with none regressed.
- **Other modes:** byte-equal output and exit codes with e4eb1f2.
- **The copy and the text:** the copy is equal, and the source is plain ASCII.

## Tests
- The four named files: `583 passed`.
- With lane T's head overlaid, `test_atrio_templates.py` gives `39 passed, 5 failed`. The five need S's §15 and are
  unrelated to this check.

## Not checked
- The full suite.
- A live run.
- Non-ASCII names in the other modes.
