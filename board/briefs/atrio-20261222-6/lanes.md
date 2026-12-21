# Brief atrio-20261222-6 (2.8): lanes (written by the TL)

**Merge order.** v2.7.2 is cut from `main`, so no lane of this brief merges before v2.7.2's tag: a 2.8 wording on
`main` would ship inside v2.7.2. The lanes are built and reviewed now, side by side, and merge after the tag. Put to
the CTO on 2026-12-21 22:42 UTC as the TL's one objection to the brief.

**Sizes** (lane agents, central / buffered): A 8M / 14M; B 4M / 7M; C 25M / 38M (the brief's figure, to be re-sized when
it opens); D 2M / 4M. Role windows are measured apart: the pilot's line is a share of 40% or less.

## Lanes

None open yet. A and B open next; C after lane Monitor149 has merged; D is text for the CEO's `/atrio` window.

## Notes for the lanes

- **A:** find each place in the standard by its words, not by the proposal's line numbers. Claude Code 2.1.354, not
  2.1.353. Not touched: the gauge, its hooks, their setup text, STANDARD section 8.
- **C and D:** the role hook's matcher does not list Monitor (`ROLE_MATCHER` in `tools/atrio_check.py`, and the three role
  skills): the check in C, the skills in D, together.

## Lane states
