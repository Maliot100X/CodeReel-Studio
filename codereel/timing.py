"""Stage 4 — Timing: real line lengths -> where each line and shot sits; builds narration.wav."""
from pathlib import Path
from .util import jsave, run

LEAD, BREATH, TAIL = 0.4, 0.45, 1.2


def fit(story, dur, out_dir, total=None):
    t, rows = LEAD, []
    for s in story["shots"]:
        at = s.get("at", t)
        d = dur[s["line"]]
        rows.append({"shot": s["id"], "line": s["line"], "start": round(at, 3), "speech": d, "end": round(at + d, 3)})
        t = at + d + BREATH
    for i, r in enumerate(rows):  # a shot runs from its line's start (first: 0) to the next line's start
        r["shot_start"] = 0.0 if i == 0 else r["start"]
        r["shot_end"] = rows[i + 1]["start"] if i + 1 < len(rows) else (total or r["end"] + TAIL)
        r["shot_dur"] = round(r["shot_end"] - r["shot_start"], 3)
    timing = {"total": round(rows[-1]["shot_end"], 3), "rows": rows}
    jsave(Path(out_dir) / "timing.json", timing)
    return timing


def narration(timing, voice_dir, out_wav):
    inputs, filt = [], []
    for i, r in enumerate(timing["rows"]):
        inputs += ["-i", str(Path(voice_dir) / f"{r['line']}.wav")]
        filt.append(f"[{i}:a]adelay={int(r['start'] * 1000)}:all=1[a{i}]")
    n = len(timing["rows"])
    filt.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={timing['total']}[out]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-ar", "48000", "-ac", "1", out_wav])
    return out_wav
