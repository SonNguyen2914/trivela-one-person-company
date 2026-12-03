#!/usr/bin/env bash
# Archive the last run and reset the board, tasks, reviews, state and outputs.
set -euo pipefail
cd "$(dirname "$0")/.."
stamp=$(date +%Y%m%d-%H%M%S)
if compgen -G "tasks/*.md" >/dev/null || [ -n "$(ls -A output/docs output/design output/final 2>/dev/null)" ]; then
  mkdir -p "archive/$stamp"
  cp -R board.md tasks reviews output state memory "archive/$stamp/" 2>/dev/null || true
fi
rm -rf tasks/* reviews/* output/docs/* output/design/* output/final/* output/ops/*
printf 'ok\n' > state/resources.txt; : > state/heavy.log
cat > board.md <<'B'
# TRIVELA board

| id | item | owner | state | pct | eta | needs_boss | note |
|---|---|---|---|---|---|---|---|
| (empty) | waiting for the boss's request | coordinator | todo | 0 | n/a | no | |
B
echo "reset done (previous run archived as archive/$stamp if there was one)"
