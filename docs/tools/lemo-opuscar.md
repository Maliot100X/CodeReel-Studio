# Mode 3 — lemo-opuscar (99 film styles)

**Upstream:** [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) by LemoLab, pinned `439b98a`.
Code: MIT. Docs/prompts: CC BY-NC 4.0. Films/stills: CC BY 4.0. X: [@lemomo_ai](https://x.com/lemomo_ai).
99 styles (comic-history, newsreel, manga-panels, text-flash-cuts, halftone-dossier, …), each with `STYLE.md`,
`DIRECTOR.md` and a code demo.

**When:** mode 3, and in mode 5 for history, documents, print, archive and "breaking news" lines.

```bash
cd kits/lemo-opuscar   # or $CODEREEL_KITS_DIR/lemo-opuscar
RENDER_SLOTS=1 node core/render/video.mjs styles/<slug>/demo --size 1080x1920 --fps 30 --workers 3 \
  --out jobs/<job>/scenes/<shot>.mp4
```

- Install (setup.sh, only if missing): `sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice` — this also gives
  the Kokoro voice CodeReel uses for `--voice kokoro`.
- Output goes to the job; Concat trims it to the shot.
- Image-generation styles need the kit's image backend; without one, pick a pure-code style.
- **Limit (honest):** CodeReel renders the style's own demo at the platform size; it does not yet write a new
  per-story page in the style.
