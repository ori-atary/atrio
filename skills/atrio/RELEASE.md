# ATRIO releases

version: 2.3

This file says which ATRIO release this copy of the skills is, and what each release changed for a project that
adopts ATRIO. The first line after the title, `version:`, is the release's number; the release's tag is `v` and that
number. The newest release is first. How a release is made: `docs/releases.md` in the ATRIO repository.

An upgrade is your choice, never automatic. A project runs the release it was set up with until you run `/atrio` in it
again.

## Release 2.3

**What this release is.** The first numbered release. It is the ATRIO standard as it stood when the project took the
name ATRIO, version 2.3 of the standard, in force since 2026-12-12. Until now a project could only follow the
repository's live branch, which changes several times a day; from this release a project follows a number.

**What you get.**
- The standard itself (`skills/atrio/STANDARD.md`): the roles, the briefs and reviews, the guards, and the rule that
  you, the CEO, keep the wheel.
- `/atrio`: the command that sets a project up for ATRIO, or audits one that already works this way.
- The guard and the merge tool, which travel with `/atrio`: it copies them into a project, records which release
  they came from, and arms them only after their check passes.
- `/compaction-roleopt`: the context gauge that lets a role window hand over to itself before its memory runs out.
- The installer, which links every skill folder of the release into your Claude Code skills folder and tells you
  which release it installed.

**What changed for a project.** Nothing in the rules: this release names the standard as it already was. What is
new is only how it reaches you, as a numbered release.

**How to upgrade.**
- On the machine: in your ATRIO clone run `git pull --tags`, then `<python> install.py`. It installs the newest
  release beside the old one and moves the skill links to it. Run `<python> install.py --dry-run` first to read the
  plan. To go back, run `<python> install.py --release v2.3`, naming the older release.
- In a project: run `/atrio` in it. It audits the project against the installed release, lists what differs, and
  changes a governing file only on your word, item by item.
