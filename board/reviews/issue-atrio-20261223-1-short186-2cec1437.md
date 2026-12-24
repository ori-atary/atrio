---
brief: atrio-20261223-1
branch: issue/atrio-20261223-1-short186
head: 2cec14379676fccd6d7228946bd9c2fe78e7724c
stage: 2
verdict: PASS-WITH-MINORS
must_fix: []
ceo_only: []
---
**Verdict: PASS-WITH-MINORS.** No must-fix.
**Head read:** 2cec14379676fccd6d7228946bd9c2fe78e7724c, against 286f44395ea4e37fa9de354dbc9b6335b97a12ea. The branch has not moved.

**What this change does:** a link counts as the installer's only if its stored target is, as text, what the installer writes for that name. Only such links are remade or removed; others that reach a skill are left and named.
**Stage 1:** pass. No new file or dependency, no more than was asked, and the class is right.

**Your question: does a real older install still work?**
- **Usual user: yes.** I installed with each released installer (v2.6 to v2.8), as a release and from a checkout. With this head I then updated, went back and uninstalled: 12 of 12 clean, no doubtful link. On Windows, other letter case, forward slashes and a trailing slash still count as ours.
- **Now refused (update and way back exit 1, nothing changed):** a config folder first given by its short name or through a link, or a clone first reached through a junction. At the base, the linked-config case still updated and uninstalled.
- **What install says is true and enough.** `--replace` got the linked-config case through; `--old-checkout <other spelling>` got the clone case through.
- **What uninstall says is true but not enough** (Should fix 3).

**Should fix**
1. `install.py`, `uninstall`, `names += [... if n not in names]`: the comparison ignores the system's case rule. Repro on Windows: install, rename `skills/atrio` to `Atrio`, `--uninstall`. It exits 1 with "FAILED: refusing to remove ...\Atrio: it is not a link"; the base exits 0. Our links were gone, but one sorted later would stay until a second run. A user's own `Atrio` link is named twice. Fix: compare with `os.path.normcase`; macOS needs a check that both names are one entry.
2. `plan_install`, `way_past`: for an old-generation link that is the user's own, or ours under another spelling, the first advice no longer works. Repro: `skills/trio` through a user's junction, with the old profile present. The new install refuses and says to run `--uninstall` from the other checkout; that now leaves the link, and the next install refuses again. At the base this worked. Fix: add "or remove the link by hand", also in `docs/adopting.md` and `docs/migrating-to-atrio.md`.
3. `uninstall` output: links that stay are printed under "Removed:" with the same indent, and the leading word "Left" is gone, so they read as removed. It also gives no next step, and `--old-checkout` has no effect there. Fix: start with "Left", and add "remove it by hand if you do not want it".
4. Already so at the base: `--uninstall --dry-run` really removes the links, though the help says "change nothing". Fix it here or put it in the backlog.

**Nice to have**
- A user's link that runs through one of ours is reported as "reaches a skill of ATRIO", but after that uninstall it leads nowhere.
- A link to the whole `skills` folder gets the same "a skill" sentence.

**The request, line by line**
1. Uninstall removes only the installer's links: **met.** Second name, chain and link through ours all stayed; the base removed the chain.
2. Same for remaking and for skills that are gone: **met.** A chain under a skill's name was refused, not remade.
3. Each such link named in one true sentence: **met** for what it is when judged; see Should fix 1 and 3.
4. In doubt, left and said so: **met.**
5. Windows and Linux/macOS: **met on Windows by running; the rest only by reading.**
- Must stay: **met** for all released versions. The install dry run matched the real run. The docs are true, except the advice in Should fix 2.
- Left open: **met.** The choice (stored target, no new file) and its limit are stated.
- The commit message's statements hold where I checked them. No private data or machine path in the diff or message.

**Tests**
- `tools/test_install.py`: 117 passed. With `install.py` undone: 5 failed, 112 passed (the 4 new tests and the changed one).
- `tools/test_docs_release_true.py` and `tools/test_git_env.py`: 77 passed.
- My own scenarios: `<scratchpad>/review186/scen.py` and `scen2.py`, scratch config folders only.

**Assumed:** installs from before the first tag (v2.6) behave like the v2.6 checkout install.
**Not checked**
- Linux and macOS, and symbolic links at all: this account may not create them.
- `tools/test_rehearsal.py`.
- `install.ps1` as a program.
- The real `claude` and Git Bash checks: stubbed in my scenarios.
