<p align="center"><img src="assets/brand/hero-1600x600.png" alt="CodeReel Studio — open-source one-click storytelling video generator" width="100%"></p>

<p align="center">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-8B5CF6?style=flat-square" alt="MIT"></a>
<img src="https://img.shields.io/badge/GPU-not%20needed-22D3EE?style=flat-square" alt="No GPU">
<img src="https://img.shields.io/badge/kits-4%20code%20animation-8B5CF6?style=flat-square" alt="4 kits">
<img src="https://img.shields.io/badge/editor-Concat-22D3EE?style=flat-square" alt="Concat">
<img src="https://img.shields.io/badge/TTS-free-8B5CF6?style=flat-square" alt="Free TTS">
<img src="https://img.shields.io/badge/Grok%20Bot-ready-22D3EE?style=flat-square" alt="Grok Bot">
<a href="https://github.com/Maliot100X/CodeReel-Studio/releases/tag/v0.1.0"><img src="https://img.shields.io/badge/demo%20films-46-8B5CF6?style=flat-square" alt="46 demo films"></a>
<a href="https://x.com/CLAWRENAi"><img src="https://img.shields.io/badge/X-@CLAWRENAi-000000?style=flat-square&logo=x" alt="X"></a>
</p>

# CodeReel Studio

**CodeReel Studio** is an open-source, one-click **storytelling video generator** for **Grok Bot** and other **AI agents**.
Give it a topic, a story, a transcript or a URL. An **LLM** writes a **1-minute script**; **agent skills** then make the
film **in code** — motion graphics, hand-painted Clawd character animation, 99 film styles from a **Claude Code** skill,
stickman explainers, or **Mix-all** — with **free TTS**, **Whisper subtitles** and a **CapCut-style** edit in
[Concat](https://github.com/jub0t/Concat) (with an **FFmpeg** fallback). It exports faceless **TikTok**, **YouTube Shorts**,
**Instagram Reels**, **Facebook** and **YouTube** cuts, mastered to −14 LUFS and checked by a **Render QA** gate.
No GPU. No video model. Local-first **automation**.

## Demo: CodeReel Studio promo (made with CodeReel Studio)

https://github.com/user-attachments/assets/9aa3bc6d-a3b3-49fe-8073-e35d1f6099f5

<p align="center">
<a href="https://github.com/Maliot100X/CodeReel-Studio/raw/main/assets/demo/codereel-promo-tiktok.mp4"><img src="assets/demo/codereel-promo-strip.jpg" alt="CodeReel Studio promo: ClaudeAnimationBase, mg-styles-15, lemo-opuscar and stickman scenes" width="100%"></a>
</p>

A 40-second 9:16 TikTok (1080×1920, 30 fps) made by this project. One story, one narrator voice (free Kokoro), and four scenes, each rendered natively by its own kit and handed off to the next:
**ClaudeAnimationBase** (Clawd gets the topic) → **mg-styles-15** (Bauhaus kinetic type) → **lemo-opuscar** (assembly-line film) → **stickman-video-director** (the Grok Bot flow, with a real screenshot of this repo).
**[▶ Watch / download the MP4](https://github.com/Maliot100X/CodeReel-Studio/raw/main/assets/demo/codereel-promo-tiktok.mp4)**

> ⭐ If this saves you a day of editing, **star the repo** — and star the five projects it is built on ([CREDITS.md](CREDITS.md)).

**Contents:** [Promo demo](#demo-codereel-studio-promo-made-with-codereel-studio) · [Demo gallery](#demo-gallery) · [What it does](#what-it-does) · [Five modes](#five-modes) · [How it works](#how-it-works) ·
[One-click setup](#one-click-setup) · [Manual setup](#manual-setup-per-tool) · [Usage](#usage) · [Per-kit guides](#per-kit-guides) ·
[Concat edit pass](#concat-edit-pass) · [Voice, subtitles, crops](#voice-subtitles-and-crops) · [API keys](#api-keys-optional) ·
[Grok Bot template](#grok-bot-template) · [Repo layout](#repo-layout) · [Credits & license](#credits--license)

<img src="assets/sections/demos.png" alt="Demo gallery" width="100%">

## Demo gallery

Every example film made while setting up each kit — **46 films, unchanged**, attached to
[Release v0.1.0](https://github.com/Maliot100X/CodeReel-Studio/releases/tag/v0.1.0). Click a still to download the MP4.
The exact command behind each film is in `integrations/<kit>/EXAMPLES.md`; sizes, hashes and credits in
[docs/VIDEO-INVENTORY.md](docs/VIDEO-INVENTORY.md). `qa-fixed` = same film after a loudness-only fix.

#### Concat edit pass

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__16x9.mp4"><img src="assets/gallery/concat__full-flow__16x9.jpg" width="100%" alt="concat__full-flow__16x9.mp4"></a><br><sub><b>full feature edit</b> · 1920×1080 · 31.6 s<br>mg15 'Keep a Light On' through Concat's full feature set: cuts, L-cut, speed ramp, freeze, grade, 7 effects, layers, transitions, Whisper karaoke captions, ducking — 16:9</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__9x16.mp4"><img src="assets/gallery/concat__full-flow__9x16.jpg" width="100%" alt="concat__full-flow__9x16.mp4"></a><br><sub><b>full feature edit</b> · 1080×1920 · 31.6 s<br>same edit, 9:16 on a blurred copy of itself, Pop captions from faster-whisper words</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__16x9.mp4"><img src="assets/gallery/concat__three-kit-demo__16x9.jpg" width="100%" alt="concat__three-kit-demo__16x9.mp4"></a><br><sub><b>multi-kit proof edit</b> · 1920×1080 · 15.5 s<br>mg bauhaus + CAB Clawd + lemo halftone-dossier cut together in Concat with whip-pan / light-leak, captions and a ducked music bed — 16:9</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__9x16.mp4"><img src="assets/gallery/concat__three-kit-demo__9x16.jpg" width="100%" alt="concat__three-kit-demo__9x16.mp4"></a><br><sub><b>multi-kit proof edit</b> · 1080×1920 · 15.5 s<br>same, reframed to 9:16</sub></td></tr>
</table>

#### mg-styles-15 — motion graphics (mode 1)

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__16-story-30s__keep-a-light-on.mp4"><img src="assets/gallery/mg__16-story-30s__keep-a-light-on.jpg" width="100%" alt="mg__16-story-30s__keep-a-light-on.mp4"></a><br><sub><b>story film (16-story-30s)</b> · 1920×1080 · 30.0 s<br>'Keep a Light On' — 30 s paper-cut story film made with the mg harness, with its own score</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__09-bauhaus__10s.mp4"><img src="assets/gallery/mg__09-bauhaus__10s.jpg" width="100%" alt="mg__09-bauhaus__10s.mp4"></a><br><sub><b>09-bauhaus</b> · 960×540 · 10.2 s<br>Bauhaus style rendered on CPU (Chrome + SwiftShader)</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__04-3d-render__cpu-240f.mp4"><img src="assets/gallery/mg__04-3d-render__cpu-240f.jpg" width="100%" alt="mg__04-3d-render__cpu-240f.mp4"></a><br><sub><b>04-3d-render</b> · 960×540 · 10.0 s<br>the 3D style's 240 frames rendered by Blender Cycles on CPU</sub></td></tr>
</table>

#### ClaudeAnimationBase — Clawd character animation (mode 2)

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s.mp4"><img src="assets/gallery/cab__clawd-fallen-star__11s.jpg" width="100%" alt="cab__clawd-fallen-star__11s.mp4"></a><br><sub><b>Clawd · 'The fallen star'</b> · 1920×1080 · 11.0 s<br>the kit's full 11 s demo rendered frame by frame on CPU (--soft-gl)</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s__qa-fixed.mp4"><img src="assets/gallery/cab__clawd-fallen-star__11s__qa-fixed.jpg" width="100%" alt="cab__clawd-fallen-star__11s__qa-fixed.mp4"></a><br><sub><b>Clawd · 'The fallen star'</b> · 1920×1080 · 11.0 s<br>same film after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s.mp4"><img src="assets/gallery/cab__clawd-demo__6s.jpg" width="100%" alt="cab__clawd-demo__6s.mp4"></a><br><sub><b>Clawd</b> · 1920×1080 · 6.0 s<br>first 6 s of the demo</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s__qa-fixed.mp4"><img src="assets/gallery/cab__clawd-demo__6s__qa-fixed.jpg" width="100%" alt="cab__clawd-demo__6s__qa-fixed.mp4"></a><br><sub><b>Clawd</b> · 1920×1080 · 6.0 s<br>6 s cut after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__render-smoke-test.mp4"><img src="assets/gallery/cab__render-smoke-test.jpg" width="100%" alt="cab__render-smoke-test.mp4"></a><br><sub><b>Clawd</b> · 1920×1080 · 0.29 s<br>0.3 s first render smoke test</sub></td></tr>
</table>

#### lemo-opuscar — 99 film styles (mode 3)

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__halftone-dossier__8s.mp4"><img src="assets/gallery/lemo__halftone-dossier__8s.jpg" width="100%" alt="lemo__halftone-dossier__8s.mp4"></a><br><sub><b>halftone-dossier</b> · 1920×1080 · 8.0 s<br>8 s of the halftone-dossier style</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__halftone-dossier__8s__qa-fixed.mp4"><img src="assets/gallery/lemo__halftone-dossier__8s__qa-fixed.jpg" width="100%" alt="lemo__halftone-dossier__8s__qa-fixed.mp4"></a><br><sub><b>halftone-dossier</b> · 1920×1080 · 8.0 s<br>after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history.mp4"><img src="assets/gallery/lemo__comic-history.jpg" width="100%" alt="lemo__comic-history.mp4"></a><br><sub><b>comic-history</b> · 1920×1080 · 51.0 s<br>the comic-history style film rebuilt on this machine (local SD-Turbo art)</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history__qa-fixed.mp4"><img src="assets/gallery/lemo__comic-history__qa-fixed.jpg" width="100%" alt="lemo__comic-history__qa-fixed.mp4"></a><br><sub><b>comic-history</b> · 1920×1080 · 51.0 s<br>after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__comic-history__render-master.mp4"><img src="assets/gallery/lemo__comic-history__render-master.jpg" width="100%" alt="lemo__comic-history__render-master.mp4"></a><br><sub><b>comic-history</b> · 1920×1080 · 51.0 s<br>the renderer's high-bitrate master</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels.mp4"><img src="assets/gallery/lemo__manga-panels.jpg" width="100%" alt="lemo__manga-panels.mp4"></a><br><sub><b>manga-panels</b> · 1920×1080 · 48.0 s<br>the manga-panels style film rebuilt on this machine</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels__qa-fixed.mp4"><img src="assets/gallery/lemo__manga-panels__qa-fixed.jpg" width="100%" alt="lemo__manga-panels__qa-fixed.mp4"></a><br><sub><b>manga-panels</b> · 1920×1080 · 48.0 s<br>after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__manga-panels__render-master.mp4"><img src="assets/gallery/lemo__manga-panels__render-master.jpg" width="100%" alt="lemo__manga-panels__render-master.mp4"></a><br><sub><b>manga-panels</b> · 1920×1080 · 48.0 s<br>the renderer's high-bitrate master</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel.mp4"><img src="assets/gallery/lemo__newsreel.jpg" width="100%" alt="lemo__newsreel.mp4"></a><br><sub><b>newsreel</b> · 1920×1080 · 54.58 s<br>the newsreel style film rebuilt on this machine (archival footage)</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__qa-fixed.mp4"><img src="assets/gallery/lemo__newsreel__qa-fixed.jpg" width="100%" alt="lemo__newsreel__qa-fixed.mp4"></a><br><sub><b>newsreel</b> · 1920×1080 · 54.58 s<br>after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__small.mp4"><img src="assets/gallery/lemo__newsreel__small.jpg" width="100%" alt="lemo__newsreel__small.mp4"></a><br><sub><b>newsreel</b> · 1280×720 · 54.58 s<br>720p small version</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__small__qa-fixed.mp4"><img src="assets/gallery/lemo__newsreel__small__qa-fixed.jpg" width="100%" alt="lemo__newsreel__small__qa-fixed.mp4"></a><br><sub><b>newsreel</b> · 1280×720 · 54.58 s<br>720p small version after the QA loudness fix</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__newsreel__render-master.mp4"><img src="assets/gallery/lemo__newsreel__render-master.jpg" width="100%" alt="lemo__newsreel__render-master.mp4"></a><br><sub><b>newsreel</b> · 1920×1080 · 54.58 s<br>the renderer's master</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts.mp4"><img src="assets/gallery/lemo__text-flash-cuts.jpg" width="100%" alt="lemo__text-flash-cuts.mp4"></a><br><sub><b>text-flash-cuts</b> · 1920×1080 · 46.2 s<br>the text-flash-cuts style film rebuilt on this machine</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts__qa-fixed.mp4"><img src="assets/gallery/lemo__text-flash-cuts__qa-fixed.jpg" width="100%" alt="lemo__text-flash-cuts__qa-fixed.mp4"></a><br><sub><b>text-flash-cuts</b> · 1920×1080 · 46.2 s<br>after the QA loudness fix</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/lemo__text-flash-cuts__render-master.mp4"><img src="assets/gallery/lemo__text-flash-cuts__render-master.jpg" width="100%" alt="lemo__text-flash-cuts__render-master.mp4"></a><br><sub><b>text-flash-cuts</b> · 1920×1080 · 46.2 s<br>the renderer's master</sub></td></tr>
</table>

#### stickman-video-director — stickman explainers (mode 4)

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s.mp4"><img src="assets/gallery/stickman__B1__full-15s.jpg" width="100%" alt="stickman__B1__full-15s.mp4"></a><br><sub><b>B1 minimal hand-drawn</b> · 1280×720 · 15.3 s<br>15 s B1 film through init → validate → preview → approve → render, with narration and captions</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s__qa-fixed.mp4"><img src="assets/gallery/stickman__B1__full-15s__qa-fixed.jpg" width="100%" alt="stickman__B1__full-15s__qa-fixed.mp4"></a><br><sub><b>B1</b> · 1280×720 · 15.44 s<br>after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s-v2.mp4"><img src="assets/gallery/stickman__B1__full-15s-v2.jpg" width="100%" alt="stickman__B1__full-15s-v2.mp4"></a><br><sub><b>B1</b> · 1280×720 · 15.03 s<br>second pass of the 15 s film</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__full-15s-v2__qa-fixed.mp4"><img src="assets/gallery/stickman__B1__full-15s-v2__qa-fixed.jpg" width="100%" alt="stickman__B1__full-15s-v2__qa-fixed.mp4"></a><br><sub><b>B1</b> · 1280×720 · 15.14 s<br>v2 after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__v2-project-film.mp4"><img src="assets/gallery/stickman__B1__v2-project-film.jpg" width="100%" alt="stickman__B1__v2-project-film.mp4"></a><br><sub><b>B1</b> · 1280×720 · 15.03 s<br>the v2 project's own film output</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__test-11s.mp4"><img src="assets/gallery/stickman__B1__test-11s.jpg" width="100%" alt="stickman__B1__test-11s.mp4"></a><br><sub><b>B1</b> · 1280×720 · 11.0 s<br>first 11 s test project</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B1__test-11s__qa-fixed.mp4"><img src="assets/gallery/stickman__B1__test-11s__qa-fixed.jpg" width="100%" alt="stickman__B1__test-11s__qa-fixed.mp4"></a><br><sub><b>B1</b> · 1280×720 · 11.14 s<br>test after the QA loudness fix</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B2__preview.mp4"><img src="assets/gallery/stickman__B2__preview.jpg" width="100%" alt="stickman__B2__preview.mp4"></a><br><sub><b>B2 colorful</b> · 1280×720 · 3.23 s<br>B2 style preview</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B2__local-image-preview.mp4"><img src="assets/gallery/stickman__B2__local-image-preview.jpg" width="100%" alt="stickman__B2__local-image-preview.mp4"></a><br><sub><b>B2 colorful</b> · 1280×720 · 3.0 s<br>B2 preview with locally generated (SD-Turbo) art</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B3__preview.mp4"><img src="assets/gallery/stickman__B3__preview.jpg" width="100%" alt="stickman__B3__preview.mp4"></a><br><sub><b>B3 TV</b> · 1280×720 · 2.57 s<br>B3 style preview</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B4__preview.mp4"><img src="assets/gallery/stickman__B4__preview.jpg" width="100%" alt="stickman__B4__preview.mp4"></a><br><sub><b>B4</b> · 1280×720 · 2.5 s<br>B4 style preview (opening hook + caption)</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B5__character-explainer.mp4"><img src="assets/gallery/stickman__B5__character-explainer.jpg" width="100%" alt="stickman__B5__character-explainer.mp4"></a><br><sub><b>B5 character explainer</b> · 1920×1080 · 3.0 s<br>B5 candidate</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B6__dynamic-meme.mp4"><img src="assets/gallery/stickman__B6__dynamic-meme.jpg" width="100%" alt="stickman__B6__dynamic-meme.mp4"></a><br><sub><b>B6 dynamic meme</b> · 1280×720 · 4.0 s<br>B6 proof preview</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B7__fast-forward.mp4"><img src="assets/gallery/stickman__B7__fast-forward.jpg" width="100%" alt="stickman__B7__fast-forward.mp4"></a><br><sub><b>B7</b> · 1280×720 · 4.0 s<br>B7 test built from the style's references</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B8__midas-4s.mp4"><img src="assets/gallery/stickman__B8__midas-4s.jpg" width="100%" alt="stickman__B8__midas-4s.mp4"></a><br><sub><b>B8</b> · 1280×720 · 4.0 s<br>B8 'Midas' 4 s</sub></td></tr>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/stickman__B9__whiteboard.mp4"><img src="assets/gallery/stickman__B9__whiteboard.jpg" width="100%" alt="stickman__B9__whiteboard.mp4"></a><br><sub><b>B9 whiteboard</b> · 1280×720 · 4.0 s<br>B9 whiteboard test</sub></td></tr>
</table>

#### Mix-all combo tests (mode 5)

<table>
<tr><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example.mp4"><img src="assets/gallery/mix__combo-example.jpg" width="100%" alt="mix__combo-example.mp4"></a><br><sub><b>combo</b> · 1920×1080 · 20.0 s<br>first combo test using several kits</sub></td><td width="33%" valign="top"><a href="https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example__qa-fixed.mp4"><img src="assets/gallery/mix__combo-example__qa-fixed.jpg" width="100%" alt="mix__combo-example__qa-fixed.mp4"></a><br><sub><b>combo</b> · 1920×1080 · 20.1 s<br>combo test after the QA loudness fix</sub></td></tr>
</table>

<img src="assets/sections/modes.png" alt="Five modes" width="100%">

## What it does

1. **Story** — topic / story / transcript / URL → hook + 1-minute narration + shot list (kit, style, emotion, on-screen words, reason).
2. **Voice** — Kokoro (offline) or edge-tts free; Gemini, ElevenLabs, OpenAI with your key.
3. **Scenes** — each shot rendered by a code-animation kit through **its own official renderer**.
4. **Subtitles** — faster-whisper word timings → SRT + animated captions.
5. **Edit** — one Concat project per platform: reframe, transitions, narration, ducked music, captions.
6. **Master + QA** — −14 LUFS / −1.5 dBTP, then a pass/fail gate (size, fps, loudness, true peak, black frames, caption WER).

## Five modes

| Mode | Kit | Best for | Guide |
|---|---|---|---|
| 1 | [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) | **motion graphics**, kinetic type, data | [docs/tools/mg-styles-15.md](docs/tools/mg-styles-15.md) |
| 2 | [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | a character feeling something (Clawd) | [docs/tools/ClaudeAnimationBase.md](docs/tools/ClaudeAnimationBase.md) |
| 3 | [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 99 film styles: newsreel, comic history, manga… | [docs/tools/lemo-opuscar.md](docs/tools/lemo-opuscar.md) |
| 4 | [stickman-video-director](https://github.com/kaomei/stickman-video-director) | how-to and explainer stickman videos | [docs/tools/stickman.md](docs/tools/stickman.md) |
| 5 | Mix-all | the right kit per line, styles rotating | [docs/tools/mix-all.md](docs/tools/mix-all.md) |

<img src="assets/sections/pipeline.png" alt="How it works" width="100%">

## How it works

```mermaid
flowchart LR
  A[topic / story / transcript / URL] --> B[Story Director<br/>Gemini or offline]
  B --> C[Voice<br/>Kokoro · edge-tts · keys]
  C --> D[Timing<br/>shots fit real speech]
  D --> E1[mg-styles-15]
  D --> E2[ClaudeAnimationBase]
  D --> E3[lemo-opuscar]
  D --> E4[stickman-video-director]
  C --> F[faster-whisper<br/>word captions]
  E1 & E2 & E3 & E4 --> G[Concat edit per platform<br/>ffmpeg fallback]
  F --> G
  G --> H[Master −14 LUFS]
  H --> I{Render QA}
  I -- PASS --> J[TikTok · Shorts · Reels · Facebook · YouTube]
  I -- FAIL --> D
```

Details: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) · [docs/WORKFLOWS.md](docs/WORKFLOWS.md) · [docs/BUILD-LOG.md](docs/BUILD-LOG.md)

<img src="assets/sections/setup.png" alt="One-click setup" width="100%">

## One-click setup

```bash
git clone https://github.com/Maliot100X/CodeReel-Studio && cd CodeReel-Studio
./setup.sh --system      # Debian/Ubuntu: apt packages, Chrome, Node 22; then everything below
./setup.sh --check       # verify all 5 tools without installing anything
```

`setup.sh` reproduces the exact setup of our build machine for **all 5 tools**: clones mg-styles-15, ClaudeAnimationBase,
lemo-opuscar and stickman-video-director **at pinned commits**, applies our documented local changes
(`integrations/<kit>/local-changes.patch`, [docs/KIT-LOCAL-CHANGES.md](docs/KIT-LOCAL-CHANGES.md)), extracts the generated kit
state from the Release, runs each kit's **own** installer, builds **Concat** from its pinned source like its CI does, creates the
venv (faster-whisper, edge-tts), caches the Whisper model and runs `codereel doctor`.
Flags: `--full-kits` (every heavy fetch we ran: lemo instruments + all 99 demos, mg fonts/audio, Blender),
`--with-local-images` (free CPU SD-Turbo backend), `--upstream-only`, `--skip-concat`, `--skip-kits`.

## Manual setup per tool

Every command, in order: [docs/MANUAL-SETUP.md](docs/MANUAL-SETUP.md). Per tool — install script, patch, original setup log,
helper scripts and example commands — in [integrations/](integrations/):
[mg-styles-15](integrations/mg-styles-15/) · [ClaudeAnimationBase](integrations/ClaudeAnimationBase/) ·
[lemo-opuscar](integrations/lemo-opuscar/) · [stickman-video-director](integrations/stickman-video-director/) · [Concat](integrations/concat/).

## Usage

```bash
codereel story  --topic "Why lighthouses still matter" --mode 5 --seconds 60 --job lighthouse   # script + shot plan
codereel plan   --topic "Why lighthouses still matter" --mode 5 --platform tiktok --job lighthouse  # exact kit commands, no render
codereel make   --topic "Why lighthouses still matter" --mode 5 --platform tiktok,youtube --job lighthouse
codereel reedit --video my_film.mp4 --story-file lines.txt --platform tiktok   # voice + captions + Concat on a film you have
codereel qa     --file jobs/lighthouse/final/tiktok.mp4 --platform tiktok
codereel doctor ; codereel styles
```
Story files can pin a line to a time: `@12.5 The storm came.` Example plans for every mode: [examples/](examples/).

## Per-kit guides

[Story](docs/tools/story.md) · [mg-styles-15](docs/tools/mg-styles-15.md) · [ClaudeAnimationBase](docs/tools/ClaudeAnimationBase.md) ·
[lemo-opuscar](docs/tools/lemo-opuscar.md) · [stickman](docs/tools/stickman.md) · [Mix-all](docs/tools/mix-all.md) ·
[TTS](docs/tools/tts.md) · [Whisper](docs/tools/whisper.md) · [Concat](docs/tools/concat.md) ·
[Crops + master](docs/tools/crops-master-ffmpeg.md) · [Render QA](docs/tools/qa.md)

<img src="assets/sections/concat.png" alt="Concat edit pass" width="100%">

## Concat edit pass

[Concat](https://github.com/jub0t/Concat) is an open-source **CapCut alternative** with a JSON-RPC API. CodeReel builds it from
source and drives `concat-cli api` as a **separate program** (AGPL-3.0; no Concat code in this repo): trims, reframing per platform,
transitions (`whip-pan`, `light-leak`, `dissolve`), narration lane, music ducking keys from Whisper, captions (`pop` / `karaoke`),
export. The saved project opens in the Concat app for hand tweaks. Full feature test: [docs/CONCAT-DONE.md](docs/CONCAT-DONE.md).

<img src="assets/sections/voice.png" alt="Voice, captions, crops" width="100%">

## Voice, subtitles and crops

- **TTS:** Kokoro-82M offline (default) · edge-tts · Gemini · ElevenLabs · OpenAI — [docs/tools/tts.md](docs/tools/tts.md)
- **Subtitles:** faster-whisper word timestamps, 2–4-word cues, WER check — [docs/tools/whisper.md](docs/tools/whisper.md)
- **Crops:** tiktok/shorts/reels/facebook 1080×1920 · youtube 1920×1080 · square 1080×1080 · portrait 1080×1350

<img src="assets/sections/qa.png" alt="Render QA gate" width="100%">

## Render QA gate

Streams, size, 30 fps, duration, −14 ±1 LUFS, true peak ≤ −1 dBTP, black frames, caption WER ≤ 0.15, render logs — and the stage
to redo on FAIL. Real reports on our films: [docs/qa/](docs/qa/).

## API keys (optional)

Everything runs free. Put keys only in `.env` (copy of [.env.example](.env.example)): `GEMINI_API_KEY` (story + Gemini TTS),
`ELEVENLABS_API_KEY`, `OPENAI_API_KEY`. Keys are never printed or written to job files.

<img src="assets/sections/team.png" alt="Grok Bot and teammates" width="100%">

## Grok Bot template

CodeReel ships as a Grok Bot: main skill [skills/codereel-studio](skills/codereel-studio/SKILL.md), teammates
[Story Director](skills/story-director/) and [Render QA](skills/render-qa/), a [getting-started](skills/getting-started/SKILL.md)
skill and [bot instructions](grok-bot/BOT-INSTRUCTIONS.md). Template field by field: [docs/GROK-BOT-TEMPLATE.md](docs/GROK-BOT-TEMPLATE.md).
**One-click template link: coming soon.**

## Repo layout

```
bin/codereel          CLI            codereel/       pipeline + kit adapters      setup.sh   one-click (+ --check)
integrations/<tool>/  exact setup, patches, scripts, example commands per tool
skills/  grok-bot/    bot + teammate skills, bot instructions, related workflows
docs/                 architecture, workflows, build log, manual setup, tool guides, QA, SEO, credits
examples/             dry-run plans for modes 1–5      tests/   integration scripts      assets/   brand + gallery stills
```
Agent notes: [AGENTS.md](AGENTS.md). Related viral repos: [docs/seo/VIRAL-REPOS.txt](docs/seo/VIRAL-REPOS.txt).

<img src="assets/sections/credits.png" alt="Credits and license" width="100%">

## Credits & license

Built on [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) (Vincent Wei), [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)
(John Heibel), [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) (Lemomo / LemoLab, [@lemomo_ai](https://x.com/lemomo_ai)),
[stickman-video-director](https://github.com/kaomei/stickman-video-director) (kaomei, [@AveryRunsAI](https://x.com/AveryRunsAI)) and
[Concat](https://github.com/jub0t/Concat) (Jareer Abdullah). Full list: [CREDITS.md](CREDITS.md).

CodeReel's own code is **MIT** ([LICENSE](LICENSE)). Upstream projects keep their licences — Concat AGPL-3.0, lemo-opuscar docs
CC BY-NC 4.0 and films CC BY 4.0 — see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Clawd is an Anthropic character.

<p align="center"><b>⭐ Star CodeReel Studio</b> · follow <a href="https://x.com/CLAWRENAi">@CLAWRENAi</a> on X for new modes and demos</p>
