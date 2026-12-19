"""Collection rule for the suite: a test marked `needs_claude` needs the Claude Code program, signed in.

Such a test is skipped when the program is not on PATH, and always when ATRIO_PUBLIC_CHECK is set (the public check in
.github/workflows/check.yml sets it: a runner has no signed-in session). Nothing else is skipped here: a test that
fails on a runner is a finding, not a skip.
"""
import os
import shutil

import pytest

_PROGRAM = "claude"


def pytest_collection_modifyitems(config, items):
    if os.environ.get("ATRIO_PUBLIC_CHECK"):
        why = "needs a signed-in Claude Code session; the public check runs on a runner with none (ATRIO_PUBLIC_CHECK is set)"
    elif shutil.which(_PROGRAM) is None:
        why = "needs the Claude Code program on PATH, and it is not installed on this machine"
    else:
        return
    skip = pytest.mark.skip(reason=why)
    for item in items:
        if "needs_claude" in item.keywords:
            item.add_marker(skip)
