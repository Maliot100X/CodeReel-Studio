#!/usr/bin/env bash
# CodeReel Studio — one-click setup. Idempotent: re-running skips what is already in place.
# Reproduces the exact tool setup of the CodeReel build machine for all 5 tools:
#   mg-styles-15 · ClaudeAnimationBase · lemo-opuscar · stickman-video-director (pinned clones, their OWN installers,
#   our documented local changes from integrations/<kit>/local-changes.patch, generated kit state from the Release)
#   + Concat (pinned source, built like its CI) + CodeReel's venv (faster-whisper, edge-tts) + Whisper model.
#
#   ./setup.sh                    kits + patches + kit state + Concat + venv + doctor
#   ./setup.sh --system           also apt-install system packages (needs sudo; Debian/Ubuntu)
#   ./setup.sh --full-kits        also every heavy official fetch we ran (lemo: all 99 demos, instruments, hdri;
#                                 mg: py3.12 venv, fonts, per-demo audio, Blender 5.1) — many GB, hours
#   ./setup.sh --with-local-images  free CPU SD-Turbo image backend (integrations/local-image-gen)
#   ./setup.sh --upstream-only    clean upstream kits: no patches, no kit-state archive
#   ./setup.sh --skip-concat      no Concat build (the ffmpeg fallback editor is used)
#   ./setup.sh --skip-kits        no kit clones/installs (story/voice/subtitles/edit still work)
#   ./setup.sh --check            install NOTHING; verify all 5 tools, pins, patches, venv, then `codereel doctor`
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; cd "$ROOT"
VERSION=v0.1.0; REPO=Maliot100X/CodeReel-Studio
SYSTEM=0; SKIP_CONCAT=0; SKIP_KITS=0; UPSTREAM_ONLY=0; LOCAL_IMG=0; FULL=0; CHECK=0
for a in "$@"; do case "$a" in --system) SYSTEM=1;; --skip-concat) SKIP_CONCAT=1;; --skip-kits) SKIP_KITS=1;;
  --upstream-only) UPSTREAM_ONLY=1;; --with-local-images) LOCAL_IMG=1;; --full-kits) FULL=1;; --check) CHECK=1;;
  -h|--help) sed -n 2,19p "$0"; exit 0;; *) echo "unknown option $a"; exit 2;; esac; done
[ "$CHECK" = 1 ] || [ -f .env ] || cp .env.example .env
envget() { if [ -n "${!1:-}" ]; then echo "${!1}"; elif [ -f .env ]; then sed -n "s/^$1=//p" .env | tail -1 | sed 's/ *#.*//'; fi; }
CODEREEL_KITS_DIR="$(envget CODEREEL_KITS_DIR)"; CODEREEL_CONCAT_DIR="$(envget CODEREEL_CONCAT_DIR)"; export CODEREEL_CONCAT_DIR
KITS="${CODEREEL_KITS_DIR:-$ROOT/kits}"; CONCAT="${CODEREEL_CONCAT_DIR:-$ROOT/vendor/Concat}"
step() { printf '\n\033[1;35m==> %s\033[0m\n' "$*"; }
have() { command -v "$1" >/dev/null 2>&1; }
# name|url|pin   (codereel/config.py UPSTREAMS mirrors these)
PINS="mg-styles-15|https://github.com/Vincentwei1021/mg-styles-15.git|96dbd78
ClaudeAnimationBase|https://github.com/JohnHeibel/ClaudeAnimationBase.git|0ac8bf2
lemo-opuscar|https://github.com/lemomo-ai/lemo-opuscar.git|439b98a
stickman-video-director|https://github.com/kaomei/stickman-video-director.git|c39778a"
CONCAT_URL=https://github.com/jub0t/Concat.git; CONCAT_PIN=cc645b7
patch_state() { # kit dir -> applied | clean | conflict | none
  local p="$ROOT/integrations/$1/local-changes.patch"; [ -s "$p" ] || { echo none; return; }
  if git -C "$2" apply --reverse --check "$p" 2>/dev/null; then echo applied
  elif git -C "$2" apply --check "$p" 2>/dev/null; then echo clean; else echo conflict; fi; }
clone() { # name url pin dir
  if [ -d "$4/.git" ]; then echo "ok   $1 present ($(git -C "$4" rev-parse --short=7 HEAD))"
  else git clone --filter=blob:none "$2" "$4" && git -C "$4" checkout -q "$3" && echo "ok   $1 @ $3"; fi; }

# ------------------------------------------------------------------ --check
if [ "$CHECK" = 1 ]; then
  FAILS=0; ok() { echo "PASS $*"; }; bad() { echo "FAIL $*"; FAILS=$((FAILS+1)); }; warn() { echo "WARN $*"; }
  step "check: system tools"
  for t in git node npm python3 ffmpeg ffprobe; do have "$t" && ok "$t" || bad "$t missing"; done
  { have google-chrome || have chromium; } && ok chrome || warn "chrome not found (mg-styles-15 / ClaudeAnimationBase renders)"
  step "check: the 4 kits in $KITS"
  while IFS='|' read -r n u pin; do d="$KITS/$n"
    if [ -d "$d/.git" ]; then h=$(git -C "$d" rev-parse --short=7 HEAD); [ "$h" = "$pin" ] && ok "$n @ $pin" || bad "$n at $h, pin is $pin"
      st=$(patch_state "$n" "$d"); case "$st" in applied|none) ok "$n local changes: $st";; clean) warn "$n local changes not applied (--upstream-only?)";; *) bad "$n local changes: $st";; esac
      [ -f "$d/.codereel-kit-state" ] && ok "$n kit state $(cat "$d/.codereel-kit-state")" || warn "$n kit-state archive not extracted"
    else bad "$n not cloned (run ./setup.sh)"; fi; done <<< "$PINS"
  [ -d "$KITS/mg-styles-15/node_modules" ] && ok "mg-styles-15 node_modules" || bad "mg-styles-15 npm install missing"
  [ -d "$KITS/ClaudeAnimationBase/node_modules" ] && ok "ClaudeAnimationBase node_modules" || bad "ClaudeAnimationBase npm install missing"
  [ -x "$KITS/lemo-opuscar/.venv/bin/python" ] && [ -d "$KITS/lemo-opuscar/node_modules" ] && ok "lemo-opuscar deps (venv + node_modules)" || bad "lemo-opuscar deps missing"
  [ -n "$(ls "$KITS"/lemo-opuscar/core/tts/*.onnx 2>/dev/null)" ] && ok "Kokoro model (lemo core/tts)" || bad "Kokoro model missing (tools/fetch.sh voice)"
  [ -d "$KITS/stickman-video-director/skills/directing-stickman-videos/node_modules" ] && ok "stickman node_modules" || bad "stickman npm ci missing"
  step "check: Concat"
  if [ -x "$CONCAT/src/target/release/concat-cli" ]; then
    [ "$(git -C "$CONCAT" rev-parse --short=7 HEAD)" = "$CONCAT_PIN" ] && ok "Concat @ $CONCAT_PIN" || bad "Concat not at $CONCAT_PIN"
    ok "concat-cli $("$CONCAT/src/target/release/concat-cli" --version 2>/dev/null | head -1)"
  else warn "concat-cli not built (ffmpeg fallback editor will be used)"; fi
  step "check: CodeReel venv + Whisper"
  [ -x .venv/bin/python ] && .venv/bin/python -c "import faster_whisper, edge_tts, numpy" 2>/dev/null && ok "venv (faster-whisper, edge-tts, numpy)" || bad "venv missing or incomplete"
  step "check: codereel doctor"
  if [ -x .venv/bin/python ]; then bin/codereel doctor || FAILS=$((FAILS+1)); else bad "doctor skipped (no venv)"; fi
  echo; [ "$FAILS" = 0 ] && echo "CHECK PASSED" || echo "CHECK: $FAILS problem(s) — run ./setup.sh to fix"
  exit "$FAILS"
fi

# ------------------------------------------------------------------ install
step "1/8 system tools"
if [ "$SYSTEM" = 1 ] && have apt-get; then
  sudo apt-get update -y
  sudo apt-get install -y git curl ffmpeg python3 python3-venv python3-pip build-essential pkg-config clang \
    libfontconfig1-dev libxkbcommon-dev libwayland-dev libvulkan-dev mesa-vulkan-drivers espeak-ng
  have google-chrome || { curl -fsSLo /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt-get install -y /tmp/chrome.deb; }
  have node || { curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt-get install -y nodejs; }
fi
for t in git node npm python3 ffmpeg ffprobe; do have "$t" && echo "ok   $t" || { echo "MISSING $t (run ./setup.sh --system or install it)"; exit 1; }; done
have google-chrome || have chromium || echo "warn chrome not found: mg-styles-15 and ClaudeAnimationBase renders need Chrome (MG_CHROME)"

if [ "$SKIP_KITS" = 0 ]; then
  step "2/8 animation kits (pinned clones into $KITS)"
  mkdir -p "$KITS"
  while IFS='|' read -r n u pin; do clone "$n" "$u" "$pin" "$KITS/$n"; done <<< "$PINS"
  if [ "$UPSTREAM_ONLY" = 0 ]; then
    step "3/8 our documented local kit changes (integrations/<kit>/local-changes.patch, docs/KIT-LOCAL-CHANGES.md)"
    while IFS='|' read -r n u pin; do st=$(patch_state "$n" "$KITS/$n")
      case "$st" in clean) git -C "$KITS/$n" apply "$ROOT/integrations/$n/local-changes.patch" && echo "ok   $n patched";;
        applied) echo "ok   $n patch already applied";; none) echo "ok   $n no patch";;
        *) echo "WARN $n: patch does not apply cleanly (local edits?) — left as is";; esac; done <<< "$PINS"
    echo "-- generated kit state (fonts, lemo SD-Turbo art, rebuilt posters, lockfiles) from Release $VERSION"
    if [ ! -f "$KITS/lemo-opuscar/.codereel-kit-state" ]; then
      A="$ROOT/.cache/kit-state-$VERSION.tar.gz"; mkdir -p "$ROOT/.cache"
      [ -f "$A" ] || curl -fL --retry 3 -o "$A" "https://github.com/$REPO/releases/download/$VERSION/kit-state-$VERSION.tar.gz" \
        || echo "WARN could not download kit-state archive (kits stay upstream+patches)"
      [ -f "$A" ] && tar -xzf "$A" -C "$KITS" && while IFS='|' read -r n u pin; do echo "$VERSION" > "$KITS/$n/.codereel-kit-state"; done <<< "$PINS" && echo "ok   kit state extracted"
    else echo "ok   kit state already extracted"; fi
  fi
  step "4/8 each kit's own install step (integrations/<kit>/install.sh, full=$FULL)"
  while IFS='|' read -r n u pin; do bash "$ROOT/integrations/$n/install.sh" "$KITS/$n" "$ROOT" "$FULL"; done <<< "$PINS"
else echo "skip kits"; fi

if [ "$SKIP_CONCAT" = 0 ]; then
  step "5/8 Concat (jub0t/Concat, AGPL-3.0) — separate program, pinned source, built like its CI"
  clone Concat "$CONCAT_URL" "$CONCAT_PIN" "$CONCAT"
  bash "$ROOT/integrations/concat/install.sh" "$CONCAT" "$ROOT"
else echo "skip Concat (ffmpeg fallback editor will be used)"; fi

step "6/8 CodeReel venv (faster-whisper, edge-tts, numpy) + Whisper model"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/python -c "import faster_whisper, edge_tts, numpy" 2>/dev/null || .venv/bin/pip install -q -r requirements.txt
WM="$(envget WHISPER_MODEL)"; .venv/bin/python -c "from faster_whisper import WhisperModel; WhisperModel('${WM:-base.en}', device='cpu', compute_type='int8')" && echo "ok   whisper ${WM:-base.en} cached"
if [ "$LOCAL_IMG" = 1 ]; then
  LI="$ROOT/integrations/local-image-gen"
  [ -x "$LI/.venv/bin/python" ] || { python3 -m venv "$LI/.venv" && "$LI/.venv/bin/pip" install -q torch --index-url https://download.pytorch.org/whl/cpu \
    && "$LI/.venv/bin/pip" install -q diffusers transformers accelerate pillow; }
  grep -q '^LOCAL_IMAGE_PYTHON=' .env || printf '\nLOCAL_IMAGE_PYTHON=%s\nLOCAL_IMAGE_GEN=%s\nHF_HOME=%s\nLEMO_IMAGE_BACKEND=local\n' \
    "$LI/.venv/bin/python" "$LI/local_image_gen.py" "$LI/hf-cache" >> .env
  echo "ok   local SD-Turbo backend (paths in .env; model downloads on first use)"
fi

step "7/8 CLI on PATH"
mkdir -p "$HOME/.local/bin"; ln -sfn "$ROOT/bin/codereel" "$HOME/.local/bin/codereel"; echo "ok   codereel → $HOME/.local/bin/codereel"

step "8/8 self-check"
bash "$ROOT/setup.sh" --check || { echo "check found problems (see FAIL lines above)"; exit 1; }
echo; echo "Ready. Try:  codereel plan --topic \"the lighthouse keeper who never left\" --mode 5 --platform tiktok"
