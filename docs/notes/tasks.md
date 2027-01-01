# Notes: the tickets' program

- `tools/atrio_status.py` and `data` read branches by one rule, `task_of` in `tools/atrio_tasks.py`. Whoever changes it runs `tools/test_atrio_status.py` too.
- In a reader's transcript (Claude Code 2.1.354) the note that wakes it when its own command ended looks like a message. Only `origin.kind: task-notification` tells them apart (`is_message` in `tools/record_review.py`).
- `data` calls git four times for the whole project, and a test counts them: a view asks often, and here one call takes half a second while tests run.
- `data` takes `_label`, `_lock` and `_HELD` from `tools/merge.py` so that there is one lock. `RunLock(repo)` itself would be a fifth call of git, and `release` empties the file.
