# Video inventory — every example film made while setting up the kits

All files are the **original** renders, attached unchanged (same bytes, sha256 below) to the GitHub Release
[`v0.1.0`](https://github.com/Maliot100X/CodeReel-Studio/releases/tag/v0.1.0). No video was re-encoded or made for this repo;
the posters in `assets/gallery/` are single still frames. Machine-readable: [`video-inventory.json`](video-inventory.json).

**46 films, 1637 MB.** `qa-fixed` = the same film after a loudness-only fix; `render-master` = the renderer's high-bitrate output before the kit's final mux.

## Concat

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [concat__full-flow__16x9.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__16x9.mp4) | full feature edit | mg15 'Keep a Light On' through Concat's full feature set: cuts, L-cut, speed ramp, freeze, grade, 7 effects, layers, transitions, Whisper karaoke captions, ducking — 16:9 | 1920×1080 | 31.6 s | 37.3 | yes | `d53b4064de45` |
| [concat__full-flow__9x16.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__9x16.mp4) | full feature edit | same edit, 9:16 on a blurred copy of itself, Pop captions from faster-whisper words | 1080×1920 | 31.6 s | 21.3 | yes | `ac0e6e3e9266` |
| [concat__three-kit-demo__16x9.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__16x9.mp4) | multi-kit proof edit | mg bauhaus + CAB Clawd + lemo halftone-dossier cut together in Concat with whip-pan / light-leak, captions and a ducked music bed — 16:9 | 1920×1080 | 15.5 s | 15.6 | yes | `e14563755756` |
| [concat__three-kit-demo__9x16.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__9x16.mp4) | multi-kit proof edit | same, reframed to 9:16 | 1080×1920 | 15.5 s | 11.5 | yes | `93f5979853e0` |

## Mix-all

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [mix__combo-example.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example.mp4) | combo | first combo test using several kits | 1920×1080 | 20.0 s | 5.4 | yes | `3c959d001938` |
| [mix__combo-example__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example__qa-fixed.mp4) | combo | combo test after the QA loudness fix | 1920×1080 | 20.1 s | 5.5 | yes | `263260c1f72c` |

## mg-styles-15

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [mg__16-story-30s__keep-a-light-on.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__16-story-30s__keep-a-light-on.mp4) | story film (16-story-30s) | 'Keep a Light On' — 30 s paper-cut story film made with the mg harness, with its own score | 1920×1080 | 30.0 s | 93.4 | yes | `1f6f968d11a2` |
| [mg__09-bauhaus__10s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__09-bauhaus__10s.mp4) | 09-bauhaus | Bauhaus style rendered on CPU (Chrome + SwiftShader) | 960×540 | 10.2 s | 3.7 | yes | `aaf53ef93383` |
| [mg__04-3d-render__cpu-240f.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__04-3d-render__cpu-240f.mp4) | 04-3d-render | the 3D style's 240 frames rendered by Blender Cycles on CPU | 960×540 | 10.0 s | 3.8 | no | `06f77579474a` |

## ClaudeAnimationBase

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [cab__clawd-fallen-star__11s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s.mp4) | Clawd · 'The fallen star' | the kit's full 11 s demo rendered frame by frame on CPU (--soft-gl) | 1920×1080 | 11.0 s | 13.0 | no | `e03ee90b4a64` |
| [cab__clawd-fallen-star__11s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s__qa-fixed.mp4) | Clawd · 'The fallen star' | same film after the QA loudness fix | 1920×1080 | 11.0 s | 14.6 | no | `b687dd5dcf01` |
| [cab__clawd-demo__6s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s.mp4) | Clawd | first 6 s of the demo | 1920×1080 | 6.0 s | 7.5 | no | `d11d91de2551` |
| [cab__clawd-demo__6s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s__qa-fixed.mp4) | Clawd | 6 s cut after the QA loudness fix | 1920×1080 | 6.0 s | 8.3 | no | `3303218fe56b` |
| [cab__render-smoke-test.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__render-smoke-test.mp4) | Clawd | 0.3 s first render smoke test | 1920×1080 | 0.29 s | 0.1 | no | `8fef90c8b329` |

## lemo-opuscar

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [lemo__halftone-dossier__8s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__halftone-dossier__8s.mp4) | halftone-dossier | 8 s of the halftone-dossier style | 1920×1080 | 8.0 s | 11.9 | yes | `dc6443a1ddd3` |
| [lemo__halftone-dossier__8s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__halftone-dossier__8s__qa-fixed.mp4) | halftone-dossier | after the QA loudness fix | 1920×1080 | 8.0 s | 12.2 | yes | `dee3cd7777a0` |
| [lemo__comic-history.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history.mp4) | comic-history | the comic-history style film rebuilt on this machine (local SD-Turbo art) | 1920×1080 | 51.0 s | 43.6 | yes | `08025bd7030e` |
| [lemo__comic-history__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history__qa-fixed.mp4) | comic-history | after the QA loudness fix | 1920×1080 | 51.0 s | 50.0 | yes | `e049332f19b5` |
| [lemo__comic-history__render-master.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history__render-master.mp4) | comic-history | the renderer's high-bitrate master | 1920×1080 | 51.0 s | 113.1 | no | `3a017dcb49b2` |
| [lemo__manga-panels.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels.mp4) | manga-panels | the manga-panels style film rebuilt on this machine | 1920×1080 | 48.0 s | 114.8 | yes | `35f2c1403843` |
| [lemo__manga-panels__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels__qa-fixed.mp4) | manga-panels | after the QA loudness fix | 1920×1080 | 48.0 s | 142.9 | yes | `5a1004f76157` |
| [lemo__manga-panels__render-master.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels__render-master.mp4) | manga-panels | the renderer's high-bitrate master | 1920×1080 | 48.0 s | 209.7 | no | `702e67f50487` |
| [lemo__newsreel.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel.mp4) | newsreel | the newsreel style film rebuilt on this machine (archival footage) | 1920×1080 | 54.58 s | 257.9 | yes | `1b352543361d` |
| [lemo__newsreel__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__qa-fixed.mp4) | newsreel | after the QA loudness fix | 1920×1080 | 54.58 s | 274.9 | yes | `95c15d22bcb1` |
| [lemo__newsreel__small.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__small.mp4) | newsreel | 720p small version | 1280×720 | 54.58 s | 10.8 | yes | `e6d43a197121` |
| [lemo__newsreel__small__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__small__qa-fixed.mp4) | newsreel | 720p small version after the QA loudness fix | 1280×720 | 54.58 s | 24.0 | yes | `690fbcf835c5` |
| [lemo__newsreel__render-master.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__render-master.mp4) | newsreel | the renderer's master | 1920×1080 | 54.58 s | 64.9 | no | `3ceef2752d33` |
| [lemo__text-flash-cuts.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts.mp4) | text-flash-cuts | the text-flash-cuts style film rebuilt on this machine | 1920×1080 | 46.2 s | 13.4 | yes | `04a6d54d1bcd` |
| [lemo__text-flash-cuts__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts__qa-fixed.mp4) | text-flash-cuts | after the QA loudness fix | 1920×1080 | 46.2 s | 16.8 | yes | `9e4966d78fcc` |
| [lemo__text-flash-cuts__render-master.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts__render-master.mp4) | text-flash-cuts | the renderer's master | 1920×1080 | 46.2 s | 21.5 | no | `d46a45497ad4` |

## stickman-video-director

| File (Release asset) | Style | What it is | Size | Length | MB | Audio | sha256 (12) |
|---|---|---|---|---|---|---|---|
| [stickman__B1__full-15s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s.mp4) | B1 minimal hand-drawn | 15 s B1 film through init → validate → preview → approve → render, with narration and captions | 1280×720 | 15.3 s | 1.3 | yes | `1b13521e77c4` |
| [stickman__B1__full-15s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s__qa-fixed.mp4) | B1 | after the QA loudness fix | 1280×720 | 15.44 s | 1.3 | yes | `2d07f00cc133` |
| [stickman__B1__full-15s-v2.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s-v2.mp4) | B1 | second pass of the 15 s film | 1280×720 | 15.03 s | 1.4 | yes | `37add9d0b702` |
| [stickman__B1__full-15s-v2__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s-v2__qa-fixed.mp4) | B1 | v2 after the QA loudness fix | 1280×720 | 15.14 s | 1.4 | yes | `4847920d3289` |
| [stickman__B1__v2-project-film.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__v2-project-film.mp4) | B1 | the v2 project's own film output | 1280×720 | 15.03 s | 1.4 | yes | `9a366c2a5307` |
| [stickman__B1__test-11s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__test-11s.mp4) | B1 | first 11 s test project | 1280×720 | 11.0 s | 0.6 | yes | `cd7bf493f575` |
| [stickman__B1__test-11s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__test-11s__qa-fixed.mp4) | B1 | test after the QA loudness fix | 1280×720 | 11.14 s | 0.6 | yes | `d56818feee86` |
| [stickman__B2__preview.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B2__preview.mp4) | B2 colorful | B2 style preview | 1280×720 | 3.23 s | 0.1 | yes | `112a2dadf8ce` |
| [stickman__B2__local-image-preview.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B2__local-image-preview.mp4) | B2 colorful | B2 preview with locally generated (SD-Turbo) art | 1280×720 | 3.0 s | 0.2 | yes | `de15073cb680` |
| [stickman__B3__preview.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B3__preview.mp4) | B3 TV | B3 style preview | 1280×720 | 2.57 s | 0.1 | yes | `7a6c0fd09d91` |
| [stickman__B4__preview.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B4__preview.mp4) | B4 | B4 style preview (opening hook + caption) | 1280×720 | 2.5 s | 0.1 | yes | `7a2f75da3ab7` |
| [stickman__B5__character-explainer.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B5__character-explainer.mp4) | B5 character explainer | B5 candidate | 1920×1080 | 3.0 s | 0.6 | yes | `6e0465bee348` |
| [stickman__B6__dynamic-meme.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B6__dynamic-meme.mp4) | B6 dynamic meme | B6 proof preview | 1280×720 | 4.0 s | 1.9 | yes | `a61ecd9f6b15` |
| [stickman__B7__fast-forward.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B7__fast-forward.mp4) | B7 | B7 test built from the style's references | 1280×720 | 4.0 s | 0.1 | yes | `a0ffb27dcee8` |
| [stickman__B8__midas-4s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B8__midas-4s.mp4) | B8 | B8 'Midas' 4 s | 1280×720 | 4.0 s | 2.5 | yes | `81f325dbf39e` |
| [stickman__B9__whiteboard.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B9__whiteboard.mp4) | B9 whiteboard | B9 whiteboard test | 1280×720 | 4.0 s | 0.1 | yes | `5add971e2bf6` |

## Not included, and why

- Byte-identical copies (same sha256) found in several folders were published once.
- lemo-opuscar `raw/` source footage: third-party archival inputs, not our films.
- stickman `cache/` fragments and shot-reference clips: intermediate files.
- Videos that ship **with** the upstream repos (mg `videos/`, stickman `assets/readme`, lemo release films): see the upstream repos.
- Reference copies of upstream style samples used while testing stickman styles.

## Third-party material inside the films

- lemo-opuscar films: style and demo by Lemomo (LemoLab), CC BY 4.0 for the project's contributions; footage, music, maps and photos keep their own licences — per-film lists in [credits/](credits/) (`lemo-*.CREDITS.txt`).
- stickman B1 full films: music "Easy Lemon" Kevin MacLeod (incompetech.com), CC BY 4.0, plus CC0 sound effects — [credits/stickman-full-project.audio-CREDITS.md](credits/stickman-full-project.audio-CREDITS.md), [credits/stickman-v2.audio-CREDITS.md](credits/stickman-v2.audio-CREDITS.md).
- ClaudeAnimationBase films show Clawd, an Anthropic character/mark (see THIRD-PARTY-NOTICES.md).
- Narration made on this machine used free TTS: Kokoro-82M (Apache-2.0) and, in some tests, edge-tts.
