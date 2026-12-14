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

## State
- 2026-12-14: lane 2 built, head `163081f`: the installer installs a numbered release, and links every skill folder
  that holds a `SKILL.md`.
  - **How:** the tag's `skills/` is extracted with `git archive` into `<config>/atrio-releases/<tag>`. The default is
    the newest `vX.Y` tag; `--release TAG` names one, and `--from-checkout` keeps today's behaviour.
  - **What is new:** the version file is `skills/atrio/RELEASE.md`, and the road is `docs/releases.md`. The worker's
    tests: `tools/test_install.py` 90 passed. A scratch install of a local `v2.3` worked, and so did moving there
    and back. A review on Opus is in flight.
  - **The link move for this machine** (not run; `-2/cto/2`):
    - **Before:** item 66 must be done, and `v2.3` tagged.
    - **The move:** `install.py --release v2.3 --dry-run`, then the real run.
    - **The way back:** `install.py --from-checkout`.

## Drafts (for the TL to join with lane 1's, then to the CTO)
- **The `/atrio` upgrade paragraph, for lane 1b's `SKILL.md`:** "Upgrading a project to a release:
  1. read the installed release from `skills/atrio/RELEASE.md` beside this skill (the `version:` line), and the
     release the project records;
  2. show the CEO every section of that file between the two, newest first, as written;
  3. audit the project against the installed standard and list what differs;
  4. change a governing file only on the CEO's word, item by item;
  5. record the installed version in the project.
  The upgrade is the CEO's choice: a machine moving to a new release never changes a project." Where a project
  records its release is open, for lane 1b and the CTO.
- **The README's install steps, for the CEO's text.** In place of "Keep this installation checkout on the `main`
  branch...": "The installer installs a numbered release, not the files in your clone, and says which one. Your
  clone can sit on any branch. To upgrade, run `git pull --tags` and run the installer again; it installs the newest
  release beside the old one and leaves your projects as they are. A project upgrades only when you run `/atrio` in
  it. To go back, name the earlier release: `install.py --release v2.3`." README lines 145-164 ("links the two
  skills", "pointing to the cloned repository") and 669 (the layout) change to match.
- **Docs that become untrue (the Architect's):**
  - `docs/adopting.md` lines 20-22, 77-82, 102-104, 133, 158, 195 and 214-215;
  - `docs/facts.md` lines 37-50;
  - `docs/INDEX.md` lacks `docs/releases.md`.
- **Open:**
  - The v2.3 note describes a27f17a. If lanes 1 or 3 merge before the tag, `RELEASE.md` needs a line for them.
  - The `v2.3.1` naming rule is the worker's proposal, not a ruling.

## Merged (TL, 2026-12-14)
- **Lane 2** at `8d247d8` (head ebf8d16c, PASS after a first-round FAIL): `2748 passed, 3 skipped in 1034.83s`. The
  board-only re-merge worked live during this run: tested base d90a00f, merged onto fb74127, marked tests 27 passed.
- **The no-tag follow-up** (`-2/cto/5`) at `0a29c9b` (head a8eab7fd, PASS, fast): `2751 passed, 3 skipped in 995.97s`.
  With no release tag, the default install uses the checkout with a one-line notice.
- **Definition of Done:**
  - v2.3 is ready to tag; the tag waits for item 66, and `RELEASE.md` needs a line for lanes 1 and 3 if they merge
    first;
  - the install from a release is shown in scratch;
  - the README wording is drafted above;
  - the Architect has the docs list.
- **Spend:** about 8M against 19M central.
- **Filed:** a skill in a release but not on `main` stays linked after the way back.
