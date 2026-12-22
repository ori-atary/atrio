# Record of the CEO's /atrio window, 2026-12-22, fourth (a Team Lead that knows it is free)

**What the CEO asked for,** in the CEO's words: "/atrio apply board/briefs/atrio-20261222-23.md". No audit was asked for,
and none was made.

## What changed

| Item of the brief | State |
|---|---|
| 1. The four paragraphs open the rules of `atrio-tl`, and the bench Team Lead's skill holds the same | done; `7dafef7c` here |
| 2. `atrio-cto`, rule 12 | done, `7dafef7c` |
| 3. `atrio-worker` names its seven tools | written, not committed: it waits for its proof (item 7) |
| 4. The quote in `.claude/atrio_record_2026-12-22-3.md` is cut | done, `7dafef7c`; the longer form stays in git's history |
| 5. The private profile on tokens | done |
| 6. `Monitor` in the three role skills' hook lists | **not done**, see below |
| 7. The checks, the worker's proof, commit and push | the checks passed; the proof waits |

Not in this repository's git:
- `.claude/skills/bench-tl/SKILL.md` in the bench repository. That clone's own exclude list keeps the file out of git,
  so there is no commit and no backup. The way back: take out the four paragraphs that open "The rules you keep".
- `~/.claude/atrio/LOCAL.md`: one passage added after "Tokens, never dollars", for this repository only. Backup:
  `~/.claude/atrio/backup-20261222-atrio-window-4/LOCAL.md`.

## Item 6: why it is not done

`tools/atrio_check.py` compares each role skill's hook with its own text, `ROLE_MATCHER`, letter by letter. In a scratch
clone, `Monitor` added to the three skills turned the check from 0 FAIL to 3 FAIL, exit 1. So items 6 and 7 cannot both
be met by this window: the text to change first is code, in `tools/` and in its shipped copy, and the brief authorises
neither.

What is open meanwhile: `.claude/settings.json` sends every tool to the guard's `session` entry, `Monitor` included. A
`Monitor` call goes unjudged only when no seat file names the window (`docs/atrio-guard.md`, "What each rule is").

The road: backlog item 173's lane changes `ROLE_MATCHER`, its copy and its tests; an `/atrio` window then changes the
three skills. The two must land close together, since the check fails between them.

## The report

**Installed and verified:** nothing by a live observation. No guard refusal was met or provoked here.

**Installed, unverified:**
- The new texts equal the brief's, compared by a script. Each role shows at its next boot whether they work.
- `tools/atrio_check.py` with no option: exit 0, 0 FAIL, with items 1 to 4 in place.
- `tools/test_atrio_governing.py`, the tests that read these files, by name: 14 passed, 384 deselected.
- The full suite was not run: the CTO keeps the machine quiet, and no tool changed. No fresh reviewer read the change.

**Unavailable:** branch protection was not looked at. **Policy only:** spend, the permission mode, and every rule a main
window keeps by itself.

## Lines that now disagree with the new text

The brief allows no other line to change, so these stand. Each needs the CEO's word in an `/atrio` window:
- `atrio-tl`, rule 8: "stop when the next round would pass its buffered size". The new text says never to stop because of
  tokens.
- `atrio-tl` and `atrio-cto`: the lines on estimates and grants given in tokens.
- `.claude/atrio/PROFILE.md`, "Token envelope": it still points to the envelope that the decision on quiet budgets
  replaces.
- The bench Team Lead's skill, "Spend": "Report the brief's lines to the CTO (or the CEO) when crossed".

## A note on item 3

The transcripts of 199 earlier workers show three tools in real use that the new list leaves out: `Monitor` (32
workers), `TaskStop` (20) and `ToolSearch` (28). A worker on the new list has no `TaskStop` for a command it left
running in the background.

## What each role does next

- CTO: say when the machine is free, for the worker's proof; rank item 6 with item 173; take the four lines above to the
  CEO.
- TL and bench TL: take the new text at the next boot.
- Architect: nothing. `docs/atrio-guard.md` stays true, since the hook lists did not change.
