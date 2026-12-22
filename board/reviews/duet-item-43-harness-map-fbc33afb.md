---
brief: atrio-20261222-6
branch: duet/item-43-harness-map
head: fbc33afb942f836c44b8efe9a6134a218e59de3f
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review: pull request 14, the harness capability map (item 43), at fbc33afb

Reviewer: a fresh Opus 5.6 agent, high effort, about 85k tokens of context, no compaction. Class: fast, one document.

**What this change does.** It adds `docs/proposals/harness-capability-map.md`: for each of the five capabilities the
standard needs, what Claude Code, Codex and Grok Build (formerly Cursor) document, what the gaps would mean, which comes
closest, and a draft AGENTS.md. No rule and no code changes.

**Stage 1: pass.** It is what item 43 asks for, in the folder of dated proposals, and readable for an outsider.
**Contract:** none was given for this pull request.

**Must fix:** none.

**Should fix**
1. Lines 3-7, 35-40, 163-166, 182-187, 205-233: the page still asks what `docs/consults/atrio-20261222-3.md` has
   answered, and differs from it on the live Codex run, the guard's mend and the AGENTS.md draft. Add a "Ruled on since"
   note after line 7 that names the consult as the one that wins.
2. `docs/INDEX.md` line 59 has no entry for the page.
3. Lines 28-31, 121-122, 160-161 overstate the risk in Grok Build: in Claude Code too, a window that holds no seat passes,
   by design. What would be lost is the guard on role windows and sub-agents.
4. Line 73: that a failing hook lets the call run when Git Bash is missing or not is not in `docs/harness-facts.md` (lines
   70, 71, 205). Drop the clause, or quote its source.
5. Lines 135, 147, 158-159: three claims about other products carry no source key.

**Nice to have**
1. Lines 128-130: say what I1 to I9 are (STANDARD section 2). 2. Line 129: the ruling also names I1. 3. Line 110: v2.8's
guard differs from the one the table was made on only by also reading `Monitor`.

**Checked:** the guard table by reading the code on `main`; the Claude Code claims against `docs/harness-facts.md`; the
page's counts, names and source keys; privacy of the page and its five commit messages; a trial merge, no conflict.
**Not checked:** no maker's page was opened, so every claim about Codex and Grok Build, those that decide the ranking
included, rests on the page's own reading; the guard table was not run again; no test was run; the wording of the AGENTS.md
draft, which waits for the CEO.

**Open for the CTO:** whether the AGENTS.md draft (lines 214-233) may stand in the page (`atrio-20261222-6/cto/7` (c)).
