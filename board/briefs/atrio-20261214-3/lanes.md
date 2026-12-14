# Lanes of brief atrio-20261214-3

Written by the TL. The joint plan of briefs -1, -2 and -3, the CTO's three decisions, the ownership of files and the
TL window's figure are in `board/briefs/atrio-20261214-1/lanes.md`. The Architect's advice is
`docs/consults/atrio-20261214-1-tl-1.md`, sections 3 and 4.

## Lane 3: the roadmap page builder (standard; worker on Sonnet, reviewer on Opus)
- **The copy:** a new `skills/<name>/` only, copied from the source the CTO named by message (`-3/cto/2`). The
  location goes into the worker's brief alone, never into a tracked file.
- **Clean for a public repository:**
  - no other project's name, domain, product, hosting provider, file names or release habits;
  - the three example plans rewritten around an invented project, never renamed copies;
  - no machine paths;
  - the new `SKILL.md` stays inside the allowed text (CEO-gated: the CTO's recorded go before its merge).
- **Port the fill and check scripts to Python,** with pytest tests (the Architect's advice). The render test is
  decision 2; the recommendation is no new dependency, with the reviewer rendering the page as its own evidence.
- **The local-file fallback** draws with no network: the template's third-party web font is replaced or made
  optional, and the skill says so.
- **The duration axis** is hours of running work read from git. Spend is in the installation's own unit.
- **A page built from this repository's own board** by the skill, with its checks passing.
- **The reviewer's evidence** includes a case-insensitive scan of the whole diff and the commit messages for both
  projects' names and domains, pasted in the review. Each new file must also pass the name check and the
  allowed-text test.

## The estimate, in tokens

| Part | Central | Buffered (x1.5) | How |
|---|---|---|---|
| Lane 3 | 20M | 30M | build 8M; 2 folds x 3M; 2 reviews x 3M (Opus) |
| The TL window's share (a quarter) | 15M | 23M | the joint plan's window line |
| **Brief -3** | **35M** | **53M** | |

With the render test kept as a development-only dependency (decision 2, the alternative): about +2M.

## State
- 2026-12-14:
  - **Built:** lane 3 at `68df58f`.
  - **Review:** PASS-WITH-MINORS (`board/reviews/issue-atrio-20261214-3-roadmap-68df58ff.md`). Its two Should-fix
    findings (a plan text that blanks the page; network forms the check misses) are being folded.
  - **The merge waits** for the CEO's go naming the branch and the final head (`-3/cto/5`).
- **Findings filed, not built** (`-1/cto/5`):
  - the template's unused editing mode, about 130 lines;
  - the spend ceiling drawn in the style of a CEO step;
  - the check crashing on a non-object item or a numeric title.
  - three remote forms the check still passes: `body background=`, `link imagesrcset=`, and CSS `image-set()`.
- **The fold** `626ccf3d` is PASS (`board/reviews/issue-atrio-20261214-3-roadmap-626ccf3d.md`). This is the head
  the CEO's go must name; it merges only after that go.

## Merged (TL, 2026-12-14)
- **The first merge run was refused:** lane 2's installer test pinned the skill-folder list, and lane 3 adds a
  folder. A fast follow-up of brief -2 fixed the test (PASS at 93e4912b, merged at 905404a). Lane 3 then re-ran
  unchanged, so the CEO's go on 68df58ff stayed valid.
- **Lane 3 merged** at `0414898` (head 626ccf3d): `2965 passed, 3 skipped in 1303.27s`.
- **The Definition of Done is met:**
  - merged on a fresh verdict and the CEO's go;
  - a page built from this board with its checks passing, rendered offline in a browser;
  - the other-project scan clean, run twice;
  - the Architect told.
