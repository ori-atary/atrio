# Record of the CEO's /atrio window, 2026-12-22, fourth (a Team Lead that knows it is free)

**What the CEO asked for,** in the CEO's words: "/atrio apply board/briefs/atrio-20261222-23.md". No audit was asked for,
and none was made.

## What changed

| Item of the brief | State |
|---|---|
| 1. The four paragraphs open the rules of `atrio-tl`, and the bench Team Lead's skill holds the same | done; `7dafef7c` here |
| 2. `atrio-cto`, rule 12 | done, `7dafef7c` |
| 3. `atrio-worker` names its seven tools | done, in the commit that holds this line; its proof is open (ruling `atrio-20261222-23/cto/1`) |
| 4. The quote in `.claude/atrio_record_2026-12-22-3.md` is cut | done, `7dafef7c`; the longer form stays in git's history |
| 5. The private profile on tokens | done |
| 6. `Monitor` in the three role skills' hook lists | **not done**, see below; it left the brief for item 173's lane (the same ruling) |
| 7. The checks, the worker's proof, commit and push | the checks passed; the first proof showed nothing, see below; the Team Lead gives the proof |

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

## Item 7: the first try at the worker's proof shows nothing about the list

One `atrio-worker` was started from this window after the new line was written. It read, searched, wrote, edited and ran
two tests (2 passed). But it held every tool, `Monitor` and the connectors among them, so it ran on the definition this
window loaded when it opened, not on the new one. It also had no `PowerShell`, although the old definition limits nothing:
a name in the list may give a worker no such tool.

The proof needs a session started after the change. Starting one is the Team Lead's (the profile, "Tests"), so it is one
capped start of the Team Lead's, or its first worker after its own window is started again. It passes when the worker
names only tools of the list, and reads, edits and runs a test. Seen once on this machine; not looked up in the docs.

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

The brief allows no other line to change, so these stand (rule 8 of `atrio-tl` was one more, now mended, below). Each needs the CEO's word in an `/atrio` window:
- `atrio-tl` and `atrio-cto`: the lines on estimates and grants given in tokens.
- `.claude/atrio/PROFILE.md`, "Token envelope": it still points to the envelope that the decision on quiet budgets
  replaces.
- The bench Team Lead's skill, "Spend": "Report the brief's lines to the CTO (or the CEO) when crossed".

STANDARD §6 itself still sends the Team Lead to the CTO "when the next round would pass that size or the brief's grant".
It follows with 2.9, as the decision on quiet budgets says.

## One change beyond the brief: rule 8 of `atrio-tl`

It ended "and stop when the next round would pass its buffered size (§6)", against the new text above it. The window asked
the CEO, who answered: "yes, change rule 8 in the same commit". It now ends "then decide the next round yourself (§6)".

## A note on item 3

The transcripts of 199 earlier workers show three tools in real use that the new list leaves out: `Monitor` (32
workers), `TaskStop` (20) and `ToolSearch` (28). A worker on the new list has no `TaskStop` for a command it left
running in the background.

## What each role does next

- CTO: take the lines above to the CEO.
- TL and bench TL: take the new text at the next boot.
- TL: the proof of item 3, at its first worker started from a newly loaded definition: it names only tools of the list,
  reads, edits and runs a test. If not, the `tools:` line in `.claude/agents/atrio-worker.md` goes back.
- Architect: nothing. `docs/atrio-guard.md` stays true, since the hook lists did not change.
