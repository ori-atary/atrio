---
brief: T-40
branch: issue/T-40
head: 2b5324f503407f7cea8056f4e0fbdf8b93deead7
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a0b8b5aa060578d17
---

I am still the first reader. `round: 2` is the number I was asked for and means my second reading, although the reader's page uses 2 for the second reader.

The board step fills a new project's pages from `roles.json`. With this commit it also stops where it would write a second board, and the gauge's page carries the project's own numbers and branch.

**Key results**
1. **True, but for the one page that the CTO allows by name.** `.claude/atrio/PROFILE.md` is written by no step. T-18's ticket now asks for it. Every other path and address is there, and now a test holds it.
2. **True.** The gauge's own gate 3 takes all three state files in a test. The board's check finds nothing stale once the page has a time.

**Definition of done**
- **The gauge's page and the glossary:** met as the CTO's dated line now words it. `OURS` names each place that may differ.
- **No page asks for an estimate:** true for the new pages. The old forms `brief.md` and `lanes.md` still do, until T-34 takes them out.

**My seven findings**
1. **Gaps and addresses held by no test: gone.** I broke two of the three addresses, and put our own value back for the gauge's path, `gauge-failures.md`, the consult, the name, the branch and one number. A test turned red each time.
2. **`main` in a project with another branch: gone.** In a made-up project on `trunk`, the page says `trunk` and nowhere `main`.
3. **Pages not read back by their own readers: gone.** Tests now pass them to gate 3, the gauge's start text, `atrio_asks.py` and the status page's reader of "Blocked".
4. **The count of gaps in the ticket: gone.** The CTO decided it, with date and reason.
5. **A broken `roleopt.json` called "old words": gone.** It is now called "not a JSON object: fix it", and nothing is written.
6. **A front page at the project's root: gone.** `PROJECT.md` names the page that was kept.
7. **Untrue docs: gone in both pages.** The comment above `STATE_HEADINGS` in `roleopt_gauge.py` is still untrue. It lies under `not`, so it must stand in the ticket's result, as you say.

**The rest of the commit, read as new code**
- **The stop against a second board** works before `roles`, with another `--board`, and after the folder in `roles.json` was changed later. It wrote nothing in any of these cases. Its harmless neighbours pass.
- **The four numbers** follow the gauge's `place_lines`. With a setting of 650,000 the page gives 530,000, 580,000 and 616,000. The three steps are a copy of the gauge's plan; the reason stands beside them, and a test holds them equal at four settings.
- **A limit, named in `docs/notes/project-copy.md`:** where the machine's `LOCAL.md` gives a seat another setting, the page's numbers are wrong for that seat.
- **I took out or broke 16 places in all,** the new stop, the broken-file message, the root page and the floor of the numbers among them. Each turned a test red.
- **Old tests changed in this commit:**
  - `test_board_step_follows_the_records_path_and_the_board_option` no longer lets `--board` differ from the values. That follows from the new stop.
  - The case `[]` in the old-words test now expects the new message.
  - None was taken out or switched off.
- All changed files are inside the new `area`, and nothing private is in the diff.

**No new findings.**

**What I ran:** the six test files of the place and `tools/signing/test_signing_words.py`, in a clean copy of this head: 654 passed, 41 skipped.

**Not checked:** the whole suite, which is yours and still has to be green on this head; Linux and macOS; `tools/plugin_check.py`; a signing run; a live session.