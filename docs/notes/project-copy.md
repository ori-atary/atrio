# Notes: the copy that `/atrio` puts into a project

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- The list of files stands twice, in `UNIT` of `skills/atrio/atrio_adopt.py` and of `tools/atrio_check.py`; a test holds them equal. A program added there also needs its copy in `skills/atrio/tools/`, made anew after each change in `tools/`.
- A program that travels must set `sys.dont_write_bytecode` before it imports a neighbour, or it leaves `__pycache__` in the project.
- `atrio_meeting.py` reads `records` by itself, because it must run where nothing else of ours is. If `records_place` in `atrio_paths.py` changes, `_board` changes with it.
- A project's record from before 2.10 has no `rules` key. That is no fault: `drift` and the check say so in a line.
- In a project the copy lies under `.claude/`, so the merge tool checks its characters there; in `tools/` here it does not. A program that travels stays inside the tool's default allowed text, and other signs are written as escapes. A test holds it.
