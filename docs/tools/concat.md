# Edit pass — Concat (with ffmpeg fallback)

**Upstream:** [jub0t/Concat](https://github.com/jub0t/Concat) by Jareer Abdullah, AGPL-3.0, pinned `cc645b7` (v0.2.13).
An open-source CapCut-style editor with a JSON-RPC API. **CodeReel runs it as a separate program** (`concat-cli api`,
one JSON request per line on stdin) and contains none of its code.

**When:** after scenes, voice, Whisper and music exist; once per platform frame; before master and QA.

**Calls CodeReel makes** (`codereel/edit_concat.py`, `codereel/edit.py`):
`project.create` → `project.setVideo` (platform size, 30 fps) → `media.import` → `addClipsInSequence` → `trimClip`
(exact shot lengths) → `frameClip fill` (reframe any kit to the platform) → `addTransitionClip`
(`concat.whip-pan`, `concat.light-leak-transition`, `concat.dissolve`) → narration lane with voice filters →
music lane + `setClipKey volume` ducking keys from Whisper speech spans → captions (`concat.pop` vertical,
`concat.karaoke` wide) → `project.save` → `export.run` → `export.done`.
The saved project stays in `jobs/<job>/edit/<platform>/` so you can open it in the Concat desktop app.

**Build** (setup.sh, same toolchain as Concat's CI):
```bash
git clone https://github.com/jub0t/Concat vendor/Concat && git -C vendor/Concat checkout cc645b7
source vendor/concat-env.sh
(cd vendor/Concat && scripts/ci/fetch.sh ffmpeg-linux64 ffmpeg.tar.xz && mkdir -p ffmpeg-dev \
  && tar -xf ffmpeg.tar.xz -C ffmpeg-dev --strip-components=1 && scripts/ci/onnxruntime.sh linux-x64)
(cd vendor/Concat/src && cargo build --release -p concat-cli)     # ~9 min on 4 CPU cores
```
Rust 1.95, BtbN FFmpeg 8.1 (has libopenh264 — Debian's FFmpeg does not), ONNX Runtime 1.28.0.

**Fallback:** `--editor ffmpeg`, or automatically when Concat is missing or fails: scale/crop, concat, burned SRT,
sidechain-compressed music.

**Verified:** full feature pass on one film (35 calls per aspect, 0 failed) → `concat__full-flow__16x9/9x16` in the
gallery; checklist in [../CONCAT-DONE.md](../CONCAT-DONE.md); API notes in [../CONCAT.md](../CONCAT.md).
Upstream test suite: 1376/1377 pass (one upstream captions test fails at this commit).
