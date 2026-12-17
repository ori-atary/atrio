---
date: 2026-12-17
kind: direction
---
# The merge tool's allowed text gains five visible characters (option B)

**The CEO's words** (2026-12-17, about 07:14 local, in the CTO's window), on the CTO's side-by-side page (the CTO's view A, the
Architect's view B, `atrio-20261215-1/architect/2`), with the CTO's recommendation revised to B: "im not sure on the
consequences and why its such a big thing. i guess we should go with the architect. what do you say ?" The CTO
answered: B.

**Why it came up** (`atrio-20261215-1/tl/2`, G2's lane file): since aa5c495 classed `README.md` and `docs/vision.md`
CEO-gated, the merge tool reads them on every merge, and they hold characters outside `allowed_text`. So every merge
is refused.

**The decision:** add exactly U+00B7 (middle dot, `README.md`) and U+2500, U+2502, U+2514 and U+251C (box drawing,
`docs/vision.md`'s file tree) to `allowed_text.chars` in `.claude/atrio.json`. All five show in a terminal and in
`git diff`, so the rule's purpose (no text the CEO cannot see) holds. The CEO's files are not changed.

**The road:** `.claude/atrio.json` is governing, so the change is made in an `/atrio` window the CEO opens. That is a
one-setting window, not the full re-run of `/atrio` that waits for brief `atrio-20261216-2`.
