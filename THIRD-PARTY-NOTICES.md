# Third-party notices

CodeReel Studio does **not vendor** the upstream projects: `setup.sh` clones each at a pinned commit from its own
repository. What this repo does contain from or for them is listed per project.

| Project | Pin | Licence | In this repo |
|---|---|---|---|
| [mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15) — Vincentwei1021 | `96dbd78` | MIT | `integrations/mg-styles-15/local-changes.patch` (our changes to MIT files + a new demo in the kit's pattern), font instances in the Release kit-state archive (SIL OFL 1.1 fonts) |
| [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) — John Heibel | `0ac8bf2` | MIT | small patch to `render.mjs`. **Clawd** is a character/mark of Anthropic; the films show Clawd as drawn by the kit — no endorsement by Anthropic is implied |
| [lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) — Lemomo, © SecondFirst Pty Ltd t/a LemoLab | `439b98a` | code MIT · docs and image prompts **CC BY-NC 4.0** · project films/stills **CC BY 4.0** · third-party material in films keeps its own licence | patch to MIT code and demo data (no Markdown docs or prompts are redistributed); our rebuilt films (CC BY 4.0 — credit: *made with Lemo-Opuscar by Lemomo (LemoLab)*), per-film third-party credits in `docs/credits/lemo-*.CREDITS.txt` |
| [stickman-video-director](https://github.com/kaomei/stickman-video-director) — kaomei / contributors | `c39778a` | MIT | patch adding two scripts + a doc note; project JSON of our films |
| [Concat](https://github.com/jub0t/Concat) — Jareer Abdullah (jub0t) | `cc645b7` | **AGPL-3.0** | **no Concat code.** Concat is built from its own source and run as a separate program over its JSON-RPC API. Concat's hub docs are not redistributed; `docs/concat-hub/mirror.sh` fetches them locally |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | 1.2.1 | MIT | installed by pip |
| [edge-tts](https://github.com/rany2/edge-tts) | 7.4.2 | LGPL-3.0 | installed by pip; uses Microsoft's online voice service (its terms apply) |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | via lemo-opuscar | Apache-2.0 | downloaded by lemo-opuscar's `tools/fetch.sh voice` |
| [SD-Turbo](https://huggingface.co/stabilityai/sd-turbo) | optional | Stability AI Community licence | downloaded on first use by `integrations/local-image-gen` |
| FFmpeg (BtbN builds) | 8.1 | LGPL | downloaded by Concat's CI script |
| ONNX Runtime | 1.28.0 | MIT | downloaded by Concat's CI script |
| Blender | 5.1 | GPL | optional download (`--full-kits`) |
| "Easy Lemon" — Kevin MacLeod (incompetech.com) | — | CC BY 4.0 | music in the stickman B1 full films; credit in `docs/credits/` |
| Sound effects (opengameart.org) | — | CC0 | in stickman films; listed in `docs/credits/` |

Demo films in the GitHub Release are attached unchanged; see `docs/VIDEO-INVENTORY.md` for which kit/style made each.
