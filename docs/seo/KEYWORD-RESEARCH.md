# Keyword research — CodeReel Studio

Research window: **today (4 December 2026)**, **this week**, and **the last two weeks** (from 20 November 2026). All times below are **4 December 2026, Europe/Skopje (UTC+1)**, unless a source timestamp is in UTC (then converted).

This file ranks keywords from **official GitHub evidence**, then recommends how they should appear in the repo name, About description, topics and hashtags. It covers **all GitHub Trending topics**, not only video.

## Limits (read this first)

GitHub **does not publish search-volume numbers**. There is no official "most searched keyword" report. Everything here is **inferred**, not claimed as search volume:

- Official placement and star-gain figures on [github.com/trending](https://github.com/trending) (daily / [weekly](https://github.com/trending?since=weekly) / [monthly](https://github.com/trending?since=monthly), plus Python and TypeScript filters). HTML snapshots were downloaded **20:34–20:35, 4 December 2026, Europe/Skopje**.
- Official public-repository counts on [GitHub Topics](https://github.com/topics) pages, fetched the same evening. These count **repos tagged with a topic**, not queries typed into the search box.
- Official GitHub REST and Search API star counts, creation dates and descriptions, fetched via `gh` as Maliot100X on **2026-12-04, Europe/Skopje**. Star totals are a snapshot, not a search-volume figure.
- Supporting public signals (Hacker News / X recaps) are labelled as such and were **not** used as star counts.

Third-party dashboards (GitStock, GitTrend, GitRank, MCP Harbor, BitSky, TopAIRepos, GitNova) were used only as **leads**. Every repo and star number in the deliverables was **re-checked** against GitHub's own pages or API. Unverified third-party totals were dropped (for example an MCP Harbor "rea / 488,736 stars" figure was **not** confirmed on the GitHub API and is not used).

Topic slugs that **do not exist** on GitHub (HTTP 404 on 4 December 2026): `text-to-video`, `capcut`, `cap-cut`, `capcut-alternative`. Close official slugs that do exist: `text-to-video-generation` (129 public repos), `texttovideo` (13), `video-editing` (5,455), `opusclip` (10). Prefer those, or put "CapCut" / "text-to-video" in the About text rather than as a topic.

Google Trends was **not** independently exported in this run (no official Google Trends snapshot saved). Treat any "Google search volume" claim as unavailable.

Name-collision searches for a few late candidates (`PromptToReel`, `CodeToFilm`, `OneClickReel`, `AgentShorts`, `ScriptToShorts`, `OpenStoryReel`, `ShortsAgent`, `FacelessReel`) hit a GitHub Search **secondary rate limit** and were **not** finished. `Maliot100X/<name>` 404 checks for those names did complete.

`HBAI-Ltd/Toonflow-app` timed out on REST GET; an earlier official Search API hit the same day listed **23,685** stars and is footnoted, not treated as a REST snapshot.

The empty public GitHub repo was **not** created in this research pass. Earlier project instruction was to prepare name, description, topics and the related-repos text, and to wait for an explicit **Proceed** before publishing.
## A. Highest-volume keywords across *everything* trending

Ranked by a mix of (1) official topic scale, (2) official trending presence and star gains today / this week / this month, and (3) whether the term is honest for CodeReel. The "topic count" column is **public repos tagged with that topic** on 4 December 2026, not search volume.

### 1. AI agents / agentic

- **Why it's hot:** Largest relevant topic in this research set, and the weekly/monthly lists are dominated by agent runtimes and agent skills.
- **Evidence:** Topic [`ai-agents`](https://github.com/topics/ai-agents) 401,579 public repos; [`ai-agent`](https://github.com/topics/ai-agent) 54,135; [`agentic-ai`](https://github.com/topics/agentic-ai) 31,709 (topic pages, 4 Dec 2026). This week: [stablyai/orca](https://github.com/stablyai/orca) **+14,192** this week, 156,252 stars (REST, 2026-12-04) — About text names "Claude Code, Grok, Agy, Codex". Today: [andrewyng/openworker](https://github.com/andrewyng/openworker) **+291** today, 20,330 stars; [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) **+212** today, 124,979 stars. Official lists: [trending daily](https://github.com/trending), [trending weekly](https://github.com/trending?since=weekly).
- **Timeframe:** Today, this week, and topic scale (ongoing).
- **Honest fit:** Yes — Story Director + Render QA teammates and an agent-driven studio.

### 2. Agent skills / skills

- **Why it's hot:** The #1 daily repo and several monthly leaders are *skills* repositories.
- **Evidence:** Today #1: [mattpocock/skills](https://github.com/mattpocock/skills) **+743** today, 339,371 stars. This week: [obra/superpowers](https://github.com/obra/superpowers) **+6,302** this week, 332,760 stars; [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) **+2,852** this week, 16,435 stars. This month: [anthropics/skills](https://github.com/anthropics/skills) **+17,590** this month, 204,351 stars; [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 158,709 stars. Topic [`agent-skills`](https://github.com/topics/agent-skills) 54,180 public repos. Official lists: [trending](https://github.com/trending), [monthly](https://github.com/trending?since=monthly).
- **Timeframe:** Today, this week, this month.
- **Honest fit:** Yes — the bot ships SKILL.md files; modes wrap animation skill kits.

### 3. Claude Code

- **Why it's hot:** Highest-velocity *product* keyword on weekly/monthly trending after generic "skills". Viral video tools all tag it.
- **Evidence:** Topic [`claude-code`](https://github.com/topics/claude-code) 140,907; [`claude`](https://github.com/topics/claude) 79,088. This week #3: [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) **+10,237** this week / **+28,887** this month, 35,207 stars. This month: [pingdotgg/t3code](https://github.com/pingdotgg/t3code) **+45,414** this month, 89,344 stars. Adjacent video (REST, 2026-12-04): AutoClip, HyperFrames, lemo-opuscar, video-shotcraft and stickman-video-director all use the `claude-code` topic.
- **Timeframe:** This week and this month; adjacent video all year.
- **Honest fit:** Yes, with care — modes 3–4 *are* Claude Code film/stickman kits. The host bot is Grok Bot, so the About text should say "Grok Bot and Claude Code animation skills", not "a Claude Code app".

### 4. MCP (Model Context Protocol)

- **Why it's hot:** A 142k-repo topic; several trending tools are MCP servers for coding agents.
- **Evidence:** Topic [`mcp`](https://github.com/topics/mcp) 142,135. Today: [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) **+156** today, 60,547 stars. This month: [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) **+9,538** this month, 14,233 stars (FFmpeg tools for coding agents). This week #4 overall: [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) is described as a "local-first AI clipping & MCP server", **+4,778** this week, 22,032 stars.
- **Timeframe:** Today, this week, this month.
- **Honest fit:** **Partial.** Adjacent viral tools use MCP; CodeReel's architecture (as of this research) is a CLI + Grok Bot skills, not a confirmed MCP server. Keep MCP out of the 20-topic set until that surface exists. It may appear in README "related work".

### 5. LLM

- **Why it's hot:** Second-largest topic in this set; weekly #2 is an LLM-modification tool; vLLM stays on Python daily trending.
- **Evidence:** Topic [`llm`](https://github.com/topics/llm) 206,592. This week #2: [p-e-w/heretic](https://github.com/p-e-w/heretic) **+2,043** this week / **+6,410** this month, 45,450 stars. Python daily: [vllm-project/vllm](https://github.com/vllm-project/vllm) 98,208 stars, **+88** today ([Python trending](https://github.com/trending/python)).
- **Timeframe:** Today and this week; topic scale ongoing.
- **Honest fit:** Yes — scripts are LLM-researched. Don't pretend the product is an LLM runtime.

### 6. Automation

- **Why it's hot:** Broad, high-scale topic. "One-click" agent fleets and automated video workflows are how it shows up this month.
- **Evidence:** Topic [`automation`](https://github.com/topics/automation) 124,001. [stablyai/orca](https://github.com/stablyai/orca) lists `automation` among its topics and gained **+14,192** this week / **+41,464** this month (also [TypeScript monthly trending](https://github.com/trending/typescript?since=monthly) #18). [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) 147,554 stars — official description: generate HD short videos from a topic or keyword with an "automated AI workflow" / "一键".
- **Timeframe:** This week and this month; evergreen topic.
- **Honest fit:** Yes — one-click topic-to-file automation.

### 7. Grok / Grok Bot

- **Why it's hot:** Smaller topic than Claude Code, but **this week's fastest TypeScript / overall gainer** names Grok in its About text and topics. A monthly trending bot is positioned as a Grok Bot alternative.
- **Evidence:** Topics [`grok`](https://github.com/topics/grok) 4,314 and [`grok-bot`](https://github.com/topics/grok-bot) 502. [stablyai/orca](https://github.com/stablyai/orca): "Claude Code, **Grok**, Agy, Codex"; topics include `grok-bot`; **+14,192** this week, 156,252 stars. This month: [milind-soni/OpenMausBot](https://github.com/milind-soni/OpenMausBot) "Open-source **Grok Bot** alternative", **+18,938** this month, 30,568 stars. External (not a star count): 4 December recaps also discussed Grok Bot 1.0 on X / Latent Space.
- **Timeframe:** This week and this month.
- **Honest fit:** Yes, first-class. The product *is* a Grok Bot studio. Prefer the higher-volume topic `grok`; keep the words "Grok Bot" in the About text.

### 8. YouTube Shorts, TikTok, Instagram Reels / faceless video

- **Why it's hot:** The only video repo on official **all-languages weekly** trending this week, plus a 147k-star "topic → short video" category leader.
- **Evidence:** Topics [`tiktok`](https://github.com/topics/tiktok) 5,185; [`youtube-shorts`](https://github.com/topics/youtube-shorts) 1,726; [`instagram-reels`](https://github.com/topics/instagram-reels) 784; [`faceless-video`](https://github.com/topics/faceless-video) 131; [`faceless-youtube`](https://github.com/topics/faceless-youtube) 101. Weekly #4 overall: [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) **+4,778** this week, 22,032 stars — OpusClip alternative for TikTok, Reels and YouTube Shorts (official weekly: [github.com/trending?since=weekly](https://github.com/trending?since=weekly)). [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) 147,554 stars (REST). A CodeReel mode kit: [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) 9,912 stars — faceless YouTube, Shorts and TikTok.
- **Timeframe:** This week (AutoClip); ongoing category (MoneyPrinterTurbo, stickman).
- **Honest fit:** Yes — these are the export targets.

### 9. Video editing / CapCut / OpusClip alternative / FFmpeg

- **Why it's hot:** "Open-source alternative to a paid editor" is the winning About pattern this week. FFmpeg-for-agents is a monthly trending skill. There is **no** official `capcut` topic (404).
- **Evidence:** Topics [`ffmpeg`](https://github.com/topics/ffmpeg) 22,723; [`video-editing`](https://github.com/topics/video-editing) 5,455; [`video-editor`](https://github.com/topics/video-editor) 2,328. [jub0t/Concat](https://github.com/jub0t/Concat) 24,620 stars — official description: "The open-source CapCut alternative." [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) "open-source OpusClip alternative". Monthly: [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) **+9,538** this month, 14,233 stars. Today TypeScript: [Hao0321/Editkin](https://github.com/Hao0321/Editkin) **+116** today, 723 stars (local-first video editor).
- **Timeframe:** Today, this week, this month.
- **Honest fit:** Yes — Concat is in the CodeReel pipeline; FFmpeg is the fallback editor. Write "CapCut-style" in the About text.

### 10. AI video / video generation / motion graphics / animation / programmatic video

- **Why it's hot:** Code-made video (no video model) and agentic video studios are the adjacent category leaders, even when they are not on the all-languages daily list today.
- **Evidence:** Topics [`animation`](https://github.com/topics/animation) 23,518; [`video-generation`](https://github.com/topics/video-generation) 6,447; [`ai-video`](https://github.com/topics/ai-video) 4,209; [`motion-graphics`](https://github.com/topics/motion-graphics) 2,109; [`programmatic-video`](https://github.com/topics/programmatic-video) 144; [`text-to-video-generation`](https://github.com/topics/text-to-video-generation) 129 (`text-to-video` is a 404). REST snapshots, 2026-12-04: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) 95,800 stars (HTML→MP4, Claude Code, motion graphics); [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) 85,539 stars (agentic video production); [remotion-dev/remotion](https://github.com/remotion-dev/remotion) 77,628 stars; [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) 25,424 stars (99 film styles, no video model — a CodeReel mode); [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) 24,849 stars, **+8,238** this month on [TypeScript monthly trending](https://github.com/trending/typescript?since=monthly). Today/this week: [ManimCommunity/manim](https://github.com/ManimCommunity/manim) **+104** today / **+457** this week, 43,442 stars, official [Python trending](https://github.com/trending/python) and [Python weekly](https://github.com/trending/python?since=weekly).
- **Timeframe:** Today (Manim), this month (video-shotcraft), ongoing category leaders.
- **Honest fit:** Yes — CodeReel's point is code-animation modes, no GPU video model.

### 11. TTS / Whisper / subtitles

- **Why it's hot:** Voice and captions are how short-form pipelines finish; a local ElevenLabs alternative is now a 100k+ star project; a multilingual TTS repo is on Python weekly trending.
- **Evidence:** Topics [`whisper`](https://github.com/topics/whisper) 15,359; [`tts`](https://github.com/topics/tts) 11,301; [`subtitles`](https://github.com/topics/subtitles) 5,434; [`edge-tts`](https://github.com/topics/edge-tts) 872; [`kokoro`](https://github.com/topics/kokoro) 855. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) 122,722 stars — "fully-local ElevenLabs alternative". Python weekly: [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) **+745** this week, 17,744 stars. AutoClip's official topics include `whisper` and `subtitles`.
- **Timeframe:** This week (OmniVoice); ongoing (VoiceStudio, AutoClip).
- **Honest fit:** Yes — Kokoro, edge-tts, Gemini TTS, Whisper captions.

### 12. Local-first / no GPU / open-source alternative

- **Why it's hot:** The *phrase* is hotter than the official topic slug. AutoClip, Concat, VoiceStudio, HyperFrames and MoneyPrinterTurbo all sell local / free / no subscription.
- **Evidence:** Topic [`open-source-alternative`](https://github.com/topics/open-source-alternative) is only 156 public repos — too small to spend a topic slot on. AutoClip: "local-first … zero subscriptions". Concat: "open-source CapCut alternative". CodeReel also runs on CPU (SwiftShader / Cycles CPU) with free tools only.
- **Timeframe:** This week's positioning language.
- **Honest fit:** Yes — put "open-source", "local-first" and "No GPU" in the About text.

### Also trending, but do *not* stuff into our About text

These are real official-trending keywords in this window and are credited in `VIRAL-REPOS.txt`, but they would be dishonest or off-product in our description: formal math / Lean ([anthropics/formal-math](https://github.com/anthropics/formal-math), weekly #1, **+757** this week, 1,893 stars), Bitcoin, secrets management, social-account OSINT (Sherlock, **+25,668** this month), stock-analysis, trading skills, uncensored LLM "heretic/abliteration", browser engines (Ladybird), and GTA VI / console-emulation trackers that led *new-repo* stars in the last 14 days.
## B. Core keywords (use these in the name, About text and topics)

These should appear **naturally** in the recommended About paragraph and in the 20 topics. Evidence is in section A.

1. **storytelling video generator** — product category; topic `storytelling` (2,442).
2. **one-click** — MoneyPrinterTurbo / AutoClip "一键出片" pattern.
3. **Grok Bot / Grok** — product host; orca + OpenMausBot evidence.
4. **AI agents / agent skills** — highest-volume honest pair.
5. **LLM** — script research.
6. **Claude Code animation** — truthful for modes 3–4 kits.
7. **faceless** + **AI video generation** — category + `ai-video` / `video-generation`.
8. **motion graphics** + **animation** — mode 1 and the code-made-film category.
9. **TTS**, **Whisper**, **subtitles** — the free voice/caption stack.
10. **CapCut-style FFmpeg video editing** — Concat + FFmpeg; "CapCut" belongs in prose, not as a 404 topic.
11. **TikTok**, **YouTube Shorts**, **Reels** — export platforms.
12. **No GPU**, **local-first**, **open-source** — positioning, not topic slots.

## C. Secondary keywords (README, leftover topic slots, hashtags)

| Term | Topic count (if any) | Why use it | Where |
|---|---|---|---|
| automation | 124,001 | High-volume, truthful | Topic + hashtag |
| ffmpeg | 22,723 | Monthly trending skill; we actually shell out to it | Topic |
| video-editing / video-editor | 5,455 / 2,328 | Concat's own topics | Topics |
| instagram-reels | 784 | Third export; AutoClip tags it | Topic |
| short-video | 732 | Accurate, lower volume than the platform tags | README / hashtag |
| grok-bot | 502 | Exact product class; orca uses this topic | About text, hashtag (topic slot given to higher-volume `grok`) |
| programmatic-video | 144 | Exact technical category, small tag | README |
| faceless-video / faceless-youtube | 131 / 101 | Exact niche, small tag | README / hashtag (the About text already says "faceless") |
| text-to-video-generation | 129 | Official slug; `text-to-video` 404s | README phrasing "topic into … video", not a forced topic |
| kokoro / edge-tts | 855 / 872 | Our free TTS engines | CREDITS / README, not the 20-topic cap |
| manim | 851 | Trending this week, but we do not ship Manim | Do **not** topic-tag unless we add a Manim mode |
| remotion | 2,366 | Huge adjacent ecosystem (HyperFrames calls itself a remotion-alternative; video-shotcraft uses it). CodeReel's renderers are the four kits + Concat, **not** Remotion. | Related-repos file and README "related work" only |
| MCP | 142,135 | Hottest agent plumbing term | Only after we ship an MCP server |
| open-source-alternative | 156 | Weak as a tag, strong as About language | About text |

## D. Long-tail keywords (README headings, examples, hashtags)

Use in H2s and examples, not stuffed into the 350-character About field:

- one-click storytelling video generator
- topic to YouTube Shorts
- faceless TikTok generator
- researched 1-minute script / 60-second voiceover
- Mix-all animation mode
- 99 film styles (lemo-opuscar)
- stickman explainer / stickman-video-director
- mg-styles-15 motion graphics
- ClaudeAnimationBase hand-painted cartoons
- free TTS (Kokoro, edge-tts, Gemini)
- Whisper word-level captions
- CapCut alternative (Concat)
- no video model / no GPU / CPU + SwiftShader
- Render QA gate
- Grok Bot teammate agents
- Instagram Reels and Facebook crops
- local-first open-source studio

## E. How this maps to metadata

See `REPO-METADATA.md` for the recommended repo name **CodeReel-Studio**, the 350-character About text (this keyword set written as sentences), the 20 official topics in volume-and-honesty order, social hashtags, and a README intro + H2 outline. See `VIRAL-REPOS.txt` for the credited repo list intended to live in the public repository.
