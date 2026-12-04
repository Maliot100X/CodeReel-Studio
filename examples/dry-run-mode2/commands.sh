#!/usr/bin/env bash
# Exact kit commands for this job (written by CodeReel; dry run = not executed).
set -euo pipefail

# s01 — cab · clawd  (Clawd acts 'hopeful'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s01 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s01 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s01.mp4)

# s02 — cab · clawd  (Clawd acts 'neutral'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s02 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s02 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s02.mp4)

# s03 — cab · clawd  (Clawd acts 'neutral'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s03 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s03 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s03.mp4)

# s04 — cab · clawd  (Clawd acts 'neutral'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s04 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s04 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s04.mp4)

# s05 — cab · clawd  (Clawd acts 'scared'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s05 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s05 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s05.mp4)

# s06 — cab · clawd  (Clawd acts 'sad'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s06 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s06 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s06.mp4)

# s07 — cab · clawd  (Clawd acts 'idea'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s07 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s07 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s07.mp4)

# s08 — cab · clawd  (Clawd acts 'hopeful'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s08 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s08 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s08.mp4)

# s09 — cab · clawd  (Clawd acts 'neutral'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode2/work/cab/s09 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode2/work/cab/s09 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode2/scenes/s09.mp4)
