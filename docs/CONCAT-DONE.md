# Concat — DONE checklist (closed 2026-12-04 21:55 Europe/Skopje)

Concat = jub0t/Concat @ cc645b7, v0.2.13, AGPL-3.0-or-later, built from source in `vendor/Concat/src`
(env: `vendor/concat-env.sh`; BtbN FFmpeg 8.1 with libopenh264, ONNX Runtime 1.28.0 — as Concat's own CI).
The four kits in `/workspace/anim-kits/` were not modified.

## 1. Install / build / test / docs
| Item | Status | Evidence |
|---|---|---|
| Clone + toolchain + system deps | ✔ | BUILD-LOG step 1 |
| `concat-cli` (headless API/CLI) release build | ✔ | `logs/concat-cli-build2.log` |
| `concat` window app (Slint) build | ✔ (built with `opt-level=0` for that crate, `-j1`: full-opt build OOM-killed on this box) | `logs/concat-app-build.log`, `renders/concat_window_xvfb.png` |
| Test suite (14 engine crates) | ✔ 1376/1377 pass; 1 upstream failure: `concat-host captions::tests::captions_are_one_lane_one_edit_and_one_look` (asserts 5 lanes, gets 4 — fails the same at the pinned commit, not environment) | `logs/concat-tests-ci-ffmpeg.log`, BUILD-LOG step 2 |
| MCP server (`concat --mcp headless`) | ✔ handshake + tools list | `tests/concat_check.sh` |
| Developer docs mirrored locally | ✔ | `docs/concat-hub/` |
| Integration docs | ✔ | `docs/CONCAT.md`, `docs/WORKFLOWS.md` (Stage 8), `docs/ARCHITECTURE.md` |
| Python driver | ✔ | `codereel/edit_concat.py` |

## 2. Full-feature edit of ONE existing film (owner t73u)
Input: `/workspace/anim-kits/renders/mg15_story_30s.mp4` only (+ 6 Kokoro narration lines so Whisper has speech; the
film has none). Exact inputs and hashes: `renders/concat_full_flow.SOURCES.md`. Script: `tests/concat_full_flow.py`.

| Output | ffprobe | Loudness (ebur128) |
|---|---|---|
| `renders/concat_full_flow_16x9.mp4` | h264 High 1920×1080 30/1 yuv420p, 948 frames · aac LC 48 kHz stereo · 31.600 s · 39,143,141 B | −14.6 LUFS, peak +0.3 dBFS |
| `renders/concat_full_flow_9x16.mp4` | h264 High 1080×1920 30/1 yuv420p, 948 frames · aac LC 48 kHz stereo · 31.600 s · 22,341,881 B | −14.6 LUFS, peak +0.3 dBFS |

Note: Concat's export has no loudness target or limiter in its API, so peaks reach +0.3 dBFS. CodeReel's master stage
(two-pass loudnorm, TP −1 dBTP, plan step 2.14) is what makes a publish-ready file; the Concat outputs are the edit masters.

### Every Concat feature — status
Legend: **OK** = used in this edit and working · **FAIL** = used and failing (error given) · **N/A** = not applicable / not used, with reason.
Final run: 35 recorded feature calls per aspect, 0 failures (`renders/concat_full_flow.features.{16x9,9x16}.json`).

**Cuts, trims, timing**

| Feature (API) | Status | How it was used |
|---|---|---|
| `addClipAtFirstFree` | OK | film + 6 narration clips |
| `splitClips` | OK | cuts at 9.5 s and 19.5 s |
| `trimClip` (ripple) | OK | 0.4 s removed from picture (src 9.5–9.9) and from sound (src 9.9–10.3) |
| `detachAudio` → split edit | OK | film sound on its own lane, cut 0.4 s after the picture cut = L-cut, back in sync after 9.9 s |
| `setClipSpeedCurve` (speed ramp) | OK | opening 1.25×→0.75×→1.25× (mean 1.0, length stays 9.500 s) |
| `setClipSpeed` (constant) | N/A | the curve covers it; same engine path |
| `clips.freeze` (freeze frame) | OK | 2 s hold on the title card (video 29.6 → 31.6 s) |
| `freezeFrame` edit op | N/A | `clips.freeze` is the API wrapper that writes the still and applies this op |
| `clips.reverse` / `clips.useReversed` | N/A | a reversed shot does not fit this story |
| `mergeClips`, `moveClips`, `removeClips`, `consolidateClips`, `reattachAudio`, `clips.replace` | N/A | not needed by this edit (housekeeping ops) |

**Framing, transform, keyframes**

| Feature (API) | Status | How it was used |
|---|---|---|
| `frameClip` | OK | fill (16:9), fit (9:16) |
| `setTimelineBackground` | OK | 9:16 blur 0.6 (the film blurred behind itself) |
| `setClipKey` scale / offsetX | OK | push-in 1.0→1.12 on act 1, pull-out 1.08→1.0 on act 3 (eased) |
| `setClipKey` volume | OK | ducking (below) |
| `setClipTransform` | OK | positions the underline sticker |
| `setClipKey` rotation / opacity, crop, flipH/V | N/A | not needed |
| masks (`updateClip masks`, `setMaskKey`) | N/A | no shot needs isolating |
| `setClipStabilize` | OK | storm act, smoothness 0.4, maxZoom 1.1 (measured at export) |

**Colour, looks, effects** — catalogue: 57 filters, 47 effects, 28 transitions, 25 audio, 0 generators (`catalogue.list`)

| Feature (API) | Status | How it was used |
|---|---|---|
| Filters (looks) | OK | `concat.adjust` (temperature 6100 K, contrast +12, saturation +10, exposure +0.1, shadows +8 = colour grade), `concat.teal-orange`, `concat.moody`, `concat.golden-hour` |
| Effects | OK | `concat.vignette`, `concat.film-grain`, `concat.curves`, `concat.chromatic-aberration`, `concat.halation`, `concat.white-balance`, `concat.glow` |
| `setEffectKey` (effect keyframes) | OK | vignette strength 0.15→0.5 across act 1 |
| Adjustment layers `addLayerClip` | OK | `concat.flash` on the wave hit (15.2 s), `concat.light-leak` on the relight (21 s) |
| Blend mode + opacity (`updateClip blend/opacity`) | OK | light-leak layer: screen, 0.7 |
| Other 53 filters / 38 effects | N/A | same `videoEffects` path as the ones used; one representative look per act |
| 3D LUT file (.cube) import | N/A | not in Concat's API/docs at cc645b7; looks are preset filters + adjust/curves/colour-wheels |
| `concat.chroma-key`, `concat.luma-key`, `concat.remove-black` | N/A | no green-screen/overlay footage |
| AI cutout (`setClipCutout`, `addCutoutStroke`) | N/A | no person/subject to cut out |
| AI enhance (`replaceClipMedia enhanced`, `setClipEnhanced`) | N/A | source is a clean 1080p render |

**Transitions**

| Feature (API) | Status | How it was used |
|---|---|---|
| `addTransitionClip` | OK | `concat.whip-pan` (0.5 s) into the storm, `concat.light-leak-transition` (0.6 s) into the relight |
| `transitionIn` patch | N/A | transition clips used instead |

**Text, titles, stickers**

| Feature (API) | Status | How it was used |
|---|---|---|
| `addTextClip` | OK | "A CODEREEL × CONCAT EDIT" on the held end frame |
| `styleTextRange` | OK | "CONCAT" amber, weight 900 |
| `updateClip motion` (entrance/exit) | OK | title rise in / fade out; sticker zoom-in |
| `addShapeClip` | OK | amber underline (shape `line`) |
| `addFont`/`removeFont`, `clearTextStyles`, `shapes.list` | N/A | built-in font used |

**Captions / Whisper**

| Feature (API) | Status | How it was used |
|---|---|---|
| `models.list`, `models.download` | OK | whisper `base.en` downloaded by Concat |
| `captions.transcribe` (Concat whisper.cpp) | OK | 6 clips heard, word times (16:9) |
| `captions.place` + `captions.styles` | OK | 16:9 `concat.karaoke` large; 9:16 `concat.pop` medium, 12 chars/line, from faster-whisper words with keywords |
| `placeCaptions` edit op (custom look cues) | OK earlier (proof demo, BUILD-LOG step 3); here `captions.place` (the word-timed path) |
| `captions.list` | OK | |
| `captions.edit` | OK | `setKeyword` on "lantern"; `replace` "Windows"→"windows" (whisper casing) |
| `captions.import` (SRT) | N/A | captions come from Whisper words, no SRT needed |
| `speech.speak` (Concat TTS) | N/A on this box | `models.list` returns `"speech": []` in this build — no speech model offered; narration made with Kokoro via lemo's tts.py instead |

**Audio**

| Feature (API) | Status | How it was used |
|---|---|---|
| Ducking | OK | film sound 1.2 → 0.38 under every line, 0.25 s ramps (`setClipKey volume`) |
| Fades | OK | film fade-in 1.0 s, fade-out 2.5 s; each line 0.04/0.12 s |
| Audio filters on clips | OK | `concat.enhance-voice`, `concat.loudness` on every line, `concat.plate` reverb on the last line |
| Sound layer (`addLayerClip sound:true`) | OK | `concat.hall` tail over the ending |
| `setClipVoice` (voice isolation) | N/A | film sound has no voice to isolate |
| Other 21 audio presets | N/A | same `filters` path |

**Project / export**

| Feature (API) | Status | How it was used |
|---|---|---|
| `project.create/setVideo/save/get/close`, `media.import`, `media.probe`, `batch` | OK | |
| `preview.frame`, `project.cover` | OK | `tests/out/fullflow/full_flow_*_frame21.png`, `*_cover.png` |
| `export.run` h264 16:9 + 9:16 | OK | outputs above |
| timelines (`addTimeline` etc.), templates (`template.*`), `media.filmstrip`, `media.peaks`, `clips.bounds`, undo/redo | N/A | one timeline per aspect; UI helpers |

Caller-side errors met while writing the script (fixed, not Concat bugs): `media.probe` takes `path` = the file;
`clips.freeze`/`captions.*` take `clipId` (camelCase).

## 3. Not done / limits (honest)
- Upstream test `captions_are_one_lane_one_edit_and_one_look` fails at cc645b7 (to report upstream; not fixed locally).
- Window app built at `opt-level=0` (memory); works, slower UI.
- Concat TTS unavailable in this build (no speech models listed).
- Concat export peaks +0.3 dBFS; master stage needed before publishing.
