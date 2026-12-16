# Record of the CEO's /atrio window, 2026-12-16 (backlog items 76, 71 and 75, the v2.6 follow-ups, the release link)

Written by the window itself before it closes, so that no role has to rebuild it from evidence. The TL and Architect
windows were closed throughout, and the CTO window held all pushes while this window ran. The CTO's window gets this
file's path in one line.

## What the CEO asked for, in the CEO's words

The CEO typed `/atrio` with no request. This window ran a read-only inventory and asked what the window was for,
proposing item 76's list. The CEO answered:

> Item 76's list, plus the v2.6 follow-ups, in one sitting:
> 1. Add §14 and §15 to each role skill's reading list; fix the Architect's "You advise; the TL decides" line.
> 2. Write the P0 to P3 meanings into this repository's profile.
> 3. Item 71: stop /compaction-roleopt from undoing the gauge path.
> 4. Item 75: README.md and docs/vision.md become CEO-gated.
> 5. Then move this machine's skills link to release v2.6, exactly as docs/releases.md "This machine" says (dry run,
>    move, check). Tell me which windows to reopen.
> 6. Write the guard's values section into my private profile, from the draft in
>    board/briefs/atrio-20261215-1/lanes.md (the whole section with its seats entries).
> 7. CLAUDE.md line 6: "Read it" becomes "Read them".
> 8. Delete the two untracked files: botentic_logo.jpg and docs/adopting-an-existing-trio.md.
> The TL and Architect windows are closed, and the CTO holds all pushes while this window runs. End with the record.

Those words are the go for every governing and CEO-gated change below. No inventory finding beyond them was applied.

**After the report,** the CEO answered the one decision it left, and handed over a request:

> Keep both; narrow roadmap-page's description to ATRIO projects
>
> heres an important work i want to take place before re opening the windows and rerunning "/atrio"

The request is a file, "Request: how ATRIO starts in a project" (from the CEO to the CTO, 2026-12-16; a private copy
is in the installation folder's `private/requests/`). Neither item was built in this window:
- **The request** names the CTO as its receiver and leaves to the CTO how it is built and by whom. It changes
  `/atrio`'s skill and the standard, which are CEO-gated and reach this machine only through a release.
- **The `roadmap-page` description** is in `skills/roadmap-page/SKILL.md`, CEO-gated and outside `.claude/`. The
  `/atrio` skill sends such a file through the project's branch and merge road, and it reaches this machine only in
  the next release.

Both went to the CTO window as one pointer (below). The CTO records the CEO's words on the board before any role acts
on them (STANDARD §13 rule 3).

## What this window did

1. **Read** the standard (v2.6), the installation profile, item 76 and its neighbours in the backlog, the profile and
   its template, `docs/releases.md` ("This machine"), lane G2's draft in `board/briefs/atrio-20261215-1/lanes.md`,
   `LOCAL.example.md` on `main` and on G2's branch (`issue/atrio-20261215-1-guardforms-r2` at `5d3d2da`), the
   gauge's reader of the values block, and `skills/compaction-roleopt/SKILL.md` section 2.
2. **Backups,** before any change, in the private installation folder, outside the repository
   (`backup-20261216-atrio-window/`): the profile, the base commit, and the two skills links as they were (both into
   the main checkout's `skills/`). Tracked files go back through git.
3. **Item 1, the role skills:**
   - the three reading lists gain §14 and §15;
   - the Architect's "You advise; the TL decides inside its brief" becomes "You decide the standing rules, recorded
     in the docs before they bind (STANDARD §2)", as v2.6 gives the Architect the last word by scope on them.

   No skill grew by a line.
4. **Item 2, the profile:** a "What P0 to P3 mean" section from the template, filled with the backlog header's own
   words (P0: authority, safety, integrity; P1: scrutiny, recovery, adoption; P2: measurement and economy; P3:
   polish).
5. **Item 71:** the fix is in this repository, not in the shipped skill. Only this repository runs its own
   checkout's gauge on purpose: an adopter's hooks follow the skills link. Once the link names a release,
   `/compaction-roleopt` runs that release's text, so an edit to it on `main` would not take effect here before the
   next release. So:
   - the profile gains "The gauge": the four hooks run the main checkout's gauge, a run of `/compaction-roleopt`
     here keeps them as they are and writes no second gauge hook, and why;
   - `CLAUDE.md`, which every window here loads, adds one clause pointing to it.
6. **Item 75:** `README.md` and `docs/vision.md` join `paths.ceo_gated` in `.claude/atrio.json`, and `README.md`
   leaves the docs list, since the docs list never holds a CEO-gated file (STANDARD §6). The classifier now gives
   `README.md` and `docs/vision.md` `ceo_gated`, and `docs/releases.md` still `docs`. The profile's "Paths" says the
   same.
7. **Item 7:** `CLAUDE.md` line 6 reads "Read them at".
8. **Item 8:** `botentic_logo.jpg` and `docs/adopting-an-existing-trio.md`, both untracked and not ignored, were
   deleted.
9. **Item 6, the private profile:** the whole "Values the tools read" section, appended at its end. Its text is lane
   G2's, since that is the form the guard will read, under a dated line saying where it came from and that nothing
   reads `forbidden_commands` yet. Its values:
   - `python`: this machine's interpreter;
   - `seats`: the launch table's model ids, with `context_window` and `autocompact` left as placeholders, as the
     example says, until a live run sets them;
   - `forbidden_commands`: the draft's two forms, the interpreter's variables in both spellings (`PY`, `DESK_PY`,
     `ATRIO_PY`).

   **Checks:**
   - the gauge's own reader parses it, and each seat keeps this project's numbers (967,000 tokens, 65 %) with no
     fault, as before;
   - G2's `machine_forms`, run from a scratch copy of the branch's guard, reads two forms with no fault;
   - G2's `refuse_machine_forms`, run on the draft's live-check cases, refuses `py -3 x.py`, the interpreter given
     `-`, the interpreter on a here-document, and `$ATRIO_PY -`, and passes the interpreter's `-m pytest` and
     `$DESK_PY -c`.
10. **Item 5, the release link,** by `docs/releases.md` "This machine":
    - **Preconditions:** the gauge re-point (2026-12-14) is met, and `v2.6` is tagged at `a5a127c` on `main`.
    - **The open CTO window:** its seat dates from 2026-12-13, before the re-point, and step 1 asks for windows to
      be reopened before the move. `skills/` is byte-identical between `v2.6` and `origin/main` (an empty
      `git diff`), so the CTO window runs the same gauge whichever path its hooks use. The move went ahead with it
      open.
    - **Dry run:** two `remake` lines as the doc expects, no `CONFLICT`, and one line the doc does not list:
      `link ...\skills\roadmap-page`. That is v2.6's new skill (item 61a), added beside the two and replacing
      nothing.
    - **The move:** exit 0, `Installed: release v2.6 (commit a5a127c092)`.
    - **The check:** a second dry run reports all three links `already linked, no change`. Each leads into
      `<config>/atrio-releases/v2.6/skills/`, whose files equal the checkout's `skills/` apart from a bytecode cache
      folder.
11. **Checks on the tracked files:**
    - `tools/atrio_check.py` with no option: exit 0, every line `ok`;
    - `--caps`: exit 0, with one WARN (below);
    - `tools/test_atrio_governing.py`, `test_atrio_check.py`, `test_atrio_paths.py` and `test_merge_config.py`,
      which read the real governing files: `781 passed in 375.60s`.

    The full suite was not run: the other test files use fixtures only (the record of 2026-12-14).

## The files, and their commits

| File | Change | Commit |
|---|---|---|
| `.claude/skills/atrio-cto/SKILL.md`, `atrio-architect/SKILL.md`, `atrio-tl/SKILL.md` | §14 and §15; the Architect's line (item 1) | `aa5c495` |
| `.claude/atrio/PROFILE.md` | P0 to P3 (item 2); "The gauge" (item 71); "Paths" (item 75) | `aa5c495` |
| `.claude/atrio.json` | `README.md` and `docs/vision.md` CEO-gated (item 75) | `aa5c495` |
| `CLAUDE.md` | "Read them" (item 7); the gauge clause (item 71) | `aa5c495` |
| `.claude/atrio_record_2026-12-16.md` | this record | its own commit, the next on `main` |
| `botentic_logo.jpg`, `docs/adopting-an-existing-trio.md` (untracked) | deleted (item 8) | none |
| the private installation profile | "Values the tools read" appended (item 6) | none; backup in the private folder |
| `<config>/skills/atrio`, `compaction-roleopt`; new `roadmap-page` | links to release v2.6 (item 5) | none; the old targets are in the backup |

## The report's four parts

- **Installed and verified:**
  - the skills links on release v2.6, observed by the installer's second dry run and by reading each link. The
    harness then listed `roadmap-page` among this window's skills, which shows it read the new link into the
    release folder;
  - the values block, read without fault by the gauge's own reader on the real file (run by hand, not by a hook).
- **Installed, unverified:**
  - `README.md` and `docs/vision.md` CEO-gated: the setup check exits 0 on the new config. The first merge-tool run
    on a branch that touches either one, refused without the CEO's go, verifies it;
  - the role skills' new lines: each role reads them at its next boot;
  - the gauge on the moved link: the next role window's first prompt runs its hooks (they name the main checkout's
    gauge, so the link does not touch them). The next `/compaction-roleopt` run here shows that the profile note
    holds;
  - `/atrio` and `/compaction-roleopt` from the release: the first `/atrio` typed in a new window (step 5 of
    "This machine") runs it.
- **Unavailable:**
  - `forbidden_commands`: written, read by nothing until lane G2 merges and a release that carries it is installed.
    Then the draft's live check runs in a role window;
  - branch protection: no host tool here;
  - CI: not built yet.
- **Policy only:**
  - spend (I7);
  - the same permission mode in every role window;
  - the profile and `CLAUDE.md` note on `/compaction-roleopt`, kept by whoever runs it;
  - every rule a main window with no role keeps by itself.

## Left undone, and why

- **Not asked, so not done:**
  - the template's "Standing rules" section in the profile (`docs/architecture.md` exists);
  - item 37's `.github/` among the profile's CEO-gated paths, though the sentence was rewritten here;
  - item 88's `SKILL.md` and `LOCAL.example.md` (v2.6.1's lane).
- **Step 5's new-window check** is the CEO's next `/atrio` in a fresh window. This window cannot open one.
- **The full suite:** see the checks above.

## Honest misses

- **`CLAUDE.md` went straight to `main` in `aa5c495`.** The `/atrio` skill (section 2, step 7) has this window
  commit governing files under `.claude/` itself, and send other tracked files, `CLAUDE.md` among them, through the
  project's branch and merge road. The window of 2026-12-14 did the same with its `CLAUDE.md` line. The change is two
  wordings and has the CEO's go (above), so it stands and is corrected forward. Either the windows keep the road, or
  the CEO changes it for an instruction file: finding 6.

## Findings, for the CTO to rank

1. **The backlog's header still holds the P0 to P3 words,** now in the profile too. The template says the backlog
   points to the profile and repeats nothing. The CTO's file: one pointer in place of the words.
2. **Two docs are untrue now** (the Architect's):
   - `docs/releases.md:86` says the link points at the main checkout. It points at release v2.6 since this window,
     and the section's way back (`--from-checkout`) still holds;
   - `docs/path-classes.md:18` gives `README.MD` as a code-class example, but `README.md` is now CEO-gated, and
     that class ignores case.
3. **`board/state/architect.md` is 151 lines,** over the cap of about 150 (`--caps` WARN). It is the Architect's
   own: it rewrites it at its next boot.
4. **Two user-level roadmap skills now sit side by side:** v2.6's `roadmap-page` (scoped to an ATRIO CTO's page) and
   the CEO's own `project-pathway` (any project). A request to "show the roadmap" in another project may pick either.
   **The CEO decided:** keep both, and narrow `roadmap-page`'s description to ATRIO projects. That goes into the next
   release's lane.
5. **`docs/releases.md` step 3 expects only `remake` lines.** A release that brings a new skill adds a `link` line,
   which is not a conflict. One sentence for the Architect.

6. **Two `/atrio` windows have now committed `CLAUDE.md` on `main`,** against the skill's road for files outside
   `.claude/` (Honest misses). One line in the skill, or the windows keep the road: the CEO's call.

## What each role does next

- **The CEO:**
  - close this window;
  - **the CTO window may keep working on the request.** It predates the move, but the release's skills equal `main`'s
    byte for byte, so nothing it runs differs. Reopen it when the request's work is done, or at its next hand-over
    to a new window;
  - open the TL and Architect windows when the CTO asks for them. A window opened now already follows the move, and
    reads the new lines at boot;
  - type `/atrio` in a new window once the new start is released and installed. That run is also step 5's check.
- **CTO:**
  - the pushes may resume;
  - mark done: items 76, 71 and 75, item 39's "this machine's skills link moves to a release", and lane G2's draft
    profile line (written; it waits for G2's merge);
  - rank the findings above;
  - record the CEO's request "how ATRIO starts in a project" and his `roadmap-page` decision on the board, then
    brief them. The CEO wants the new start in place before the role windows are reopened and `/atrio` is run
    again.
- **Architect:** findings 2, 3 and 5.
- **TL:** after G2 merges and a release carries it, run the draft's live check in a role window.
