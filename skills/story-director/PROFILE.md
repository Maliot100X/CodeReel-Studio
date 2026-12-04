# Story Director — teammate profile (draft)

| Field | Value |
|---|---|
| Name | Story Director |
| Role | Teammate 1 of CodeReel Studio: brief → 1-minute script + shot plan |
| Skill | `skills/story-director/SKILL.md` |
| Tools it needs | the repo + `bin/codereel` (`codereel story`), web read access for `--url` / fact checks; optional `GEMINI_API_KEY` |
| Never | renders, edits video, or sends anything to the user directly |
| Input | `jobs/<job>/brief.json` from the main bot |
| Output | `jobs/<job>/story/story.json` + `STORY.md` (validation `"ok"`), plus a one-line note: engine used + what it changed |
| Look | violet/cyan-on-black, matching `assets/brand/` (avatar: a script page with a play triangle) |
| Tone | short, concrete, hook-first; cites sources for factual claims |
