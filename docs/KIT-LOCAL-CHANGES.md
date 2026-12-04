# Local changes in the kits on the build machine (disclosure)

While the kits were first installed and tested by hand (Phase A, before CodeReel's pipeline existed), a few local edits
and generated files were made inside the kit folders on the build machine; several demo films were made with them.
To reproduce that machine exactly, `setup.sh` applies them after the pinned clone:
- code/text changes → `integrations/<kit>/local-changes.patch` (`git apply`; `./setup.sh --check` shows applied/clean),
- generated, non-code state (font instances, SD-Turbo art, rebuilt posters/stills, lockfiles) → Release asset
  `kit-state-v0.1.0.tar.gz`, extracted into the kits.
`./setup.sh --upstream-only` skips both and leaves pure upstream kits. CodeReel's pipeline itself never writes into a kit.

| Kit @ pin | Local change on the build box | Effect on gallery films |
|---|---|---|
| mg-styles-15 @ `96dbd78` | `demos/04-3d-render/blender/render.py`, `scene.py`: CPU (Cycles, `MG_DEVICE=NONE`) patch; new `demos/16-story-30s/` story film + `prompts/16-story-30s.md`; downloaded `assets/` folders; `out/` render folders | `mg__04-3d-render__cpu-240f` used the CPU patch; `mg__16-story-30s__keep-a-light-on` is a new demo written in the kit's own pattern |
| ClaudeAnimationBase @ `0ac8bf2` | `render.mjs`: page `goto` timeout set to 0 (slow software GL); `package-lock.json` from `npm install` | none on the picture; lets CPU renders start |
| lemo-opuscar @ `439b98a` | `core/image/gen_image.py`: local SD-Turbo image backend (no paid image API); `core/tts/asr_check.py` tweak; re-generated demo data, posters, stills and `gen/` art for comic-history, manga-panels, text-flash-cuts, newsreel | the lemo films in the gallery are **rebuilds on this machine** (local art), not the upstream release films |
| stickman-video-director @ `c39778a` | untracked `scripts/local-image-adapter.mjs` (local images) and `scripts/b9_whiteboard.py`; note added to `references/autopilot-runtime.md` | `stickman__B2__local-image-preview` used the local image adapter; `stickman__B9__whiteboard` used `b9_whiteboard.py`; B7 was built from the style's references with a helper script |

Verified on 4 Dec 2026: CodeReel's Phase B wiring left these counts unchanged (mg 14, CAB 2, lemo 25, stickman 3
changed/untracked paths).
