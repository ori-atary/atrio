# Board

The front door for the CEO (STANDARD §13 rule 6). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-22 06:32 local.

## Decisions waiting

- 2.8's wording, all of it in one go, at head `eff3746` (`atrio-20261222-6`; the new models' wording is in it). Recommended: yes.
- The six unmerged remote branches (four `design/*`, `issue/atrio-20261214-11-standard`, `issue/atrio-20261215-2-readme`) and the 12 `ceo-trio` branches kept locally (their remotes deleted, `atrio-20261219-1/cto/3`): keep or delete. Recommendation after v2.7.1.
- Where the records live after the tag (A a `board` branch, B a separate repository, C batched commits). Recommended: A, decided in the brief.

## Next for the CEO

- First of all: how v2.7.2 ships. Linux is signed; both Windows runs failed, the second on a known limit of the gauge. Recommended: ship it signed on Linux only, say so openly, and mend the limit in the next signed release (item 158). The other way: mend it now and sign both again, about 36M / 53M more, past the 620M ceiling, with 2.8 waiting (`atrio-20261219-1/cto/22`). With the first: his go on the words about platforms in README.md and docs/vision.md, ready at the end of `docs/consults/atrio-20261222-11.md`. The release note's draft is ready but for two counts.
- When he has a minute: the text of the outside review of v2.7.1 that he holds (three more ways past the guard); 2.8's guard lane needs it (`atrio-20261219-1/cto/23`).
- 2.8's wording: one go for all of it, at head `eff3746`.
- If the public check still lags in the morning: his yes to clear the old waiting runs, which v2.7.2's release would wait behind (`atrio-20261219-1/cto/18`); and his go on the small mend to `check.yml` (item 154). Recommended: yes to both.
- A fresh `/bench-tl` window (close the old one): its next brief is ready, `atrio-20261222-10`, 20M / 30M, no key and no run.
- First thing: a fresh `/atrio-vscode-tl` window, which ends the hand-over buttons (one small fault left). There, his yes to push its state file, and to two small edits its Team Lead made to its own role skill (12-19 and 12-22; `atrio-20261222-4/cto/6`).
- With 2.8's tag: 2.8.1's grant, the faster merge check (item 22), and who the first outside user is (`docs/consults/atrio-20261222-9.md`).
- The AGENTS.md text of PR 14: his go; the text is ready with the Architect's added line, not urgent.
- Before a release carries the plugin: one standard for each project, as he decided on 12-13, or one for the machine, as the plugin does it now (item 153). Recommended: one for each project.
- The benchmark's grant, when the CTO brings the numbers, with four points on its method (`2026-12-22-request-multi-agent-research.md`).
- The portal Validate on `plugins/claude-code` (`2026-12-21-duet-report-choices.md`): no date.

Done items are in `board/decisions/` and this file's history.

## In flight

- `atrio-20261220-1`: accepted. PR 6 (plugin) merged at 882976c; v2.7.2 builds from the merged plan; the 2.8 proposal is on `main` as a document.
- **The CEO's own work of 12-20 (with an outside assistant), read by the CTO's helpers on 12-20 evening:**
  - The plugin prototype, ATRIO PR 6 (`duet/plugin-prototype`, draft): an ATRIO plugin for Claude Code and one for Codex, built from `skills/` by `tools/build_plugin.py`. Promising; backlog item 49. It touches CEO-gated paths (two `SKILL.md` files, `.github/workflows/check.yml`), carries about 40k lines of generated copies, and plugins are not yet a step of `docs/releases.md`. Nothing has run its skills under Codex. Tests not re-run by the CTO.
  - The website: the daily build had stopped since 12-18 (the v2.7 standard's heading changed), mended 12-20 (site PR 12); the live site shows the standard v2.7, names no newest release (no v2.7.1) and calls Linux "the next milestone". An "Install as a plugin" page waits unpublished for launch day.
  - The benchmark: PR 1 merged (each step's working tree committed for every arm). No ATRIO tag is frozen yet: the arms say the CEO names the launch candidate after ATRIO v2.8 with items 142 and 143. Its 122 tests pass. Its runbook and README are partly stale.
  - The VS Code extension: nothing new since 0.4.0; its README's install step still names the 0.3.0 file.
- `atrio-20261219-1`: v2.7.1 (docs, guard, paths, tests, a public check, Releases) and v2.7.2 (gauge fixes, signing on Linux and Windows 11). Plan accepted (`/cto/1`). Merged: GuardFix (7d716f5, on the CEO's waiver), DocsFix (00041e6, both README lines; go `2026-12-19-go-v2-7-1-docsfix-readme-floor.md`), PathsFix (877ceac), PublicCheck (ed349fd, green on both runners). Next: the README badge (his go), the release cut and note (his go), the tag. Spend 173.6M of 400M.
- v2.7 tagged 2026-12-19; the entries below are its history.
- `atrio-20261216-2`: v2.7, the working version.
  - Merged: T, the gauge, and the helpers' guard (L1-L4 passed).
  - Merged: S and K, on the CEO's go.
  - Merged: item 83's guard hardening (dc71a84).
  - Merged: the start-load check (item 107, 0c57a1b), the record checks (Lane Records, 0fe9553) and Lane Docs' code part (76c5c45). The helpers are live in all three role windows (48914db; L1 and L4 passed).
  - Items 114 and 115, the coded compaction cycle and the live test that signs it, in full (`2026-12-18-persistence-full-build-and-grant.md`): probes done; the event log (Lane Log) merged at 357814f; item 120 (git calls made safe) merged at 7c11ace; the spend measure (item 122) at 290fe6d; the signing harness at 0a3f746; Gates at 2bf5064; the standard's new wording at 63beb2d; Lines at 6d5dff9; then item 128, the CEO's `/atrio` window and the signing run. Spend: 1,817.7M since 12-16, every window; about 1.9B forecast at the tag (`/cto/65`).
  - Then drill 4, the docs gate, the release note and the tag.
- `atrio-20261222-6`: 2.8, built beside v2.7.2 and merged after its tag. `atrio-20261222-5`: the benchmark's scoring fix. `atrio-20261222-4`: the VS Code panel.
- The benchmark: brief `atrio-20261217-9` is closed, accepted in part. Brief `atrio-20261218-5` (the bench TL): the plan, the environment, the configurations and the runbooks, no paid run, so the next benchmark brief is ready for the CEO's grant at the v2.7 tag.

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
| `atrio-20261216-2` (v2.7) | all sessions since 12-16: 2,247.5M at the tag, less the benchmark and the CEO's `/atrio` windows (about 235M): about 2.0B | re-based to count the role windows; forecast 1.4B to 1.55B at the tag | |
| `atrio-20261219-1` (v2.7.1, v2.7.2) | about 553M at 06:30 on 12-22, signing runs included | 580M, every window counted; raised in the night (`/cto/16`, `/cto/20`) | 620M |
| `atrio-20261217-9` (benchmark) | 182.7M, closed | 175M | 187.5M |

## The CEO's page

