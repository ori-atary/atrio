---
brief: atrio-20261216-2
branch: issue/atrio-20261216-2-guard
head: 42e395216d5561af0549bed02c66f39c9cb70ca1
stage: 2
verdict: FAIL
must_fix: [1]
ceo_only: [1]
---
# Review: issue/atrio-20261216-2-guard at 42e39521

The strong tier's review of two of the v2.7 guard lane for the role helpers (high-assurance); the file name says so. The
top tier's is `issue-atrio-20261216-2-guard-42e39521.md`. The worker ran on the middle tier. Recorded by the TL from the
reviewer's result.

**What this change does.** It gives each role its own spawn list (`spawn_agent_types`, with `readonly_agent_types` as
the fallback for the CTO and the Architect; the TL is unlimited until it has an entry). It judges every tool call of
every sub-agent, reading the config on every call:
- an entry with a `tools` list is refused any tool off it;
- an `mcp__` tool is refused unless listed;
- a SendMessage passes only when `to` is `"main"`.

The copies are byte-equal. 32 new test functions make 126 tests; the old test file is unchanged.

**Read.**
- The diff, and `subagent_decide`, `_entry`, `_name_list`, `_role_rules`, `_spawn_list` and `main` at the head.
- `atrio_paths.check_patterns`, today's config, the settings and both agent definitions.
- Consult `-17-7`'s Addendum and its forward lines, ruling `-17-7/cto/5`, scope `/cto/9` and the grant `/cto/10`.
- The CEO's decision, `docs/atrio-guard.md` and both test files.

**Stage 1 (value and placement).** PASS. It is what A5's guard row and the ruling ask, in the named file, with no new
dependency, at the right class. `docs/atrio-guard.md` is the Architect's after the merge.

**Stage 2 (the code and text).** One Must fix. Everything else holds under every input fed to it:
- the spawn lists, the per-role fallback and a malformed spawn table;
- `tools` null, `[]`, a string or the wrong type;
- a missing or unreadable config;
- every message target;
- connector calls.

**What changes for today's windows:**
1. Every sub-agent is refused any `mcp__` tool (the ruling).
2. Every sub-agent's SendMessage is refused unless `to` is `"main"` (the ruling).
3. A broken or unreadable `atrio.json` refuses every call of a sub-agent, Read and Grep included (as the docs' "Locked
   out" says).
4. A `sub_agents.<type>` entry that is not a table refuses all of that type's calls.
5. The wording of the spawn refusal.

**Unchanged:**
- The CTO's and the Architect's spawns, through the fallback.
- The TL's spawns.
- Main-window messages and connectors.
- A worker's push to a branch, a reviewer's `git log`, and every Read.

## Must fix
1. **A malformed `sub_agents` section switches off a helper's `tools` list** (`tools/atrio_guard.py:1424` and
   `:1454`, both copies).
   - **How it fails:** `_entry(..., lenient=True)` returns none whenever `sub_agents` is not a dict, including when it is
     present but malformed.
   - **Wrong result:** with `"sub_agents": [ ... ]` or a string, `atrio-cto-helper`'s calls to Agent, SendMessage to
     main, WebFetch and PushNotification are allowed. With a well-formed section all four are refused.
   - **The rule broken:** `docs/atrio-guard.md` says a malformed config refuses, with no default.
   - **Fix:** be lenient only when the key is absent. A present `sub_agents` that is not a dict refuses every sub-agent
     call. Add a test.
   - **Why ceo_only:** a containment finding. One slip in the CEO's `/atrio` window would silently remove the second
     layer for every helper.

## Should fix
2. **No test catches a `to` that merely starts with "main."** The mutation `not str(to).startswith(PARENT)` survives all
   1330 tests. Add `"main2"`, `"main "` and `"main/x"` to the parametrized targets.
3. **Tools that reach the user but are not connectors pass for every sub-agent without a `tools` list.**
   `PushNotification`, `SendUserFile` and `RemoteTrigger` from `atrio-worker` are allowed (`:80`, `:1458`). A1's table
   puts them in the connectors' row, and the ruling says no sub-agent messages anyone but its parent. The CTO decides
   whether they count. Fix: refuse a named list for entries without `tools`, or name the limit in the docs.

## Nice to have
4. The spawn refusal's "(read-only types and its own helper)" (`:1390`) is wrong for the TL and under the fallback. Name
   the list that was read.
5. The refusal for a broken `tools` value does not say what is wrong with it: a null value, an empty list, or one
   string with commas. Name the list; perhaps refuse a comma string as malformed.
6. The new refusals cite I9, which the standard does not hold until lane S merges.

## Evidence
- **Tests at the head,** in an export outside the repository: `tools/test_atrio_guard_helpers.py` and
  `tools/test_atrio_guard.py` gave 1330 passed in 9.85s.
- **Mutation:** 25 single mutations, run one pytest at a time.
  - **Caught:** the spawn limit, the fallback, the table for the TL, a malformed table, the tools judging, null and
    empty `tools`, the message rule (53 failed), a missing `to`, the connector rule, prefix matching, the leniency
    reads and a malformed entry.
  - **Survived:** P5, a `to` that only starts with "main" (finding 2), and C2, a case-folded prefix, which is stricter
    than the code, so no rule is lost.
- **Crafted inputs through `main` with today's config:**
  - **Messages from the worker:** to `"main"`, allowed. To `"tl"`: "atrio guard: (session) atrio-worker sends a message
    only to its parent (to: 'main'); 'tl' is not that (I9)". A raw id, `"MAIN"`, `" main"` and a `recipient` field are
    all refused.
  - **Connectors:** an `mcp__` call is refused through the session entry and the subagent entry. ToolSearch is allowed;
    a deferred `mcp__` tool is refused by name.
  - **User-facing tools:** `PushNotification`, `SendUserFile` and `RemoteTrigger` are allowed (finding 3).
  - **The roles:** the CTO's Explore and the Architect's Plan are allowed. The CTO's worker is refused. The TL's worker,
    reviewer and general-purpose are allowed. The main window's messages and connectors are allowed.
  - **Broken configs:** a non-JSON, list or missing config refuses every sub-agent call, while a main-window Read
    passes. A string entry refuses. Null or empty `tools` refuses everything. A list spawn table refuses every role.
  - **The helper:** SendMessage, Agent, `mcp__`, ToolSearch, PushNotification and lower-case `read` are refused; Read
    is allowed.
  - Every refusal carries the right prefix.

**Not checked.**
- The live tests L1 to L4: `to: "main"` in the real harness, the settings hook seeing a sub-agent's SendMessage and a
  deferred tool, and the case of tool names.
- The full suite.

(The TL adds: during this review the reviewer reported an idle `mutants.py` process started through the `py` launcher.
It was another project's session's process, not this lane's or any of the TL's agents. The TL had stopped one copy of it
on a wrong attribution; see the TL's state file.)

**Verdict:** FAIL, at `42e395216d5561af0549bed02c66f39c9cb70ca1`.
