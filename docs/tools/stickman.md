# Mode 4 — stickman-video-director (Code Engine, B-styles)

**Upstream:** [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) (MIT), pinned `c39778a`.
Its README links [@AveryRunsAI](https://x.com/AveryRunsAI).

**When:** mode 4, and in mode 5 for how-to, explainer and step-by-step lines.

```bash
AP=kits/stickman-video-director/skills/directing-stickman-videos/scripts/autopilot.mjs
node $AP init jobs/<job>/work/stickman/<shot> --style B1 --ratio 9:16
node $AP captions jobs/<job>/subs/words_stickman.json jobs/<job>/work/stickman/<shot>/captions.json
node $AP validate jobs/<job>/work/stickman/<shot>
node $AP preview  jobs/<job>/work/stickman/<shot> --seconds 20
node $AP approve  jobs/<job>/work/stickman/<shot> --note "<the user's own approval words>"   # NEEDS USER
node $AP render   jobs/<job>/work/stickman/<shot>
```

- The kit's **approve** step requires a note recording a genuine user approval. CodeReel never fakes it: the line is
  written commented-out with `NEEDS USER`, and the bot asks the user after showing the preview.
- B-styles B1–B9 run in code. A-styles (Google Flow video) need a signed-in browser and are not automated.
- **Limit (honest):** the captions step expects `subs/words_stickman.json`; the align stage does not write that file
  yet (convert `subs/words.json` to the kit's format first).
