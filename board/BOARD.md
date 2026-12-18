# Board

The front door for the CEO (STANDARD §13 rule 6). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-18 20:03 local.

## Decisions waiting

- Cycle-Text review S4: should a new project get a starting number for its effective range (this repository's 330,000, ending at the hand-over line), or none? The CTO recommends the starting number (`atrio-20261216-2/cto/65` point 4).
- Go on Lane Gates' one CEO-gated file, `skills/compaction-roleopt/SKILL.md` (head 62e46e93, 15 lines added, 4 removed): setup now adds seven hooks, not four, so the gauge can stop a turn's end, a spawn or a huge read while a hand-over is overdue, and hold an automatic compaction until the hand-over is written; the setup check lists the seven. Reviews passed with minors. The CTO recommends yes.

## Next for the CEO

- Done: the named context lines consult accepted (`2026-12-18-named-context-lines.md`); the role windows moved to 400,000 (typed in all three).
- Done: the names for the context lines picked (`2026-12-18-named-context-lines.md`).
- A second `/atrio` window, when the CTO says it is ready: the hooks of items 114 and 115 for this repository, and the profile's "Token envelope" and "Not read" paragraphs (`atrio-20261216-2/cto/56`); `.claude/roleopt.json`'s fallback numbers to 550000 and 72, and the profile's notes that still say 300,000 (records `-18-2` and `-18-3`). The first one landed at 48914db.
- His go on the README, `docs/vision.md` and the manual's wording (`2026-12-17-readme-vision-direction-and-human-read.md`), from the docs gate.
- His go on the v2.7 release note, before the tag (`docs/releases.md`, step 3).

## In flight

- `atrio-20261216-2`: v2.7, the working version.
  - Merged: T, the gauge, and the helpers' guard (L1-L4 passed).
  - Merged: S and K, on the CEO's go.
  - Merged: item 83's guard hardening (dc71a84).
  - Merged: the start-load check (item 107, 0c57a1b), the record checks (Lane Records, 0fe9553) and Lane Docs' code part (76c5c45). The helpers are live in all three role windows (48914db; L1 and L4 passed).
  - Items 114 and 115, the coded compaction cycle and the live test that signs it, in full (`2026-12-18-persistence-full-build-and-grant.md`): probes done; the event log (Lane Log) merged at 357814f; item 120 (git calls made safe) merged at 7c11ace; the spend measure (item 122) at 290fe6d; the signing harness at 0a3f746; Gates in its last fix round; Cycle-Text in its fix round; then Lines and the signing run. Spend: 1,661.1M since 12-16, every window; about 1.9B forecast at the tag (`/cto/65`).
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
| `atrio-20261216-2` (v2.7) | all sessions since 12-16: 1,408.7M at Lane Log's merge, less the benchmark (187M): about 1.22B | re-based to count the role windows; forecast 1.4B to 1.55B at the tag | |
| `atrio-20261217-9` (benchmark) | 182.7M, closed | 175M | 187.5M |

## The CEO's page

The roadmap page the CTO keeps for him: https://claude.ai/artifact/Dk3FGkdxECWzAWR3qLGw4S (private to him).
