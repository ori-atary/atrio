---
date: 2026-12-22
kind: decision
brief: atrio-20261222-6
---
# The outside pull requests in their order, and the rules for Duet from now on

**The CEO's words** (2026-12-22, about 07:25 local, in the CTO's window), in parts: "FIRST: change nothing in your current order. Finish v2.7.2, then 2.8. Nothing below should
interrupt a merge run or the cut." And: "Until v2.7.2 is tagged, it opens no PR and pushes nothing [...] After that, it takes work only when I
pass on a request of yours, one piece at a time. Its own reviews never count as your team's review." He said that the message carries no new go.

**The order he gives:** PR 16 (item 145) before 2.8's tag; PR 14 (item 43) after v2.7.2, as a document; PR 11 (item 87) after v2.7.2's tag; PR 13 (item 17)
after the tag, once Duet has cleared its conflict; atrio-vscode PR 13 (item 146) after item 144, on a fresh review and a green check; atrio-vscode PR 11
stays parked. The heads were read on GitHub that morning and agree.

**For later, after 2.8:** the benchmark's paid runs, with its task set brought to him beside the grant; item 53's sample project; the colleague trial. And one
point to settle: he asked for the exact models of the release, which mix two tiers, while the accepted design says one tier for every arm.

**Kept off this board:** the outside review of v2.7.1 is Duet's. Its three guard gaps are open, so their text is in the installation folder's private area
until they are fixed.
