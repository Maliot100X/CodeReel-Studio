"""Stage 6 — Subtitles: faster-whisper word timestamps per line -> words.json, captions.srt, 2–4-word cues, WER vs script."""
import json, re
from pathlib import Path
from .config import VENV_PY
from .util import jload, jsave, run

SCRIPT = r'''
import json, os, sys
from faster_whisper import WhisperModel
m = WhisperModel(os.environ.get("WHISPER_MODEL", "base.en"), device="cpu", compute_type=os.environ.get("WHISPER_COMPUTE_TYPE", "int8"))
out = {}
for f in sys.argv[2:]:
    segs, _ = m.transcribe(f, word_timestamps=True, language="en")
    out[os.path.basename(f).rsplit(".", 1)[0]] = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump(out, open(sys.argv[1], "w"), indent=1)
'''


NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten"}


def _norm(t):
    return [NUM.get(w, w) for w in re.sub(r"[^a-z0-9' ]", " ", t.lower()).split()]


def wer(ref, hyp):
    r, h = _norm(ref), _norm(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


def transcribe(files, out_json, log_file=None):
    sp = Path(out_json).with_suffix(".py")
    sp.write_text(SCRIPT)
    run([VENV_PY, sp, out_json, *files], log_file=log_file)
    return jload(out_json)


def _srt_t(x):
    h, r = divmod(x, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def subtitles(story, timing, voice_dir, out_dir):
    out = Path(out_dir)
    words = transcribe([str(Path(voice_dir) / f"{l['id']}.wav") for l in story["lines"]], out / "words.json", out / "whisper.log")
    cues, report = [], []
    for r, l in zip(timing["rows"], story["lines"]):
        w = words.get(l["id"], [])
        toks = l["text"].split()
        if len(toks) == len(w):  # same word count: keep the script's spelling, Whisper's timing
            w = [{**x, "w": t} for x, t in zip(w, toks)]
            words[l["id"]] = w
        report.append({"line": l["id"], "wer": round(wer(l["text"], " ".join(x["w"] for x in w)), 3)})
        chunk = []
        for x in w:
            chunk.append(x)
            if len(chunk) == 4 or x["w"][-1:] in ".,!?;:" and len(chunk) >= 2:
                cues.append((r["start"] + chunk[0]["s"], r["start"] + chunk[-1]["e"], " ".join(c["w"] for c in chunk)))
                chunk = []
        if chunk:
            cues.append((r["start"] + chunk[0]["s"], r["start"] + chunk[-1]["e"], " ".join(c["w"] for c in chunk)))
    jsave(out / "words.json", words)
    srt = "\n".join(f"{i}\n{_srt_t(a)} --> {_srt_t(max(b, a + 0.3))}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1))
    (out / "captions.srt").write_text(srt)
    mean = sum(x["wer"] for x in report) / max(1, len(report))
    jsave(out / "subtitles.json", {"cues": cues, "wer": report, "mean_wer": round(mean, 3)})
    return {"words": words, "cues": cues, "mean_wer": mean}
