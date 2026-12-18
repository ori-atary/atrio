# Board

The front door for the CEO (STANDARD §13 rule 6). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-18 08:50 local.

## Decisions waiting

- The go on `skills/atrio/SKILL.md` at Lane 107's head fe2870af (the start-load check and the per-line approval page; `atrio-20261216-2/cto/50`).
- Items 114 and 115, the compaction cycle as coded steps and the live test that signs it (`docs/consults/atrio-20261218-1.md`, "Who decides what"): (1) the leaner cut for the v2.7 tag, about 79M central and 118M buffered, the rest after it (recommended), or the full build at 102M and 153M; (2) the signing run as a step of every release that touches the mechanism (recommended: yes); (3) the STANDARD §8 change, a hand-over is a checkpoint and the role works on (recommended: yes); (4) idle compaction stays on (recommended: on); (5) v2.7's grant raised to fit, about 620M central and 720M ceiling (the CTO's forecast).

## Next for the CEO

- One `/atrio` window, **ready now** (the CTO gave the paste-in text at 05:42 local): the three helpers (`2026-12-17-role-helpers-in-v2-7.md`), the CTO's charter path (item 105), the sub-agents' window (item 109), and a "Sub-projects" paragraph in this repository's profile (`2026-12-18-sub-project-tls-under-the-cto.md`).
- His go on the README, `docs/vision.md` and the manual's wording (`2026-12-17-readme-vision-direction-and-human-read.md`), from the docs gate.
- His go on the v2.7 release note, before the tag (`docs/releases.md`, step 3).

## In flight

- `atrio-20261216-2`: v2.7, the working version.
  - Merged: T, the gauge, and the helpers' guard (L1-L4 passed).
  - Merged: S and K, on the CEO's go.
  - Merged: item 83's guard hardening (dc71a84).
  - In review: Lane Records (its last round). Item 107 waits for the CEO's go at fe2870af.
  - Item 114, persistence across idle compactions (the CEO, `2026-12-18-persistence-into-v2-7.md`): the Architect designs it first.
  - Then drill 4, the docs gate, the release note and the tag.
- The benchmark: brief `atrio-20261217-9` is closed, accepted in part. The next benchmark brief follows the v2.7 tag, and its grant is the CEO's.

## Sub-projects (this project only; never shipped to adopters)

Each sub-project has its own TL, under the CTO (`2026-12-18-sub-project-tls-under-the-cto.md`). Its briefs are on this board, and the CTO hands it messages.

| Sub-project | Repository | TL command, in its own folder | Messages begin |
|---|---|---|---|
| The benchmark | `atrio-bench` | `/bench-tl` | "bench TL:" |
| The VS Code extension | `atrio-vscode` | `/atrio-vscode-tl` | "vscode TL:" |

## Blocked

- Nothing blocked. The benchmark's runs wait for v2.7 on Linux (item 48), after the tag.

## Risks

- Item 83's lane, the guard's scanner: every guard lane has needed several rounds. A second FAIL comes to the CEO with options.
- Spend runs over estimates; see the table.

## Spend against grant (tokens, central)

| Brief | Measured | Grant | Ceiling |
|---|---|---|---|
| `atrio-20261216-2` (v2.7) | about 465M | 585M | 675M |
| `atrio-20261217-9` (benchmark) | 182.7M, closed | 175M | 187.5M |

## The CEO's page

The roadmap page the CTO keeps for him: https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (private to him).
