# Notes: the copy that `/atrio` puts into a project

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- The list of files stands twice, in `UNIT` of `skills/atrio/atrio_adopt.py` and of `tools/atrio_check.py`; a test holds them equal. A program added there also needs its copy in `skills/atrio/tools/`, made anew after each change in `tools/`.
- A program that travels must set `sys.dont_write_bytecode` before it imports a neighbour, or it leaves `__pycache__` in the project.
- `atrio_meeting.py` reads `records` by itself, because it must run where nothing else of ours is. If `records_place` in `atrio_paths.py` changes, `_board` changes with it.
- A project's record from before 2.10 has no `rules` key. That is no fault: `drift` and the check say so in a line.
- In a project the copy lies under `.claude/`, so the merge tool checks its characters there; in `tools/` here it does not. A program that travels stays inside the tool's default allowed text, and other signs are written as escapes. A test holds it.
- The templates in `skills/atrio/templates/roles/` are this repository's role pages with gaps: a change of a page under `.claude/` in an `/atrio` window changes its template too, or `skills/atrio/test_role_templates.py` turns red. A line true only here goes into that test's list, with its reason.
- A new project's order is `copy`, `roles`, `board`, the gauge's hooks, `arm`. `board` fills its pages from the values of `roles`, and stops where they are missing, where they name another board folder, or where the gauge has the old words. The role pages also name `.claude/atrio/PROFILE.md`: `roles` writes it from `templates/profile.md` and never replaces one. `docs/gauge.md` and the glossary's upper part have templates: a change here changes them too. The four numbers on a project's `docs/gauge.md` follow `autocompact` in its `roles.json`; where the machine's `LOCAL.md` gives a seat another setting, the gauge goes by that one and the page is wrong.
- A filled page names the gauge and the profile under `~/.claude`: where `CLAUDE_CONFIG_DIR` points elsewhere, both are wrong.
- `protected_branch` in `roles.json` may be left out, and goes into the worker's `no_push_to` only. The guard's built-in list for agents the config does not name holds `main` and the integration branch, so a protected branch under another name is not in it.
- `roles` never changes a settings file that is there: after a new board folder or branch in `roles.json`, `atrio.json` and `roleopt.json` are changed by hand. It names the keys that no longer fit.
- Since the old forms went, a project from before 2.10 that gets a newer copy of the check loses the form checks of briefs, lane files and charters, and `--board`'s lines on briefs and lane files. Move its pages first.
- The files a project gets stand as a list in `/atrio`'s page and in `docs/adopting.md`; a test holds both against what the programs write. A file added to a step goes into both.
- A root `BOARD.md` is named by the pages and settings only where the board's folder has none (`front_page` in `atrio_adopt.py`). The gauge looks for no page: it reads the one that `front_page` in `roleopt.json` names, so after the page has moved that line is changed by hand.
- The move of a project with roles of its own is `atrio_bring.py`: the kind, the pages, the hooks and the gauge's test come from `atrio_adopt.py`, never a second time. Its record, `move.json`, lies outside the project with the saved files; an answer holds a hook by its whole entry.
- `in` replaces the local settings with the working copy's file, so `start` puts the project's own into the copy first. The gauge's entries stand in that file alone: in the tracked `settings.json` they would come in while the old gauge still runs.
- The tests of `atrio_bring.py` stand in a fake for the setup check except where it is what is tried: each real run starts the guard many times.
