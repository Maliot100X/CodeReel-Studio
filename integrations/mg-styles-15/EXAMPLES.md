# mg-styles-15 — every example film and the exact command that made it

`$KITS` = the kits folder (`./kits` by default). Videos are attached unchanged to Release v0.1.0.

| Film | Style | Command | Notes |
|---|---|---|---|
| [mg__16-story-30s__keep-a-light-on.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__16-story-30s__keep-a-light-on.mp4) (1920×1080, 30.0 s) | story film (16-story-30s) | `cd mg-styles-15 && MG_CHROME=/usr/bin/google-chrome node harness/render.mjs demos/16-story-30s --w 1920 --h 1080 --fps 30 --workers 3   # mb=8 default; demo added by local-changes.patch; audio from demos/16-story-30s/audio.py` | log line: `render demos/16-story-30s: 1920x1080 @30fps frames 0-900 mb=8 shutter=0.5 workers=3` |
| [mg__09-bauhaus__10s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__09-bauhaus__10s.mp4) (960×540, 10.2 s) | 09-bauhaus | `cd mg-styles-15 && MG_CHROME=/usr/bin/google-chrome node harness/render.mjs demos/09-bauhaus --scale 0.5 --mb 1 --workers 3   # 960x540, 10.2 s` | from SETUP-LOG.md |
| [mg__04-3d-render__cpu-240f.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mg__04-3d-render__cpu-240f.mp4) (960×540, 10.0 s) | 04-3d-render | `cd mg-styles-15/demos/04-3d-render && MG_DEVICE=NONE $BLENDER -b work/scene.blend -P blender/render.py -- --range 0:239 --pct 50 --samples 16 --out out/frames-cpu-240 && ffmpeg -framerate 24 -i out/frames-cpu-240/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart out/video_cpu_240.mp4` | from scripts/queue-after-cpu.sh (CPU patch in local-changes.patch; scene.blend via blender/sim.py + scene.py) |
