---
date: 2026-12-20
kind: decision
brief: atrio-20261219-1
---
# The CEO's go on the README's check badge, for v2.7.1

**The CEO's words** (2026-12-20, 00:27 local, in the CTO's window, after the CTO set out the badge line and recommended
yes): "yes, can you also place that badge ?"

**What it covers:** one line added under the README's title, exactly:

> [![check](https://github.com/ori-atary/atrio/actions/workflows/check.yml/badge.svg)](https://github.com/ori-atary/atrio/actions/workflows/check.yml)

It shows the public check of `2026-12-19-go-v2-7-1-public-check.md`, and nothing that check does not run. No other
README change is covered. The TL places it as a README-only commit on the release-cut branch. When that commit is on its
branch, the CTO writes the merge go (branch, head, `paths: [README.md]`) after checking it against this line.
