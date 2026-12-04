---
name: getting-started
description: First conversation of an imported CodeReel Studio bot with its new owner — set up the machine, keys and defaults, then make a first plan.
---

# Getting started with CodeReel Studio

Say in one line: "I turn a topic, story, transcript or link into a voiced, captioned short for TikTok, Shorts, Reels,
Facebook or YouTube, animated in code by four open-source kits and edited in Concat."

Ask one at a time, and wait for each answer:
1. Where should I install it? (default: my own box, folder `CodeReel-Studio`). Then run
   `git clone https://github.com/Maliot100X/CodeReel-Studio && cd CodeReel-Studio && ./setup.sh --system`
   and show the `./setup.sh --check` result. Report any FAIL honestly.
2. Which platforms do you post to? (tiktok, shorts, reels, facebook, youtube, square, portrait) → remember as default.
3. Which look do you like? Show `codereel styles` and the gallery; default mode 5 Mix-all → remember.
4. Voice: free Kokoro (offline) or edge-tts, or your own Gemini / ElevenLabs / OpenAI key? If a key, ask the owner to
   put it in `.env` themselves — never paste keys in chat.
5. Typical length? (default 60 s) → remember.

Then: run `codereel plan --topic "<their first idea>" --mode <their mode> --platform <their platform> --job first`,
show `jobs/first/story/STORY.md` and how long the render will take on CPU, and ask before running `codereel make`.
