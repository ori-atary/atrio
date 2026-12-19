---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs-text
head: 1ce3338ba62de34a81ee78ba90b60f41bd585527
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
<!-- ceo_only held text until 2026-12-19; the merge tool reads only [] or must-fix numbers. Its content stands: README.md
and docs/vision.md need the CEO's go at the branch head; that go is board/decisions/2026-12-19-go-v2-7-readme-vision-manual.md. -->

# Review: issue/atrio-20261216-2-docs-text at 1ce3338b

Lane Docs-Text of v2.7: the text branch, rebased onto main (merge base c520e91). It holds README and vision from the
wording page (CEO-gated), both pictures, `docs/atrio-check.md`, and the fold round (`skills/atrio/LOCAL.example.md`,
code class; the lifecycle picture). A fresh Opus reviewer; the TL recorded it from the reviewer's own result. This
verdict does not stand in for the CEO's go.

## Must fix
None.

## Should fix
1. **`README.md` about lines 133-138:** the context-plan picture's lead-in ("The same plan as one column, read from the
   bottom up...") and its `alt` text are not on the wording page. The picture was the CEO's choice
   (`board/decisions/2026-12-18-named-context-lines.md`, item 3); its place and words are not on the page he reads.
   Name this block in the go request, or add it to the page as an R item. The words are true to STANDARD §8.

## Nice to have
2. `skills/atrio/LOCAL.example.md:61-62`: E3's "match no command" is too strong. A command that types the placeholder
   text itself as its program is refused (impossible as a file name on Windows, possible on Linux). "match no program
   you would run", on the page and in the file together.
3. `docs/vision.md` about lines 133-134: two blank lines left before "## The organisation".
4. Lines past the usual 120-character wrap: `README.md` about :183; `docs/atrio-check.md:184`, `:211`.

## Not checked
The 27 checkout-dependent tests (in `tools/rename/`, `tools/test_merge.py`, `tools/test_atrio_governing.py`,
`tools/test_release_payload_words.py`) on a real checkout of the head (the merge's required check runs them); a
re-render with the pinned Mermaid CLI; the uploaded image near vision line 463; GitHub's rendering.

## Evidence
- R1-R5 match the page word for word; V1, V3, V4 (line 619 kept), V5 and V6 match; V2 keeps the opening and the
  first-request example and replaces parts 1-5 and 7. No percent and no "v2.6" left except "The first tagged release
  was version 2.6". The link to the manual's part 8 resolves.
- `context-lifecycle.mmd` carries the three names and "In the same window"; `context-plan.mmd` runs bottom-up in §8's
  order with 280,000, 330,000, about 366,000 and 400,000; all four svgs carry exactly their source's labels.
- `docs/atrio-check.md`'s two edits are true to `tools/atrio_check.py` (the zone rule after a valid clock; the
  acceptance exemption under `--board` only).
- E1-E3 match the page word for word. The example's forms through `machine_forms`: two forms, no problem;
  `refuse_machine_forms` passes 13 honest commands per shell. `tools/test_atrio_guard_forms.py`: 577 passed.
- The tests that read the changed files, on exports of the head and the base: the same 27 failures in both, all from
  `git ls-files` in an export; none from this branch.
- No machine path, personal data, secret or new dependency.

**Verdict:** PASS-WITH-MINORS, at `1ce3338ba62de34a81ee78ba90b60f41bd585527`.
