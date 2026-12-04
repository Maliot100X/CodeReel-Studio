# CodeReel Studio — Architecture

One command turns a topic, story, pasted transcript or URL into a finished, captioned, voiced, platform-ready
short video, made **in code** by four open-source animation kits, edited by **Concat**, and checked by a QA gate.
Free tools only. No GPU required (CPU + SwiftShader GL + Cycles CPU).

## 1. Components

| Component | Role | Location (box) | Official entry point used |
|---|---|---|---|
| **Story Director** (teammate 1) | Topic/URL/transcript → hook, 60 s voiceover, shot list, style plan | `codereel/story.py` | Gemini text (if `GEMINI_API_KEY`) → offline template fallback |
| **mg-styles-15** (mode 1) | Motion-design scenes, `window.renderAt(t)` pages | `kits/mg-styles-15` | `node harness/render.mjs <demo>` |
| **ClaudeAnimationBase** (mode 2) | Hand-painted Clawd character acting (p5.brush) | `kits/ClaudeAnimationBase` | `node render.mjs --frames --soft-gl` + `--encode` |
| **lemo-opuscar** (mode 3) | 99 film styles; code-made pages + Kokoro + mux | `kits/lemo-opuscar` | `node core/render/video.mjs <demo> --size WxH` |
| **stickman-video-director** (mode 4) | B-engine stickman explainer (Code Engine) | `kits/stickman-video-director` | `node scripts/autopilot.mjs init/validate/preview/approve/render` |
| **Mix-all** (mode 5) | Picks best kit + style per scene (rules + rotation in `story.py`) | `codereel/story.py` + `cli.py` | each kit's own entry point, per scene |
| **Voice** | Narration | `codereel/voice.py` | Kokoro (`lemo core/tts/tts.py`), edge-tts, Gemini TTS, ElevenLabs/OpenAI if keys |
| **Captions** | Word timings, SRT, burned captions | `codereel/align.py` | faster-whisper (`WHISPER_MODEL=base.en`, `WHISPER_COMPUTE_TYPE=int8`) |
| **Music bed** | Mood-matched underscore | `codereel/music.py` | numpy synth (code-made, royalty-free) |
| **Concat** (editor) | Stage 8: timeline assembly, reframing per platform, transitions, caption overlay, music ducking, export | `vendor/Concat` (pinned source build, BtbN FFmpeg 8.1 + ONNX Runtime 1.28 as in Concat CI) | `concat-cli api` (JSON-RPC lines over stdin) — **VERIFIED**, see docs/CONCAT.md |
| **ffmpeg fallback editor** | Same edit if Concat is unavailable | `codereel/edit.py` (`ffmpeg_edit`) | ffmpeg filtergraph |
| **Render QA** (teammate 2) | Pass/fail gate | `codereel/qa.py` | ffprobe, ebur128, blackdetect, Whisper re-transcribe |

## 2. Data flow

```
 topic | story | transcript | URL
          │
   [1] STORY (Story Director) ── story.json + STORY.md (hook, transcript, shots[t0,t1], style plan, kit per shot)
          │
   [2] VOICE (TTS per line) ──── voice/line_XX.wav → narration.wav (+ real durations)
          │
   [3] TIMING ───────────────── shot durations re-fit to real speech (timing.json)
          │
   [4] RENDER (mode 1–5) ────── scenes/scene_XX.mp4 (picture only, master size, 30 fps) via each kit's official renderer
          │
   [5] SUBTITLES ────────────── faster-whisper words.json → captions.srt (+ caption chunks for burn-in)
          │
   [6] MUSIC ────────────────── music.wav (mood/bpm from style plan)
          │
   [7] CONCAT EDIT (per platform) concat project: size → scene clips → transitions → narration → music w/ duck keys
          │                        → caption text clips → export.mp4      (fallback: ffmpeg same recipe)
   [8] MASTER ───────────────── two-pass loudnorm −14 LUFS / −1 dBTP → final_<platform>.mp4 + .srt
          │
   [9] RENDER QA ────────────── qa_report.json/.md  PASS/FAIL (duration, res, fps, streams, LUFS, caption↔speech, black frames)
```

## 3. Directory layout

```
CodeReel-Studio/
  bin/codereel             # CLI launcher (bash → .venv python -m codereel)
  codereel/                # pipeline: cli config util story voice timing align music edit edit_concat master qa
    kits/                  # base mg cab lemo stickman adapters (write jobs/<job>/work/<kit>/ + commands.sh)
  integrations/<tool>/     # exact setup per tool: install.sh, local-changes.patch, SETUP-LOG.md, scripts/, EXAMPLES.md
  setup.sh                 # one-click install; --check verifies all 5 tools
  skills/                  # codereel-studio, story-director, render-qa (+PROFILE.md), getting-started
  grok-bot/                # bot instructions + related bot workflows
  docs/                    # ARCHITECTURE WORKFLOWS BUILD-LOG MANUAL-SETUP GROK-BOT-TEMPLATE CONCAT* tools/ qa/ seo/ credits/
  examples/                # dry-run plans for modes 1–5
  tests/                   # Concat integration + demo/brand/inventory scripts
  assets/                  # brand, section headers, gallery posters (stills only)
  vendor/concat-env.sh     # env for building/running Concat (Concat itself → vendor/Concat, git-ignored)
  kits/  jobs/  .venv/     # created locally, git-ignored
```

## 4. CLI contract

```
codereel story  --topic "…" | --story-file F [--verbatim] | --transcript-file F | --url URL  [--mode 1-5] [--style S] [--seconds N] --job NAME
codereel plan   …same inputs… --platform tiktok,youtube|all   # dry run: story + scenes/commands.sh + plan.json
codereel make   …same inputs… [--voice kokoro|edge|gemini|elevenlabs|openai] [--voice-id ID] [--editor concat|ffmpeg] [--dry-run]
codereel reedit --video existing.mp4 --story-file lines.txt --platform …   # voice + Whisper + Concat + master + QA on an existing film
codereel qa     --file X.mp4 --platform P [--out DIR]
codereel doctor | codereel styles
```
Every stage writes `stage.<name>.done.json`, so runs resume.

## 5. Per-kit adapter interface (`codereel/kits/base.py`)

```python
class KitAdapter:
    name: str                      # "mg" | "cab" | "lemo" | "stickman"
    styles: list[str]              # styles this adapter can render
    def doctor(self) -> dict       # checks kit install + renderer prerequisites
    def render_scene(self, job, scene: dict, size: (w,h), fps: int, out_mp4: Path) -> dict
        # scene = {id, dur, on_screen, visual, emotion, palette, style, kit_hint}
        # must call the kit's OFFICIAL renderer; returns {"path", "renderer_cmd", "seconds", "frames"}
```
Rules: picture only (audio is mixed by the edit stage), exact `dur`, master size, 30 fps, deterministic.

## 6. Config and API keys

`.env` (copied from `.env.example`, never committed). All optional — free tools are always the fallback:
`GEMINI_API_KEY` (story + Gemini TTS), `ELEVENLABS_API_KEY`, `OPENAI_API_KEY`, `CODEREEL_VOICE`, `CODEREEL_KOKORO_VOICE`,
plus render env: `MG_CHROME`, `MG_GPU_ARGS`, `MG_DEVICE=NONE`, `WHISPER_COMPUTE_TYPE=float32`, `LEMO_IMAGE_BACKEND=local`.
Keys are read from env only, never printed or written to logs/job files.

## 7. Roles and handoffs

| Who | Owns | Hands off |
|---|---|---|
| **CodeReel Studio** (main bot) | Talks to the user, picks mode/platform, runs `codereel make`, delivers | brief → Story Director; final files → user |
| **Story Director** | Stage 1: research/analysis, hook, transcript, shot list, style plan (`story.json`, `STORY.md`) | approved `story.json` → main bot (render) |
| **Render QA** | Stage 9: QA gate, re-render requests | `qa_report.md` PASS → main bot; FAIL → named stage to redo |

Details: `docs/WORKFLOWS.md`.

## 8. Ordered build plan (original plan; actual status in docs/BUILD-LOG.md — steps 9–12 and 16–17 were replaced by dry runs because no new videos were to be made)

| # | Step | Verify gate |
|---|---|---|
| 0 | Architecture doc (this file) | file exists, reviewed |
| 1 | Concat: clone, deps, Rust 1.95, ONNX Runtime, build `concat-cli` | `concat-cli --version`; `api '{"method":"version"}'` returns JSON |
| 2 | Concat tests | `cargo test` on engine crates; results logged (pass/fail counts) |
| 3 | Concat programmatic edit proof | jsonl: create → import → add clip → title → export; ffprobe the mp4 |
| 4 | Concat desktop app build (`concat --mcp`) | binary exists + MCP `initialize` answers (or honest failure) |
| 5 | Package skeleton + `doctor` | `codereel doctor` lists every component state |
| 6 | Story stage | `story.json` validates (hook, ≥5 shots, timings sum to target) for topic, transcript and URL inputs |
| 7 | Voice stage (Kokoro default, edge, Gemini) | wav exists, duration > 0, Whisper reads it back |
| 8 | Subtitles stage | words.json + SRT; cue count > 0; WER check vs script |
| 9 | Kit adapter mode 4 stickman | 8–10 s scene renders via autopilot; ffprobe |
| 10 | Kit adapter mode 1 mg | scene via harness/render.mjs; ffprobe |
| 11 | Kit adapter mode 3 lemo | scene via core/render/video.mjs; ffprobe |
| 12 | Kit adapter mode 2 CAB | scene via render.mjs frames+encode; ffprobe |
| 13 | Music + Concat edit stage + ffmpeg fallback | export has v+a streams, captions visible in stills |
| 14 | Master + platform crops | 1080×1920, 1920×1080, 1080×1080, 1080×1350; −14 ±1 LUFS |
| 15 | Render QA | report PASS on good file, FAIL on a broken one |
| 16 | Smoke tests modes 1–5 (8–10 s, one platform) + crop test | all QA PASS |
| 17 | Full 60 s Mode 5 Mix-all, all features | QA PASS; saved in `examples/` |
| 18 | setup.sh (idempotent) + self-check | rerun prints honest checklist |
| 19 | Skills (main, mode-1..5) then teammate skills (story-director, render-qa), WORKFLOWS.md | files exist; commands in them run |
| 20 | README draft, CREDITS.md, LICENSE notes | upstream authors + licenses verified from repos |

## 9. Kit isolation rule (hard rule)

Nothing inside `kits/` is modified, overwritten or reconfigured. Adapters live only in
`/workspace/codereel-studio`. Each job gets its own work root under `jobs/<job>/work/<kit>/` that **symlinks** the kit's
read-only files (harness, core, node_modules, fonts, assets) and holds only the job's own scene page. The kit's own
renderer is then run against that job root. Install-time exceptions are the documented patches in `integrations/<kit>/local-changes.patch` (docs/KIT-LOCAL-CHANGES.md), applied once by setup.sh.

## 10. Phases (master plan)

The build plan in §8 is Phase 2 of the master plan in `docs/REPO-IMPORT-PLAN.md`:
1 (A) five tools verified — done · 2 (B) end-to-end pipeline · 3 (C) Story Director + Render QA ·
4 (D) brand images from real frames · 5 (E) repo content + push · 6 (F) README · 7 (G) one-click Grok Bot template.

## 11. Concat status

Concat 0.2.13 (commit cc645b7) is built from source with the toolchain and libraries its own CI uses:
`concat-cli` (JSON-RPC: `api`, `serve`) and the desktop app `concat` (window + `--mcp`). CodeReel's stage 8 uses
`concat-cli api` through `codereel/edit_concat.py`. Proof edit: `renders/concat_demo.mp4`. Checklist: `docs/CONCAT-DONE.md`.
Integration check: `tests/concat_check.sh`.
