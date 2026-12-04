# mg-styles-15 in CodeReel (mode 1)

- **Usage guide:** [docs/tools/mg-styles-15.md](../../docs/tools/mg-styles-15.md) · adapter `codereel/kits/mg.py`
- **Install exactly as we did:** [install.sh](install.sh) · log of the original install: [SETUP-LOG.md](SETUP-LOG.md)
- **Local changes:** [local-changes.patch](local-changes.patch) — CPU Cycles path in `demos/04-3d-render/blender/{render,scene}.py`
  (`MG_DEVICE=NONE|CPU`), new demo `demos/16-story-30s/` + `prompts/16-story-30s.md`.
- **Scripts:** `scripts/mg-fonts.py` (fetches the fonts listed in `assets/fonts/README.md`; `MG_FONTS_DIR`),
  `scripts/blender-dl.sh` (Blender 5.1), `scripts/queue-after-cpu.sh` (the 240-frame CPU 3D render queue).
- **Env:** `MG_CHROME=/usr/bin/google-chrome`, `MG_GPU_ARGS='--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox'`, `MG_DEVICE=NONE`.
- **Films + commands:** [EXAMPLES.md](EXAMPLES.md)
