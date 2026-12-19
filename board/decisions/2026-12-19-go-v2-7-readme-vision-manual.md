---
date: 2026-12-19
kind: decision
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-docs-text
head: 2436a05d7d18015b1de2143e3eea098f78886e88
paths: README.md, docs/vision.md, docs/manual.md
---
# The CEO's go on README, the vision and the manual, for v2.7

**The CEO's words** (2026-12-19, in the CTO's window, after reading the branch at 6ffa01e and the manual on `main`):
"I read them, everything looks well. Just notice that in Vision you forgot the helpers, which you did add it at the
README. Looks great. Good job."

**What the go covers:** the branch `issue/atrio-20261216-2-docs-text` at 6ffa01e: README R1 to R7 and the vision V1
to V6 from `docs/readme-vision-wording-v2-7.md`, both lifecycle pictures and the context-plan picture; and
`docs/manual.md` as on `main` since 2905e7c. R8 (optional) is not taken: the README's limits already link to the facts
page that carries it.

**The one change the go asks:** the vision names the helpers, as the README does. Its exact lines, added to the
branch and nothing else:
- the sentence before the organisation chart becomes: "ATRIO consists of one human CEO, three persistent leadership
  agents, a helper for each of them, and workers and reviewers instantiated as needed."
- a row after **Reviewer** in the role table: "| **Helper** | Each leadership role's own assistant for research,
  lookups and checks. It writes nothing and reports only to its role. |"

The branch merges with or after the v2.7 tag (its "v2.7" lines are untrue before). Any other change to these paths
needs its own go.

**Later the same day:** the manual's lines M1 and M2, on the CEO's go in `2026-12-19-go-v2-7-gate1bash-skill-and-manual.md`, are on the branch at 2436a05 (on 4b93774; `docs/manual.md` only, the CTO read the word diff), and the head above is moved to it.
