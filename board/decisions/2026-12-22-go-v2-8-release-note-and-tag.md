---
date: 2026-12-22
kind: decision
brief: atrio-20261222-6
---
# The CEO's go on v2.8: its release note and its tag, at cbc69bdf

**The CEO's words** (2026-12-22, about 14:04 local, in the CTO's window): "Yes tag it", to the question whether v2.8 may be published with its release note, asked from
13:04 on with the recommendation yes.

**What it covers:** the note, `skills/atrio/RELEASE.md`, "Release 2.8", as it stands at the commit; the tag `v2.8` on `cbc69bdf2e2a4f2cc5b4f19c8b9436c4ef83c5ae`; the
release page with that note. No plugin is published with it.

**What he was told:** the merge check passed with 6250 tests; the public check on that very commit is green on Windows, Linux and macOS (run 51041111003, read by
the CTO); the hand-over cycle is as in v2.7.2 and signed on Linux only; two Team Leads at once were not tried live and no gain in speed was measured; a later
audit can undo a second Team Lead's settings; the guard's new wording worked in the benchmark's practice on Haiku 5.5, and two of six setups there armed the
guard late or not at all, which is ranked after the tag.

**The docs line:** `atrio-20261222-6/architect/6`, which covers the guard-test paragraph too.
