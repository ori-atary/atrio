---
brief: atrio-20261219-1
branch: issue/atrio-20261219-1-docsfix
head: 3f00f7e6afa409904f30042a69f50a34fc52cc47
stage: 1
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: issue/atrio-20261219-1-docsfix at 3f00f7e6

One fresh Sonnet reviewer (text lane), given the branch, the head and the brief's findings 3, 6, 15, 17 and R9. It read
the head from an archive export and a detached worktree (removed after).

**Tests:** the lane's set passes at the head (743 in the export; the 2 that need a git repository, 5 of 5 in a detached
worktree).

**R9 (commit 4f1f333, README.md alone):** the new platforms line is byte-identical to the CEO's text; nothing else in
the README changed. The merge go is `board/decisions/2026-12-19-go-v2-7-1-docsfix-readme.md`.

**Holds:** `LOCAL.example.md`'s defaults (1,000,000 window, 400,000 setting) agree with `docs/facts.md`,
`docs/manual.md`, `docs/adopting.md` and the gauge; finding 15's "twelve marks" and the uninstall text agree with the
record and the code; finding 17: no model id in `docs/` outside the consult records, and the scan has a tested negative
case. No personal data, machine path or secret; no governing path but README.md, under the CEO's go.

**Findings**
1. Should-fix: finding 15's README item is not done. `README.md:130` says a window under a setting of 293,000 "cannot
   hold a role"; the gauge warns once and works on (`docs/gauge-failures.md:41`). `docs/manual.md:28` and `:221` say
   the same and are pinned by `tools/test_manual_numbers.py`. TL: the README line is CEO-gated; the CTO takes the
   wording to the CEO, and the README and manual lines follow as one change on that go.
2. Should-fix (minor): `tools/test_docs_release_true.py:15-16` pins exact phrases; a rewording fails it as missing.
   A comment or a looser pattern; `test_the_check_fails_on_another_version` is close to tautological. For the backlog.
3. Nice: the model-id scan covers `docs/` only, not the README.
4. Nice: the scan does not catch prose names such as a tier and a number; the finding is about ids.

Not checked: no live test; the outside review's 5,626 of 5,650 figure.
