#!/usr/bin/env bash
# Exact kit commands for this job (written by CodeReel; dry run = not executed).
set -euo pipefail

# s01 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s01 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s01/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s01)
(cd ./jobs/dry-mode4/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s01 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s01 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s01 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s01)

# s02 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s02 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s02 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s02/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s02 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s02)
(cd ./jobs/dry-mode4/work/stickman/s02 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s02 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s02 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s02 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s02 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s02)

# s03 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s03 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s03 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s03/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s03 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s03)
(cd ./jobs/dry-mode4/work/stickman/s03 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s03 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s03 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s03 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s03 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s03)

# s04 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s04 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s04 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s04/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s04 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s04)
(cd ./jobs/dry-mode4/work/stickman/s04 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s04 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s04 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s04 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s04 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s04)

# s05 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s05 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s05/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s05)
(cd ./jobs/dry-mode4/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s05 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s05 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s05 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s05)

# s06 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s06 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s06 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s06/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s06 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s06)
(cd ./jobs/dry-mode4/work/stickman/s06 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s06 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s06 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s06 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s06 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s06)

# s07 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s07 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s07 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s07/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s07 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s07)
(cd ./jobs/dry-mode4/work/stickman/s07 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s07 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s07 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s07 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s07 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s07)

# s08 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s08 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s08 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s08/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s08 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s08)
(cd ./jobs/dry-mode4/work/stickman/s08 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s08 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s08 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s08 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s08 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s08)

# s09 — stickman · B1  (B-style B1 project 9:16; narration + Whisper captions from the job; approve waits for the user)
(cd ./jobs/dry-mode4 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs init ./jobs/dry-mode4/work/stickman/s09 --style B1 --ratio 9:16)
(cd ./jobs/dry-mode4/work/stickman/s09 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs captions ./jobs/dry-mode4/subs/words_stickman.json ./jobs/dry-mode4/work/stickman/s09/captions.json)
(cd ./jobs/dry-mode4/work/stickman/s09 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs validate ./jobs/dry-mode4/work/stickman/s09)
(cd ./jobs/dry-mode4/work/stickman/s09 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs preview ./jobs/dry-mode4/work/stickman/s09 --seconds 20)
# NEEDS USER: the kit requires a note recording genuine user approval of the preview
# (cd ./jobs/dry-mode4/work/stickman/s09 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs approve ./jobs/dry-mode4/work/stickman/s09 --note '<the user'"'"'s own approval words>')
(cd ./jobs/dry-mode4/work/stickman/s09 && node ./kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs render ./jobs/dry-mode4/work/stickman/s09)
