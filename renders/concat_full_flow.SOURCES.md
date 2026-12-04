# concat_full_flow — exactly what went in

Outputs (exported by Concat `export.run`, codec h264, crf 18, preset medium):

| Output | sha256 |
|---|---|
| `renders/concat_full_flow_16x9.mp4` | `d53b4064de45a71e5bf85794890c4c123e75e9ed22d9ea97c6c7d3a855aacb7a` |
| `renders/concat_full_flow_9x16.mp4` | `ac0e6e3e9266ef3808128c6f851f971931f197c811b362850835a6603f1fe582` |

## Picture + film sound — the ONE source video
| File | What | sha256 |
|---|---|---|
| `/workspace/anim-kits/renders/mg15_story_30s.mp4` | "Keep a Light On", mg-styles-15, 1920×1080 30 fps h264 + aac, 30.000 s — delivered earlier; its own score/SFX is the music bed | `1f6f968d11a28c7ab7dbd1eb43f3d52447202020c01ba27a55456438f98b4fbf` |

No other video, image or music file was used. No new film was rendered.

## Narration (added so Whisper has speech to caption; the film has none)
Generated with lemo-opuscar's own `core/tts/tts.py` (Kokoro-82M, run from the kit's venv; output written only to
`tests/out/fullflow/voice/`, nothing written in the kit). Script: `tests/out/fullflow/lines.json`.

| File | Line | Voice | Length | Placed at (timeline) | sha256 |
|---|---|---|---|---|---|
| `tests/out/fullflow/voice/l1.wav` | "One lantern. One long night." | Kokoro `bm_george` speed 0.9 | 2.365 s | 1.6 s | `57999eaece663a4d…` |
| `tests/out/fullflow/voice/l2.wav` | "Then the storm came." | Kokoro `bm_george` speed 0.9 | 1.742 s | 10.2 s | `687c746838ecddb2…` |
| `tests/out/fullflow/voice/l3.wav` | "The wave hit, and the flame went out." | Kokoro `bm_george` speed 0.9 | 2.722 s | 12.9 s | `1530faa1a4d8fd21…` |
| `tests/out/fullflow/voice/l4.wav` | "But one by one, the windows answered." | Kokoro `bm_george` speed 0.9 | 2.912 s | 17.9 s | `b8017d9fc15b6610…` |
| `tests/out/fullflow/voice/l5.wav` | "The lighthouse lit the way home." | Kokoro `bm_george` speed 0.9 | 2.642 s | 21.0 s | `a90f8ab4df664276…` |
| `tests/out/fullflow/voice/l6.wav` | "Keep a light on." | Kokoro `bm_george` speed 0.85 | 1.401 s | 27.6 s | `0e4e53f745dcd5e5…` |

## Caption data
- 16:9: Concat's own whisper.cpp model `base.en` (`models.download` → `~/.local/share/app.concat.editor/whisper-models/ggml-base.en.bin`), `captions.transcribe` on each line clip → `captions.place` style `concat.karaoke`. Raw segments: `tests/out/fullflow/concat_whisper_segments.json`.
- 9:16: faster-whisper `base.en` word times (`tests/out/fullflow/whisper_words.json`) → `captions.place` style `concat.pop`, keywords storm/light/home.

## Edit recipe + evidence
Script `tests/concat_full_flow.py`; feature results `renders/concat_full_flow.features.{16x9,9x16}.json`; Concat projects
`tests/out/fullflow/full_flow_{16x9,9x16}/`; full project documents `tests/out/fullflow/full_flow_*.project.json`;
Concat preview frames/covers `tests/out/fullflow/full_flow_*_frame21.png`, `*_cover.png`; contact sheets `out16.png`, `out916.png`.
