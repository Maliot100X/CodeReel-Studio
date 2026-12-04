# Tool guides

One page per tool: what it is, **when** CodeReel uses it, the **exact** command it runs, settings, and known limits.
All commands below are what `codereel plan` / `codereel make` write into `jobs/<job>/scenes/commands.sh`.

| Stage | Tool | Guide |
|---|---|---|
| 1 Story | Gemini (optional key) → offline template | [story.md](story.md) |
| 3 Voice | Kokoro · edge-tts · Gemini TTS · ElevenLabs · OpenAI | [tts.md](tts.md) |
| 5 Scenes, mode 1 | mg-styles-15 | [mg-styles-15.md](mg-styles-15.md) |
| 5 Scenes, mode 2 | ClaudeAnimationBase | [ClaudeAnimationBase.md](ClaudeAnimationBase.md) |
| 5 Scenes, mode 3 | lemo-opuscar | [lemo-opuscar.md](lemo-opuscar.md) |
| 5 Scenes, mode 4 | stickman-video-director | [stickman.md](stickman.md) |
| 5 Scenes, mode 5 | Mix-all (all four) | [mix-all.md](mix-all.md) |
| 6 Subtitles | faster-whisper | [whisper.md](whisper.md) |
| 8 Edit | Concat (ffmpeg fallback) | [concat.md](concat.md) |
| 8–9 Crops + master | ffmpeg | [crops-master-ffmpeg.md](crops-master-ffmpeg.md) |
| 10 QA gate | ffprobe · ebur128 · blackdetect · Whisper | [qa.md](qa.md) |
