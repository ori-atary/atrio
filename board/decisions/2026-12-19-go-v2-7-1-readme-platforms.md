---
date: 2026-12-19
kind: decision
brief: atrio-20261219-1
---
# The CEO's go on the README's platforms line (R9), for v2.7.1

**The CEO's words** (2026-12-19, 20:06 local, in the CTO's window, after the CTO set out R9 and said "When v2.7.2 signs on
Linux, this line changes again. I recommend a go."): "Go".

**What it covers:** the "Known limitations" platforms line of `README.md`, replaced word for word by R9's proposed
text on `docs/readme-vision-wording-v2-7.md` as it stands at c156da5:

> - **Platforms:** Windows 11 is the only platform with full tests, real use and a signed role cycle. On Linux, an outside review in December 2026 ran the installer and the full suite: 5,626 of 5,650 tests passed; no role has run there yet. macOS is untested.

The figures are the outside review's, as relayed in the CEO's request (`2026-12-19-request-v2-7-1.md`), not
measured here. No other change to `README.md` is covered: the lane that carries it lands only this line, and its
merge head is checked against this text before the merge. When v2.7.2 signs on Linux, the line changes again, under a
new go.

**The merge go:** no branch carries this line yet, so this file records the CEO's words on the text. When the lane's
head carries the line, the CTO writes the merge tool's go (brief, branch, head, `paths: [README.md]`) citing this file,
after checking that head's `README.md` change against the text above.
