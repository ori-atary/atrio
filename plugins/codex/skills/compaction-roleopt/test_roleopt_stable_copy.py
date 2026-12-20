"""The gauge's stable copy: a plugin install's own folder moves on every update, so its hooks name a copy in the
profile folder that does not (`stable-copy`, /compaction-roleopt section 2)."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / 'roleopt_gauge.py'


def run(cfg: Path) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, CLAUDE_CONFIG_DIR=str(cfg))
    return subprocess.run([sys.executable, '-I', str(SCRIPT), 'stable-copy'], env=env, capture_output=True, text=True,
                          check=False)


def test_it_copies_the_gauge_and_prints_the_path(tmp_path: Path) -> None:
    done = run(tmp_path)
    dest = tmp_path / 'atrio' / 'gauge' / 'roleopt_gauge.py'
    assert done.returncode == 0, done.stderr
    assert done.stdout.strip() == str(dest).replace(os.sep, '/')
    assert dest.read_bytes() == SCRIPT.read_bytes()


def test_it_replaces_an_older_copy_and_keeps_the_path(tmp_path: Path) -> None:
    dest = tmp_path / 'atrio' / 'gauge' / 'roleopt_gauge.py'
    dest.parent.mkdir(parents=True)
    dest.write_text('# an older release\n', encoding='utf-8')
    done = run(tmp_path)
    assert done.returncode == 0, done.stderr
    assert dest.read_bytes() == SCRIPT.read_bytes()
    assert not (dest.parent / 'roleopt_gauge.py.tmp').exists()


def test_the_copy_runs_as_the_gauge(tmp_path: Path) -> None:
    run(tmp_path)
    dest = tmp_path / 'atrio' / 'gauge' / 'roleopt_gauge.py'
    env = dict(os.environ, CLAUDE_CONFIG_DIR=str(tmp_path), ROLEOPT_STATE_DIR=str(tmp_path / 'state'))
    done = subprocess.run([sys.executable, '-I', str(dest), 'prompt'], input='{}', env=env, cwd=str(tmp_path),
                          capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stderr
