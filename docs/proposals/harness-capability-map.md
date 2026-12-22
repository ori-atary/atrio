# Proposal: what Claude Code, Codex and Cursor give the five capabilities (backlog item 43)

**Kind:** input for the Architect's consult on item 43, not the consult and not a decision. It changes no other file.
**Written:** 2026-12-21, from `main` at `7cbc0f0`, outside the role windows.
**The CEO's direction so far:** harness portability is "design only, later"
(`board/decisions/2026-12-13-launch-2027-and-platforms.md`, P4), and the README calls support for Codex "planned, not
built". Nothing here says that ATRIO supports another tool.

**Ruled on since (2026-12-22).** The Architect's consult `docs/consults/atrio-20261222-3.md` answers the four questions
of section 1, and where this page differs from it, the consult wins. Codex is the second environment to look at first, as
design only, after the launch. The guard is to judge an unlisted tool by the shape of its input; that comes with v2.9,
and until then the guard stays as it is. There is no live Codex run yet: its source is read first. By that ruling the
AGENTS.md draft in section 6 gains one bullet (its words are in the consult; the draft below is left as written), and it
waits for the CEO's go.

**What this rests on.** The makers' own documentation, read on 2026-12-21; the addresses are in section 7 and each
cell names its page. **No ATRIO role, skill or hook was run in Codex or in Cursor.** One small check was run here: this
repository's guard was given hand-written hook inputs in the other tools' documented shapes (section 4).

**Marks.** *Not documented* means that the pages in section 7 do not say it. It does not mean that the tool cannot do
it. *Inferred* marks a conclusion of this page that no source states.

## 1. In short

1. **Cursor is now called Grok Build.** Its maker renamed it on 2026-11-30 [GB rename], and Cursor's documentation
   addresses lead to `docs.grok.com` (seen on 2026-12-21: `cursor.com/docs/hooks.md` redirects there). It is two
   products with different hooks: a **desktop app** (the former Cursor editor) and a **Terminal UI** (which takes over
   from the Cursor command line). This page maps both.
2. **Codex comes closest,** by its docs. Apart from Claude Code, it is the only one mapped here with hooks on both
   sides of a compaction and a way for a hook's text to reach the model afterwards. A role's re-boot rests on that.
3. **One gap in Codex would stop the organisation as it stands, and one would weaken it** (*inferred*). Its docs do
   not put a sub-agent's identity in the hook that judges a tool call, so the guard could not tell a worker from its
   Team lead. And they document no notice when another session goes idle, so a sender would not know when to check
   for an ack and resend (STANDARD section 7).
4. **The guard passes what it does not recognise.** Given a Codex file edit or a Grok Build tool call, it can let a
   write to a governing path through without a word (section 4). Grok Build's docs say that both its forms load a
   project's Claude Code hooks by default. So this may matter before any port, to anyone who opens an ATRIO project
   there: what could be lost is the guard on role windows and sub-agents. A window that holds no seat passes in Claude
   Code too, by design.
5. **AGENTS.md: proposed, and short.** Codex reads `AGENTS.md` and not `CLAUDE.md` by default. The proposed text is in
   section 6, for the CEO's go: `**/AGENTS.md` is a CEO-gated path.

**What the Architect is asked to rule:**
1. Is Codex the second environment to look at first (section 5)?
2. Should the guard refuse a tool or an input shape it does not know, and is that a backlog item of its own now, before
   any port (section 4)?
3. Is the AGENTS.md text right to put to the CEO (section 6)?
4. Is the one live run worth proposing to the CTO, and with what token budget (section 5)?

## 2. The map

The five capabilities are the list at the top of `skills/atrio/STANDARD.md` ("The method needs these harness
capabilities"). **Yes**: documented. **Part**: some of it is documented, or it is documented with a limit that matters
here. **No**: the docs rule it out, or none of it is documented.

| Capability | Claude Code | Codex | Grok Build desktop app (was Cursor) | Grok Build Terminal UI |
|---|---|---|---|---|
| 1. Persistent sessions that compact, with hooks before and after | Yes | Yes, with limits | Part: a hook before, which only observes | Part: hooks on both sides, but their output is ignored |
| 2. A veto on each tool call, and a hook on each prompt | Yes | Part: some tools are outside it; a failed hook blocks only with `onFailure` set to `block` (from 0.173.0) | Yes, with `failClosed` set | Yes, with `failClosed` set |
| 3. The session's id and a sub-agent's identity, visible to those hooks | Yes | Part: the sub-agent's identity is not documented for tool calls | Part: the same gap | Part: the same gap |
| 4. Sub-agents with their own model and tools | Yes | Part: own model; tools only by switching feature groups off | Part: own model; tools only by `readonly` | Part: model per type; own tools not documented |
| 5. Messages between sessions, with a wake-up when the receiver goes idle | Yes | Part: a command queues a message; no idle notice documented | No: none documented | Part: only between agents inside one session |

## 3. The evidence, capability by capability

Page names in brackets are the keys of section 7.

### 3.1 Persistent sessions that compact, with hooks before and after

| | What the docs say |
|---|---|
| Claude Code | Sessions are saved as you work and can be resumed [CC sessions]. `PreCompact` runs before a compaction and can block it with exit code 2; its stdout becomes instructions for the summary. `PostCompact` runs after it. `SessionStart` fires with source `compact`, and its stdout becomes context the model sees [CC hooks]. The compaction point is set with `--autocompact` or `autoCompactWindow` [CC model configuration] |
| Codex | A session is resumed by id or as the most recent [CX commands]. `PreCompact` runs before, with `trigger` `manual` or `auto`; its plain stdout is ignored; `continue: false` means "Codex stops before compacting". `PostCompact` runs after. `SessionStart` hooks with source `compact` run before the next model request, and their added context reaches the model, in the middle of a turn too [CX hooks]. The point is `model_auto_compact_token_limit`; the summary's instructions are `compact_prompt`, a fixed setting [CX configuration, CX sample configuration] |
| Grok Build desktop app | Older parts of the conversation are compressed into a summary when the window is nearly full [GB prompting]. `preCompact` is "an observational hook that cannot block or modify the compaction behavior"; its input carries the token count and the window's size. No hook after a compaction is listed. `sessionStart` is called "when a new composer conversation is created" [GB desktop hooks]. A setting for the compaction point: not documented |
| Grok Build Terminal UI | Every conversation is saved to disk and resumed by id; `/compact` takes instructions on what to keep [GB sessions]. `PreCompact` and `PostCompact` fire when compaction runs, but only `PreToolUse` and `UserPromptSubmit` decide anything: "For passive events, stdout is ignored" [GB terminal hooks]. The point is `auto_compact_threshold_percent`, 85 by default [GB settings] |

### 3.2 A veto on each tool call, and a hook on each prompt

| | What the docs say |
|---|---|
| Claude Code | `PreToolUse` blocks a call, by its JSON decision or exit code 2; `UserPromptSubmit` can reject a prompt. A failing hook lets the call run unless `onFailure` is `block` [CC hooks] |
| Codex | `PreToolUse` covers shell commands, `apply_patch`, MCP tools and other local tools. It does not cover hosted tools such as web search. The page calls tool hooks "a useful guardrail, not a complete enforcement boundary", and exit code 2 blocks a call [CX hooks]. In its part on managed hooks the page says that a "`PreToolUse` error, timeout, or malformed response can let the tool run"; for a project's own command hooks it does not say what a crash or a timeout does. The changelog for 0.173.0 (2026-12-02) adds a switch: synchronous command and MCP tool hooks "can set onFailure to block", and a failed `PreToolUse` check then stops the tool [CX changelog]. `UserPromptSubmit` can block a prompt. A new or changed hook is skipped until the user has reviewed and trusted it [CX hooks] |
| Grok Build desktop app | `preToolUse` runs before any tool and can deny. `beforeSubmitPrompt` can stop a prompt. An invalid answer blocks on `preToolUse` (not stated for `beforeSubmitPrompt`); a crash or a timeout lets the action run unless the hook sets `failClosed` [GB desktop hooks] |
| Grok Build Terminal UI | `PreToolUse` can deny and `UserPromptSubmit` can block. Timeouts, crashes and malformed output let the call run unless `failClosed` is set (or `onFailure: block` in a Claude settings file). `PreToolUse` has 5 seconds by default. Project hooks need the user's trust first [GB terminal hooks] |

### 3.3 The session's id and a sub-agent's identity, visible to those hooks

| | What the docs say |
|---|---|
| Claude Code | Every hook gets `session_id`. Hooks run inside sub-agents too, and there the input carries `agent_id` and `agent_type` [CC hooks]. Confirmed by live tests (`docs/harness-facts.md`) |
| Codex | Every hook gets `session_id`, with the note "Subagent hooks use the parent session id". `agent_id` and `agent_type` are listed for `SubagentStart`, `SubagentStop` and the model-request events, and not among `PreToolUse`'s fields [CX hooks]. Whether a release sends them there anyway is open: the page points to generated schemas on GitHub, which could not be read for this page |
| Grok Build desktop app | Every agent hook gets `conversation_id`. `subagentStart` gets `subagent_id`, `subagent_type` and `parent_conversation_id`. `preToolUse` lists none of these three [GB desktop hooks]. Which `conversation_id` a sub-agent's tool call carries: not documented |
| Grok Build Terminal UI | Events carry `sessionId`, and hook processes get `GROK_SESSION_ID`. No sub-agent field is listed [GB terminal hooks] |

### 3.4 Sub-agents with their own model and tools

| | What the docs say |
|---|---|
| Claude Code | A definition's `model`, `tools` and `disallowedTools` [CC sub-agents] |
| Codex | A TOML file in `.codex/agents/` sets `model` and reasoning effort. Tools can only be reduced, by setting feature keys such as `features.shell_tool` to `false`. `sandbox_mode` and `mcp_servers` in the file do not override the parent's [CX subagents] |
| Grok Build desktop app | A Markdown file in `.cursor/agents/` (also read from `.claude/agents/`) sets `model`, `readonly` and `is_background`; there is no tools field. The model can fall back when the plan or an admin does not allow it [GB desktop subagents] |
| Grok Build Terminal UI | Types are added under `.grok/agents/`; the page lists no fields for them, so a type's own tools are not documented; the built-in `explore` and `plan` have no shell and no edits [GB terminal subagents]. `[subagents.models]` gives each type a model [GB settings] |

### 3.5 Messages between sessions, with a wake-up when the receiver goes idle

The standard means two things here: a message starts a turn in an idle receiver, and a sender can ask to be told when
the receiver goes idle (`notify_when_idle`, STANDARD section 7).

| | What the docs say |
|---|---|
| Claude Code | One session messages another on the same machine; an idle receiver starts a new turn with it. `notify_when_idle` brings one notice back [CC messaging] |
| Codex | `codex queue --thread <id or name> --message "..."` queues a text message for an existing session; `--resume` also loads the session if it is not loaded, and needs a running local daemon or a remote server. What a loaded, idle session does with it is not stated [CX commands]. The changelog for 0.174.0 (2026-12-04) has "Wake idle root threads on persisted agent messages", and 0.178.0 (2026-12-15) "Wake idle hosted roots on agent messages"; neither says who can send one [CX changelog]. A program on the app server can see a thread turn `idle` through `thread/status/changed` [CX app server]. An idle notice from one session to another: not documented |
| Grok Build desktop app | Not documented |
| Grok Build Terminal UI | An agent can message "any other agent in the same session". Agents may send the main agent 16 messages, and each other 64 in all, until the user writes to the main agent again [GB agent messaging]. From the dashboard the user, not an agent, can type to any session: "an idle agent receives the message immediately" [GB dashboard]. Messages between separate sessions, and an idle notice: not documented |

## 4. What the gaps would mean for ATRIO

**A check run here.** On 2026-12-21 the guard's `session` entry (`tools/atrio_guard.py` at `7cbc0f0`) was run in a
scratch copy, with a seat file that made session `x` the Team lead. The inputs were written by hand from the docs'
field names. They show what the guard does with such an input, not what the other tools really send. The script was
run directly, with `CLAUDE_PROJECT_DIR` set, and not through the hook command in `.claude/settings.json`. In what it
judges, v2.8's guard differs from that one only by also reading `Monitor`.

| Input | The guard |
|---|---|
| Claude Code shape: the Team lead writes a code file | refuses |
| Claude Code shape: a worker writes `.claude/settings.json` | refuses |
| Codex shape: `apply_patch` on `.claude/settings.json` | **passes, silently** |
| Codex shape: a shell redirect into `.claude/settings.json` (`tool_name` is `Bash`) | refuses |
| Grok Build Terminal UI shape (`toolName`, `sessionId`): a write to `.claude/settings.json` | **passes, silently** |
| Grok Build desktop shape (`conversation_id`, no `session_id`): the same write | **passes, silently** |

The two Grok Build rows matter for a role window or a sub-agent: a Claude Code window that holds no seat passes such a
write too, by design.

What follows, all *inferred*. I1 to I9 are the invariants of STANDARD section 2. Those named here: the CTO and the
Architect write no code and start no builder (I1); the Team lead writes no code (I2); a worker never merges, never pushes
the integration branch and never edits a governing file (I3); a reviewer never changes what it reviews (I4); no role or
sub-agent edits the governing files (I6); only a seat's current holder acts as that seat (I8); a helper talks only to the
role it serves (I9).

| Gap | What it touches in ATRIO | What a port would have to answer |
|---|---|---|
| Codex edits files with `apply_patch`, a tool the guard does not know | I1 to I4, I6 and I8 for file edits | Read the paths out of the patch, and refuse a file tool or an input shape the guard does not know |
| No sub-agent identity on a Codex tool call, and the parent's session id | I3, I4 and I9, which key on `agent_type`, and I1, which the consult names too. A worker's edit would look like the Team lead's: refuse it and nobody can build; allow it and the Team lead can write code | First, one live run that logs the input. If the fields are absent, workers could run as sessions of their own |
| A Codex definition cannot carry its own sandbox or a tool list | The reviewer's and the helpers' limits (I4, I9) would rest on the guard, plus the feature groups a definition can switch off | Whether switching feature groups off, with the guard, is limit enough; the guard's part needs the sub-agent's identity (the row above) |
| A failed Codex hook blocks only where `onFailure` is `block` | The guard fails closed today, through `exit 2` and `onFailure: block`. Codex has both | Codex 0.173.0 as the floor, and a run that shows a hook that times out or cannot start does block |
| Codex skips a changed hook until it is trusted | After an ATRIO update the guard would be off until the user approves it | `/atrio` would have to check for that and say so |
| No text into Codex's summary from `PreCompact` | The gauge gives the summary its instructions there today | `compact_prompt` could hold fixed instructions |
| Codex's `PreCompact` can stop a compaction, but the docs do not say what happens to the turn | The gauge's hold (gate 2) | One live run |
| Codex's transcript format is called unstable in its docs (not sourced on this page) | The gauge reads the context size from the transcript | Another source for the number |
| No idle notice | Delivery in STANDARD section 7: the sender's check for an ack, and its one resend. The file stays the record, so a lost message delays work and does not change it | A `Stop` hook that runs `codex queue` towards the waiting role is one idea. Untested |

**Outside the five capabilities,** a port also needs these:
- **A channel for the gauge's lines.** Codex documents one: `PostToolUse`, `PreToolUse` and `UserPromptSubmit` hooks can
  add text the model sees [CX hooks].
- **A hold at the turn's end (gate 1).** Codex documents it: a `Stop` hook that answers `block` makes the model go on,
  with the hook's reason as its next prompt [CX hooks].
- **A role command that claims the seat.** The gauge claims a seat when the prompt hook sees the typed role command.
  What Codex's prompt hook gets when a skill is invoked: not documented.

**Grok Build, in short.** For the Terminal UI the docs give a hook no way to add text to the model's context, so
neither the gauge's lines nor the re-boot line has a way in. In the desktop app `postToolUse` can add context (not
sourced on this page), so the lines have a way in, but no documented event marks that a compaction has just ended.
Neither documents messages between role windows.

**Before any port: ATRIO projects opened in Grok Build** (*inferred*). Both forms load a project's hooks from
`.claude/settings.json` by default: the desktop app through a setting under Third-Party Imports [GB third-party hooks],
the Terminal UI once the user trusts the project's hooks [GB terminal hooks, GB settings]. The pages say that event
names, tool names and answers are mapped. They do not say that the input is rewritten into Claude Code's field names.
If it is rewritten, the guard may work there as it does in Claude Code; no run has shown it. Otherwise, two outcomes
are possible:
- **The hook's environment lacks `ATRIO_PY`,** which sits in untracked local settings, **or `CLAUDE_PROJECT_DIR`.** The
  hook command then fails with exit code 2, and every tool call is blocked. The desktop app documents that it sets
  `CLAUDE_PROJECT_DIR`; the Terminal UI's page does not list it (neither statement is sourced on this page).
- **Both are set, and the input is not rewritten.** The guard passes the writes in the table, and the project looks
  guarded when it is not.

In Claude Code too a window that holds no seat passes, by design. So what would be lost in Grok Build is the guard on
role windows and sub-agents.

A small fix would be for the guard to refuse an input that has no `tool_name` or no `session_id`. That covers
the two Grok Build shapes in the table. It does not cover Codex's `apply_patch`, which carries both: that needs the
answer in the gap table's first row. Either is a change to the guard, so it is for the Architect to rule on, and it is
not part of this page.

## 5. Which second environment comes closest

**Codex.** It documents capability 1 nearly whole, which is the hardest one to build around. It has a road for messages
from a script. A plugin package for it exists (`plugins/codex/`), packaging only: no ATRIO skill has run under Codex
(`docs/releases.md`).

Of the nine gaps in section 4, one live run can settle three: the sub-agent's identity, the held compaction and the
failed hook. The rest are design and build work: reading `apply_patch`, the tool limits, hook trust, the summary's
instructions, the context number and the idle notice.

**Grok Build comes after it** in both forms. The desktop app reads sub-agent files from `.claude/agents/`, which is
nearer to ATRIO's own. But the docs of neither form give a hook a way to re-boot a role after a compaction, and
neither documents messages between role windows.

**What this does not say:** that ATRIO would work on Codex. A first step that commits to nothing is **one capped live
run in a scratch project**, by the Team lead, after a Codex sign-in by the CEO. It would answer four questions:
1. Does `PreToolUse` carry `agent_id` and `agent_type` for a sub-agent's call?
2. What happens to the turn when `PreCompact` answers `continue: false`?
3. Does `codex queue` start a turn in a loaded session that is idle?
4. With `onFailure` set to `block`, does a hook that cannot start, or times out, block the call?

**A limit on how it could ship.** OpenAI's public plugin directory does not take a package with lifecycle hooks: they
"cannot currently be submitted", and a plugin that depends on them is for manual installation [CX submission]. The
Codex package ships none, so this fits. Hooks written into a project by `/atrio` are outside that rule as far as the
page goes.

## 6. AGENTS.md

**What each tool reads by default when both files are in the folder:**

| Tool | Reads |
|---|---|
| Claude Code | `CLAUDE.md` only. It reads `AGENTS.md` when there is no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the folder or above, from 2.1.277 [CC memory] |
| Codex | `AGENTS.md`, or `AGENTS.override.md` before it. `CLAUDE.md` only if the user lists it in `project_doc_fallback_filenames`. All files together up to 32 KiB [CX AGENTS.md] |
| Grok Build desktop app | `AGENTS.md`, nested ones too. `CLAUDE.md` is not mentioned on its rules page [GB desktop rules] |
| Grok Build Terminal UI | Any of `AGENTS.md`, `CLAUDE.md` and others in each folder [GB project rules] |

**The view:** add one at the root, for people and agents that arrive with another tool. Keep it a pointer.
- **Not a copy of `CLAUDE.md`.** Two copies drift, and the Terminal UI would load both.
- **Not a symbolic link.** The reference system is Windows, where git may check a link out as a plain text file.
- **Not `CLAUDE.md` importing it.** No instruction file here pulls in another (`docs/architecture.md`, section 2,
  rule 8), and the merge tool refuses it.
- **It says that ATRIO's guards were built for Claude Code.** A contributor's agent in another tool should not take
  them for granted.
- **This repository only.** Whether `/atrio` should offer one to the projects it sets up is a later question.

**Proposed text,** for the CEO's go at its exact words:

```markdown
# ATRIO: for agents working in this repository

ATRIO is a standard for a persistent AI engineering organisation, and the tools that run it on Claude Code.

- **Read `CLAUDE.md` first.** It holds this repository's rules, and they apply whatever tool you are. What it says
  about `~/.claude/atrio/LOCAL.md`, the role windows and the live checkout is for the owner's machine: if you have no
  such file, go on without it.
- **ATRIO's roles run on Claude Code only.** If you are another tool, do not take a role (CTO, Architect, Team lead),
  and do not run the skills under `skills/` as if they were written for you.
- **The guards in `.claude/` were built and tested for Claude Code.** In another tool, do not rely on them. Hold to
  the rules yourself, by the lists in `.claude/atrio.json`: edit no file under `governing` or `main_only`. A change
  to a `ceo_gated` path is a proposal: make it only when you were asked to, and name it in the pull request. It merges
  only on the CEO's go; the CEO is the human who owns this repository.
- **Work on a branch and open a pull request.** Never push to `main`.
- **Tests:** `python -m pytest skills tools -q -p no:cacheprovider`, with Python 3.13 or later and pytest installed.
- **The repository is public.** No personal data, machine paths or secrets in a file or a commit.
```

## 7. Sources

All read on 2026-12-21. The Codex pages came through a reader that answers from a stored copy and shortens it; the
copies date from 2026-12-17 to 2026-12-21. The Claude Code pages were read as plain text. The Grok Build pages were
read in a browser, except the desktop rules page, which came through the same reader as Codex's.

| Key | Address |
|---|---|
| CC sessions | https://code.claude.com/docs/en/sessions |
| CC hooks | https://code.claude.com/docs/en/hooks |
| CC model configuration | https://code.claude.com/docs/en/model-config |
| CC sub-agents | https://code.claude.com/docs/en/sub-agents |
| CC messaging | https://code.claude.com/docs/en/cross-session-messaging |
| CC memory | https://code.claude.com/docs/en/memory |
| CX hooks | https://learn.chatgpt.com/docs/hooks |
| CX commands | https://learn.chatgpt.com/docs/developer-commands |
| CX configuration | https://learn.chatgpt.com/docs/config-file/config-reference |
| CX sample configuration | https://developers.openai.com/codex/config-sample |
| CX subagents | https://learn.chatgpt.com/docs/agent-configuration/subagents |
| CX app server | https://learn.chatgpt.com/docs/app-server |
| CX changelog | https://learn.chatgpt.com/docs/changelog |
| CX AGENTS.md | https://learn.chatgpt.com/docs/agent-configuration/agents-md |
| CX submission | https://developers.openai.com/plugins/deploy/submission |
| GB rename | https://grok.com/news/cursor-is-now-grok-build |
| GB desktop hooks | https://docs.grok.com/build/agents-window/hooks |
| GB third-party hooks | https://docs.grok.com/build/agents-window/reference/third-party-hooks |
| GB desktop subagents | https://docs.grok.com/build/agents-window/subagents |
| GB desktop rules | https://docs.grok.com/build/agents-window/rules |
| GB prompting | https://docs.grok.com/build/agents-window/agent/prompting |
| GB terminal hooks | https://docs.grok.com/build/features/hooks |
| GB terminal subagents | https://docs.grok.com/build/features/subagents |
| GB agent messaging | https://docs.grok.com/build/features/agent-messaging |
| GB dashboard | https://docs.grok.com/build/features/dashboard |
| GB sessions | https://docs.grok.com/build/features/sessions |
| GB settings | https://docs.grok.com/build/settings/reference |
| GB project rules | https://docs.grok.com/build/features/project-rules |

**Two notes on the sources.**
- The rename and its date come from the maker's own post of 2026-11-30.
- Grok Build's two hook pages do not fully agree. The desktop page says a hook written for one form "does not run on
  the other as-is"; the Terminal UI page says it reads the desktop app's `.cursor/hooks.json`.
