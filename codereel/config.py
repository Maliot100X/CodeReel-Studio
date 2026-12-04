"""Paths, pinned upstreams, platforms and env (keys are read from env/.env only, never printed)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env():
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                v = v.split(" #", 1)[0].strip().strip('"').strip("'")
                if v and not os.environ.get(k.strip()):
                    os.environ[k.strip()] = v


load_env()


def _kits_dir():
    if os.environ.get("CODEREEL_KITS_DIR"):
        return Path(os.environ["CODEREEL_KITS_DIR"])
    return ROOT / "kits" if (ROOT / "kits").exists() else Path("/workspace/anim-kits")


KITS = _kits_dir()
JOBS = Path(os.environ.get("CODEREEL_JOBS_DIR") or ROOT / "jobs")
VENV_PY = ROOT / ".venv/bin/python"
CONCAT_DIR = Path(os.environ.get("CODEREEL_CONCAT_DIR") or ROOT / "vendor/Concat")
CONCAT_CLI = CONCAT_DIR / "src/target/release/concat-cli"

# Pinned upstreams: setup.sh clones these; they are never vendored or modified.
UPSTREAMS = {
    "mg-styles-15": ("https://github.com/Vincentwei1021/mg-styles-15.git", "96dbd78"),
    "ClaudeAnimationBase": ("https://github.com/JohnHeibel/ClaudeAnimationBase.git", "0ac8bf2"),
    "lemo-opuscar": ("https://github.com/lemomo-ai/lemo-opuscar.git", "439b98a"),
    "stickman-video-director": ("https://github.com/kaomei/stickman-video-director.git", "c39778a"),
    "Concat": ("https://github.com/jub0t/Concat.git", "cc645b7"),
}


def kit(name):
    return KITS / name


LEMO_PY = Path(os.environ.get("CODEREEL_LEMO_PY", kit("lemo-opuscar") / ".venv/bin/python"))
STICKMAN_SKILL = kit("stickman-video-director") / "skills/directing-stickman-videos"
CHROME = os.environ.get("MG_CHROME") or next((p for p in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser") if Path(p).exists()), "")

# Platform frames (Concat timeline size) and caption look per frame.
PLATFORMS = {
    "tiktok":    {"size": (1080, 1920), "label": "TikTok"},
    "shorts":    {"size": (1080, 1920), "label": "YouTube Shorts"},
    "reels":     {"size": (1080, 1920), "label": "Instagram Reels"},
    "facebook":  {"size": (1080, 1920), "label": "Facebook Reels"},
    "youtube":   {"size": (1920, 1080), "label": "YouTube"},
    "square":    {"size": (1080, 1080), "label": "Instagram/Facebook feed 1:1"},
    "portrait":  {"size": (1080, 1350), "label": "Instagram/Facebook feed 4:5"},
}
FPS = 30
TARGET_LUFS = -14.0
TARGET_TP = -1.5


def platforms(arg):
    names = list(PLATFORMS) if arg == "all" else [p.strip() for p in arg.split(",") if p.strip()]
    bad = [p for p in names if p not in PLATFORMS]
    if bad:
        raise SystemExit(f"unknown platform(s) {bad}; choose from {list(PLATFORMS)} or all")
    return names


def key_state():
    """Which optional keys are set (never their values)."""
    return {k: bool(os.environ.get(k)) for k in ("GEMINI_API_KEY", "ELEVENLABS_API_KEY", "OPENAI_API_KEY")}
