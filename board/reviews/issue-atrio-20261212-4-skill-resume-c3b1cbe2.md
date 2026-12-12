---
brief: atrio-20261212-4
branch: issue/atrio-20261212-4-skill-resume
head: c3b1cbe20b51e8ea803e259e03863fe138cc4a61
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of lane S at c3b1cbe2, round 3: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: fast, in a high-assurance brief. Three commits on 335df94,
`skills/compaction-roleopt/SKILL.md` only. The new commit is inside `-4/cto/7`.

## Round 2's items at this head
- Should 1 (samples in a scratch folder): folded as worded, but the wording has a gap (new Should 1).
- Nice 3 (the resume fact): folded; it matches `docs/harness-facts.md` row 151.
- Merge order still stands: S merges after B.

## Must fix
None.

## Should fix
1. `SKILL.md:70-72`: lane B's gauge takes the project folder from `CLAUDE_PROJECT_DIR`, else from the sample's
   `"cwd"` (`roleopt_gauge.py:204`, `:425`, `:562`), never from the shell's folder. A sample whose `"cwd"` names the
   project still claims the real seat, and so does one fed with `CLAUDE_PROJECT_DIR` exported. A sample with no
   `"cwd"` records nothing. Fix: "with each sample's `"cwd"` set to that folder, `CLAUDE_PROJECT_DIR` unset and
   `ROLEOPT_STATE_DIR` set to a scratch folder".
2. `SKILL.md:76`: `status` run under the scratch `ROLEOPT_STATE_DIR` reads the scratch state and prints UNHEALTHY,
   exit 1, though the hooks are healthy. Fix: run `status` without those settings, in a role window's own shell.

## Nice to have
3. `SKILL.md:82`: the item before the new line ends with "." and should end with ";".

## Independent evidence (the reviewer's own, lane B's gauge at 36f2557a, in scratch)
Every step 4.2 sample, with `cwd` set to the scratch project, `CLAUDE_PROJECT_DIR` unset and `ROLEOPT_STATE_DIR` in
scratch, gives what the text says. `status` gives a false UNHEALTHY with the real session id (Should 2). Which folder
counts as the project: no `cwd` records nothing; a `cwd` naming a second folder claims that folder's seat;
`CLAUDE_PROJECT_DIR` overrides `cwd` and moves the earlier holder into `replaced`. The real seat files were unchanged
(sha256 and times compared before and after).

**Not checked:** a live compaction or `/resume` through the list form; an interactive `/resume`; the full suite.
