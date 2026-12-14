---
brief: atrio-20261214-2
branch: issue/atrio-20261214-2-skilllist
head: 93e4912b4fb8ea357bc7f71412d03c35c06ab9dc
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261214-2-skilllist at 93e4912b

- **Brief:** `atrio-20261214-2`, a fast follow-up. Lane 3's merge failed because
  `test_skills_of_lists_every_folder_with_a_skill_md` pinned a fixed skill list.
- **Head read:** `93e4912b4fb8ea357bc7f71412d03c35c06ab9dc`, one commit on acdffa6. `tools/test_install.py` only,
  +3/-1.
- **Reviewer:** a fresh `atrio-reviewer` on Opus (the worker is Sonnet), 2026-12-14.
- **Verdict: PASS.** No findings.

## Checked
- **The fix:** the expected names are derived from the fixture's folders that hold a `SKILL.md`. `atrio` must come
  first, `extra-skill` must be present and `not-a-skill` absent.
- **Five mutations of `skills_of`,** run with `skills/roadmap-page/` added: any folder counted, `extra-skill`
  dropped, `roadmap-page` dropped, the last name dropped, and `atrio` placed last. Each fails the test.
- **Nothing the old test caught in `skills_of` is lost.** The `compaction-roleopt` folder is still named by the
  next test.
- **With lane 3's `roadmap-page` added:** `95 passed`. The old test there gives `1 failed`.
- **Out of scope** for the backlog, if wanted: neither version catches a duplicate `atrio` or out-of-order names.

## Tests
- `tools/test_install.py`: `95 passed`.
