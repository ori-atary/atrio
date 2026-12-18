---
date: 2026-12-18
kind: direction
---
# Two sub-project TLs under the CTO; nothing of them in what ATRIO ships

**The CEO's words** (2026-12-18, about 04:51 local, in the CTO's window):
> be advised - i have created 2 TL entities we will work with in addition to atrio tl. tl in the benchmark project
> repo/folder and a similar in the vscode. both tl i want to be aware to you - as you are the CTO of the entire atrio
> project, and they are a sub-project of atrio. this is a princple that of course not related to anything that is not
> within the atrio project (we must make sure that when one's adoption of atrio to his project, doesnt ask waht about
> the benchmark for example) so this is project specific
> 1. we must make sure that it falls under the right filetree md files here, of project related stuff. and not be in
> any sort of way inferred to any project that will adopt atrio - this is an important and critical gate.
> 2. you (now im talking atrio project related) should be aware that i can open tl window of benchmark with
> "atrio-bench-tl" and "atrio-vscode-tl" and ill expect YOU to hand them messages as the technological orchestrator.

**What it decides:**
- **The ATRIO project has two sub-projects,** each with a TL of its own under this CTO:
  - **the benchmark,** repository `atrio-bench`;
  - **the VS Code extension,** repository `atrio-vscode`.
- **The CTO orchestrates them:**
  - their briefs live on this board (`board/briefs/`), with ids `atrio-<date>-<n>`;
  - the CTO hands them messages, and they report to the CTO.
  - They are not seats of this repository, and they talk to neither this repository's Architect nor its TL.
- **Where they are recorded:** only in this project's own records:
  - this board: the decision, `board/BOARD.md`, the briefs and the backlog;
  - and, through the CEO's `/atrio` window, this repository's profile `.claude/atrio/PROFILE.md`.
  - Never in `skills/**`, which every adopter installs, and never in the templates, the installer or the docs written for adopters.
- **The critical gate:** a test fails the release payload if `skills/**` names either sub-project (backlog item 112, inside v2.7's Lane Records).
