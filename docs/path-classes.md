# Path classes

`tools/atrio_paths.py` is the one place that decides whether a repository path is governing, CEO-gated, code or docs;
the role guard and the merge tool both import it. Its docstring is the contract.

**Named limit.** A name outside the plain set is classed governing, never guessed at. The plain set is printable
ASCII, none of `: < > " | ? *` and no backslash or `~`, with no empty or `.` segment and no segment ending in a dot or
a space. A name whose first segment is `.worktrees` is governing too. An honest name outside it, such as an editor
backup ending in `~` or a name with a non-ASCII letter, cannot merge through the merge tool, which always refuses
governing: it needs a rename or the CEO's `/atrio` window. The guard behaves the same way, so a role's write to such a
name is refused. No name in this repository's history falls outside the set.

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
