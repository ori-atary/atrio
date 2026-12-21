---
date: 2026-12-22
kind: decision
---
# The work starts now; no role's model changes until the CEO's go

**The CEO's words** (2026-12-22, about 00:08 local, in the CTO's window; the parts that decide):

> The usage limit was reset early, so the hold until Wednesday is over. Start the work now, on everything in
> 2026-12-21-focus-after-reset.md, in its order, and wake the TL and the Architect.
>
> I'm considering Opus 5.6 for the CTO, Architect, TL and reviewers, with workers on Sonnet. Only the Architect changes
> tier (Fable to Opus). Bring me a short recommendation before any signing run, and change no role's model until I say
> go

He asks for: a recommendation on the Claude Code version (2.1.353 or 2.1.354) for the signing runs and the benchmark,
"The benchmark should run on the same exact models as the release it tests."; one real design question answered by both
Fable 5.2 and Opus 5.6 and compared, before the Architect moves; an effort level set for each role; and the text for
STANDARD §1 and `docs/vision.md` shown to him first.

**The order he set:** the cleared PRs (atrio 9 and 10, atrio-bench 3, atrio-vscode 12; atrio 11 waits for the v2.7.2 tag,
atrio 12 for GaugeFix); v2.7.2 from its merged plan; the Linux runs; 2.8, then the benchmark and the adoption lanes.
Duet's coming PRs (items 145, 146, 17, 43, 55) each wait for their review. "Grants, gated text and merges that need my
go still do."

**What the CTO found at 00:13 local** (read in the windows' own transcripts and the vendor's docs):
- The CTO, Architect, TL and vscode TL windows already run Opus 5.6 on Claude Code 2.1.354. The bench TL runs Opus 5.5.
- A sub-agent whose definition says `opus` runs on its Opus parent's exact version, and `sonnet` now means Sonnet 5.6.
  So any sub-agent a role on 5.6 starts would run on 5.6 as well.
- No signing run has been made on 2.1.353.

**Until his go:** no signing run, and no worker, reviewer or helper started from a window that runs 5.6, except the two
answers of the comparison he asked for (`board/briefs/atrio-20261222-1.md`).
