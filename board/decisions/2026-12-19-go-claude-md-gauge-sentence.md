---
date: 2026-12-19
kind: decision
brief: atrio-20261216-2
---
# The CEO's go on CLAUDE.md's gauge sentence, for his /atrio window

**The CEO's words** (2026-12-19, about 01:00 local, in the CTO's window, on the CTO's recommendation of the sentence
in `board/briefs/atrio-20261216-2/atrio-window-plan.md`, section 1.6): "yes go with the recommended sentence".

**What it covers:** one sentence of `CLAUDE.md`'s "The main checkout is live" bullet, written by the CEO's `/atrio`
window of 2026-12-19 with the gates' hooks (`atrio-20261216-2/cto/72`, `/cto/73` point 3):
- was: "a run of `/compaction-roleopt` here keeps those hooks as they are";
- becomes: "a run of `/compaction-roleopt` here keeps every gauge entry on that path".

**Why:** after the window, three gauge entries are new and one has changed, so "as they are" would be untrue. Every
entry, old and new, runs the main checkout's gauge (the plan, 1.1; the profile, "The gauge").

The window commits this sentence directly to `main`, not through the merge tool, so this record stands in place of a
go file bound to a branch head. Any other change to `CLAUDE.md` needs its own go.
