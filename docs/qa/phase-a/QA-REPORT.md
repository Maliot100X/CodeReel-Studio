# CodeReel Studio — Render QA, first pass

**Date:** Friday, 4 December 2026, 20:08 Europe/Skopje (CET, UTC+1)  
**Tools:** ffmpeg / ffprobe 7.1.5 only (plus Python for logging). No paid services.  
**Originals:** never overwritten or deleted. GitHub repos were not touched.  
**Stills:** `/workspace/anim-kits/qa/<name>/{start,middle,end}.jpg`  
**Fixed copies:** `/workspace/anim-kits/renders/qa-fixed/<name>.mp4`

**Targets (23 files):** every finished `.mp4` under `/workspace/anim-kits/renders` (recursive), plus style finals `styles/*/<style>.mp4`. Skipped `demo/`, `raw/`, `cache/`, and preview/intermediate files.

**Standards used**

- Broad playback: H.264, `yuv420p`, even dimensions, CFR at a common rate (23.976/24/25/29.97/30/50/59.94/60).
- Loudness: integrated about **−14 LUFS**, acceptable **−16…−12**; true peak **≤ −1 dBTP**.
- Flag silence / black / freeze stretches **≥ ~0.5 s** (then judge whether they are stylistic holds).
- Flag stray streams (data, extra audio/subs, attached pics).
- Captions: sidecar `.srt`/`.vtt` vs speech only noted; no ASR pass.

`yuvj420p` (full-range 4:2:0) generally plays, but it is not limited-range `yuv420p` and can shift brightness on some players. It is flagged and was remuxed/transcoded to `yuv420p` / TV range in the fixed copies.

All 23 files are **landscape 16:9**. No vertical 9:16 renders were in this set.

---

## Short verdicts (originals)

Legend: duration, resolution, fps, integrated LUFS (and true peak). Failures are the specific defects.

### Renders — known titles

- **PASS `mg15_story_30s.mp4`** — 30.000 s, 1920×1080, 30 fps, **−14.0 LUFS / −1.15 dBTP**. Format is clean (H.264 High, `yuv420p`, AAC 48 kHz stereo, 2 streams, 93.4 MB, ~26.1 Mbps). blackdetect 16.10–18.07 s (1.97 s) and a matching freeze 16.47–18.03 s are **not a broken black frame** — they are a very dark night / underwater story beat (lantern glow, then houses lighting up). No fixed copy needed. Bitrate is very high for a 30 s stylized 1080p piece (optional later delivery encode, not a QA fail).

- **FAIL `stickman-styles/B5.mp4`** — 3.000 s, 1920×1080, 30 fps, **−22.3 LUFS / −6.53 dBTP**. Quiet (out of −16…−12), 0.79 s trailing silence (2.24–3.03 s), ~0.77 s end hold (stylistic). Frames OK. **Fixed:** loudness to **−15.1 LUFS / −2.2 dBTP**. Visual holds remain (intentional).

- **FAIL `lemo_comic-history.mp4`** — 51.000 s, 1920×1080, 24 fps, **−14.0 LUFS / −1.55 dBTP**. `yuvj420p`. Trailing 0.81 s silence at 50.20–51.01 s (matches end of VO). Several freezes (0.58–2.25 s) — comic panel holds, not stuck encodes. Frames are complete and clean. **Byte-identical** to `styles/comic-history/comic-history.mp4` (md5 `3e6613bf117c2e40f29b38a749c8a581`). Sidecar `comic-history.srt` (9 cues, 0.15–50.00 s) sits next to the style-final copy only. **Fixed:** `yuv420p` TV-range copy.

### Other files in `/workspace/anim-kits/renders`

- **FAIL `cab_video_full11s.mp4`** — 11.000 s, 1920×1080, 24 fps, **no audio**, `yuvj420p` (13.0 MB, ~9.9 Mbps). Start/end are a fade from/to dark purple, not a dead encode (content is on screen by 0.5 s; end is an iris close). **Cannot invent a soundtrack.** If this was meant to ship with VO/music, **re-render / mix from source**. `yuv420p` fixed copy was still made (video only).

- **FAIL `claude-animation-base_clawd-demo_6s.mp4`** — 6.000 s, 1920×1080, **12 fps (odd rate)**, **no audio**, `yuvj420p` (7.5 MB). Start is a fade-in; middle/end frames are fine. 12 fps may be a stylistic step-rate; do not interpolate in ffmpeg. If 24/30 was intended, **re-render from source**. No audio — same note as cab. `yuv420p` fixed copy made (still 12 fps, still silent).

- **FAIL `combo_example.mp4`** — 20.000 s, 1920×1080, 24 fps, **−12.6 LUFS / +0.46 dBTP**. `yuvj420p`. True peak is **hot (clipping)**. Freezes at 1.25–3.25 s and 16.92–20.00 s are title-card / end-card holds, not glitches. Frames OK. **Fixed:** `yuv420p` + loudnorm → **−14.0 LUFS / −1.3 dBTP**.

- **FAIL `lemo-opuscar_halftone-dossier_8s.mp4`** — 8.000 s, 1920×1080, 24 fps, **−12.7 LUFS / −1.31 dBTP**. `yuvj420p` only. Loudness already in range; frames look excellent. **Fixed:** `yuv420p`.

- **PASS `mg-styles-15_09-bauhaus_10s.mp4`** — video 10.000 s (300 frames @ 30 fps, 960×540), container/audio 10.197 s, **−14.4 LUFS / −1.89 dBTP**, H.264 `yuv420p`. The 197 ms audio tail is typical AAC padding, not a missing last frame (last real video frame is a complete “BAUHAUS” poster). Frames OK. No fixed copy.

- **FAIL `stickman_full_15s.mp4`** — 15.300 s, 1280×720, 30 fps, **−21.4 LUFS / −0.63 dBTP**. Quiet, true peak slightly over −1, plus a stray **data / `text` / SubtitleHandler** stream (no usable captions). Pose-hold freezes (0.50–1.03 s) are typical limited animation. **Fixed:** loudness **−15.7 LUFS / −1.6 dBTP**, data stream stripped (2 streams only). AAC remux duration became 15.442 s (encoder priming).

- **FAIL `stickman_full_15s_v2.mp4`** — 15.033 s, 1280×720, 30 fps, **−21.4 LUFS / −1.35 dBTP**. Same show, cleaner start (character already on screen), one 0.87 s hold. **Fixed:** **−15.6 LUFS / −1.6 dBTP**.

- **FAIL `stickman_test.mp4`** — 11.000 s, 1280×720, 30 fps, **−22.4 LUFS / −2.88 dBTP**. Quiet; silence 6.24–6.83 s and 9.33–11.01 s (1.68 s tail); several end holds. Looks like an earlier test of the same stickman toolkit (name says test) but it lives in finished `renders/`, so it was QA’d. Frames OK. **Fixed:** **−15.5 LUFS / −1.6 dBTP**.

- **FAIL `stickman-styles/B2.mp4`** — 3.233 s, 1280×720, 30 fps, **−20.9 LUFS / −5.29 dBTP**. Long stills (almost a looping hold) — style, not a freeze bug. Caption drops off the last frames (subtitle end). **Fixed:** **−14.8 LUFS / −2.5 dBTP**.

- **FAIL `stickman-styles/B3.mp4`** — 2.567 s, 1280×720, 30 fps, **−22.1 LUFS / −2.53 dBTP**. Short sparse VO + holds. **Fixed copy still −21.9 LUFS / −2.5 dBTP**: raising integrated loudness any further would break the −1 dBTP cap (the clip is only ~2.6 s, much of it quiet). Speech is already up against the true-peak ceiling. **Not fixable with a loudness pass alone** — trim/extend or remix from source if −14 LUFS integrated is required.

- **FAIL `stickman-styles/B4.mp4`** — 2.500 s, 1280×720, 30 fps, **−21.3 LUFS / −6.14 dBTP**. **Fixed:** **−16.0 LUFS / −1.2 dBTP** (on the quiet edge of the window).

- **FAIL `stickman-styles/B6.mp4`** — 4.000 s, 1280×720, 30 fps, **−16.1 LUFS / −4.04 dBTP** (0.1 LU under the window). Frames are strong. **Fixed:** **−14.1 LUFS / −2.5 dBTP**.

- **FAIL `stickman-styles/B7.mp4`** — 4.000 s, 1280×720, 24 fps, **−22.6 LUFS / −3.81 dBTP**. Pixel-art walk + 1.71 s trailing silence after the line; holds are the character standing at the button. **Fixed:** **−15.4 LUFS / −1.0 dBTP**.

- **FAIL `stickman-styles/B8.mp4`** — 4.000 s, 1280×720, **60 fps**, **−19.0 LUFS / −1.81 dBTP**. 60 fps is a common rate (not odd). Frames look polished. **Fixed:** **−14.6 LUFS / −2.4 dBTP**.

- **FAIL `stickman-styles/B9.mp4`** — 4.000 s, 1280×720, 30 fps, **−22.7 LUFS / −6.19 dBTP**. Opening ~1.03 s is a blank cream field (draw-on start). Audio dies at ~1.67 s (2.34 s trailing silence). **Visual bug:** from ~3.7 s through the end, the word “IDEA” is boxed in a **blue typography selection widget with handles** — a leftover editor UI, baked into the frames. **Needs a re-render from source.** Loudness was still normalized in the fixed copy (**−15.2 LUFS / −2.2 dBTP**); the selection box is unchanged (cannot be safely painted out).

### Style finals (`lemo-opuscar/styles/*/<style>.mp4`)

- **FAIL `newsreel/newsreel.mp4`** — 54.583 s, 1920×1080, 24 fps, **−14.1 LUFS / −1.53 dBTP**. `yuvj420p`. Very large: **257.9 MB, ~39.6 Mbps**. Start is a dark film-leader / fade-in; end is a credits card. Burned-in bilingual captions are present. Sidecar `newsreel.srt` (10 cues, first 4.95 s, last end 49.15 s — remaining time is the end card, which is reasonable). Speech-to-caption alignment was **not** ASR-checked. **Fixed:** `yuv420p` (audio copied). Fixed file is **274.9 MB** (CRF 16 is slightly larger than this already-heavy source). For a delivery encode, a later CRF 18–23 pass would shrink it; that was not done here.

- **FAIL `newsreel/newsreel-small.mp4`** — 54.583 s, 1280×720, 24 fps, **−14.1 LUFS / −1.12 dBTP**. `yuvj420p`. Same picture as the 1080p master at 720p, ~1.66 Mbps (10.8 MB). 3.58 s freeze at 51.00–54.58 s is the **end-credits hold** (full newsreel did not trip freezedetect, likely because of film grain). No sidecar of its own (use `newsreel.srt`). **Fixed:** `yuv420p`, but the CRF 16 copy is **24.0 MB** — larger than the compact original. If `yuvj420p` is acceptable, keep the original for size; otherwise re-export at a similar ~1.5 Mbps.

- **FAIL `manga-panels/manga-panels.mp4`** — 48.000 s, 1920×1080, 30 fps, **−14.0 LUFS / −1.30 dBTP**. `yuvj420p`, 114.8 MB (~20.1 Mbps). 0.75 s silence at 23.25–24.00 s (a beat). Frames: stylized close-up start, speed-lines middle, complete end title spread. No sidecar `.srt`. Burned-in manga lettering is part of the style; not speech-checkable here. **Fixed:** `yuv420p` (142.9 MB at CRF 16).

- **FAIL `text-flash-cuts/text-flash-cuts.mp4`** — 46.200 s, 1920×1080, 30 fps, **−14.0 LUFS / −3.64 dBTP**. `yuvj420p`. Freezes (0.57–1.33 s) fit a typographic hold style. Start frame is an empty speech-bar (text not yet flashed on — likely intentional). Middle is a sparse composition (small panel on black) — looks like a mid-transition, not a broken frame. No sidecar. **Fixed:** `yuv420p`.

- **FAIL `comic-history/comic-history.mp4`** — identical to `renders/lemo_comic-history.mp4` (same md5, 51.000 s, 1920×1080, 24 fps, **−14.0 LUFS / −1.55 dBTP**, `yuvj420p`). Has `comic-history.srt` (9 cues, 0.15–50.00 s; last line ends at 50.00, then 0.81 s of silence). Burned-in English/Chinese comic lettering is in the picture. Speech-to-caption alignment not ASR-checked. **Fixed:** same `yuv420p` encode, hard-linked as both `qa-fixed/comic-history.mp4` and `qa-fixed/lemo_comic-history.mp4`.

---

## What was fixed (safe ffmpeg only)

All written under `/workspace/anim-kits/renders/qa-fixed/`. Originals left in place.

| Fixed copy | What changed | Re-check |
|---|---|---|
| `combo_example.mp4` | `yuvj420p`→`yuv420p` TV range; two-pass loudnorm to −14 LUFS with true-peak headroom, then AAC | −14.0 LUFS, −1.3 dBTP, `yuv420p`, 2 streams |
| `lemo-opuscar_halftone-dossier_8s.mp4` | pix_fmt only (audio copied) | −12.7 LUFS, −1.3 dBTP, `yuv420p` |
| `lemo_comic-history.mp4` / `comic-history.mp4` | pix_fmt only (same encode, hard-linked) | −13.9 LUFS, −1.6 dBTP, `yuv420p` |
| `newsreel.mp4` | pix_fmt only (audio copied) | −14.0 LUFS, −1.5 dBTP, `yuv420p` |
| `newsreel-small.mp4` | pix_fmt only (audio copied) | −14.1 LUFS, −1.1 dBTP, `yuv420p` (file got larger) |
| `manga-panels.mp4` | pix_fmt only (audio copied) | −13.9 LUFS, −1.3 dBTP, `yuv420p` |
| `text-flash-cuts.mp4` | pix_fmt only (audio copied) | −14.0 LUFS, −3.6 dBTP, `yuv420p` |
| `cab_video_full11s.mp4` | pix_fmt only; still **no audio** | `yuv420p` TV, 1 video stream |
| `claude-animation-base_clawd-demo_6s.mp4` | pix_fmt only; still **no audio**, still **12 fps** | `yuv420p` TV, 1 video stream |
| `stickman_full_15s.mp4` | loudnorm; stripped `bin_data` text stream | −15.7 LUFS, −1.6 dBTP, 2 streams |
| `stickman_full_15s_v2.mp4` | loudnorm | −15.6 LUFS, −1.6 dBTP |
| `stickman_test.mp4` | loudnorm | −15.5 LUFS, −1.6 dBTP |
| `stickman-styles-B2.mp4` | loudnorm | −14.8 LUFS, −2.5 dBTP |
| `stickman-styles-B3.mp4` | loudnorm attempted | **still −21.9 LUFS**, −2.5 dBTP (see above) |
| `stickman-styles-B4.mp4` | loudnorm | −16.0 LUFS, −1.2 dBTP |
| `stickman-styles-B5.mp4` | loudnorm | −15.1 LUFS, −2.2 dBTP |
| `stickman-styles-B6.mp4` | loudnorm | −14.1 LUFS, −2.5 dBTP |
| `stickman-styles-B7.mp4` | loudnorm | −15.4 LUFS, −1.0 dBTP |
| `stickman-styles-B8.mp4` | loudnorm | −14.6 LUFS, −2.4 dBTP |
| `stickman-styles-B9.mp4` | loudnorm only; **selection-box bug remains** | −15.2 LUFS, −2.2 dBTP |

Video transcodes used `libx264 -preset veryfast -crf 16 -pix_fmt yuv420p` with `scale=in_range=pc:out_range=tv`. Audio-only fixes copied video and re-encoded AAC after a measured two-pass `loudnorm`. AAC remux of the short stickman clips adds ~40–140 ms of encoder priming at the tail (normal).

Spot-check of transcoded frames (cab, combo, newsreel-small, etc.) showed intact compositions. A same-timestamp compare of newsreel-small original vs fixed at 27.0 s was ~1 mean RGB level of difference (recompress + range conversion), not a content change.

---

## Needs a re-render from source (not a quick fix)

1. **`stickman-styles/B9.mp4`** — baked-in blue “IDEA” typography selection box from ~3.7 s to the end. Also a 1 s blank open and 2.3 s of trailing silence (editorial, but worth tightening in the source timeline).
2. **`cab_video_full11s.mp4` and `claude-animation-base_clawd-demo_6s.mp4`** — no audio stream. If these are meant to be silent animation tests, that can stand; if they are finished pieces, mix VO/music in the source and re-export. Claude’s **12 fps** should also be decided in source (do not interpolate here).
3. **`stickman-styles/B3.mp4`** — integrated loudness cannot legally reach −16…−12 LUFS without exceeding true-peak limits, because the file is a very short line plus quiet. Remix, trim silence, or accept a quiet integrated reading.
4. Optional editorial, not blockers: trailing silence on B5 / B7 / B9 / `stickman_test`; caption disappearing on the last frames of B2/B3/B4 (may be intended). `newsreel.mp4` is extremely large (~40 Mbps); consider a delivery encode if that master is going to social/web.

---

## Captions

| File | Sidecar | Burned-in | Check |
|---|---|---|---|
| `newsreel.mp4` | `styles/newsreel/newsreel.srt` (10 cues, 4.95–49.15 s) | Yes, bilingual ZH+EN | Sidecar timing fits (ends before credits). Speech alignment **not checkable** without ASR. |
| `newsreel-small.mp4` | none (share the 1080p `.srt`) | Same burned-in captions | Same. |
| `comic-history.mp4` / `lemo_comic-history.mp4` | `styles/comic-history/comic-history.srt` (9 cues, 0.15–50.00 s) — sidecar lives next to the style final only | Comic lettering in-frame (EN+ZH) | Last cue ends 1 s before picture end; matches the 0.81 s tail silence. Speech alignment **not checkable** without ASR. |
| `manga-panels.mp4`, `text-flash-cuts.mp4` | none | Stylized on-screen type | Not checkable. |
| Stickman set, cab, claude, combo, halftone, mg15, bauhaus | none | Some burned-in titles / English captions (stickman B2–B8, combo, mg15 end card) | No script sidecar to compare. |

---

## Eyeball stills (start / middle / end)

No obviously broken/corrupt frames (macroblocking, missing slices, green/pink decode, torn frames) were seen.

Notable stills:

- **mg15** — start calm night boat, middle storm, end title “Keep a light on.” The 16–18 s “black” is a dark story beat, not an empty frame.
- **cab / claude** — dark fade in/out; mid/end are complete clawed-character shots.
- **combo / halftone / bauhaus** — complete, designed frames; bauhaus end is the finished poster (schlag 20/20).
- **comic-history** — map + paper puppets, complete end card “One piece of paper / 一块纸”.
- **newsreel** — leader / archival picnic with captions / credits card “Knock-Knee Alert”.
- **manga-panels** — stylized, complete end spread “KOMA ONE”.
- **text-flash-cuts** — empty bar at t≈0 (text not yet on); complete end card “Behind you”.
- **B9 end** — **UI selection box** around “IDEA” (defect).

Diagnostic extras (black/freeze/B9) live in `/workspace/anim-kits/qa/_extras/`. Transcode spot-checks are in `/workspace/anim-kits/qa/_fixed-frames/`. Per-file probe JSON is in each `/workspace/anim-kits/qa/<name>/probe.json`.

---

## Method notes

- Loudness: ffmpeg `ebur128=peak=true` for the reported integrated / true-peak numbers; `loudnorm` JSON used to drive two-pass fixes.
- Silence: `silencedetect=n=-40dB:d=0.5`.
- Black: `blackdetect=d=0.5:pix_th=0.10`. Dark-but-not-black scenes (mg15, newsreel leader) may not trip this — they were checked by stills.
- Freeze: `freezedetect=n=0.003:d=0.5`. Limited animation, title holds, comic panels, and end cards will trip this; they were classified by eye, not auto-failed.
- One first-pass end-frame grab failed on bauhaus because the seek landed in the 197 ms audio-only tail; the last real video frame was grabbed at 9.966 s. Same for the claude last frame (seek past the last 12 fps sample). These were QA-script edges, not file defects.
