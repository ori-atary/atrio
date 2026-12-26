# Board

The CEO's page (STANDARD, section 1). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-26 15:55 local. Last status: 2026-12-25 16:00 (the meeting in the CTO's window).

## Decisions waiting

Everything that needs the CEO (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`). An ID is permanent and never reused; the next is CEO-64. The CTO's messages to him end with these, those that block work first. One bullet for each ask, until the form of item 179 is ready.

- **CEO-62: may the work for your other projects begin now, before the status command?** By your order it begins in the week of real use, after the status command, which waits for our talk. The Architect found it larger than thought: six tasks in place of one (`docs/consults/T-18.md`). Advice: yes, the first of the six now, since it depends least on the wording of the role pages. Against it: what real use shows may change a part of it again. No date; without an answer it waits.
- **CEO-63: does "ship it" still count when you asked something in between?** You see a whole summary, ask two questions, get answers, and then say "ship it". Advice: yes, as long as no other summary was shown since; else the CTO must show the whole text again. Against it: an answer in between may have changed how you read the text. Without an answer the strict way is built: only your next message counts (T-29).
- **CEO-52: a read-only key for GitHub, for the merge tool.** Without it a merge can wait up to 45 minutes for GitHub's limit (item 193). He makes the key himself, at his PC, by the clicks on the private page "One key for GitHub". Advice: yes. The merge tool can use it since T-24. Until then: merges go on, slower (one stood still for 32 minutes on 26 December). No date.
- **CEO-53: a second question on that same page.** It stands only there. Advice: on the page. Nothing waits for it.

All three fresh windows have started by the new pages. Whether the extensions were restarted, and the panel 0.8.0 is in, the CTO has not seen.

Answered on 2026-12-26: CEO-58, by "ship it" in the `/atrio` window (`.claude/atrio_record_2026-12-26.md`); CEO-56, CEO-57, CEO-59, CEO-60 (`2026-12-26-yes-the-switch-to-2-10-and-two-more.md`). Answered on 2026-12-25: CEO-54 and CEO-55 (`2026-12-25-yes-adoption-work-during-the-week-and-a-look-at-the-windows.md`); CEO-50 and CEO-51 (`2026-12-25-yes-the-additions-and-no-estimate-beforehand.md`); CEO-47 to CEO-49 (`2026-12-25-yes-the-words-of-2-10.md`); CEO-46 (`2026-12-25-directive-everything-is-a-task.md`); CEO-44 and CEO-45 (`2026-12-25-answers-risk-mark-and-one-paper.md`); CEO-42 and CEO-43 (`2026-12-25-answers-queue-and-next-task.md`); CEO-41 (`2026-12-25-yes-ceo-41-sign-in-for-the-proof.md`); CEO-35 to CEO-40 (`2026-12-25-answers-on-2-10-relayed-not-yet-confirmed.md`).

The asks before CEO-35, each with its record, are in this file's history (the version of 2026-12-25 02:27).

## Next for the CEO

- **A short meeting on the status command** (`2026-12-25-directive-use-2-10-first-complete-it-later.md`): what the CEO wants to see when asking "where are we?". So what: it is the first piece that goes the whole new way, from a meeting to finished work.
- **The first small task by the new words** (T-31), from its ticket to the merge. So what: with it the switch to 2.10 (T-9) is proven in use.
- **Then the status command, the benchmark's three bugs as a check of 2.10, and a week of real use.** So what: it shows whether he gets what he meant, and what is missed gets built.
- **The release of 2.10 is on hold** since 14:47 on 26 December, on his word (`2026-12-26-hold-on-the-release-of-2-10.md`). The CTO brings him one summary of the road to it, with a new date, and asks for the contract word. So what: nothing goes out before his bar is passed.

Done items are in `board/decisions/` and this file's history.

## In flight

| Work | What | Where it stands |
|---|---|---|
| `TE-1` | ATRIO 2.10, used first and completed later (`board/tasks/TE-1/TE-1.md` holds the order) | T-1 to T-7, T-11, T-12, T-20, T-22 and T-25 are on `main`; T-8 ran live and passed 23 of 24 checks: the hand-over line came one request late, T-27 mended it, and the second run is signed, 24 of 24; T-9 is built: the new words are on `main`, and one small task by them (T-31) is left; T-13, T-14, T-15, T-16 and T-19 left 2.10 |
| `T-31`, `T-21` | A small gap in a test; the regular cleanup of old working copies | Ready for the Team Lead, in this order |
| `T-24` | The merge tool can use the key of CEO-52 | On `main`, green; its first key result is seen once the key is there (CEO-52) |
| `atrio-20261225-1` | Five changes to the tools (T-2, T-3, T-5, T-6, T-7) | All five are on `main`, and switched on since the new words came in |
| `atrio-20261225-2` | The meeting window | On `main`, opened live once; a whole meeting is not yet seen |
| `T-29` | Only your own final word turns talk into work | Designed, full; next for the Team Lead after T-21 while the status command waits |
| `T-32` to `T-36`, `T-18` | Other projects get 2.10 | Designed and cut into six tasks; T-32 is ready but for CEO-62 |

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

- Nobody has worked by the new words yet. The week of real use is there to find out.

## Spend against grant

Kept inside since 2026-12-22 (`2026-12-22-budgets-go-quiet-estimates-stay.md`, changed in one point by CEO-51). The CEO is warned once, when the plan's weekly use reaches its last tenth.

## The CEO's page

The panel in VS Code reads "Decisions waiting" from this file.
