# Notes: the merge tool

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- `tools/check_parts.py` is loaded in two places: as a plugin inside the merge result's tree, where `tools/signing/` may be missing, and beside the merge tool as the judge. So it loads `sign_turns.py` only in `run_here`.
- A test that hangs on purpose or ends a program from outside asks for `GITHUB_ACTIONS`, not for `ATRIO_PUBLIC_CHECK`: the suite is run with the second one on a desk too.
- A suite with fewer tests than parts is refused: a part with no test ends with pytest's exit 5. A made-up project that holds `tools/check_parts.py` needs at least 12 tests.
- The list of tests is read from what a plain collection prints. So a project whose `conftest.py` prints when pytest is set up is refused in parts: the line counts as a test that did not run.
- The public check is full (three systems) or small (Linux alone). The rule for it stands four times in `check.yml`, since a job's `if` cannot see the matrix; `tools/test_public_check_triggers.py` holds the four equal. It reads the start of the merge commit's message, `Merge `, and the words `on the passing branch issue/candidate-`: a change of `merge_message` is a change of the rule.
- A small run shows nothing of Windows or macOS. Who touches paths or tests that start and end programs writes `[all systems]` in the last commit message of the push. An empty commit cannot ask for it: a push that changes no file starts no run.
- On `main` a commit that begins with `Merge ` and is not the merge tool's own gets a full run as well. Name a commit that joins docs with `origin/main` "Join ...".
- A newer push to a work branch ends the older run, a full one too: a small push after an `[all systems]` one takes its answer away.
- A machine of the check runs two parts side by side in one checkout. A test that is red only beside its neighbour shares something with it: a fixed port, a file in the checkout, a folder under the home folder.
