---
date: 2026-12-22
kind: decision
brief: atrio-20261219-1
---
# The CEO's go on the v2.7.2 release note, and the tag

**The CEO's words** (2026-12-22, about 10:47 local, in the CTO's window): "Yes to 1,2,3". Point 1 was: "Release v2.7.2? I recommend yes. Its note says
openly that the hand-over cycle is signed on Linux but not on Windows."

**What it covers:** `skills/atrio/RELEASE.md`'s section 2.7.2 as merged at 5d3e75f5b976f9af6566286f313c4c01257e30c9, and the tag `v2.7.2` on that commit.
A tag is never moved.

**Checked by the CTO before asking:** the required check at the merge, 6207 passed and 5 skipped; the public check there (run 51006931805) green, suite
and plugins, on Linux, Windows and macOS; the gauge and STANDARD §8 the same as at the signed 7f109de
(`board/reviews/signing-v2.7.2-linux-20261222.md`); the Architect's docs line, given for `main` at 1cba18c.

**He was told:** Windows is not signed (14 and 13 of 15); a role can end a turn with its notes one step behind; some unusual ways of writing a command
still pass the guard, and that work is not in v2.8 either (`atrio-20261222-6/cto/14`), though this release's note says that it moved there.
