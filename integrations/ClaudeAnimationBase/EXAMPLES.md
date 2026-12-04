# ClaudeAnimationBase — every example film and the exact command that made it

`$KITS` = the kits folder (`./kits` by default). Videos are attached unchanged to Release v0.1.0.

| Film | Style | Command | Notes |
|---|---|---|---|
| [cab__clawd-fallen-star__11s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s.mp4) (1920×1080, 11.0 s) | Clawd · 'The fallen star' | `cd ClaudeAnimationBase && node render.mjs --frames --workers=4 --soft-gl --fps=24 && node render.mjs --encode --fps=24 --out=out/video_full11s.mp4` | from SETUP-LOG.md; ~1.5 h on CPU |
| [cab__clawd-fallen-star__11s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-fallen-star__11s__qa-fixed.mp4) (1920×1080, 11.0 s) | Clawd · 'The fallen star' | — | Loudness-only fix of the film above with ffmpeg two-pass `loudnorm` (no picture change); values in [docs/qa/phase-a/QA-REPORT.md](../../docs/qa/phase-a/QA-REPORT.md). |
| [cab__clawd-demo__6s.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s.mp4) (1920×1080, 6.0 s) | Clawd | `first 6 s of the same demo render (exact cut command not recorded)` | honest: reconstructed |
| [cab__clawd-demo__6s__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__clawd-demo__6s__qa-fixed.mp4) (1920×1080, 6.0 s) | Clawd | — | Loudness-only fix of the film above with ffmpeg two-pass `loudnorm` (no picture change); values in [docs/qa/phase-a/QA-REPORT.md](../../docs/qa/phase-a/QA-REPORT.md). |
| [cab__render-smoke-test.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/cab__render-smoke-test.mp4) (1920×1080, 0.29 s) | Clawd | `cd ClaudeAnimationBase && node render.mjs --frames --soft-gl && node render.mjs --encode   # first smoke test, 0.3 s` | default out/video.mp4 |
