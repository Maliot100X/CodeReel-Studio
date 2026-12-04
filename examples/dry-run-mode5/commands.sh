#!/usr/bin/env bash
# Exact kit commands for this job (written by CodeReel; dry run = not executed).
set -euo pipefail

# s01 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode5 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode5/work/stickman/s01 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode5/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode5/subs/words_stickman.json ./jobs/dry-mode5/work/stickman/s01/captions.json)
(cd ./jobs/dry-mode5/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode5/work/stickman/s01)
(cd ./jobs/dry-mode5/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode5/work/stickman/s01 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode5/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode5/work/stickman/s01 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode5/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode5/work/stickman/s01)

# s02 — lemo · halftone-dossier  (style demo at the platform size; trimmed to the shot in Concat; image-gen styles need the kit's image backend)
(cd ./kits/lemo-opuscar && RENDER_SLOTS=1 node core/render/video.mjs styles/halftone-dossier/demo --size 1080x1920 --fps 30 --workers 3 --out ./jobs/dry-mode5/scenes/s02.mp4)

# s03 — cab · clawd  (Clawd acts 'scared'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode5/work/cab/s03 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode5/work/cab/s03 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode5/scenes/s03.mp4)

# s04 — mg · 09-bauhaus  (slice of the style film; 1920x1080, reframed per platform by Concat; Chrome+SwiftShader on CPU)
(cd ./jobs/dry-mode5/work/mg && MG_CHROME=/usr/bin/google-chrome MG_GPU_ARGS='--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox' node --preserve-symlinks --preserve-symlinks-main harness/render.mjs demos/09-bauhaus --w 1920 --h 1080 --fps 30 --from 0.0 --to 5.25 --noaudio --out ./jobs/dry-mode5/scenes/s04.mp4)

# s05 — stickman · B3  (B-style B3 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode5 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode5/work/stickman/s05 --style B3 --ratio 9:16)
(cd ./jobs/dry-mode5/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode5/subs/words_stickman.json ./jobs/dry-mode5/work/stickman/s05/captions.json)
(cd ./jobs/dry-mode5/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode5/work/stickman/s05)
(cd ./jobs/dry-mode5/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode5/work/stickman/s05 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode5/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode5/work/stickman/s05 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode5/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode5/work/stickman/s05)

# s06 — lemo · comic-history  (style demo at the platform size; trimmed to the shot in Concat; image-gen styles need the kit's image backend)
(cd ./kits/lemo-opuscar && RENDER_SLOTS=1 node core/render/video.mjs styles/comic-history/demo --size 1080x1920 --fps 30 --workers 3 --out ./jobs/dry-mode5/scenes/s06.mp4)

# s07 — cab · clawd  (Clawd acts 'scared'; 1920x1080 canvas (reframed by Concat); ~20 s/frame/worker on CPU)
(cd ./jobs/dry-mode5/work/cab/s07 && node render.mjs --frames --workers=4 --soft-gl --fps=12)
(cd ./jobs/dry-mode5/work/cab/s07 && node render.mjs --encode --fps=12 --out=./jobs/dry-mode5/scenes/s07.mp4)

# s08 — mg · 10-synthwave  (slice of the style film; 1920x1080, reframed per platform by Concat; Chrome+SwiftShader on CPU)
(cd ./jobs/dry-mode5/work/mg && MG_CHROME=/usr/bin/google-chrome MG_GPU_ARGS='--use-angle=swiftshader --enable-unsafe-swiftshader --no-sandbox' node --preserve-symlinks --preserve-symlinks-main harness/render.mjs demos/10-synthwave --w 1920 --h 1080 --fps 30 --from 0.0 --to 4.85 --noaudio --out ./jobs/dry-mode5/scenes/s08.mp4)

# s09 — lemo · caption-news  (style demo at the platform size; trimmed to the shot in Concat; image-gen styles need the kit's image backend)
(cd ./kits/lemo-opuscar && RENDER_SLOTS=1 node core/render/video.mjs styles/caption-news/demo --size 1080x1920 --fps 30 --workers 3 --out ./jobs/dry-mode5/scenes/s09.mp4)
