# Board

The front door for the CEO (STANDARD §13 rule 6). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-18 11:57 local.

## Decisions waiting

- Smaller role windows, to cut the windows' own cost (the Architect, `seat/architect/18`): yes or no.
- v2.7 is about 1.1B measured with the role windows counted, past its 680M grant and the 1B-a-week envelope: carry on (the grant re-based to count the windows) or slow down.

## Next for the CEO

- A second `/atrio` window, when the CTO says it is ready: the hooks of items 114 and 115 for this repository, and the profile's "Token envelope" and "Not read" paragraphs (`atrio-20261216-2/cto/56`). The first one landed at 48914db.
- His go on the README, `docs/vision.md` and the manual's wording (`2026-12-17-readme-vision-direction-and-human-read.md`), from the docs gate.
- His go on the v2.7 release note, before the tag (`docs/releases.md`, step 3).

## In flight

- `atrio-20261216-2`: v2.7, the working version.
  - Merged: T, the gauge, and the helpers' guard (L1-L4 passed).
  - Merged: S and K, on the CEO's go.
  - Merged: item 83's guard hardening (dc71a84).
  - Merged: the start-load check (item 107, 0c57a1b), the record checks (Lane Records, 0fe9553) and Lane Docs' code part (76c5c45). The helpers are live in all three role windows (48914db; L1 and L4 passed).
  - Items 114 and 115, the coded compaction cycle and the live test that signs it, in full (`2026-12-18-persistence-full-build-and-grant.md`): probes done; the event log (Lane Log) passed its review and is in its fold; then Gates, item 120 (git calls made safe), Cycle-Text, the harness and the signing run.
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
| `atrio-20261216-2` (v2.7) | about 1.1B with the role windows (all sessions since 12-16 less the benchmark: about 1.2B) | 680M | 800M |
| `atrio-20261217-9` (benchmark) | 182.7M, closed | 175M | 187.5M |

## The CEO's page

The roadmap page the CTO keeps for him: https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (private to him).
