# Brief atrio-20261222-6 (2.8): lanes (written by the TL)

**Merge order.** v2.7.2 is cut from `main`, so no lane of this brief merges before v2.7.2's tag: a 2.8 wording on
`main` would ship inside v2.7.2. The lanes are built and reviewed now, side by side, and merge after the tag. Accepted by
the CTO (`/cto/2`); put to it on 2026-12-21 22:42 UTC as the TL's one objection to the brief.

**Sizes** (lane agents, central / buffered; the TL's estimates, none measured yet):
- A 8M / 14M, its additions included (items 147 and 148, the models, 2.1.354): they are on the same branch, with the same
  worker and review, so they have no figure of their own.
- B 4M / 7M.
- C 25M / 38M is the brief's guess, not a size. The TL sizes C from lane Monitor149's measured spend and the forms to
  close, and writes it here before C opens.
- D 3M / 5M: text only, no build (2M / 4M before `/cto/3` added to it).

Role windows are measured apart: the pilot's line is a share of 40% or less.

## Lanes

- **Lane Words28 (A)**: `issue/atrio-20261222-6-words28`, all of 2.8's gated wording on one branch. CEO-gated: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`, `docs/vision.md`, `.github/workflows/check.yml`, `CLAUDE.md` (`/cto/3`).
- **Lane Templates28 (B)**: `issue/atrio-20261222-6-templates28`, opened from lane A's head when A is built: its tests tie the templates to the standard's new words (convention 14 of `docs/architecture.md`), so they cannot pass without them. No CEO-gated path.

C opens after lane Monitor149 has merged; D is text for the CEO's `/atrio` window.

### Contract: lane Words28
- May touch: `skills/atrio/STANDARD.md`, `skills/atrio/SKILL.md`, `docs/vision.md`, `docs/manual.md`, `.github/workflows/check.yml`, `CLAUDE.md`, and the tests that pin their words; no outside call.
- Requires: `docs/proposals/2-8-tl-independence-and-task-contracts.md` section 5 on `main`; `board/decisions/2026-12-22-go-models-5-6.md` on `main`; ruling 5 of `docs/consults/atrio-20261222-3.md` readable.
- Ensures:
  1. Every STANDARD block of the proposal's section 5 is in place word for word, found by its words, and each place where the current text differs from what the proposal quotes is listed in the report (DoD A).
  2. STANDARD section 1's Architect row reads "strong, at high effort (Opus)", and its rule reads "Every sub-agent definition names its `model:` and its `effort:`. A role window's model and effort are in the installation profile."; `docs/vision.md`'s table and `docs/manual.md` agree (DoD A, the models decision).
  3. `skills/atrio/SKILL.md`: the setup's commits are pushed where a remote exists, and the push is named on the one page the CEO says yes to (item 147); the `ATRIO_PY` variable is written first, before the study, as ruling 5's "now" step says, and the restart text otherwise stands (item 148).
  4. `.github/workflows/check.yml` installs 2.1.354 where it installed 2.1.353, and nothing else in it changes (DoD A).
  5. No byte of STANDARD section 8, the gauge, its hooks or `skills/compaction-roleopt/` changes: `git diff` shows none (the brief's hard line).
  6. The tests that read the changed files pass.
  7. Each gated file has its own commit, so the CEO's page can show each change alone.
  8. STANDARD section 11's rule "A role skill is small" ends with this sentence, and nothing else in section 11 changes:
     "It may state, in one line each and with their section, the rules that nothing else holds, at most 12." (`/cto/3`)
  9. `CLAUDE.md`: "Read the standard's §0 to §2 before acting." becomes "A role reads what its role skill names; any other
     session reads the standard's §0 to §2 before acting.", and nothing else in it changes. (`/cto/3`)
- Invariants: all.

## Notes for the lanes

- **A:** find each place in the standard by its words, not by the proposal's line numbers. Claude Code 2.1.354, not
  2.1.353. Not touched: the gauge, its hooks, their setup text, STANDARD section 8.
- **D also carries (`/cto/3`):** in the three role skills, part 1's text of `docs/consults/atrio-20261222-7.md`, checked against
  2.8's final wording, with its condition for a window whose guard or gauge does not run; cut 7's backlog wording in the
  CTO's; the state file's cap of 10,000 characters in the three `-oldtonew` skills only. Each role skill stays under 13,000
  characters. The pilot's report states the drop in the first request from the settings window (`atrio-20261222-8`), if it
  was applied, and takes it out of the comparison.
- **C and D:** the role hook's matcher does not list Monitor (`ROLE_MATCHER` in `tools/atrio_check.py`, and the three role
  skills): the check in C, the skills in D, together.

## Lane states

- 2026-12-21 23:01 UTC Lane Words28: ensures 8 and 9 added (`/cto/3`), before its review. The first worker built ensures 1 to 7 (six commits, tests running, about 162k of context); a fresh narrow Sonnet worker adds these two.
- 2026-12-21 22:44 UTC Lane Words28: opened from main; a Sonnet 5.6 worker, then one Opus 5.6 review, the Architect's reading, then the CEO's page through the CTO. Merges after v2.7.2's tag.
