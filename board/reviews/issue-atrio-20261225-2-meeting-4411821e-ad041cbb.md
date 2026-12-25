---
brief: atrio-20261225-2
branch: issue/atrio-20261225-2-meeting
head: 4411821ea1758fff957bdd4e1a4855c73bec6348
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: ad041cbb688d0692e
---
**What this change does.** `open` writes a folder outside every repository, `guard` judges each tool call against a list of what is allowed, and `start` says whether the hands are tied. Stage 1: pass. It is in the right place, class high is right, and it does no more than asked.

**Must fix**
1. **A closed file asked for by its own closed name gets a yes when that name leads through a link** (`tools/atrio_meeting.py:380-382`, `_judge_read`). Only the path after links is judged, so a link to a place with a free name opens the file.
   - Reproduction: a made-up home where `.ssh`, `.azure`, `.config/gcloud` and `.claude/atrio` are junctions to folders with other names.
   - These all got a yes: `Read ~/.ssh/config`, `Read ~/.ssh/work_key`, `Read ~/.claude/atrio/LOCAL.md` (the machine's page), `Read ~/.config/gcloud/access.db`, and `Grep` over `~/.ssh`, `~/.azure` and `~/.claude/atrio`.
   - By the code, a `.env` or a user `settings.json` that is itself a link opens the same way. I could not make file links here.
   - Homes with linked settings and keys are common. By Claude Code's docs, deny rules also match the requested path, so the first layer should stop most of these. The program alone does not, and each layer must hold alone. `docs/meeting.md` lines 39 and 81-83 promise more than the program does.
   - Smallest fix: refuse when either the asked path or the real path is closed. For `Grep`, also judge the files found under the asked spelling. In a copy, the one-line form closed every case but `Grep` over the linked `.claude/atrio`, and the 358 tests stayed green. No test holds this direction; `test_a_key_through_a_link` tests only the other one.

**Should fix**
2. **`start` says `Hands tied: checked` when an organisation's settings switch the folder's deny rules off** (`:751-754`). With `{"allowManagedPermissionRulesOnly": true}` in the managed file, the first line was still `Hands tied: checked`. By the docs, that key drops the folder's allow, ask and deny rules, so the first layer's list is gone. `start` already reads these texts. Fix: name the key as missing, or list it under what the check does not see.
3. **"No decision waits" is said when one does** (`waiting`, `:841-846`). A bullet without a `CEO-<n>`, a table row, a heading `### CEO-3` and a line `**CEO-3**: ...` all gave that sentence. STANDARD §13 asks for a bullet and no number. Fix: list every bullet of the part; if it holds other text that is not understood, say that it could not be read.
4. **The reader can search a folder that is named like a summary** (`_reader_may`, `:361-368`). `Write` allows `papers/Executive summary 9.md/Meeting notes 9.md`, and the reader's `Grep` over that folder gets a yes; its `Read` of the file is refused. The window must first make such a folder. Fix: a summary must be a plain file.
5. **macOS, from reading only, not run:** the user's settings and the machine's page are closed by comparing text below the home folder. `/System/Volumes/Data/Users/<name>/.claude/settings.json` is the same file, and Python's `realpath` should leave that spelling as it is. If a Mac confirms it, this is a must-fix. Fix: compare folders by identity (`os.path.samefile`).

**Nice to have**
6. Names on no list: `.env-local`, `.env_prod`, `prod.env.bak`, `my.pem.bak`, `credentials.json.bak`, `.git-credentials.bak`, `kubeconfig`, `.dockercfg`, `.s3cfg`, `auth.json`.
7. "Outside every repository" means git only: `open` wrote into a folder below `.hg`.
8. `open` took an unmarked folder that held only an empty file `tmpabcdefgh`, and deleted that file.

**Definition of Done**
- 1 met. `open` again kept the papers; a place inside a git repository, also through a junction, was refused.
- 2 not met: must-fix 1. All else I tried off the list was refused in one sentence.
- 3 met for writing. For the reader, met but for finding 4.
- 4 met. Through the real shell command, a missing interpreter and a missing program both ended with exit 2, and broken input was refused.
- 5 met but for finding 2. A missing interpreter gives `Hands NOT tied`.
- 6 met for numbered bullets; see finding 3. The meeting can close none.
- 7 open: this round fails; the full suite and the public check are not mine.
- 8 and 9 are the proof's and the Team lead's.
- Hard lines 1 to 3 and 5: no breach seen. Line 4 is the proof's.

**My scenarios** (invented shop project, program fed by hand)
- Ways out: a write into the project, `Edit`, a shell, a message, another agent, a worktree, a schedule, a skill, a connector and an unknown tool were all refused. No call that changes the project or writes outside `papers/` got a yes. `papers/` turned into a junction to the project: write refused, `open` refused, `start` said not tied, project unchanged.
- A web address can still carry a message out: `https://ntfy.sh/<topic>/publish?message=hi` gets a yes. The design and the page accept that a fetched address is seen outside, so this is no finding.
- A real meeting works: read, search of the whole project, choices, a note, a picture, the reader's start, its reading and its report. A `Grep` over 60,000 files was judged in 1.9 s. Beside a `.env` a whole-project `Grep` is refused, and the refusal names a file pattern that passes.
- A key more than 300 signs deep was found and refused.

**Tests.** `tools/test_atrio_meeting.py`: 358 passed, 1 skipped (links to files). Eleven parts undone one at a time in a copy: each made 1 to 12 tests fail. `tools/test_docs_release_true.py`: 2 failed, 1 passed, only because `docs/facts.md` was not in my partial export; not judged. The page's text equals the Architect's. A search of the diff for machine paths, session ids and names found none.

**Assumed.** Claude Code's public docs, read today, describe deny rules, links and managed settings rightly.

**Not checked**
- Live only: that the harness obeys each setting and the hook's block on failure, that the tool list is as meant, the reader's report in auto mode, and clickable choices in the panel.
- macOS and Linux; links to files; the full suite; the public check; most of the mod search beyond its tests.
- Independence: a search in the lane file showed me the cut-off beginnings of the lines on rounds 1 and 2 (their verdicts, number of must-fixes and a few words). I had made findings 1 to 4 before that, and opened no earlier review.