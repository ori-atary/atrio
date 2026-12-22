---
date: 2026-12-22
kind: decision
brief: atrio-20261219-1
---
# The CEO's yes to v2.7.2's platform words in README.md and docs/vision.md

**The CEO's answer** (2026-12-22, about 07:00 local, in the CTO's window, to a question with two choices): asked "v2.7.2: may the README and the vision page
say that this release is signed on Linux only, and that both Windows signing runs failed and why? This is the wording I showed you, plus the link
to the signing record.", he chose "Yes, as written". The other choice was "Change something".

**The texts, word for word.**

`README.md`, "Known limitations", the whole "Platforms" bullet:

> - **Platforms:** Windows 11 is the only platform with real use, and v2.7's role cycle was signed there. v2.7.2 changes that cycle and is signed on Linux only ([signature record](https://github.com/ori-atary/atrio/blob/main/board/reviews/signing-v2.7.2-linux-20261222.md)): one headless role session, in Ubuntu under WSL. Both of its signing runs on Windows 11 failed: in one, the test's own task filled the context twice where the check expects once; in the other, a turn ended with the role's state file one decision behind, a known limit that the next signed release is planned to fix. On Linux and macOS the test suite passes in the public check, but no interactive role window has run on either.

`docs/vision.md`, "Installation and platform support", the whole first paragraph:

> The installer runs on Windows and on Linux. Windows 11 is the only platform with real use, and the hand-over cycle of version 2.7 was signed there. Version 2.7.2 changes that cycle and is signed on Linux only, by one headless role session in Ubuntu under WSL. Both of its signing runs on Windows 11 failed: in one, the test's own task filled the context twice where the check expects once; in the other, a turn ended with the role's state file one decision behind. On Linux and macOS the test suite passes in the public check, but no interactive role window has run on either.

**What the CTO still does.** The merge go, with its branch, head and paths, is written once the cut carries these texts and the CTO has compared them with the
ones above. The public check must be green on Linux and macOS at the commit to be tagged, or the last sentence is not true. The tag
and the release note are asked for separately.
