#!/usr/bin/env bash
# ClaudeAnimationBase — the exact install we ran (see SETUP-LOG.md). Usage: install.sh <kit_dir> <repo_root> <full>
set -euo pipefail; K="$1"; cd "$K"
[ -d node_modules ] || npm install          # README: npm install (Puppeteer Chrome); renders use --soft-gl on CPU
echo "ok   ClaudeAnimationBase installed"
