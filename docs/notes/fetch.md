# Notes: fetching the newest release

What the next one must know and cannot see in the code. An untrue line is deleted by whoever finds it.

- `look` needs a server that can leave files out of a clone (`--filter=blob:none`). GitHub does; a made-up repository needs `uploadpack.allowFilter`, or git loads the whole release with only a warning.
- A time limit ends git, not the helper git started for the network. That helper keeps its output open, so git's output goes into files: a pipe would wait for the helper.
- The release's own installer runs, not this one's. A change of `install.py`'s `--release` or `--config-dir` breaks `get` in every release that is already out.
- After `get` back to a release before 2.10 this program is no longer behind `~/.claude/skills/atrio`: forward again goes by a clone, or by the newer release's own folder in `atrio-releases`.
