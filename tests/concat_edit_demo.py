#!/usr/bin/env python3
"""Proof that CodeReel drives Concat programmatically: 3 existing kit renders -> one edit with transitions,
burned captions, narration and a ducked music bed -> Concat export -> ffprobe. Usage:
  python3 tests/concat_edit_demo.py [--vertical]"""
import json, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from codereel.edit_concat import build_edit

R = Path("/workspace/anim-kits/renders")
SP = Path("/workspace/anim-kits/stickman-full-project")
vertical = "--vertical" in sys.argv
w, h = (1080, 1920) if vertical else (1920, 1080)
tag = "9x16" if vertical else "16x9"
out_dir = ROOT / "tests" / "out"; out_dir.mkdir(parents=True, exist_ok=True)
caps = [(c["start"], c["end"], c["text"]) for c in json.load(open(SP / "project.json"))["captions"]]
spans = [(a, b) for a, b, _ in caps]
t0 = time.time()
res = build_edit(
    workdir=out_dir / "projects", name=f"concat-demo-{tag}",
    scenes=[R / "mg-styles-15_09-bauhaus_10s.mp4", R / "claude-animation-base_clawd-demo_6s.mp4", R / "lemo-opuscar_halftone-dossier_8s.mp4"],
    scene_durations=[5.5, 5.0, 5.0],
    width=w, height=h, fps=30, narration=SP / "narration.wav", music=SP / "music-easy-lemon-trim.wav",
    captions=caps, speech_spans=spans, transition=["concat.whip-pan", "concat.light-leak-transition"],
    transition_len=0.6, output=out_dir / f"concat_demo_{tag}.mp4", log=out_dir / f"concat_demo_{tag}.log",
    progress=lambda p: print(f"\r{p['stage']} {p['frame']}/{p['total']}", end="", flush=True))
print(f"\nexport done in {time.time() - t0:.1f}s")
json.dump({k: v for k, v in res.items() if k != "transcript"}, open(out_dir / f"concat_demo_{tag}.result.json", "w"), indent=1)
with open(out_dir / f"concat_demo_{tag}.rpc.jsonl", "w") as f:
    for m in res["transcript"]:
        f.write(json.dumps(m)[:4000] + "\n")
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames:format=duration,size",
                      "-of", "default=nw=1", res["output"]], capture_output=True, text=True).stdout)
