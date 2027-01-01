# Notes: the status page (`tools/atrio_status.py`)

- The state "then" is read from the last commit that changed a ticket, for two reasons. The newest commit of all may lie on a merged branch, which holds the tickets as they were when it was cut. And `--first-parent` leaves the line of the work where that line moved forward to a pull request's merge commit. Either way every task finished since would count as finished again. It rests on `board/` being main-only: no branch changes a ticket.
- A task's branch that was just cut has the main line's newest commit. So a sign of life is a commit that the branch holds and `HEAD` does not.
- The program uses functions of `atrio_tasks.py` and `atrio_asks.py` that begin with `_`. Whoever changes one of those runs `tools/test_atrio_status.py` too.
