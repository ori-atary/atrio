# Board

The front door for the CEO (STANDARD §13 rule 6). Kept by the CTO; it cites ids and restates nothing.
Refreshed: 2026-12-23 10:30 local.

## Decisions waiting

Everything that needs the CEO (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`). An ID is permanent and never reused; the next is CEO-11. The CTO's messages to him end with these, those that block work first. One bullet for each ask, until the form of item 179 is ready.

- CEO-2 (requests 22, 176): May the public check's file `.github/workflows/check.yml` change, so that the full check runs in parts on GitHub's machines? Options: (A) yes, (B) a `dev` branch, (C) leave it as it is. Recommended: yes (`docs/consults/atrio-20261222-22-2.md`). So what: a merge may take about 6 to 10 minutes (an estimate) in place of 31 to 56; the faster check waits for this, the rest goes on, and the times are measured first.
- CEO-3 (request 176): Where do the records live? Options: (A) a `board` branch, (B) a repository of their own, (C) here in batches. Recommended: a `board` branch. So what: `main` moves hundreds of times a day for records alone; the move of the records waits for this, the rest goes on.
- CEO-4 (request 153): One standard for each project, or one for the whole machine? Options: (A) one for each project, (B) one for the whole machine. Recommended: one for each project. So what: with one for the machine, an update changes every project at once; the plugin of version 3 waits for this, the rest goes on.
- CEO-5 (PR 14): May PR 14's AGENTS.md text go in? Options: yes, or no. Recommended: yes. So what: people who use other tools find their way in; PR 14 waits for this, the rest goes on.
- CEO-6 (action, no request): Delete `merged.tar` in the checkout's root. Recommended: delete it. So what: a reviewer's leftover, only tidiness; nothing waits for this.
- CEO-9 (request 179): May the standard say that everything that needs the CEO is an ask with a permanent ID, that its file stays when it is answered, and that a lane names its request and its worker? Options: (A) yes, (B) no. Recommended: yes. So what: every project that runs ATRIO gets the list of asks, not only this one; the words in the standard and in the role texts wait for this, the program and the panel go on.
- CEO-10 (request 123): May the /retro skill go into ATRIO with these exact words (`skills/retro/SKILL.md` at 3bbb7036)? Options: (A) yes, (B) not yet. Recommended: yes. So what: it passed its review, and its first run gave ten findings; it merges shortly before the next release, after one run from an installed copy; the skill in that release waits for this, the rest goes on.

Answered: CEO-1 (release the panel 0.7.0), 2026-12-23: yes (`2026-12-23-yes-release-panel-0-7-0.md`); released the same day.

Answered: CEO-8 (credit for the long test), 2026-12-23: the credit is there, and it is spent only behind a gate (`2026-12-23-the-key-is-spent-only-behind-a-gate.md`).

Closed without an answer: CEO-7 (old branches), withdrawn by the CTO at 09:37 on 2026-12-23. All 18 stay: four hold requests that are still open (items 94 to 96), one holds parked work, and the records cite commits that only the other 13 hold.

Coming, not yet asked: the engine's merge to `main` (after the test and a passed review).

## Next for the CEO

- **Today:** the engine's mended version comes at about 11:40 to 12:15 (it was 10:45 to 11:15; its review and the full suite end first); then it proves itself in a practice on the subscription, against a written list; only then the paid runs, one step at a time with a stop after each: the three bugs, the first long run, the other two (guesses: the practice that opens the key ended 14:00 to 15:00, the three bugs an hour after that, the first long run ended 18:30 to 21:00). Beside it, more agents at once (`2026-12-23-spread-the-work-over-more-agents.md`; brief `atrio-20261223-3`): the rest of 2.9 is built and designed while the test runs. Next for him: the result, then the engine's merge to `main`. So what: it is the first fair measure of 2.9, and the release waits for less afterwards.
- **The flow's four points are accepted** (`2026-12-23-yes-four-points-architect-designs-large-work-and-time-not-budget.md`; item 177): the text goes into the standard and the roles in an `/atrio` window after the test. New in the engine: large or core work starts only on the Architect's design, and time takes the place of budgets. So what: big work is designed before it is built, every time.
- **One list of all that needs him** (`2026-12-23-request-one-list-of-everything-that-needs-the-ceo.md`; item 179): the Architect writes the form now; ATRIO and panel 0.8.0 build it right after the engine's test version. So what: he answers several asks at once, and none is lost.
- **2.9, the release:** after the engine's merge, one `/atrio` window for the governing texts, then the release. So what: it decides how the roles talk, and what every job costs.
- **No benchmark data in public before ATRIO improves** (`2026-12-22-no-benchmark-data-in-public-before-improving.md`); his word opens it again. So what: the first public proof is one that ATRIO can stand on.
- **Later, when the role windows rest:** this machine's skills from v2.6 to v2.8, fresh role windows, and the panel's new version, because installing it can end every role panel. So what: each role starts lighter.
- **Later still:** the first outside user (`docs/consults/atrio-20261222-9.md`); the plugin with version 3; the portal Validate on `plugins/claude-code`, only when the plugin is published. So what: they decide when a stranger first tries ATRIO.

Done items are in `board/decisions/` and this file's history.

## In flight

| Brief | What | Where it stands |
|---|---|---|
| `atrio-20261223-1` | The team engine (item 174), on local branches | The mended version is built; its review and the full suite run |
| `atrio-20261222-24` (private) | The long test (item 175) | The key is closed: first a clean practice on the subscription, then one paid step at a time |
| `atrio-20261222-14` | The earlier benchmark, once more with the engine | The adapter has passed its review and waits only for the new version; the rest of stage 1a by `/cto/44` |
| `atrio-20261223-3` | Items 172, 173 and 123, beside the engine | The guard's lane has begun, the retro skill has passed its review and waits for CEO-10; the engine's own open points follow the new version |
| `atrio-20261222-22` | The Architect's designs (items 176, 177, 179) | The design gate's form is with the Team Lead, the form of an ask with the panel's team; the whole directive for item 179 is done |
| `atrio-20261223-4` | One list of all that needs him (item 179) | The program is being built, usable about 12:30 (a guess); then the reminder and the request pages |
| `atrio-20261223-2` | The panel (item 178) | 0.7.0 is released; the engine's place passed a first review, its fixes are looked at again; the list of asks for 0.8.0 is being built |
| `atrio-20261222-6` | Pull requests 11, 13, 14 and 16 | They wait for a quiet hour on the PC |

Accepted in part on 2026-12-23: `atrio-20261219-1`, `atrio-20261222-12`, `atrio-20261222-6`; what they left is item 180.

## Sub-projects (this project only; never shipped to adopters)

Each sub-project has its own TL, under the CTO (`2026-12-18-sub-project-tls-under-the-cto.md`). Its briefs are on this board, and the CTO hands it messages.

| Sub-project | Repository | TL command, in its own folder | Messages begin |
|---|---|---|---|
| The benchmark | `atrio-bench` | `/bench-tl` | "bench TL:" |
| The VS Code extension | `atrio-vscode` | `/atrio-vscode-tl` | "vscode TL:" |

## Blocked

- Nothing.

## Risks

- The engine can show a new fault in the practice; each one so far moved the timed runs by one to three hours.
- The timed runs and every heavy test share one PC, so a full suite waits while a run goes.

## Spend against grant

Kept inside since 2026-12-22 (`2026-12-22-budgets-go-quiet-estimates-stay.md`): each brief holds its estimate. The CEO is warned once, when the plan's weekly use reaches its last tenth.

## The CEO's page

