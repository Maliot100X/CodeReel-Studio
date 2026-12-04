# lemo-opuscar in CodeReel (mode 3, and the Kokoro voice)

- **Usage guide:** [docs/tools/lemo-opuscar.md](../../docs/tools/lemo-opuscar.md) · adapter `codereel/kits/lemo.py` · voice `codereel/voice.py`
- **Install:** [install.sh](install.sh) · original log [SETUP-LOG.md](SETUP-LOG.md)
  - default: `sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice` + `sh tools/fetch.sh voice` (Kokoro-82M ONNX)
  - `--full-kits`: `setup.sh deps voice music`, `requirements-dev.txt`, `tools/fetch.sh hdri`, `tools/fetch.sh instruments all`, `setup.sh demo <slug>` for all 99 styles
- **Local changes:** [local-changes.patch](local-changes.patch) — `core/image/gen_image.py` local SD-Turbo backend
  (`LEMO_IMAGE_BACKEND=local`, `LOCAL_IMAGE_PYTHON`, `LOCAL_IMAGE_GEN`), `core/tts/asr_check.py` honours
  `WHISPER_COMPUTE_TYPE` (int8 was nondeterministic on this CPU; float32 used), comic-history RIG id remap + parts index,
  re-measured voice data, SOURCES.jsonl / font fixes. Generated art + posters: Release `kit-state-v0.1.0.tar.gz`.
- **Scripts:** `scripts/lemo-clip.mjs` (time-window render), `scripts/lemo-comic-sheets/` (SD-Turbo part pieces → sheets),
  `scripts/lemo-newsreel-asr/search.py` (Kokoro voice search for ASR pass), `scripts/build-logs-scripts/` (every
  source/font fetch and build script we ran, as-is).
- **Films + commands:** [EXAMPLES.md](EXAMPLES.md). Third-party credits per film: [docs/credits/](../../docs/credits/).
