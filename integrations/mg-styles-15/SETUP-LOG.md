# mg-styles-15 — kit status

Written: 2026-12-04 17:17 Europe/Skopje (UTC+1)
Verdict: 100% of README install/setup components verified.
The full 240-frame 3D film at 100% resolution / default samples was not produced; the requested bar was a CPU path that can render frames, which was verified.

## Checklist (every README component)

| Component | Status | Evidence |
|---|---|---|
| Node.js 22.12+ | works | Node v24.22.1; `node_modules` present after `npm install` |
| Google Chrome | works | Google Chrome 156.0.8078.47; `MG_CHROME=/usr/bin/google-chrome` |
| ffmpeg | works | ffmpeg 7.1.5 |
| Python 3.11+ with pinned `requirements.txt` | works | uv venv `.venv312` on Python 3.12.16 (system 3.13 cannot install the pins). All 13 requirement names import. |
| Fonts listed in `assets/fonts/README.md` | works | 47 README paths present; 44 font files under `assets/fonts` plus demo static instances |
| Shared HDRI / textures | works | `assets/hdri/studio_small_09_2k.hdr`; paper/grain/dust/washi textures present |
| Per-demo `audio.py` soundtracks | works | All 15 demos wrote `out/audio.wav` (08-morph must be run from its demo directory because it reads `cues.json`) |
| Headless Chrome video render | works | Earlier verified render: `/workspace/anim-kits/renders/mg-styles-15_09-bauhaus_10s.mp4` (960×540, 10.197 s, `--scale 0.5 --mb 1 --workers 3`). Full default quality (1080p, mb 8) was not re-run. |
| Blender 5.1 (3D film only) | works | Installed at `/workspace/anim-kits/tools-bin/blender-5.1.0-linux-x64` (Blender 5.1.0). `blender/sim.py` wrote `work/anim.npz`. `MG_DEVICE=NONE blender -b --factory-startup -P blender/scene.py` wrote `work/scene.blend`. |
| CPU render path | works | Patched `demos/04-3d-render/blender/render.py` and `scene.py` so `MG_DEVICE=NONE` or `CPU` uses Cycles CPU (default remains METAL/GPU). Verified: `MG_DEVICE=NONE blender -b work/scene.blend -P blender/render.py -- --frames 0,48 --pct 25 --samples 8 --nomb --out out/cpu-test`. Log: `devices CPU (MG_DEVICE=NONE)`, FRAME 0 in 3.0 s, FRAME 48 in 2.1 s. Outputs: `out/cpu-test/0000.png` and `0048.png`, both 480×270 RGB. |

## Not a kit-install blocker

- The complete 240-frame 3D film at 100% / default samples was not rendered. There is no GPU on this box; a full CPU render would take many hours. The CPU path itself is verified on two frames.
- An earlier 10 s 2D demo was encoded at half resolution and motion-blur samples=1, not the default mb=8.

## How to render more 3D frames on this box

```sh
export MG_DEVICE=NONE   # or CPU
# from mg-styles-15/demos/04-3d-render
/workspace/anim-kits/tools-bin/blender-5.1.0-linux-x64/blender -b work/scene.blend -P blender/render.py -- --range 0:239 --out out/frames
```
