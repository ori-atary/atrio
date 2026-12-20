---
date: 2026-12-21
kind: decision
---
# The CEO's five notes of 2026-12-21

**The CEO's words** (2026-12-21, 00:58 local, a written note to the CTO), in short:
1. "keeping history as is. Please turn off co-author attribution in the roles' Claude Code setup so new commits stop
   carrying it."
2. Duet's PR descriptions end with a "Generated with Claude Code" footer: "The TL can delete it before merging."
3. "The first live Linux run is Wednesday on the Linux test machine. Tell me what you want run."
4. The empty-folder start (charter intake, v2.7) has no recorded live run: "Worth a scripted test on a scratch folder
   before a friend tries it."
5. atrio-vscode draft PR 11 and the old unit test that fails on Linux and macOS are his own, for his local Claude Code,
   outside the CTO's merge order.

**What follows:**
1. **Co-author lines.** History stays as it is. From now on the roles write no co-author line in their commits: the
   CEO's word overrides the harness's default text. The setting that turns it off for good goes into the project's
   `.claude/settings.json`, a governing path, so it waits for the CEO's next `/atrio` window. The CTO brings the
   exact key from the docs.
2. **The PR footer:** the TL deletes it from a PR description before merging.
3. **Wednesday's Linux run:** the CTO answers with what to run (below, in the CTO's message).
4. **The empty-folder start:** backlog item 145. One scripted test of `/atrio` in an empty scratch folder,
   headless and capped, before any outside person tries it.
5. **His own items:** noted, and not in the CTO's order.
