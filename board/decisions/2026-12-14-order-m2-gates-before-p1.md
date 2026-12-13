---
date: 2026-12-14
kind: direction
---
# The order after brief atrio-20261213-4: milestone M2's gates before P1

**The CEO's words** (2026-12-14, 00:14, in the CTO's window): "yes, do items 24 and 39 after faster merges".

**What the CTO proposed.** After brief `atrio-20261213-4` (faster merges), build the two gates of milestone M2
first: item 24 (the guard and the merge tool delivered to an adopting project) and item 39 (numbered releases). Then
adopt one project through `/atrio` mode A, and only then build P1 (item 48, ATRIO on Linux and macOS).
- **Why:** a real project finds defects that this repository cannot, and fixing them before the cross-platform
  build fixes them once. The public launch waits on both M2 and P1 already
  (`2026-12-13-launch-2027-and-platforms.md`, point 3), so this order does not add to the work.
- **The cost:** P1's build starts later.
- **The other road:** P1 first, which keeps the website workstream's dates safer, with M2's lessons landing after the
  platform work.

**What is decided.** The next briefs, in order: item 24, item 39, then M2 (the first adoption, with items 5 and 40),
then P1 (item 48 with item 50), P2 (item 49), items 54 and 55. Which project is adopted first stays open, for the
CEO to name.

**Supersedes** the order in the CTO's state file of 2026-12-13 (P1 first). It extends
`2026-12-12-order-after-m1.md`, point 3 (item 24 before M2).

**Forward line, 2026-12-14 00:31, the CTO:** the CEO named the first project to adopt: "[the first adopting project] goes first". Milestone
M2 is that project's adoption through `/atrio` mode A, in a window the CEO opens there.
