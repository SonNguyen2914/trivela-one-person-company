#!/usr/bin/env bash
# Build the TRIVELA team in Herdr: one workspace, five panes, five agents.
# Start Herdr first (run `herdr` in a terminal, or open the Herdr app), then run:
#   bash scripts/start_team.sh
# Layout:  coordinator (left, tall)  |  designer   | doclead
#                                    |  storage    | reviewer
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
j() { python3 -c "import json,sys; d=json.load(sys.stdin); r=d.get('result',d); print(eval(sys.argv[1]))" "$1"; }

herdr status | grep -q "status: running" || { echo "Herdr is not running: start it with 'herdr' first."; exit 1; }

# One team only: an old TRIVELA workspace with the same agent names would steal the work.
if herdr workspace list | python3 -c "import json,sys; sys.exit(0 if any(w.get('label')=='TRIVELA' for w in json.load(sys.stdin)['result']['workspaces']) else 1)"; then
  echo "A TRIVELA workspace already exists. Close it first (herdr workspace list, then herdr workspace close <id>)."; exit 1
fi

WS=$(herdr workspace create --label TRIVELA --cwd "$ROOT" --focus)
P_COORD=$(echo "$WS" | j "r['root_pane']['pane_id']")
P_DES=$(herdr pane split "$P_COORD" --direction right --ratio 0.62 --cwd "$ROOT" --no-focus | j "r['pane']['pane_id']")
P_DOC=$(herdr pane split "$P_DES" --direction right --cwd "$ROOT" --no-focus | j "r['pane']['pane_id']")
P_STO=$(herdr pane split "$P_DES" --direction down --cwd "$ROOT" --no-focus | j "r['pane']['pane_id']")
P_REV=$(herdr pane split "$P_DOC" --direction down --cwd "$ROOT" --no-focus | j "r['pane']['pane_id']")
for p in "$P_COORD:Coordinator · Claude" "$P_DES:UI/UX Designer · Claude" "$P_DOC:Doc Lead · Codex" "$P_STO:Storage Manager · Claude" "$P_REV:Reviewer · Codex"; do
  herdr pane rename "${p%%:*}" "${p#*:}" >/dev/null 2>&1 || true
done
sleep 1

CLAUDE_TOOLS='Read Edit Write Glob Grep Bash(python3 scripts/*) Bash(du *) Bash(find output *) Bash(ls *) Bash(cat *) Bash(date *) Bash(echo *)'
herdr agent start coordinator --kind claude --pane "$P_COORD" -- --permission-mode acceptEdits \
  --allowedTools "$CLAUDE_TOOLS Bash(herdr agent *) Bash(herdr pane read *)"
herdr agent start designer --kind claude --pane "$P_DES" -- --permission-mode acceptEdits \
  --allowedTools "$CLAUDE_TOOLS Bash(\"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser\" *)"
herdr agent start storage --kind claude --pane "$P_STO" -- --permission-mode acceptEdits --allowedTools "$CLAUDE_TOOLS"
herdr agent start doclead --kind codex --pane "$P_DOC" -- --sandbox workspace-write --ask-for-approval never
herdr agent start reviewer --kind codex --pane "$P_REV" -- --sandbox workspace-write --ask-for-approval never

# Each agent learns its role. Nobody works until the Coordinator wakes them with a task.
for a in coordinator designer storage doclead reviewer; do
  role=$a; [ $a = doclead ] && role=doc-lead; [ $a = storage ] && role=storage-manager
  herdr agent prompt "$a" "You are the TRIVELA agent named '$a'. Read TEAM.md, roles/$role.md and memory/$a.md now. Reply in two sentences: your job, and the one rule you must never break. Then wait: do no work until a task file for you is ready and you are told to start." --wait --timeout 180000 >/dev/null
done
herdr agent focus coordinator >/dev/null
echo "Team ready. Talk only to the Coordinator (left pane). Paste requests/01-matchday-preview.md to start."
