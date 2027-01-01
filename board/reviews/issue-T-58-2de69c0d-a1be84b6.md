---
brief: T-58
branch: issue/T-58
head: 2de69c0de0e1632a6119a0b673bbdc1efb94e548
round: 2
stage: 2
verdict: PASS
must_fix: []
ceo_only: []
reader: a1be84b6b5d156330
---

The meeting's start check now looks for the CEO's page in the board's folder first and at the project's root second, as the other programs do. Each sentence it prints names the page it read, or both places when there is none. The change is rightly called risky; I read it so and found nothing to mend.

**Should it be there:** yes. It is the one program the design names, it stays inside the ticket's `area`, and it touches nothing under `not`. The key results and the definition of done have not changed since the ticket was made.

**Key results**
1. **True.** I drove the real command line (`open`, then `start` and `guard` as the hooks call them) in scratch projects. With the page at the root only, the window names the bullets from `BOARD.md`. That held without a config, with `records.path` set to `docs/journal`, and with no board folder at all. The guard lets the window read that page.
2. **True, by my own count.** I searched every file outside `docs/` and `board/` that names the page. All of these already look in both places, so none needs a reason in the ticket:
   - `tools/atrio_asks.py` (`_page_rel`), and `tools/atrio_status.py` through it;
   - `tools/atrio_check.py`, in `--caps` and `--board`;
   - `skills/atrio/atrio_adopt.py` (`front_page`), and `atrio_bring.py` and the gauge's `front_page` setting through it.

**Definition of done, "one way for all":** true as the design agreed it. The meeting keeps a function of its own, and a test holds it equal to `_page_rel` in the four cases, for two board folders.

**What I tried beyond the builder's tests**
- **The change taken away:** 9 of the 10 new tests turn red. The tenth (an unreadable page in the board does not give way to the root) passes on `main` too, because `main` never fell back. It turns red when I add a fall-back, so it does hold the new rule.
- **Seven breaks of my own:** six turn a test red (order swapped, a fall-back on an unreadable page, each sentence's old wording, the folder's page put back). The seventh, `isfile` swapped for `exists`, stays green. That is the case of a folder named `BOARD.md`; I tried it by hand and the head behaves right both ways, so it is no finding.
- **Odd pages at the root:** an empty page in the board beside a full one at the root (the board's wins and is named), a byte-order mark with Windows line ends, a lower-case name on Windows, 30 bullets, neither page. Every sentence was true.
- **Old tests:** none changed, removed or switched off; the test file has 44 added lines and no removed ones.
- **Tests in my copy:** `tools/test_atrio_meeting.py` with `tools/test_skill_copy.py`, 607 passed and 2 skipped; the setup's four meeting tests and `tools/test_known_skips.py` passed. Both copies of the program are byte-equal.
- **Public:** the diff and both commit messages hold nothing personal and no machine path.
- **Load:** judged by one start of a window, which now asks once more whether a file is there.

**Findings:** none.

**Two things to carry into the result (no findings)**
- **Every meeting folder written before says `Hands NOT tied` after the merge, until `open` runs again.** The folder's own page changed, and the check reports `CLAUDE.md is not as it is written`. I saw this, saw `open` mend it, and saw the same on the way back. `docs/meeting.md` says to run the command again after a release, but here the main checkout is live, so it starts at the merge. The design's "Nothing is stored" is not quite so.
- **The last sentence of `docs/notes/project-copy.md` (line 17) becomes untrue at the merge.** The ticket puts it outside the `area` and gives it to the Architect afterwards.

**A line proposed for `docs/trust.md`, section 3:** "A change to a text that `open` writes unties every meeting folder written before it: the result says so, and the way back names the second `open`."

**Not checked**
- Linux and macOS: the public check's run.
- The whole suite.
- A live window opened by a person.
- The plain session's build: that line is the Team Lead's, and I did not look at it.
- The extension in its own repository.
- The first reader's findings: I did not read them.

My copy and scratch files are taken away; the worktree is unchanged.