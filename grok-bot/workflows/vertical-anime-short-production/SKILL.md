---
name: Vertical Anime Short Production
description: >-
  Use when preparing or producing a fully animated 9:16 narrative Short: causal
  story, character references, scene prompts, clean sound, captioning, real
  visual QA, and Remotion export.
---
# Vertical anime Short production

Create an original fully animated one-minute narrative Short, not a slideshow or marketing montage. Default final format 1080×1920, 30fps, 60s.

## 1. Research and prepare
- Read actual official generator docs. For external workflows inspect the primary repository, license, capability and system requirements. Don't assume an advertised tool is installed or supported.
- Use supported image/video generation, Remotion, FFmpeg, and relevant audio/caption skills. For a real script use an open Fountain parser such as fountain-js. No GPU-heavy workflow without a compatible GPU, no paid accounts without permission.
- Keep all research and production in one new, correctly purposed project directory.

## 2. Narrative first
- Establish protagonist's visible goal/want, internal need, strength/flaw, immediate inciting event. One main protagonist and few distinct supporting subjects.
- Seven to nine simple physically legible shots totaling ~60s. Active conflict0–3. Causal escalation. One decisive high-cost action approximately45–55 ending emotional result with any twist established early.
- Every shot+1 must be a necessary/probable effect of what was on screen before; no random attractive scene montage. Write shot intent, starting state, single action/verb, end state/next cause, visible emotion, camera move, screen direction, location/time/props.
- Fountain for script planning when appropriate; convert it to structured scenes/shot cards before image generation.

## 3. Original character bible and storyboards
- Define reusable visual identity anchors: face/hair, color palette, simplified clothing, necessary fixed props. No named franchise, living-artist or actor mimicry.
- Generate native vertical character reference sheet(s) and inspect. Use front/3-quarter/silhouette/emotions only as needed. No sign that reference is actual film.
- Separate native vertical start/end keyframes, preserving prior accepted end state or justified geographical cut. Lock garment/prop/lighting/build/screen direction; forbid teleporting props or arbitrary wardrobe changes.
- Reject a bad storyboard BEFORE animation.

## 4. Motion prompts
- For each shot: clean approved3–6 reference images (tool hard max14), image_path=start, last_frame_path=end when useful, keyframes only essential clear intermediate state. Native720x1280 vertical generation720p; final compose1080x1920.
- Exact action, emotion-and-cause, one clear camera move, preserve identity/garment/location/time/props exactly. Anatomy clean, exactly two arms if visible (not a guarantee).
- SILENT no speech/dialogue/narration; no publisher branding, no text, no watermark.
- Keep actions accessible/clear not overloaded limb-heavy actions for shallow excitement. Environment response and nuanced gaze/emotion may deliver cause-effect. Never pass severe defects with an impact-flash disguise.

## 5. Clean audio and captions
- MANDATORY for generated clips: `ffmpeg -y -i INPUT.mp4 -c:v copy -an OUTPUT_MUTED.mp4`. Do not retain audio at4% since it creates nonsense voice/backroom; verify only video survives.
- Original unobtrusive score with actual phrasing plus foley/ambience. News hooks only if relevant, not narration. Energize, breathe, one-second near silence before decision, leave room for resolution. No unwanted TTS or synthetic dialogue.
- Captions with exact timed text in Remotion: high contrast, safe vertical area not blocked by platform UI.
- Measure final audio and apply FFmpeg EBU-R128 `loudnorm` for clean delivery; do not claim an audio standard only from installed filter.

## 6. QA and delivery
- Per-shot identity/anatomy/consistency review; supplements contact sheets with genuine native-motion video review of accepted files. Short review source clips if whole video reviewer fails. Extra/missing arms/prop flips/identity-morph = blockers, reject/surgically rebuild—not accept because code said so.
- Verify of action visually: scenes cause one another, without audio plot still makes sense, captions legible, clear cuts and emotion, no weird limb or prop artifacts. ffprobe size=1080x1920 fps30 duration≈60 H264video+AAC intentional. Review final audio too; don't make unproven smoothness claims.
- Deliver actual final MP4 and its remaining important limitations honestly. Never post without user's explicit publishing approval path.

A planning shape:
0–7 hook; 7–14 reaction; 14–22 pursuit; 22–30 discovery; 30–37 obstacle born of prior choice; 37–45 escalation; 45–52 irreversible choice; 52–60 consequence. Change as story needs, not just pretty timing.
