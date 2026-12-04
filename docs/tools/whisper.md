# Subtitles: faster-whisper

**What:** word-level timestamps for the narration → `subs/words.json`, `subs/captions.srt` (2–4-word cues) and
`subs/subtitles.json` (cues for Concat's caption tool), plus a WER check of what Whisper heard vs the script.

**When:** after voice + timing; its words also drive music ducking and the QA caption check.

```bash
# what the stage runs (inside .venv)
WHISPER_MODEL=base.en WHISPER_COMPUTE_TYPE=int8 .venv/bin/python subs/transcribe.py subs/raw_words.json voice/*.wav
```

- Model: `WHISPER_MODEL` (default `base.en`), CPU, `WHISPER_COMPUTE_TYPE` (default `int8`).
- Numbers are normalised for WER (`1` = `one`); when Whisper's word count matches the script, the **script spelling**
  is shown on screen with Whisper's timing (fixes "1 Lanturn" vs "one lantern").
- Pins: `faster-whisper==1.2.1`, `ctranslate2==4.9.2`, `av==18.1.1` (av 19 breaks faster-whisper 1.2.1).
- Caption look is applied in the edit pass (Concat `concat.pop` for vertical, `concat.karaoke` for wide).

**Verified:** Kokoro and edge narration read back with WER ≤ 0.15 after normalisation.
