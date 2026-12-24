---
date: 2026-12-24
kind: decision
brief: atrio-20261224-2
---
# CEO-29: yes, SlopCodeBench may use its extra packages

**The CEO's words** (2026-12-24, about 16:51 local, typed in the CTO's window): "Yes on 29"

**What it answers:** the ask CEO-29 of `board/BOARD.md`: about 10 small packages for its scoring (some MB) and 247 for its own runner (about 0.4 GB), from PyPI; and its image, built once more from what Docker keeps, with one tool from PyPI and system packages from Debian.

**What it means:** the ten packages that were fetched before this word may now be used, and the rest of this list may be fetched. Strangers' code is still read before it runs, and the task's box keeps its limits (`atrio-20261224-2/cto/2`).

**What it does not open:** any package beyond this list, a counted run, the trial itself, anything public.
