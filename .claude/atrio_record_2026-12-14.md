# Record of the CEO's /atrio window, 2026-12-14 (backlog items 65, 66, 12(b) and the CLAUDE.md install line)

Written by the window itself before it closes, so that no role has to rebuild it from evidence. The three role windows
were open throughout. The CTO's window gets this file's path in one line.

## What the CEO asked for, in the CEO's words

- The CEO typed `/atrio` in this repository. While this window was reading, the CEO added: "Apply backlog items 65
  and 66, the CLAUDE.md install line, and item 12's VS Code panel steps into my machine profile, as listed in
  board/BACKLOG.md."

The ask named four items, so this window ran no inventory or audit of its own. The CEO's words above are the go for
the CEO-gated `CLAUDE.md` and the governing TL skill.

## What this window did

1. **Read** the standard, the installation profile, the backlog rows of items 12, 65 and 66, and their sources:
   - the Architect's consult `docs/consults/atrio-20261214-1-tl-1.md`, section 2a;
   - `docs/merge-tool.md` ("Record formats");
   - `docs/releases.md` ("This machine");
   - lane 2's file of brief `atrio-20261214-2`;
   - the panel decision `board/decisions/2026-12-12-vscode-panel-roles.md`;
   - the panel rows of `docs/harness-facts.md`.
2. **The hold.** This window asked the TL to hold merge runs (`atrio-window-20261214/1`). The TL stopped lane 3's
   chained run and let lane 1b's run finish (merged at `f5bf3ef`, `2891 passed, 3 skipped`). It then answered "held".
   Nothing tracked was changed until then.
3. **Backups** of all four files, made before any change, in the private installation folder, outside the
   repository (`backup-20261214-atrio-window/`, with the base commit beside them).
4. **Item 66,** in `.claude/settings.local.json`, which git ignores:
   - each of the four gauge hook commands now runs `skills/compaction-roleopt/roleopt_gauge.py` from the main
     checkout, where it went through the user skills link before;
   - the diff against the backup is those four lines and no other, with the file's CRLF line ends kept;
   - the file is valid JSON and still ignored by git;
   - the old four lines are the backup, which is the way back.

   Today the link and the checkout lead to the same file, so nothing behaves differently until the link moves.
5. **Item 12(b),** in the private installation profile:
   - the launch table gains a VS Code panel column (`/model <the seat's model>`, then the role command);
   - a three-step panel recipe;
   - the settings it rests on, read this day in the user settings and the VS Code settings: `autoCompactWindow`
     650000 for both seat models, and the panel starting in `bypassPermissions`;
   - what is proven, and item 12(a) as not yet seen.

   The adoption docs' half of 12(b) is docs-class, so it is the Architect's and was not touched here.
6. **Item 65 and the install line,** one commit on `main`:
   - **The TL skill:** a review record opens with the merge tool's front matter, and a record without it is no
     verdict.
   - **`CLAUDE.md`:** the installer installs a numbered release. It links the checkout only with
     `--from-checkout` or while no tag exists. A plain run moves a live link once a tag exists, so the move goes by
     `docs/releases.md`. This repository's role windows run the gauge from the main checkout.

   Only those two paths are in the commit. Other roles' uncommitted files in the shared checkout were left as they
   were.
7. **Checks:**
   - `tools/test_atrio_governing.py`, `test_atrio_check.py`, `test_atrio_paths.py` and `test_merge_config.py`, which
     read the real governing files: `692 passed in 304.96s`;
   - `tools/test_merge.py` and `tools/test_atrio_guard.py` use fixtures only (checked by reading them), so the full
     suite was not run, which kept the hold short.

## The files, and their commits

| File | Change | Commit |
|---|---|---|
| `.claude/skills/atrio-tl/SKILL.md` | the review record's front matter (item 65) | `63c4c13` |
| `CLAUDE.md` | the install line (with item 66) | `63c4c13` |
| `.claude/atrio_record_2026-12-14.md` | this record | its own commit, the next on `main` |
| `.claude/settings.local.json` (ignored) | the four gauge hooks run the main checkout's gauge (item 66) | none; backup in the private folder |
| the private installation profile | the panel column and recipe (item 12(b)) | none; backup in the private folder |

## The report's four parts

- **Installed and verified:** nothing new. This window saw no refusal that begins `atrio guard:`, and holds no seat.
- **Installed, unverified:**
  - the re-pointed gauge hooks: a role window's next prompt runs them from the new path. The TL is asked to confirm
    with the gauge's `status` from its shell after its next prompt;
  - the TL skill's new line: the TL reads it at its next boot, and the next review record shows it;
  - the panel recipe: the next role window opened in the panel. Item 12(a), the sub-agent guard from a panel
    window, is seen in a TL panel window's first lane.
- **Unavailable:** branch protection, since no host tool is installed here; CI, not built yet.
- **Policy only:**
  - spend (I7);
  - the same permission mode in every role window;
  - every rule a main window with no role keeps by itself.

## Left undone, and why

- **`/compaction-roleopt` was not run.** Its install step writes the gauge's path as "beside this file", that is,
  through the skills link. Run here, it would undo item 66. That is also a finding (below).
- **The full suite:** see "Checks".
- **The v2.3 tag:** item 66 no longer blocks it. The tag is the CTO's act on the CEO's go (`docs/releases.md`).
- **The v2.5 follow-up** that the CTO asked this window to stay open for: §14 in the three skills' reading lists, and
  the P0 to P3 meanings in the profile. The CEO was told; it waits for the next `/atrio` window unless the CEO kept
  this one open.

## Findings, for the CTO to rank

1. **`/compaction-roleopt` undoes item 66 when run here.** After the skills link names a release, a run of
   `/compaction-roleopt` in this repository would write the release's gauge path back into the four hooks
   (`skills/compaction-roleopt/SKILL.md`, section 2, step 2: "<absolute path of roleopt_gauge.py>"). Its "merge,
   never replace" wording does not say which of two paths wins. One line in that CEO-gated skill, or a note in this
   repository's profile.
2. **The TL skill is 90 lines,** against the standard's "about 80" (§11). Item 65 added one line. Shortening it is
   for the next audit, with options for the CEO.
3. **One untracked image file** is still in the main checkout's root, as in the record of 2026-12-13. This window
   left it untouched.

## What each role does next

- **No role types its role command because of this window.**
- **TL:**
  - merges resume on this window's release (`atrio-window-20261214/2`);
  - after its next prompt, run the gauge's `status` from the shell and report that a hook ran;
  - read the new review-record line at the next boot.
- **CTO:**
  - mark items 65, 66 and 12(b) done in the backlog, and record the CLAUDE.md line;
  - rank the findings;
  - the v2.3 tag is now the CEO's go away.
- **Architect:** the panel recipe into the adoption docs (item 12(b)'s second half). `docs/releases.md` step 1's
  precondition is now met.

## Messages this window sent

- `atrio-window-20261214/1` to the TL: hold merges. The TL answered "held".
- To the CTO: `seat/cto/9` was answered, naming this window's four items. A second reply said that keeping the
  window open for v2.5 is the CEO's call.
- `atrio-window-20261214/2` to the TL (release) and the record's path to the CTO: sent after this record's commit,
  so their acks are not recorded here.

## Honest misses

1. The first edit of the local settings used `sed`, which dropped the file's CRLF line ends (57 lines differed).
   The diff count caught it. The file was redone from the backup with a byte-exact replace (4 lines) before anything
   read it.
