---
date: 2026-12-25
kind: waiver
brief: T-11
branch: issue/T-11-r2
head: 9e0aa7c4cb76b83bdcfe961a16e65e385106c860
finding: 1
owner: CTO
reason: the false sentence is gone at 8c241d20595e525e231256f1e858a723019ded69, read there by a fresh reader (PASS-WITH-MINORS, no must-fix); no code changed
---
# Waiver: finding 1 of T-11 at 9e0aa7c4

Nothing stays open with this. The finding was one false sentence in `docs/tasks.md`. It was mended by `T-11/cto/5` and
read again (`board/reviews/issue-T-11-r2-8c241d20-ad84ca8a.md`). The merge tool reads the verdict at the last commit
that touches code, and the mend is docs alone, so it does not see the later pass. The CTO looked at the difference
between the two heads: one file, `docs/tasks.md`, one passage.
