# The merge tool

`tools/merge.py` accepts a branch into the integration branch only on the conditions of STANDARD section 5 ("The merge
tool"), at the branch's exact head. It uses the standard library alone, and is for a repository whose
merges go through no pull-request host and no CI gate. This repository has a public check since 2026-12-20
(`.github/workflows/check.yml`); the tool reads it only with `--on-github` ("The check on GitHub").

**This page describes the tool as this repository runs it:** the integration branch is `main`, the required check is
this repository's suite, and the records are in `board/` on `main`. Those three are config keys since 2026-12-14,
so that an adopting project can set its own ("The three keys for an adopting project"). With none of them set the
tool behaves exactly as before, and wherever this page says `main`, the suite or `board/`, an adopter reads its
own values.

**Status: merged on 2026-12-11 (`009c578`); the merge road of this repository since 2026-12-12; its first merge
went through that day (`4fd5198`).** The tool refuses to run unless the config on `origin/main` lists the patterns
below (one constant, `REQUIRED_PATTERNS` in `tools/merge.py`). The governing patch applied at the cut-over to
ATRIO (`393f487`, `board/briefs/ceo-trio-20261211-4/cutover-record.md`) added them to `.claude/atrio.json`,
and the tool's own gate
finds none missing on `main` (checked on 2026-12-12 by calling its functions on the config). The last merge before
that, the rename, went by an interim hand-merge road, which the project profile described until 2026-12-12
(`0b0cd69`). The profile now names this tool as the only merge road.

- governing: `**/.claude/**`, `**/.mcp.json`, `**/.worktreeinclude`, `**/.gitattributes`;
- CEO-gated: `**/CLAUDE.md`, `**/CLAUDE.local.md`, `**/AGENTS.md`.

The reason: Claude Code reads instruction and configuration files below the top level. A config that lists only the
top-level ones lets `docs/CLAUDE.md` or `docs/.claude/x` class as docs and merge with no review. The tool's tests run
under a config with the patterns and show a nested `CLAUDE.md`, `CLAUDE.local.md` or
`AGENTS.md` refused without a go, and a nested `.claude/` file, `.mcp.json`, `.worktreeinclude` or `.gitattributes`
always refused. The CEO has ruled on the list (`board/decisions/2026-12-11-instruction-files.md`, and
`2026-12-11-gitattributes-governing.md` for `**/.gitattributes`); the tool requires all seven patterns.

**The first merge, `4fd5198`,** was the tool's first run outside its tests: a branch of code and docs paths under
a stage-2 verdict of PASS-WITH-MINORS at its head. Its commit has the two parents and the message this page
describes: the brief, the branch, the head, the verdict file and the suite's line, `2387 passed, 3 skipped in
820.50s`. The tool advanced the main checkout itself (the TL's lane file).

**The second merge, `e9bb4ee`,** the same day, carried a CEO-gated file (`skills/atrio/SKILL.md`), so it ran the
CEO's go for real: its commit names the go record beside the verdict. Two things happened on the way, both as this
page describes them and both worth knowing:
- the go was first written with its path in quotes, and the tool refused the merge. A record's values are bare:
  a quote is read as part of the value ("Record formats"). The refusal said the path needed the CEO's go and did
  not name the quoted item, which is backlog item 26;
- one run was lost when a board commit moved `main` during the suite: the push was rejected, and the run started
  again. That was the tool as it stood then. Today a move on the board only no longer costs the run ("When `main`
  moves during a run").

**The third and fourth merges, `ca41d9c` and `90c4042`,** ran one after the other late on 2026-12-12, the second
on the base the first had made. The third carried code under a verdict (the name map's correction); the fourth
carried the same CEO-gated file as the second merge, under a go the tool accepted. The TL announced the
runs, the CTO and the Architect held their commits and pushes, and neither run was lost. Both commits give the
suite's line as `2388 passed, 3 skipped`, in 730 seconds and in 1019: the same suite took twelve minutes once and
seventeen the next time, and why was not looked at. Before the runs the TL pruned one stale entry
in `git worktree list`, left by an earlier run whose scratch folder was already gone; nothing had been pushed from
it (the TL's lane file for brief `atrio-20261212-3`).

**The first refusal outside the tests** came on 2026-12-13, at the fifth merge's first run (lane A of brief
`atrio-20261212-4`). The suite failed on the merge result, and the tool did what this page says: it pushed nothing,
`origin/main` stayed where it was, and it left with exit 2 and these words: "REFUSED: the required check failed on
the merge result (exit 1): 1 failed, 2537 passed, 3 skipped in 882.70s (0:14:42); if the branch passes alone, rebase
it onto origin/main and have it reviewed again". The one failure was not the branch's: a test of this tool's own
(the checkout-attribute case, which writes a `CLAUDE.md` in UTF-16BE) failed inside git, which could not encode the
file. The same test had failed once before in a worker's run and passed when run again (backlog item 36).
- **What to do when the failing test is not the branch's:** run the same command again. The tool is safe to
  re-run, and nothing was pushed. The refusal's advice, a rebase and a new review, fits a branch whose own change
  fails on the new base; for a test that fails by itself it is the wrong road.
- **What it cost:** a whole run, about a quarter of an hour at that time, with the board held still for it (finding
  A11). One after the other the tests take over an hour now, in parts less ("The suite in parts").
  The same test refused three more runs that night. Of that night's seven runs, four were lost to it, about an
  hour of held board; the other three landed lanes A, B and S of the brief (`6a95529`, `ddb624b`, `3fd4af7`), the
  tool's fifth, sixth and seventh merges. The seventh carried a CEO-gated file under the CEO's go. The last lane
  of the night was refused twice in a row and waited for the test's fix.
- **The fix** (brief `atrio-20261213-3`) merged at `1591403`, the tool's eighth merge, and the waiting lane landed
  next at `93e2413`, the ninth, each on its first run. The cause: the test's fixture builds branches in a worker
  clone whose files are plain UTF-8, while `main` there carries a UTF-16BE attribute for the checkout-attribute
  tests. Whenever git re-read one of the clone's files, which it does when its record of the file's time is too
  coarse to rule out a change, it ran that conversion on bytes that were not UTF-16BE and died. The fix switches
  the two attributes off in that clone only; the checkout the tool looks at keeps them. Two runs have passed
  since: the mechanism is named and removed, and two runs are too few to call it proven.

**The run lock and the board-only re-merge** (lane M of brief `atrio-20261213-4`) merged on 2026-12-14 at
`92dc1ad`, the tool's eleventh merge; the tenth, `0630c5f`, was a small lane of the same brief. Two things to know
from it:
- the run that merged it was the tool as it stood before, since a run uses the main checkout's own copy. The new
  code runs for real from the next merge on;
- its first run was refused. The two review records had been written as plain pages, without the front matter, and
  a record the tool cannot read is no verdict ("Record formats"). The TL added the header as its own commit
  (`0940ed2`), and the next run landed: `2715 passed, 3 skipped in 979.96s`.

**The first real re-merge** came at the next merge, the twelfth, `8d247d8`, on 2026-12-14. Two board commits were
pushed to `main` while the suite ran. The tool's push was rejected, it merged again on the new base, and the merge
commit says so in its own words: the tested base `d90a00f`, the base `fb74127` "moved on the board only, 2
commit(s) after the tested base", and `Marked tests on the new base: 27 passed, 2724 deselected in 46.32s`. The
suite itself had taken 1035 s. So a move that used to cost a second quarter of an hour cost under a minute.

**The three config keys for an adopting project** merged the same day at `5ee8642`, the fourteenth merge (the
thirteenth, `0a29c9b`, was a small installer fix). This repository sets none of the keys. The lane's reviewer
showed its behaviour unchanged against the commit before: the same exit codes and messages, and the same merge
commit, byte for byte, for a plain merge (`board/reviews/issue-atrio-20261214-1-config-eba57d94.md`). The keys
themselves have run only in the tests and in the reviewer's fixture of an adopter; no adopting project exists yet.
The suite took 1241 s on that run, with 2857 tests.

At that merge, a waiver, a docs-only branch and a checkout that could not be advanced had run only in the tests. So
had a busy lock and the clean-up after a dead run; the lane's reviewer ran those two against the tool as a
subprocess, with its own fixtures (`board/reviews/issue-atrio-20261213-4-merge-road-eda11e02.md`).
Docs-only branches have landed since: `74019dc` later the same day, then `733cd9d`, `8e06803` and `ed815f8` by
2026-12-22.

## Use

    python tools/merge.py issue/<slug> <full 40-character head> [--brief ID] [--repo DIR] [--local-branch] [--on-github]

`--repo` is the main checkout; by default it is found from the current folder. `--brief` is required for a
docs-only branch, which has no verdict to take the brief from. When a verdict exists, it must carry that brief. It does
not hide a FAIL under another one ("The acceptance conditions as the tool applies them", point 1).

| Exit | Meaning |
|---|---|
| 0 | merged and the main checkout advanced, or already merged and nothing left to advance |
| 1 | usage error or an unexpected failure, a run lock that cannot be taken for a reason other than "held" among them; nothing was pushed |
| 2 | refused; each reason is printed on stderr |
| 3 | the push was rejected, nothing changed on origin. The base moved, and not on the board only (or it kept moving): re-run. Or the base did not move and origin takes no push to it: a re-run is refused too ("A branch that takes pull requests only") |
| 4 | merged on origin, but the main checkout was not advanced |
| 5 | busy: another run holds the run lock; its seat and start time are printed, and nothing was changed |

`--help` prints the same list.

### The check on GitHub

`--on-github` waits for this repository's public check in place of running the suite on this computer. Without it the
tool runs the suite here, as before: that is the spare way, for when GitHub cannot be used.

**The order of a run:**

1. Every check that comes before the suite, as without the flag.
2. The merge commit is made now, before its check, and pushed as the new branch `issue/candidate-<slug>` (the passing
   branch). The push starts `.github/workflows/check.yml`. The commit is public from here on, green or not. Its
   message says that the check was GitHub's.
3. The tool waits for the check of exactly that commit.
4. Green: the tests marked `needs_claude` run here on the merge result (GitHub's runners have no signed-in Claude
   Code, so they skip them), the records are read again, and that same commit is pushed to `main`.
5. The passing branch is deleted.

**Green means** that every run of `check.yml` for this commit and this branch, started by a push, is completed with
success, that every job of it succeeded, and that the job `suite (every test, once)`, which adds the parts up, is
among them. Anything else is not green and nothing reaches `main`: a failed, cancelled or skipped run or job, no run,
a run of another commit, branch or event, a list that is not whole, an answer that cannot be read. A red check is a
refusal that names the jobs that were not green and the run's page; it does not point to another road.

**Refused, before anything is pushed:** with `--local-branch` (the merge result would be public); with a project's
own `required_check`; and where `origin` is not one repository on github.com, fetched from and pushed to. An ssh
alias for the host is not recognised. A copy of the tool that `/atrio` put into another project has no
`merge_github.py` beside it and refuses the flag.

**Reading the answer.** The tool asks GitHub's public API first after a minute and then every two and a half minutes,
at most 30 questions in an hour. This works for a public repository only. When the limit on questions is used up, it
waits for the time GitHub names.

- **Without a token** GitHub allows 60 questions an hour for one address, shared with every other reader there.
- **With a read-only token** the limit is that of the token's GitHub account, 5,000 an hour as a rule, shared with every
  other token and program that asks for the same account: a second token adds nothing. The tool prints the limit that
  GitHub's answer names. The token is the only line of `atrio/github-read-token.txt`, a UTF-8 file in Claude Code's
  config folder (`~/.claude`, or `CLAUDE_CONFIG_DIR`). Make it a fine-grained token with no permission added: that reads
  what is public.
- With no such file, one that is not a single line, or a token GitHub refuses (401, or a 403 that is not about the
  limit), the run goes on without signing in, and one line says so.
- The token goes to `https://api.github.com` only, not to the target of a redirect, and is never printed or recorded.
- A script asks through the same code with `merge_github.Asker(say)(url)`: `say` is a function that takes one line of
  text, such as `print`, `url` is the full address of the question, and one `Asker` serves the whole run. It gives the
  JSON object of the answer and never waits by itself: `Limited` says in `.seconds` how long the limit lasts, `Unread`
  that the answer could not be used.

**GitHub not answering** stops the run (exit 2) with one sentence that names the spare way: five questions in a row
with no readable answer; no run for the commit within 15 minutes; no end within 60 minutes; or a limit that lasts past
those 60 minutes. The same holds when the passing branch cannot be pushed. The run lock is held through the wait, so
a second run is told "busy".

**The passing branch** is deleted at every end: after the merge, after a refusal and on Ctrl+C. The tool writes each
one down, with its commit, in `atrio-merge-passing.json` in the main checkout's git folder before the push. It deletes
only what is written there, and only while the branch on `origin` still holds that commit; it creates one only where
`origin` has no branch of the name. A run that is killed, or cannot delete it, leaves the line, and the next run in
this checkout takes the branch away. A branch left by another checkout, or whose line was lost, stops the next run of
that name and is deleted by hand.

**`main` moved during the wait:** as with the suite ("When `main` moves during a run"). On the board only, the tool
merges again, runs the marked tests here and pushes that commit, which GitHub did not check; its message names the
commit GitHub did check and the run's page. Anything else is exit 3. Records on a branch of their own that changed
which record the merge rests on refuse the run, because the checked commit names the old one.

**What it could let through that the suite here would stop:** a fault that shows on this computer only, such as one
that depends on its programs, settings, paths or load. GitHub's runners are not this computer. Tests that skip
themselves on GitHub's Windows runner for a reason other than `needs_claude` are not run here. On the run of
2026-12-23 there were five, and each gave a reason that holds on Windows here too:

- `tools/test_merge.py`, `test_a_crafted_name_never_merges`, for the names `docs/a:b.md`, `docs/trailing.` and
  `docs/.git/hooks/x` (three tests: git refuses the name);
- `skills/atrio/test_atrio_startload.py`, `test_the_memory_folder_is_found_by_its_exact_name_only` (the disk ignores
  case);
- `tools/test_atrio_guard_helpers.py`, `test_a_lone_backslash_names_no_file_on_linux_or_macos` (a test for Linux and
  macOS).

No test of the suite carries `needs_claude` today, so the run here selects none. `tools/test_known_skips.py` lists
every place the suite can skip, so a new skip fails the check until its author marks the test or adds it there. Going the other way it is stricter: the merge result is tested on Ubuntu
and macOS as well, before `main` moves. The workflow that judges is the one in the merge result; a change to it is
CEO-gated.

### A branch that is only in this repository

`--local-branch` reads the branch from this repository's own `refs/heads/issue/<slug>` instead of fetching it from
`origin`. Use it for a fix that must stay private until it is merged. It is not in release v2.8.

- The head named must be that local branch's head when the run starts.
- `origin` must have no branch of that name, in any letter case. The tool asks `origin` itself, not a
  remote-tracking ref, and refuses when it cannot ask. A branch that `origin` has is public already: run without the
  option.
- Everything else is as for a branch on `origin`: the records, the verdict, the classes, the CEO's go, the required
  check, the run lock, the board-only re-merge and the merge commit's two parents. The merge commit also says
  `Branch taken from: this repository, not origin`.
- The tool pushes the merge commit to the integration branch and nothing else, never the branch. Its push never
  sends tags along, with or without the option, also where git's `push.followTags` is set. A run that is refused
  before its push, or whose required check fails, pushes nothing.

**What becomes public with the merge:** every commit of the branch, with its message and every version of every file
in it, a later-removed line included. Fold the branch into the commits you are willing to publish before it is
reviewed, since a fold changes the head.

**Limits:**
- The records the tool reads are on `origin` before the merge: the verdict, the lane's state line and any waiver or
  go name the branch and its head. A go also lists every CEO-gated file it covers, and a waiver gives its
  finding's number and reason, so a record can show which file is affected before the fix is in. Write them, and
  the brief, so that they say nothing that must stay private, and choose a branch name that says nothing.
- When `origin` receives a push and then rejects it (the base moved in that instant, or a rule on the host), the
  branch gets no ref there, but what was uploaded is the host's to discard.
- The tool only asks about a branch of that name. It does not look for the same commits under another name, tag or
  remote, and it does not hold back any push but its own.

## What stands in for a PR and a required check

- **A PR** is the branch `issue/<slug>` on `origin` at a named head. The tool fetches and refuses unless the branch
  is at the head given. With `--local-branch` it is this repository's own branch of that name ("A branch that is only
  in this repository").
- **The tool's own fetches** write its remote-tracking refs and leave git's shared file of the last fetch,
  `FETCH_HEAD`, as it was: `git pull` merges what that file names, and every window in the checkout shares it. The
  option for it, `--no-write-fetch-head`, needs git 2.29 or later. With an older git a run ends at its first
  fetch with exit 1 and git's own words about the unknown option, and nothing is pushed.
- **A required check** is the allowed-text scan and the guard probe (below), then the full suite (with `--on-github`,
  GitHub's check of the merge commit in its place, "The check on GitHub"),
  `python -m pytest skills tools -q -p no:cacheprovider`, in parts side by side where the merge result can ("The suite
  in parts"), run by the tool
  with its own interpreter and `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`, in a scratch worktree, on the merge of that head
  into the current `origin/main`. It must exit 0 and end in a `N passed` line, and must leave no tracked file
  changed. The tool then pushes that exact merge commit with a plain push. A rejected push means that the base moved, or that
  origin takes no push to it.
  When it moved on the board only, the tool merges again on the new base, runs every check but the required one again there
  and pushes that; after any other move the run ends with exit 3 and the next run does the whole check on the new
  base ("When `main` moves during a run"). Either way no merge is pushed onto a base its checks did not see,
  with one exception: when the board alone moves again after the tests that read it have run on the first new base, they
  do not run once more (the CEO's answer CEO-85,
  `board/decisions/2027-01-01-yes-ceo-85-and-86-and-fewer-technical-questions.md`); every other check does. The
  other thing carried over a board move is the required check's result, on the CEO's decision
  (`board/decisions/2026-12-12-revision-decisions-and-guard.md`, decision 3), which relaxes "all tests green on the
  joined code" for main-only paths and for nothing else.
  That decision asks that every check that reads a main-only path runs again on the new base. For the built-in suite this
  holds for the first move. For a project's own check it does not, by the CEO's later answer
  (`board/decisions/2027-01-01-yes-a-projects-own-tests-run-once-when-only-the-board-moved.md`): its tests that read the
  board do not run again, and the merge commit says so.

## The suite in parts

Run one after the other, the tests of a merge took over an hour on 1 January 2027. So, wherever the tool runs the whole
suite on this computer, `tools/check_parts.py` beside it runs it in parts side by side, as the public check does, and
holds the parts against the whole. There is nothing to set. Each of these keeps the suite one run, as before: no
`check_parts.py` beside the tool (a project's own copy has none), none in the merge result's `tools/`, or a
`required_check` of the project's own. The marked tests are always one run.

- **How many:** three fifths of the processors, at most 12 (`MOST_PARTS` in `tools/merge.py`).
- **It passes** when each part ends with exit 0 and a last line `N passed`, and when each test that a collection of its
  own found has finished in exactly one part. That collection is pytest's alone, without the merge result's
  `check_parts.py`, so a fault there cannot hide a test from both sides. The merge commit then says, for example, `9990 passed, 41 skipped, in 12
  parts, each of 10031 tests once`.
- **Every part runs to its end,** also when another is red, so one run names all that is red. A red test is never run
  again until it is green: one that is right alone and red beside others is a fault to mend.
- **At the time limit,** which is one for all parts together, the refusal names the parts that were not through and the
  last test each had finished. At every end, at Ctrl-C too, each part is ended with all that it started.
- **Who judges:** the copy beside the running tool, so never the branch's. The cut is made by the merge result's own
  copy, since the tests of a part must import the merge result's programs only. So a branch that changes the options of
  `check_parts.py` can be refused here; `--on-github` takes it.
- **The way back:** without `check_parts.py` beside the tool the suite is one run again.

Two whole runs at once on one computer are nobody's to hold back: the run lock knows merges only.

## What the tool trusts

The path classes, the verdicts, the waivers and the CEO's go are read from `origin/main`, never from the branch or a
working tree. One thing is read from the main checkout's own `.claude/atrio.json`: the name of the integration
branch, and only to know which branch to fetch first. The config on that branch must name the same branch, or the
merge is refused, so the tool never merges into one branch under another branch's config. `board/**` is docs-class, so a branch could carry a record that approves itself, or rewrite a brief or
a state file that the roles read at boot. `board/**` is therefore **main-only**: the tool refuses any branch whose
diff touches a name under it, at any depth and in any ASCII case, on either side of a rename. The patterns are the
built-in `board/**` plus the top-level `main_only` list in `.claude/atrio.json` on `origin/main`, when it has one
(`MAIN_ONLY_DEFAULT` in `tools/merge.py`). A config can add patterns but never remove the built-in one: an absent or
empty `main_only` still refuses `board/**`, and a malformed one refuses every merge, checked next to the config
gate. Records reach `main` only as their owner's own commit.
That is a drift guard, not a lock: all seats share one Git credential.

## Record formats

One grammar for all three: front matter between two `---` lines, each line `key: value`, a value a scalar or an
inline list `[a, b]`. Nothing nested, no blank or continuation lines, no repeated key. A record with a required key
missing or malformed does not count. Only `.md` files directly inside `board/reviews/` (verdicts) and
`board/decisions/` (waivers, gos) are read.

**Verdict**, from the reviewer's own result, written by `tools/record_review.py` (below) or by the TL by hand, one
file per branch, head and reader:

    board/reviews/<branch with / as ->-<head8>-<first 8 of the reader's agent id>.md   (by hand: without the id)
    ---
    brief: ceo-trio-20261211-1
    branch: issue/ceo-trio-20261211-1-guards
    head: <full sha>
    stage: 2
    verdict: PASS-WITH-MINORS
    must_fix: []
    ceo_only: []
    ---

`stage` is 1 or 2. `must_fix` holds finding numbers; `ceo_only` (optional) lists the security or data-loss ones and
must be a subset. A PASS or PASS-WITH-MINORS with a Must-fix, and a stage-2 FAIL with none, do not count. The tool
matches on the front matter; the file name is for people. A review written as a page with no front matter is
therefore no verdict, however clearly its text says PASS: the header comes first in the file, and the reviewer's
findings follow it (seen on the eleventh merge). Two files for one branch and head that both count are a refusal
(with `--brief`, two that also name that brief), unless the config has a list `risky` and the files name two readers.
Which files count, and how those for different heads count together: "The acceptance conditions as the tool applies
them", point 1.

`reader: <agent id>` (optional) says whose reading it is. `tools/record_review.py` writes the line. The tool
reads it with a list `risky` in the config and without one. Any `agent-` before the id and the case of its letters make
no difference. `began:` and `ended:` (both optional) say when that reading began and when its answer was given, in UTC. The
same program writes them, and this tool passes over them: they are for `atrio_tasks.py data` (`docs/task-data.md`).

**The command that writes a verdict.** `record_review.py <agent id>`, run by the window that started the reader, in
the main checkout or a worktree of it. It takes the reader's own last answer from the project's transcripts and writes
it into `reviews/` of the main checkout, unchanged but for the lines added at the end of the header: `reader: <agent
id>` (the reader does not know its own id), and `began:` and `ended:` where the transcript shows them. It commits nothing.

- **Record each answer before the reader is asked again.** Only the last answer is read, and once a later message has
  been sent to the reader the earlier answer is refused.
- It refuses, and writes nothing, not even a folder, when: the agent was no reader (its type is not a `sub_agents`
  entry ending in `-reviewer`); it was compacted, or that is not known; it has not ended its turn, or a later message
  was sent to it; its answer does not begin with a header that this tool would count, or that header already holds `reader:`, `began:` or
  `ended:`, which the program writes; the head is not a commit of the
  named branch that the integration branch, here or on the remote, does not hold yet, or git cannot tell; the answer
  holds this machine's user name or what may be a path into a user's folder (the board is public); or a record for this reader and head is there already. There is no
  option to give the text by hand: ask the reader again.
- **What must not be public,** two rules, both on the text as it stands and on the text with percent-encoding (and
  other ways to write a sign, like `&#47;`) undone; a text whose decoding has no end in sight is refused:
  - **The user name** of the machine it runs on (the last part of the home folder, `USERNAME` and `USER`), anywhere as
    a whole word, in any case: no letter or digit stands directly beside it. A name shorter than three letters, or
    `user`, `root`, `runner`, `admin` or `home`, is not looked for.
  - **A path into a user's folder:** `users`, `home` or `Documents and Settings`, in any case, whatever stands before
    it as long as that is no letter or digit, then one or more slashes of either kind, then anything that is not a
    placeholder (`<...>`, `...`, `$NAME`, `%NAME%`, `{name}`, `*`). The flattened form `C--Users-name`, a hyphen on both
    sides of the folder, counts too. There is no exception for relative paths: `docs/home/page.md`, a web address with
    `/users/x` in it, `$HOME/x` (write `~/x`) and `the-home-page` are refused.
  - The refusal names the line and what to write in its place, and never prints the name.
- `must_fix` holds numbers, like `[1, 2]`; the sentences stand below the header.
- It reads the file `agent-<id>.meta.json` beside the transcript, which Claude Code does not document; without it the
  command refuses and names the file.
- It works only where the records are on the integration branch. `main`'s `/atrio` copies it into a project, as
  `.claude/atrio/tools/record_review.py`; no release delivers it yet.
- It holds against a slip, not against intent: a record can still be written by hand.

**Waiver**, by the CTO (or the CEO), one per finding:

    board/decisions/<date>-waiver-<...>.md
    ---
    kind: waiver
    brief: ...
    branch: issue/...
    head: <full sha of the verdict>
    finding: 2
    owner: CTO
    reason: ...
    ---

`owner` is `CTO` or `CEO`. A finding in the verdict's `ceo_only` needs a waiver whose owner is `CEO`. A waiver may
name `reader: <agent id>`, the reader whose finding it waives ("A risky change: two readers").

**The CEO's go**, by the CTO, bound to a branch and head:

    ---
    date: 2026-12-11
    kind: go
    brief: ...
    branch: issue/...
    head: <full sha>
    paths: [skills/atrio/STANDARD.md]
    ---

`paths` are exact repository paths, written bare: `[skills/atrio/SKILL.md]`. A quoted item is read with its quotes
and matches no path, so that go does not count (seen on the tool's second merge). A go without `branch` and `head`
does not count yet.

## The search for private text

The repository may be public, so a text that must never be published is searched for before a merge, by `premerge.py`
beside the tool. The merge tool runs it by itself, before the required check. It also runs alone, from the branch's
worktree:

    python tools/premerge.py private

**Run it before each push of a branch.** A branch on a public repository is public from its first push, not from its
merge, so the search inside the merge tool is only the net below. Alone it holds the commit checked out there
(`--head`) against origin's integration branch as last fetched (`--base`). Exit 0 means no hit, or not searched, and
the output says which; 2 means a hit, or a list that cannot be used; 1 is an error. It writes nothing into the
repository.

**What is searched:** the branch's name, and for each commit by itself its message, the names of the files and
submodules it adds, and the lines it adds. The merge commit's own message is searched as well.

**Replaced objects:** where `git replace` shows another object in the place of one, on this machine only, the merge tool
never looks at it. The original is searched and merged, a push sends that one, and the files the required check runs on
are the originals. One limit: a check whose own commands ask git for content through a helper that clears git's
variables, as this repository's tests do (`atrio_paths.run_git`), still sees a replacement made on this machine. Plain
`git` calls of the check do not. `.git/info/grafts` is git's older way to show a commit with other parents, and no
option turns it off. When that file is there and not empty, the merge tool and the search alone refuse, with or without
a list.

**The list** says what is private. It is `atrio/private-text.txt` in the Claude Code config folder
(`CLAUDE_CONFIG_DIR`, else `~/.claude`), outside every repository, and it is never published. UTF-8, one entry per
line; `#` starts a comment line:

    # found anywhere in a line, in any letter case
    Example Customer Ltd
    C:/Users/someone
    # a regular expression, for whole words or for patterns
    re:\bacme\b
    [except acme-website]
    # not searched for in the project whose main checkout is the folder acme-website
    Acme
    [all]
    # searched for everywhere again

**Read alike,** in the list and in the text:

- letter case;
- composed and decomposed letters (an accented letter written as one character or as two);
- `\` and `/`, and a doubled slash after a drive letter;
- any run of blanks, a no-break space among them, as one space;
- where an entry has a space, a dash, an underscore or a dot in its place: `Example Customer` is found in
  `example-customer`, `example_customer` and `example.customer`, in a branch name, a file name and a line.

An expression is tried on the text as written and in the folded form, without letter case; its `^` and `$` are the ends
of one line, whether the file ends its lines with LF or CRLF. The joiners are not folded for it. A file that starts
with a UTF-16 byte-order mark is read twice, as UTF-16 and as plain bytes.

**What counts.** A hit counts when the text is new to the base:

- **A line** a commit adds counts unless the same line already stands in some file on the base (the same after the
  folding above, blanks at its ends aside). So a page whose listed text is on the base may be moved, copied or
  indented. A line that was edited, however little, is new.
- **A new file name** counts unless the whole path is on the base, or each folder or file name in it that holds the
  entry is one on the base.
- **A commit's message, the branch's name and the merge commit's message** always count.
- **A commit that a later commit undoes** still counts: each commit is held against the base by itself, and is
  published with the branch all the same.

**What a move may cost.** Two moves of text that is published already are refused all the same. The way on is to take
the text out of the branch, or, if it may be public, out of the list:

- a file moved to a new path, when an entry spans two folders of it (`acme/reports`): only the whole path is held
  against the base then, and the new one is not there;
- text that main has dropped since the branch began. "On the base" means on main as it is now, not in its history, so
  such text counts as new when the branch moves or copies it.

**A hit** names the entry's line in the list and the place, never the text. A file whose name holds an entry is given by
its number in the commit. It also says whether the text is out already: for a commit, by what was last fetched from
origin; for the branch's name, by asking origin, and when origin does not answer it says that this is not known. If it
is out, taking it out of the branch is not enough, and the owner must be told.

**Without a list,** with an empty one, or when every entry is excepted, the tool prints one line, `private text: NOT
SEARCHED` with the reason, and the merge goes on. A config folder on a drive that is not there counts as "no list" too.
A list that cannot be read, stands behind a link that leads nowhere, is not UTF-8, holds a malformed entry (an
expression that Python only warns of is one) or lies inside the repository refuses the merge, and the refusal names
the line where there is one, never its text. A file whose contents cannot be read from the repository refuses it too.

**Not found:**

- anything the list does not name;
- a name written without any space where the list has one, or joined by another character, or by more than one;
- a name written without its accents where the list has them, or with them where it has none;
- a curly apostrophe for a straight one, or the other way round;
- a space where the entry has a dash, an underscore or a dot;
- a path with a doubled slash anywhere but after a drive letter, or with a backslash before each slash (`\/`);
- a drive path as Git Bash writes it (`/c/` for `C:/`), or with hyphens for its colon and slashes;
- text broken over two lines, encoded or compressed text;
- letters in any other encoding than UTF-8, or UTF-16 with its byte-order mark (without the mark only the ASCII letters
  of UTF-16 show, and so it may be after a piece of other text inside a UTF-16 file);
- letters that only look the same: those of another alphabet (a Cyrillic letter for a Latin one) and full-width letters;
- a name with an invisible sign inside it, such as a zero-width space or a soft hyphen;
- a tag's name and its message;
- a commit's author and committer;
- in a shallow clone, the commits that are not there: the search alone sees only those that are, and the merge tool
  refuses such a branch;
- what the roles push straight to the integration branch (the board, docs), which never passes this tool.

After a search without a hit, a later refusal of the merge tool, such as a merge conflict, may still print a path that
holds an entry: one that stands on the base, so it is public already.

## The acceptance conditions as the tool applies them

1. List the commits in `origin/main..<head>` and compare each with its first parent. If none touches a path outside
   the docs class, the branch is docs-only and needs no verdict. Otherwise the last commit that touches a code or
   CEO-gated path, **the last head**, needs a stage-2 verdict, and every other such commit must be its ancestor. **A
   verdict on a later commit of the branch counts at the last head too,** since only docs lie between them:
   - With `--brief`, only the verdicts that name that brief can carry the merge. **A FAIL that names another brief holds
     it all the same,** from the last head on and at either stage: a finding is about the code, whatever the brief. It
     stands until the same reader passes a later commit, under any brief, or each Must-fix is waived under the brief
     that the FAIL names. A FAIL whose record names no reader needs the line `reader:` first, or the waivers. For a risky change such a FAIL can hold from an earlier commit on: "A risky change: two
     readers".
   - Of each reader the newest one counts, by the order of the commits. So a pass answers the same reader's earlier
     FAIL, and a FAIL takes back the same reader's earlier pass. A newer one also settles two of that reader's at one
     earlier commit.
   - A stage-1 pass is only a reading that was begun. Beside any other verdict of its reader from the last head on, at
     the same commit too, it does not count: it answers nothing and takes nothing back. When it is all that its reader
     has there, the merge is refused.
   - Every verdict that counts must pass: a FAIL is never outvoted by another reader's pass.
   - With more than one verdict there, each must name its reader.
   - More code after it makes a new last head, and the verdict counts there no longer.
2. That verdict is PASS or PASS-WITH-MINORS, or every Must-fix in it has a waiver at the head that the verdict names.
   A stage-1 FAIL there is never waivable.
3. The required check, above.
4. If the branch touches CEO-gated paths, one go for this brief and branch has as its `head` the last commit that
   touched a CEO-gated path, and its `paths` cover every CEO-gated path the branch touches. A later commit on such a
   path needs a new go.

A rebase changes the commits and so asks for a fresh review. Docs that a reader failed are mended by a new commit,
never by rewriting the one that was read: a verdict names its commit, and leaves the branch with it.

### A risky change: two readers

The top-level list `risky` in `.claude/atrio.json` names the paths whose change needs a second pair of eyes: patterns
as in the other lists, matched without regard to upper and lower case. Without the key nothing in this part applies.
The list is read from the integration branch on `origin`, never from the branch or the main checkout's files. A
malformed list refuses every merge.

- **A change is risky** when any commit of the branch touches a name on the list: also when a later commit takes the
  change back, and also when the file was deleted or renamed (both names count). A docs file on the list is read like
  code: the last commit that touches it needs the verdict too.
- **Any other change** merges on one passing verdict, as above.
- **A risky change needs two readers.** One of them, B, passes at the last head. And at one commit of the branch,
  that head or an earlier one, another reader A passed and B has a stage-2 verdict too, passed or not. So A was
  content with that commit, B read the same whole, and what came later are the mends that B asked for and saw. When B
  found nothing, that commit is the last head and both pass there. An earlier A with two verdicts at the commit does
  not count.
- **An earlier commit counts only if every name on the list that the branch touches had been touched by then.** A
  listed name that is new after it needs both readers at a later commit. A mend in a listed file that was touched
  before it stays B's alone.
- **From that commit on, up to the last head, a FAIL by any reader other than B blocks,** a stage-1 FAIL too, until
  that same reader passes at a later commit or each Must-fix is waived on record. B need not have a verdict there. A FAIL
  that names another brief or no reader counts as well, and one with no Must-fix to waive needs the pass. A FAIL
  before that commit does not block: that is the way out when a reader is gone, since another one can pass at a later
  commit that B read too.
- **The smallest task needs one reader,** if nobody calls it risky (the CEO, 2027-01-01). Where no second reader is
  found, the tool reads the task's ticket on the integration branch, at the commit the merge is built on. One pass at
  the last head is enough when all of this is true:
  - the branch is `issue/<TID>` or `issue/<TID>-...`, and the verdict's brief is that `<TID>`;
  - the verdict names its reader, and is a PASS or PASS-WITH-MINORS: a waived FAIL is not enough here;
  - no record under the task's number, by its brief or its branch, says FAIL by anybody but that reader, at whatever
    commit and in whatever stage. Nothing lifts that, neither a later pass nor a waiver: then it takes two;
  - there is exactly one `<records folder>/tasks/<epic>/<TID>.md`, and its header says `kind: task`, `tid: <TID>`,
    `state: in work`, `size: 1 x 1` and `risky: no`.

  Otherwise two readers are asked for, and the refusal adds the first thing that is missing for one. Is the ticket
  right and only not pushed yet, push it and run again.
- **Two passes at the last head itself are enough:** the two rules on the earlier commit do not apply then.
- **Several verdicts at one head** are accepted when each names its reader and no two of those that count name the
  same one. At the last head every one of them must pass: a failed one is never outvoted. Condition 1 says which
  verdicts count there, those on a later docs commit among them.
- **Waivers.** Where two verdicts that name one head failed, a waiver counts only with the `reader:` whose finding it
  waives, since finding 1 of the one is not finding 1 of the other. A waiver that names a reader never counts for
  another.

"Passing" means here what it means in condition 2: PASS, PASS-WITH-MINORS, or FAIL with every Must-fix waived.

**Known limits:**
- A task that a role calls risky, though the list does not name its files, is unknown to the tool.
- The tool believes the size in the ticket. Whether it is true, the one reader looks.
- Where the records have a branch of their own, no ticket is read, and every risky change needs two readers.
- After a rebase no verdict fits, as with one reader.
- Where the two readers met at an earlier commit, a FAIL from the last head on is not answered by a later pass under a
  third brief, neither the FAIL's nor the merge's. A pass under one of those two answers it, or the waivers.
- If B's first answer was never put on record, the tool cannot know that B read what A read. A must then read again at
  the last head, and the refusal says so.
- The tool counts readers by the ids in the records. It does not check that an id belongs to a real reader.
- What a later commit adds in a listed file touched before, or in a file off the list, is seen by B alone, also when it
  is more than a mend.
- The lane's state line is held against the record after `Verdict:` only, not against the other reader's.

**Branches stay linear.** The tool refuses any commit in `origin/main..<head>` with more than one parent. The
first-parent walk above cannot see what a merge commit hides: `git merge -s ours` brings a commit's changes in
under a merge whose first-parent diff is empty, so unreviewed code, or CEO-gated text the CEO never saw, would pass
under a verdict or go bound to an earlier head. The cost to honest work is small: never update a branch by merging
`main` into it. The tool merges the reviewed head onto the current `main` itself, so an update is not needed.
When that merge conflicts, or the suite fails on the merge result, rebase the branch onto `origin/main` and have it
reviewed again.

## Every refusal

Each refusal to merge prints `REFUSED: <reason>` and exits 2. The only thing a refusal changes is the fetched
remote-tracking refs; with `--on-github`, a refusal after the push of the passing branch has also made the merge commit
public and started a run on GitHub (the branch itself is deleted).
A run that ends by itself always removes its own scratch worktree; a run that is killed cannot, and the next run
removes it ("The run lock"). The tool never prunes any other worktree's entry, and a failed clean-up is a warning,
never a failure after a push. (A re-run that finds the branch already merged is not a refusal to merge: it may still
fast-forward the main checkout. A busy lock is not a refusal either: it prints `BUSY:` and exits 5.)

- The branch is not `issue/<slug>`, the head is not a full lower-case sha, or the brief id is malformed.
- `origin` has no such branch, or the branch is not at the head named. When the branch is only in this repository,
  the refusal names `--local-branch`.
- With `--local-branch`: `origin` has a branch of that name or cannot be asked, this repository has no such branch,
  or it is not at the head named.
- `origin/main` has no readable `.claude/atrio.json`, or that config and the main checkout's own config name
  different integration branches, or the main checkout's config cannot be read.
- **A malformed key of the three** (`integration_branch`, `required_check`, `records`): every merge is refused
  until the config is right ("The three keys for an adopting project").
- The branch shares no history with `main`.
- **A governing path**, or any name outside the plain set (see `docs/path-classes.md`), in any commit or in the net
  diff. Always refused, even with a verdict and a go.
- **A main-only path**: a change, or either side of a rename, under `board/**` (any depth, any case) or under
  another `main_only` pattern of the config.
- **A mode** other than 100644 and 100755 on either side of any entry: symbolic links and submodules.
- **An ignored name**: a name `git check-ignore --no-index` reports under the ignore rules of `origin/main`.
- A name that is not valid UTF-8, or has a `..` segment.
- No stage-2 verdict at the last non-docs head or a later commit; a stage-1 verdict; a verdict for an earlier head;
  without a list `risky`, two verdicts for one head that both count; several verdicts that count together, one of which
  names no reader or failed; the commits that need review do not form one line.
- **A risky change without its second reader**, where it is no smallest task, a verdict or a waiver that does not say which reader it belongs to
  where that must be known, two verdicts of one reader at one head that both count, or a malformed list `risky` ("A
  risky change: two readers"). The refusal names the risky files, the reader who passed, and the head at which the
  other one is missing.
- **A risky change whose two readers met at an earlier commit,** when the branch touches a new name on the list after
  it (the refusal names the file), or another reader's FAIL there or later stands (it names the reader and the commit).
- A FAIL whose Must-fix has no waiver, or whose `ceo_only` finding has no CEO waiver; a FAIL under another brief too.
- A CEO-gated path without a go that matches the branch, the last gated head and every gated path.
- **A merge commit** in `origin/main..<head>`: any commit with more than one parent.
- The config on `origin/main` lacks any of the seven required patterns (the list at the top): four as governing
  (`**/.claude/**`, `**/.mcp.json`, `**/.worktreeinclude`, `**/.gitattributes`) and three as CEO-gated
  (`**/CLAUDE.md`, `**/CLAUDE.local.md`, `**/AGENTS.md`).
- The branch does not merge cleanly into the current `origin/main`: rebase it onto `origin/main`.
- **A suspect instruction file** (`CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, at any depth, any case) in the
  merge result, whether or not the branch touched it: not strict UTF-8, holding a NUL byte, or holding an `@` not
  directly after an ASCII letter or digit, or whose index entry is not a blob. See below.
- **A checkout attribute on an instruction file**: `filter` or `working-tree-encoding` set to anything but
  unspecified or unset, from any `.gitattributes` in the merge result (`git check-attr --cached`). See below.
- **Private text** in what the branch adds, in its name or in the merge commit's message ("The search for private
  text"), or a private list that cannot be used.
- **No `premerge.py` beside the tool.**
- **A `.git/info/grafts` that is not empty** in this repository ("Replaced objects", above).
- **Text outside the allowed set** in a CEO-gated, governing or instruction file of the merge result, whether or not
  the branch touched it: any character but printable ASCII, TAB, LF, CR directly before LF and the few the config
  allows, or a file that is not strict UTF-8. See below.
- **A guard that does not start** on the merge result: the guard entry is missing, crashes, denies or prints on a
  harmless call, or does not answer in time. See below.
- The merge result changes a name the branch's own diffs do not show, or fails the same path checks.
- The required check fails, times out, or changes a tracked file.
- **After a board-only move of the base,** any refusal above found again on the new base, said under the line "the
  base moved on the board only, from A to B, and the checks run again on the new base refuse the merge": a verdict
  withdrawn, doubled or turned FAIL, for one. So does a failure or a time-out of the marked tests on the new tree,
  or a tracked file they changed.

Every name is listed with `git diff --raw -z --no-renames`, so a rename shows both of its sides and no name is
quoted.

## The lane's state line

Since `0fe9553` (brief `atrio-20261216-2`, backlog item 111) the tool refuses to merge a lane whose lane file does not
say so first. **Since 2.10 no lane file is written, so nothing here is asked for a ticket's branch.** It holds only for a brief from
before 2.10 that is still in work.

- **The lane file** is `briefs/<brief>/lanes.md` under the records folder, read at the commit the records are read
  from.
- **Its `## Lanes` list** names each lane as a bullet that starts with `**Lane <name>**`, with the lane's branch
  (`issue/...`) in the bullet.
- **A state line** is a bullet under `## Lane states` that starts with a date, an optional `hh:mm`, an optional
  `UTC`, and then `Lane <name>:`. The time is read as UTC whether or not the word is there. A date with no time
  counts as that day's 00:00.
- **The rule:** the lane's newest state line may not be older than the verdict record it merges on. The verdict's
  time is the author time of the newest commit that touched the verdict file, to the minute: a rebase rewrites the
  committer time and never the author time. A state line one minute older still holds, for a line and a verdict
  committed together.
- **Two refusals.** A lane with no state line, or an older one, is refused with the line to write. A branch that no
  entry of a `## Lanes` list names, where the list names other branches, is refused: add the lane to the list.
- **Nothing is refused or said** when the branch has no verdict file (a docs-only branch), when the brief has no
  lane file, or when the lane file has no `## Lanes` list that names a branch (an older form).
- **A named limit:** state lines are UTC, and the board page's refresh time is local (`docs/atrio-check.md`, "The
  board mode").

## The instruction-file check

Claude Code's memory files may pull in another file's text with `@path`. An imported file is then read as part of the
instruction file but is not itself an instruction file, so it classes as docs and could change unreviewed what a
reviewed and CEO-approved `CLAUDE.md` says. The CEO ruled the check
(`board/decisions/2026-12-11-lane-c-import-check.md`): the tool does not try to know what Claude Code treats as an
import, because any guess at Markdown (fences, indented code, code spans, odd space characters) can be bypassed.
It applies one blunt rule to every instruction file in the merge result (the index, not a working tree), and refuses
the file when:

- its bytes are not strict UTF-8, or hold a NUL byte; or
- it holds any `@` not immediately preceded by an ASCII letter or digit (`[A-Za-z0-9]`). That includes an `@` at the
  start of the file or of a line, after a space, a tab, a Unicode space, U+FEFF or NEL, or after punctuation.

The refusal names the file and the line, and says why. `user@example.com` and `a@b` pass. The accepted cost: a
harmless `@` in a code example or code span inside an instruction file is refused too; write such a file's examples
without a bare `@`. The check covers files the branch did not touch, because a branch can change an imported file
without touching the importer. Claude Code's import syntax is recorded in `docs/harness-facts.md`; the tool does not
depend on that record, since it does not parse the syntax.

### Checkout attributes

A stored instruction file is not always the file Claude Code reads: a `filter` (for example `lfs`) or a
`working-tree-encoding` attribute changes the bytes at checkout, after review. `**/.gitattributes` is therefore
governing (`board/decisions/2026-12-11-gitattributes-governing.md`), and the tool also refuses a merge result in which
any instruction file (the same set and cases as above) has either attribute set to a value other than unspecified or
unset. It asks `git check-attr --cached -z --stdin` in the scratch worktree, against the merge result's index, with
every name fed NUL-separated so none is quoted. The check covers an attribute set by a `.gitattributes` in any
folder, and ignores a filter on any other file. An index entry that is not a blob is refused instead of read as empty.

`git check-attr --cached` also reports attributes from the repository's `info/attributes` and from
`core.attributesFile`, so a filter or encoding set there is refused too. A stated limit: it does not report a
`.gitattributes` that sits in a working folder but is not in the index, although git applies that file at checkout.
Such a file cannot arrive by a merge, so the tool does not check for it.

## The allowed text

The CEO ruled (`board/decisions/2026-12-11-invisible-text.md`) that no CEO-gated, governing or instruction file may
hold text a terminal and `git diff` do not show, since a go would approve words the CEO cannot see. The CTO's forward
line, under that ruling, turned the list of hidden categories into an allowlist: hidden text takes many forms
(format characters, private use, unassigned code points, control characters, variation selectors, line separators,
Hangul fillers, the combining grapheme joiner, braille blanks), and a list of forms always lags. Over every
CEO-gated, governing or instruction file in the merge result's index (classed by the same rules as above, plus the
instruction files at any depth and in any case), the tool refuses the merge when the file:

- is not strict UTF-8 (a file that does not decode, binary or not, cannot be read as text; an instruction file that is
  not UTF-8 is already reported by the instruction-file check), or
- has an index entry that is not a blob, so there is no text to check, or
- holds any character outside the allowed set: printable ASCII U+0020 to U+007E, TAB, LF, CR directly before LF (so
  CRLF files pass; a lone CR can overwrite a line on a terminal), `§` U+00A7, `…` U+2026, `≠` U+2260, `→` U+2192,
  and since 2026-12-17 the middle dot U+00B7 and four box-drawing characters, U+2500, U+2502, U+2514 and U+251C.
  Everything else is refused, including NUL, ESC, DEL, the byte-order mark, an em dash, an accented letter and an
  emoji.

The set is the `allowed_text` key of the config on `origin/main`:
`{"ranges": [["0020", "007E"]], "chars": ["0009", "000A", "00A7", "2026", "2260", "2192", "00B7", "2500", "2502",
"2514", "251C"], "cr_before_lf": true}`. The last five came in the CEO's window of 2026-12-17
(`board/decisions/2026-12-17-allowed-text-five-characters.md`): they all show on a terminal and in `git diff`, and
`README.md` and `docs/vision.md` use them. Code points are 4 to 6 hex digits; the keys are exactly these three. With
no key the built-in default (`ALLOWED_TEXT_DEFAULT` in `tools/merge.py`) applies, and it still holds only the first
six characters. A project whose config has no key gets the narrower set. A malformed key refuses every merge, checked next to
the config gate. The config is governing, so a branch that changes `allowed_text` is refused like any governing
change: the set grows only in the CEO's window.

A refusal names the file, the first three offending characters with their code point, name, line and column, and the
count. Strict UTF-8 never decodes to a surrogate, so a surrogate can only arrive as bytes `ED A0 80` to `ED BF BF`,
which the first rule refuses; the tests cover that end to end and the scan on a lone surrogate given as text. The
tests also run main's rename script on a clone and check that the converted tree stays inside the set. `main` passes
(read 2026-12-17 with `check_invisible_text` on the config above: no reason).

A class change reaches this check too. When `aa5c495` classed `README.md` and `docs/vision.md` CEO-gated, the scan
began to read them. They held 6 middle dots and 72 box-drawing characters, so every merge was refused until the
CEO's window widened the set. Nothing yet checks a file's text when it gains a class (backlog item 92).

## The guard must start

With the guard armed, `.claude/settings.json` runs it on every tool call and blocks the call when the command fails
(`docs/atrio-guard.md`), so a change that stops it from starting would lock every window of the project
(`docs/architect-findings.md` A9). The required check therefore also proves, on the merge result, that the guard
starts. The tool exports the result's index to a probe folder beside the scratch worktree (with an empty `.git`
folder, which the guard wants in a main checkout) and runs the guard exactly as the hook does:
`<interpreter> -I <script> <entry>`, with `CLAUDE_PROJECT_DIR` set to the probe and a PreToolUse call on standard
input. The interpreter is the tool's own.

**Which script.** The one the result's own `.claude/settings.json` runs. Each hook command that names a `.py` is read in
these forms: `"$CLAUDE_PROJECT_DIR/x.py"`, `"$CLAUDE_PROJECT_DIR"/x.py` (the docs' form), `${CLAUDE_PROJECT_DIR}/x.py`
and a path relative to the project (`x.py`, `./x.py`). Any other form that names a `.py` (an absolute path, another
variable, `~`, `..`, a command that does not parse) refuses the merge, and so does a named script the result does not
have: the tool never falls back silently to a guess. A script followed by `role`, `subagent` or `session` is a guard and is probed
(`session` since `6a95529`, 2026-12-13), so the rename needed no edit to the tool. This repository's settings file names `tools/atrio_guard.py subagent`, and
the tool reads exactly that script from it (checked on 2026-12-12). With no settings file, or none naming a guard (a
project whose guard is not armed), the constant `GUARD_ENTRY` in `tools/merge.py` (`tools/atrio_guard.py`) stands in.
A settings file that is not JSON refuses the merge. So does a hook command that names `role`, `subagent` or `session` but yields no
guard script the tool can read (a `-m` module form, an option), a `$` inside single quotes, and a `.py` that is not a
word of its own (inside a quoted `-c` program, or after a `#`: no comments are read).

**Which calls**, for each guard script. The guard only answers; a probe Write names a file that is never created.
- A main-window call, as a role window sends it: no `agent_type`, and the hook fields `session_id`,
  `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `tool_use_id`, `tool_name`, `tool_input`. One call
  per kind of tool (Bash, Write, Read, Agent, Edit, SendMessage) goes to the `subagent` entry, which must pass each: a
  guard broken only for the main window, or only for one tool, would block every window.
- From an unnamed sub-agent type, also to `subagent`: a Bash `echo`, a Write outside the project, and a Write to a
  docs-class path in the project, which runs the guard's path classing and record checks.
- When the config's `write_allowlist` has a role that holds a seat (cto, architect or tl), a seat file is written in
  the probe and two Writes go to the `role` entry for that role: one outside the project and one to a path on the
  role's allowlist. Both must pass, so the role entry runs past the seat check, the class check and the allowlist.
  One role is probed, the first by name: with this repository's config that is `atrio-architect`, and the allowlisted
  path is its state file. The second Write is skipped when the role's allowlist yields no path that is neither
  governing nor CEO-gated.
- A Write for an unknown role to the `role` entry, which must answer with a well-formed PreToolUse deny and exit 0.
- **When a hook of the result's settings file runs the script as `session`,** that entry is probed as well: a window
  that holds no seat sends one call per kind of tool and a Write to a docs-class path, and each must pass; the
  holder of the probe's seat sends the role's two Writes, and both must pass; and with a seat file that is not JSON
  beside it, a Write from the window that holds no seat must be denied with a reason that names that file. That
  last call is the way back from a broken seat file, proven on each merge. This repository's settings file
  names `session` since `11704aa` (2026-12-13), so from the next merge on these calls run for real; until that
  merge they have run only in the tool's tests.

An allowed call is exit 0 with nothing on standard output and nothing on standard error, within `GUARD_TIMEOUT`
(30 s). A missing script, a syntax error in the guard or in `tools/atrio_paths.py`, a crash, a deny where an allow is
expected, noise or a time-out refuses the merge. This runs before the suite.

The list of calls and the one way of running the guard are shared with the setup check (`tools/atrio_check.py`,
`docs/atrio-check.md`), so what `/atrio` checks before arming a project and what each merge proves are the same
calls.

A named limit: the probe runs the guard with the tool's own interpreter, not with the one the hook command names
through its variable. A missing or wrong interpreter variable in a machine's untracked settings still locks that
machine's windows, and no merge can show it (`docs/atrio-guard.md`, "Locked out").

## The tested tree

The tool writes the merge result's tree (`git write-tree`) before the instruction-file checks, runs the suite, and
refuses if the index tree changed meanwhile. The merge commit is built from exactly that tree
(`git commit-tree`, parents the base and the branch head), so the commit is the tree that was checked and tested.

The one exception is a board-only re-merge: its commit is built from the tree of the second merge, which the suite
did not run on. That tree passed every other check itself, differs from the tested tree in the board's move and
nothing else (compared by object id), and passed the marked tests, or the tree on the first new base did ("When `main`
moves during a run"); with a project's own check no test runs again.

## The run lock

One run at a time per main checkout. The tool takes the lock before its first fetch and lets go after the
fast-forward, so the push, a re-merge and the fast-forward all happen under it. A run that finds it held does nothing
else: it prints `BUSY: another merge run holds the lock (seat S, started T). Nothing was changed; run again when it
ends` and exits 5. It does not wait.

- **Where.** The file `atrio-merge.lock` in the main checkout's git folder (`git rev-parse --git-common-dir`):
  outside the working tree, never tracked, never deleted.
- **What holds it.** The operating system, not the file's being there: one byte of the file, far past its text, is
  locked through the open handle (`msvcrt.locking` on Windows, `fcntl.flock` elsewhere). When the holding process
  ends, however it ends, the lock is free at once. So there is no stale lock and no rule for breaking one. A child
  process that outlives the run does not keep it.
- **The holder's line.** The first line of the file is one JSON object: the seat (the seat file in the main
  checkout that names the run's session, else "unknown"), the start time in UTC, the process id, the branch, the
  head and the run's scratch folder. It is a label for people and for the clean-up below; nothing reads it to
  decide who holds the lock. A run that ends clears it.
- **After a run that died.** A line found by a run that has just taken the lock means the last run never cleared
  it. The new run writes its own line, prints a warning that names the dead run's seat, start time, process and
  scratch folder, then removes the worktrees inside that folder and the folder. It removes them only when the folder
  has this tool's shape, a folder named `atrio-merge-...` directly in the temp folder; a line that names anything
  else removes nothing. The clean-up never fails the run.
- **A lock that cannot be taken for another reason** is exit 1, never "busy": an error of the lock call other than
  "held" (a full disk, a failing drive) says "cannot take the merge tool's run lock", and a lock file that cannot
  be opened fails the same way with the system's own words.
- A run refused in the instant before the holder has written its line is told "seat unknown".

**When a run is killed,** look whether its suite still runs, and end it. In parts on Windows it ends with the tool. On
Linux and macOS, and wherever the suite is one run, the kill may leave it running: it
then runs beside the next run and keeps the dead run's scratch folder in use, and the next run can only warn that
it could not remove it.

**A scratch folder from before the lock** (a run killed before 2026-12-14 left no line) is not cleaned by the
tool. With no run on, delete the `atrio-merge-...` folder from the temp folder by hand, then run `git worktree
prune` in the main checkout: it drops only entries whose folder is gone.

Named limits:
- **One machine, one main checkout.** The lock lives in that checkout's git folder. A run from a second clone, or
  on another machine, does not see it; between two such runs the plain push still decides, and the loser gets the
  re-merge or exit 3.
- **Two faults in a row** (lane M's review, N1): the new run replaces the dead run's line before it cleans up. If
  the new run then dies during that clean-up, the first dead run's worktree and folder stay until removed by hand,
  as above.
- **A crafted line:** a dead run's line whose scratch name holds a NUL character makes the clean-up fail the run
  once with exit 1. Writing such a line needs write access to the git folder.
- The `fcntl` branch has been read and not run: the reference machine is Windows.

## When `main` moves during a run

The suite takes half an hour or more (31 to 56 minutes in the merges of 2026-12-22), and three role windows commit
to `main` all day. A push to `main` during a run rejects the tool's push. What happens next depends on what moved.

**The board only: the tool merges again, without the required check.** This holds for the built-in suite and for a
project's own check; with the second no test runs again ("The three keys for an adopting project"). No branch can touch a
main-only path ("What the tool trusts"), so a board commit cannot change what the branch does. The tool fetches, and
carries on only when all of this holds:

1. The tested base is an ancestor of the new base. Every commit between them is compared with each of its parents,
   merge commits included, and the net move is compared too; a move that puts code in and takes it out again does
   not pass.
2. Every changed name is a board change in the narrow sense: valid UTF-8, a regular file (or absent) on both sides,
   docs-class, and under a `main_only` pattern. A governing or CEO-gated name under `board/` (`board/CLAUDE.md`,
   `board/.gitattributes`, anything under a `board/**/.claude/`), a symbolic link and a submodule do not pass.
3. The merge is built again on the new base, in a second scratch worktree, by the same function that built the
   first: the config, the branch's names and commits, the records and the acceptance conditions, the merge, the
   result's names, the instruction files, the allowed text and the guard probe. A check added to that function is
   repeated without anyone remembering it. A refusal found here is a refusal (exit 2): a verdict withdrawn while the
   suite ran stops the merge.
4. The new result differs from the tested one exactly as the new base differs from the tested base, entry for
   entry, with modes and object ids.
5. The tests marked `real_checkout` pass on the new tree and leave it unchanged (below). They run on the first new base
   only: when the board alone moves again, their result stands. Is that base gone from `main`, because its history was
   rewritten, they run again. With a project's own check no test runs again ("A re-merge with a project's own check").

Then it pushes the new merge commit, which names both bases. If that push is rejected too, it starts again from the
fetch, always against the base the suite ran on: at most ten rebuilds in one run, then exit 3. Points 1 to 4 are done
again each time, and the records are read again before each push.

**Anything else: exit 3.** A commit to code, to `docs/**` or to any other path that is not main-only, a rewritten
history or a base that kept moving. Nothing changed on origin; the same command, run again, does the whole check
on the new base. So a docs push during a run still costs the run.

**A push that origin refused though `main` did not move** is exit 3 as well, with any required check. Run again, the
command is refused again: the reason lies on origin. The usual one is a branch that takes pull requests only, and the
message names the way out ("A branch that takes pull requests only").

**The marked tests.** The suite's result is carried over the first board move only for tests that cannot see a board
file. A test that lists or walks this repository's own checkout can, so it carries the pytest marker
`real_checkout` (registered in `pytest.ini`, with the rule), and the tool runs the marked tests again on the first
new base: 27 tests when the rule merged, 46 s at the first real re-merge. A project that marks none passes this
step. A test in `tools/test_merge.py` keeps the known ones marked.

A named limit: the marker is a convention. A test that reads a board file and does not carry it is not run again
after a board move, and the next full run is the first to see what the move did to it. Whoever writes a test that
lists tracked files or opens a path under `board/` marks it. Another: after a second board move the marked tests have not
seen the newest board either, and the next full run is the first to.

## Re-runs

- When `origin/main` already holds the head, the tool reports "already merged" and only retries the fast-forward.
  That run takes the lock like any other.
- Exit 3 and exit 5 changed nothing: run the same command again, after the other run for exit 5. Not so when the
  message of exit 3 says that the base did not move: origin takes no push to it, and a re-run is refused too ("A
  branch that takes pull requests only"). (An exit 3 with
  `--on-github` leaves `main` as it was, but the merge commit was public and GitHub checked it.)
- **What the other roles hold during a run.** The TL announces a run. Since the re-merge, a pushed board commit
  no longer costs it. Two things still do, and nothing enforces either (finding A11):
  - a push of anything that is not main-only, a docs commit included: exit 3, and the whole run again;
  - a commit in the main checkout that is still unpushed when the run ends: the fast-forward refuses, exit 4.
- The main checkout has role windows committing to it. The tool fast-forwards it with
  `git merge --ff-only --no-overwrite-ignore`, only when it is on `main`. It never resets, stashes or forces. When
  git refuses (local commits, a conflicting local change, a local ignored file in the way), the tool prints "merged on
  origin; main checkout not advanced" and exits 4.
- **After exit 4** the merge is on origin and nothing is lost; only the checkout is behind. Whoever owns what is in
  the way clears it, then the same command is run again and tries the fast-forward only:
  - *an unpushed commit:* its author brings `origin/main` into the checkout and pushes. A rebase of that one commit
    keeps `main` in one line, but git refuses a rebase while any tracked file has an uncommitted change, another
    role's edit included, and no role stashes another's work; a plain `git merge origin/main` works with such edits
    in place and leaves one more merge commit on `main`. Once the checkout holds the merge, the re-run reports
    "already merged" and exits 0 (both tried in a scratch repository on 2026-12-14);
  - *a conflicting uncommitted change or an ignored file in the way:* its owner commits it or moves it aside.

## The merge commit

It names the brief, the branch, the head, the verdict file (or "none (docs-only branch)"), each waiver and go file it
relied on, and the suite's result line: the literal one of one run, or the sum that the tool makes of a run in parts
(with `--on-github`, in its place GitHub's check and the passing branch, with no test count). A run with `--local-branch` adds `Branch taken from: this repository,
not origin`.

Where more than one verdict counted, `Verdict:` names the one at the last head (the first by file name, when several
stand there), and the other verdicts the merge relied on follow as `Record:`, before the waivers and the go. They
are no list of every verdict. Where a smallest task went in on one pass, its ticket stands there as a `Record:` too. Where the second reader's pass is at an earlier commit, another reader's answered FAIL
from there on is among them, with the pass or the waivers that answered it; so is an answered FAIL under another brief
from the last head on. One there that the same reader's newer verdict under the same brief replaced is not named, since
only the newest is read there. The last reader's own FAIL after that commit is not named, unless it is an answered one
under another brief from the last head on; and after two passes at the last head no FAIL at an earlier commit is.

After a board-only re-merge it carries three more lines, so that a reader sees the suite did not run on the commit's
own first parent: `Tested base:` (the base the required check ran on), `Base:` (the new base, with the number of
board commits between the two) and `Marked tests on the new base:` with those tests' literal result line. When the board
moved again after they ran, that line begins `Marked tests on the base <commit>:`, and `Base:`
says that they did not run again on the new one. With a project's own check it is the sentence that the tests that read
the board did not run again. The records it names are the ones read on the new base.

Where a project keeps its records on another branch, the commit also carries `Records: origin/<branch> at <commit>`:
the commit of the records branch the verdict was last read at, since the merge's own parents no longer say it.

## The three keys for an adopting project

The tool was written for this repository. Three keys of `.claude/atrio.json`, read from the integration branch on
origin like the rest of the config, give it another project's shape (the CTO's ruling `atrio-20261214-1/cto/2`;
merged 2026-12-14). Nothing else of the shape is configurable. A key that is absent means this repository's value; a
key that is malformed refuses every merge.

| Key | Absent means | What it sets |
|---|---|---|
| `integration_branch` | `main` | the branch merged into: a plain branch name, never under `issue/` |
| `required_check` | this repository's suite | the command run on the merge result, as a list of words |
| `records` | `{"path": "board"}` | where verdicts, waivers and gos are read: `<path>/reviews/` and `<path>/decisions/`, on the integration branch, or on the branch `{"branch": ..., "path": ...}` names |

**The required check.** The words are run as given, with no shell, in the scratch worktree, with nothing on standard
input and the same time limit as the suite ("The time limit", below). `{python}` as the first word stands for the
tool's own interpreter, so no tracked file holds a machine path. A project's own command passes on exit 0 and on nothing else: the project
is the judge of what passing means, and the last line it prints goes into the merge commit. The built-in suite
keeps its stricter rule (exit 0 and a `N passed` line).

**A project whose build or tests are still red, or missing.** Without the key the tool runs this repository's suite there
and refuses every merge. So the set-up names one fixed command of the project, for example `["{python}", "tests/check.py"]`,
and nobody changes `atrio.json` for it later. The first task writes that script. The command runs on the joined code, so
the branch's own script counts for that first merge already. The script asks for what holds by now, and each task adds the
tests it makes pass. **It may only grow:** the team writes the check that lets its own work in, and the tool can't see
that a check was weakened. Taking a test out or weakening one is a must-fix for the reader, unless the ticket asks for it.
Decided: the Architect and the CTO, 2026-12-30. Tried that day in a made-up project on Windows: a first merge that brought
its own check went in, one that failed it was refused, and a later one made it ask for more. **Not `bash` as the first word
on Windows:** started from a program, that name finds the Linux subsystem's and not Git's, and every merge is refused.

**The time limit.** One run of the required check may take 90 minutes (`SUITE_TIMEOUT` in `tools/merge.py`, 5400
seconds). Past that the tool stops it and refuses the merge with exit 2, "timed out after 5400 s", and nothing is
pushed. The limit is there to end a run that hangs, not to judge a slow machine. It was 60 minutes until 2026-12-22
(`09fe103`), and it still is in release v2.8; one passing run that day had taken 56 minutes (`5d3e75f`). It is not a
config key.

**A re-merge with a project's own check.** When only the board moved while the command ran, the tool merges again on the
new base, as with the built-in suite: every other check runs again there, the two results are compared exactly, and the
command does not run a second time. The merge commit names both bases and says `Tests that read the board: not run again
(the project's own check has no mark for them)`. That is the one limit: a test that reads the board is not run on the
newest one, and neither is a check that reads git itself, such as the number of commits. The next full run is the first to
see what the move did to it. What counts as the board is `main_only` and the records' folder; a push of `docs/` or of
anything else still ends with exit 3.

**Records on the integration branch** (this repository's shape, or the same with another folder): the folder must
be docs-class, and it becomes main-only by itself, so no lane branch can carry a record.

**Records on another branch.** The branch may be neither the integration branch nor an `issue/` branch. The tool
fetches it and reads the records at its tip, checks the conditions, runs the check, then fetches it again directly
before the push; when it moved, the conditions are applied again to what it holds now, and a verdict withdrawn
meanwhile refuses the merge. The guard denies a push to that branch by any sub-agent type the config does not name;
a named type is held by its `no_push_to` list, and the setup check refuses to arm a project whose list leaves the
records branch out (`docs/atrio-guard.md`, `docs/atrio-check.md`).

Two limits come with that choice, accepted by the brief for an adopter who makes it (ruling
`atrio-20261214-1/cto/3`). This repository does not have them:
- **One push's length is unguarded.** With the records on the integration branch, git itself ties a merge to its
  records: a record changed during the run moves the branch, and the push is rejected. With the records elsewhere
  nothing ties the two pushes together, so a verdict withdrawn between the last fetch and the push is not seen.
- **The single-writer rule for records is policy there.** The guard classes paths of the main checkout. Records
  written through a second checkout of the records branch are outside it, so any seat can write them; only the
  push is held, and only for sub-agents.

## A branch that takes pull requests only

Many projects protect their branch: it takes pull requests and no push. The merge tool pushes, so it cannot merge
into such a branch, and it opens no pull request. **ATRIO then works on a branch of its own beside it.** Here that
one is `work` and the protected one `main`; the names are the project's to choose.

**Once, when the project is set up:**
1. Make `work` from `main` and push it: `git checkout -b work main`, `git push -u origin work`.
2. The main checkout stands on `work` from then on. The tool moves it forward after each merge only while it does.
3. `.claude/atrio.json`, committed on `work`, says `"integration_branch": "work"`. Where `atrio_adopt.py roles` writes that file, two keys
   of `.claude/atrio/roles.json` do it: `"integration_branch": "work"` and `"protected_branch": "main"`, the bare
   names, without `origin/`. The second one puts `main` beside `work` into the worker's `no_push_to`; in a config written by hand, put it there yourself.

From then on tickets, records, branches and merges go by `work`, and nothing else in this tool changes.

**When the CEO wants the work on `main`:**
1. A person opens one pull request from `work` to `main` and merges it **as a merge commit, never squashed or
   rebased**. No program of ATRIO opens or merges it. GitHub can delete a branch after its pull request is merged:
   leave that off, or `work` goes with it.
2. Then `work` moves forward to `main`, in the main checkout, before anything else is pushed to `work`, a board
   commit included. The Team Lead may do it; the guard lets these commands through:

       git pull --ff-only origin work
       git pull --ff-only origin main
       git push origin work

After a squashed or rebased pull request the second command refuses. `main` then holds the same changes under other
commits, so the two branches have parted, and the next pull request brings the old changes again.

**The limit: one line of work.** Where `work` holds a commit that `main` lacks and `main` one that `work` lacks, the
second command refuses too. That is so when somebody else changes `main`, until the next pull request is merged; and
it is so when something reached `work` between a pull request's merge and the move. In the first case the next pull
request mends it, if it merges cleanly and the work does not need those changes before. Else a person joins the two: in the main checkout
`git pull --no-rebase origin main`, then `git push origin work`. An `issue/` branch cannot do it, because the tool
takes no merge commit there.

**What holds nobody back but the remote:** the guard keeps a worker from pushing to both branches. A role window's
own push to `main` it lets through; there the project's protection is what refuses.

*Tried on 2026-12-27* on a made-up remote whose hook refuses pushes to `main`: a task from its ticket to the merge,
the pull request in both forms and the move (`tools/test_merge_config.py`), and by hand the limit and the guard. No
such project on a real host has been through it yet.

## What it does not do

It is a drift guard, not a security boundary. It does not run a hook as Claude Code does (it runs the
guard script alone, in a probe folder), keep two runs apart across two machines or two main checkouts (the run lock
is one checkout's), run the whole suite again after a board-only move (the marked tests only, and with a project's own check none), tie a merge to
records kept on another branch for longer than up to the last fetch before its push, or check who wrote a record.
It reads
the class of a path from `docs/path-classes.md`'s rules and never guesses at what a name outside them imitates.
