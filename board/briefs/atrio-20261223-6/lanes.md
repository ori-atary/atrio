# Lanes of brief atrio-20261223-6: one log of all decisions, and the page for a status meeting

- **Log** (A): the log and the keys. Class high. Opens when lane Asks1 of `atrio-20261223-4` is on `main`; it changes the same files. Not open.
- **Meeting** (B): the shape `status` in the roadmap skill's template and scripts. Class standard. Shares no file with A. Open since 2026-12-23 20:05 UTC, branch `issue/atrio-20261223-6-meeting`.

Each lane's contract stands here before its worker starts; the design is `docs/consults/atrio-20261222-22-5.md`, sections 1, 2, 4 and 6.

### Contract: lane Meeting
- Serves: 182
- Challenge: a template of its own for the status page was the other road; refused, because the timeline, the colours, the filler and the check would then stand twice. A page made by hand each time: refused, the CEO asks for this often.
- May touch: `skills/roadmap-page/assets/roadmap.html`, `scripts/fill.py`, `scripts/check.py`, `scripts/test_roadmap_page.py`, `references/data.md` and one new example in `references/examples/`. No `SKILL.md`, no standard, nothing in `board/`, `docs/` or `tools/`.
- Requires: the design's sections 1, 2 (the values of `reach` and `undo`), 4 and 6; the form of the answers message (first line, entries, words after `> `) as `tools/atrio_asks.py` on `issue/atrio-20261223-4-asks1` reads it.
- Ensures: 1. A third shape, `status`, draws the design's eight sections in the CEO's order: what (where we are, what has happened, what we assume), so what (what matters now, risks), now what (the timeline, the decisions that wait, in short). 2. The timeline is drawn by the code that the shape `timeline` uses, not by a copy. 3. A decision shows its reach as four steps with the words beside it, and its undo; a big one shows its options in full; a private one shows its number and "see the CTO's window" only. 4. He picks an option or writes his own words; the page counts what is answered and what stays open; one button copies the answers message, and what it copies is taken by the asks' program letter for letter. 5. Each missing or old fact is said in its own section with the design's words ("Not recorded.", "as of ..., older than ...", "how far it reaches: not said"); nothing is guessed. 6. `check.py` refuses a wrong value, an empty section that does not say so, more than seven facts, a big decision without its options in full, and any text of a private one. 7. The example is an invented project with fifteen open asks, one big and one private. 8. The three old examples give the same drawing as before.
- Invariants: one file, no network, nothing sent, nothing stored; text is never read as HTML; light, dark and print; usable by keyboard; a page of an older plan draws as before.

## Lane states

- 2026-12-23 22:02 UTC Lane Meeting: the mend of both must-fixes, should-fixes 1 to 7 and the three nice-to-haves stands at 4fb382e08ad5385e4814ad48a9e124173aeb5ec5, pushed; public check 51442094749 green (the worker's report; the reviewer looks itself). A fresh reviewer (a561c7f5c5b92766f, Opus) reads the round and the head.
- 2026-12-23 21:16 UTC Lane Meeting: FAIL at c783d5cb, record board/reviews/issue-atrio-20261223-6-meeting-c783d5cb.md, no compaction. Two small must-fixes: words typed on an ask overrule "Leave it open", and the check passes wrong values that the page then states as fact. The copied message itself went through the real asks' program unchanged. A fresh narrow worker mends both with the should-fixes and nice-to-haves; then a fresh review.
- 2026-12-23 21:07 UTC Lane Meeting is built and pushed at c783d5cb: 189k tokens, one hour, no compaction; the public check 51433324798 is green on the three systems. Its page tests need node and are skipped without it: once lane Wait is on main, that skip joins the list of known skips. The skill's text is untrue in three places now (two counts of examples, the shape table): that belongs to lane C and the CEO's yes. A fresh reviewer reads it.
- 2026-12-23 20:04 UTC Lane Meeting opens now, before the engine's new freeze, because it only reads and writes and touches no file of the engine; no test of it runs on this machine beside a timed run, the public check runs them. One worker.
- 2026-12-23 13:32 UTC Brief taken (cto/1). No lane is open: both stand behind the engine's freeze, and lane A behind the asks' first lane too.
