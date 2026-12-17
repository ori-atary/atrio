# Record of the CEO's /atrio window, 2026-12-17 (five visible characters join the allowed text)

Written by the window itself before it closes. The CTO's window gets this file's path in one line.

**The short version:** the five characters are in, and the merge tool's text check passes. **Lane G2's merge will still
be refused if it is retried as it is:** a test in the suite pins the old set of characters, and the merge tool runs the
suite on every merge. One reviewed line in `tools/test_atrio_governing.py` clears it ("What each role does next").

## What the CEO asked for, in the CEO's words

> Add exactly five code points to allowed_text.chars in .claude/atrio.json: 00B7, 2500, 2502, 2514, 251C. Nothing else.
> The reason and my decision are in board/decisions/2026-12-17-allowed-text-five-characters.md. Confirm that README.md
> and docs/vision.md then pass the merge tool's text check, commit, push, and write the window's record.

"Nothing else" was kept: no other setting, file or test was changed, apart from this record.

## What this window did

1. **Read** the standard (v2.6), the installation profile, the decision, the config, the text check in
   `tools/merge.py`, the tests that name `allowed_text`, `docs/merge-tool.md`, and G2's lane file.
2. **Changed one line** of `.claude/atrio.json`: `chars` gains `00B7`, `2500`, `2502`, `2514` and `251C`. Compared as
   parsed JSON with the version before: exactly those five added, none removed, and every other key the same.
3. **Checked** (the section below), committed that one file and pushed it. The uncommitted work of the CTO and the TL in
   the main checkout was left as it was.

| File | Change | Commit |
|---|---|---|
| `.claude/atrio.json` | five code points in `allowed_text.chars` | `1821d1c` |
| `.claude/atrio_record_2026-12-17.md` | this record | its own commit, the next on `main` |

Nothing outside the repository was changed, so there is no backup. The way back is a revert of `1821d1c`.

## The checks

- **The merge tool's own text check** (`check_invisible_text`, called on the main checkout's index):
  - with the old config: 2 refusals, `README.md` (6 characters) and `docs/vision.md` (72 characters);
  - with the new config: 0 refusals. Both files still class as CEO-gated, and neither holds a character outside the set.
- **The setup check,** `tools/atrio_check.py` with no option: exit 0, every line `ok`.
- **The tests marked `real_checkout`:** `32 passed`. Before the change, one of the 32 failed on `main` for this same
  reason (`test_the_renamed_tree_stays_inside_the_allowed_text`).
- **`test_atrio_governing.py`, `test_merge_config.py` and `test_atrio_paths.py`:** `1 failed, 632 passed`. The failure is
  `test_allowed_text_is_the_rulings_set` (`tools/test_atrio_governing.py:479`), which compares the config with the six
  characters of the first ruling, written out in the test.
- **The way forward, tried in a scratch clone** of `main` at `1821d1c` merged with G2 at `5d3d2dad`:
  - the text check finds nothing;
  - as it stands, `test_atrio_governing.py` gives `1 failed, 396 passed`, the same one test;
  - with the five characters added to line 479, `test_atrio_governing.py` and `test_atrio_check.py` give `545 passed`, and
    the `real_checkout` tests `32 passed`.

**Not run:** the full suite, and the merge tool itself. The other test files read a fixture config, not this one.

## The report's four parts

- **Installed and verified:** none. No merge has run through the tool since the change.
- **Installed, unverified:** the wider set. The text check passes when called by hand; the first merge through the tool
  verifies it.
- **Unavailable:** nothing new.
- **Policy only:** nothing new.

## Left undone, and why

- **The pinned test.** It is a code-class file, outside what the CEO asked for, and code goes through a branch and a
  review. The config had to land first in any case: while the text check refused, no branch could merge, the one that
  fixes the test included. Until that branch merges, `main` has this one failing test.
- **`docs/merge-tool.md`,** "The allowed text", is untrue now (the Architect's, below).

## Findings, for the CTO to rank

1. **A change to `allowed_text` always leaves a failing test on `main`.** The config changes in the CEO's window and the
   test that pins it changes on a branch, so the two can never land together. Neither the decision nor the two views
   it chose between named the test. It belongs beside item 92: either the test stops writing the set out, or the
   `/atrio` skill tells the window to look for tests that pin a setting before it changes it.

## What each role does next

- **The CEO:** close this window. Nothing to decide here.
- **CTO:**
  - keep the hold `atrio-20261215-1/cto/5` on G2's retry until the test line is dealt with. The window has pushed, which
    was the hold's condition, but a retry now would spend a full suite run and be refused;
  - choose the road for the line with the TL. Two work:
    - **a small lane of its own, merged first:** G2 then retries at the same head, and its verdict still holds. It costs
      a short review and a second full run of the suite;
    - **a fold into G2:** one run of the suite, but a new head, so a fresh reviewer reads the delta;
  - rank the finding, and commit the records that were waiting for this window.
- **TL:** build the line on the CTO's word. The change is `tools/test_atrio_governing.py:479`: add `"00B7"`, `"2500"`,
  `"2502"`, `"2514"` and `"251C"` to the list. The copies of the old set in `tools/merge.py` (the default when the key is
  absent, for adopters too) and in `tools/test_merge.py` (a fixture) do not read this config and stay.
- **Architect:** `docs/merge-tool.md`, "The allowed text": the set this repository uses is now eleven characters, the
  built-in default is still the first six, and `main` passes the text check again.

## After the report: the token envelope in the project profile

The window was still open when the CTO window sent it a second task: name the standing token envelope in
`.claude/atrio/PROFILE.md`. The decision file quotes the CEO on it ("Theres a live atrio window, can you hand him that
task?", `board/decisions/2026-12-17-standing-token-envelope.md`, `46f51bc`).

- **The go.** A message from a role is not the CEO's word in this window, and this change widens the authority of the
  seat that sent it. So the window wrote nothing, showed the CEO the limits, said that the CTO had chosen the figures,
  and gave the exact paragraph. The CEO answered here:

  > Yes

- **The change:** one paragraph, "Token envelope", before "Hard rules", word for word as approved. Commit `b83037d`. It
  copies no figure, because they step down each week; the decision file is their one home.
- **Checks:** the profile holds no character outside the allowed text; the `real_checkout` tests give `32 passed`;
  `test_atrio_governing.py` gives `1 failed, 396 passed`, the same pinned test as above, which brief
  `atrio-20261217-1` is fixing.
- **Its strength:** policy only. No mechanism measures or stops spend (STANDARD §2, I7).
- **Not done here:** STANDARD §10's general sentence, which goes through brief `atrio-20261216-2`, lane S. Until it
  merges, §10 as written still sends most raises to the CEO, and the decision is what answers them in advance.
- **Next, the CTO:** the profile's half of backlog item 93 is done. When §10 carries the rule, the paragraph's last
  sentence is out of date, and a later `/atrio` window removes it.
