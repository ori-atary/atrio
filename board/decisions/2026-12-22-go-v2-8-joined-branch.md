---
date: 2026-12-22
kind: go
brief: atrio-20261222-6
branch: issue/atrio-20261222-6-joined28
head: 1995a3194783cd942f535a96d65098f2614d9ea1
paths: [skills/atrio/STANDARD.md, skills/atrio/SKILL.md, CLAUDE.md, README.md, docs/vision.md, docs/manual.md, .github/workflows/check.yml]
---
# The CEO's go on v2.8's joined branch, at 1995a31

**The CEO's words** (2026-12-22, about 12:26 local, in the CTO's window): "Yes to all three", to three questions asked at 12:16 and again after the last
review, each with the recommendation yes:

1. **One paragraph in `/atrio`:** it tells a new project's roles exactly how to test their guard and what counts as a pass (`atrio-20261222-6/cto/23`). He was
   told why: in the benchmark's rehearsal all three roles took a working guard for a broken one and stopped. He was also told that the cure is not proven yet, and
   that a gap found by its review, no end to the repeated test in rare failures, waits in the backlog (item 166).
2. **The version lines:** README.md and docs/vision.md name v2.8 in place of v2.7, with one sentence each that the hand-over cycle is as in v2.7.2
   (`atrio-20261222-6/cto/16`).
3. **The manual's changes,** all of v2.8's to `docs/manual.md` (`atrio-20261222-6/cto/19`, `/cto/20`): a second Team Lead, opened and closed, with the line that no
   signing run has tested one; each role's effort at launch; what setup may write before his yes; when he hears about spending. This is the go that
   `2026-12-19-go-v2-7-gate1bash-skill-and-manual.md` asks for.

**The rest of the branch's gated text has its own goes:** `2026-12-22-go-v2-8-wording.md`, `2026-12-22-go-v2-8-several-team-leads-wording.md`,
`2026-12-22-go-v2-8-public-check-triggers.md`. Their conditions are met: v2.7.2 is released, a named Team Lead passed its live cycle, and the public check was
seen working on GitHub.

**Checked by the CTO** (12:27 local, by a script): 1995a31 is the last commit on a gated path. STANDARD.md equals c5dc429, CLAUDE.md equals eff3746, README.md
and docs/vision.md equal 099379b; SKILL.md is c5dc429's with the paragraph added; the public check holds the two approved changes, eff3746's version line and
54a574e's triggers, and nothing else. Nothing of the signed mechanism changes. The
review at this head is PASS-WITH-MINORS, no must-fix (`board/reviews/issue-atrio-20261222-6-joined28-1995a319.md`).

**What it does not cover.** The tag and the release note are his own go, asked with the commit to tag and a green public check there.
