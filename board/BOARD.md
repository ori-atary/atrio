# Board

The CEO's page (STANDARD, section 1). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-31 10:17 local.

## Decisions waiting

Everything that needs the CEO (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`). An ID is permanent and never reused. The CTO's messages to him end with these, those that block work first. Each is a file in `board/decisions/asks/`; a program writes this list from the files.

- CEO-53 r1 (no request): A private question: see the CTO's window. So what: private.
- CEO-74 r1 (no request): May the week of real use end before seven days? Options: (A) No fixed number of days, The week ends when ten tasks are finished, the bar is measured and passed, and you say that it feels good, (B) Fewer than ten tasks are enough too, if the measurements and benchmarks are good and you say that it feels good, (C) It stays at seven days or more. Recommended: No fixed number of days, The week ends when ten tasks are finished, the bar is measured and passed, and you say that it feels good. So what: You said that you will not be strict on the seven days, The road you shipped says at least seven days and until ten tasks are finished, So the days can go, once you say so clearly; it drops the waiting and keeps the proof, Against it: fewer days show less of what only turns up with time, With B, "9 of 10 tasks are what I meant" can no longer be counted; Nothing, The week begins on 1 January either way; All work.
- CEO-75 r1 (no request): Shall ATRIO ask each project what its organisation knows, before the release? Options: (A) A small task before your two other projects move: every setup asks what comes from outside (what is forbidden, what must be reused, who must approve, where it is written down), and the reader is sent to those rules, With the docs comes one page, "What ATRIO needs to know", with one filled example, (B) Only the page and the example now, with the docs, The questions come after the release, (C) All of it after the release. Recommended: A small task before your two other projects move: every setup asks what comes from outside (what is forbidden, what must be reused, who must approve, where it is written down), and the reader is sent to those rules, With the docs comes one page, "What ATRIO needs to know", with one filled example. So what: An outside consultation looked at what ATRIO must know about the place it works in, Most of it is there, One part is thin: rules, services and limits that come from the organisation and stand in no code, Today the setup asks about them only where several people commit, with one question, and the page of the fresh reader does not send it to the project's hard rules; it is small, and your two other projects are the first to gain from it, Against it: one more task before the release, and nobody has yet seen a project fail for want of it; All work.

Answered on 2026-12-30: CEO-73, yes (`asks/CEO-73.md`); no usage credits, two warnings a week, the order after T-18 (`2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).

Answered on 2026-12-27: CEO-72, yes (`asks/CEO-72.md`); the final word on live decisions (`2026-12-27-directive-live-decisions.md`).

Answered on 2026-12-26: the final word on the status command (`2026-12-26-directive-the-status-command.md`); CEO-52, the key is made; CEO-70 (`2026-12-26-yes-the-test-on-the-three-bugs-now.md`); CEO-65 to CEO-69, and yes to CEO-52 (`2026-12-26-answers-the-nine-open-decisions.md`); CEO-64 (`2026-12-26-yes-atrio-fetches-the-newest-release.md`); CEO-62 and CEO-63 (`2026-12-26-yes-other-projects-now-and-ship-it-after-questions.md`); CEO-58, by "ship it" in the `/atrio` window (`.claude/atrio_record_2026-12-26.md`); CEO-56, CEO-57, CEO-59, CEO-60 (`2026-12-26-yes-the-switch-to-2-10-and-two-more.md`). Answered on 2026-12-25: CEO-54 and CEO-55 (`2026-12-25-yes-adoption-work-during-the-week-and-a-look-at-the-windows.md`); CEO-50 and CEO-51 (`2026-12-25-yes-the-additions-and-no-estimate-beforehand.md`); CEO-47 to CEO-49 (`2026-12-25-yes-the-words-of-2-10.md`); CEO-46 (`2026-12-25-directive-everything-is-a-task.md`); CEO-44 and CEO-45 (`2026-12-25-answers-risk-mark-and-one-paper.md`); CEO-42 and CEO-43 (`2026-12-25-answers-queue-and-next-task.md`); CEO-41 (`2026-12-25-yes-ceo-41-sign-in-for-the-proof.md`); CEO-35 to CEO-40 (`2026-12-25-answers-on-2-10-relayed-not-yet-confirmed.md`).

The asks before CEO-35, each with its record, are in this file's history (the version of 2026-12-25 02:27).

## Next for the CEO

- **The road to 2.10 is a directive** since your "ship it" on 31 December (`2026-12-31-directive-the-road-to-2-10-second-version.md`). So what: the week of real use begins on 1 January, and after each finished task I ask you two short things.
- **The release of 2.10 is on hold** since 14:47 on 26 December, on your word (`2026-12-26-hold-on-the-release-of-2-10.md`). So what: nothing goes out before your bar is passed.

Done items are in `board/decisions/` and this file's history.

## In flight

| Work | What | Where it stands |
|---|---|---|
| `TE-1` | ATRIO 2.10, used first and completed later (`board/tasks/TE-1/TE-1.md` holds the order) | T-1 to T-7, T-11, T-12, T-20, T-22 and T-25 are on `main`; T-8 ran live and passed 23 of 24 checks: the hand-over line came one request late, T-27 mended it, and the second run is signed, 24 of 24; T-9 is achieved: the new words are in force, all three windows work by them, and T-31 went the whole way; T-13, T-14, T-15, T-16 and T-19 left 2.10 |
| `T-24` | The merge tool uses the key of CEO-52 | Achieved: the key is there, and GitHub answers with 5,000 questions an hour in place of 60 |
| `T-17` | The status command (`2026-12-26-directive-the-status-command.md`) | Switched on with your yes on 27 December, 06:01; waits for one try on your phone |
| `T-45`, `T-46` | Live decisions: brought back by a command, and the VS Code extension 0.9.0 (`2026-12-27-directive-live-decisions.md`) | The command is achieved; the extension 0.9.0 is published as a trial version on GitHub; it goes onto your PC at a quiet moment |
| `T-10` | The three benchmark bugs with 2.10 | Achieved: you have seen the private result; what follows from it stands in the road |
| `atrio-20261225-1` | Five changes to the tools (T-2, T-3, T-5, T-6, T-7) | All five are on `main`, and switched on since the new words came in |
| `atrio-20261225-2` | The meeting window | On `main`, opened live once; a whole meeting is not yet seen |
| `T-29`, `T-43` | Only your own final word turns talk into work, a tapped one too | Achieved: your "ship it" of 31 December was the first real one |
| `T-51` to `T-56` | The road: more correct, faster, your two other projects, docs and website, the measure, the release | Tickets made; the Architect designs T-51 and T-52 first |
| `T-18`, `T-49`, `T-41`, `T-42`, `T-38` | Other projects get 2.10 (T-32, T-33, T-34, T-36, T-40 and T-44 are achieved) | T-18 is achieved, on `main` since 31 December, 08:49, with your go for the two pages: a new project can take up 2.10. T-49 is achieved: ATRIO's programs leave nothing behind that holds a machine path. T-41 is being built; it will need your go for one page. T-50 is a second small repair beside it. Then T-42, T-38 |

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

- Two tasks have gone the whole way by the new words, a small one and a risky one. The first talk has become work on 31 December; the week of real use shows whether what comes out is what you meant.

## Spend against grant

Kept inside since 2026-12-22 (`2026-12-22-budgets-go-quiet-estimates-stay.md`, changed in one point by CEO-51). The CEO is warned at 75% and at 90% of the plan's weekly use, and no usage credits are used (`2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).

## The CEO's page

The panel in VS Code reads "Decisions waiting" from this file.
