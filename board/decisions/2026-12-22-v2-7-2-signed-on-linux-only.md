---
date: 2026-12-22
kind: decision
brief: atrio-20261219-1
---
# v2.7.2 ships signed on Linux only, then 2.8

**The CEO's words** (2026-12-22, about 06:58 local, in the CTO's window): "ship v2.7.2 signed on linux only, then 2.8"

**What he was answering.** The CTO set out two ways (`atrio-20261219-1/cto/22`): A, ship v2.7.2 signed on Linux only and say openly that Windows is not
signed; B, mend gate 1 first and sign both systems again, about 36M / 53M tokens more, with 2.8 waiting. The CTO recommended A.

**What it decides.** A. The mend (item 158) goes into the next release that is signed, with item 155's texts, before any launch to outside users.
2.8 comes right after v2.7.2's tag, and says the same about Windows.

**What it is not read as.** A go on an exact text or on the tag. The platform words in `README.md` and `docs/vision.md`, 2.8's gated wording at
`eff3746`, and the release note with the commit to be tagged are asked for by name.
