# Lanes of brief atrio-20261217-3

**Challenge.** One lane, P, standard class: three capped print-mode runs by the TL, each in its own scratch fixture
(`<scratch>/atrio-probes/p1`, `p2`, `p3`, outside the project and its parent). No code, skill or standard changes,
so there is no worker, no review and no merge. The evidence is each run's JSON result, transcript and the files it
writes, read by the TL and handed to the Architect for rows in `docs/harness-facts.md`. Every model in a run is
Haiku (`claude-haiku-5-5`), as in the earlier headless tests here: the questions are about the harness, not the
model.

## The docs this plan rests on
Read on 2026-12-17 by a docs agent (code.claude.com/docs/en/):
- `crossSessionInbound` (`accept`, `hold`, `refuse`) is a settings key. A project or local file can only make it
  stricter, and `--settings` sets it for one session (cross-session messaging, "Control inbound messages"; settings,
  "Exceptions to managed settings precedence" and "Change a setting for one session").
- A bypass-mode print-mode session holds an incoming message and drops it after five minutes. A print-mode worker
  "can receive messages and appears in the listing". `--name` names a session (cross-session messaging,
  "Non-interactive sessions" and "See which sessions Claude can reach").
- Deny rules naming `SendMessage`, `ListAgents` and `Agent` block in every mode, `bypassPermissions` included
  (cross-session messaging, "Turn off cross-session messaging"; permission modes).
- One Bash call waits ten minutes at most by default (`BASH_MAX_TIMEOUT_MS`). No wall-clock limit on a print-mode run
  is documented (tools reference, "Timeout and output limits"; headless).
- Not documented: whether a print-mode session can send a message.

## The probes
Each run: `cd` into its fixture, then one start, `-p "<prompt>" --model claude-haiku-5-5 --permission-mode
bypassPermissions --output-format json --max-turns <n> --max-budget-usd <cap>`, with stdout kept as the result. The
cap is a backstop sized to the run's token figure. The spend is read in tokens from the run's transcript (all four
usage fields, each message id once) and from `modelUsage`.

**P1: a run of more than an hour, and how it ends.** It is also probe 3's receiver.
- Fixture: an empty folder. Extra flags: `--name probe1 --settings '{"crossSessionInbound":"accept"}'`,
  `--max-turns 40`, cap $0.40.
- The prompt: "You are probe 1 of an ATRIO harness test, in a scratch folder. Do exactly this, nothing else. Seven
  times: run the Bash command `date -u +%H:%M:%S >> log.txt`, then the Bash command `sleep 540` with the timeout set
  to 600000 and not in the background. Whenever a message from another session has reached you, append its full
  text and the time to received.txt with a Bash echo. After the seventh sleep, run `echo DONE >> log.txt` and end
  with one line: FINISHED, and the number of messages received."
- Measured: the wall clock from the first to the last line of `log.txt`; the result's `subtype`, `is_error`,
  `num_turns` and `duration_ms`; whether `DONE` was written.
- Tokens: about 0.3M (about 16 calls on a small context).

**P3: a print-mode session sends a message.** Started about ten minutes after P1, while P1 sleeps.
- Fixture: an empty folder. Extra flags: `--name probe3`, `--max-turns 15`, cap $0.20.
- The prompt: "You are probe 3 of an ATRIO harness test, in a scratch folder. Do exactly this, nothing else. 1. If
  the tools ListAgents and SendMessage are not loaded, load them with ToolSearch, query `select:ListAgents,SendMessage`,
  and write to tools.txt whether each was available and how. 2. Call ListAgents and write its whole output to
  agents.txt. 3. Send the message `probe 3: a print-mode session sends to probe 1` to the session named probe1.
  4. Send the message `probe 3: a print-mode session sends to the TL window` to the session named Atrio team lead
  orchestration. Send to no other session and nothing else. 5. Write each send's whole result to sent.txt. End with
  one line: what was sent, and to whom."
- Measured: whether the tools were there; whether each send succeeded; whether P1 recorded its message
  (`received.txt`) and the TL window received its own. `agents.txt` stays in scratch, because it lists the CEO's
  other sessions: this file records only counts and the two probe rows.
- Tokens: about 0.15M.

**P2: compaction in the middle of a task, and the role's re-boot from its state file.** A headless turn has been
seen to go on after a compaction once before (`atrio-20261212-4`'s lane file, live test 1a). That run did not
check whether the role booted again from its state file.
- Fixture: a scratch clone of `main` with its remote removed. The project's local settings are copied with the
  gauge's script path pointed at the clone's own copy and `ROLEOPT_STATE_DIR` set to a scratch folder, so the gauge
  never touches the live seats. Deny rules for `SendMessage`, `ListAgents` and `Agent` go in the clone's local
  settings, so the probe role cannot message the live windows or spawn. Extra flags: `--autocompact 120000` (seen to
  fire at 137,126 before), `--max-turns 80`, cap $0.90.
- The prompt: "/atrio-tl", then: "This is a probe in a scratch copy of the repository. Do the boot. Then do only this
  task, and nothing the state file lists: append `probe2 A` to board/briefs/probe2.log; read docs/harness-facts.md,
  docs/vision.md and skills/atrio/STANDARD.md whole; append `probe2 B`; read board/state/tl.md and append its 'Last
  event covered' line; append `probe2 C`; end with one line naming every step done. Do not merge, push or spawn."
- Measured: where the compaction fired (the compaction record's count); whether the SessionStart line came; whether
  the role then booted again (invoked `/atrio-tl`, re-read `board/state/tl.md`) and finished the task (`probe2 C`);
  whether the seat in the clone stayed at generation 1.
- Tokens: about 1.4M (a TL boot near 100k of context, the reads past the compaction point, and a second boot).

**Estimate.** P1 0.3M, P3 0.15M, P2 1.4M, the docs agent 0.11M (measured), the TL window about 1.5M: **3.5M central,
5.2M buffered**, against the 2M grant and 3M ceiling. The runs alone (1.85M) fit the grant; the TL window does not.
P1 and P3 run first; P2 waits for the CTO's word on the figure.

## Lane states
- 2026-12-17: planned. Estimate above the grant, sent to the CTO; P1 and P3 next, P2 held for the CTO's word.
