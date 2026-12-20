---
date: 2026-12-21
kind: go
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-plugin
head: 0ec13ea9e09a485a538b8b1ba9d632237b5a43c4
paths: [skills/atrio/SKILL.md, skills/compaction-roleopt/SKILL.md, .github/workflows/check.yml]
---
# The merge go for the plugin (atrio PR 6)

**The CEO's words:**
- The gos recorded in PR 6's description, confirmed on 2026-12-21 ("all as you recommended",
  `2026-12-21-duet-report-choices.md`), cover `skills/atrio/SKILL.md` at 41636d4, `.github/workflows/check.yml` at
  a787ec9, and the two pinned CI tools: Claude Code 2.1.353 and Codex CLI 0.179.0 via npm.
- For the fix round's change to `skills/compaction-roleopt/SKILL.md` at 0ec13ea, he said "yes" (2026-12-21, 00:45
  local), after the CTO set out the exact before and after text.

**Checked by the CTO:**
- **41636d4** (+16/-5):
  - the skill's folder is read from `${CLAUDE_SKILL_DIR}`;
  - a plugin install's folder is never written into a file;
  - `atrio_adopt.py profile` writes `atrio/LOCAL.md` only when none exists;
  - the standard's stable copy is cited.
  - One note for adopters: the text suggests `py -3.13` on Windows. This machine's guard refuses `py`, so here
    the profile's interpreter is used.
- **a787ec9** (+36/-2):
  - macOS is added to the suite;
  - a `plugins` job runs on three systems and installs the two pinned tools, which are never signed in;
  - the workflow keeps `permissions: contents: read`, `persist-credentials: false` and no secrets.
- **0ec13ea** (+1/-2): a plugin install is named by what it is, "in Claude Code's plugin folder". It is the branch's
  last commit on a gated path.

The merge waits for the round's fresh review and the TL's tests.
