---
date: 2026-12-19
kind: waiver
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-guardfix
head: 9a9cd50150597d4f32dd3c1757653dcf9ae6b93b
finding: 1
owner: CEO
reason: the CEO's choice A (2026-12-19-guardfix-merge-and-guardquote.md); Bash's unquoted backslash escapes are fixed by GuardQuote in v2.7.2
---
# Waiver: GuardFix's Must 1 at 9a9cd50

The CEO chose A after GuardFix's third review failure (`2026-12-19-guardfix-merge-and-guardquote.md`, his word "A"):
the branch merges as it stands, because it is strictly better than `main`. Must 1 of the review
`board/reviews/issue-atrio-20261219-1-guardfix-9a9cd501.md` is Bash's unquoted backslash escapes in path words.
One of its forms is already on `main`. It stays open, v2.7.1's release note names it as known and open, and lane
GuardQuote in v2.7.2 fixes it with a real reader of shell quoting.
