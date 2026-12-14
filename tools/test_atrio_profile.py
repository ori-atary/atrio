"""The installation profile's values block, from the guard's side (brief atrio-20261215-1).

`atrio_paths.profile_values` reads the block a second time, because the guard's unit cannot import the context
gauge. Both suites run the same sample texts (`skills/compaction-roleopt/test_roleopt_profile_contract.py` holds
the gauge's side); this file checks that the two lists are equal and that both readers give the same values.
"""
import importlib.util
import os
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import atrio_paths as tp  # noqa: E402

GAUGE_DIR = TOOLS.parent / "skills" / "compaction-roleopt"

H = "Values the tools read"
# (name, text, the values the block holds or None, kind): kind is "values", "no heading", "no fence" or "broken".
# The same list as the gauge's side; change a sample in both places.
SAMPLES = [
    ('level 2', f'# P\n\n## {H}\n\n```json\n{{"a": 1}}\n```\n', {'a': 1}, 'values'),
    ('level 1', f'# {H}\n\n```json\n{{"a": 1}}\n```\n', {'a': 1}, 'values'),
    ('level 3', f'### {H}\n\n```json\n{{"a": 1}}\n```\n', {'a': 1}, 'values'),
    ('no space after the hashes', f'##{H}\n\n```json\n{{"a": 1}}\n```\n', {'a': 1}, 'values'),
    ('indented heading and fence', f'  ## {H}  \n\n  ```JSON  \n{{"a": 1}}\n  ```\n', {'a': 1}, 'values'),
    ('crlf', f'## {H}\r\n\r\n```json\r\n{{"a": 1}}\r\n```\r\n', {'a': 1}, 'values'),
    ('a deeper heading does not end the section', f'## {H}\n\n### Detail\n\n```json\n{{"a": 1}}\n```\n',
     {'a': 1}, 'values'),
    ('the first json fence wins', f'## {H}\n\n```json\n{{"a": 1}}\n```\n\n```json\n{{"a": 2}}\n```\n',
     {'a': 1}, 'values'),
    ('a text fence before it is skipped', f'## {H}\n\n```text\nx\n```\n\n```json\n{{"a": 1}}\n```\n',
     {'a': 1}, 'values'),
    ('no heading', '# P\n\n## Machine rules\n\n```json\n{"a": 1}\n```\n', None, 'no heading'),
    ('another heading text', f'## {H} (old)\n\n```json\n{{"a": 1}}\n```\n', None, 'no heading'),
    ('heading but no fence', f'## {H}\n\nProse only.\n', None, 'no fence'),
    ('a sibling heading ends the section', f'## {H}\n\nProse.\n\n## Launch lines\n\n```json\n{{"a": 1}}\n```\n',
     None, 'no fence'),
    ('a higher heading ends the section', f'### {H}\n\n# Other\n\n```json\n{{"a": 1}}\n```\n', None, 'no fence'),
    ('a fence never closed', f'## {H}\n\n```json\n{{"a": 1}}\n', None, 'broken'),
    ('an empty block', f'## {H}\n\n```json\n\n```\n', None, 'broken'),
    ('not json', f'## {H}\n\n```json\n{{"a": 1,}}\n```\n', None, 'broken'),
    ('not an object', f'## {H}\n\n```json\n[1]\n```\n', None, 'broken'),
]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize("name,text,values,kind", SAMPLES, ids=[s[0] for s in SAMPLES])
def test_the_guards_reader_reads_each_sample(name, text, values, kind):
    got, why = tp.profile_values(text)
    assert got == values, name
    if kind == "broken":
        assert why, name
    else:  # no heading and no fence alike: there is no values block, which is not a fault
        assert why is None, name


def test_the_heading_is_the_gauges():
    assert tp.PROFILE_HEADING == _load("gauge_heading", GAUGE_DIR / "roleopt_gauge.py").PROFILE_HEADING


def test_both_suites_hold_the_same_samples_and_both_readers_agree():
    gauge_side = _load("gauge_contract_side", GAUGE_DIR / "test_roleopt_profile_contract.py")
    assert gauge_side.SAMPLES == SAMPLES
    gauge = _load("gauge_contract_reader", GAUGE_DIR / "roleopt_gauge.py")
    for name, text, _values, _kind in SAMPLES:
        assert gauge.profile_block(text)[0] == tp.profile_values(text)[0], name


def test_the_profile_path_follows_the_config_folder_then_the_home(tmp_path):
    cfg = str(tmp_path / "cfg")
    assert tp.profile_path({"CLAUDE_CONFIG_DIR": cfg}) == os.path.join(cfg, "atrio", "LOCAL.md")
    home = str(tmp_path / "home")
    key = "USERPROFILE" if os.name == "nt" else "HOME"
    assert tp.profile_path({key: home}) == os.path.join(home, ".claude", "atrio", "LOCAL.md")
    assert tp.profile_path({key: home, "CLAUDE_CONFIG_DIR": cfg}) == os.path.join(cfg, "atrio", "LOCAL.md")


def test_an_environment_with_no_home_names_no_profile():
    assert tp.profile_path({}) is None
    assert tp.profile_path({"CLAUDE_CONFIG_DIR": ""}) is None
