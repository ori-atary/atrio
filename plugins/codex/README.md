# ATRIO for Codex

**Status: experimental: packaging only; no ATRIO skill has run under Codex.**

Agents write the code. You keep the decisions. ATRIO gives Claude Code a persistent CTO, Architect and Team Lead, so
you lead an engineering org instead of babysitting sessions.

**This package is a compatibility prototype.** ATRIO runs on Claude Code. This folder packages the same three skills
in OpenAI's portable plugin form, so that the CEO can check that Codex installs them and reads them. The skills are
not adapted to Codex: they still set up Claude Code role windows, write Claude Code hooks into the project's
`.claude/` settings, and launch roles with the `claude` program. Running ATRIO's roles under Codex is on the roadmap,
not built.

What the package holds once built by `tools/build_plugin.py`: `plugin.json` (the portable manifest), the skills
under `skills/` (a copy of the repository's `skills/`, made at build time and never kept here), `LICENSE` and
`NOTICE`. It ships no lifecycle hooks, no MCP
server and no app: any hooks ATRIO uses are written into the project's settings by its skills, on the CEO's yes, and
never shipped in the plugin.

What ATRIO runs, writes and sends is listed in the Claude Code plugin's README (`plugins/claude-code/README.md`); the
skills here are the same files.

## License

Apache License 2.0 (`LICENSE`). Third-party attribution is in `NOTICE`.
