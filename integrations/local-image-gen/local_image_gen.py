#!/usr/bin/env python3
"""CPU local text-to-image (and simple img2img) using Stability AI SD-Turbo via diffusers.
Free, no API key. Used as the fallback image backend for lemo-opuscar gen_image.py
and the stickman image adapter when Gemini/Codex are unavailable.
"""
from __future__ import annotations
import argparse, json, os, sys, time, hashlib, datetime
from pathlib import Path

MODEL_ID = os.environ.get("LOCAL_IMAGE_MODEL", "stabilityai/sd-turbo")
CACHE = os.environ.get("HF_HOME", "/workspace/anim-kits/tools-img/hf-cache")
os.environ.setdefault("HF_HOME", CACHE)
os.environ.setdefault("TRANSFORMERS_CACHE", CACHE)
os.environ.setdefault("HF_HUB_CACHE", str(Path(CACHE) / "hub"))

def _pipe(kind="txt2img"):
    import torch
    from diffusers import AutoPipelineForText2Image, AutoPipelineForImage2Image
    dtype = torch.float32
    kw = dict(torch_dtype=dtype, cache_dir=CACHE)
    if kind == "img2img":
        pipe = AutoPipelineForImage2Image.from_pretrained(MODEL_ID, **kw)
    else:
        pipe = AutoPipelineForText2Image.from_pretrained(MODEL_ID, **kw)
    pipe.to("cpu")
    try:
        pipe.set_progress_bar_config(disable=True)
    except Exception:
        pass
    return pipe

def _size_for_aspect(aspect: str | None, base=512):
    if not aspect:
        return base, base
    w, h = aspect.split(":")
    r = float(w) / float(h)
    # SD-Turbo is trained at 512; keep area ~512^2 and multiples of 8
    if r >= 1:
        W = base
        H = max(8, int(round(base / r / 8) * 8))
    else:
        H = base
        W = max(8, int(round(base * r / 8) * 8))
    return W, H

def generate(prompt: str, out: Path, aspect=None, refs=None, edit=False, steps=None, seed=7):
    from PIL import Image
    import torch
    refs = refs or []
    steps = steps or int(os.environ.get("LOCAL_IMAGE_STEPS", "4"))
    W, H = _size_for_aspect(aspect)
    t0 = time.time()
    if edit and refs:
        pipe = _pipe("img2img")
        init = Image.open(refs[0]).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
        g = torch.Generator(device="cpu").manual_seed(seed)
        img = pipe(prompt, image=init, num_inference_steps=steps, guidance_scale=0.0,
                   strength=0.55, generator=g).images[0]
        kind = "img2img"
    else:
        pipe = _pipe("txt2img")
        g = torch.Generator(device="cpu").manual_seed(seed)
        img = pipe(prompt, num_inference_steps=steps, guidance_scale=0.0,
                   width=W, height=H, generator=g).images[0]
        kind = "txt2img"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG")
    rec = {
        "backend": "local-sd-turbo",
        "model": MODEL_ID,
        "kind": kind,
        "prompt": prompt,
        "aspect": aspect,
        "refs": refs,
        "steps": steps,
        "seed": seed,
        "width": img.width,
        "height": img.height,
        "seconds": round(time.time() - t0, 2),
        "output": str(out),
        "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
        "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "note": "Free local CPU image model. No API key. Not a substitute for Codex/Gemini quality; style match is limited.",
    }
    out.with_suffix(out.suffix + ".request.json").write_text(json.dumps(rec, indent=2) + "\n")
    return rec

def main():
    ap = argparse.ArgumentParser(description="Local CPU SD-Turbo image generator (free, no key)")
    ap.add_argument("prompt", nargs="?")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--preload", action="store_true", help="download weights only")
    ap.add_argument("--aspect")
    ap.add_argument("--ref", action="append", default=[])
    ap.add_argument("--edit", action="store_true")
    ap.add_argument("--out", default=".")
    ap.add_argument("--name", default="image")
    ap.add_argument("--output", help="exact output path (stickman adapter)")
    ap.add_argument("--steps", type=int)
    args = ap.parse_args()
    if args.check or args.preload:
        try:
            p = _pipe()
            del p
            print(json.dumps({"ok": True, "backend": "local-sd-turbo", "model": MODEL_ID, "device": "cpu"}))
            return 0
        except Exception as e:
            print(f"✗ local image model not ready: {type(e).__name__}: {e}", file=sys.stderr)
            return 4
    if not args.prompt:
        ap.error("a prompt is needed (or --check/--preload)")
    if args.output:
        dest = Path(args.output)
    else:
        dest = Path(args.out) / f"{args.name}_{time.strftime('%Y%m%d-%H%M%S')}.png"
    if dest.exists():
        print(f"Output already exists: {dest}", file=sys.stderr)
        return 4
    rec = generate(args.prompt, dest, aspect=args.aspect, refs=args.ref, edit=args.edit, steps=args.steps)
    print(json.dumps({"output": rec["output"], "receipt": rec["output"] + ".request.json", "backend": rec["backend"], "sha256": rec["sha256"]}))
    return 0

if __name__ == "__main__":
    sys.exit(main())
