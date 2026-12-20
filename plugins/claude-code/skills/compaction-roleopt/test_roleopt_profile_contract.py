"""The values block's grammar, from the gauge's side (brief atrio-20261215-1).

The installation profile's values block has two readers: this gauge (`profile_block`) and the guard
(`tools/atrio_paths.py`, `profile_values`), which cannot import the gauge. Both suites run these same sample texts;
`tools/test_atrio_profile.py` holds the same list and checks that the two are equal and that both readers agree.
Change a sample in both places.

    <full-path python> -m pytest test_roleopt_profile_contract.py -q
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

SCRIPT = str(Path(__file__).resolve().parent / 'roleopt_gauge.py')

H = 'Values the tools read'
# (name, text, the values the block holds or None, kind): kind is "values", "no heading", "no fence" or "broken"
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


def gauge():
    spec = importlib.util.spec_from_file_location('roleopt_gauge_contract', SCRIPT)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize('name,text,values,kind', SAMPLES, ids=[s[0] for s in SAMPLES])
def test_the_gauge_reads_each_sample(name: str, text: str, values: object, kind: str) -> None:
    got, why = gauge().profile_block(text)
    assert got == values, name
    if kind == 'values':
        assert why == ''
    elif kind == 'no heading':
        assert why == 'no block'
    else:  # the gauge says the same for a section with no fence and for a broken block
        assert why and why != 'no block'
