---
date: 2026-12-20
kind: go
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-cut271
head: 938e1e0eb5225a63df724b2cc4da89e196e39e0a
paths: [README.md]
---
# The merge go for the README badge on Cut271

**The CEO's words** are recorded in `2026-12-20-go-v2-7-1-readme-badge.md`: "yes", on the badge line.

**Checked by the CTO** (00:48 local): 938e1e0 changes `README.md` alone. It adds the approved line exactly, plus one
blank line. It is the branch's last commit on a CEO-gated path: 7c71cdd after it touches only `docs/facts.md`,
`docs/adopting.md` and `tools/test_docs_release_true.py`. The branch's other files (`skills/atrio/RELEASE.md`
and the docs) are not CEO-gated. This go does not cover the release note, which needs the CEO's go before the tag
(`docs/releases.md` step 3).
