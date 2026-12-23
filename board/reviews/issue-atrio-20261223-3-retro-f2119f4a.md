---
brief: atrio-20261223-3
branch: issue/atrio-20261223-3-retro
head: f2119f4afda32328562542764763cd340422c67f
stage: 2
verdict: FAIL
must_fix: ["M1: one unusual commit stops the listing", "M2: the collector rewrites the index"]
ceo_only: []
---

**Verdict: FAIL.** There are two must-fixes, both small.
Head read: `f2119f4afda32328562542764763cd340422c67f` (the branch still stands there; base `23cfbbe1`). Brief `atrio-20261223-3`, class standard.

## What this change does
It adds `/retro`. `skills/retro/SKILL.md` (about 3 KB) says how to look back over a period and write findings in three parts. `skills/retro/scripts/collect.py` lists the period's tags, commits, reviews, lane lines and records. The lists of shipped skills now name it.

## Stage 1, value and placement: pass
- The CEO asked for it, and it is the smallest of the four skills.
- It duplicates nothing: `git_hours.py` in the roadmap skill measures hours, not records.
- The folder and the class are right.

## Contract
| Line | Result | Evidence |
|---|---|---|
| Ensures 1: a period, a week by default, adjustable, from the project's own records | Met on ordinary histories | Default and `--since`/`--until` tested. M1 breaks it on some valid ones. |
| Ensures 2: three parts per finding | Met | `SKILL.md` §4; all 10 findings of the first page have them. |
| Ensures 3: first run on v2.8 and this week, outside the branch | Met | Page read; see "The first run's page". |
| Ensures 4: tests for what the program does | Met | 8 tests, all passing. None covers M1 or M2. |
| Invariant: no personal data, machine path or other project's internals | Held | I read the whole diff and searched the commit for paths and names. |
| Invariant: writes nothing into the project but its own page | **Not held** | M2. |

I saw no change to the lane's contract, but I did not check the lane file's history.

## Must fix
**M1. One unusual commit stops the whole listing with a traceback** (`collect.py:102-103`).
- **Cause:** the `git log` output is read in text mode and cut with `splitlines()`. That also splits on a carriage return, form feed, U+0085 and U+2028. Any line without three tabs then raises `ValueError`, which `main` does not catch.
- **Reproduction 1:** in a scratch repository, commit with the subject `Fix a<U+2028>b thing` (or a CR, form feed or U+0085 in it), then run `collect.py <repo> --since 2026-12-17 --until 2026-12-23`. Result: `ValueError: not enough values to unpack (expected 4, got 1)`, exit 1, no listing. All four characters fail.
- **Reproduction 2:** set `log.showSignature=true` in a repository that holds a signed commit. The result is the same, because git prints signature lines into the log.
- **Smallest fix:** add `--no-show-signature` and `-z`, split on `\0`, and add a test for each case.
- **Cost of skipping:** a stranger's project gets no retro for any period that holds such a commit.

**M2. The collector rewrites the project's `.git/index`** (`collect.py:125`).
- **Cause:** a period that reaches today runs plain `git status`, which takes the index lock and writes the refreshed index. The script's own header says it "writes nothing but --out".
- **Reproduction:** change only the modification time of a committed file under `board/`, then run `collect.py <repo>`. The index hash went from `7ecd80ff` to `e803bf9b`.
- **Smallest fix:** `--no-optional-locks` before `status`. With it, the hash stayed the same in my check. `skills/compaction-roleopt/roleopt_gauge.py:1279-1282` already does this and gives the reason.
- **Cost of skipping:** the invariant is broken, and in a checkout shared by several roles the lock can collide with another role's git call.

## Should fix
- **S1. The listing is too large on a busy project.** Eight days of this repository gave 1,409 lines and 238 KB; 561 lane lines make up 138 KB of it. Neither the script nor `SKILL.md` warns of this. Print the counts and size first, and cap the lane lines with a "shown N of M" line. Otherwise the reader spends much of its context on pointers.
- **S2. A shallow clone gives false records without saying so** (`collect.py:122`). In a `--depth 1` clone, five decisions from early 2025 were listed as touched this week; the full clone listed none. Detect it with `git rev-parse --is-shallow-repository` and say so under "Not read".
- **S3. `plugins/claude-code/README.md` is now untrue.** It says "The writes in your project wait for your yes at the setup" and lists every write. `/atrio:retro` writes `docs/retro/<last day>.md` with neither. Add it to the list.

## Nice to have
- **N1.** Commits only on a detached HEAD are left out silently (`collect.py:100`).
- **N2.** A file name with a double quote is reported as "not in this checkout", and once more in quoted form (`collect.py:122`). `-z` cures it.
- **N3.** If the records branch was never fetched, every record is listed as "touched but not in this checkout", which hides the real cause (`collect.py:132,175`).
- **N4.** The words that mark a telling commit are English only. "Behebt den Fehler im Prüfer" was not shown. `SKILL.md` should mention `--all-commits` for such projects.
- **N5.** `--days 9999999` ends in an `OverflowError` traceback (`collect.py:191`).

## The first run's page
`<scratch>/atrio-retro-first-run/retro.md`
- **Confirmed by my recount:** 159 review records, 47 of them FAIL, and 6 to 8 records on the three branches it names.
- **Confirmed in the records:** the overruns of GitEnv, Harness, HarnessFU and Cycle-Text; the role-window decision; lanes 107 and Records; the Team Lead's independence; the CEO's request for one list.
- **One wrong citation, in finding 2:** "GaugeFU 2.75x" is credited to the estimates table in `board/briefs/atrio-20261216-2/retro.md`, which does not hold it. The figure `2.75x` does occur in `lanes.md` beside it; I did not read that line. Correct it before the CTO uses the page.

## Tests and checks
- `skills/retro`, `tools/test_build_plugin.py` and `tools/test_git_env.py`, in one process on the exported head: `99 passed in 253.34s (0:04:13)`.
- `git diff --check`: clean.
- My probes in scratch repositories: an empty history, no board and Hebrew file names all work.
- `tools/plugin_check.py` did not run: its `claude-code` mode starts Claude Code, and `codex` is not on this machine's PATH.

**Guard refusals, not worked around:**
- A relative `rm -rf p` in my scratch folder. I used a new folder instead.
- `git checkout` in a scratch clone. I measured the size with a read-only run on the main checkout instead, for a period ending 2026-12-22, so that `git status` never ran there.

## Assumed
- A stranger's project may have signed commits, pasted subjects or a shallow clone; M1 and S2 rest on that.
- The invariant "writes nothing into the project" includes `.git/index`.

## Not checked
- Linux and macOS: read for portability only, nothing run there. I did not look at the public check's result for this branch.
- The skill run live by a model, and the plugin installed.
- The page's spend figures (finding 1), and every claim that rests on `board/state` or on lane files.
- The full suite, as instructed.
