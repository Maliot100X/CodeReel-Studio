# Platform crops + master (ffmpeg)

**Crops.** Each platform is its own Concat timeline size (no post-crop of a finished file):

| `--platform` | Size |
|---|---|
| `tiktok`, `shorts`, `reels`, `facebook` | 1080×1920 |
| `youtube` | 1920×1080 |
| `square` | 1080×1080 |
| `portrait` | 1080×1350 |
| `all` | every one above |

**Master** (`codereel/master.py`): two-pass `loudnorm` to **−14 LUFS integrated, −1.5 dBTP true peak**, video
stream copied (no re-encode), `.srt` copied next to it → `final/<platform>.mp4`.

```bash
ffmpeg -i edit.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -          # pass 1: measure
ffmpeg -i edit.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true -ar 48000 final.mp4
```

Why it matters: Concat exports peaked at +0.3 dBFS in our full-flow test; QA flags that and names `master` as the
stage to redo.
