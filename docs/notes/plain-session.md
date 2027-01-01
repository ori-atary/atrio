# Notes: the plain session beside the team (`tools/atrio_plain.py`)

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- Never refuse a bare interpreter name by a permission rule: in Claude Code 2.1.354 `Bash(python *)` refused the interpreter by its full path too. The first two plain sessions could not run one test because of that. The check of the first said "not plain" for another reason, that of the second said PLAIN. So the check counts refused commands, and one that belongs to the session's work is a LOOK.
- The stand-ins for forbidden names are functions and a folder that is first in `PATH`. In two live sessions (2.1.354) both held for what was typed and for what `env` started. Claude Code's shell snapshot sets `PATH` too, and could take the folder away in a later version; then only the functions hold, for typed names and for Bash scripts. So the check judges each command by what came back, and does not trust the stand-ins.
- With a start-up file, Claude Code on Windows sends a very long command back, and the session has to write it into a script first. That costs it a turn or two, and it can't be avoided as long as each command needs a configuration folder of its own.
- The log does not say which instruction files were loaded. After an update of Claude Code, run one short session first, with the question which instruction files, skills and hooks it was given.
- What a reader could tell the two versions apart by: a file's time, its rights, a page that only one side can hold, the task's number in a comment. The first three are made level; the number is told to the Team Lead, because the code is not changed for it.
