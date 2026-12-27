---
brief: T-33
branch: issue/T-33
head: 18aff18e4872596f1b9c8f93c5dbedfb520b2d5b
round: 1
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: []
reader: a782ff75bead3a304
---

`atrio_adopt.py roles` fills eleven templates and two settings files for a new project from `.claude/atrio/roles.json`. It should be there, sits in the right place, changes nothing outside `area` and nothing under `not`, and changes no old test. The code did the right thing in everything I tried. The one must-fix is missing tests for five of its refusals.

**Key results**
1. **True.** I filled the templates with our values by plain string replacement, not with the builder's `fill`, and compared line by line. The 11 files differ from our pages in 16 places: 3 hook blocks, 3 parts "This project" and the 10 named places. The gaps match my own count in our pages (name 46, board 22, programs 9, gauge 6, standard 4, branch 7, title 11, models 5, the merge tool's page 2).
2. **True.** In a scratch project (board `journal`, branch `trunk`) I ran the plugin check's own steps without the harness program, from the head and from a built plugin.
   - `copy`, `roles`, `board`, the gauge's hooks: the check before arming passes and `arm` says "installed".
   - Eleven pages, no gap, and a ticket lands in `journal/tasks/single`.
   - Through the armed hook commands I asked the guard 25 questions (each seat's own files, the other seats', code, governing files, a worker's push, a reader's commit): all answered as ours would.
   - From the plugin, the pages name the stable copy of the gauge and the merge tool's page at `v2.8`.
3. **True.** `/harbor-tl` and `/harbor-tl second` each got a seat. A hand-over is refused without "Lessons" and passes with the five parts.

The lines of the definition of done hold, by the builder's tests and by faults I made for real: a file where `.claude/agents` should be, and a folder where `roleopt.json` should be. Each stopped with every file and folder as before. `--replace` in an armed project kept hooks, the byte order mark, CRLF and "This project", and the check after it passes.

**Must fix**
1. **Five refusals of `roles` have no test** (`docs/trust.md`, part 1: "Each refusal has two tests"; "The fault is tried too: ... a file that cannot be read"). I broke the change in 32 places, one at a time; 28 turned a test red. These four stayed green, and a fifth has no test that names it:
   - `_bytes`: a page or settings file that cannot be read.
   - `renewed`: a page that is not UTF-8 under `--replace`. Decoded with replacement signs, its part "This project" would be written back changed.
   - `fill`: a template with a gap that no value fills.
   - `role_values`: the values file's own characters.
   - `roles`: a template that is missing (not broken by me; no test names its message).

   Each refuses rightly when tried by hand, with nothing changed. Smallest mend: one parametrised test in `skills/atrio/test_atrio_adopt.py`, each case ending in a Stop and the tree as before:
   - a folder where `roleopt.json` should be;
   - a page with one byte that is no UTF-8, under `--replace`;
   - a raw non-ASCII sign in `required_check`;
   - a copy of the skill with an unknown gap, and one without a template.

   The harmless neighbours exist already.

**Should fix**
2. **`skills/atrio/test_role_templates.py`, `OURS`:** the three model ids are typed in. When a model changes in one of our agents the test turns red, and its advice points at the template and at `NAMED`, where nothing is wrong. It is also the only file under `skills/`, which a release delivers, that holds a model id. Mend: read the three ids from the `model:` lines of our agents.
3. **`role_values`:** a wrong board folder is refused in another file's words. `"board": ""` gives "atrio.json records.path must be a list of non-empty strings"; `5` gives "atrio.json records.path must be a folder name". The key is `board`, and `atrio.json` is not there yet. Mend: catch the error of that one `records_place` call and begin the reason with `board`.
4. **The keys of `roles.json` and their shapes** stand only in the code and in the ticket. `docs/architecture.md` names the head of `atrio_adopt.py` as this interface's page, and the head names no key. T-18 writes the window's text from it. Mend: the ten keys with their shapes in the head's paragraph on `roles`.
5. **`docs/notes/project-copy.md`:** the pages also name `<board>/PROJECT.md`, which each role reads at its start and `board` does not write yet. The note names only `docs/gauge.md` and `docs/trust.md`.

**A line for `docs/architecture.md`, rule 15** (no finding): "the roles step stops on a page that differs, and renews it only with `--replace`, keeping its hook lines and its part 'This project'".

**For the CTO, no findings**
- The Team Lead's page, part 3, says "into the public ticket one neutral line". It is of the same kind as the six sentences of CEO-69 and not among them, so the template rightly keeps it.
- A line added later to `this_project` never reaches a page that is there: `--replace` keeps the part and says "unchanged", as the ticket decides.
- `--replace` renews an agent whole, so a project's own `autoCompactWindow` there goes back to ours. T-18's text should say so.

**Not checked**
- The public check's result for this head. `tools/plugin_check.py` itself was not run, with its plugin install and update.
- Linux and macOS.
- A filled page in a live session, and the gauge's `~/.claude/...` path typed by a role.
- The whole suite. I ran the two test files of the place (143 passed) and five neighbouring files. Two tests of `tools/test_release_payload_words.py` need a git checkout and failed in my copy for that reason. I did the first one's word scan by hand and found nothing; the second, the model ids in `docs/`, I did not redo.