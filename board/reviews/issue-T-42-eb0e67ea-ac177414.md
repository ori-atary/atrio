---
brief: T-42
branch: issue/T-42
head: eb0e67ea42ec95cccc5d2f594a42ebefa2e021bc
round: 2
stage: 2
verdict: FAIL
must_fix: [11]
ceo_only: []
reader: ac177414a4133adb2
---

**I am the first reader, at my second reading.** The header says `round: 2` because I was told so. On the reader's page that number means the second reader, and this verdict must not be counted as one.

All ten findings are mended. But the new part that puts a half-done merge right also runs in moves where nothing broke off. In one common kind of Windows project it stops every move, and the way out it prints leads into a half-done state that `back` cannot leave.

I tried this in made-up projects on Windows with real git. I read only what changed since my last head, and I have not read the other reader's findings.

## The ten findings
1. **Secret in the commit: gone.** The same input now stops, with the real setup check too, and no secret stood in the project's history. With the stop taken out, a test turned red.
2. **Git fails halfway: gone for the case I found.** With `docs/trust.md` held open, `in` and `back` both stop. The same line then finishes, and the old state is back file for file. The part that does this brings finding 11.
3. **Ignored file where a folder comes: gone.** It is saved and comes back.
4. **`.claude/` ignored whole: gone.** `in` stops before anything changes and names each file that would no longer be ignored.
5. **Local settings that came after `start`: gone.** It stops with nothing changed, and the file stays.
6. **Gauge under another name: gone.** The skill has every hook that is not ATRIO's opened with the CEO, and `in` lists each one that stays.
7. **Page answered `stays` but missing: gone.** It stops and names the page.
8. **Untrue pages: gone.** All four say what is so, and the area names them.
9. **Modes of saved settings: gone by reading.** A test holds it, and the public check must show it on Linux and macOS.
10. **A further Team Lead's page: gone.** `back` names it.

The required answer for a settings file that git did not hold does what it says, and no value is printed.

## Must fix

**11. A file that git holds with Windows line ends stops the move, and the printed way out leaves the project stuck.**
- **Where:** `_hashes`, used by `_settle`, which `take_commit` now runs before and after every merge.
- **Input:** `core.autocrlf=true`, which the system settings of Git for Windows set on this machine, and a file committed with CRLF that the move changes. I tried it with `docs/trust.md` and with `.gitignore`. `git status` calls the project clean.
- **Mechanism:** by what I saw, `git hash-object` turns CRLF into LF before it hashes, while git itself keeps CRLF for a file that it already holds so. The hash then fits neither the old nor the new commit.
- **Seen first:** `in` stops with "neither as before the move nor as after it: docs/trust.md". That is untrue, because nobody touched the file. `back` stops with the same words.
- **Seen after doing what the message says,** moving the file out and running the line again:
  - The commit comes in, and then the second `_settle` stops with "Nothing was written", which is untrue by then.
  - The guard is now armed, and the local settings still hold the old gauge and not ours.
  - `back` stopped three times out of three, with the file moved away each time.
- **Comparison:** with `core.autocrlf=false` the same project goes in and comes back.
- **Why it matters:** this is a new fault, from the mend of finding 2. Before it, nothing compared these hashes.
- **Mend:** also take a file as known when its raw bytes, or its text with CRLF folded to LF on both sides, equal the old or the new blob. `_same_text` in the same program already compares that way. Test it with CRLF in git and `autocrlf=true`, through `in`, a broken-off `in`, and `back`. The existing test for Windows line ends holds LF in git, so it cannot see this.

## Should fix

**12. An ignored link to a folder can be lost where the move makes a folder of that name.** Read in the code, not run, since this machine gives no right to make symbolic links.
- **Input:** on Linux or macOS, `docs/notes` is an ignored symbolic link to a folder elsewhere.
- **Mechanism:** `_in_the_way` asks only `isfile`, which is false for such a link, so it is not saved. `_uncovered` takes the path out of its list, because the new commit has a folder there. Git then replaces the link, and `back` does not bring it back. What the link points to is not touched.
- **On Windows,** a junction with a file in it was stopped and named.
- **Mend:** in `_in_the_way`, stop at a link that git does not hold.

## The part that removes files
I looked for a wrong yes in `_settle`. It removes a file only when git's hash of it equals the old or the new commit's, and when it is not one of the saved files. Its content is then in git. A file with other content, a folder in a file's place and a staged change all stop it.

I took out the check of git's index, and a test turned red. So its fault is the other way round: it says no where it should say yes (11).

## Not checked
- Linux and macOS, file modes there, and the public check of this head.
- A real kill of git. I used a file held open instead.
- The live boot, the whole suite, and two runs of `in` at once.