# Mode 1 — mg-styles-15 (motion graphics)

**Upstream:** [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) (MIT), pinned `96dbd78`.
15+ motion-design styles; each style is an HTML page with `window.renderAt(t)` rendered frame by frame in Chrome.

**When CodeReel uses it:** mode 1, and in mode 5 for numbers, data, lists, kinetic type and "tech" lines.

**Exact command per shot** (job work root = symlinks to the kit, so the harness's `out/` lands in the job, never in the kit):

```bash
cd jobs/<job>/work/mg && \
MG_CHROME=/usr/bin/google-chrome \
MG_GPU_ARGS='--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox' \
node --preserve-symlinks --preserve-symlinks-main harness/render.mjs demos/<style> \
  --w 1920 --h 1080 --fps 30 --from <t0> --to <t1> --noaudio --out jobs/<job>/scenes/<shot>.mp4
```

- Styles: `codereel styles` lists them (e.g. `09-bauhaus`, `10-synthwave`, `04-3d-render`).
- Install (setup.sh runs it only when `node_modules` is missing): `npm install` in the kit; Chrome needed (`MG_CHROME`).
- CPU: Chrome + SwiftShader. `04-3d-render` uses Blender Cycles; it is very slow on CPU —
  avoid it for one-click runs.
- **Limit (honest):** a shot is a time slice of the style's film; CodeReel does not yet author a new page per story
  line. The story's words go on top in the edit pass.

Examples made with this kit: README gallery → *mg-styles-15*.
