---
brief: atrio-20261222-6
branch: issue/duet-43-harness-map
head: 9e7eb21ec2d9f46a6cb835314e7d36e5ddbfd448
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
---
# Review: issue/duet-43-harness-map at 9e7eb21e (pull request 14 as a document, item 43)

A delta review by a fresh Opus 5.6 agent, high effort, about 57k tokens of context, no compaction. The review it follows:
`board/reviews/duet-item-43-harness-map-fbc33afb.md`.

**What this change does.** It corrects one dated page, `docs/proposals/harness-capability-map.md`: a "Ruled on since" note, a
narrower Grok Build risk, one unsupported clause gone, unsourced claims marked, the invariants explained, and how v2.8's
guard differs. No rule and no code changes.

**Stage 1: pass.** What the last review and `atrio-20261222-6/cto/28` (3) asked, and nothing more. **Contract:** none given.

**Earlier findings:** Should 1, 3, 4 and Nices 1 to 3 are closed; Should 5 is closed by marking the claims, not by sourcing
them; Should 2 (`docs/INDEX.md`) is the Architect's. Each statement of the note agrees with the consult.
**Must fix:** none. **Should fix:** none.
**Nice to have,** none worth a round: lines 37, 132, 178, "a window that no seat file names" is more exact than "that holds no
seat"; line 232 does not say that the draft lacks the consult's bullet; lines 15-16 no longer fit line 150.

**Checked:** a trial merge into `main`, no conflict; no machine path, personal data or secret in the page or its six commit
messages; no `AGENTS.md` file; the guard's difference between `7cbc0f0` and `v2.8` by reading.
**Assumed:** the `v2.8` tag is the release the page means.
**Not checked:** the makers' pages, so the claims about Codex and Grok Build rest on the page's own reading; the guard table,
not run again; no test was run; the wording of the AGENTS.md draft, which waits for the CEO.
