# CodeReel Studio — Master plan and repo import plan

Target repo: **github.com/Maliot100X/CodeReel-Studio** (exists, empty). **Nothing is pushed until Phase 5 is approved.**
Rules for every phase: one step at a time; a step starts only after the previous verify gate passed and is logged in
`docs/BUILD-LOG.md`; the four kits in `/workspace/anim-kits/` are never modified; free tools only; keys never printed.

| Phase | Name | State (2026-12-04 21:30 Europe/Skopje) |
|---|---|---|
| 1 (A) | 5 tools verified (4 kits + Concat) | **done** — see `logs/kit-*-DONE.md` and `docs/CONCAT-DONE.md` |
| 2 (B) | End-to-end pipeline (modes 1–5, TTS, subtitles, crops, Concat, QA, setup.sh) | planned; Concat stage done |
| 3 (C) | Teammates: Story Director + Render QA skills and wiring | planned |
| 4 (D) | Brand images in one style, from real demo frames | planned |
| 5 (E) | Repo content + push to Maliot100X/CodeReel-Studio | planned, needs owner go |
| 6 (F) | Full README in detailed sections | planned |
| 7 (G) | One-click Grok Bot template with the 2 teammates, for grok-bot.directory | planned |

Pinned upstreams (verified on this box; the repo **references** them, `setup.sh` clones them — they are not copied in):

| Upstream | Author (GitHub / X) | Licence | Commit |
|---|---|---|---|
| jub0t/Concat | Jareer Abdullah — github.com/jub0t | AGPL-3.0-or-later | cc645b7 |
| Vincentwei1021/mg-styles-15 | github.com/Vincentwei1021 | MIT | 96dbd78 |
| JohnHeibel/ClaudeAnimationBase | John Heibel — github.com/JohnHeibel | MIT (Clawd: Anthropic mark) | 0ac8bf2 |
| lemomo-ai/lemo-opuscar | Lemomo / SecondFirst Pty Ltd t/a LemoLab — github.com/lemomo-ai, x.com/lemomo_ai | MIT code · CC BY-NC 4.0 docs + prompts · CC BY 4.0 films/stills · third-party per REUSE.toml | 439b98a |
| kaomei/stickman-video-director | Stickman Video Director contributors — github.com/kaomei (README links x.com/AveryRunsAI) | MIT | c39778a |

X handles are only listed where the upstream itself links one; any other handle must be confirmed before use.

---

## Phase 1 (A) — five tools verified · DONE

| # | Step | Verify gate | ✔ |
|---|---|---|---|
| 1.1 | mg-styles-15 install + renders | `logs/kit-mg-styles-15-DONE.md` | ✔ |
| 1.2 | ClaudeAnimationBase install + full 11 s clip | `logs/kit-ClaudeAnimationBase-DONE.md` | ✔ |
| 1.3 | lemo-opuscar install, 99 styles, 4 rebuilt films | `logs/kit-lemo-opuscar-DONE.md` | ✔ |
| 1.4 | stickman-video-director B-engine (~85 %; Flow A-styles need a browser) | `logs/stick-*.log`, renders | ✔ (with stated gaps) |
| 1.5 | Concat: build, tests, docs, MCP, window, full-feature edit of `mg15_story_30s.mp4` | `docs/CONCAT-DONE.md`, `tests/concat_check.sh`, `tests/concat_full_flow.py` | ✔ |

## Phase 2 (B) — the end-to-end pipeline

Architecture: `docs/ARCHITECTURE.md`; who does what when: `docs/WORKFLOWS.md`. Each kit is driven through its own
official renderer from a per-job folder of symlinks (kit isolation rule).

| # | Step | Verify gate |
|---|---|---|
| 2.1 | `codereel` CLI + package skeleton + `doctor` | `./codereel doctor` lists every component with PASS/FAIL |
| 2.2 | Story stage (topic, story text, transcript, URL inputs; Gemini when key set, offline template otherwise) | `story.json` schema check: hook ≤ 3 s, transcript ≈150 wpm for target length, ≥ 5 shots, timings sum to target |
| 2.3 | Voice: Kokoro default; edge-tts; Gemini TTS (`gemini-3.8-flash-tts`, Bodi); ElevenLabs/OpenAI only with user keys | each engine writes a WAV; Whisper reads it back with WER ≤ 10 % |
| 2.4 | Timing: shot lengths from real line durations | `timing.json` total = narration length ± 0.1 s |
| 2.5 | Subtitles: faster-whisper words → `captions.srt` + 2–4-word cues | SRT parses; every word of the script appears; cue gaps < 0.3 s |
| 2.6 | Mode 4 adapter: stickman B1 via `autopilot.mjs` | dry run: job folder + exact kit command written; command checked against the kit's own docs. **No render** (owner rule t72u/t73u) |
| 2.7 | Mode 1 adapter: mg via `harness/render.mjs` (story-page pattern of `demos/16-story-30s`) | dry run as 2.6; proof of output = the existing `mg15_story_30s.mp4` |
| 2.8 | Mode 3 adapter: lemo via `core/render/video.mjs --size` (+ readcheck) | dry run as 2.6; proof = existing lemo renders |
| 2.9 | Mode 2 adapter: CAB via `render.mjs --frames --soft-gl` + `--encode` | dry run as 2.6; proof = existing CAB renders |
| 2.10 | Mode 5 Mix-all: per-shot kit choice with a written reason | `mix_plan.json` with a reason per shot (plan only, no render) |
| 2.11 | Music bed (code-made, royalty-free) | WAV length = video; no clipping |
| 2.12 | Concat edit pass per platform — **DONE as a module** (`codereel/edit_concat.py`, full-feature proof `tests/concat_full_flow.py`); wire into CLI | CLI calls the module; proof files below |
| 2.13 | ffmpeg fallback editor with the same recipe | re-edit of the existing `mg15_story_30s.mp4` with `--editor ffmpeg`; same checks as 2.12 |
| 2.14 | Master: two-pass loudnorm | −14 ± 1 LUFS, true peak ≤ −1 dBTP |
| 2.15 | Platform crops: 9:16 1080×1920, 16:9 1920×1080, 1:1 1080×1080, 4:5 1080×1350 | ffprobe sizes; subject + captions inside safe areas on stills |
| 2.16 | Render QA module | PASS on a good file, FAIL on a broken one (wrong size, silence, black, bad captions) |
| 2.17 | ~~Per-mode smoke renders~~ **removed by owner (t72u)**. Instead: QA module run on the existing videos (`renders/concat_full_flow_16x9.mp4`, `_9x16.mp4`, kit renders) | QA reports in BUILD-LOG with ffprobe numbers |
| 2.18 | ~~60 s Mix-all render~~ **removed by owner (t72u)**. First real video is made only when the owner asks for a story | — |
| 2.19 | `setup.sh` one-click, idempotent, ends with honest self-check | fresh container run: all PASS; second run is a no-op |

Checklist to close Phase 2: ☐ 5 mode adapters (dry-run) ☐ 3 free TTS + 2 key-based ☐ Whisper subtitles ☐ 4 crops ☐ ✔ Concat pass (full-feature proof) ☐ master ☐ QA on existing videos ☐ setup.sh. No new test videos.

## Demo videos — existing files only (owner rule t72u/t73u)

No new test videos, no per-mode smoke renders, no 60 s Mix-all render. The repo, README previews, section images and the
release reuse these already-made files (stills/GIFs are cut from them with ffmpeg):

| File | What it is | Made by |
|---|---|---|
| `/workspace/anim-kits/renders/mg15_story_30s.mp4` | "Keep a Light On", 30 s, the delivered source film | mg-styles-15 |
| `/workspace/codereel-studio/renders/concat_full_flow_16x9.mp4` | the same film through Concat's full feature set, 1920×1080, 31.6 s | Concat (`tests/concat_full_flow.py`) |
| `/workspace/codereel-studio/renders/concat_full_flow_9x16.mp4` | same, 1080×1920 (fit on blurred self) | Concat |
| `renders/concat_full_flow.SOURCES.md` | exact inputs + hashes | — |
| other existing kit renders in `/workspace/anim-kits/renders/` (per-kit gallery in `docs/VIEWS.md`) | one per kit | each kit |

Files > 10 MB go to the v0.1.0 Release as assets (step 5.8/5.10); the README embeds GIF/WebP previews cut from them.

## Phase 3 (C) — the two teammates

| # | Step | Verify gate |
|---|---|---|
| 3.1 | `skills/story-director/SKILL.md`: inputs, research rules (sources cited for factual topics), hook formulas, 60 s transcript rules, shot list + style plan schema, kit-choice reasons, handoff file | run it on 3 briefs (topic, pasted transcript, URL); outputs pass the 2.2 schema |
| 3.2 | `skills/render-qa/SKILL.md`: the QA checklist, thresholds, how to name the failing stage, retry limit (2) | run on 1 good + 3 broken files: correct PASS/FAIL and stage names |
| 3.3 | `skills/codereel-studio/SKILL.md` (main bot) + `skills/mode-1..5/SKILL.md` | each command in them executes |
| 3.4 | Wiring: main bot → Story Director → main bot → Render QA → main bot (files in the job folder, never chat-only) | one full run where every handoff file exists and is referenced in the next stage's log |
| 3.5 | `docs/WORKFLOWS.md` updated to the verified wiring | doc matches the run in 3.4 |

## Phase 4 (D) — brand images (one consistent style)

Visual system: electric violet + neon cyan on deep black, soft bloom, fine film grain, flat-3D (the prompts already agreed
for the bot, Story Director and Render QA). **Section images reuse real frames from our renders** (stills pulled from
the example videos with ffmpeg) composited into branded frames — no unrelated generated scenes.

| # | Step | Verify gate |
|---|---|---|
| 4.1 | Profile/avatar for the bot + the 2 teammates (1024×1024) | owner approves the 3 icons |
| 4.2 | Banner / social preview 1280×640 (GitHub) and a wide hero 1600×600 | text legible at 50 %; owner approval |
| 4.3 | Per-section images 1600×900: pipeline diagram, each mode (real frames from that kit's demo), Concat edit (real Concat window/timeline capture `renders/concat_window_xvfb.png` + demo stills), QA report, platform crops | every image maps to one README section; frames traceable to a source video |
| 4.4 | Demo GIF/WebP previews (≤ 8 MB each) for README | play in GitHub preview |

## Phase 5 (E) — repo content and push (owner go required before 5.8)

| # | Step | Verify gate |
|---|---|---|
| 5.1 | Staging folder `/workspace/codereel-studio-publish/` (copies only) | tree matches the layout below |
| 5.2 | Real code: `codereel` CLI, `codereel/` package, `templates/`, `tests/` | `py_compile`; `./codereel --help`; smoke tests pass on the fresh container |
| 5.3 | `setup.sh` + `.env.example` (all keys optional, documented) | step 2.19 result; no secret values |
| 5.4 | Per-tool usage docs: `docs/tools/{mg-styles-15,ClaudeAnimationBase,lemo-opuscar,stickman,concat,tts,whisper,ffmpeg}.md` — what it is, when CodeReel uses it, exact commands, env, CPU timings, limits | every command copy-run once |
| 5.5 | **VIEWS of the tools**: `docs/VIEWS.md` — a gallery per tool (stills + short clips from our renders, Concat window screenshot, QA report screenshot) | every view links to a real file |
| 5.6 | `VIRAL-REPOS.txt` — the upstream repos and similar high-signal repos we studied, one per line with URL, stars at time of writing, why it matters | URLs return 200; star counts dated |
| 5.7 | `CREDITS.md` (each upstream: repo, author GitHub + X where published, licence, commit, what we use it for; models: Kokoro-82M Apache-2.0, faster-whisper MIT, SD-Turbo Stability AI licence; music: "Easy Lemon" Kevin MacLeod CC BY 4.0), `LICENSE` (CodeReel code: MIT, owner to confirm), `LICENSE-NOTES.md` (why kits/Concat are fetched not bundled; lemo NC docs not redistributed; Clawd mark note; Concat AGPL client relationship), link to https://x.com/CLAWRENAi | each licence claim checked against upstream files at the pinned commit |
| 5.8 | Secret + size scan (gitleaks, files > 10 MB → GitHub Release assets) | zero findings |
| 5.9 | First commit + push to `main` of Maliot100X/CodeReel-Studio (empty repo: no force push) | GitHub tree matches staging; CI (if added) green |
| 5.10 | Release v0.1.0 with demo videos; description; topics (`ai-video-generator`, `text-to-video`, `faceless-youtube`, `tiktok`, `youtube-shorts`, `instagram-reels`, `motion-graphics`, `code-animation`, `video-editor`, `grok`, `agent-skills`, `claude-code`); social preview | release + topics visible |
| 5.11 | Fresh-clone test from GitHub on a new container | `setup.sh` + `codereel doctor` all PASS; re-run `tests/concat_full_flow.py` on the shipped `mg15_story_30s.mp4` (re-edit, not a new film) |
| 5.12 | Gratitude: star the 5 upstreams; thank-you posts/mentions drafted for owner approval (nothing posted automatically) | owner approval per post |

Repo layout:
```
README.md LICENSE LICENSE-NOTES.md CREDITS.md VIRAL-REPOS.txt CONTRIBUTING.md SECURITY.md .gitignore .env.example
setup.sh  codereel  codereel/  templates/{mg,cab,lemo,stickman}/  tests/
skills/{codereel-studio,story-director,render-qa,mode-1-mg,mode-2-cab,mode-3-lemo,mode-4-stickman,mode-5-mix}/SKILL.md
docs/{ARCHITECTURE,WORKFLOWS,CONCAT,VIEWS,PLATFORMS,TROUBLESHOOTING,BUILD-LOG}.md docs/tools/*.md docs/concat-hub/mirror.sh
assets/brand/ assets/sections/ examples/README.md  template/
```
Not committed: kit sources, Concat source/binaries, the mirrored Concat Hub pages (no stated licence — ship `mirror.sh`
instead unless jub0t permits), lemo CC BY-NC docs/prompts, `.env`, job folders.

## Phase 6 (F) — README, detailed sections

| # | Section | Verify gate |
|---|---|---|
| 6.1 | Hero: banner, one-line pitch, badges (licence, stars, release), 3 demo previews | renders on GitHub |
| 6.2 | What it makes + platform table | matches verified outputs |
| 6.3 | Quick start (`./setup.sh`, `./codereel make --topic … --mode 5 --platform tiktok`) | commands run verbatim |
| 6.4 | Modes 1–5, each with its section image, real frames, best uses, CPU time | each claim measured |
| 6.5 | Pipeline diagram + how each tool is used and when (Story → Voice → Kits → Whisper → Concat → Master → QA) | matches WORKFLOWS.md |
| 6.6 | The Concat edit pass (calls, transitions, ducking, captions, opening the project in the Concat app) | matches CONCAT.md |
| 6.7 | Voices + API keys (all optional) | `.env.example` matches |
| 6.8 | The team: CodeReel Studio, Story Director, Render QA | matches skills |
| 6.9 | Grok Bot template (one click) | link works |
| 6.10 | Troubleshooting, FAQ, roadmap (honest gaps: Flow A-styles need a browser; CAB slow on CPU) | — |
| 6.11 | Credits, licence, thanks, X: https://x.com/CLAWRENAi | links 200 |
Keywords used naturally (no stuffing): AI video generator, text to video, faceless YouTube, TikTok, Shorts, Reels, open source, code animation, motion graphics, storytelling.

## Phase 7 (G) — one-click Grok Bot template

Real-world approach: study the reference listing https://grok-bot.directory/apps/gta6-autoclipper-agent and the
directory's submission format first; fill every field it asks for from our verified material; then export with the
`export-bot-template` skill.

| # | Step | Verify gate |
|---|---|---|
| 7.1 | Read the directory listing format (fields, images, tags, setup text) | field list saved in `template/DIRECTORY-FIELDS.md` |
| 7.2 | Template content: bot name/description/avatar, main SKILL.md, setup (`setup.sh` one click + manual step per field), workflows, the 2 teammates with names, roles, avatars, skills | every field filled; no secrets |
| 7.3 | Export the template (owner confirms bot name first) | template file/link produced |
| 7.4 | Clean-account test: create a bot from the template, run setup + `doctor` + the Concat re-edit of the shipped demo film | all PASS, no errors |
| 7.5 | Listing text + images for grok-bot.directory (drafted; submission only on owner go) | owner approval |

## Phase status (4 Dec 2026, 22:20 Europe/Skopje)

| Phase | State |
|---|---|
| A — five tools verified | done (integrations/*/SETUP-LOG.md) |
| B — pipeline wired | done as dry runs + existing-file QA; no new renders by owner's instruction |
| C — Story Director + Render QA teammates | skill + profile drafts in skills/; creating the teammates is the owner's step |
| D — brand images from real frames | done (assets/) |
| E — repo content + push | done (this repo + Release v0.1.0) |
| F — README | done |
| G — Grok Bot template | guide in docs/GROK-BOT-TEMPLATE.md; publishing is the owner's step |
