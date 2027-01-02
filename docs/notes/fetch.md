# Notes: fetching the newest release

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- `look` needs a server that can leave files out of a clone (`--filter=blob:none`). GitHub does; a made-up repository needs `uploadpack.allowFilter`. Without it git loads the whole release with only a warning, and `look` stops.
- A time limit ends git, not the helper git started for the network. That helper keeps its output open, so git's output goes into files: a pipe would wait for the helper.
- The release's own installer runs, not this one's. A change of `install.py`'s `--release` or `--config-dir` breaks `get` in every release that is already out.
- After `get` back to a release before 2.10 this program is no longer behind `~/.claude/skills/atrio`. So each line it prints names it in its own release folder, and which release the machine runs is read from the link, not from where the program lies.
- Whether a change of release broke off is read from the links alone, and that rests on the installer moving `/atrio`'s link first and removing the links that the other release lacks. Another order in `install.py` makes `linked` and `standing` say the wrong release. Which links count is the installer's rule (`made_for`), copied into `linked`, because the program has no `install.py` beside it; one test asks both.
- The installer knows its own links by their text. Where the config folder is reached through a link, it must be handed the name that stands in those links (`as_installed`), never the real path.
