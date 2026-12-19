---
date: 2026-12-19
kind: decision
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-gate1bash
head: a6ef50e6bc378846eaca96ba546e756d20ba8f83
paths: skills/compaction-roleopt/SKILL.md
---
# The CEO's go on Gate1Bash's setup text, and on the manual's lines M1 and M2

**The CEO's words** (2026-12-19, in the CTO's window, after the CTO set out the three items): "Go".

**1. `skills/compaction-roleopt/SKILL.md` on Lane Gate1Bash, bound to the head above** (`/cto/85`), these lines only:
- line 46: "Add seven hook entries" becomes "Add eight hook entries";
- line 57 ends "(gate 5, the big read);" in place of "(gate 5, the big read). These two tools only, never `*`.";
- a new line 58: "- `PreToolUse`, matcher `Bash|PowerShell`, mode `pre-tool` (gate 1, a commit made in a shell). These
  tools only, never `*`.";
- line 107: "it lists the seven entries" becomes "it lists the eight entries".

**2. `docs/manual.md`, part 8,** as M1 and M2 on `docs/readme-vision-wording-v2-7.md` (cfd4f62):
- M1, lines 215 to 216: "(a message it sent, a sub-agent it started or a file it wrote)" becomes "(a message it sent,
  a sub-agent it started, a file it wrote or a commit it made in a shell)";
- M2, line 214: "The gauge's gates hold the steps, each one once." becomes "The gauge's gates hold the steps."

The two manual lines go on the branch `issue/atrio-20261216-2-docs-text`, which merges with or after the tag and so
after Gate1Bash; the CTO binds them to that branch's new head in
`2026-12-19-go-v2-7-readme-vision-manual.md`. Any other change to these paths needs its own go.
