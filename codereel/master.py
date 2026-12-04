"""Stage 9 — Master: two-pass EBU R128 loudnorm to -14 LUFS / -1.5 dBTP (video copied), + the .srt beside it."""
import json, re, shutil
from .config import TARGET_LUFS, TARGET_TP
from .util import run


def loudness(path):
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture=True, check=True)
    txt = r.stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", txt)[-1])
    return {"lufs": i, "true_peak": tp}


def master(src, dst, srt=None):
    f = f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11"
    r = run(["ffmpeg", "-nostdin", "-hide_banner", "-i", src, "-af", f + ":print_format=json", "-f", "null", "-"], capture=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    f2 = (f"{f}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", f2 + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", dst])
    if srt:
        shutil.copy(srt, str(dst).rsplit(".", 1)[0] + ".srt")
    return loudness(dst)
