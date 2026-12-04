# Concat in CodeReel (edit pass)

- **Usage guide:** [docs/tools/concat.md](../../docs/tools/concat.md) · API notes [docs/CONCAT.md](../../docs/CONCAT.md) ·
  feature checklist [docs/CONCAT-DONE.md](../../docs/CONCAT-DONE.md) · hub docs mirror [docs/concat-hub/](../../docs/concat-hub/)
- **Install:** [install.sh](install.sh) — pinned clone `cc645b7`, `scripts/ci/fetch.sh ffmpeg-linux64` (BtbN FFmpeg 8.1 with
  libopenh264), `scripts/ci/onnxruntime.sh linux-x64` (1.28.0), `source vendor/concat-env.sh`, `cargo build --release -p concat-cli`.
  Original build/test log: [SETUP-LOG.md](SETUP-LOG.md).
- **Licence:** AGPL-3.0. CodeReel runs it as a separate program over JSON-RPC (`concat-cli api`) and contains none of its code.
- **Driver:** `codereel/edit_concat.py`, `codereel/edit.py`; tests `tests/concat_check.sh`, `tests/concat_edit_demo.py`, `tests/concat_full_flow.py`.
- **Films + commands:** [EXAMPLES.md](EXAMPLES.md)
