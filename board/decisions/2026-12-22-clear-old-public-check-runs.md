---
date: 2026-12-22
kind: decision
brief: atrio-20261219-1
---
# The old waiting public check runs may be cancelled; redundant runs are not kept

**The CEO's words** (2026-12-22, about 07:24 local, in the CTO's window, to the question "May we cancel the 77 old public check runs?"): "And yes, you can cancel the public
check for minors, or for patches. I think that for the minor, for the 2.8, we will want it, wouldn't we? Or you say they are redundant. If there's anything
redundant, let's just not do it. There's no reason to keep it just to make it look like we have a lot of tests."

**What it allows now.** The waiting runs of replaced commits are cancelled, as `atrio-20261219-1/cto/24` lists them: never `7f109de`, never a current head, never a
running one. The GitHub sign-in on this machine is used for it.

**How the CTO reads the rest.** Redundant runs stop: a push of board files, and an older run of a branch that has a newer one, prove nothing (item 154). The run at
a release's own commit is not redundant, for a patch or for 2.8: it is the only run on a clean Linux, Windows and macOS, and v2.7.2's README text rests
on it. So each release keeps one green public check. The change to `check.yml` is shown to him as exact text before it merges, since that file is his.
