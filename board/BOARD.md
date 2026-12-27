# Board

The CEO's page (STANDARD, section 1). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-27 05:56 local. Last status: 2026-12-25 16:00 (the meeting in the CTO's window).

## Decisions waiting

Everything that needs the CEO (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`). An ID is permanent and never reused. The CTO's messages to him end with these, those that block work first. Each is a file in `board/decisions/asks/`; a program writes this list from the files.

- CEO-53 r1 (no request): A private question: see the CTO's window. So what: private.
- CEO-72 r1 (no request): May version 0.9.0 of the VS Code extension be published on GitHub? Options: (A) Publish it as a trial version on GitHub, once all seven public checks have passed, It does not go onto the Marketplace, and nothing is installed on your PC by it, (B) Not yet, Say in the note what should change first. Recommended: Publish it as a trial version on GitHub, once all seven public checks have passed, It does not go onto the Marketplace, and nothing is installed on your PC by it. So what: It marks which decisions are new, changed or back since you last looked, It says which were dropped and why, A decision that is opened again after your answer counts as open again; it passed an independent review and was seen working in a real VS Code, Against it: nobody has tried it on a Mac or with a screen reader; Installing 0.9.0 on your PC, at a quiet moment you choose; All other work.

Whether the extensions were restarted, and the panel 0.8.0 is in, the CTO has not seen.

Answered on 2026-12-27: the final word on live decisions (`2026-12-27-directive-live-decisions.md`).

Answered on 2026-12-26: the final word on the status command (`2026-12-26-directive-the-status-command.md`); CEO-52, the key is made; CEO-70 (`2026-12-26-yes-the-test-on-the-three-bugs-now.md`); CEO-65 to CEO-69, and yes to CEO-52 (`2026-12-26-answers-the-nine-open-decisions.md`); CEO-64 (`2026-12-26-yes-atrio-fetches-the-newest-release.md`); CEO-62 and CEO-63 (`2026-12-26-yes-other-projects-now-and-ship-it-after-questions.md`); CEO-58, by "ship it" in the `/atrio` window (`.claude/atrio_record_2026-12-26.md`); CEO-56, CEO-57, CEO-59, CEO-60 (`2026-12-26-yes-the-switch-to-2-10-and-two-more.md`). Answered on 2026-12-25: CEO-54 and CEO-55 (`2026-12-25-yes-adoption-work-during-the-week-and-a-look-at-the-windows.md`); CEO-50 and CEO-51 (`2026-12-25-yes-the-additions-and-no-estimate-beforehand.md`); CEO-47 to CEO-49 (`2026-12-25-yes-the-words-of-2-10.md`); CEO-46 (`2026-12-25-directive-everything-is-a-task.md`); CEO-44 and CEO-45 (`2026-12-25-answers-risk-mark-and-one-paper.md`); CEO-42 and CEO-43 (`2026-12-25-answers-queue-and-next-task.md`); CEO-41 (`2026-12-25-yes-ceo-41-sign-in-for-the-proof.md`); CEO-35 to CEO-40 (`2026-12-25-answers-on-2-10-relayed-not-yet-confirmed.md`).

The asks before CEO-35, each with its record, are in this file's history (the version of 2026-12-25 02:27).

## Next for the CEO

- **Then the status command, the benchmark's three bugs as a check of 2.10, and a week of real use.** So what: it shows whether he gets what he meant, and what is missed gets built.
- **The release of 2.10 is on hold** since 14:47 on 26 December, on his word (`2026-12-26-hold-on-the-release-of-2-10.md`). The CTO brings him one summary of the road to it, with a new date, and asks for the contract word. So what: nothing goes out before his bar is passed.

Done items are in `board/decisions/` and this file's history.

## In flight

| Work | What | Where it stands |
|---|---|---|
| `TE-1` | ATRIO 2.10, used first and completed later (`board/tasks/TE-1/TE-1.md` holds the order) | T-1 to T-7, T-11, T-12, T-20, T-22 and T-25 are on `main`; T-8 ran live and passed 23 of 24 checks: the hand-over line came one request late, T-27 mended it, and the second run is signed, 24 of 24; T-9 is achieved: the new words are in force, all three windows work by them, and T-31 went the whole way; T-13, T-14, T-15, T-16 and T-19 left 2.10 |
| `T-24` | The merge tool uses the key of CEO-52 | Achieved: the key is there, and GitHub answers with 5,000 questions an hour in place of 60 |
| `T-17` | The status command (`2026-12-26-directive-the-status-command.md`) | The program is on `main` and tried on our records; waits for a short `/atrio` window of yours with the command\'s text, then one try on your phone |
| `T-45`, `T-46` | Live decisions: brought back by a command, and the VS Code extension 0.9.0 (`2026-12-27-directive-live-decisions.md`) | The command is achieved; the extension is finished and waits for your yes to publish (CEO-72) |
| `T-10` | The three benchmark bugs with 2.10 | Measured; the result is private and comes to you on the morning page of 27 December |
| `atrio-20261225-1` | Five changes to the tools (T-2, T-3, T-5, T-6, T-7) | All five are on `main`, and switched on since the new words came in |
| `atrio-20261225-2` | The meeting window | On `main`, opened live once; a whole meeting is not yet seen |
| `T-29` | Only your own final word turns talk into work | On `main`, switched on nowhere. A tapped word counts (CEO-68), so T-43 changes it first; then an `/atrio` window of yours and one real talk |
| `T-32`, `T-33`, `T-40`, `T-34`, `T-18`, `T-41`, `T-42`, `T-36`, `T-38` | Other projects get 2.10 | T-32 is achieved: programs and standard go into a project together, tried in a made-up one; T-33, T-40, T-34 and T-36 are full; T-42 is new: a project with roles of its own. T-35, for projects on old ATRIO words, left 2.10 |

Merges go on since 15:20 (`atrio-20261225-1/cto/19`).

Not now, by the directive: the team engine (`atrio-20261223-1`), the long test (`atrio-20261222-24`), the public trial (`atrio-20261224-2`, `-3`), our own new test (item 187), the clean repository (item 189).

## Sub-projects (this project only; never shipped to adopters)

Each sub-project has its own TL, under the CTO (`2026-12-18-sub-project-tls-under-the-cto.md`). Its briefs are on this board, and the CTO hands it messages.

| Sub-project | Repository | TL command, in its own folder | Messages begin |
|---|---|---|---|
| The benchmark | `atrio-bench` | `/bench-tl` | "bench TL:" |
| The VS Code extension | `atrio-vscode` | `/atrio-vscode-tl` | "vscode TL:" |

## Blocked

- Nothing.

## Risks

- Two tasks have gone the whole way by the new words, a small one and a risky one. A talk that becomes work is still to come; the week of real use is there to find out.

## Spend against grant

Kept inside since 2026-12-22 (`2026-12-22-budgets-go-quiet-estimates-stay.md`, changed in one point by CEO-51). The CEO is warned once, when the plan's weekly use reaches its last tenth.

## The CEO's page

The panel in VS Code reads "Decisions waiting" from this file.
