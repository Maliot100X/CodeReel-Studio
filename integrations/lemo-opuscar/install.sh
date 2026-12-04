#!/usr/bin/env bash
# lemo-opuscar — the exact install we ran (see SETUP-LOG.md). Usage: install.sh <kit_dir> <repo_root> <full:0|1>
set -euo pipefail; K="$1"; ROOT="$2"; FULL="${3:-0}"; cd "$K"
S=plugin/skills/lemo-opuscar/scripts/setup.sh
if [ "$FULL" = 1 ]; then
  sh "$S" deps voice music                  # core + voice (Kokoro, faster-whisper, edge-tts) + music tiers
  [ -x .venv/bin/pip ] && .venv/bin/pip install -q -r requirements-dev.txt || true
  sh tools/fetch.sh voice                   # Kokoro-82M ONNX model (~338 MB) into core/tts/
  sh tools/fetch.sh hdri                    # core/assets/polyhaven
  sh tools/fetch.sh instruments all         # ~1.4 GB sample libraries (freepats, karoryfer, salamander, vcsl, vsco2ce)
  for s in $(ls styles | grep -Ev '^(README.md|_template)$'); do sh "$S" demo "$s" >/dev/null 2>&1 && echo "demo ok $s" || echo "demo FAIL $s"; done
  echo "Per-style sources/fonts we fetched by hand are in scripts/build-logs-scripts/ (lemo-sources.sh, lemo-fonts*.sh, lemo-*-src.sh)."
else
  [ -d node_modules ] && [ -x .venv/bin/python ] || sh "$S" deps voice
  [ -n "$(ls core/tts/*.onnx 2>/dev/null)" ] || sh tools/fetch.sh voice   # Kokoro for `codereel --voice kokoro`
fi
echo "ok   lemo-opuscar installed (full=$FULL)"
