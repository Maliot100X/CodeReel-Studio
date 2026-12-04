"""Brand images: logo + banner (generated art) and section headers composited from REAL frames of our demo films."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from pathlib import Path
G = Path("assets/gallery"); B = Path("assets/brand"); S = Path("assets/sections")
FONT = "/usr/share/fonts/truetype/sand-box/google/Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf"
MONO = "/usr/share/fonts/truetype/sand-box/google/Space Mono/SpaceMono-Regular.ttf"
VIOLET, CYAN, BLACK = (139, 92, 246), (34, 211, 238), (5, 4, 11)


def font(size, wght=700, path=FONT):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def grad_text(img, xy, text, f):
    w, h = ImageDraw.Draw(img).textbbox((0, 0), text, font=f)[2:]
    mask = Image.new("L", (w, h + 20)); ImageDraw.Draw(mask).text((0, 0), text, font=f, fill=255)
    g = Image.new("RGB", (w, h + 20))
    for x in range(w):
        t = x / max(1, w - 1)
        ImageDraw.Draw(g).line([(x, 0), (x, h + 20)], fill=tuple(int(VIOLET[i] * (1 - t) + CYAN[i] * t) for i in range(3)))
    glow = Image.new("RGB", img.size, (0, 0, 0)); gm = Image.new("L", img.size); gm.paste(mask, xy)
    glow.paste(g, xy, mask); glow = glow.filter(ImageFilter.GaussianBlur(14))
    img.paste(Image.blend(img, Image.composite(glow, img, gm.filter(ImageFilter.GaussianBlur(14))), 0.0), (0, 0))
    img.paste(ImageOps.colorize(mask, (0, 0, 0), (0, 0, 0)), xy, mask.point(lambda v: 0))
    from PIL import ImageChops
    img.paste(ImageChops.screen(img.crop((0, 0) + img.size), glow), (0, 0))
    img.paste(g, xy, mask)
    return w, h


def card(path, w, radius=18, border=CYAN):
    im = Image.open(path).convert("RGB")
    im = ImageOps.fit(im, (w, int(w * 9 / 16)))
    m = Image.new("L", im.size); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius, fill=255)
    out = Image.new("RGBA", (im.size[0] + 8, im.size[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle([0, 0, out.size[0] - 1, out.size[1] - 1], radius + 4, fill=border + (255,))
    out.paste(im, (4, 4), m)
    return out


def glow_paste(base, c, xy, col):
    halo = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, col + (200,)); halo.paste(sh, xy, c)
    halo = halo.filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(halo); base.alpha_composite(c, xy)


# --- logo (square + small)
logo = Image.open("/tmp/logo_src.jpg").convert("RGB")
logo.resize((1024, 1024)).save(B / "logo-1024.png"); logo.resize((256, 256)).save(B / "logo-256.png")

# --- banner / social preview 1280x640 and hero 1600x600
def banner(W, H, name, frames):
    bg = ImageOps.fit(Image.open("/tmp/banner_src.jpg").convert("RGB"), (W, H)).convert("RGBA")
    lg = Image.open("/tmp/logo_src.jpg").convert("RGB").resize((int(H * .34),) * 2)
    m = Image.new("L", lg.size); ImageDraw.Draw(m).ellipse([lg.size[0] * .17, lg.size[1] * .17, lg.size[0] * .83, lg.size[1] * .83], fill=255)
    bg.paste(lg, (int(W * .045), int(H * .1)), m.filter(ImageFilter.GaussianBlur(6)))
    rgb = bg.convert("RGB")
    grad_text(rgb, (int(W * .045), int(H * .47)), "CodeReel Studio", font(int(H * .13), 700))
    d = ImageDraw.Draw(rgb)
    d.text((int(W * .047), int(H * .66)), "Topic → 1-minute script → code-animated short", font=font(int(H * .046), 500), fill=(230, 230, 245))
    d.text((int(W * .047), int(H * .735)), "4 animation kits · free TTS · Whisper captions · Concat edit", font=font(int(H * .036), 400), fill=(170, 170, 200))
    d.text((int(W * .047), int(H * .86)), "TikTok · Shorts · Reels · Facebook · YouTube · no GPU", font=font(int(H * .03), 400, MONO), fill=CYAN)
    base = rgb.convert("RGBA")
    cw = int(W * .17)
    for i, f in enumerate(frames):
        c = card(G / f, cw, border=VIOLET if i % 2 else CYAN)
        x = int(W * .58 + (i % 2) * (cw * 1.08)); y = int(H * .12 + (i // 2) * (cw * .62))
        glow_paste(base, c, (x, y), VIOLET if i % 2 else CYAN)
    base.convert("RGB").save(B / name, quality=92)

FR = ["mg__16-story-30s__keep-a-light-on.jpg", "cab__clawd-fallen-star__11s.jpg", "lemo__comic-history.jpg", "stickman__B2__local-image-preview.jpg",
      "lemo__manga-panels.jpg", "concat__full-flow__16x9.jpg"]
banner(1280, 640, "social-preview-1280x640.png", FR[:4])
banner(1600, 600, "hero-1600x600.png", FR[:4])

# --- section headers 1600x360 from real frames
SECTIONS = {
 "demos": ("Demo gallery", "46 films made with the 4 kits + Concat", ["mg__16-story-30s__keep-a-light-on.jpg", "lemo__newsreel.jpg", "stickman__B6__dynamic-meme.jpg"]),
 "modes": ("Five modes", "mg-styles-15 · ClaudeAnimationBase · lemo-opuscar · stickman · Mix-all", ["mg__09-bauhaus__10s.jpg", "cab__clawd-demo__6s.jpg", "stickman__B1__full-15s.jpg"]),
 "pipeline": ("How it works", "story → voice → kits → Whisper → Concat → master → QA", ["concat__three-kit-demo__16x9.jpg", "lemo__halftone-dossier__8s.jpg", "mg__04-3d-render__cpu-240f.jpg"]),
 "setup": ("One-click setup", "./setup.sh — pinned upstreams, their own installers, doctor", ["lemo__text-flash-cuts.jpg", "stickman__B3__preview.jpg", "cab__clawd-fallen-star__11s.jpg"]),
 "concat": ("Concat edit pass", "the open-source CapCut alternative, driven over JSON-RPC", ["concat__full-flow__16x9.jpg", "concat__full-flow__9x16.jpg", "concat__three-kit-demo__9x16.jpg"]),
 "voice": ("Voice · captions · crops", "Kokoro · edge-tts · Gemini · Whisper words · 9:16 16:9 1:1 4:5", ["concat__full-flow__9x16.jpg", "stickman__B4__preview.jpg", "lemo__comic-history__qa-fixed.jpg"]),
 "qa": ("Render QA gate", "−14 LUFS · true peak · size · fps · captions WER · black frames", ["mix__combo-example.jpg", "stickman__B8__midas-4s.jpg", "lemo__manga-panels__qa-fixed.jpg"]),
 "team": ("Grok Bot + teammates", "CodeReel Studio · Story Director · Render QA", ["stickman__B5__character-explainer.jpg", "cab__clawd-demo__6s__qa-fixed.jpg", "stickman__B9__whiteboard.jpg"]),
 "credits": ("Credits & license", "built on five open-source projects — thank you", ["mg__16-story-30s__keep-a-light-on.jpg", "lemo__newsreel__small.jpg", "stickman__B7__fast-forward.jpg"]),
}
for key, (title, sub, frames) in SECTIONS.items():
    W, H = 1600, 360
    bg = ImageOps.fit(Image.open("/tmp/banner_src.jpg").convert("RGB"), (W, H), centering=(0.5, 0.35))
    bg = Image.blend(bg, Image.new("RGB", (W, H), BLACK), 0.35)
    ts = 72
    while ImageDraw.Draw(bg).textlength(title, font=font(ts, 700)) > 790: ts -= 2
    ss = 28
    while ImageDraw.Draw(bg).textlength(sub, font=font(ss, 500)) > 790: ss -= 1
    grad_text(bg, (60, 175 - ts), title, font(ts, 700))
    ImageDraw.Draw(bg).text((64, 210), sub, font=font(ss, 500), fill=(215, 215, 235))
    base = bg.convert("RGBA")
    for i, f in enumerate(frames):
        c = card(G / f, 200, border=CYAN if i != 1 else VIOLET)
        glow_paste(base, c, (W - 3 * 222 - 40 + i * 222, 115 + (18 if i == 1 else 0)), CYAN if i != 1 else VIOLET)
    base.convert("RGB").save(S / f"{key}.png", optimize=True)
print("ok")
