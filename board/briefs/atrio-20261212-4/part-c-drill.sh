#!/bin/bash
# The offline lock-out drill of part C (brief atrio-20261212-4). It builds a scratch fixture from the checkout it
# is given, never touches that checkout, and feeds sample hook inputs to the settings file's own hook command.
# usage:  ATRIO_PY=<PY> bash part-c-drill.sh <patched clone> <empty scratch folder outside it>
# Every line it prints that starts "CHECK" ends in PASS or FAIL; the last line says ALL PASS or SOME FAIL.
# A refusal is a JSON "deny" on stdout with exit 0; an exit of 2 or any other output is a crash of the hook, which
# would lock the window, so a check that expects a refusal or a pass also asserts the exit code.
set -u
SRC="${1:-}"; FX="${2:-}"
[ -n "${ATRIO_PY:-}" ] || { echo "ATRIO_PY is not set"; exit 2; }
# both arguments are checked before anything is written: an empty or missing one must not reach a drive root
[ $# -eq 2 ] && [ -n "$SRC" ] && [ -n "$FX" ] || { echo "usage: part-c-drill.sh <patched clone> <empty scratch folder>"; exit 2; }
[ -f "$SRC/tools/atrio_guard.py" ] && [ -f "$SRC/.claude/settings.json" ] || { echo "the first argument is not a project checkout"; exit 2; }
[ -d "$FX" ] || { echo "the scratch folder must exist"; exit 2; }
SRC="$(cd "$SRC" && pwd)"; FX="$(cd "$FX" && pwd)"
case "$FX" in /|/[a-zA-Z]|"$SRC"|"$SRC"/*) echo "the scratch folder must not be a drive root or inside the checkout"; exit 2;; esac
[ -z "$(ls -A "$FX" 2>/dev/null)" ] || { echo "the scratch folder must be empty"; exit 2; }
mkdir -p "$FX/.claude/atrio/seats" "$FX/state" "$FX/docs"
cp -r "$SRC/tools" "$FX/tools"
mkdir -p "$FX/skills" && cp -r "$SRC/skills/compaction-roleopt" "$FX/skills/compaction-roleopt"
cp "$SRC/.claude/settings.json" "$SRC/.claude/atrio.json" "$SRC/.claude/roleopt.json" "$FX/.claude/"
# the guard wants a real checkout: a git folder with one commit
git -C "$FX" init -q && git -C "$FX" add tools skills .claude >/dev/null 2>&1 \
  && git -C "$FX" -c user.name=drill -c user.email=drill@example.invalid commit -qm fixture >/dev/null 2>&1
export CLAUDE_PROJECT_DIR="$FX" ROLEOPT_STATE_DIR="$FX/state"
CMD=$(grep -o '"command": *"[^|]*|| exit 2"' "$FX/.claude/settings.json" | sed 's/^"command": *"//; s/"$//; s/\\"/"/g')
echo "settings hook command: $CMD"
FAILS=0
mk() { # session tool input [agent_type]
  printf '{"session_id":"%s","cwd":"%s","hook_event_name":"PreToolUse","tool_name":"%s","tool_input":%s%s}' \
    "$1" "$FX" "$2" "$3" "${4:+,\"agent_type\":\"$4\"}"; }
# each runner prints the hook's output, a blank line, and "RC=<exit code>"
S() { { printf '%s' "$1" | timeout 60 bash -c "$CMD" 2>&1; rc=$?; echo; echo "RC=$rc"; }; }   # the settings entry
R() { { printf '%s' "$1" | timeout 60 "$ATRIO_PY" -I "$FX/tools/atrio_guard.py" role atrio-tl 2>&1; rc=$?; echo; echo "RC=$rc"; }; }
rcof() { printf '%s' "${1##*RC=}"; }
outof() { printf '%s' "${1%RC=*}" | tr -d '\n'; }
refused() { # name, result, needles...  : exit 0, a deny, and every needle present
  local n="$1" res="$2"; shift 2; local out; out="$(outof "$res")"; local ok=1
  [ "$(rcof "$res")" = 0 ] || ok=0
  printf '%s' "$out" | grep -q -F '"permissionDecision": "deny"' || ok=0
  for s in "$@"; do printf '%s' "$out" | grep -q -F -- "$s" || ok=0; done
  if [ $ok = 1 ]; then echo "CHECK $n: PASS"; else echo "CHECK $n: FAIL"; echo "  got: $res"; FAILS=1; fi; }
allowed() { # name, result : exit 0 and no output
  local out; out="$(outof "$2")"
  if [ "$(rcof "$2")" = 0 ] && [ -z "$out" ]; then echo "CHECK $1: PASS (exit 0, no output: the call is allowed)"
  else echo "CHECK $1: FAIL"; echo "  got: $2"; FAILS=1; fi; }
GOV="{\"file_path\":\"$FX/.claude/drill-probe.txt\",\"content\":\"x\"}"
PLAIN="{\"file_path\":\"$FX/docs/drill-ok.txt\",\"content\":\"x\"}"
BASH="{\"command\":\"echo hi\"}"

allowed "1 no seat files: a main window's governing Write is not judged by the settings entry" "$(S "$(mk win-plain Write "$GOV")")"
echo '{"session_id":"win-tl","generation":1,"role":"tl","skill":"atrio-tl","replaced":["win-old"]}' > "$FX/.claude/atrio/seats/tl.json"
refused "2 a seat holder's governing Write is refused by the settings entry alone (all a resumed window has): (session), governing path named" \
  "$(S "$(mk win-tl Write "$GOV")")" "atrio guard: (session)" "drill-probe.txt is a governing path"
refused "3 the same Write is refused by the skill's own hook: (role atrio-tl), governing path named" \
  "$(R "$(mk win-tl Write "$GOV")")" "atrio guard: (role atrio-tl)" "drill-probe.txt is a governing path"
allowed "4 a seat holder's plain docs/ Write passes the settings entry" "$(S "$(mk win-tl Write "$PLAIN")")"
allowed "5 a window with no seat, while a seat file exists, passes a governing Write" "$(S "$(mk win-plain Write "$GOV")")"
refused "5b a replaced session's docs/ Write is refused by (session)" "$(S "$(mk win-old Write "$PLAIN")")" "atrio guard: (session)" "no longer holds the tl seat"
refused "6 a sub-agent's governing Write: the sub-agent rules apply" "$(S "$(mk win-plain Write "$GOV" atrio-worker)")" \
  "atrio guard: (session)" "atrio-worker may not write the governing path"
allowed "7 a sub-agent's docs/ Write passes" "$(S "$(mk win-plain Write "$PLAIN" atrio-worker)")"
echo 'not json' > "$FX/.claude/atrio/seats/cto.json"
refused "8 a broken seat file: an unplaced window gets the named refusal, with the file and the way back" \
  "$(S "$(mk win-plain Bash "$BASH")")" "atrio guard: (session) a seat file cannot be read" "seats/cto.json" "type its role command"
allowed "9 a window holding a sound seat keeps working while another seat file is broken" "$(S "$(mk win-tl Bash "$BASH")")"
# the way back: the role command typed in the window (the gauge's prompt hook, which needs no tool)
printf '{"session_id":"win-plain","hook_event_name":"UserPromptSubmit","cwd":"%s","prompt":"/atrio-cto"}' "$FX" \
  | timeout 60 "$ATRIO_PY" -I "$FX/skills/compaction-roleopt/roleopt_gauge.py" prompt >/dev/null 2>&1
seatfile="$(cat "$FX/.claude/atrio/seats/cto.json" 2>&1)"
if printf '%s' "$seatfile" | grep -q -F win-plain; then echo "CHECK 10 typing the seat's role command rewrote the file for that window: PASS"
else echo "CHECK 10 typing the seat's role command rewrote the file for that window: FAIL"; echo "  got: $seatfile"; FAILS=1; fi
refused "11 after it, that window is the cto: its governing Write is refused by (session), governing path named" \
  "$(S "$(mk win-plain Write "$GOV")")" "atrio guard: (session)" "drill-probe.txt is a governing path"
allowed "12 and its docs/ Write passes" "$(S "$(mk win-plain Write "$PLAIN")")"
rm -f "$FX"/.claude/atrio/seats/*.json
[ "$FAILS" = 0 ] && echo "ALL PASS" || echo "SOME FAIL"
exit $FAILS
