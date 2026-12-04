# ClaudeAnimationBase in CodeReel (mode 2)

- **Usage guide:** [docs/tools/ClaudeAnimationBase.md](../../docs/tools/ClaudeAnimationBase.md) · adapter `codereel/kits/cab.py`
- **Install:** [install.sh](install.sh) (`npm install`) · original log [SETUP-LOG.md](SETUP-LOG.md)
- **Local changes:** [local-changes.patch](local-changes.patch) — `render.mjs` page `goto` timeout 0 (software GL is slow to load).
- **Scripts:** `scripts/cab-watch.sh` (watched the long CPU frame render).
- **Render:** `node render.mjs --frames --workers=4 --soft-gl --fps=24` then `node render.mjs --encode --fps=24 --out=...` (~20 s/frame/worker on CPU).
- **Films + commands:** [EXAMPLES.md](EXAMPLES.md). Clawd is an Anthropic character/mark.
