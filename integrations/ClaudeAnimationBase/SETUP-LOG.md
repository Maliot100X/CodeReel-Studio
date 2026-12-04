# ClaudeAnimationBase — kit status

Written: 2026-12-04 18:01 Europe/Skopje (UTC+1)

Verdict: 100% of README install/setup components verified, including the full documented 11 s clip.

## Checklist

| Component | Status | Evidence |
|---|---|---|
| Node.js | works | Used by `render.mjs` |
| Google Chrome (headless, `--soft-gl`) | works | Puppeteer Chrome in the official `--soft-gl` frame render |
| ffmpeg | works | Encode step wrote the MP4 |
| `npm install` | works | `node_modules` present |
| Full documented 11 s demo clip | works | `out/video_full11s.mp4` from `node render.mjs --frames --workers=4 --soft-gl --fps=24` then `node render.mjs --encode --fps=24 --out=out/video_full11s.mp4`. Log `/workspace/anim-kits/logs/cab-full.log` ends with `wrote out/video_full11s.mp4` and `CAB_DONE`. Started ~16:27, frames finished 18:01, encode finished 18:01 Europe/Skopje (UTC+1). A delivery copy is at `/workspace/anim-kits/renders/cab_video_full11s.mp4`. |
| `out/` (gitignored) frames | produced | 264 JPEGs `out/frames/f00000.jpg`–`f00263.jpg` |
| `out/video_full11s.mp4` (gitignored) | produced | See ffprobe below |

## ffprobe of out/video_full11s.mp4

```
codec_name=h264
codec_type=video
width=1920
height=1080
r_frame_rate=24/1
duration=11.000000
nb_frames=264
nb_read_frames=264
size=13648845
bit_rate=9926432
```

The file is video-only (no audio stream), 11.000 s exactly, 264 frames at 24 fps, 1920×1080, 13,648,845 bytes. That matches the documented 11 s / 24 fps clip.

## Gitignored / generated assets

`ClaudeAnimationBase/.gitignore` ignores `node_modules` (installed) and `out/` (frames + the 11 s encode, both produced). No other skipped models, caches, plates, or audio are listed in the README or `.gitignore`.

## Notes

The last four frames (260–263) arrived after a short idle period in Chrome; the encode then completed cleanly. This process was not killed. A separate `harness/render.mjs demos/16-story-30s` job (pid 1825192, not started by this agent) was left running.
