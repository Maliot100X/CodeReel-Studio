#!/usr/bin/env bash
# mg-styles-15 — the exact install we ran (see SETUP-LOG.md). Usage: install.sh <kit_dir> <repo_root> <full:0|1>
set -euo pipefail; K="$1"; ROOT="$2"; FULL="${3:-0}"; cd "$K"
[ -d node_modules ] || npm install                                  # README step: Node 22.12+ deps (Puppeteer harness)
command -v google-chrome >/dev/null || echo "WARN google-chrome missing: export MG_CHROME=<chrome path>"
if [ "$FULL" = 1 ]; then
  # Python 3.12 venv with the pinned requirements (system 3.13 cannot install the pins) — needs `uv`
  if [ ! -x .venv312/bin/python ]; then command -v uv >/dev/null || python3 -m pip install --user -q uv
    uv venv -p 3.12 .venv312 && uv pip install -p .venv312/bin/python -r requirements.txt; fi
  MG_FONTS_DIR="$K/assets/fonts" .venv312/bin/python "$ROOT/integrations/mg-styles-15/scripts/mg-fonts.py"   # fonts from assets/fonts/README.md
  for d in demos/*/; do [ -f "$d/audio.py" ] && [ ! -f "$d/out/audio.wav" ] && (cd "$d" && "$K/.venv312/bin/python" audio.py) || true; done  # per-demo soundtracks
  if [ ! -x "$ROOT/tools/bin/blender-5.1.0-linux-x64/blender" ]; then mkdir -p "$ROOT/tools/bin" && (cd "$ROOT/tools/bin" && \
    curl -fL --retry 3 -C - -o blender.tar.xz https://download.blender.org/release/Blender5.1/blender-5.1.0-linux-x64.tar.xz && tar xf blender.tar.xz && rm blender.tar.xz); fi
fi
echo "ok   mg-styles-15 installed (full=$FULL)"
