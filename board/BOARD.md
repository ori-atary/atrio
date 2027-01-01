# Board

The CEO's page (STANDARD, section 1). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2027-01-01 19:09 local.

## Decisions waiting

Everything that needs the CEO (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`). An ID is permanent and never reused. The CTO's messages to him end with these, those that block work first. Each is a file in `board/decisions/asks/`; a program writes this list from the files.

- CEO-53 r1 (no request): A private question: see the CTO's window. So what: private.
- CEO-79 r2 (no request): May the task window in VS Code be built as the five pictures show it? Options: (A) Yes, as in the pictures, (B) Yes, with a change: say in the note what you would look for first and do not find, or what you would rather have folded away. Recommended: Yes, as in the pictures. So what: You will lead ATRIO from this window, What lies on top is what you see first; what is folded takes one more click, Changing a picture costs minutes, changing the finished window costs hours; each picture answers at a glance who works on it, where it stands and what it waits for, and a gap says "not recorded", Against it: the top of a finished task is long, because what the readers found stands there in full, **One thing in the pictures will not be in the window:** the lines "Asked for", "Questions answered" and "Designed" in "What happened so far", They were found by hand, and no program records them as events, What they say stands in the folded parts; The building of the window (T-74); The tree with every Team Lead (T-73), and the command that hands out the facts (T-72).
- CEO-85 r1 (no request): In ATRIO itself, may the tests that read the board run once more, and not before each new try (item 259)? Options: (A) Yes, When the board has moved, these tests run once more, If only the board moves again after that, the change goes in at once, after all the other checks, and the tool tries up to ten times, (B) No, These tests run again before each try, and the team holds its notes back by agreement, as tonight. Recommended: Yes, When the board has moved, these tests run once more, If only the board moves again after that, the change goes in at once, after all the other checks, and the tool tries up to ten times. So what: Tonight T-66 had all its tests green at 17:30 and went in only at 18:03, Our own notes on the board kept moving `main`, After each move the tests that read the board ran again for a minute, and the next note came in that minute, After three tries the merge tool gave up, and half an hour of tests began anew; a note on the board goes in without any test anyway, so a note that breaks a test breaks it with or without the change, Against it: you said tonight that in ATRIO itself this condition stays as it is, and this loosens it, The tests have then not seen the very last notes; One small task in the merge tool, right after T-68; All other work, Until then we hold our notes back while a change goes in.
- CEO-86 r1 (no request): May a small program check each push to `main`, and stop it when it holds more than notes (item 264)? Options: (A) Yes, Before each push to `main` the program looks at what really goes out, Notes and docs pass, code is stopped, The merge tool and your own `/atrio` windows get a way through, (B) No, The rule stays as it is, and only the small repair of tonight's cause goes in (T-78). Recommended: Yes, Before each push to `main` the program looks at what really goes out, Notes and docs pass, code is stopped, The merge tool and your own `/atrio` windows get a way through. So what: This evening a finished change came onto `main` past the merge tool, by a mistake, Both readers had passed it, but its tests were still running, You were promised that only the merge tool brings code in, Today that is a rule that each of us keeps, and no program holds it; it holds the promise whatever the cause is, Held against the 1,206 direct entries since 25 December, it would have stopped nine: tonight's, and eight of your own `/atrio` windows, which pass from then on, Against it: if the program itself has a fault, nobody can push notes until it is mended, It is switched on in your next `/atrio` window; The lasting guard, one task; All other work, and T-78.

Answered on 2027-01-01: CEO-82, A: a project's own tests run once when only the board moved (`2027-01-01-yes-a-projects-own-tests-run-once-when-only-the-board-moved.md`, T-68); CEO-83, A: your go for the faster check at GitHub (`2027-01-01-go-t-70-the-public-check.md`); CEO-84, A: this PC's ATRIO is renewed after T-61 and again after T-68 (`asks/CEO-84.md`); CEO-80, A: your go for T-66's page of `/atrio` (`2027-01-01-go-t-66-the-atrio-page.md`); CEO-81, A: your go for T-75's links (`2027-01-01-go-t-75-the-links-to-the-standard.md`); the final word on the task window in VS Code (`2027-01-01-directive-the-task-window.md`, TE-4); one reader and no design for the smallest tasks (`2027-01-01-answer-may-the-smallest-tasks-1-x-1-go-with-one-reader-and-no-desig.md`, T-71); a restart of the PC (`2027-01-01-answer-may-we-restart-the-pc-at-a-moment-you-choose.md`); the third Team Lead builds T-70; T-42 and T-57 are what you meant; your go for T-42's two pages (`2027-01-01-go-t-42-the-two-pages.md`); four of five proposals against waiting (`2027-01-01-yes-four-of-five-against-waiting.md`); your own first try begins with `/atrio` in your project, the one from GitHub comes just before the release (`2027-01-01-answer-should-your-own-experience-start-with-a-typing-atrio-in-your.md`); CEO-77 and CEO-78 (private, `asks/`); `/atrio` goes by your decision tree, right after T-42 (`2027-01-01-answer-shall-atrio-be-built-around-your-decision-tree-right-after-t.md`, T-66).

Answered on 2026-12-31: CEO-76, A (`asks/CEO-76.md`); your go for T-41's page (`2026-12-31-go-t-41-the-atrio-page.md`); the final word on "One job stays whole" (`2026-12-31-directive-one-job-stays-whole.md`); CEO-74, B (`asks/CEO-74.md`); CEO-75, A (`asks/CEO-75.md`); T-59, yes (`2026-12-31-answer-shall-every-setup-ask-what-the-organisation-demands-with-no.md`).

Answered on 2026-12-30: CEO-73, yes (`asks/CEO-73.md`); no usage credits, two warnings a week, the order after T-18 (`2026-12-30-no-usage-credits-and-the-order-after-t-18.md`).

Answered on 2026-12-27: CEO-72, yes (`asks/CEO-72.md`); the final word on live decisions (`2026-12-27-directive-live-decisions.md`).

Answered on 2026-12-26: the final word on the status command (`2026-12-26-directive-the-status-command.md`); CEO-52, the key is made; CEO-70 (`2026-12-26-yes-the-test-on-the-three-bugs-now.md`); CEO-65 to CEO-69, and yes to CEO-52 (`2026-12-26-answers-the-nine-open-decisions.md`); CEO-64 (`2026-12-26-yes-atrio-fetches-the-newest-release.md`); CEO-62 and CEO-63 (`2026-12-26-yes-other-projects-now-and-ship-it-after-questions.md`); CEO-58, by "ship it" in the `/atrio` window (`.claude/atrio_record_2026-12-26.md`); CEO-56, CEO-57, CEO-59, CEO-60 (`2026-12-26-yes-the-switch-to-2-10-and-two-more.md`). Answered on 2026-12-25: CEO-54 and CEO-55 (`2026-12-25-yes-adoption-work-during-the-week-and-a-look-at-the-windows.md`); CEO-50 and CEO-51 (`2026-12-25-yes-the-additions-and-no-estimate-beforehand.md`); CEO-47 to CEO-49 (`2026-12-25-yes-the-words-of-2-10.md`); CEO-46 (`2026-12-25-directive-everything-is-a-task.md`); CEO-44 and CEO-45 (`2026-12-25-answers-risk-mark-and-one-paper.md`); CEO-42 and CEO-43 (`2026-12-25-answers-queue-and-next-task.md`); CEO-41 (`2026-12-25-yes-ceo-41-sign-in-for-the-proof.md`); CEO-35 to CEO-40 (`2026-12-25-answers-on-2-10-relayed-not-yet-confirmed.md`).

The asks before CEO-35, each with its record, are in this file's history (the version of 2026-12-25 02:27).

## Next for the CEO

- **The road to 2.10 is a directive** since your "ship it" on 31 December (`2026-12-31-directive-the-road-to-2-10-second-version.md`). So what: the week of real use begins on 1 January, and after each finished task I ask you two short things.
- **"One job stays whole" is in force** since 1 January, 14:35 (T-60). So what: a job that one session can build is no longer cut up, and small points start no new reading. Today's comparison (T-61) shows whether that makes us faster.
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
| `T-60`, `T-61` | A job that one session can build stays whole, and one private comparison (`2026-12-31-directive-one-job-stays-whole.md`) | T-60 is on `main` since 1 January, 14:35, all tests green on all three systems; the new words hold for every task from now on. Its second key result shows in the next three tasks. T-61, the comparison, is being prepared and starts today |
| `TE-4` | The task window in VS Code | T-73, the right tree, is built, read and green; it comes onto your PC with the restart. T-72, which hands out the facts, has its design and is taken next. T-74, the window, waits for your yes to the pictures (CEO-79) and for T-72 |
| `T-18`, `T-49`, `T-41`, `T-42`, `T-38` | Other projects get 2.10 (T-32, T-33, T-34, T-36, T-40 and T-44 are achieved) | T-18 is achieved, on `main` since 31 December, 08:49, with your go for the two pages: a new project can take up 2.10. T-49 is achieved: ATRIO's programs leave nothing behind that holds a machine path. T-41 is on `main` since 31 December, 23:53: a project is told where it stands before anything changes; achieved, seen live on 1 January. T-42 is achieved, on `main` since 1 January, 10:55: a project with roles of its own can move, and can go back. Next `/atrio` goes by your decision tree (T-66). Beside it the second Team Lead has T-67, faster merges on your PC, on `main` (one time still to be measured), T-50, T-57 and T-58 are in, T-62 is built; the third builds T-70, a faster merge at GitHub; then T-68, T-38 |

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
