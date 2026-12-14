# Lanes of brief atrio-20261214-2

Written by the TL. The joint plan of briefs -1, -2 and -3, the CTO's three decisions, the ownership of files and the
TL window's figure are in `board/briefs/atrio-20261214-1/lanes.md`. The Architect's advice is
`docs/consults/atrio-20261214-1-tl-1.md`, sections 2 and 4.

## Lane 2: numbered releases (standard; worker on Sonnet, reviewer on Opus)
- **The road:** a new page in `docs/` saying how a release is cut, tagged, named and what it holds.
- **The version and notes:** one small file inside `skills/atrio/` (recommended; decision 3), with v2.3's note in
  plain words for an adopter.
- **The installer** (`install.py`, `install.ps1`, `tools/test_install.py`):
  - it installs a release, not the live checkout (a second checkout at the tag is the Architect's assumption; the
    worker confirms);
  - it says which release it installed;
  - it links every folder under `skills/`, which takes brief -3's skill to every machine with no change there;
  - an install from a release is shown in a scratch folder.
- **Upgrade:** the upgrade path is an `/atrio` audit. Its paragraph is drafted here and handed to lane 1, which owns
  `skills/atrio/SKILL.md`.
- **The README:** the wording of its install steps is drafted here; the TL joins it with lane 1's draft.
- **This machine's link move:** planned here with a tested way back, but not run by the lane (see the joint plan:
  the CEO's `/atrio` window re-points this repository's gauge hooks first).

## The estimate, in tokens

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| Lane 2 | 19M | 29M | build 7M; 2 folds x 3M; 2 reviews x 3M (Opus) |
| The TL window's share (a quarter) | 15M | 22M | the joint plan's window line |
| **Brief -2** | **34M** | **51M** | |

If the notes stay in `docs/` only (decision 3, the alternative): about 1M less.
