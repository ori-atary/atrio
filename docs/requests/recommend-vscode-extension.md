# Request: offer ATRIO for VS Code to a project that adopts ATRIO

**Asked by:** the CEO, 2026-12-16. **Kind:** a request for a design, for the CTO to rank and the Architect to shape.
**Status:** proposed. Nothing in the ATRIO repository changes until the CTO decides and the CEO gives his go. This
branch holds only this page: no code, no backlog line. The open questions are at the end.

**Companion request:** the extension's own repository has the other direction, a button that installs ATRIO from
inside VS Code: `docs/requests/install-atrio-button.md` on branch `design/install-atrio-button` of
[ori-atary/atrio-vscode](https://github.com/ori-atary/atrio-vscode) (draft PR 6). This page is ATRIO's side: ATRIO
pointing its users at the extension.

## What the CEO asked for

He was offered four ways to reach people who already use ATRIO, strongest first; the first read: "ATRIO's installer
recommends it: install.py adds the extension to the project's recommended list, so VS Code offers it when they open
the folder." His answer, in his words: "Write installer request".

## What ATRIO does today (read on `main`, 2026-12-16, commit `9cbeec2`)

- **`install.py` never touches a project.** Its docstring: it installs "ATRIO's skills in a Claude Code config
  folder, from a numbered release", and "It never edits an existing profile, settings or hooks". It takes no project
  path. So the installer itself cannot add anything to a project's `.vscode/`. The step the CEO asked for belongs
  where ATRIO first writes into a project: `/atrio`.
- **`/atrio` writes into the project** through its sub-agents and `atrio_adopt.py` (`copy`, `drift`, `arm`,
  `board`). The `board` command already shows the pattern this request needs: "A file already there is kept as it
  is, never replaced", and it "appends the seat files' ignore rule to `.gitignore` when that is missing".
- **`/atrio` ends with a report** (SKILL.md section 6, four parts) and "Then name the launch commands and the one
  decision left, if any." The extension is not mentioned anywhere in it, nor in the README.
- **`.vscode/` is not in any path class.** The governing patterns in `.claude/atrio.json` are `**/.claude/**`,
  `**/.mcp.json`, `**/.worktreeinclude` and `**/.gitattributes`; `.vscode/` is ordinary project code.

## The extension (read on `ori-atary/atrio-vscode` `main`, 2026-12-16)

- **Its ID is `atriostandard.atrio-vscode`**: `publisher` "atriostandard" and `name` "atrio-vscode" in its
  `package.json`, display name "ATRIO for VS Code". The publisher name is assumed: no publisher account exists yet.
- **It is on no gallery.** Its README: "Not on the Marketplace. Install the `.vsix` by hand". It is not on Open VSX
  either.
- **It writes nothing.** Its README: it "writes no file, holds no seat, and sends nothing to a role window by
  itself". It only reads the board, the state files, the seat files and the gauge's state.

## The ask

### Part 1: recommend the extension in the project's `.vscode/extensions.json`

VS Code reads a workspace's `.vscode/extensions.json` and offers to install each ID in its `"recommendations"` list
when the folder is opened. The ask: when `/atrio` sets up or upgrades a project, add `atrio-vscode`'s ID to that list.

Rules proposed for the Architect to weigh:

1. **Merge, never overwrite.** A file that exists keeps every byte; only the one ID is added to `"recommendations"`,
   once. If the ID is already there, nothing changes. If the file holds an `"unwantedRecommendations"` entry for the
   ID, nothing changes and the report says so: the project said no.
2. **Comments.** `extensions.json` is JSON with comments, which Python's `json` cannot read back without losing them.
   A file with comments, or one that does not parse, is left as it is, and the report gives the one line to add by
   hand.
3. **Where it lives.** A new `atrio_adopt.py` command (for example `recommend`), or a step inside `board`, so it is
   mechanical, tested and standard library only, like the rest. Not in a sub-agent.
4. **When it runs.** Mode B (new trio) and section 5 (upgrade), after the CEO's go on the setup page. Mode A (audit)
   lists it as a deviation only.
5. **It is the CEO's choice, shown on the one page.** `.vscode/extensions.json` is usually tracked, so the
   recommendation reaches every collaborator who opens the repository, not only the CEO. The setup page shows the
   change and the CEO can say no (see open question 1).
6. **No `.vscode/` folder yet.** Either create `.vscode/extensions.json` with the one entry, or skip and say so (open
   question 2).

### Part 2: the dependency on publishing

A recommendation only helps once the ID can be found. Until the extension is on the Marketplace (VS Code) and on
Open VSX (the gallery VSCodium and some other VS Code based editors use), VS Code has nothing to install for the
ID. What VS Code shows for an ID it cannot find was not checked for this request.

Publishing is the CEO's step: it needs a publisher account that only he can create, under the name the extension's
`package.json` assumes. So Part 1 should not ship before the extension is published, or should ship switched off
until then (open question 3).

### Part 3: links where ATRIO users already look

- **README:** one line under "Learn more", for example "[ATRIO for VS Code](https://github.com/ori-atary/atrio-vscode):
  see your organisation inside VS Code (experimental)". Until it is published, the link goes to the repository, not
  a Marketplace page.
- **The end of `/atrio`:** one line after the launch commands, naming the extension and where to get it. It is not a
  fifth part of the report: the report's four parts are about what was installed and verified, and the extension is
  neither.
- **atriostandard.com/docs** pulls ATRIO's `docs/` read-only, so a mention in `docs/adopting.md` reaches the site
  with no change on the site's side.

## Public-claims honesty

Every line that ships in ATRIO about the extension keeps to what the extension's README says: experimental, version
0.1.0, it reads and writes nothing, not on any gallery until it is. No platform claim beyond ATRIO's own README
("Windows 11 is the only platform with full tests and real use. On Linux (WSL) the installer and an early test suite
passed once, in December 2026; no role has run there yet. macOS is untested."). The extension's CI runs on Windows,
Linux and macOS, but no real signed-in Claude Code has driven it on macOS. No user counts, no "secure".

## How to test it

- Unit, on a temporary project: no `.vscode/`; an empty `extensions.json`; one with other recommendations; one that
  already has the ID; one with the ID in `"unwantedRecommendations"`; one with comments; one that does not parse. Each
  ends with the expected file, byte for byte, and the expected report line.
- Re-running is a no-op: a second run changes nothing.
- The README and the end of `/atrio` carry no claim the extension's README does not.

## Open questions for the CTO

1. **Opt-in or opt-out?** Add the recommendation by default with a no on the setup page, or only when the CEO says yes?
   It reaches every collaborator of the repository.
2. **No `.vscode/` folder:** create it with the one file, or skip and only print the line?
3. **Before publishing:** hold Part 1 until the extension is on the Marketplace and Open VSX, or build it now behind a
   switch that is off?
4. **Where in the code:** a new `atrio_adopt.py` command, or a step in `board`?
5. **Upgrades:** should section 5 add the recommendation to a project set up before this change, or only new setups?
6. **The extension's ID:** keep `atriostandard.atrio-vscode` as the ID ATRIO writes, or keep it in one place (the
   release notes or a facts line) so a later rename touches one file?
7. **Path class:** should `.vscode/extensions.json` stay ordinary code, or be listed somewhere so a worker does not
   remove the line by accident?

## Non-goals

- No change to `install.py`: it stays machine-only and never touches a project.
- ATRIO does not install the extension, and does not change any VS Code setting. The recommendation is a suggestion
  VS Code shows; the CEO, or a collaborator, decides.
- No change to any guard, invariant or the report's four parts.

## The backlog line asked for

Proposed for the CTO, who issues the number and the rank (STANDARD §13 rule 2, §14 rule 2):

| # | P | Item | Size |
|---|---|---|---|
| (next) | (CTO) | **Offer ATRIO for VS Code** (the CEO, 2026-12-16; this request): `/atrio` merges the extension's ID into `.vscode/extensions.json`, never overwriting; one line on it in the README and at the end of `/atrio`. Depends on the extension being published. | S |
