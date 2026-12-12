---
date: 2026-12-13
kind: direction
---
# The 2027 launch: the goal, the two workstreams, and P1 to P4

**The CEO's briefing** (written 2026-12-12, given in the CTO's window 2026-12-13 about 00:35), quoted in its key
lines:

- "In 2027, ATRIO's goal is publication and real adoption as a new standard for working with agents. Target: 10,000
  GitHub stars on ori-atary/atrio by Dec 31, 2027. [...] The target is something to steer by, not a forecast. Stars
  only matter if people install ATRIO and it works for them. Quality and honesty about limitations come first."
- Two workstreams: "This organisation (ATRIO running on ATRIO) owns everything in this repository [...]. A separate
  launch workstream runs from Claude Duet, with me. It owns: the website atriostandard.com (in its own separate repo,
  hosted on GitHub Pages), the launch and marketing plan, demo scripts and drafts of public posts. Hard boundary: the
  Duet workstream does not touch this repository. [...] Anything it needs from here reaches you through me, as a
  request. Nothing is posted publicly by either side without my explicit decision."
- Decisions of Dec 12: (a) the public statement is always the full three lines: "Agents write the code. You keep the
  decisions. ATRIO gives Claude Code a persistent CTO, Architect and Team Lead, so you lead an engineering org instead
  of babysitting sessions." (b) "The public launch (Show HN, Reddit, X, LinkedIn) waits until ATRIO works on Linux and
  macOS." (c) "ATRIO will be packaged as a Claude Code plugin and submitted to Anthropic's plugin directory. Support
  for other harnesses [...] comes later." (d) "The README stays unchanged for now. It is my personal vision [...]
  That split is a future decision of mine: do not do it now." (e) "The website lives in its own repo on GitHub Pages
  and reads this repo's public docs. It never writes here."
- The asks, in order: P1 cross-platform support (blocks the launch; a support matrix per OS: verified, tests only,
  untested); P2 Claude Code plugin packaging ("the plugin passes `claude plugin validate`, and installing it is one
  command plus the minimum setup. Do not submit [...]. Submitting is mine."); P3 release hygiene (propose tagging v2.3
  and a release rhythm with readable notes); P4 harness portability, design only, later.
- "NOT NOW: rewriting the README, splitting out a vision file, repo description, topics or social preview (I handle
  those settings), and any public posting."
- Hand back: a short status note at each milestone (per-OS status, the plugin validate result, release tags); exact
  facts for public material whenever they change; demo moments; "tell me before renaming or moving files in docs/
  [...] because the website links to them."
- Dates: "By Jan 9, 2027 the Duet side aims to have the website and launch materials ready. The launch date is mine
  to set, after P1 is done."

**On the CTO's first reply** (its five questions and plan), about 00:45: "yes to all, no mac (perhaps proove on a vm),
go ahead".

**What is decided.**
1. **CI on GitHub Actions** with Windows, Ubuntu and macOS runners, running the suite on every change.
2. **The guard allows exactly the TL's `claude plugin validate`,** a governing change for the coming `/atrio` window.
3. **The order:** brief `atrio-20261212-4` (the guard) finishes first; the Architect's consult for P1 and P2 runs
   beside it, read-only; P1's build starts after the guard merges; the first adoption (M2) stays before the public
   launch; the standard's revision text waits behind P1 and P2 and does not block the launch.
4. **A public facts page in `docs/`** (install commands, prerequisites, platforms, limitations) that the website
   quotes; each change is a commit the CTO points the CEO to.
5. **One sign-in later:** live role sessions in WSL need Claude Code signed in there, which only the CEO does; the
   CTO asks when the TL is ready.
6. **macOS without a Mac.** The CEO has no Mac. The CTO's challenge, recorded: a macOS virtual machine on non-Apple
   hardware is outside Apple's licence, so a public claim cannot rest on it. The licensed roads: GitHub Actions' macOS
   runners for the suite (covered by point 1), and a capped headless role session on such a runner, which needs an
   API key as a repository secret: a credential, so the CEO's decision, brought once the suite passes there. Until
   then the support matrix labels macOS honestly.

**Backlog:** the launch milestone and items 48 (P1), 49 (P2, absorbing item 20), 39 (P3), 43 (P4), 50 (CI), 51 (the
facts page).

**Forward line, 2026-12-13 01:25, the CTO:** point 2 said the guard's allowance for the TL's `claude plugin validate`
is "a governing change for the coming `/atrio` window". It is not: the rule lives in the guard's code
(`tools/atrio_guard.py`, `refuse_claude_starts`), so the allowance is a code lane with its own review in the plugin's
brief (item 49). The decision stands; only its road changes.
