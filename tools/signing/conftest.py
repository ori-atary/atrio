"""The signing tests build fixtures through sign_fixture, which refuses a work folder inside the repository's parent.
A clone under the temp folder would make pytest's tmp_path one, so here tmp_path is moved outside that parent, or the
test is skipped with the reason."""
import re
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scratch_dir  # noqa: E402
import sign_fixture as sf  # noqa: E402


@pytest.fixture
def tmp_path(tmp_path_factory, request):
    name = re.sub(r'\W', '_', request.node.name)[:30]
    first = tmp_path_factory.mktemp(name)
    if scratch_dir.usable(str(first / 'x'), sf.REPO):
        yield first
        return
    folder = scratch_dir.scratch_folder('signing-')
    if folder is None:
        pytest.skip("no scratch folder outside this repository's parent folder (a clone under the temp folder)")
    try:
        yield Path(folder)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
