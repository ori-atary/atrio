# ATRIO: working in this repository

This repository holds the ATRIO standard (`skills/atrio/STANDARD.md`) and the harness that runs it. Its own trio
develops it under the same standard. A role reads what its role skill names; any other
session reads the standard's opening and its sections 1 to 4 before acting.

The vision: README.md and docs/vision.md, written by the CEO, say why this organisation exists and what it should feel like. Read them at
session start and weigh work against it. The standard and the skills are the rules. A gap between them goes to the CEO,
never resolved by a role.

- **Machine facts are private:** read `~/.claude/atrio/LOCAL.md` at session start. It holds the interpreter to
  use, the model ids and the launch lines. Its machine rules go into every sub-agent brief.
- **The main checkout is live.** The installer (`install.py`, or `install.ps1`) installs a numbered release of
  `skills/` into `~/.claude/skills`. With `--from-checkout`, or while no release tag exists, it links the checkout's
  own `skills/` instead, and then the main checkout's files run in every project on the machine. Once a tag exists, a
  plain installer run moves such a link to the release: move it only as `docs/releases.md` says ("This machine").
  This repository's role windows run the gauge from the main checkout itself, not through the link, and a run of
  `/compaction-roleopt` here keeps every gauge entry on that path (the profile, "The gauge", says why). Keep it on
  `main`. Build in worktrees (`.worktrees/<slug>`, branch `issue/<slug>`), and land work through review and the merge
  road in `.claude/atrio.json`.
- **The repository is public.** No personal data, no machine paths, no secrets, no other project's internals in any
  tracked file or commit. Third-party ideas come with their notices (`NOTICE`).
- **Commits are written for an outside reader:** what changed and why.
- **Tests:** the command is in the "Tests" paragraph of `.claude/atrio/PROFILE.md`.
