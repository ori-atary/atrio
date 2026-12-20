# Brief atrio-20261220-1: lanes (written by the TL)

Three docs PRs in three repositories, each built by the CEO's outside assistant, given one fresh review (Sonnet) and
merged on its own repository's road with the GitHub CLI at its reviewed head (`--match-head-commit`).

## Lanes
- **Lane Site**: `ori-atary/atriostandard-website` PR 13 (`claude/project-thread-4r250e`), part 1.
- **Lane Bench**: `ori-atary/atrio-bench` PR 2 (`claude/project-thread-4r250e`), part 2.
- **Lane VSCode**: `ori-atary/atrio-vscode` PR 10 (`claude/project-thread-4r250e`), part 3.

## Lane states
- 2026-12-20 22:29 UTC Lane Bench: review PASS-WITH-MINORS at 1c37a85 (about 36k tokens): 122 tests counted
  (`def test_` in `driver/tests`), 3179faf and the configs' merge exist, the pin follows `configs/arms/atrio.json`'s open
  value, the Linux line matches ATRIO's `docs/facts.md`. MERGED at 188d9ec (merge commit). Minors for the bench TL:
  `runbooks/chainswe.md:175` still says "at the v2.7 tag"; the driver row cites `board/reports/final-report.md`, which
  says 100 tests, for the count 122; "122" as current in the README is better "122 at 5ae5bcf"; the Claude Code pin
  (2.1.345 in `machine/05-cc-cli.sh`) moves to 2.1.353 per the CEO's choice of 2026-12-21, in a later PR.
- 2026-12-20 22:29 UTC Lane VSCode: review PASS at 4856231 (about 31k tokens): 0.4.0 matches `package.json`; no
  download published (no release); the CI words match runs 50513274126, 50575093062 and the PR's own 50678494355 (one
  unit test, `snapshot`, fails on Linux and macOS; real VS Code passes on all three). MERGED at 5ce905e (squash). Its
  CI failure is main's own at 12cfb2a, not this PR's. Minor: "fails on one unit test" is shown; the host tests did not
  run in those jobs.
- 2026-12-20 22:29 UTC Lane Site: review PASS-WITH-MINORS at 7fc4d70 (about 28k tokens): v2.7.1 read from
  `skills/atrio/RELEASE.md` line 3; the Windows, Ubuntu and macOS words match `README.md:205` and `docs/facts.md`
  lines 88-110; no plugin page published. MERGED at 6a0692b (merge commit). Minors: the Ubuntu line rests on
  `docs/facts.md` alone; the unchanged "the installer runs on Windows and on Linux" reads stronger than the table.
