# Lane R report: brief atrio-20261215-2 (the CEO's new README; the old one moved to docs/vision.md)

Branch `issue/atrio-20261215-2-readme`, from main at `a289abd`. Main had not moved at the last fetch (checked again
before the final push). The standard's first line on the branch and on `origin/main` reads "v2.5, in force since
2026-12-14", so the badge's "v2.5" is right as it stands.

Commits, in order: `bea7cff` the move (git sees a rename, 44 changed lines), `0969f53` the new README and the logo,
`ef131ea` the pointers, then this report.

## 1. `docs/vision.md`: proof that only the three allowed changes were made

Command: `git diff -M a289abd HEAD -- README.md docs/vision.md`, with the changed lines filtered. Every changed line
falls in one of these classes, and no other line differs (23 added, 21 removed in `bea7cff`: the 21 removed lines are
the 15 link lines and the 6 picture lines, re-pointed; the 2 extra added lines are the note and its blank line):

| Class | Lines | Change |
|---|---|---|
| The note at the top | 1-2 | one line: "This was the README until the short README replaced it. It is kept here whole, as the long form of why ATRIO exists and how it works." |
| Relative links | 15 lines (old numbers 16, 17, 25, 61, 111, 112, 131, 182, 184, 445, 484, 555, 682, 769, 771; 131 and 484 hold two links each) | `skills/...` and `LICENSE`, `NOTICE` gain `../`; `docs/x.md` becomes `x.md` |
| `<picture>` paths | 6 (organisation, work-flow, context-lifecycle: the `srcset` and the `src` of each) | `docs/diagrams/...` becomes `diagrams/...` |
| In-page anchors | 0 changed | `#getting-started`, `#the-organisation`, `#persistence-and-context-management`, `#known-limitations` stay and resolve (section 5) |

Machine proof: a script read `a289abd:README.md` and `HEAD:docs/vision.md`, dropped the note's two lines from the new
file, undid the re-pointing (strip `../`, add `docs/` back on every relative link, `src` and `srcset`) and compared: the
two texts are identical (`IDENTICAL after undoing the re-pointing: True`).

The logo and badges block at the top is untouched, apart from the two badge links that are relative (`../skills/...`,
`../LICENSE`). The two absolute image URLs (the logo attachment and the lifecycle picture) are unchanged.

## 2. `README.md`: what differs from the CEO's draft

I made two edits and no wording correction. The brief says the CEO's words are his and that where wording is a
choice I offer both and do not pick. Every correction below is a choice of wording, so the draft's words stay in the
file and the options are here.

| # | Edit | Draft's words | New words | Evidence |
|---|---|---|---|---|
| E1 | Logo path (the brief's placeholder) | `src="LOGO"` | `src="docs/assets/atrio-logo.png"`, width 200 as the draft has it | the picture is copied byte for byte: `cmp` against `board/briefs/atrio-20261215-2/logo-from-ceo-draft.png` shows no difference; GitHub serves 296,735 bytes, the same size as the file |
| E2 | Folder link form | `.../blob/main/board/` | `.../tree/main/board/` | brief DoD 5; `blob/` on a folder answers 301 to `tree/` (checked), so it works either way, and `tree/` is the right form |

## 3. Corrections for the CEO to choose: the draft's words, the options, the evidence

Nothing below is in the file. Option A is the smallest edit that makes the claim true. Option B is a fuller rewrite
or a deletion. "Leave" means the draft stands, if the CEO reads the claim as shorthand.

| # | Draft's words | Option A (smallest) | Option B | Evidence |
|---|---|---|---|---|
| C1 | Role table, Workers: "Author, reviewer and merger are always different." Bullet: "The author, the reviewer and the merger of a change are always different." | "...of a code change are always different." | drop "always" | STANDARD L76 and L314: a docs-only or board-only PR needs no review and "its author role may merge it"; L152 gives the rule: "For code: author ≠ reviewer ≠ merger". The brief also notes that board records go straight to `main` |
| C2 | Bullet: "Every change gets a two-stage independent review" and TL row: "gets every change reviewed" | "Every code change gets a two-stage independent review" and "gets every code change reviewed" | "Every change that touches code..." | STANDARD L295: "A delta touching only docs-class paths needs no review"; L314 the same for a PR |
| C3 | Workers and reviewers row: "Started per task, each in its own git worktree." | "Started per task. Workers each get their own git worktree." | "Workers each work in their own git worktree; a reviewer reads the change from an export of it." | STANDARD L146: the TL spawns "one worker per lane, each in its own worktree, and one fresh reviewer per PR": the worktree is the worker's. The reviewer's definition (`.claude/agents/atrio-reviewer.md`) has it read with `git diff` and `git show`, and run code from a `git archive` export or "a detached worktree the TL made" (optional) |
| C4 | "You don't open sessions, copy context or babysit pull requests." | "You don't open a session for each task, copy context or babysit pull requests." | "You open three role windows once; you don't copy context or babysit pull requests." (adds words) | Quick start: the reader launches three role windows after `/atrio`; the standard's launch lines (STANDARD section 8, L359-361); SKILL.md L147. A new window is also needed after any hand-over to a new window (L391) |
| C5 | Table row 3: "direction, priorities and consequential decisions are yours" | "direction and consequential decisions are yours" | "direction, major commitments and the governing rules are yours" (the standard's own list) | STANDARD L71-74: direction, major commitments, policy and governing rules are the CEO's; "Scope, order, priorities, budget within the CEO's grant" are the CTO's, recorded. (Principle 1 in the draft says "Direction and governing rules stay with you", which agrees with the standard) |
| C6 | Table row 2: "Nothing to build: it runs your engineering on the repo you already have" | "Nothing to build: it organises your engineering on the repo you already have" | leave | `skills/atrio/SKILL.md` and STANDARD section 0: the roles organise, delegate and verify the agents' work; the CEO still adds a profile by hand and launches three windows. "Runs" reads as if no human work remains |
| C7 | Persistence: "a hook boots the same role again in the same window" | "a hook tells the same role to boot again in the same window" | "the same role boots again in the same window" | `docs/harness-facts.md` L48: SessionStart with matcher `compact` fires and the session continues; `skills/compaction-roleopt/SKILL.md` L40: the gauge's line "tells the window to boot again"; the role then invokes its own skill (STANDARD L381). And L92: a window compacted while idle "runs no turn by itself" until a message or a prompt arrives |
| C8 | Persistence: "checks it against git, pull requests and CI" | "checks it against git, and pull requests and CI where it has them" | "checks it against the evidence: git, pull requests, CI and the board" (the standard's list) | STANDARD L34 ("git, PRs, CI, the board"); this repository has no CI (`docs/facts.md` L116) |
| C9 | Limitations: "On Linux (WSL) the installer and tests pass, but no role has run there yet." | "On Linux (WSL) the installer and an early test suite passed once, in December 2026; no role has run there yet." | "On Linux (WSL) the installer has run once and its early tests passed, before it installed releases; no role has run there." | `docs/facts.md` L73-74 and L84-86: ran on 2026-12-11 on an early suite (55 tests, against 2,965 on Windows), before the installer installed releases; "the install of a release has run on Windows only". (The old README, `docs/vision.md`, says the same sentence as the draft) |
| C10 | Quick start: "placeholders, such as your model choices and launch commands" | "placeholders, such as your model choices and compaction settings" | leave | `skills/atrio/LOCAL.example.md`: the placeholders are the model id, `context_window` and `autocompact` per seat, plus your own text for owner and machine rules. The launch line is a template built from them and holds no placeholder of its own to fill separately. Mild: "launch commands" is a fair reading |
| C11 | Persistence: "Support for Codex, OpenCode and other open agent platforms is planned, not built." | "Other agent platforms, such as Codex and OpenCode, are to be evaluated; none is supported." | leave | No public file names Codex or OpenCode as planned support. `docs/vision.md` L726 has an unchecked item, "Evaluate additional operating systems and agent environments", and the backlog item 43 (`board/BACKLOG.md`) is a capability map of Claude Code, Codex and Cursor. "Planned" is the CEO's statement of intent; the repository holds an evaluation item, not a support plan. Names a product the brief did not flag, so kept as a choice |
| C12 | Comparison table, "AI software company generators": "...with you watching from outside" and "Prompt and rules packs": "no standing roles between sessions" | leave both | "...with little say along the way" (softer) | They describe tools of three kinds, none named. The repository holds no source on other tools; each is a fair general description, not a fact about every tool of the kind. Flagged, not changed |

## 3a. The CEO's picks, folded (record `board/decisions/2026-12-15-readme-picks.md`)

| Item | Applied | Where |
|---|---|---|
| C1 to C9 | **Option A** in each row, as written above (C1 in the Workers row reads "Author, reviewer and merger of a code change are always different.") | README L57, L58, L71, L72, L77, L78-79, L116-117, L172-173 |
| C10, C11, C12 | **Left**: the draft's words stand | none |
| Claim row 43 (Codex and OpenCode "planned") | source added: `board/decisions/2026-12-13-launch-2027-and-platforms.md` (the CEO's P4, "harness portability, design only, later"); verdict now **true** | claim table, row 43 |
| "Rules held by mechanisms, not only prompts" | added ", where `/atrio` can arm them" after "acceptance conditions" (the reviewer's option A, record `board/reviews/issue-atrio-20261215-2-readme-7b33d69a.md`) | README L80-81 |
| The "Details" line | one link added beside the vision.md one: `docs/facts.md#limitations`, text "Limitations in the facts" | README L182 |
| `CLAUDE.md` line 6 | "The vision: README.md and docs/vision.md, written by the CEO, say why this organisation exists and what it should feel like." The rest of the line is unchanged | CLAUDE.md L6 |

Rows C1 to C9 above: option A applied. C10 to C12: not applied.

C1 to C5 are the brief's own points. C6 to C12 are what the fact check added. Sections 4 and 5 give the rest.

## 4. The claim table

Verdicts: **true** (the source supports it as written), **overclaims** (true in the common case, false as written),
**unsupported** (no source in this repository). Line numbers are those of the branch head; `S` is
`skills/atrio/STANDARD.md`, `F` is `docs/facts.md`, `H` is `docs/harness-facts.md`, `A` is `docs/adopting.md`.

### 4a. The comparison table and the day-to-day bullets (first)

| # | Claim | Source | Verdict |
|---|---|---|---|
| 1 | Packs: "A better single session, with no standing roles between sessions" | none in the repository: a general description of a kind of tool, no product named | unsupported, fair (C12) |
| 2 | Frameworks: "Building blocks to write your own agent app" | none; general description | unsupported, fair |
| 3 | Generators: "A whole project from a one-line requirement, with you watching from outside" | none; general description | unsupported; "from outside" overgeneralises (C12) |
| 4 | Packs, ATRIO column: "A standing organisation whose roles keep their knowledge across sessions and compactions" | S section 8 (L359-385) and `docs/seat-files.md`; A L163 (cycle ran end to end 2026-12-10, current-version check in progress) | true |
| 5 | Frameworks, ATRIO column: "Nothing to build: it runs your engineering on the repo you already have" | S section 0 (L24-26); SKILL.md section 3 | overclaims, mild (C6) |
| 6 | Generators, ATRIO column: "direction, priorities and consequential decisions are yours, and the CTO brings them to you" | S L71-74 (priorities are the CTO's); S L119-121 (the CTO brings decisions with a recommendation) | overclaims on "priorities" (C5) |
| 7 | "Most fall into one of three kinds, and ATRIO is none of them"; "appear every week" | none | unsupported; framing, no repository fact |
| 8 | "One conversation, not ten. You talk to your CTO in plain words. It briefs the Team Lead, who runs workers and reviewers." | S L109-128, L143-153; `skills/atrio/SKILL.md` L217 ("the CEO relays nothing") | true |
| 9 | "You don't open sessions, copy context or babysit pull requests." | quick start of the same README; S L359-361 | overclaims on "open sessions" (C4); the rest true |
| 10 | "The author, the reviewer and the merger of a change are always different." | S L152 (for code), L76, L314 (docs-only PR: its author may merge) | overclaims (C1) |
| 11 | "Every change gets a two-stage independent review: is it needed and in the right place, then is it built well." | S L246-257 (stage 1 and stage 2); S L295, L314 (docs-class: no review) | overclaims on "every" (C2); the two stages are described correctly |
| 12 | "Role guards on tool calls and a merge tool with acceptance conditions." | S L90-97 (I1 to I8); `docs/atrio-guard.md`; `docs/merge-tool.md`; F L88-90, L101-104 (armed in this repository only; one scratch-project adoption, no real project) | true here; for an adopter shown only in a scratch project (F), not an overclaim of the sentence |
| 13 | "(They stop drift and accidents; they are not a security boundary.)" | S L104; F L98-100 | true |
| 14 | "Small changes take a fast path; security, data and public interfaces get the high-assurance one." | S L195-197 (Fast; High-assurance: security, personal data, public interface) | true |
| 15 | "One canonical document defines who decides what, so the behaviour can be read, audited and argued with." | S section 2 (L67-82); S L1-3 | true |

### 4b. Everything else, in README order

| # | Claim | Source | Verdict |
|---|---|---|---|
| 16 | Tagline "Agents write the code. You keep the decisions." and the three-line description | F L10-11 (the same words) | true |
| 17 | "ATRIO gives Claude Code a persistent CTO, Architect and Team Lead" | S L44-49; F L13-14 | true |
| 18 | Badge "Standard v2.5" | S L1 on this branch and on `origin/main`: "v2.5, in force since 2026-12-14"; F L18 | true at this head. If v2.6 merges first, it must say v2.6 |
| 19 | Badge "License Apache 2.0" | `LICENSE` (Apache License, Version 2.0); F L14 | true |
| 20 | Badges "Reference Claude Code", "Status Experimental" | S L13 ("The reference implementation is Claude Code"); `docs/vision.md` L650 ("an experimental engineering project") | true |
| 21 | Problem quote and paragraph ("losing our grip on the steering wheel") | the CEO's own words and framing | not a claim about ATRIO |
| 22 | "Each new session starts from zero, and you become the one who carries the context, briefs every agent and checks every result." | none; H L114 shows Claude Code loads `CLAUDE.md` and auto memory, so a session does not start from literally zero | unsupported; overclaims, mild, general. Left as the CEO's problem statement |
| 23 | "ATRIO sets up a small, persistent engineering organisation inside your existing repository, with you as its CEO" | S L39-46; SKILL.md sections 1 to 3 | true |
| 24 | Org chart: CEO to CTO; CTO to TL and Architect; Architect and TL consult; TL directs workers and a reviewer | S L44-49 ("Talks to" column) | true. (The Architect also talks to the CEO "when asked for a deep view", S L46; the picture is the CEO's) |
| 25 | Row CEO: "Vision, direction and the decisions that matter." | S L71-74 | true |
| 26 | Row CTO: "Your one point of contact: roadmap, priorities, briefs and product acceptance. Writes no code." | S L109-128 and L46 (the CEO also reaches the Architect "when asked for a deep view"); `.claude/skills/atrio-cto/SKILL.md` L5 ("writes no code"); S L117 ("Never builds or tests by hand") | true; "one point of contact" is the default, the standard allows the Architect a deep-view talk |
| 27 | Row Architect: "module map, conventions, architectural decisions and docs" | S L130-141 | true |
| 28 | Row Team Lead: "plans lanes, spawns workers, gets every change reviewed, merges" | S L143-153; S L295, L314 | overclaims on "every change" (C2) |
| 29 | Row Workers/reviewers: "Started per task, each in its own git worktree" | S L146; `.claude/agents/atrio-reviewer.md` | overclaims for reviewers (C3) |
| 30 | "The three leadership roles are persistent... across tasks and context compactions, through hand-over files and hooks." | S section 1 (the state file), section 8; SKILL.md of `/compaction-roleopt` | true |
| 31 | The five principles, as worded | S L28-37 (section 0) | true; wording is a faithful short form |
| 32 | "Each is explained in the principles" (link to `docs/vision.md#the-five-principles`) | `docs/vision.md` L309-345; anchor `user-content-the-five-principles` found on the rendered branch page | true; resolves only after the merge for the `blob/main` URL |
| 33 | "Every long agent session eventually fills its context window. Usually that means a new session, and starting over." | none; general | unsupported, general |
| 34 | "ATRIO's `/compaction-roleopt` turns Claude Code's own auto-compaction into a controlled hand-over. A context gauge, wired into Claude Code's hooks, watches each role window" | `skills/compaction-roleopt/SKILL.md` L1-9, section 2; S L359-361 | true |
| 35 | "At 55 % the role starts no new long step." | S L359-360 | true |
| 36 | "At 60 % it reaches a safe point, tells the other roles, and rewrites its state file: decisions, work in flight, open messages, lessons." | S L364-379 | true |
| 37 | "Near 65 % Claude Code compacts the window" | S L361; F L25-27; H L49 (fires 15-20k tokens below the setting) | true |
| 38 | "...and a hook boots the same role again in the same window." | H L48; compaction-roleopt SKILL L40; S L381 | overclaims (C7) |
| 39 | "It reloads its state, checks it against git, pull requests and CI, and carries on." | S L34, L380-386; F L116 (no CI here) | overclaims, mild (C8) |
| 40 | "No window is closed and you rebuild nothing." | S L359-385; SKILL L5-7 | true by design; a window compacted idle waits for a message or a prompt (H L92) |
| 41 | "This has held in tested cases; uninterrupted operation is not guaranteed." | A L163 (ran end to end 2026-12-10; the current-version check "in progress"); `docs/vision.md` L664-668 | true |
| 42 | "The method needs a few harness capabilities: persistent sessions that compact, hooks around a compaction, and sub-agents." | S L13-19 lists five; the three named are among them | true ("a few", a partial list) |
| 43 | "Support for Codex, OpenCode and other open agent platforms is planned, not built." | `board/decisions/2026-12-13-launch-2027-and-platforms.md` (the CEO's P4, harness portability, design only, later); `docs/vision.md` L726; backlog item 43 | true (the CEO's pick: C11 left as drafted) |
| 44 | Work-flow picture alt text and its content | S L155-232 (sections 4 and 5) | true; the SVGs are the CEO's and not read for this table |
| 45 | "Claude Code 2.1.340 or later, Git, Python 3.13 or later, and on Windows, Git Bash" | F L25-32; A L12-15 | true |
| 46 | "See the facts page for the model and context-window requirements" | F L25-28 | true |
| 47 | Install commands: `git clone ...`, `cd atrio`, `<python> install.py` | F L36-55 | true |
| 48 | "cd <your-project> / claude / /atrio" | F L58; SKILL.md | true |
| 49 | "The installer creates your private installation profile (`~/.claude/atrio/LOCAL.md`) from an example." | F L56-61; `skills/atrio/LOCAL.example.md` L3-6 | true (the folder is `CLAUDE_CONFIG_DIR` where set) |
| 50 | "...placeholders, such as your model choices and launch commands, that you fill in by hand before you launch your first role." | LOCAL.example.md (placeholders: model id, context window, autocompact; the launch line is built from them); `docs/vision.md` L182 | overclaims, mild (C10) |
| 51 | "/atrio studies your project, sets up the three roles fitted to it, checks the result, and gives you the three commands to launch your CTO, Architect and Team Lead." | `skills/atrio/SKILL.md` L107-147 (mode B), L147 ("the three launch commands"), L219 | true for a new project (mode B). In a project that already has roles it audits instead (mode A) |
| 52 | "From then on, you talk to your CTO." | S L109-119 | true |
| 53 | "The full walkthrough, including the installation profile, is in Adopting ATRIO." | `docs/adopting.md`, "Install" | true |
| 54 | "This repository is developed by its own ATRIO organisation." | `board/`; `CLAUDE.md`; F L88 | true |
| 55 | "`board/` is its real working record: the ranked backlog, briefs, decisions and every review verdict." | `board/BACKLOG.md`, `board/briefs/`, `board/decisions/`, `board/reviews/` (104 files); `docs/adopting.md` layout | true; completeness of "every" verdict not audited |
| 56 | "ATRIO is experimental." | `docs/vision.md` L650 | true |
| 57 | "Windows 11 is the only platform with full tests and real use." | F L71-83 | true |
| 58 | "On Linux (WSL) the installer and tests pass, but no role has run there yet." | F L73-74, L84-86 | overclaims (C9); "no role has run there" true |
| 59 | "macOS is untested." | F L87 | true |
| 60 | "Guards are not a sandbox. They prevent drift and mistakes, not a determined agent. Roles share one OS user and Git credential." | S L100-104; F L98-100 | true |
| 61 | "Persistence survives compaction in tested cases, but uninterrupted operation is not guaranteed." | A L163; `docs/vision.md` L664-668 | true |
| 62 | "Spending: budgets are policy, not a hard ceiling." | S L96 (I7: "policy only: interactive sessions have no spend ceiling"); F L110-111 | true |
| 63 | "Evidence: no outside adopters and no benchmark yet." | F L101-104 (no real project has adopted the guards); `docs/merge-tool.md` L98 ("no adopting project exists yet"); `docs/vision.md` L694-698 | true on the sources; "outside adopters" is not stated word for word |
| 64 | "I make no claim that it is faster or cheaper than other approaches." | `docs/vision.md` L698 | true |
| 65 | "Details: Known limitations" link to `docs/vision.md#known-limitations`; "Harness facts" link | `docs/vision.md` L648 (heading); `docs/harness-facts.md` | true; resolves only after the merge for `blob/main` |
| 66 | Learn more: standard, vision, Documentation (site) | links; see section 5 | true |
| 67 | Contributing: "Criticism is welcome..." and the issue link | `docs/vision.md` L732-754; the issues page answers 200 | true |
| 68 | License line; NOTICE link; "Created by Ori Atary" | `LICENSE`, `NOTICE`; the owner name is already public (brief constraints) | true |
| 69 | Public-facts discipline: no "secure", no "cross-platform", models named by tier or not at all | read the file: "secure" appears nowhere except "not a security boundary"; "cross-platform" nowhere; no model name (Opus, Sonnet and so on) appears; Codex and OpenCode are platforms | true |

## 5. Links and pictures, checked against the pushed branch

Method: `curl` GET (read-only) of `github.com/ori-atary/atrio/blob/<branch>/<path>` and of the raw file, for each
relative target; the rendered branch pages `.../tree/<branch>` (the README) and `.../blob/<branch>/docs/vision.md`
fetched and read for their `<picture>` markup and anchors; a plain GET with redirects for every absolute URL. The
branch name contains a slash and resolves.

### 5a. The README

| Target in the file | How checked | Result |
|---|---|---|
| Logo `docs/assets/atrio-logo.png` | rendered page: `src="/ori-atary/atrio/raw/issue/atrio-20261215-2-readme/docs/assets/atrio-logo.png"`; raw GET | 200, `image/png`, 296,735 bytes |
| Picture 1, organisation | rendered `<picture>`: dark `srcset` is `organisation-dark.svg`, `src` is `organisation-light.svg`; both raw files fetched | both 200 `image/svg+xml` (24,689 and 24,561 bytes). Names right in both colour schemes |
| Picture 2, context lifecycle | `srcset` dark `context-lifecycle-dark.svg`, `src` `context-lifecycle-light.svg` | both 200 (32,779 and 32,651). Right |
| Picture 3, work flow | `srcset` dark `work-flow-dark.svg`, `src` `work-flow-light.svg` | both 200 (34,078 and 33,950). Right |
| Badges (4) `img.shields.io/badge/...` | plain GET | all 200, `image/svg+xml` |
| Badge links: STANDARD.md, LICENSE (`blob/main/...`) | `blob/main` on `main`; the same path on the branch | both 200 on `main` and on the branch |
| Top nav: Website `https://atriostandard.com`, Docs `.../docs` | plain GET | 200; `/docs` redirects to `/docs/` (200) |
| `#quick-start`, `#known-limitations` | rendered page ids `user-content-quick-start`, `user-content-known-limitations` | both present |
| In the text: `#known-limitations` (3 links) | as above | resolve |
| `blob/main/skills/atrio/STANDARD.md` (4 links) | `main` and the branch | 200, 200 |
| `blob/main/docs/facts.md`, `docs/adopting.md`, `docs/harness-facts.md` | `main` and the branch | 200, 200 |
| `blob/main/docs/vision.md` and `...vision.md#the-five-principles`, `...#known-limitations` | the same path on the branch | branch 200; **`main` answers 404 until the merge** (checked). Anchors `user-content-the-five-principles` and `user-content-known-limitations` are on the branch's rendered page |
| `blob/main/LICENSE`, `NOTICE` | `main` and the branch | 200, 200 |
| `tree/main/board/` | `main` 200; the branch 200 (with and without the slash); `blob/.../board/` answers 301 to `tree` | 200 |
| `github.com/ori-atary/atrio/issues`, `github.com/ori-atary`, the `.git` clone URL | plain GET | 200, 200, 200 (the clone URL resolves to the repository page) |

The draft's absolute `blob/main/...` links resolve on `main` for everything that exists there today. Only the
`docs/vision.md` links (three) fail until the merge. I checked the same paths on the branch, as the brief asks.

### 5b. `docs/vision.md`

| Target | Result |
|---|---|
| Relative links: `../skills/atrio/STANDARD.md`, `../skills/atrio/SKILL.md`, `../skills/compaction-roleopt/SKILL.md`, `../skills/atrio/LOCAL.example.md`, `../LICENSE`, `../NOTICE`, `migrating-to-atrio.md`, `harness-facts.md`, `adopting.md`, `seat-files.md` | the rendered page resolves every one to `/ori-atary/atrio/blob/<branch>/<path>`; each path answered 200 |
| Three `<picture>`s | rendered `srcset` dark and `src` light name the matching `-dark.svg` and `-light.svg` for organisation, work-flow and context-lifecycle; all six answer 200 |
| Anchors `#getting-started`, `#the-organisation`, `#persistence-and-context-management`, `#known-limitations` | all four `user-content-` ids present on the rendered page |
| Logo attachment `user-attachments/assets/a7e31696-...` and picture `.../e3a34467-...` | 200 `image/png` (redirected to GitHub's asset store) |
| Badges | 200 |

Not tested in a browser: the dark scheme is checked by what `srcset` names and by fetching the dark files, not by a
rendering in dark mode.

## 6. The website question

One GET of `https://atriostandard.com/docs` (it redirects to `/docs/`). The page says: "These pages come straight
from the ATRIO repository at commit 5500af7. The site is rebuilt every day, so they follow the repository." Its list
names repository docs, in three groups, each as a link with the page's title:

- Facts and status: `facts/` "ATRIO: the facts"; `adopting/` "Adopting ATRIO"
- How the tools work: `merge-tool/` "The merge tool"; `seat-files/` "Seat files"; `path-classes/` "Path classes"; `gauge-failures/` "The gauge: capacity and failures"
- Moving over: `migrating-to-atrio/` "Migrating from CEO Trio"

So yes: the list names repository docs by name, so `docs/vision.md` would need a line. The README's own wording is
"Why I built this, and the principles in full". The line, in the page's own form (a list item with a relative link):

```html
<li><a href="vision/">Why I built this, and the principles in full</a></li>
```

under a heading such as "Facts and status" or its own "Vision". I could not see the site's source, only its HTML,
so I cannot say how its build treats the relative links inside `docs/vision.md` (`../skills/...`, `../LICENSE`,
`diagrams/...`). The site's other copied pages are written without such links, or the build rewrites them: not
checked. The site has `/why/` and `/principles/` pages of its own. Nothing was changed.

## 7. Pointers

Searched every tracked file outside `board/` and `docs/consults/` (history) for `README`, `README.md#`, "the
README's", `#getting-started`, `#known-limitations`.

| File | Found | Action |
|---|---|---|
| `docs/adopting.md` L3, L44 | "The README says why ATRIO exists ... ('Getting started')"; "The README's 'Getting started'" | re-pointed to `docs/vision.md` |
| `docs/adopting.md` layout (L231, L272) | "README.md the vision"; "standard-vs-readme.md ... the README" | README line now reads "the short README"; `vision.md` listed; the other line names the long README |
| `docs/adopting-existing-roles.md` L9 | "the README's 'Getting started'" | re-pointed to `docs/vision.md` |
| `docs/releases.md` L113 | "The README's install steps still describe the checkout as the thing that is linked" | re-pointed: those steps are in `docs/vision.md` (the new README has none) |
| `docs/standard-vs-readme.md` | measures its gaps against "the live README" | a dated note added at the top: the "README" there is `docs/vision.md` since 2026-12-15; the body is a record and stays |
| `docs/INDEX.md` L25, L56 | the page's question and row | re-pointed; new row for `vision.md` added (it follows `migrating-to-atrio.md` among the active pages) |
| `tools/rename/test_real_files.py` | three sentences must survive in `README.md`: the "formerly named CEO-Trio" line, the "Moving from CEO Trio to ATRIO" link and the migration roadmap line. They are now in `docs/vision.md`, and the link became `migrating-to-atrio.md` | test re-pointed (otherwise it fails on the new README) |
| `docs/INDEX.md` L42 | "the README's three diagrams" | still right: the new README shows the same three |
| `docs/architecture.md` L61, L118 | "`README.md` and `docs/diagrams/` are the CEO's"; "the README, adopters" | still right for `README.md`. Whether `docs/vision.md` also becomes "the CEO's, no role edits it" is a ruling for the Architect and the CEO, not a pointer; I did not edit the rule |
| `docs/atrio-cutover-runbook.md`, `docs/consults/*` | history | not touched |
| `.claude/atrio/PROFILE.md` L29, `.claude/atrio.json`, `skills/atrio/test_atrio_adopt.py`, `tools/atrio_paths.py`, `tools/test_*.py`, `tools/rehearsal.py` | `README.md` as a docs-class path or a fixture | still right; `tools/rehearsal.py` skips when the README has no temporary line (it has none) |
| `CLAUDE.md` L6 | "The vision: README.md, written by the CEO, says why this organisation exists and what it should feel like. Read it at session start" | CEO-gated, **not edited**. The "why" now lives in `docs/vision.md`; the short README says it briefly. A line for the CEO |
| `tools/rename/name_map.json` | three `kept_prose` reasons name "the CEO-approved README line" | the patterns still apply (to `docs/vision.md`); the reason text is now a little stale, not edited |
| New README | no sentence says "formerly named CEO-Trio". `docs/vision.md` keeps the line, and the name map keeps it verbatim | for the CTO to note: the findability line moved with the long README |

## 8. What I did not check

- The dark colour scheme was not seen in a browser: only what each `srcset` names, and that the files exist and
  are served.
- The six diagram SVGs' own text against the claims: they are the CEO's, byte-identical to his preview.
- How the website's build treats relative links inside `docs/vision.md`.
- No live test is needed: no hook, guard or tool code changed (only a test's expected file).

## 9. Test line

`PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 <PY> -m pytest skills tools -q -p no:cacheprovider`, run once at head `ef131ea`, nothing
edited while it ran: `2987 passed, 3 skipped in 1689.81s (0:28:09)`.
