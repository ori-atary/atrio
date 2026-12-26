# Path classes

`tools/atrio_paths.py` is the one place that decides whether a repository path is governing, CEO-gated, code or docs;
the role guard and the merge tool both import it. Its docstring is the contract.

**Named limit.** A name outside the plain set is classed governing, never guessed at. The plain set is printable
ASCII, none of `: < > " | ? *` and no backslash or `~`, with no empty or `.` segment and no segment ending in a dot or
a space. A name whose first segment is `.worktrees` is governing too. An honest name outside it, such as an editor
backup ending in `~` or a name with a non-ASCII letter, cannot merge through the merge tool, which always refuses
governing: it needs a rename or the CEO's `/atrio` window. The guard behaves the same way, so a role's write to such a
name is refused. No name in this repository's history falls outside the set.

**Where a path lies.** A disk path inside a worktree, `.worktrees/<slug>/<name>`, is classed by the name inside, so the
class alone does not tell a worktree from the main checkout. `place(path, root)` gives the slug beside the name, and
the `.worktrees/<slug>` folder the name was read from. There is a slug only for a real worktree one level deep: the
folder under `.worktrees` (exact case) holds a `.git` file, and no folder between it and the target holds a `.git` of
its own. It follows links first, reads each name in the disk's own letters (on a disk that folds case, `.WORKTREES/x`
and `.worktrees/x` are one folder), looks at the disk without starting git, and gives none where it cannot look. The
role guard reads the slug for `worktree_code` (`docs/atrio-guard.md`), the one rule that differs between the two places.

**A place that is not known.** Below `.worktrees/`, a path with no slug keeps its whole name, prefix included
(`.worktrees/a/b/docs/x.md`), and that name is governing: a checkout can lie at any depth, so the name inside it is not
known. That holds for a worktree made deeper, one inside another, a repository or a submodule inside a worktree, a
folder with no `.git` file, and a worktree that is not made yet. `unsure(name)` tells such a name; the guard refuses it
with a reason of its own. `.worktrees/<slug>` itself, with nothing after it, is such a name too; only the guard's scan of
shell commands lets it pass, so that a worktree's folder can be removed.

A linked worktree that lies in the main checkout but not below `.worktrees/` is such a place too. A name in it shows
where the worktree begins by an empty segment (`docs/in//x.md`), which makes it governing. A folder there with a
`.git` counts as one, unless it is known as a repository of its own: its `.git` is a plain folder, or it leads (a file,
a link or a junction) to a git directory that is there, is a whole repository's and is not the main checkout's. What
lies in the main checkout's git directory is the main checkout's, except the submodules' git directories in its
`modules/`. What the guard cannot follow counts as not known, and a network or device name in a `.git` file is told by
its text, never looked at. A small cost: a worktree of another repository counts too. A submodule and a separate
repository keep their files' plain names (`docs/in/x.md`) and are classed by them.

`place_into(path, root)` gives the name a file put into a folder would have, without the file's own part. The guard's
shell scan asks it, for a command that names only the folder (`cp x.md docs/in/`), whether the checkout is known.

A worktree the harness makes, `.claude/worktrees/<name>/`, is one of these. Its names are governing in any case, so
for most writers nothing differs; a sub-agent whose `no_write` leaves out `governing` is refused there too.

**Git control files and case.** A name with a `.git` segment anywhere is governing. A name whose last segment is
`.gitattributes`, `.gitignore` or `.gitmodules` is never docs; by the module's own rule it classes code, so it needs
a review. A config can class it higher: this repository's lists `**/.gitattributes` as governing since 2026-12-12,
so here `docs/.gitattributes` is governing and `docs/.gitignore` is code (tested that day). The docs class
matches with exact case, because on a case-sensitive file system `DOCS/` is another folder: `DOCS/x.py` and
`Notice` class code, while `NOTICE` is docs. Governing and CEO-gated stay case-insensitive: since 2026-12-16
(backlog item 75) `README.md` and `docs/vision.md` are CEO-gated here, and so are `README.MD` and `DOCS/vision.md`
(run that day through `classify` on this repository's config). Through the guard, a role's write to `Notice` is
therefore code, not docs.

**Allowlists match with exact case.** A list that grants a write (a role's `write_allowlist`) is matched with exact
case, so `Board/x.md` is not `board/**`. Lists that protect fold ASCII case: governing, CEO-gated and code, and a
worker's record folders. The docs class is the exception named above: it lets a change through without a review,
so it is matched with exact case, as a grant is.
