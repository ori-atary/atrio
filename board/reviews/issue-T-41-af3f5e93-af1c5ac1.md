---
brief: T-41
branch: issue/T-41
head: af3f5e93b2be342c820f3b5ea43509c2d2bcd958
round: 1
stage: 2
verdict: FAIL
must_fix: [16, 17]
ceo_only: [16]
reader: af1c5ac15f9044a07
---

The CTO's decision is carried out for hooks and for all settings files, and I could get no value out of those. One of its points is not met: values in a page's header can still show when `own` does not recognise the header. The change also makes `own` name a gauge or a hook where there is none.

**The CTO's three points**
1. **Hooks: met.** Each has its file, event, group and number, a matcher or type only from known words, and whose it is. No word of a command is shown.
2. **Headers: not met** in the case of finding 16. In a normal header, also one with CRLF, only the names of the keys that differ are shown.
3. **Merge tool's reasons: met.** The key and the entry number stand there, and never the value. I tried two faults at once, a wrong range, a wrong flag, a number as the branch and an unknown class.

**Must fix**

16. **`own` shows a header's values when it does not recognise the header** (`_FRONT`, used by `_header`, `_headings` and `_page_hooks` in `skills/atrio/atrio_adopt.py`).
    - **Input:** on 2.10, a `demo-worker.md` with `mcpServers: ... KEY: MADEUPsecret77`, whose first line is `---` with one blank behind it.
    - **Output:** `here:       KEY: MADEUPsecret77  (line 13)`, and in the same way the hook's command. A comment in the header shows as a heading; that part also happens in a page of the project's own, of any kind.
    - **The same with:** a tab behind the dashes, an empty first line, a header that is never closed or is closed by four dashes, and a doubled byte order mark.
    - **Why:** what is not recognised as a header is taken for the page's text, and the text is shown line by line.
    - **It is also silent:** the hook in such a page is not listed. With a page of the project's own, `own` said "none of the six things that are looked for".
    - The last head had this too; I had not tried it. I did not try whether Claude Code reads such headers. The value is shown either way.
    - **Mend:** where the first line that is not empty begins with `---` (a byte order mark aside) and the header cannot be read, show no line and no heading of that page. Say "its header cannot be read, read the page there", and under point 3 that no hook of it was looked at. Test the blank behind the dashes and the missing end.

17. **The word `hooks:` in a description is called a hook, and can be called a gauge** (`_page_hooks`, the second search, and point 4 of `_in_the_way`).
    - **Input:** a role page whose description says "Reads the hooks: all, and the gauge."
    - **Output:** "from line 4: not ATRIO's, read it there" and "4. hook 1 ...: a gauge of its own: two must never run side by side". Both are untrue. The gauge line is new with this change.
    - An agent with "Use for React hooks: useState and a gauge." gets the same. There "arm stops there" is true, since the setup check stops at the word too.
    - `test_the_word_hooks_in_a_roles_description_stops_nothing` looks at point 3 only.
    - **Mend:** for a role page, search only what the check's `_role_front` leaves over, as point 3 already does. Where only the second search finds the word, write "the word `hooks:` stands in its header, read it there", and do not count it for point 4 on the word "gauge" alone. Add points 4 and "settings" to that test.

**Should fix**

18. **`drift` still quotes a value from a damaged `.claude/atrio/roles.json`.**
    - **Input:** an `integration_branch` that the merge tool does not take. The first line then ends in `not 'MADEUPsecret77.lock'`.
    - The decision names only `own`, so this does not break it. But `/atrio` runs both, one after the other, and the reason is the same.
    - **Mend:** name the key only, or let the CTO say that `drift` may show it.

19. **The reason for `records` leaves out one rule** (`_keys_refused`). With `"branch": "issue/x"` it says that the branch must not be the integration branch. That is not the fault here: the merge tool refuses every `issue/` branch. **Mend:** add "nor an `issue/` branch".

**Key results**
1. **The kind in the first lines: true.**
2. **What is its own, everything that would stop a move, nothing written: not true yet,** because of findings 16 and 17. Leaving out the program's name loses nothing that this result needs: the place is exact enough to find the hook.

**The rest of the change**
- **Point 3 is now read with the setup check's own functions,** and a test holds the two against each other in 22 cases. That is better than before, and it found the empty `PreToolUse`.
- **`copy --replace` with a missing or damaged record** now names two ways out. The test takes the way with `--drop-own` to its end.
- **`docs/adopting-existing-roles.md`** says what the decision says. Its sentence "never a value" becomes true with finding 16.
- **The tests' own name for git** is right.
- **Tests that went:** those of the program's name and of reading a header's hooks line by line. They were made in this task, and the code they held is gone.

**Old tests.** Since `main`, still only the one in `skills/atrio/test_atrio_charter.py` was changed. No file outside the area was changed.

**What I tried**
- Nine shapes of a page's header, eight odd configs, and hooks of several types in one group.
- The tests of hooks, headers, settings, points 1 to 6, nothing written, `keep` and `--drop-own`: all green.
- Load: 20,000 files took 1.1 seconds and 900 agents 1.2 seconds.
- Joining with `main` as it is now: no conflict.

**Not checked**
- A live `/atrio` session.
- Linux and macOS, and the result of the public check for this head.
- In this round, I did not break the new code to see its tests turn red.