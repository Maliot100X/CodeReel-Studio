# Manual setup — every command `setup.sh` runs, in order

Use this when you want to do it by hand or debug one step. `KITS=./kits` (or `$CODEREEL_KITS_DIR`).

## 0. System (Debian/Ubuntu)
```bash
sudo apt-get install -y git curl ffmpeg python3 python3-venv python3-pip build-essential pkg-config clang \
  libfontconfig1-dev libxkbcommon-dev libwayland-dev libvulkan-dev mesa-vulkan-drivers espeak-ng
curl -fsSLo /tmp/chrome.deb https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && sudo apt-get install -y /tmp/chrome.deb
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt-get install -y nodejs
cp .env.example .env
```

## 1. Kits at pinned commits
```bash
git clone --filter=blob:none https://github.com/Vincentwei1021/mg-styles-15.git $KITS/mg-styles-15 && git -C $KITS/mg-styles-15 checkout 96dbd78
git clone --filter=blob:none https://github.com/JohnHeibel/ClaudeAnimationBase.git $KITS/ClaudeAnimationBase && git -C $KITS/ClaudeAnimationBase checkout 0ac8bf2
git clone --filter=blob:none https://github.com/lemomo-ai/lemo-opuscar.git $KITS/lemo-opuscar && git -C $KITS/lemo-opuscar checkout 439b98a
git clone --filter=blob:none https://github.com/kaomei/stickman-video-director.git $KITS/stickman-video-director && git -C $KITS/stickman-video-director checkout c39778a
```

## 2. Our local kit changes + generated kit state (skip both for clean upstream)
```bash
for k in mg-styles-15 ClaudeAnimationBase lemo-opuscar stickman-video-director; do git -C $KITS/$k apply "$PWD/integrations/$k/local-changes.patch"; done
curl -fLo /tmp/kit-state.tar.gz https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/kit-state-v0.1.0.tar.gz
tar -xzf /tmp/kit-state.tar.gz -C $KITS
```

## 3. Each kit's own install
```bash
(cd $KITS/mg-styles-15 && npm install)
(cd $KITS/ClaudeAnimationBase && npm install)
(cd $KITS/lemo-opuscar && sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice && sh tools/fetch.sh voice)
(cd $KITS/stickman-video-director/skills/directing-stickman-videos && npm ci && node scripts/autopilot.mjs doctor)
```
Everything we additionally fetched (`--full-kits`): see `integrations/mg-styles-15/install.sh` and `integrations/lemo-opuscar/install.sh`.

## 4. Concat (AGPL-3.0, separate program)
```bash
git clone --filter=blob:none https://github.com/jub0t/Concat.git vendor/Concat && git -C vendor/Concat checkout cc645b7
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --default-toolchain none; export PATH="$HOME/.cargo/bin:$PATH"
(cd vendor/Concat && scripts/ci/fetch.sh ffmpeg-linux64 ffmpeg.tar.xz && mkdir -p ffmpeg-dev && tar -xf ffmpeg.tar.xz -C ffmpeg-dev --strip-components=1 && scripts/ci/onnxruntime.sh linux-x64)
. vendor/concat-env.sh && (cd vendor/Concat/src && cargo build --release -p concat-cli)
vendor/Concat/src/target/release/concat-cli --version
```

## 5. CodeReel venv, Whisper model, CLI
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -c "from faster_whisper import WhisperModel; WhisperModel('base.en', device='cpu', compute_type='int8')"
ln -sfn "$PWD/bin/codereel" ~/.local/bin/codereel
```

## 6. Optional
```bash
./setup.sh --with-local-images   # SD-Turbo CPU image backend (torch CPU + diffusers) → LOCAL_IMAGE_* in .env
./setup.sh --full-kits           # lemo music/hdri/instruments/99 demos, mg py3.12 venv + fonts + audio + Blender 5.1
```
Optional keys in `.env`: `GEMINI_API_KEY`, `ELEVENLABS_API_KEY`, `OPENAI_API_KEY`.

## 7. Verify
```bash
./setup.sh --check        # all 5 tools: pins, patches, kit state, deps, Kokoro, concat-cli, venv + codereel doctor
codereel plan --topic "Why lighthouses still matter" --mode 5 --platform tiktok --job first && cat jobs/first/scenes/commands.sh
```
