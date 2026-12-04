# Mode 2 — ClaudeAnimationBase (Clawd character animation)

**Upstream:** [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) (MIT), pinned `0ac8bf2`.
Hand-painted (p5.brush) character acting with Clawd: `feel(emotion)`, `shots([...])`, brush wipes. Clawd is an
Anthropic character/mark — see THIRD-PARTY-NOTICES.md.

**When:** mode 2, and in mode 5 for feelings, people, "I/you" lines and story beats.

**What CodeReel writes (job only):** `jobs/<job>/work/cab/<shot>/` with symlinks to `render.mjs`, `node_modules`,
`src/core.js`, `clawd.js`, `timeline.js`, `sheets.js`, plus the job's own `src/config.js` (shot duration), a scene
`src/scenes/<shot>.js` where Clawd acts the shot's emotion, and a `studio.html` pointing at it.

```bash
cd jobs/<job>/work/cab/<shot>
node render.mjs --frames --workers=4 --soft-gl --fps=12
node render.mjs --encode --fps=12 --out=jobs/<job>/scenes/<shot>.mp4
```

- Canvas is fixed 1920×1080; Concat reframes it for 9:16.
- CPU cost ≈ 20 s per frame per worker with `--soft-gl`, so CodeReel renders "on twos" (12 fps) and keeps shots short.
- **Limit (honest):** the generated scene template has not been render-verified end to end in this build (no new
  videos were allowed); the kit's own demo is verified (gallery).
