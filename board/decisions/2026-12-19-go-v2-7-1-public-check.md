---
date: 2026-12-19
kind: go
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-publiccheck
head: 45053d96310febf6b807d43b91ca9d945c5ec2d7
paths: [.github/workflows/check.yml]
---
# The CEO's go on the public check (`.github/`), for v2.7.1

**The CEO's words** (2026-12-19, 23:21 local, in the CTO's window, after the CTO set out what the check is, what it can
do, what it costs and what it gives, and recommended yes): "yes".

**What it covers:** `.github/workflows/check.yml` as at 45053d9, the branch's last commit on a CEO-gated path. The
CTO read the file: the suite on `ubuntu-latest` and `windows-latest`, `permissions: contents: read`, no
secrets, `persist-credentials: false`, on pushes to `main` and `issue/**`, on pull requests and by hand, and a
step that names failed tests as annotations. The later commits to head bcfba04 touch only `conftest.py` and
`tools/test_public_check_conftest.py`, which are not gated. The run at 75e1bb9 was green on both runners, with the
one gate-1 test marked as an expected failure under `atrio-20261219-1/cto/8`. **The merge waits for the public run
at the merge head to be green on both runners,** and for the TL's tests. This go does not cover the README badge,
which needs its own go.
