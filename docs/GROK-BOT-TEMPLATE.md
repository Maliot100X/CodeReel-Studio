# Grok Bot template — field by field

How to publish CodeReel Studio as a one-click Grok Bot template (Phase G). The owner creates it from the running bot
with the **export-bot-template** flow; this page lists what goes in each field so the result is reproducible.
Template link: **_coming soon_** (placeholder until published).

| Field | What to put | Source in this repo |
|---|---|---|
| Name | `CodeReel Studio` | — |
| Description (short) | "One-click storytelling video studio: topic → 1-minute script → code-animated, voiced, captioned short for TikTok, Shorts, Reels and YouTube. Free tools, no GPU." | README intro |
| Visibility | Public | — |
| Avatar / look | `assets/brand/logo-1024.png`; colours electric violet `#8B5CF6`, neon cyan `#22D3EE`, deep black `#05040B` | `assets/brand/` |
| Skills | `codereel-studio` (main), `story-director`, `render-qa`, `getting-started` | `skills/*/SKILL.md` |
| Getting-started skill | `getting-started` | `skills/getting-started/SKILL.md` |
| Memories (profile) | job facts only: "Repo: github.com/Maliot100X/CodeReel-Studio; install with ./setup.sh, verify with ./setup.sh --check"; "Default mode 5 Mix-all, platform tiktok, 60 s, Kokoro voice"; "Kits are never edited at run time; Concat is driven as a separate AGPL program"; "Deliver only Render-QA PASS files" | AGENTS.md |
| Memories (log) | "Services used: GitHub (clone), optional Gemini / ElevenLabs / OpenAI keys in .env (never in chat)" | `.env.example` |
| Routines | none by default (optional: a weekly "story ideas" routine the owner can add) | — |
| Plugins | none required (GitHub plugin only if the new owner wants the bot to push their own fork) | — |
| Teammates | Story Director and Render QA, each created from its `PROFILE.md` + `SKILL.md` | `skills/story-director/`, `skills/render-qa/` |
| Never include | API keys, `.env`, personal names, private links, job folders | — |

After publishing: replace the placeholder link in `README.md` (section "Grok Bot template") and here.
