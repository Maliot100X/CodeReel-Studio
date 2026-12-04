# concat — every example film and the exact command that made it

`$KITS` = the kits folder (`./kits` by default). Videos are attached unchanged to Release v0.1.0.

| Film | Style | Command | Notes |
|---|---|---|---|
| [concat__full-flow__16x9.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__16x9.mp4) (1920×1080, 31.6 s) | full feature edit | `python3 tests/concat_full_flow.py   # 35 Concat API calls on renders/mg15_story_30s.mp4` | checklist docs/CONCAT-DONE.md |
| [concat__full-flow__9x16.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__full-flow__9x16.mp4) (1080×1920, 31.6 s) | full feature edit | `python3 tests/concat_full_flow.py --vertical` |  |
| [concat__three-kit-demo__16x9.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__16x9.mp4) (1920×1080, 15.5 s) | multi-kit proof edit | `python3 tests/concat_edit_demo.py` | sources renders/concat_demo.SOURCES.md |
| [concat__three-kit-demo__9x16.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/concat__three-kit-demo__9x16.mp4) (1080×1920, 15.5 s) | multi-kit proof edit | `python3 tests/concat_edit_demo.py --vertical` |  |
| [mix__combo-example.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example.mp4) (1920×1080, 20.0 s) | combo | `early combo test of several kit clips (exact command not recorded)` | honest: not reproducible from a script |
| [mix__combo-example__qa-fixed.mp4](https://github.com/Maliot100X/CodeReel-Studio/releases/download/v0.1.0/mix__combo-example__qa-fixed.mp4) (1920×1080, 20.1 s) | combo | — | Loudness-only fix of the film above with ffmpeg two-pass `loudnorm` (no picture change); values in [docs/qa/phase-a/QA-REPORT.md](../../docs/qa/phase-a/QA-REPORT.md). |
