---
date: 2026-12-12
kind: decision
---
# The revision's three decisions, and the role guard built now

**The CEO's words** (2026-12-12, about 23:25, in the CTO's window, on the three decisions of the status page refreshed
at 23:22): "go on all, i accept all decisions."

**What is decided,** each as the CTO recommended (the design: `docs/consults/atrio-20261212-2.md`):

1. **The role guard moves into the project's settings file now, ahead of the revision** (consult 1.2 and 5.4; backlog
   item 33). One settings hook judges every call of a main window and finds the window's seat by its session id in
   the seat files. The role skill's own hook stays as a second line. It is built for today's three seats as parts A
   and B of consult section 7 (code, through a TL brief), then switched on by part C (the governing patch) in an
   `/atrio` window the CEO opens, with the lock-out drill first. A seat file that cannot be read refuses with a reason
   naming the file and the way back, and the way back needs no tool call. **Run B5c is approved** as well: it no
   longer decides the design, but it records what is exposed today.
2. **The new standard's shape** (consult 1.1, 1.10, 3.1, 3.5):
   - several TLs come from one TL skill and a name typed after the command (`/<p>-tl <name>`); the seat is found by
     session id; no skill and no config entry per TL;
   - the canon lives beside the standard (`canon/<role>.md`), CEO-gated, at most twelve principles and about 40 lines
     per role, read at boot; a principle is an argument, never an authority.
3. **A merge survives a base that moved only on the board** (consult 1.7, change 2), with the CTO's condition: every
   check that reads a `main_only` path (such as the coming cap check, backlog item 34) runs again on the new base
   before the push. This relaxes the third merge condition of STANDARD §6 for `main_only` paths only; the standard's
   text says so at the revision.

**What follows.** Brief `atrio-20261212-4` (the guard, parts A and B, the part C patch prepared, B5c). The standard's
text, the merge tool's part D and the canons follow as their own briefs, each with its token estimate. Every
CEO-gated or governing merge still needs the CEO's go bound to its head; this record approves the designs, not
the heads.
