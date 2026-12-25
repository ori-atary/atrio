# Record of the CEO's /atrio window, 2026-12-25 (the Team Lead may build, further Team Leads may open)

**What the CEO asked for,** in the CEO's words: "Follow <the private page of this window>. No audit." None was made. The
page is the Architect's draft; it is private, so its path is left out here. The window named its four points and asked for
one yes. The CEO chose "Yes, all four points", the tickets (point 4, CEO-46) included.

## What changed

One commit, `c885737d`, five files, exactly the page's lines:

| Point | Files |
|---|---|
| 1. The Team Lead may write code, in a worktree only (CEO-37) | `.claude/atrio.json` (`worktree_code`), `.claude/skills/atrio-tl/SKILL.md` |
| 2. The CTO may write `board/BOARD.md` and `board/PROJECT.md` | `.claude/atrio.json` |
| 3. `/atrio-tl second`, later `third`, opens a further Team Lead with its own state file and seat | `.claude/atrio.json`, `.claude/roleopt.json`, the two Team Lead skills, `.claude/skills/atrio-cto/SKILL.md` |
| 4. The CTO and the Team Lead may write `board/tasks/**` (CEO-46) | `.claude/atrio.json` |

Nothing outside the repository changed. The way back: `git revert c885737d`, then `/atrio-tl` again in the Team Lead's
window.

## The report

**Installed and verified:** nothing by a live observation. No guard refusal was met or provoked here.

**Installed, unverified:**
- The five files equal the page's lines: a script took the lines from the page and stopped at any old line that differed.
- The page's five test files, with the new lines in place: 972 passed, run in six parts side by side.
- `tools/atrio_check.py` with no option: exit 0, no FAIL.
- What will verify the rest: the Team Lead's and the CTO's first writes under the new lines (below), and the first window
  opened with `/atrio-tl second`. No window with a name has run in this repository yet.
- The public check on `c885737d` had not been read when this was written. The full suite was not run here, and no fresh
  reviewer read the change.

**Unavailable:** branch protection was not looked at. **Policy only:** spend, the permission mode, and every rule a main
window keeps by itself.

## Left as it is

- The standard still says "The TL writes no code" (I2). Until the words of 2.10 are in, the CEO's yes to CEO-37 is the
  ground.
- Only `second` and `third` go behind `/atrio-tl`. A ticket's id there comes with T-15.
- If `/compaction-roleopt` or an audit by `/atrio` runs here again, compare these lines afterwards: they may be gone.

## What each role does next

- CEO: type `/atrio-tl` once in the Team Lead's window, without clearing it. Until then the gauge may not find the Team
  Lead's state file.
- CTO: lift the hold on merges (`atrio-20261225-1/cto/18`) once that is done; write one line in `board/BOARD.md` with the
  Edit tool; read the public check on `c885737d`.
- TL, after booting again: make a worktree directly under `.worktrees/` in a call of its own, then show that one code file
  written there passes and the same file in the main checkout is refused.
- Architect: mend `docs/seat-files.md` and `docs/gauge-failures.md`, as the Architect's state file already lists.
