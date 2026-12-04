# Story Director stage (`codereel story`)

**What:** turns a topic, a story file, a transcript or a URL into `story/story.json` + `story/STORY.md`:
hook (first line), one narration line per shot, and per shot: kit, style, emotion, on-screen words and the reason the
kit was chosen.

**When:** always first. `codereel plan` and `codereel make` call it; `codereel story` runs only this stage.

```bash
codereel story --topic "Why lighthouses still matter" --mode 5 --seconds 60 --job lighthouse
codereel story --story-file my_story.txt --verbatim --job mine      # keep your words exactly
codereel story --transcript-file talk.txt --mode 3 --job talk
codereel story --url https://example.com/article --mode 4 --job article
```

Story files may pin a line to a time with `@12.5 The line text` (seconds); timing keeps those lines there.

**Engines**
- `GEMINI_API_KEY` set → Gemini (`CODEREEL_GEMINI_MODEL`, default `gemini-2.5-flash`) with a JSON response schema that
  fixes the line count for the target length (~2.5 words/s). Three attempts; the one closest to the target is kept.
  HTTP 429/500/503 back off 4 / 10 / 20 s.
- No key, or Gemini fails → offline template (logged as `engine: offline`). It is a fair skeleton, not a researched script.

**Kit choice per shot (mode 5):** keyword rules (characters/feelings → ClaudeAnimationBase, data/type/numbers →
mg-styles-15, history/documents/print → lemo-opuscar, how-to/explainer → stickman) with a rotation so no kit dominates.
Modes 1–4 force one kit; `--style` forces one style.

**Verified:** Gemini and offline scripts for topic, URL, pinned story file and all 5 modes (dry runs in BUILD-LOG).
