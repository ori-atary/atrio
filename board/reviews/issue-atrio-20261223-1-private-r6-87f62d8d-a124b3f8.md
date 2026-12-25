---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-private-r6
head: 87f62d8dd9ffe1d6f17d7ed76ebb4f694986af78
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
reader: a124b3f8418321755
---
**What this change does:** it corrects what the page, two docstrings and the commit message say about objects swapped with `git replace`, and adds a line on shallow clones. Stage 1: pass; right places, class high is right.
**Must fix:** none. The must-fix of 0c225260 is gone: the page, the `_env` docstring and the message now each name the limit. **Should fix:** none.
**Nice to have** 1. `tools/test_premerge.py:201`, `test_the_git_calls_of_the_required_check_read_the_originals`, still claims it for all git calls but tries only plain `git`. A reader who trusts the name believes the old, untrue sentence. Smallest fix: "plain" in the name, at the next change of that file; cost of skipping: small.
**Contract (the mend's four points):** 1 page, met. 2 `_env` docstring in both copies, met; the docstring of `git` also rightly lost "checked". 3 message, met. 4 shallow clone, met.
**Only words changed:** the code of `merge.py` is equal to 0c225260 once docstrings are taken out (compared as syntax trees); the two copies of `merge.py` are equal, and so are those of `premerge.py`. The only other file changed is the page.
**Other sentences:** I searched the docs, both tools and the message; none still says that every read of the check sees originals.
**My scenarios** (made-up repositories, `<scratchpad>/rev-private-r6/mine`): the branch holds "bad", the main checkout swaps in "good", and the check wants "good".
- Check reads the file on disk, or asks plain `git`: refused with and without the swap, both as the default suite and as a project's own `required_check`.
- Check asks `atrio_paths.run_git`: refused without the swap; with it exit 0, and main holds "bad". This is the limit the page now states.
- Shallow, three shapes (only the branch cut; all cut at depth 1; at depth 2): alone "no hit", exit 0; the merge tool refuses, "shares no history". In a whole clone both find the text.
- Shallow, with a merge commit whose other side reaches main: alone "no hit"; the merge tool refuses the merge commit. So "refuses such a branch" held in every shape tried.
**Tests:** `test_premerge -k "replace or graft"`: `10 passed, 67 deselected`; `test_skill_copy` and `test_known_skips`: `11 passed`; the one test that reads the page: `1 passed, 307 deselected`.
**Public record:** no machine path, session id or attribution line in the piece or its message. It joins today's fetched main without conflict (tried in memory).
**Assumed:** the reading of 0c225260 holds for the code, which is unchanged.
**Not checked:** the other tests and the full suite; Linux, macOS and the public run; `--on-github`; tests on the result joined with main; this machine's own list, never opened or used.