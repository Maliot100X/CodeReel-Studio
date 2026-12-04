"""Stage 10 — Render QA gate (Render QA teammate's tool). PASS only if every check passes; FAIL names the stage to redo."""
import re
from pathlib import Path
from .config import FPS, PLATFORMS, TARGET_LUFS
from .master import loudness
from .util import ffprobe, jsave, run

STAGE_FOR = {"size": "edit", "fps": "edit", "streams": "edit", "duration": "timing", "loudness": "master",
             "true_peak": "master", "black": "render", "speech": "voice", "captions": "subtitles", "render_logs": "render"}


def check(file, platform=None, expect_dur=None, script=None, words_wer=None, render_logs=None, out=None):
    p = ffprobe(file)
    v = [s for s in p["streams"] if s["codec_type"] == "video"]
    a = [s for s in p["streams"] if s["codec_type"] == "audio"]
    res = {}
    res["streams"] = (len(v) == 1 and len(a) >= 1, f"{len(v)} video, {len(a)} audio")
    if v:
        w, h = v[0]["width"], v[0]["height"]
        want = PLATFORMS[platform]["size"] if platform else (w, h)
        res["size"] = ((w, h) == tuple(want), f"{w}x{h} (want {want[0]}x{want[1]})")
        num, den = map(int, v[0]["r_frame_rate"].split("/"))
        res["fps"] = (abs(num / den - FPS) < 0.01, f"{num / den:.2f}")
    dur = float(p["format"]["duration"])
    res["duration"] = ((abs(dur - expect_dur) <= 0.5) if expect_dur else dur > 1, f"{dur:.2f} s" + (f" (want {expect_dur:.2f})" if expect_dur else ""))
    L = loudness(file)
    res["loudness"] = (abs(L["lufs"] - TARGET_LUFS) <= 1.0, f"{L['lufs']} LUFS")
    res["true_peak"] = (L["true_peak"] <= -1.0, f"{L['true_peak']} dBFS")
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", file, "-vf", "blackdetect=d=1.0:pix_th=0.02:pic_th=0.98", "-an", "-f", "null", "-"], capture=True)
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)
    res["black"] = (not blacks, f"{len(blacks)} fully black run(s) ≥ 1 s")
    if words_wer is not None:
        res["captions"] = (words_wer <= 0.15, f"Whisper re-read WER {words_wer:.3f} (≤ 0.15)")
    if render_logs is not None:
        missing = [x for x in render_logs if not Path(x).exists()]
        res["render_logs"] = (not missing, "all present" if not missing else f"missing {missing}")
    ok = all(v_[0] for v_ in res.values())
    rep = {"file": str(file), "platform": platform, "verdict": "PASS" if ok else "FAIL",
           "checks": {k: {"pass": v_[0], "value": v_[1]} for k, v_ in res.items()},
           "redo": sorted({STAGE_FOR[k] for k, v_ in res.items() if not v_[0]})}
    if out:
        jsave(out, rep)
        md = [f"# Render QA — {rep['verdict']}", "", f"`{file}` ({platform or 'any'})", "", "| Check | Result | Value |", "|---|---|---|"]
        md += [f"| {k} | {'PASS' if c['pass'] else 'FAIL'} | {c['value']} |" for k, c in rep["checks"].items()]
        if rep["redo"]:
            md += ["", "Redo stage(s): " + ", ".join(rep["redo"])]
        Path(out).with_suffix(".md").write_text("\n".join(md) + "\n")
    return rep
