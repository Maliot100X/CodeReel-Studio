# Repo metadata recommendations — CodeReel Studio

Prepared **4 December 2026, Europe/Skopje (UTC+1)** from official GitHub Trending, Topics and API evidence in `KEYWORD-RESEARCH.md`. Nothing in this file has been pushed to GitHub.

**Status:** `https://github.com/Maliot100X/CodeReel-Studio` was checked with an unauthenticated REST GET on 4 December 2026 and returned **404**. The repository was **not** created in this research pass (pending the owner's explicit Proceed). If it is created later, use the About text and topics below as-is, or `gh repo edit` if a weaker draft was published first.

---

## 1. Recommended name

### Pick: `CodeReel-Studio`

Proposed URL: https://github.com/Maliot100X/CodeReel-Studio

**Why this name**

- It is the product brand the owner already chose ("CodeReel Studio"), which will be used in skills, docs and credits. Changing the GitHub name away from the brand would split searchers.
- A hyphenated GitHub name stays readable and matches common 2026 naming (`stitch-skills`, `last30days-skill`, `video-shotcraft`) without stuffing a slogan into the slug.
- **Availability under the owner:** `GET https://api.github.com/repos/Maliot100X/CodeReel-Studio` -> **404** (also 404 for `CodeReel`, `CodeReelStudio`, `codereel-studio`, `OpenReelStudio`). Checked 4 December 2026, Europe/Skopje.
- **No famous collision:** GitHub Search `CodeReel-Studio in:name` / `codereel-studio in:name` only found [anjanisharma62009-png/codereel-studio](https://github.com/anjanisharma62009-png/codereel-studio) at **0** stars (empty). GitHub repo names are case-insensitive, so this is the same slug space; a zero-star empty repo is not a famous project.
- Bare `CodeReel` is weaker: [eddiejaoude/CodeReel](https://github.com/eddiejaoude/CodeReel) exists at **51** stars ("Bring your code to life in your content") plus a 1-star hackathon project. Not famous, but enough to confuse search for the exact token `CodeReel`.

### Other options (8)

| Name | Maliot100X | Global collision (GitHub Search, 4 Dec 2026) | Verdict |
|---|---|---|---|
| **CodeReel-Studio** | 404 | Only a 0-star empty repo | **Recommended** |
| CodeReelStudio | 404 | **No matches** | Strong backup; slightly less readable |
| OpenReelStudio | 404 | **No matches** | Unique, but drops the CodeReel brand |
| GrokReel | 404 | **No matches** | Unique and on-trend (orca / OpenMausBot), but too narrow and hides "video/studio" |
| CodeReel | 404 | eddiejaoude/CodeReel **51** stars; NathanPickard/codereel **1** star | Avoid as the primary slug |
| StoryReel | 404 | Several 0-3 star tools with the same idea | Available but weaker brand + mild collisions |
| AgentReel | 404 | Several 0-3 star "agent video" experiments | Same |
| MixReel / FilmAgent / MotionReel / StoryDirector / RenderReel / ShortsFactory / FacelessStudio / AutoClipStudio | 404 | Only tiny or empty repos (where the search finished) | Usable, but either generic or too close to AutoClip |

Not finished (Search API secondary rate limit): PromptToReel, CodeToFilm, OneClickReel, AgentShorts, ScriptToShorts, OpenStoryReel, ShortsAgent, FacelessReel. Their `Maliot100X/<name>` URLs were 404; global uniqueness is unverified. Do not switch to these without a fresh collision search.

---

## 2. Recommended GitHub About description

**348 / 350 characters** (GitHub's About limit). Built from the section-A keyword set in `KEYWORD-RESEARCH.md`, written as sentences that still describe *this* project (one-click topic -> 1-minute script -> code-animation modes -> TTS / Whisper / CapCut-style edit -> TikTok / Shorts / Reels, no GPU, Grok Bot + AI agents).

```
Open-source one-click storytelling video generator for Grok Bot and AI agents. Automate faceless AI video generation: an LLM turns a topic into a 1-minute script; agent skills render motion-graphics and Claude Code animation; free TTS, Whisper subtitles, CapCut-style FFmpeg video editing export TikTok, YouTube Shorts & Reels. No GPU. Local-first.
```

Keywords worked in naturally (not as a comma list): open-source, one-click, storytelling video generator, Grok Bot, AI agents, automate, faceless, AI video generation, LLM, topic, 1-minute script, agent skills, motion-graphics, Claude Code, animation, TTS, Whisper, subtitles, CapCut-style, FFmpeg, video editing, TikTok, YouTube Shorts, Reels, No GPU, local-first.

Left out of the 350-character cap on purpose: MCP (no confirmed MCP server yet), Remotion/Manim (we don't ship them), "heretic"/trading/GTA and other off-product trending terms.

---

## 3. Up to 20 GitHub topics

GitHub's limit is 20 lowercase-hyphen topics. This set is the **highest official topic counts** that still honestly describe CodeReel, checked on [GitHub Topics](https://github.com/topics) on 4 December 2026. `mcp` (142,135) and `claude` (79,088) were considered and dropped: MCP is not a confirmed product surface, and `claude-code` already covers the kit ecosystem more precisely than generic `claude`. Lower-volume exact-fit tags (`grok-bot`, `faceless-video`, `programmatic-video`) are covered in the About text instead.

1. `ai-agents` — 401,579 public repos on [github.com/topics/ai-agents](https://github.com/topics/ai-agents) (4 Dec 2026). Teammate agents (Story Director, Render QA) and an agent-driven pipeline.
2. `llm` — 206,592 public repos on [github.com/topics/llm](https://github.com/topics/llm) (4 Dec 2026). Story Director uses an LLM to research a topic into a 1-minute script.
3. `claude-code` — 140,907 public repos on [github.com/topics/claude-code](https://github.com/topics/claude-code) (4 Dec 2026). Modes 3-4 wrap official Claude Code film/stickman skill kits (lemo-opuscar, stickman-video-director).
4. `automation` — 124,001 public repos on [github.com/topics/automation](https://github.com/topics/automation) (4 Dec 2026). One-click topic-to-published-file pipeline.
5. `agent-skills` — 54,180 public repos on [github.com/topics/agent-skills](https://github.com/topics/agent-skills) (4 Dec 2026). Ships SKILL.md files for the studio bot and both teammates.
6. `animation` — 23,518 public repos on [github.com/topics/animation](https://github.com/topics/animation) (4 Dec 2026). Videos are made in code (motion graphics, cartoons, 99 film styles, stickman), not a video model.
7. `ffmpeg` — 22,723 public repos on [github.com/topics/ffmpeg](https://github.com/topics/ffmpeg) (4 Dec 2026). Concat and the FFmpeg fallback perform the edit, mux, crops and loudnorm.
8. `whisper` — 15,359 public repos on [github.com/topics/whisper](https://github.com/topics/whisper) (4 Dec 2026). faster-whisper word timings and burned subtitles.
9. `tts` — 11,301 public repos on [github.com/topics/tts](https://github.com/topics/tts) (4 Dec 2026). Free Kokoro, edge-tts and Gemini TTS (optional user keys).
10. `video-generation` — 6,447 public repos on [github.com/topics/video-generation](https://github.com/topics/video-generation) (4 Dec 2026). End-to-end generation of a finished short from a topic.
11. `video-editing` — 5,455 public repos on [github.com/topics/video-editing](https://github.com/topics/video-editing) (4 Dec 2026). jub0t/Concat editing pass (open-source CapCut alternative) plus FFmpeg fallback.
12. `subtitles` — 5,434 public repos on [github.com/topics/subtitles](https://github.com/topics/subtitles) (4 Dec 2026). Whisper-aligned captions, SRT and burn-in.
13. `tiktok` — 5,185 public repos on [github.com/topics/tiktok](https://github.com/topics/tiktok) (4 Dec 2026). Official 9:16 TikTok crop/export.
14. `grok` — 4,314 public repos on [github.com/topics/grok](https://github.com/topics/grok) (4 Dec 2026). Built to run as a Grok Bot (owner: Maliot100X / @CLAWRENAi).
15. `ai-video` — 4,209 public repos on [github.com/topics/ai-video](https://github.com/topics/ai-video) (4 Dec 2026). AI-assisted, code-rendered short-form video studio.
16. `storytelling` — 2,442 public repos on [github.com/topics/storytelling](https://github.com/topics/storytelling) (4 Dec 2026). Researched narrative script and shot list, not clip-only repurposing.
17. `video-editor` — 2,328 public repos on [github.com/topics/video-editor](https://github.com/topics/video-editor) (4 Dec 2026). Concat non-linear edit in the pipeline.
18. `motion-graphics` — 2,109 public repos on [github.com/topics/motion-graphics](https://github.com/topics/motion-graphics) (4 Dec 2026). Mode 1 is mg-styles-15 motion graphics / 3D.
19. `youtube-shorts` — 1,726 public repos on [github.com/topics/youtube-shorts](https://github.com/topics/youtube-shorts) (4 Dec 2026). Official YouTube Shorts crop/export.
20. `instagram-reels` — 784 public repos on [github.com/topics/instagram-reels](https://github.com/topics/instagram-reels) (4 Dec 2026). Official Instagram Reels crop/export.

CLI when the repo exists (do not run until Proceed):

```bash
gh repo edit Maliot100X/CodeReel-Studio --add-topic ai-agents llm claude-code automation agent-skills animation ffmpeg whisper tts video-generation video-editing subtitles tiktok grok ai-video storytelling video-editor motion-graphics youtube-shorts instagram-reels
```

---

## 4. Social hashtags (X / TikTok)

Primary (use a short subset per post, not all at once):

`#CodeReel` `#CodeReelStudio` `#AIAgents` `#AgentSkills` `#Grok` `#GrokBot` `#ClaudeCode` `#AIVideo` `#FacelessVideo` `#YouTubeShorts` `#TikTok` `#InstagramReels` `#Storytelling` `#MotionGraphics` `#TTS` `#Whisper` `#FFmpeg` `#VideoEditing` `#CapCutAlternative` `#OpenSource` `#LocalFirst` `#NoGPU` `#OneClick` `#Automation`

Optional secondary: `#LLM` `#Shorts` `#TextToVideo` `#ProgrammaticVideo` `#Stickman` `#FilmStyles`

Do not hashtag off-product trending terms (Bitcoin, Lean, GTA VI, "heretic") just for reach.

---

## 5. SEO-optimized README intro and H2 outline

Draft intro paragraph (for the future README, not published here):

> **CodeReel Studio** is an open-source, one-click storytelling video generator for Grok Bot and AI agents. Give it a topic, a story, a transcript or a URL. An LLM researches a 1-minute script; agent skills then render the film in code — motion graphics, hand-painted cartoons, 99 Claude Code film styles, stickman explainers, or Mix-all — with free TTS, Whisper subtitles and a CapCut-style FFmpeg / Concat editing pass. Export faceless TikTok, YouTube Shorts, Instagram Reels and Facebook crops. No GPU and no video model. Local-first automation, with a Render QA gate before you publish.

Suggested H2 section list (keywords in headings, no stuffing):

1. Why CodeReel — one-click storytelling video, no GPU
2. How it works — topic to 1-minute script to finished short
3. Five animation modes — motion graphics, cartoons, 99 film styles, stickman, Mix-all
4. Voice, subtitles and editing — free TTS, Whisper captions, Concat (CapCut alternative) and FFmpeg
5. Platform exports — TikTok, YouTube Shorts, Instagram Reels and Facebook
6. Built for Grok Bot and AI agents — Story Director, Render QA, agent skills
7. Quick start
8. Project layout and CLI
9. Credits and related projects (link `VIRAL-REPOS.txt` and CREDITS.md)
10. License

---

## 6. Draft commands (not run)

Empty public repo only, no code, no README, no push — for when the owner says Proceed:

```bash
gh repo view Maliot100X/CodeReel-Studio && echo "ALREADY EXISTS" && exit 1
# must fail (404) before create
gh repo create Maliot100X/CodeReel-Studio --public --description 'Open-source one-click storytelling video generator for Grok Bot and AI agents. Automate faceless AI video generation: an LLM turns a topic into a 1-minute script; agent skills render motion-graphics and Claude Code animation; free TTS, Whisper subtitles, CapCut-style FFmpeg video editing export TikTok, YouTube Shorts & Reels. No GPU. Local-first.'
gh repo edit Maliot100X/CodeReel-Studio --add-topic ai-agents llm claude-code automation agent-skills animation ffmpeg whisper tts video-generation video-editing subtitles tiktok grok ai-video storytelling video-editor motion-graphics youtube-shorts instagram-reels
gh repo view Maliot100X/CodeReel-Studio --json name,description,repositoryTopics,visibility,url
```
