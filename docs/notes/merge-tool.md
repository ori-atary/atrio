# Notes: the merge tool

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- `tools/check_parts.py` is loaded in two places: as a plugin inside the merge result's tree, where `tools/signing/` may be missing, and beside the merge tool as the judge. So it loads `sign_turns.py` only in `run_here`.
- A test that hangs on purpose or ends a program from outside asks for `GITHUB_ACTIONS`, not for `ATRIO_PUBLIC_CHECK`: the suite is run with the second one on a desk too.
- A suite with fewer tests than parts is refused: a part with no test ends with pytest's exit 5. A made-up project that holds `tools/check_parts.py` needs at least 12 tests.
- The list of tests is read from what a plain collection prints. So a project whose `conftest.py` prints when pytest is set up is refused in parts: the line counts as a test that did not run.
