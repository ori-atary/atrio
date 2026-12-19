"""A scratch folder for the signing tests that the fixture builder accepts.

sign_fixture.check_work_is_safe refuses a work folder inside the repository or inside its parent folder (and the same
for the main checkout, from a worktree). A clone made under the system temp folder (a clone in /tmp on Linux) has the
temp folder as its parent, so pytest's own tmp_path is refused. scratch_folder picks a base outside those folders.
"""
from __future__ import annotations

import os
import tempfile

import sign_fixture as sf


def usable(path: str, project: str) -> bool:
    try:
        sf.check_work_is_safe(path, project)
    except sf.Refused:
        return False
    return True


def candidate_bases() -> list[str]:
    """Where a scratch folder may go, in order: the system temp folder, then other folders a machine has."""
    bases = [tempfile.gettempdir(), '/var/tmp', os.path.expanduser('~')]
    return [b for b in bases if b and os.path.isdir(b)]


def scratch_folder(prefix: str, project: str = sf.REPO, bases: list[str] | None = None) -> str | None:
    """A new folder that the fixture builder accepts, or None when no base qualifies."""
    for base in candidate_bases() if bases is None else bases:
        if not usable(os.path.join(base, 'x'), project):
            continue
        try:
            return tempfile.mkdtemp(prefix=prefix, dir=base)
        except OSError:
            continue
    return None
