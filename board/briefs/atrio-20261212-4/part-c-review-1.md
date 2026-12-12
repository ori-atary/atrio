# Review of part C (the governing patch, prepared) round 1: FAIL

Recorded by the TL from the reviewer's own result (Opus, a model other than the worker's). Class: high-assurance.
Kept in the brief's folder, not in `board/reviews/`: part C is not a branch, and the merge tool reads that folder.

**Files read (sha256):** `part-c.patch` `4a1627fd9941a88786a0a108f969f02b758428408b1ccee14b81530e66bde766`,
`APPLY.md` `e02800beb71c2e872382e6786743152c5ba4b4baca19479f5a7b72a999616e20`, `part-c-drill.sh`
`2120ddda272ebdca56a53ea5a5b285b0ee51eb01e2b56ceebf34f961c2cdd659`. Base 878dd78. Tested with lane A at 3d59155b,
B at 36f2557, S at c3b1cbe.

**The patch itself is sound.** It touches four files only: `.claude/settings.json` (`subagent` to `session`) and
the three role skills' boot words. No config key changes, and everything before `## Boot` is byte for byte the same,
so the skills' hook lines are unchanged. The boot words match lane A's refusals. The one harness claim (a resume
drops a skill's hooks) is backed by `docs/harness-facts.md`. No machine path or personal data. Stage 1 passes.

## Must fix
1. `APPLY.md:56-60`, `:76-77`, `:30-34`, `:113`: **the patch goes live before the drill.** A settings edit takes
   effect in a running session (`docs/harness-facts.md`, from the docs). So `git apply --index` in the live main
   checkout switches every open window at once, and the offline drill runs after that. "Read when a window starts" is
   wrong. The precondition needs drill results that only exist after the apply. Applied without lane A, every call
   in every window, Read included, fails closed with the usage error (reproduced). Fix: clone the main checkout to
   scratch, apply there, run the drill on the clone, and only then apply live. Drop the wrong claim and cite the row.
2. `APPLY.md:80-83`: **the live drill takes a seat from a working role window.** With lane B merged, a new window
   typing a role command moves the real holder into `replaced`, and both hooks then refuse it. Its boot would also
   send false check-ins. Fix: have the already-open role windows repeat their boot's guard test instead of claiming
   anything.

## Should fix
1. `APPLY.md:50-52`, `:120`, `:126`: with `core.autocrlf=true` and no `.gitattributes`, the checked-out copy of the
   committed patch gains CRs. It hashes to `f34ff089...` and does not apply, which breaks step 2 and the undo. Fix:
   extract the committed bytes with `git cat-file blob <commit>:board/briefs/atrio-20261212-4/part-c.patch`, and
   use that copy everywhere.
2. `APPLY.md` against the CTO's `board/briefs/atrio-20261212-4/atrio-window.md`: they give a different order, and
   the CTO's step 6 changes `.claude/atrio.json` (`.github/**`), which breaks `APPLY.md`'s "exactly the four files"
   check. Fix: `APPLY.md` is the detail of that file's patch steps, and its file check compares the part C commit
   only.

## Nice to have
- `part-c-drill.sh:24`, `:29`, `:36-37`, `:50`: assert the governing-path reason and the exit codes, not only the
  prefix.
- `docs/atrio-guard.md:16-19` and "Locked out" become untrue after the apply: for the Architect.
- `APPLY.md:129`: the `disableAllHooks` road has a live test (facts page, 2.1.345). Point to "Locked out".
- `APPLY.md:57`: use `git diff --cached --name-only`. `APPLY.md:35-36`: check the lanes with
  `git merge-base --is-ancestor <head> HEAD`.
- The boot words' "Either one refuses ... any call while another session holds your seat" (patch :29-31, :68-70,
  :107-109): the `session` hook refuses only a session in `replaced`, and only its writes, spawns, messages, merges
  and pushes. Say each hook's part precisely.
- `APPLY.md:56-98`: the patch sits staged in the shared index from step 4 to step 9; one sentence on why roles'
  `git commit -- <paths>` keeps it out of their commits.

## Independent evidence (the reviewer's own, outside the repository)
- Apply and undo in a clone with CRLF working files: `--check` and the apply exit 0 and stage exactly the four
  files; the reverse apply restores every file byte for byte. The drill gives ALL PASS.
- The targeted tests: 1583 passed.
- The reviewer's own inputs to the patched hook:
  - a replaced holder's docs write and `git push` are refused with "(session) this window no longer holds the tl
    seat";
  - the `/atrio` window with no seat may write `.claude/settings.json`, run `git apply` and push;
  - an empty seat file gives the named refusal to a Bash call, while Read passes and a sound holder keeps working;
  - a session that holds two seats is refused, with both seats named.
- A stale interpreter variable exits 2 both before and after the patch: no new exposure.
- The patch without lane A: every call fails closed. The line-ending copy does not apply.

**Not checked:** live harness behaviour (an open window picking up the hook, two denials on one call, `--resume`);
the full suite; the final merged `main`; Linux.
