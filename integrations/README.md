# Integrations — the exact setup of all 5 tools

Everything needed to reproduce, on a new machine, the tool setup the CodeReel build machine had. `./setup.sh` drives it;
`./setup.sh --check` verifies all 5.

| Tool | Upstream @ pin (licence) | Folder | Installed by | Local changes | Example films |
|---|---|---|---|---|---|
| mg-styles-15 | [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) @ `96dbd78` (MIT) | [mg-styles-15/](mg-styles-15/) | `install.sh` (npm; `--full-kits`: py3.12 venv, fonts, audio, Blender) | `local-changes.patch` (CPU Cycles, 16-story-30s demo) | [EXAMPLES.md](mg-styles-15/EXAMPLES.md) |
| ClaudeAnimationBase | [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) @ `0ac8bf2` (MIT) | [ClaudeAnimationBase/](ClaudeAnimationBase/) | `install.sh` (npm) | `local-changes.patch` (goto timeout for soft-GL) | [EXAMPLES.md](ClaudeAnimationBase/EXAMPLES.md) |
| lemo-opuscar | [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) @ `439b98a` (MIT code / CC BY-NC docs / CC BY films) | [lemo-opuscar/](lemo-opuscar/) | `install.sh` (kit setup.sh deps voice; `--full-kits`: music, hdri, instruments, 99 demos) | `local-changes.patch` (local image backend, ASR compute type, comic-history RIG remap, demo data) | [EXAMPLES.md](lemo-opuscar/EXAMPLES.md) |
| stickman-video-director | [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) @ `c39778a` (MIT) | [stickman-video-director/](stickman-video-director/) | `install.sh` (npm ci, autopilot doctor) | `local-changes.patch` (local-image-adapter.mjs, b9_whiteboard.py) | [EXAMPLES.md](stickman-video-director/EXAMPLES.md) |
| Concat | [jub0t/Concat](https://github.com/jub0t/Concat) @ `cc645b7` (AGPL-3.0, separate program) | [concat/](concat/) | `install.sh` (BtbN FFmpeg 8.1, ONNX Runtime 1.28, cargo build concat-cli) | none | [EXAMPLES.md](concat/EXAMPLES.md) |
| local image backend (shared) | SD-Turbo via diffusers (ours) | [local-image-gen/](local-image-gen/) | `./setup.sh --with-local-images` | — | used by lemo + stickman films |

Generated kit state that is not code (OFL font instances for mg demos, the SD-Turbo art of the lemo rebuilds, rebuilt
posters/stills, lockfiles) is in the Release asset `kit-state-v0.1.0.tar.gz`; `setup.sh` extracts it into the kits.
Every scripts/ folder holds our helper scripts **exactly as they ran** (they still contain the build box's
`/workspace/anim-kits/...` paths; set `CODEREEL_KITS_DIR=/workspace/anim-kits` or edit the constants).
Usage guides per tool: [docs/tools/](../docs/tools/).
