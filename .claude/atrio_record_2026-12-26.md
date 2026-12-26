# Record of the CEO's /atrio window, 2026-12-26 (the words of 2.10 come into force, T-9)

**What the CEO asked for,** in the CEO's words: "Follow <the private page of this window>. No audit." None was made. The
page is the Architect's; it is private, so its path is left out here.

**How the yes came about.** The CEO approved questions 2 and 3 of the page at once, and first asked how a meeting works
and what "stop" is. Out of that came changes to the words, which the Architect wrote and the CTO read before anything was
put in: the CTO always listens and brings the summary; only "ship it" or "do it" is the final word; the CTO has a brake
too. The CEO's words are recorded in `board/decisions/2026-12-26-*.md`. The changed sentences of the standard were then
shown here, and the CEO's answer was "ship it". An earlier "ship it", typed before the sentences had been shown, was not
taken as the final word.

## What changed

- **One commit, `4524bfb1`, 36 files,** exactly the texts of the page: the standard, the six role pages, the five pages of
  helpers, reader and worker, `.claude/atrio.json` (the list `risky`), `.claude/roleopt.json` (`"words": "2.10"`), the
  project's profile, `CLAUDE.md`, `NOTICE` and its two copies, thirteen pages in `docs/`, the gauge's skill, and three new
  pages: `docs/gauge.md`, `docs/trust.md` (part 3 is a draft), `docs/glossary.md`.
- **Outside the repository:** the installation's profile. The two points on estimates went, and the model of the second
  reader came in. The copy from before lies beside it, with the ending `.bak-210`.
- No hook, model, or list of tools was changed.

## The report

**Installed and verified:** nothing by a live observation. No guard refusal was met here.

**Installed, unverified:**
- Each of the 37 files equals the approved text: a program compared them after the writing and again before the commit.
- The tests that the page names, with those of the meeting window and of the skill copies: 1,254 passed, 48 skipped, none
  failed, on Windows 11, in three parts side by side. The page's own last run also held three more files that read these
  words: 1,283 passed.
- `tools/atrio_check.py` with no option: exit 0. `tools/atrio_tasks.py check`: 28 tickets, no fault.
- **The whole suite did not run on the final text here.** It passed on the text before the CEO's changes of this day. The
  public check on `4524bfb1` runs it on three systems; it had not been read when this was written.
- What will verify the rest: each role's first start (its test write is refused, `booted` ends the start), the first
  hand-over in five parts, and the first task that goes from its ticket to the merge.

**Unavailable:** branch protection was not looked at. **Policy only:** that the CTO changes nothing new during a talk in
its own window, that only the CEO lifts the CEO's stop, spend, the permission mode, and every rule that a main window keeps
by itself.

**A miss of this window:** in a rehearsal on a throwaway copy it once started the interpreter in the form that the
installation's profile forbids. The process hung, was ended after a few minutes, and wrote nothing.

## Left as it is

- `skills/atrio/` still writes the old form until T-18, so there is no release before that. The release of 2.10 is on hold
  by the CEO's word as well (`board/decisions/2026-12-26-hold-on-the-release-of-2-10.md`).
- An open role window still works by its old page until it is closed.

**The way back:** `git revert 4524bfb1`, push, put the profile's copy back, open fresh role windows; each role then writes
its state file anew.

## What each role does next

- CEO: close the three role windows and open three fresh ones: `/atrio-cto` first, then `/atrio-architect` and `/atrio-tl`.
- CTO: set T-9 to `built` by hand and commit, before the Team Lead's command is typed; read the public check on
  `4524bfb1`; bring `board/PROJECT.md` and `board/BOARD.md` up to date; give `board/BACKLOG.md` its first line.
- Architect: start by the new page; then the docs that became untrue, if any.
- Team Lead: start by the new page, after the CTO's commit; then the next task of the queue.
