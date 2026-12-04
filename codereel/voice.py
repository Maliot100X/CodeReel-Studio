"""Stage 3 — Voice. Free: kokoro (default, offline, lemo-opuscar's own core/tts/tts.py), edge (edge-tts, online).
Optional with your key: gemini, elevenlabs, openai. Every engine writes voice/<line>.wav (48 kHz mono) + dur.json."""
import base64, json, os, urllib.request, wave
from pathlib import Path
from .config import KITS, LEMO_PY, VENV_PY
from .util import duration, jsave, log, run

DEFAULT_VOICE = {"kokoro": os.environ.get("CODEREEL_KOKORO_VOICE", "bm_george"), "edge": "en-US-GuyNeural",
                 "gemini": "Kore", "elevenlabs": "JBFqnCBsd6RMkjVDRZzb", "openai": "alloy"}
KEYS = {"gemini": "GEMINI_API_KEY", "elevenlabs": "ELEVENLABS_API_KEY", "openai": "OPENAI_API_KEY"}


def _norm(src, dst, speed=1.0):
    af = f"atempo={speed}," if abs(speed - 1) > 1e-3 else ""
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-af", f"{af}aresample=48000", "-ac", "1", dst])


def _post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", **headers})
    return urllib.request.urlopen(req, timeout=180).read()


def synth(lines, out_dir, engine="kokoro", voice=None, speed=1.0):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    voice = voice or DEFAULT_VOICE[engine]
    if engine in KEYS and not os.environ.get(KEYS[engine]):
        raise SystemExit(f"--voice {engine} needs {KEYS[engine]} in .env (free engines: kokoro, edge)")
    raw = out / "raw"
    raw.mkdir(exist_ok=True)
    if engine == "kokoro":
        spec = [{"id": l["id"], "text": l["text"], "voice": voice, "speed": speed} for l in lines]
        jsave(raw / "lines.json", spec)
        run([LEMO_PY, KITS / "lemo-opuscar/core/tts/tts.py", raw / "lines.json", raw], log_file=out / "tts.log")
        for l in lines:
            _norm(raw / f"{l['id']}.wav", out / f"{l['id']}.wav")
    else:
        for l in lines:
            r = raw / f"{l['id']}.src"
            if engine == "edge":
                run([VENV_PY, "-m", "edge_tts", "--voice", voice, "--text", l["text"], "--write-media", r], log_file=out / "tts.log")
            elif engine == "gemini":
                model = os.environ.get("CODEREEL_GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts")
                d = json.loads(_post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                     {"contents": [{"parts": [{"text": l["text"]}]}],
                                      "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}},
                                     {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}))
                pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                with wave.open(str(r), "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
            elif engine == "elevenlabs":
                r.write_bytes(_post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}", {"text": l["text"], "model_id": "eleven_multilingual_v2"},
                                    {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Accept": "audio/mpeg"}))
            elif engine == "openai":
                r.write_bytes(_post("https://api.openai.com/v1/audio/speech", {"model": os.environ.get("CODEREEL_OPENAI_TTS_MODEL", "gpt-4o-mini-tts"),
                                    "voice": voice, "input": l["text"], "response_format": "wav"},
                                    {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]}))
            else:
                raise SystemExit(f"unknown voice engine {engine}")
            _norm(r, out / f"{l['id']}.wav", speed)
    dur = {l["id"]: round(duration(out / f"{l['id']}.wav"), 3) for l in lines}
    jsave(out / "dur.json", dur)
    log(f"voice: {engine}/{voice} {len(lines)} lines, {sum(dur.values()):.1f} s of speech")
    return dur
