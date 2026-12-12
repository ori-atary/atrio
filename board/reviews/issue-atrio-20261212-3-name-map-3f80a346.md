---
brief: atrio-20261212-3
branch: issue/atrio-20261212-3-name-map
head: 3f80a346d6d80924cfda91de6b586b0377250163
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
# Review of the name-map fix at 3f80a346: PASS-WITH-MINORS

Recorded by the TL from the reviewer's own result. Class: fast. One commit on 4ebb8b0: two `history_paths` regexes in
`tools/rename/name_map.json` for the `/atrio` window's audit and record files, and a fixture test.

**Stage 1 passes:** exactly what the brief asks; no record edited, no check logic changed; code class, no governing
path; nothing personal, no machine path, secret or dependency.

**Stage 2 passes.** The worker's reason for regexes holds: `_glob_match` (`tools/rename/rename_lib.py:52-62`) uses
`fnmatch.fnmatchcase`, whose `*` crosses `/`. The regexes are compiled and searched like the existing regex entry
(`:29`, `:66`), anchored, and kept out of subfolders by `[^/]+`. No other `.claude/` file is red or hidden.

## Independent evidence (the reviewer's own, in scratch clones)
- `git merge-tree --write-tree main 3f80a34`: clean.
- On `main`: the name check fails on `.claude/atrio_audit_2026-12-12.md:28` and `:34`; `1 failed, 331 passed`.
- On the merge result: `333 passed`.
- Mutations of the map: dropping either entry, a glob form, widening to `^\.claude/`, dropping `\.md`: each caught.
  Dropping the `$` anchor: not caught (Nice 1).

## Must fix
None.

## Should fix
None.

## Nice to have
1. `tools/rename/test_name_check.py:153-171`: the test does not pin the `$` anchor; a later edit dropping it would
   also exempt `.claude/atrio_audit_x.md.bak`. Fix: add that path to the fixture and to the `live` tuple.

**Not checked:** the full suite on the merge (the merge tool runs it); a case-variant name on a case-insensitive
filesystem; whether `rename.py` should skip these files.
