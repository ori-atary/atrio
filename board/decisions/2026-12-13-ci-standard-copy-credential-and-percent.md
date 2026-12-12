---
date: 2026-12-13
kind: decision
---
# CI, a per-project copy of the standard, a credential for live runs, and the context line in percent

**The CEO's words** (2026-12-13, about 01:08, in the CTO's window), on the three decisions the CTO carried from
consult `atrio-20261213-1` section 3: "yes to all three, go ahead. regarding the 1m context nodel requirement -
perhaps we should aim for 65% and not 650k to be more generic and fundamental in the approach. the same 55 60 65 of
warning, hand-over and compact-roleopt at 65. but percent wise and not hard coded numbers of tokens"

**What is decided.**
1. **CI:** `.github/**` becomes CEO-gated (added to the config in the coming `/atrio` window); the GitHub actions and
   pytest the workflow uses are new dependencies, each pinned to an exact version or commit.
2. **The standard per project:** with the plugin, `/atrio` copies `STANDARD.md` into each project and records its
   version, as it will the guard; a project moves to a new standard on purpose, in a window the CEO opens. Python 3.13
   stays the floor, and how many first installs it stops is measured.
3. **A credential for live role runs on GitHub's Linux and macOS runners:** yes in principle; set up only after the
   suite passes on all three systems; an API key as a repository secret, with a small budget, used on runs the CEO
   releases.
4. **The context line in percent, not in tokens.** The roles warn at 55 %, hand over at 60 % and compact at 65 % of
   the model's own context window, whatever its size; no fixed token count in the standard, the skills or the public
   facts. The standard already speaks in percent (§8); what is fixed in tokens today is the launch line's
   `--autocompact 650000` and the VS Code setting (machine facts), and the gauge's default capacity of 967,000 tokens
   ("from legacy"). The design question that follows, the Architect's consult `atrio-20261213-2`: how Claude Code takes
   the compaction point (a percent, if it can), how the gauge learns the real window, and the smallest window a role
   can work in, measured from each role's boot cost.

**Backlog:** items 50 and 49 carry points 1 and 2; point 3 is part of item 48; point 4 is item 54.
