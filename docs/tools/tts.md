# Voice (TTS) stage

**What:** one WAV per narration line, normalised to 48 kHz mono, plus `voice/dur.json` (real durations). Timing then
fits each shot to its real line length (lead 0.4 s, breath 0.45 s between lines, tail 1.2 s).

**When:** after the story, before scenes (so scene lengths follow the real voice).

| `--voice` | Cost | Key | Default voice | How it is called |
|---|---|---|---|---|
| `kokoro` (default) | free, offline | – | `bm_george` (`CODEREEL_KOKORO_VOICE`) | lemo-opuscar's own `core/tts/tts.py` in the lemo venv (Kokoro-82M) |
| `edge` | free, online | – | `en-US-GuyNeural` | `python -m edge_tts --voice V --text T --write-media F` |
| `gemini` | your key | `GEMINI_API_KEY` | `Kore` | Gemini `generateContent` with `responseModalities: AUDIO` (`CODEREEL_GEMINI_TTS_MODEL`) |
| `elevenlabs` | your key | `ELEVENLABS_API_KEY` | `JBFqnCBsd6RMkjVDRZzb` | `/v1/text-to-speech/{voice}`, `eleven_multilingual_v2` |
| `openai` | your key | `OPENAI_API_KEY` | `alloy` | `/v1/audio/speech`, `gpt-4o-mini-tts` (`CODEREEL_OPENAI_TTS_MODEL`) |

`--voice-id` picks another voice of the engine. A keyed engine without its key stops with a clear message.

**Verified here:** Kokoro and edge-tts (Whisper read them back). Gemini/ElevenLabs/OpenAI TTS are wired but were not
run in this build — treat them as untested until you run them with your key.
