# CodeReel Studio — Workflows

How the main bot (**CodeReel Studio**) and its two teammates (**Story Director**, **Render QA**) turn one request into
platform-ready videos with the four code-animation kits and **Concat**. Status of each stage is in `docs/BUILD-LOG.md`.
Wired and verified: story (Gemini + offline), voice (Kokoro, edge), timing, Whisper subtitles, all five kit adapters as
**dry runs** (exact commands in `examples/dry-run-mode1..5/`), Concat edit pass (full feature test), master, QA gate.
Not executed end to end here: `codereel make` / `reedit` with new renders (the owner asked for no new videos).

## The pipeline, stage by stage

| # | Stage | Owner | Tool | Input → Output |
|---|---|---|---|---|
| 1 | Brief | CodeReel Studio | chat | user request → `brief.json` (topic/story/transcript/URL, mode 1–5, platform(s), length, voice) |
| 2 | Story | **Story Director** | Gemini text if `GEMINI_API_KEY`, else offline template | brief → `story.json` + `STORY.md` (hook, 60 s transcript, shot list with timings, style plan, kit per shot) |
| 3 | Voice | CodeReel Studio | Kokoro (default, offline: `lemo-opuscar/core/tts/tts.py`), edge-tts, Gemini TTS (`gemini-2.5-flash-preview-tts`, voice Kore), ElevenLabs/OpenAI with user keys | transcript lines → `voice/line_XX.wav`, `narration.wav` |
| 4 | Timing | CodeReel Studio | python | real line durations → `timing.json` (each shot = its line + breath) |
| 5 | Scene renders | CodeReel Studio | **the kit chosen by the mode** (table below), each through its own official renderer | shot → `scenes/scene_XX.mp4` (picture only, master frame, 30 fps) |
| 6 | Subtitles | CodeReel Studio | faster-whisper word timestamps, `WHISPER_COMPUTE_TYPE=int8` (float32 for lemo's asr_check) | `narration.wav` → `words.json`, `captions.srt`, caption cues (2–4 words) |
| 7 | Music bed | CodeReel Studio | code-made bed (or a kit's own soundtrack) | style plan → `music.wav` |
| 8 | **Edit pass** | CodeReel Studio | **Concat** via `concat-cli api` (`codereel/edit_concat.py`); fallback ffmpeg | scenes + narration + music + cues → one Concat project **per platform** → `edit_<platform>.mp4` |
| 9 | Master | CodeReel Studio | ffmpeg two-pass `loudnorm` (same method as lemo's `core/render/mux.sh`) | → `final_<platform>.mp4` at −14 LUFS, ≤ −1 dBTP, + `.srt` |
| 10 | QA gate | **Render QA** | ffprobe, ebur128, blackdetect, Whisper re-read | → `qa_report.md` PASS/FAIL; FAIL names the stage to redo |
| 11 | Delivery | CodeReel Studio | chat | final files + report to the user |

## Stage 5: which kit, and its official process

CodeReel never edits a kit. Each job gets `jobs/<job>/work/<kit>/`, which symlinks the kit's read-only parts and adds only
the job's own scene file; then the kit's own renderer runs on it.

| Mode | Kit | What CodeReel writes (job folder only) | Official command it runs | Notes from the kit's verified install |
|---|---|---|---|---|
| 1 | **mg-styles-15** | a demo page with `window.DEMO` + `window.renderAt(t)` (pattern of `demos/16-story-30s`) using the kit's fonts | `node --preserve-symlinks --preserve-symlinks-main harness/render.mjs demos/<style> --w 1920 --h 1080 --fps 30 --from t0 --to t1 --noaudio --out scene.mp4` (in the job work root) | `MG_CHROME=/usr/bin/google-chrome`, `MG_GPU_ARGS='--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox'`; 3D style via Blender `MG_DEVICE=NONE` (slow on CPU) |
| 2 | **ClaudeAnimationBase** | `src/scenes/<job>.js` with `shots([...])` acting Clawd (`feel`, `emotions`, `brushWipe`), `config.js` duration | `node render.mjs --frames --workers=4 --soft-gl --fps=12` then `node render.mjs --encode --fps=12 --out=scene.mp4` | canvas fixed 1920×1080 (vertical cuts are reframed in Concat); ~20 s/frame/worker on CPU, so CAB scenes are kept short or rendered at 12 fps "on twos" |
| 3 | **lemo-opuscar** (99 styles) | a style page following `styles/<slug>/STYLE.md` + `DIRECTOR.md`, `TREATMENT.md` | `RENDER_SLOTS=1 node core/render/video.mjs styles/<slug>/demo --size WxH --fps 30 --workers 3 --out scene.mp4`; checks `core/render/readcheck.mjs`, `core/tts/asr_check.py` | image-gen styles use `LEMO_IMAGE_BACKEND=local` (SD-Turbo, `integrations/local-image-gen`) |
| 4 | **stickman-video-director** (Code Engine B) | a B-style project (`autopilot.mjs init`), art via `local-image-adapter.mjs`, narration + aligned captions | `autopilot.mjs validate → preview → approve → render` | the kit's `approve` gate needs the **user's own** approval words (written commented-out as NEEDS USER); Google Flow A-styles need a browser |
| 5 | **Mix-all** | per shot: the kit that fits (characters → CAB, kinetic type/data → mg, documentary/period/print → lemo, explainer → stickman) | each shot through its own kit's command above | all scene clips meet again in the Concat timeline |

## Stage 8 in detail: the Concat edit pass

Concat runs **after** stages 5–7 have produced every scene clip, `narration.wav`, `music.wav` and the caption cues, and
**before** mastering (9) and QA (10). One Concat project per platform frame:

| Platform | Concat timeline (`project.setVideo`) |
|---|---|
| TikTok, YouTube Shorts, Instagram Reels, Facebook Reels | 1080×1920 |
| YouTube | 1920×1080 |
| Instagram/Facebook feed square | 1080×1080 |
| Instagram/Facebook feed portrait | 1080×1350 |

Calls (see `docs/CONCAT.md` for the exact JSON): `project.create` → `project.setVideo` → `media.import` →
`addClipsInSequence` → `trimClip` (exact shot lengths) → `frameClip fill` + `muted` (reframes any kit's 16:9 or 9:16
picture to the platform frame) → `addTransitionClip` at every cut (transition chosen from the style plan, e.g.
`concat.whip-pan`, `concat.light-leak-transition`, `concat.dissolve`) → narration lane → music lane →
`setClipKey volume` ducking keys from Whisper's speech spans → `placeCaptions` with the platform's caption look →
`project.save` → `export.run` → `export.done`. The saved Concat project stays in `jobs/<job>/edit/<platform>/` so the
user can open and tweak it in the Concat desktop app.

Verified: `renders/concat_demo.mp4` (16:9) and `renders/concat_demo_9x16.mp4` (9:16), built from the mg, CAB and lemo
renders with two transitions, 10 captions, narration and a ducked music bed (−8.7 dB under speech).

## Hand-offs between the three bots

```
User ──brief──▶ CodeReel Studio ──brief.json──▶ Story Director
                      ▲                               │ story.json + STORY.md (hook, transcript, shots, style plan)
                      │◀──────────────────────────────┘
                      │ stages 3–9 (voice, kits, subtitles, Concat, master)
                      ├──final_<platform>.mp4 + job folder──▶ Render QA
                      │◀── qa_report.md: PASS → deliver │ FAIL → stage to redo (max 2 retries, then report honestly)
User ◀──videos + .srt + QA summary── CodeReel Studio
```

- **Story Director** never renders. Its output must have: a hook in the first 3 s, a full transcript sized to the target
  length (~150 words/min), one shot per line with kit + style + on-screen words + visual + emotion, and a reason for each kit choice.
- **Render QA** never edits creative content. It checks duration (±0.5 s), frame size per platform, 30 fps, one video +
  one audio stream, −14 ±1 LUFS and ≤ −1 dBTP, caption↔speech match (Whisper re-read, WER), black/frozen frames, and
  that every shot came from its kit's official renderer (render log present).

## Setup per tool

Exact install, local patches, helper scripts and the command behind every example film: `integrations/<tool>/`
(index: `integrations/README.md`). One-click: `./setup.sh`; verify: `./setup.sh --check`; by hand: `docs/MANUAL-SETUP.md`.
