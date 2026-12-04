#!/usr/bin/env bash
# stickman-video-director — the exact install we ran. Usage: install.sh <kit_dir> <repo_root> <full>
set -euo pipefail; K="$1"; S="$K/skills/directing-stickman-videos"; cd "$S"
[ -d node_modules ] || npm ci
node scripts/autopilot.mjs doctor || echo "WARN autopilot doctor reported problems (see above)"
[ "${3:-0}" = 1 ] && { npm test >/dev/null 2>&1 && echo "ok   stickman tests pass" || echo "WARN stickman npm test failed"; } || true
echo "ok   stickman-video-director installed"
