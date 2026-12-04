# Render QA gate (`codereel qa`)

```bash
codereel qa --file final/tiktok.mp4 --platform tiktok --out qa/
```

| Check | Pass rule |
|---|---|
| streams | 1 video + 1 audio |
| size | exact platform size |
| fps | 30 |
| duration | within the plan (±0.5 s) when a plan exists |
| loudness | −14 ±1 LUFS (ebur128) |
| true peak | ≤ −1 dBTP |
| black | no fully black run ≥ 1 s (`blackdetect d=1.0 pix_th=0.02 pic_th=0.98`, so dark scenes pass) |
| captions | Whisper re-read vs script, WER ≤ 0.15 (when a script exists) |
| render logs | every shot has its kit render log |

Writes `qa.json` + `qa.md` with PASS/FAIL and the **stage to redo** (e.g. `true_peak → master`, `captions → align`).
The bot retries at most twice, then reports honestly.

Real reports on existing films: [../qa/](../qa/) — `mg15_story_30s` PASS; both Concat full-flow edits FAIL on true
peak (+0.3 dBFS) → redo master.
