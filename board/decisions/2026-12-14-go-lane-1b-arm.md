---
date: 2026-12-14
kind: go
brief: atrio-20261214-1
paths: [skills/atrio/SKILL.md]
branch: issue/atrio-20261214-1-arm
head: a6676387f2ef2873848c63e36de33c4ed59b8907
---
# The CEO's go on lane 1b: /atrio copies and arms the guard in a project

**The CEO's words** (2026-12-14 16:57, in the CTO's window), after the CTO set out the change at its head with the
recommendation "go on both": "sounds good - what now?"

**What the go covers:** only `skills/atrio/SKILL.md` at head `6245c2a2` on `issue/atrio-20261214-1-arm`
(PASS-WITH-MINORS; `board/reviews/issue-atrio-20261214-1-arm-6245c2a2.md`). The change: `/atrio` copies the guard,
its paths, the merge tool and the check into a project's `.claude/atrio/tools/` from a byte-equal copy in
`skills/atrio/tools/`, records their upstream with hashes, and arms only after the check before arming exits 0,
inserting its entries and leaving a project's own hooks byte-equal; all or nothing. Item 28 folded in. The CTO's
scan of the branch: no other project named, no machine path. A new head needs a new go.

**Forward line, 2026-12-14 16:59, the CTO:** the merge tool binds a go to the last commit that touched the gated path, not the
branch head (`docs/merge-tool.md`); its first run refused (exit 2, `atrio-20261214-1/tl/4`). `head:` now names
`a6676387`, where `skills/atrio/SKILL.md` last changed; its blob (617dfbdf) is byte-identical at the reviewed head
`6245c2a2`, which the CEO's word covered. The later commits touch other paths only.
